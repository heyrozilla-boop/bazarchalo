"""
BazarChalo V3 — Occasion/Purpose Search, Checklists & Activity Tracking.
"""
from __future__ import annotations
import json
import sqlite3
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import sys
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend import occasions_data

# ── Schema ──────────────────────────────────────────────────────────────

V3_SCHEMA = """
CREATE TABLE IF NOT EXISTS user_activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    action TEXT NOT NULL,
    detail TEXT,
    created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS user_checklists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    slug TEXT NOT NULL,
    type TEXT NOT NULL DEFAULT 'occasion',
    title_en TEXT,
    title_hi TEXT,
    checked_items TEXT DEFAULT '[]',
    delivery_mode TEXT DEFAULT 'self',
    notes TEXT DEFAULT '',
    created_at TEXT DEFAULT (datetime('now')),
    updated_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS user_searches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    query TEXT NOT NULL,
    lang TEXT DEFAULT 'en',
    result_count INTEGER DEFAULT 0,
    created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS customer_reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reviewer_name TEXT NOT NULL,
    city TEXT DEFAULT '',
    category TEXT DEFAULT 'General',
    rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
    title TEXT NOT NULL,
    comment TEXT NOT NULL,
    created_at TEXT DEFAULT (datetime('now'))
);
"""

DEMO_REVIEWS = [
    ("Priya Sharma", "New Delhi", "Bridal & Wedding", 5,
     "Seamless Chandni Chowk Bridal Tour",
     "Our dedicated Shopman negotiated direct wholesale rates for 4 bridal lehengas and Kundan sets in one day, with every bill uploaded to our vault."),
    ("Rajeshwar Patel", "Ahmedabad", "Industrial Procurement", 5,
     "Verified CNC & Packaging Machinery Sourcing",
     "BazarChalo connected us directly with verified Pune and Surat manufacturers. The Shopman payment lock gave us total peace of mind."),
    ("Meera & Vikram Kapoor", "Gurugram", "Family Tour", 5,
     "Saved 28% on Complete Wedding Trousseau",
     "From Sadar Bazar gifting hampers to South Ex jewellery, the guided AC vehicle tour saved us 4 days of running around."),
    ("अनिल कुमार वर्मा", "लखनऊ", "शादी-ब्याह खरीदारी", 5,
     "एक ही दिन में पूरी शादी की लिस्ट पूरी हुई",
     "शॉपमैन की मदद से चाँदनी चौक और करोल बाग़ से बिना किसी दलाली के सारा सामान सही दाम में मिल गया।"),
    ("सुनीता अग्रवाल", "जयपुर", "इवेंट व पूजा सामग्री", 4,
     "बढ़िया चेकलिस्ट और भरोसेमंद वेंडर",
     "जन्मदिन और गृह प्रवेश की चेकलिस्ट से एक भी छोटा सामान नहीं छूटा। बिलिंग पूरी तरह पारदर्शी रही।"),
]

def ensure_v3_schema(conn: sqlite3.Connection):
    """Create V3 tables if they don't exist and seed initial reviews."""
    conn.executescript(V3_SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM customer_reviews").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO customer_reviews (reviewer_name, city, category, rating, title, comment) VALUES (?, ?, ?, ?, ?, ?)",
            DEMO_REVIEWS,
        )
    conn.commit()

# ── Activity Tracking ───────────────────────────────────────────────────

def log_activity(conn: sqlite3.Connection, user_id: int, action: str, detail: str = ""):
    conn.execute("INSERT INTO user_activity (user_id, action, detail) VALUES (?, ?, ?)",
                 (user_id, action, detail))
    conn.commit()

def get_recent_activity(conn: sqlite3.Connection, user_id: int, limit: int = 20):
    rows = conn.execute(
        "SELECT id, action, detail, created_at FROM user_activity WHERE user_id = ? ORDER BY id DESC LIMIT ?",
        (user_id, limit)
    ).fetchall()
    return [{"id": r[0], "action": r[1], "detail": r[2], "created_at": r[3]} for r in rows]

def get_recent_searches(conn: sqlite3.Connection, user_id: int, limit: int = 10):
    rows = conn.execute(
        "SELECT query, lang, result_count, created_at FROM user_searches WHERE user_id = ? ORDER BY id DESC LIMIT ?",
        (user_id, limit)
    ).fetchall()
    return [{"query": r[0], "lang": r[1], "results": r[2], "at": r[3]} for r in rows]

def log_search(conn: sqlite3.Connection, user_id, query: str, lang: str, result_count: int):
    conn.execute("INSERT INTO user_searches (user_id, query, lang, result_count) VALUES (?, ?, ?, ?)",
                 (user_id, query, lang, result_count))
    conn.commit()

# ── Occasions & Purposes API ───────────────────────────────────────────

def list_occasions(lang: str = "en"):
    name_key = "name_hi" if lang == "hi" else "name_en"
    result = []
    for occ in occasions_data.OCCASIONS:
        result.append({
            "slug": occ["slug"],
            "name": occ[name_key],
            "icon": occ["icon"],
            "item_count": len(occ["items"]),
            "filters": occ.get("filters", {}),
        })
    return result

def list_purposes(lang: str = "en"):
    name_key = "name_hi" if lang == "hi" else "name_en"
    result = []
    for pur in occasions_data.PURPOSES:
        result.append({
            "slug": pur["slug"],
            "name": pur[name_key],
            "icon": pur["icon"],
            "item_count": len(pur["items"]),
        })
    return result

