"""SQLite database, auth, subscription gating, audit logging, and 4-role workflow layer."""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = ROOT / "data" / "concierge.db"
UPLOAD_DIR = ROOT / "data" / "uploads"
SQLITE_SCHEMA_PATH = ROOT / "schema" / "001_sqlite.sql"
MASTER_TAXONOMY_PATH = ROOT / "data" / "master_taxonomy.json"
REGIONS_PATH = ROOT / "data" / "regions_and_hubs.json"

import sys
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from backend import v2_services


def slugify(text: str) -> str:
    """Convert text into a lowercase URL-safe slug."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def hash_password(password: str) -> str:
    """Hash a password with PBKDF2-HMAC-SHA256 and a random 16-byte salt."""
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120_000)
    return f"pbkdf2_sha256${base64.b64encode(salt).decode()}${base64.b64encode(dk).decode()}"


def verify_password(password: str, encoded: str) -> bool:
    """Verify a password against a stored PBKDF2-HMAC-SHA256 hash."""
    try:
        alg, salt_b64, dk_b64 = encoded.split("$", 2)
        if alg != "pbkdf2_sha256":
            return False
        salt = base64.b64decode(salt_b64)
        expected = base64.b64decode(dk_b64)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120_000)
        return hmac.compare_digest(actual, expected)
    except Exception:
        return False


def get_connection(db_path: Optional[Path] = None) -> sqlite3.Connection:
    """Open a SQLite connection with foreign keys and Row factory enabled."""
    target = Path(db_path or DEFAULT_DB_PATH)
    target.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(target), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def _ensure_request_columns(conn: sqlite3.Connection) -> None:
    """Migrate concierge_requests columns cleanly on pre-existing local SQLite databases."""
    existing = {r["name"] for r in conn.execute("PRAGMA table_info(concierge_requests)").fetchall()}
    additions = [
        ("customer_user_id", "INTEGER REFERENCES users(id) ON DELETE SET NULL"),
        ("pickup_location", "TEXT NOT NULL DEFAULT ''"),
        ("drop_location", "TEXT NOT NULL DEFAULT ''"),
        ("preferred_time", "TEXT NOT NULL DEFAULT ''"),
        ("has_own_vehicle", "INTEGER NOT NULL DEFAULT 0"),
        ("vehicle_required", "TEXT NOT NULL DEFAULT 'normal'"),
        ("assigned_manager_user_id", "INTEGER REFERENCES users(id) ON DELETE SET NULL"),
    ]
    for col, col_def in additions:
        if col not in existing:
            conn.execute(f"ALTER TABLE concierge_requests ADD COLUMN {col} {col_def};")


def init_schema(conn: sqlite3.Connection) -> None:
    """Apply the full SQLite schema and non-destructive column migrations."""
    schema_sql = SQLITE_SCHEMA_PATH.read_text(encoding="utf-8")
    conn.executescript(schema_sql)
    _ensure_request_columns(conn)
    v2_services.ensure_v2_schema_and_seeds(conn)
    # V3: Occasions, Checklists, Activity
    from backend import v3_features, v4_hierarchy, v4_features
    v3_features.ensure_v3_schema(conn)
    v4_hierarchy.ensure_v4_schema_and_seed(conn)
    v4_features.ensure_v4_ext_schema(conn)
    conn.commit()


def seed_plans_and_demo_accounts(conn: sqlite3.Connection) -> None:
    """Seed default subscription tiers and 4 role demo users if missing."""
    plans = [
        (
            "normal",
            "Normal Shopping Pass",
            "सामान्य और त्योहार/शादी पास",
            999,
            30,
            "Unlocks Delhi-NCR & Retail/Marriage/Event vendor contacts, dedicated Shopman details, pickup/drop scheduling & bills vault.",
        ),
        (
            "industrial",
            "Industrial & Commercial Business Pass",
            "इंडस्ट्रियल व फ़ैक्ट्री प्रोक्योरमेंट पास",
            4999,
            90,
            "Unlocks Pan-India Industrial Clusters, factory/plant suppliers, commercial vehicle coordination & full tender/bill tracking.",
        ),
    ]
    with conn:
        for p_code, t_en, t_hi, amt, days, desc in plans:
            conn.execute(
                """
                INSERT INTO subscription_plans (plan_code, title_en, title_hi, min_amount_inr, duration_days, description)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(plan_code) DO NOTHING
                """,
                (p_code, t_en, t_hi, amt, days, desc),
            )

        first_vendor = conn.execute("SELECT id FROM vendors ORDER BY id ASC LIMIT 1").fetchone()
        vendor_id = first_vendor["id"] if first_vendor else None

        demo_users = [
            ("admin@bazarchalo.com", "9999000001", "Super Admin (BazarChalo)", "Admin@123", "super_admin", None),
            ("shopman@bazarchalo.com", "9999000002", "Rohan Sharma (Shop Manager)", "Shopman@123", "shop_manager", None),
            ("vendor@bazarchalo.com", "9999000003", "Partner Vendor Account", "Vendor@123", "vendor", vendor_id),
            ("customer@bazarchalo.com", "9999000004", "Aarav Customer Demo", "Customer@123", "customer", None),
        ]
        for email, phone, name, raw_pw, role, v_id in demo_users:
            conn.execute(
                """
                INSERT INTO users (email, phone, full_name, password_hash, role, vendor_id, is_active)
                VALUES (?, ?, ?, ?, ?, ?, 1)
                ON CONFLICT(email) DO NOTHING
                """,
                (email, phone, name, hash_password(raw_pw), role, v_id),
            )


def seed_master_data(conn: sqlite3.Connection) -> Dict[str, Any]:
    """Seed pillars, categories, sub-categories, regional hubs, plans, and demo users idempotently."""
    init_schema(conn)
    taxonomy = json.loads(MASTER_TAXONOMY_PATH.read_text(encoding="utf-8"))
    regions_data = json.loads(REGIONS_PATH.read_text(encoding="utf-8"))

    with conn:
        for p in taxonomy["pillars"]:
            conn.execute(
                """
                INSERT INTO pillars (slug, name_en, name_hi, description, default_geo_scope, sort_order)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(slug) DO UPDATE SET
                  name_en = excluded.name_en,
                  name_hi = excluded.name_hi,
                  description = excluded.description,
                  default_geo_scope = excluded.default_geo_scope,
                  sort_order = excluded.sort_order
                """,
                (p["slug"], p["name_en"], p["name_hi"], p["description"], p["default_geo_scope"], p["sort_order"]),
            )

        pillar_map = {r["slug"]: r["id"] for r in conn.execute("SELECT id, slug FROM pillars").fetchall()}

        for c in taxonomy["categories"]:
            conn.execute(
                """
                INSERT INTO categories (pillar_id, slug, name_en, name_hi, geo_scope, buying_modes, keywords, sort_order)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(slug) DO UPDATE SET
                  pillar_id = excluded.pillar_id,
                  name_en = excluded.name_en,
                  name_hi = excluded.name_hi,
                  geo_scope = excluded.geo_scope,
                  buying_modes = excluded.buying_modes,
                  keywords = excluded.keywords,
                  sort_order = excluded.sort_order
                """,
                (
                    pillar_map[c["pillar_slug"]],
                    c["slug"],
                    c["name_en"],
                    c["name_hi"],
                    c["geo_scope"],
                    c["buying_modes"],
                    c["keywords"],
                    c["sort_order"],
                ),
            )

        cat_map = {r["slug"]: r["id"] for r in conn.execute("SELECT id, slug FROM categories").fetchall()}

        for sc in taxonomy["sub_categories"]:
            conn.execute(
                """
                INSERT INTO sub_categories (category_id, slug, name_en, name_hi, sample_items_json, typical_budget_tier, sort_order)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(slug) DO UPDATE SET
                  category_id = excluded.category_id,
                  name_en = excluded.name_en,
                  name_hi = excluded.name_hi,
                  sample_items_json = excluded.sample_items_json,
                  typical_budget_tier = excluded.typical_budget_tier,
                  sort_order = excluded.sort_order
                """,
                (
                    cat_map[sc["category_slug"]],
                    sc["slug"],
                    sc["name_en"],
                    sc["name_hi"],
                    json.dumps(sc["sample_items"], ensure_ascii=False),
                    sc["typical_budget_tier"],
                    sc["sort_order"],
                ),
            )

        for r in regions_data["hubs"]:
            conn.execute(
                """
                INSERT INTO regions (section, country, state, city, zone_or_area, hub_name, hub_type, specialty, closed_day, is_highlighted)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(section, state, city, hub_name) DO UPDATE SET
                  country = excluded.country,
                  zone_or_area = excluded.zone_or_area,
                  hub_type = excluded.hub_type,
                  specialty = excluded.specialty,
                  closed_day = excluded.closed_day,
                  is_highlighted = excluded.is_highlighted
                """,
                (
                    r["section"],
                    r["country"],
                    r["state"],
                    r["city"],
                    r["zone_or_area"],
                    r["hub_name"],
                    r["hub_type"],
                    r["specialty"],
                    r["closed_day"],
                    r["is_highlighted"],
                ),
            )

    seed_plans_and_demo_accounts(conn)
    return get_overview(conn)


def _rows_to_dicts(rows: List[sqlite3.Row]) -> List[Dict[str, Any]]:
    return [dict(row) for row in rows]


def log_activity(
    conn: sqlite3.Connection,
    user_id: Optional[int],
    action_type: str,
    summary: str = "",
    meta: Optional[Dict[str, Any]] = None,
) -> None:
    """Record an auditable user event (login, query, hire, subscription, bill action)."""
    if not user_id:
        return
    with conn:
        conn.execute(
            """
            INSERT INTO user_activity_logs (user_id, action_type, summary, meta_json)
            VALUES (?, ?, ?, ?)
            """,
            (int(user_id), action_type, summary, json.dumps(meta or {}, ensure_ascii=False)),
        )


def register_user(conn: sqlite3.Connection, data: Dict[str, Any]) -> Tuple[Dict[str, Any], str]:
    """Register a customer or vendor account with unique email + username and return (user_dict, session_token)."""
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    full_name = (data.get("full_name") or "").strip()
    phone = (data.get("phone") or "").strip()
    username = (data.get("username") or "").strip().lower()
    if username:
        username = re.sub(r"[^a-z0-9._-]+", "", username)
    else:
        base_u = re.sub(r"[^a-z0-9._-]+", "", (email.split("@")[0] if "@" in email else full_name.lower()))
        username = f"{base_u or 'user'}.{secrets.token_hex(2)}"
    role = (data.get("role") or "customer").strip()
    if role not in ("customer", "vendor"):
        raise ValueError("Self-registration is allowed only for 'customer' or 'vendor' roles")
    if not email or not password or not full_name:
        raise ValueError("full_name, email, and password are required")
    if username and conn.execute("SELECT 1 FROM users WHERE LOWER(username) = LOWER(?)", (username,)).fetchone():
        raise ValueError("This username is already taken")

    vendor_id = int(data["vendor_id"]) if data.get("vendor_id") else None
    with conn:
        cur = conn.execute(
            """
            INSERT INTO users (email, phone, full_name, username, phone_verified, password_hash, role, vendor_id, is_active)
            VALUES (?, ?, ?, ?, 0, ?, ?, ?, 1)
            """,
            (email, phone, full_name, username, hash_password(password), role, vendor_id),
        )
        user_id = cur.lastrowid
    user = get_user_by_id(conn, user_id)
    token = create_session(conn, user_id)
    log_activity(conn, user_id, "register", f"Registered as {role} (@{username})")
    return user, token  # type: ignore[return-value]


def login_user(conn: sqlite3.Connection, email: str, password: str) -> Tuple[Dict[str, Any], str]:
    """Authenticate email or username credentials and issue a new session token + login audit entry."""
    ident = email.strip().lower()
    row = conn.execute(
        "SELECT * FROM users WHERE (LOWER(email) = ? OR LOWER(username) = ?) AND is_active = 1",
        (ident, ident),
    ).fetchone()
    if not row or not verify_password(password, row["password_hash"]):
        raise ValueError("Invalid email/username or password")
    token = create_session(conn, row["id"])
    log_activity(conn, row["id"], "login", f"Logged in ({row['role']})")
    user = get_user_by_id(conn, row["id"])
    return user, token  # type: ignore[return-value]


def create_session(conn: sqlite3.Connection, user_id: int, days: int = 7) -> str:
    """Create a persistent random token session."""
    token = secrets.token_urlsafe(32)
    expires = (datetime.now(timezone.utc) + timedelta(days=days)).strftime("%Y-%m-%d %H:%M:%S")
    with conn:
        conn.execute(
            "INSERT INTO sessions (token, user_id, expires_at) VALUES (?, ?, ?)",
            (token, int(user_id), expires),
        )
    return token


def delete_session(conn: sqlite3.Connection, token: str) -> None:
    with conn:
        conn.execute("DELETE FROM sessions WHERE token = ?", (token,))


def get_user_by_id(conn: sqlite3.Connection, user_id: int) -> Optional[Dict[str, Any]]:
    row = conn.execute(
        """
        SELECT id, email, phone, full_name, username, phone_verified, role, vendor_id, is_active, created_at
        FROM users WHERE id = ?
        """,
        (int(user_id),),
    ).fetchone()
    if not row:
        return None
    user = dict(row)
    user["active_subscriptions"] = get_active_subscriptions(conn, user["id"])
    return user


def get_user_from_token(conn: sqlite3.Connection, token: Optional[str]) -> Optional[Dict[str, Any]]:
    if not token:
        return None
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    row = conn.execute(
        """
        SELECT u.id FROM sessions s
        JOIN users u ON u.id = s.user_id
        WHERE s.token = ? AND s.expires_at >= ? AND u.is_active = 1
        """,
        (token, now),
    ).fetchone()
    return get_user_by_id(conn, row["id"]) if row else None


def get_active_subscriptions(conn: sqlite3.Connection, user_id: int) -> List[Dict[str, Any]]:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    rows = conn.execute(
        """
        SELECT * FROM subscriptions
        WHERE user_id = ? AND payment_status = 'paid' AND valid_until >= ?
        ORDER BY id DESC
        """,
        (int(user_id), now),
    ).fetchall()
    return _rows_to_dicts(rows)


def list_subscription_plans(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    return _rows_to_dicts(conn.execute("SELECT * FROM subscription_plans ORDER BY min_amount_inr ASC").fetchall())


def update_subscription_plan(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    plan_code = (data.get("plan_code") or "").strip()
    if plan_code not in ("normal", "industrial"):
        raise ValueError("plan_code must be 'normal' or 'industrial'")
    min_amount = int(data["min_amount_inr"])
    duration_days = int(data.get("duration_days", 30))
    with conn:
        conn.execute(
            """
            UPDATE subscription_plans
            SET min_amount_inr = ?, duration_days = ?, updated_at = datetime('now')
            WHERE plan_code = ?
            """,
            (min_amount, duration_days, plan_code),
        )
    return dict(conn.execute("SELECT * FROM subscription_plans WHERE plan_code = ?", (plan_code,)).fetchone())


def create_subscription(conn: sqlite3.Connection, user_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
    plan_code = (data.get("plan_code") or "normal").strip()
    plan = conn.execute("SELECT * FROM subscription_plans WHERE plan_code = ?", (plan_code,)).fetchone()
    if not plan:
        raise ValueError(f"Unknown subscription plan: {plan_code}")
    amount = int(data.get("amount_paid_inr") or plan["min_amount_inr"])
    if amount < plan["min_amount_inr"]:
        raise ValueError(f"Minimum amount for {plan_code} plan is INR {plan['min_amount_inr']}")
    valid_until = (datetime.now(timezone.utc) + timedelta(days=int(plan["duration_days"]))).strftime("%Y-%m-%d %H:%M:%S")
    ref = (data.get("payment_ref") or f"BC-{secrets.token_hex(4).upper()}").strip()
    with conn:
        cur = conn.execute(
            """
            INSERT INTO subscriptions (user_id, plan_code, amount_paid_inr, payment_status, payment_ref, valid_until)
            VALUES (?, ?, ?, 'paid', ?, ?)
            """,
            (int(user_id), plan_code, amount, ref, valid_until),
        )
    log_activity(conn, user_id, "subscription", f"Activated {plan_code} plan (INR {amount})", {"payment_ref": ref})
    return dict(conn.execute("SELECT * FROM subscriptions WHERE id = ?", (cur.lastrowid,)).fetchone())


def has_vendor_access(conn: sqlite3.Connection, viewer: Optional[Dict[str, Any]], is_industrial_vendor: bool) -> bool:
    """Enforce role & subscription access rules before exposing vendor phone/address or shopman identity."""
    if not viewer:
        return False
    if viewer["role"] in ("super_admin", "shop_manager"):
        return True
    subs = viewer.get("active_subscriptions") or []
    codes = {s["plan_code"] for s in subs}
    if "industrial" in codes:
        return True
    return ("normal" in codes) and (not is_industrial_vendor)


def get_overview(conn: sqlite3.Connection) -> Dict[str, Any]:
    counts = {
        table: conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        for table in ("pillars", "categories", "sub_categories", "regions", "vendors", "experts", "concierge_requests", "bills_receipts")
    }
    section_rows = conn.execute("SELECT section, COUNT(*) AS cnt FROM regions GROUP BY section").fetchall()
    counts["regions_by_section"] = {row["section"]: row["cnt"] for row in section_rows}
    return counts


def list_pillars(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    rows = conn.execute(
        """
        SELECT p.*, COUNT(c.id) AS category_count
        FROM pillars p
        LEFT JOIN categories c ON c.pillar_id = p.id
        GROUP BY p.id
        ORDER BY p.sort_order ASC
        """
    ).fetchall()
    return _rows_to_dicts(rows)


def list_categories(
    conn: sqlite3.Connection,
    pillar_slug: Optional[str] = None,
    geo_scope: Optional[str] = None,
    q: Optional[str] = None,
) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if pillar_slug:
        clauses.append("p.slug = ?")
        params.append(pillar_slug)
    if geo_scope:
        clauses.append("c.geo_scope = ?")
        params.append(geo_scope)
    if q:
        like = f"%{q.strip()}%"
        clauses.append("(c.name_en LIKE ? OR c.name_hi LIKE ? OR c.keywords LIKE ?)")
        params.extend([like, like, like])
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT c.*, p.slug AS pillar_slug, p.name_en AS pillar_name_en, p.name_hi AS pillar_name_hi,
               COUNT(sc.id) AS sub_category_count
        FROM categories c
        JOIN pillars p ON p.id = c.pillar_id
        LEFT JOIN sub_categories sc ON sc.category_id = c.id
        {where_sql}
        GROUP BY c.id
        ORDER BY c.sort_order ASC, c.id ASC
        """,
        params,
    ).fetchall()
    return _rows_to_dicts(rows)


def list_sub_categories(
    conn: sqlite3.Connection,
    category_id: Optional[int] = None,
    category_slug: Optional[str] = None,
) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if category_id is not None:
        clauses.append("sc.category_id = ?")
        params.append(category_id)
    if category_slug:
        clauses.append("c.slug = ?")
        params.append(category_slug)
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT sc.*, c.slug AS category_slug, c.name_en AS category_name_en
        FROM sub_categories sc
        JOIN categories c ON c.id = sc.category_id
        {where_sql}
        ORDER BY sc.sort_order ASC, sc.id ASC
        """,
        params,
    ).fetchall()
    result = []
    for row in rows:
        item = dict(row)
        item["sample_items"] = json.loads(item.pop("sample_items_json", "[]"))
        result.append(item)
    return result


def list_regions(
    conn: sqlite3.Connection,
    section: Optional[str] = None,
    state: Optional[str] = None,
    highlighted_only: bool = False,
) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if section:
        clauses.append("section = ?")
        params.append(section)
    if state:
        clauses.append("state LIKE ?")
        params.append(f"%{state.strip()}%")
    if highlighted_only:
        clauses.append("is_highlighted = 1")
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT * FROM regions
        {where_sql}
        ORDER BY is_highlighted DESC, state ASC, city ASC, hub_name ASC
        """,
        params,
    ).fetchall()
    return _rows_to_dicts(rows)