def get_occasion_items(slug: str, lang: str = "en"):
    name_key = "name_hi" if lang == "hi" else "name_en"
    for occ in occasions_data.OCCASIONS:
        if occ["slug"] == slug:
            return {
                "slug": occ["slug"],
                "name": occ[name_key],
                "icon": occ["icon"],
                "filters": occ.get("filters", {}),
                "items": [{"name": it[name_key], "category": it["category"], "variants": it.get("variants", [])} for it in occ["items"]],
            }
    for pur in occasions_data.PURPOSES:
        if pur["slug"] == slug:
            res = {
                "slug": pur["slug"],
                "name": pur[name_key],
                "icon": pur["icon"],
                "items": [{"name": it[name_key], "category": it["category"], "variants": it.get("variants", [])} for it in pur["items"]],
            }
            if "categories" in pur:
                cat_key = "cat_hi" if lang == "hi" else "cat_en"
                idx = 1 if lang == "hi" else 0
                res["categories"] = [
                    {
                        "cat_slug": c["cat_slug"],
                        "cat_name": c[cat_key],
                        "icon": c["icon"],
                        "items": [{"name": pair[idx], "category": c["cat_slug"]} for pair in c["items"]],
                    }
                    for c in pur["categories"]
                ]
            return res
    return None

def search_autocomplete(query: str, lang: str = "en", limit: int = 15):
    return occasions_data.autocomplete(query, lang=lang, limit=limit)

# ── Checklists ──────────────────────────────────────────────────────────

def create_checklist(conn: sqlite3.Connection, user_id: int, slug: str, ctype: str = "occasion",
                     delivery_mode: str = "self"):
    data = get_occasion_items(slug)
    if not data:
        raise ValueError(f"Unknown occasion/purpose: {slug}")
    # Pre-check none
    checked = json.dumps([])
    conn.execute(
        """INSERT INTO user_checklists (user_id, slug, type, title_en, title_hi, checked_items, delivery_mode)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (user_id, slug, ctype, data["name"], data["name"], checked, delivery_mode)
    )
    conn.commit()
    cid = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    log_activity(conn, user_id, "checklist_created", f"{ctype}/{slug}")
    return {"id": cid, "slug": slug, "type": ctype, "items": data["items"]}

def update_checklist(conn: sqlite3.Connection, checklist_id: int, user_id: int,
                     checked_items: list, delivery_mode: str = None, notes: str = None):
    sets = ["checked_items = ?", "updated_at = datetime('now')"]
    params = [json.dumps(checked_items)]
    if delivery_mode is not None:
        sets.append("delivery_mode = ?")
        params.append(delivery_mode)
    if notes is not None:
        sets.append("notes = ?")
        params.append(notes)
    params.extend([checklist_id, user_id])
    conn.execute(f"UPDATE user_checklists SET {', '.join(sets)} WHERE id = ? AND user_id = ?", params)
    conn.commit()
    return {"ok": True}

def list_checklists(conn: sqlite3.Connection, user_id: int):
    rows = conn.execute(
        """SELECT id, slug, type, title_en, title_hi, checked_items, delivery_mode, notes, created_at, updated_at
           FROM user_checklists WHERE user_id = ? ORDER BY id DESC""",
        (user_id,)
    ).fetchall()
    return [{
        "id": r[0], "slug": r[1], "type": r[2], "title_en": r[3], "title_hi": r[4],
        "checked_items": json.loads(r[5] or "[]"), "delivery_mode": r[6],
        "notes": r[7], "created_at": r[8], "updated_at": r[9],
    } for r in rows]

def get_checklist(conn: sqlite3.Connection, checklist_id: int, user_id: int):
    row = conn.execute(
        """SELECT id, slug, type, title_en, title_hi, checked_items, delivery_mode, notes, created_at, updated_at
           FROM user_checklists WHERE id = ? AND user_id = ?""",
        (checklist_id, user_id)
    ).fetchone()
    if not row:
        return None
    cl = {
        "id": row[0], "slug": row[1], "type": row[2], "title_en": row[3], "title_hi": row[4],
        "checked_items": json.loads(row[5] or "[]"), "delivery_mode": row[6],
        "notes": row[7], "created_at": row[8], "updated_at": row[9],
    }
    # Attach full item list
    items_data = get_occasion_items(cl["slug"])
    cl["all_items"] = items_data["items"] if items_data else []
    return cl

# ── Customer Reviews & Ratings ──────────────────────────────────────────

def list_reviews(conn: sqlite3.Connection, limit: int = 50):
    rows = conn.execute(
        "SELECT id, reviewer_name, city, category, rating, title, comment, created_at FROM customer_reviews ORDER BY id DESC LIMIT ?",
        (limit,)
    ).fetchall()
    return [{
        "id": r[0], "reviewer_name": r[1], "city": r[2], "category": r[3],
        "rating": r[4], "title": r[5], "comment": r[6], "created_at": r[7],
    } for r in rows]

def add_review(conn: sqlite3.Connection, reviewer_name: str, city: str, category: str,
               rating: int, title: str, comment: str):
    r = max(1, min(5, int(rating)))
    if not reviewer_name.strip() or not title.strip() or not comment.strip():
        raise ValueError("Name, title, and review comment are required")
    conn.execute(
        "INSERT INTO customer_reviews (reviewer_name, city, category, rating, title, comment) VALUES (?, ?, ?, ?, ?, ?)",
        (reviewer_name.strip(), city.strip(), category.strip() or "General", r, title.strip(), comment.strip())
    )
    conn.commit()
    rid = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    return {"id": rid, "ok": True}