def list_vendors(
    conn: sqlite3.Connection,
    category_id: Optional[int] = None,
    region_id: Optional[int] = None,
    section: Optional[str] = None,
    buying_mode: Optional[str] = None,
    q: Optional[str] = None,
    viewer: Optional[Dict[str, Any]] = None,
    enforce_subscription: bool = False,
) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if category_id is not None:
        clauses.append("v.category_id = ?")
        params.append(category_id)
    if region_id is not None:
        clauses.append("v.region_id = ?")
        params.append(region_id)
    if section:
        clauses.append("r.section = ?")
        params.append(section)
    if buying_mode:
        clauses.append("(v.buying_mode = ? OR v.buying_mode = 'both')")
        params.append(buying_mode)
    if q:
        like = f"%{q.strip()}%"
        clauses.append("(v.name LIKE ? OR v.address LIKE ? OR v.notes LIKE ?)")
        params.extend([like, like, like])
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT v.*, c.name_en AS category_name_en, c.name_hi AS category_name_hi, c.slug AS category_slug,
               p.slug AS pillar_slug,
               sc.name_en AS sub_category_name_en,
               r.section, r.state, r.city, r.hub_name,
               (SELECT COUNT(*) FROM vendor_products vp WHERE vp.vendor_id = v.id) AS products_count,
               (SELECT COUNT(*) FROM vendor_gallery vg WHERE vg.vendor_id = v.id) AS gallery_count
        FROM vendors v
        JOIN categories c ON c.id = v.category_id
        JOIN pillars p ON p.id = c.pillar_id
        LEFT JOIN sub_categories sc ON sc.id = v.sub_category_id
        JOIN regions r ON r.id = v.region_id
        {where_sql}
        ORDER BY v.verified DESC, v.id DESC
        """,
        params,
    ).fetchall()

    out = []
    for r in rows:
        item = dict(r)
        is_ind = item["pillar_slug"] == "industrial_setup"
        own_vendor = bool(viewer and viewer.get("role") == "vendor" and viewer.get("vendor_id") == item["id"])
        unlocked = True if not enforce_subscription else (own_vendor or has_vendor_access(conn, viewer, is_ind))
        item["required_plan"] = "industrial" if is_ind else "normal"
        item["unlocked"] = unlocked
        if not unlocked:
            item["phone"] = "🔒 Active subscription required"
            item["whatsapp"] = ""
            item["email"] = ""
            item["address"] = f"{item['hub_name']}, {item['city']} (Exact address unlocked after subscription)"
        out.append(item)
    return out


def list_experts(
    conn: sqlite3.Connection,
    service_scope: Optional[str] = None,
    pillar_id: Optional[int] = None,
) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if service_scope:
        clauses.append("e.service_scope = ?")
        params.append(service_scope)
    if pillar_id is not None:
        clauses.append("e.pillar_id = ?")
        params.append(pillar_id)
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT e.*, p.name_en AS pillar_name_en, c.name_en AS category_name_en,
               r.hub_name, r.city, r.state
        FROM experts e
        LEFT JOIN pillars p ON p.id = e.pillar_id
        LEFT JOIN categories c ON c.id = e.category_id
        LEFT JOIN regions r ON r.id = e.region_id
        {where_sql}
        ORDER BY e.id DESC
        """,
        params,
    ).fetchall()
    out = []
    for row in rows:
        item = dict(row)
        item["modes"] = json.loads(item.pop("modes_json", '["in_person_guide"]'))
        out.append(item)
    return out


def list_requests(conn: sqlite3.Connection, customer_user_id: Optional[int] = None, manager_user_id: Optional[int] = None) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if customer_user_id is not None:
        clauses.append("cr.customer_user_id = ?")
        params.append(customer_user_id)
    if manager_user_id is not None:
        clauses.append("cr.assigned_manager_user_id = ?")
        params.append(manager_user_id)
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT cr.*, c.name_en AS category_name_en, r.hub_name, r.city,
               e.full_name AS expert_name, m.full_name AS manager_name, m.phone AS manager_phone
        FROM concierge_requests cr
        LEFT JOIN categories c ON c.id = cr.category_id
        LEFT JOIN regions r ON r.id = cr.region_id
        LEFT JOIN experts e ON e.id = cr.assigned_expert_id
        LEFT JOIN users m ON m.id = cr.assigned_manager_user_id
        {where_sql}
        ORDER BY cr.id DESC
        """,
        params,
    ).fetchall()
    return _rows_to_dicts(rows)


def add_category(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    pillar_id = data.get("pillar_id")
    if not pillar_id and data.get("pillar_slug"):
        row = conn.execute("SELECT id FROM pillars WHERE slug = ?", (data["pillar_slug"],)).fetchone()
        if not row:
            raise ValueError(f"Unknown pillar_slug: {data['pillar_slug']}")
        pillar_id = row["id"]
    if not pillar_id:
        raise ValueError("pillar_id or pillar_slug is required")
    name_en = (data.get("name_en") or "").strip()
    if not name_en:
        raise ValueError("name_en is required")
    name_hi = (data.get("name_hi") or name_en).strip()
    slug = (data.get("slug") or slugify(name_en)).strip()
    with conn:
        cur = conn.execute(
            """
            INSERT INTO categories (pillar_id, slug, name_en, name_hi, geo_scope, buying_modes, keywords, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                int(pillar_id), slug, name_en, name_hi,
                data.get("geo_scope", "delhi_ncr"),
                data.get("buying_modes", "both"),
                data.get("keywords", ""),
                int(data.get("sort_order", 999)),
            ),
        )
    return dict(conn.execute("SELECT * FROM categories WHERE id = ?", (cur.lastrowid,)).fetchone())


def add_sub_category(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    cat_id = data.get("category_id")
    if not cat_id and data.get("category_slug"):
        row = conn.execute("SELECT id, slug FROM categories WHERE slug = ?", (data["category_slug"],)).fetchone()
        if not row:
            raise ValueError(f"Unknown category_slug: {data['category_slug']}")
        cat_id = row["id"]
    if not cat_id:
        raise ValueError("category_id or category_slug is required")
    name_en = (data.get("name_en") or "").strip()
    if not name_en:
        raise ValueError("name_en is required")
    name_hi = (data.get("name_hi") or name_en).strip()
    cat_row = conn.execute("SELECT slug FROM categories WHERE id = ?", (int(cat_id),)).fetchone()
    if not cat_row:
        raise ValueError(f"Unknown category_id: {cat_id}")
    slug = (data.get("slug") or f"{cat_row['slug']}--{slugify(name_en)}").strip()
    items = data.get("sample_items", [])
    if isinstance(items, str):
        items = [s.strip() for s in items.split(",") if s.strip()]
    with conn:
        cur = conn.execute(
            """
            INSERT INTO sub_categories (category_id, slug, name_en, name_hi, sample_items_json, typical_budget_tier, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                int(cat_id), slug, name_en, name_hi,
                json.dumps(items, ensure_ascii=False),
                data.get("typical_budget_tier", "mid"),
                int(data.get("sort_order", 99)),
            ),
        )
    row = dict(conn.execute("SELECT * FROM sub_categories WHERE id = ?", (cur.lastrowid,)).fetchone())
    row["sample_items"] = json.loads(row.pop("sample_items_json", "[]"))
    return row


def add_region(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    for field in ("section", "state", "city", "hub_name", "hub_type"):
        if not (data.get(field) or "").strip():
            raise ValueError(f"{field} is required")
    with conn:
        cur = conn.execute(
            """
            INSERT INTO regions (section, country, state, city, zone_or_area, hub_name, hub_type, specialty, closed_day, is_highlighted)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["section"].strip(),
                (data.get("country") or "India").strip(),
                data["state"].strip(),
                data["city"].strip(),
                (data.get("zone_or_area") or "").strip(),
                data["hub_name"].strip(),
                data["hub_type"].strip(),
                (data.get("specialty") or "").strip(),
                (data.get("closed_day") or "").strip(),
                1 if data.get("is_highlighted") else 0,
            ),
        )
    return dict(conn.execute("SELECT * FROM regions WHERE id = ?", (cur.lastrowid,)).fetchone())


def add_vendor(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    name = (data.get("name") or "").strip()
    if not name:
        raise ValueError("name is required")
    cat_id = data.get("category_id")
    if not cat_id and data.get("category_slug"):
        row = conn.execute("SELECT id FROM categories WHERE slug = ?", (data["category_slug"],)).fetchone()
        if not row:
            raise ValueError(f"Unknown category_slug: {data['category_slug']}")
        cat_id = row["id"]
    region_id = data.get("region_id")
    if not region_id and data.get("hub_name"):
        row = conn.execute("SELECT id FROM regions WHERE hub_name = ?", (data["hub_name"],)).fetchone()
        if not row:
            raise ValueError(f"Unknown hub_name: {data['hub_name']}")
        region_id = row["id"]
    if not cat_id or not region_id:
        raise ValueError("category_id/category_slug and region_id/hub_name are required")

    ext_id = (data.get("external_place_id") or "").strip()
    if ext_id:
        existing = conn.execute("SELECT id FROM vendors WHERE external_place_id = ?", (ext_id,)).fetchone()
        if existing:
            return dict(conn.execute("SELECT * FROM vendors WHERE id = ?", (existing["id"],)).fetchone())

    with conn:
        cur = conn.execute(
            """
            INSERT INTO vendors (
              name, category_id, sub_category_id, region_id, address, phone, whatsapp,
              email, website, gstin, buying_mode, price_tier, negotiation_possible,
              source, external_place_id, verified, notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name, int(cat_id),
                int(data["sub_category_id"]) if data.get("sub_category_id") else None,
                int(region_id),
                (data.get("address") or "").strip(),
                (data.get("phone") or "").strip(),
                (data.get("whatsapp") or "").strip(),
                (data.get("email") or "").strip(),
                (data.get("website") or "").strip(),
                (data.get("gstin") or "").strip(),
                data.get("buying_mode", "both"),
                data.get("price_tier", "mid"),
                1 if data.get("negotiation_possible", True) else 0,
                data.get("source", "manual"),
                ext_id,
                1 if data.get("verified") else 0,
                (data.get("notes") or "").strip(),
            ),
        )
    return dict(conn.execute("SELECT * FROM vendors WHERE id = ?", (cur.lastrowid,)).fetchone())


def add_expert(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    full_name = (data.get("full_name") or "").strip()
    if not full_name:
        raise ValueError("full_name is required")
    modes = data.get("modes", ["in_person_guide"])
    if isinstance(modes, str):
        modes = [m.strip() for m in modes.split(",") if m.strip()]
    with conn:
        cur = conn.execute(
            """
            INSERT INTO experts (
              full_name, phone, pillar_id, category_id, region_id,
              service_scope, modes_json, languages, experience_years, fee_model, active
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                full_name, (data.get("phone") or "").strip(),
                int(data["pillar_id"]) if data.get("pillar_id") else None,
                int(data["category_id"]) if data.get("category_id") else None,
                int(data["region_id"]) if data.get("region_id") else None,
                data.get("service_scope", "delhi_ncr"),
                json.dumps(modes, ensure_ascii=False),
                data.get("languages", "Hindi, English"),
                int(data.get("experience_years", 1)),
                data.get("fee_model", "session"),
                1 if data.get("active", True) else 0,
            ),
        )
    row = dict(conn.execute("SELECT * FROM experts WHERE id = ?", (cur.lastrowid,)).fetchone())
    row["modes"] = json.loads(row.pop("modes_json", "[]"))
    return row


def add_concierge_request(conn: sqlite3.Connection, data: Dict[str, Any], customer_user_id: Optional[int] = None) -> Dict[str, Any]:
    customer_name = (data.get("customer_name") or "").strip()
    customer_phone = (data.get("customer_phone") or "").strip()
    if not customer_name or not customer_phone:
        raise ValueError("customer_name and customer_phone are required")
    has_own = 1 if str(data.get("has_own_vehicle", "0")).lower() in ("1", "true", "yes") else 0
    vehicle_req = (data.get("vehicle_required") or ("none" if has_own else "normal")).strip()
    group_size = max(1, int(data.get("group_size") or 2))
    inc_unlisted = 1 if str(data.get("include_unlisted_shops", "1")).lower() in ("1", "true", "yes") else 0
    veh_fee = 0 if vehicle_req == "none" else (2400 if vehicle_req == "commercial" else 1100)
    est_cost = int(data.get("estimated_cost_inr") or (900 + veh_fee + max(0, group_size - 2) * 300))
    with conn:
        cur = conn.execute(
            """
            INSERT INTO concierge_requests (
              customer_user_id, customer_name, customer_phone, occasion_notes, pillar_id,
              category_id, region_id, buying_mode, service_mode, budget_inr,
              pickup_location, drop_location, preferred_time, has_own_vehicle, vehicle_required,
              group_size, include_unlisted_shops, estimated_cost_inr,
              assigned_expert_id, assigned_manager_user_id, status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                customer_user_id, customer_name, customer_phone,
                (data.get("occasion_notes") or "").strip(),
                int(data["pillar_id"]) if data.get("pillar_id") else None,
                int(data["category_id"]) if data.get("category_id") else None,
                int(data["region_id"]) if data.get("region_id") else None,
                data.get("buying_mode", "retail"),
                data.get("service_mode", "in_person_guide"),
                int(data["budget_inr"]) if data.get("budget_inr") else None,
                (data.get("pickup_location") or "").strip(),
                (data.get("drop_location") or "").strip(),
                (data.get("preferred_time") or "").strip(),
                has_own, vehicle_req,
                group_size, inc_unlisted, est_cost,
                int(data["assigned_expert_id"]) if data.get("assigned_expert_id") else None,
                int(data["assigned_manager_user_id"]) if data.get("assigned_manager_user_id") else None,
                data.get("status", "new"),
            ),
        )
    if customer_user_id:
        log_activity(conn, customer_user_id, "hire", f"Requested {data.get('service_mode', 'guide')} ({vehicle_req} vehicle)", {"request_id": cur.lastrowid})
    return dict(conn.execute("SELECT * FROM concierge_requests WHERE id = ?", (cur.lastrowid,)).fetchone())


def assign_shop_manager(conn: sqlite3.Connection, request_id: int, manager_user_id: int) -> Dict[str, Any]:
    mgr = conn.execute("SELECT id, role FROM users WHERE id = ? AND role = 'shop_manager'", (int(manager_user_id),)).fetchone()
    if not mgr:
        raise ValueError("manager_user_id must belong to a valid shop_manager account")
    with conn:
        conn.execute(
            "UPDATE concierge_requests SET assigned_manager_user_id = ?, status = 'assigned' WHERE id = ?",
            (int(manager_user_id), int(request_id)),
        )
    return dict(conn.execute("SELECT * FROM concierge_requests WHERE id = ?", (int(request_id),)).fetchone())


def add_or_update_visit(conn: sqlite3.Connection, manager_user_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
    """Create or update a shopman visit entry (scoped strictly to assigned requests)."""
    visit_id = data.get("id")
    if visit_id:
        existing = conn.execute("SELECT * FROM shopman_visits WHERE id = ?", (int(visit_id),)).fetchone()
        if not existing:
            raise ValueError("Visit not found")
        if existing["manager_user_id"] != int(manager_user_id):
            raise ValueError("Permission denied: visit is not assigned to this shop manager")
        with conn:
            conn.execute(
                """
                UPDATE shopman_visits SET
                  started_at = ?, ended_at = ?, pickup_point = ?, drop_point = ?,
                  vehicle_used = ?, work_done = ?, guidance_given = ?,
                  customer_feedback = ?, feedback_rating = ?
                WHERE id = ?
                """,
                (
                    data.get("started_at", existing["started_at"]),
                    data.get("ended_at", existing["ended_at"]),
                    data.get("pickup_point", existing["pickup_point"]),
                    data.get("drop_point", existing["drop_point"]),
                    data.get("vehicle_used", existing["vehicle_used"]),
                    data.get("work_done", existing["work_done"]),
                    data.get("guidance_given", existing["guidance_given"]),
                    data.get("customer_feedback", existing["customer_feedback"]),
                    int(data["feedback_rating"]) if data.get("feedback_rating") else existing["feedback_rating"],
                    int(visit_id),
                ),
            )
        return dict(conn.execute("SELECT * FROM shopman_visits WHERE id = ?", (int(visit_id),)).fetchone())

    req_id = int(data["request_id"])
    req_row = conn.execute("SELECT * FROM concierge_requests WHERE id = ?", (req_id,)).fetchone()
    if not req_row:
        raise ValueError("concierge_request not found")
    if req_row["assigned_manager_user_id"] not in (None, int(manager_user_id)):
        raise ValueError("Request is assigned to a different shop manager")
    with conn:
        cur = conn.execute(
            """
            INSERT INTO shopman_visits (
              request_id, manager_user_id, customer_user_id, vendor_id, visit_date,
              started_at, ended_at, pickup_point, drop_point, vehicle_used,
              work_done, guidance_given, customer_feedback, feedback_rating
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                req_id, int(manager_user_id), req_row["customer_user_id"],
                int(data["vendor_id"]) if data.get("vendor_id") else None,
                data.get("visit_date") or datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                data.get("started_at", ""), data.get("ended_at", ""),
                data.get("pickup_point") or req_row["pickup_location"],
                data.get("drop_point") or req_row["drop_location"],
                data.get("vehicle_used") or req_row["vehicle_required"],
                data.get("work_done", ""), data.get("guidance_given", ""),
                data.get("customer_feedback", ""),
                int(data["feedback_rating"]) if data.get("feedback_rating") else None,
            ),
        )
        conn.execute("UPDATE concierge_requests SET status = 'in_progress' WHERE id = ? AND status IN ('new','assigned')", (req_id,))
    return dict(conn.execute("SELECT * FROM shopman_visits WHERE id = ?", (cur.lastrowid,)).fetchone())


def approve_visit(conn: sqlite3.Connection, visit_id: int, admin_user_id: int, decision: str = "approved") -> Dict[str, Any]:
    if decision not in ("pending", "approved", "needs_review"):
        raise ValueError("Invalid manager_approval status")
    with conn:
        conn.execute(
            "UPDATE shopman_visits SET manager_approval = ?, approved_by_user_id = ? WHERE id = ?",
            (decision, int(admin_user_id), int(visit_id)),
        )
    return dict(conn.execute("SELECT * FROM shopman_visits WHERE id = ?", (int(visit_id),)).fetchone())


def add_vendor_product(conn: sqlite3.Connection, vendor_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
    title = (data.get("title") or "").strip()
    sku = (data.get("sku") or f"SKU-{secrets.token_hex(3).upper()}").strip()
    if not title:
        raise ValueError("Product title is required")
    mrp = float(data.get("price_inr") or 0)
    sale = float(data.get("sale_price_inr") or mrp)
    disc_pct = int(data.get("discount_pct") or (round(((mrp - sale) / mrp) * 100) if mrp > 0 and sale < mrp else 0))
    with conn:
        cur = conn.execute(
            """
            INSERT INTO vendor_products (
              vendor_id, category_id, sku, title, price_inr, sale_price_inr, discount_pct,
              unit, offer_badge, is_new_arrival, in_stock, description, image_url
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                int(vendor_id),
                int(data["category_id"]) if data.get("category_id") else None,
                sku, title, mrp, sale, disc_pct,
                (data.get("unit") or "piece").strip(),
                (data.get("offer_badge") or "").strip(),
                1 if data.get("is_new_arrival") else 0,
                1 if data.get("in_stock", True) else 0,
                (data.get("description") or "").strip(),
                (data.get("image_url") or "/assets/vendor_showcase.jpg").strip(),
            ),
        )
        conn.execute(
            "INSERT INTO vendor_activity_logs (vendor_id, update_type, message) VALUES (?, 'new_product', ?)",
            (int(vendor_id), f"Added SKU {sku}: {title}"),
        )
    return dict(conn.execute("SELECT * FROM vendor_products WHERE id = ?", (cur.lastrowid,)).fetchone())


def add_vendor_activity(conn: sqlite3.Connection, vendor_id: int, update_type: str, message: str) -> Dict[str, Any]:
    if not message.strip():
        raise ValueError("message is required")
    with conn:
        cur = conn.execute(
            "INSERT INTO vendor_activity_logs (vendor_id, update_type, message) VALUES (?, ?, ?)",
            (int(vendor_id), update_type.strip() or "update", message.strip()),
        )
    return dict(conn.execute("SELECT * FROM vendor_activity_logs WHERE id = ?", (cur.lastrowid,)).fetchone())


def save_uploaded_bytes(raw_bytes: bytes, original_filename: str, prefix: str = "file") -> Tuple[str, str]:
    """Persist uploaded binary content safely inside data/uploads/ and return (stored_name, clean_orig)."""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    clean_orig = Path(original_filename).name or "upload.bin"
    ext = Path(clean_orig).suffix.lower()
    stored_name = f"{prefix}_{secrets.token_hex(8)}{ext}"
    (UPLOAD_DIR / stored_name).write_bytes(raw_bytes)
    return stored_name, clean_orig


def add_vendor_gallery_item(conn: sqlite3.Connection, vendor_id: int, raw_bytes: bytes, filename: str, caption: str = "") -> Dict[str, Any]:
    stored_name, _ = save_uploaded_bytes(raw_bytes, filename, prefix=f"v{vendor_id}")
    with conn:
        cur = conn.execute(
            "INSERT INTO vendor_gallery (vendor_id, file_path, caption) VALUES (?, ?, ?)",
            (int(vendor_id), f"/uploads/{stored_name}", caption.strip()),
        )
        conn.execute(
            "INSERT INTO vendor_activity_logs (vendor_id, update_type, message) VALUES (?, 'gallery', ?)",
            (int(vendor_id), f"Uploaded photo: {caption or filename}"),
        )
    return dict(conn.execute("SELECT * FROM vendor_gallery WHERE id = ?", (cur.lastrowid,)).fetchone())


def add_bill_receipt(
    conn: sqlite3.Connection,
    uploaded_by_user_id: int,
    raw_bytes: bytes,
    filename: str,
    mime_type: str,
    customer_user_id: Optional[int] = None,
    vendor_id: Optional[int] = None,
    request_id: Optional[int] = None,
    bill_number: str = "",
    amount_inr: float = 0.0,
    notes: str = "",
) -> Dict[str, Any]:
    stored_name, clean_orig = save_uploaded_bytes(raw_bytes, filename, prefix="bill")
    with conn:
        cur = conn.execute(
            """
            INSERT INTO bills_receipts (
              request_id, customer_user_id, vendor_id, uploaded_by_user_id,
              bill_number, amount_inr, original_filename, mime_type, stored_filename, notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                int(request_id) if request_id else None,
                int(customer_user_id) if customer_user_id else None,
                int(vendor_id) if vendor_id else None,
                int(uploaded_by_user_id),
                bill_number.strip(),
                float(amount_inr or 0),
                clean_orig,
                mime_type or "application/octet-stream",
                stored_name,
                notes.strip(),
            ),
        )
    log_activity(conn, uploaded_by_user_id, "bill_upload", f"Uploaded bill {clean_orig} (INR {amount_inr})")
    return dict(conn.execute("SELECT * FROM bills_receipts WHERE id = ?", (cur.lastrowid,)).fetchone())


def get_bill_row(conn: sqlite3.Connection, bill_id: int) -> Optional[Dict[str, Any]]:
    row = conn.execute("SELECT * FROM bills_receipts WHERE id = ?", (int(bill_id),)).fetchone()
    return dict(row) if row else None


def list_bills(conn: sqlite3.Connection, customer_user_id: Optional[int] = None, vendor_id: Optional[int] = None) -> List[Dict[str, Any]]:
    clauses: List[str] = []
    params: List[Any] = []
    if customer_user_id is not None:
        clauses.append("b.customer_user_id = ?")
        params.append(customer_user_id)
    if vendor_id is not None:
        clauses.append("b.vendor_id = ?")
        params.append(vendor_id)
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        SELECT b.*, v.name AS vendor_name, cu.full_name AS customer_name, up.full_name AS uploaded_by_name, up.role AS uploaded_by_role
        FROM bills_receipts b
        LEFT JOIN vendors v ON v.id = b.vendor_id
        LEFT JOIN users cu ON cu.id = b.customer_user_id
        JOIN users up ON up.id = b.uploaded_by_user_id
        {where_sql}
        ORDER BY b.id DESC
        """,
        params,
    ).fetchall()
    return _rows_to_dicts(rows)


def get_role_dashboard(conn: sqlite3.Connection, user: Dict[str, Any]) -> Dict[str, Any]:
    """Assemble role-tailored dashboard payload with strict isolation per user role."""
    role = user["role"]
    uid = user["id"]

    if role == "customer":
        return {
            "role": role,
            "user": user,
            "plans": list_subscription_plans(conn),
            "subscriptions": get_active_subscriptions(conn, uid),
            "activity_logs": _rows_to_dicts(
                conn.execute("SELECT * FROM user_activity_logs WHERE user_id = ? ORDER BY id DESC LIMIT 40", (uid,)).fetchall()
            ),
            "requests": list_requests(conn, customer_user_id=uid),
            "visits": _rows_to_dicts(
                conn.execute(
                    """
                    SELECT sv.*, u.full_name AS shopman_name, u.phone AS shopman_phone, v.name AS vendor_name
                    FROM shopman_visits sv
                    JOIN users u ON u.id = sv.manager_user_id
                    LEFT JOIN vendors v ON v.id = sv.vendor_id
                    WHERE sv.customer_user_id = ?
                    ORDER BY sv.id DESC
                    """,
                    (uid,),
                ).fetchall()
            ),
            "bills": list_bills(conn, customer_user_id=uid),
            "orders": v2_services.list_orders_for_viewer(conn, user),
            "vendors": list_vendors(conn, viewer=user, enforce_subscription=True)[:30],
        }

    if role == "shop_manager":
        return {
            "role": role,
            "user": user,
            "assigned_requests": list_requests(conn, manager_user_id=uid),
            "visits": _rows_to_dicts(
                conn.execute(
                    """
                    SELECT sv.*, cr.customer_name, cr.customer_phone, v.name AS vendor_name
                    FROM shopman_visits sv
                    JOIN concierge_requests cr ON cr.id = sv.request_id
                    LEFT JOIN vendors v ON v.id = sv.vendor_id
                    WHERE sv.manager_user_id = ?
                    ORDER BY sv.id DESC
                    """,
                    (uid,),
                ).fetchall()
            ),
            "bills": _rows_to_dicts(
                conn.execute(
                    """
                    SELECT b.*, v.name AS vendor_name, cu.full_name AS customer_name, up.full_name AS uploaded_by_name
                    FROM bills_receipts b
                    LEFT JOIN vendors v ON v.id = b.vendor_id
                    LEFT JOIN users cu ON cu.id = b.customer_user_id
                    JOIN users up ON up.id = b.uploaded_by_user_id
                    WHERE b.uploaded_by_user_id = ? OR b.request_id IN (SELECT id FROM concierge_requests WHERE assigned_manager_user_id = ?)
                    ORDER BY b.id DESC
                    """,
                    (uid, uid),
                ).fetchall()
            ),
            "vendors": list_vendors(conn, viewer=user, enforce_subscription=False)[:50],
            "orders": v2_services.list_orders_for_viewer(conn, user),
        }

    if role == "vendor":
        vid = user.get("vendor_id")
        vendor_profile = dict(conn.execute("SELECT * FROM vendors WHERE id = ?", (vid,)).fetchone()) if vid else None
        return {
            "role": role,
            "user": user,
            "vendor_profile": vendor_profile,
            "products": _rows_to_dicts(conn.execute("SELECT * FROM vendor_products WHERE vendor_id = ? ORDER BY id DESC", (vid,)).fetchall()) if vid else [],
            "gallery": _rows_to_dicts(conn.execute("SELECT * FROM vendor_gallery WHERE vendor_id = ? ORDER BY id DESC", (vid,)).fetchall()) if vid else [],
            "activity_logs": _rows_to_dicts(conn.execute("SELECT * FROM vendor_activity_logs WHERE vendor_id = ? ORDER BY id DESC", (vid,)).fetchall()) if vid else [],
            "bills": list_bills(conn, vendor_id=vid) if vid else [],
            "customers": _rows_to_dicts(conn.execute("SELECT id, full_name, email, phone FROM users WHERE role = 'customer' ORDER BY id DESC").fetchall()),
            "orders": v2_services.list_orders_for_viewer(conn, user),
        }

    # super_admin
    return {
        "role": role,
        "user": user,
        "overview": get_overview(conn),
        "plans": list_subscription_plans(conn),
        "users": _rows_to_dicts(conn.execute("SELECT id, email, phone, full_name, role, vendor_id, is_active, created_at FROM users ORDER BY id DESC").fetchall()),
        "shop_managers": _rows_to_dicts(conn.execute("SELECT id, full_name, email, phone FROM users WHERE role = 'shop_manager'").fetchall()),
        "requests": list_requests(conn),
        "visits": _rows_to_dicts(
            conn.execute(
                """
                SELECT sv.*, cr.customer_name, u.full_name AS manager_name, v.name AS vendor_name
                FROM shopman_visits sv
                JOIN concierge_requests cr ON cr.id = sv.request_id
                JOIN users u ON u.id = sv.manager_user_id
                LEFT JOIN vendors v ON v.id = sv.vendor_id
                ORDER BY sv.id DESC
                """
            ).fetchall()
        ),
        "bills": list_bills(conn),
        "recent_activity": _rows_to_dicts(
            conn.execute(
                """
                SELECT ua.*, u.full_name, u.email, u.role
                FROM user_activity_logs ua
                JOIN users u ON u.id = ua.user_id
                ORDER BY ua.id DESC LIMIT 60
                """
            ).fetchall()
        ),
        "vendors": list_vendors(conn, viewer=user, enforce_subscription=False),
        "orders": v2_services.list_orders_for_viewer(conn, user),
        "messaging": {
            "settings": v2_services.get_messaging_settings(conn, mask_secrets=True),
            "templates": v2_services.list_message_templates(conn),
            "outbox": _rows_to_dicts(conn.execute("SELECT * FROM notification_outbox ORDER BY id DESC LIMIT 30").fetchall()),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize and seed BazarChalo SQLite DB.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="SQLite database file path")
    parser.add_argument("--seed", action="store_true", help="Seed taxonomy, hubs, plans & demo role accounts")
    args = parser.parse_args()

    conn = get_connection(args.db)
    try:
        if args.seed:
            summary = seed_master_data(conn)
            print(f"Database seeded at {args.db}: {json.dumps(summary, ensure_ascii=False)}")
        else:
            init_schema(conn)
            print(f"Database initialized at {args.db}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
