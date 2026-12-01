"""V2 extensions: Phone OTP verification, messaging templates & gateways, and Shopman-approved vendor orders."""

from __future__ import annotations

import json
import re
import secrets
import smtplib
import sqlite3
import urllib.parse
import urllib.request
from email.message import EmailMessage
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent
V2_SCHEMA_PATH = ROOT / "schema" / "002_v2_features.sql"

DEFAULT_TEMPLATES: List[Dict[str, str]] = [
    {
        "template_key": "otp_verification",
        "channel": "sms",
        "title_en": "Phone OTP Verification",
        "title_hi": "फ़ोन ओटीपी सत्यापन",
        "subject_en": "BazarChalo OTP Code",
        "subject_hi": "बाज़ारचलो ओटीपी कोड",
        "body_en": "Your BazarChalo verification OTP is {otp}. Valid for 10 minutes. Never share this code with anyone.",
        "body_hi": "आपका बाज़ारचलो सत्यापन ओटीपी {otp} है। यह 10 मिनट तक मान्य है। इसे किसी के साथ साझा न करें।",
    },
    {
        "template_key": "welcome_registration",
        "channel": "all",
        "title_en": "Welcome Registration",
        "title_hi": "स्वागत पंजीकरण संदेश",
        "subject_en": "Welcome to BazarChalo, {name}",
        "subject_hi": "बाज़ारचलो में आपका स्वागत है, {name}",
        "body_en": "Welcome {name} (@{username})! Your BazarChalo account is active across Delhi-NCR, Pan-India & Global sourcing hubs.",
        "body_hi": "नमस्ते {name} (@{username})! आपका बाज़ारचलो खाता दिल्ली-एनसीआर, पैन-इंडिया और अंतरराष्ट्रीय बाज़ारों के लिए सक्रिय हो गया है।",
    },
    {
        "template_key": "shopman_assigned_tour",
        "channel": "whatsapp",
        "title_en": "Shopman Assigned & Guided Tour Update",
        "title_hi": "शॉपमैन असाइनमेंट और गाइडेड टूर अपडेट",
        "subject_en": "Your Guided Shopman is Assigned (#REQ-{request_id})",
        "subject_hi": "आपका गाइडेड शॉपमैन नियुक्त हो गया है (#REQ-{request_id})",
        "body_en": "Hello {name}, Shopman {shopman_name} has been assigned to your shopping tour (#REQ-{request_id}). Pickup: {pickup}. Vehicle: {vehicle}.",
        "body_hi": "नमस्ते {name}, आपके शॉपिंग टूर (#REQ-{request_id}) के लिए शॉपमैन {shopman_name} नियुक्त किए गए हैं। पिकअप: {pickup} | वाहन: {vehicle}।",
    },
    {
        "template_key": "vendor_order_pending_shopman",
        "channel": "whatsapp",
        "title_en": "Vendor Storefront Order (Awaiting Shopman Review)",
        "title_hi": "वेंडर स्टोरफ्रंट ऑर्डर (शॉपमैन समीक्षा लंबित)",
        "subject_en": "Order #{order_id} Awaiting Shopman Approval",
        "subject_hi": "ऑर्डर #{order_id} शॉपमैन स्वीकृति की प्रतीक्षा में",
        "body_en": "Order #{order_id} at {vendor_name} (INR {amount}) is logged. Online payment stays locked until your assigned Shopman inspects and unlocks payment.",
        "body_hi": "{vendor_name} पर आपका ऑर्डर #{order_id} (₹{amount}) दर्ज हो गया है। शॉपमैन द्वारा निरीक्षण और स्वीकृति के बाद ही ऑनलाइन भुगतान अनलॉक होगा।",
    },
    {
        "template_key": "shopman_payment_approved",
        "channel": "all",
        "title_en": "Shopman Approved Online Payment",
        "title_hi": "शॉपमैन द्वारा ऑनलाइन भुगतान अनलॉक",
        "subject_en": "Payment Unlocked for Order #{order_id}",
        "subject_hi": "ऑर्डर #{order_id} का ऑनलाइन भुगतान अनलॉक",
        "body_en": "Good news {name}! Your Shopman verified Order #{order_id} (INR {amount}) at {vendor_name}. Online payment is now unlocked in your Dashboard.",
        "body_hi": "शुभ सूचना {name}! आपके शॉपमैन ने {vendor_name} पर ऑर्डर #{order_id} (₹{amount}) सत्यापित कर दिया है। अब डैशबोर्ड से ऑनलाइन भुगतान किया जा सकता है।",
    },
    {
        "template_key": "bill_receipt_uploaded",
        "channel": "email",
        "title_en": "Official Bill Receipt Uploaded",
        "title_hi": "आधिकारिक बिल रसीद अपलोड सूचना",
        "subject_en": "New Receipt {bill_number} in Your Vault",
        "subject_hi": "आपके वॉल्ट में नई रसीद {bill_number} अपलोड हुई",
        "body_en": "Receipt {bill_number} for INR {amount} has been uploaded to your secure BazarChalo Receipts Vault for future reference & downloads.",
        "body_hi": "₹{amount} की रसीद {bill_number} आपके सुरक्षित बाज़ारचलो रसीद वॉल्ट में अपलोड कर दी गई है। आप इसे कभी भी डाउनलोड कर सकते हैं।",
    },
    {
        "template_key": "whatsapp_automated_welcome",
        "channel": "whatsapp",
        "title_en": "Automated WhatsApp Welcome Flow",
        "title_hi": "स्वचालित व्हाट्सऐप स्वागत संदेश",
        "subject_en": "WhatsApp Shopman Connected",
        "subject_hi": "व्हाट्सऐप शॉपमैन कनेक्टेड",
        "body_en": "Hi {name}! Reply with your shopping hub (Chandni Chowk, South Ex, Pan-India Industrial) and our team will match a Shopman immediately.",
        "body_hi": "नमस्ते {name}! अपना पसंदीदा बाज़ार लिखें (चाँदनी चौक, साउथ एक्स, पैन-इंडिया इंडस्ट्रियल), हमारी टीम तुरंत शॉपमैन से जोड़ेगी।",
    },
    {
        "template_key": "checklist_saved",
        "channel": "all",
        "title_en": "Shopping Checklist Saved",
        "title_hi": "शॉपिंग चेकलिस्ट सेव हुई",
        "subject_en": "Your BazarChalo Checklist: {event_name}",
        "subject_hi": "आपकी बाज़ारचलो चेकलिस्ट: {event_name}",
        "body_en": "Hi {name}, your checklist for {event_name} ({item_count} items, mode: {mode}) is saved. Our Shopman is ready whenever you want to visit or order.",
        "body_hi": "नमस्ते {name}, {event_name} ({item_count} आइटम, माध्यम: {mode}) की आपकी चेकलिस्ट सेव हो गई है। आपका शॉपमैन मदद के लिए तैयार है।",
    },
    {
        "template_key": "order_paid_confirmation",
        "channel": "all",
        "title_en": "Order Payment Confirmed",
        "title_hi": "ऑर्डर भुगतान पुष्टि",
        "subject_en": "Payment Confirmed for Order #{order_id}",
        "subject_hi": "ऑर्डर #{order_id} का भुगतान सफल रहा",
        "body_en": "Thank you {name}! Payment of INR {amount} for Order #{order_id} at {vendor_name} is confirmed. Dispatch & receipt tracking is active in your Dashboard.",
        "body_hi": "धन्यवाद {name}! {vendor_name} पर ऑर्डर #{order_id} के ₹{amount} का भुगतान सफल रहा। डिलीवरी और रसीद ट्रैकिंग डैशबोर्ड में देखें।",
    },
    {
        "template_key": "query_followup",
        "channel": "all",
        "title_en": "Query & History Follow-Up",
        "title_hi": "क्वेरी व हिस्ट्री फ़ॉलो-अप",
        "subject_en": "Update on Your BazarChalo Query",
        "subject_hi": "आपकी बाज़ारचलो क्वेरी पर अपडेट",
        "body_en": "Hi {name}, we logged your inquiry for {topic}. A dedicated BazarChalo Shopman can guide your market visit or bulk buying anytime.",
        "body_hi": "नमस्ते {name}, {topic} के लिए आपका अनुरोध दर्ज हो गया है। हमारा शॉपमैन किसी भी समय आपकी बाज़ार विज़िट या थोक ख़रीदारी में मदद कर सकता है।",
    },
]

DEMO_PRODUCTS: List[Tuple[str, str, str, int, int, int, str, str, str]] = [
    ("BC- Bridal-01", "Royal Zardosi Crimson Bridal Lehenga", "Festive Couture", 145000, 118000, 19, "piece", "19% OFF • Bridal Special", "/assets/hero_wedding_delhi.jpg"),
    ("BC-Jewel-02", "Kundan & Jadau 22K Bridal Choker Set", "Fine Jewellery", 210000, 178500, 15, "set", "15% OFF • Certified Hallmarked", "/assets/hero_wedding_delhi.jpg"),
    ("BC-Ind-03", "Precision 5-Axis CNC Valve Assembly", "Industrial Valves", 68000, 56900, 16, "lot", "16% OFF • Bulk Factory Rate", "/assets/hero_industrial_india.jpg"),
    ("BC-Ind-04", "Automated Stainless Packaging Conveyor", "Machinery", 425000, 382500, 10, "unit", "10% OFF • Pan-India Dispatch", "/assets/hero_industrial_india.jpg"),
    ("BC-Lux-05", "Alabaster & Brushed Brass Palazzo Chandelier", "Luxury Lighting", 84000, 71400, 15, "piece", "15% OFF • Villa Edition", "/assets/hero_luxury_global.jpg"),
    ("BC-Evt-06", "Grand Marigold & Crystal Pandal Arch Kit", "Event Decor", 54000, 44900, 17, "kit", "17% OFF • Mandap Series", "/assets/hero_events_pandal.jpg"),
    ("BC-Slk-07", "Kanjivaram Pure Zari Heritage Silk Saree", "Heritage Weaves", 48000, 39600, 18, "piece", "18% OFF • Weaver Direct", "/assets/vendor_showcase.jpg"),
    ("BC-Gft-08", "Boutique Trousseau Marble Gift Trunk (Set of 12)", "Wedding Gifts", 26000, 21450, 18, "set", "18% OFF • Family Pack", "/assets/vendor_showcase.jpg"),
]


def _normalize_phone(phone: str) -> str:
    digits = re.sub(r"\D+", "", (phone or "").strip())
    if len(digits) == 10:
        return "+91" + digits
    if digits:
        return "+" + digits
    return ""


def _ensure_column(conn: sqlite3.Connection, table: str, col: str, col_def: str) -> None:
    existing = {r["name"] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()}
    if col not in existing:
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {col_def};")


def ensure_v2_schema_and_seeds(conn: sqlite3.Connection) -> None:
    """Apply V2 tables/columns, seed default usernames, messaging templates & showcase storefront SKUs."""
    if V2_SCHEMA_PATH.is_file():
        conn.executescript(V2_SCHEMA_PATH.read_text(encoding="utf-8"))

    conn.execute("""
        CREATE TABLE IF NOT EXISTS user_notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
            role TEXT NOT NULL DEFAULT 'all',
            title TEXT NOT NULL,
            body TEXT NOT NULL,
            action_type TEXT NOT NULL DEFAULT 'system',
            is_read INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        );
    """)

    _ensure_column(conn, "users", "username", "TEXT NOT NULL DEFAULT ''")
    _ensure_column(conn, "users", "phone_verified", "INTEGER NOT NULL DEFAULT 0")
    conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username ON users(username) WHERE username != '';")

    _ensure_column(conn, "concierge_requests", "group_size", "INTEGER NOT NULL DEFAULT 2")
    _ensure_column(conn, "concierge_requests", "include_unlisted_shops", "INTEGER NOT NULL DEFAULT 1")
    _ensure_column(conn, "concierge_requests", "estimated_cost_inr", "INTEGER NOT NULL DEFAULT 1500")
    _ensure_column(conn, "vendor_products", "sale_price_inr", "REAL NOT NULL DEFAULT 0")
    _ensure_column(conn, "vendor_products", "discount_pct", "INTEGER NOT NULL DEFAULT 0")
    _ensure_column(conn, "vendor_products", "description", "TEXT NOT NULL DEFAULT ''")
    _ensure_column(conn, "vendor_products", "image_url", "TEXT NOT NULL DEFAULT ''")

    with conn:
        default_usernames = {
            "admin@bazarchalo.com": "superadmin",
            "shopman@bazarchalo.com": "shopman.rohan",
            "vendor@bazarchalo.com": "vendor.partner",
            "customer@bazarchalo.com": "customer.aarav",
        }
        for email, uname in default_usernames.items():
            conn.execute(
                "UPDATE users SET username = ? WHERE LOWER(email) = LOWER(?) AND (username IS NULL OR username = '')",
                (uname, email),
            )

        conn.execute("INSERT OR IGNORE INTO messaging_settings (id) VALUES (1);")
        for tpl in DEFAULT_TEMPLATES:
            conn.execute(
                """
                INSERT INTO message_templates (
                  template_key, channel, title_en, title_hi, subject_en, subject_hi, body_en, body_hi
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(template_key) DO NOTHING
                """,
                (
                    tpl["template_key"],
                    tpl["channel"],
                    tpl["title_en"],
                    tpl["title_hi"],
                    tpl["subject_en"],
                    tpl["subject_hi"],
                    tpl["body_en"],
                    tpl["body_hi"],
                ),
            )

        # Ensure every seeded vendor has curated storefront SKUs so Virtual Storefront is rich on click
        vendors = conn.execute("SELECT id FROM vendors ORDER BY id DESC").fetchall()
        for v_idx, v_row in enumerate(vendors):
            vid = v_row["id"]
            v_prod_count = conn.execute("SELECT COUNT(*) AS c FROM vendor_products WHERE vendor_id = ?", (vid,)).fetchone()["c"]
            if v_prod_count == 0:
                for offset in range(2):
                    sku, title, cat_lbl, mrp, sale, disc, unit, badge, img_url = DEMO_PRODUCTS[(v_idx * 2 + offset) % len(DEMO_PRODUCTS)]
                    unique_sku = f"{sku}-V{vid}"
                    conn.execute(
                        """
                        INSERT INTO vendor_products (
                          vendor_id, sku, title, price_inr, sale_price_inr, discount_pct,
                          unit, offer_badge, is_new_arrival, in_stock, description, image_url
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, 1, ?, ?)
                        """,
                        (vid, unique_sku, title, mrp, sale, disc, unit, badge, f"{cat_lbl} — curated BazarChalo certified showroom item.", img_url),
                    )
                    gal_exists = conn.execute(
                        "SELECT id FROM vendor_gallery WHERE vendor_id = ? AND file_path = ?",
                        (vid, img_url),
                    ).fetchone()
                    if not gal_exists:
                        conn.execute(
                            "INSERT INTO vendor_gallery (vendor_id, file_path, caption) VALUES (?, ?, ?)",
                            (vid, img_url, title),
                        )


class _SafeDict(dict):
    def __missing__(self, key: str) -> str:
        return "{" + key + "}"


def get_messaging_settings(conn: sqlite3.Connection, mask_secrets: bool = True) -> Dict[str, Any]:
    row = dict(conn.execute("SELECT * FROM messaging_settings WHERE id = 1").fetchone())
    if mask_secrets:
        row["has_sms_api_key"] = bool(row.get("sms_api_key"))
        row["has_whatsapp_token"] = bool(row.get("whatsapp_api_token"))
        row["has_email_api_key"] = bool(row.get("email_api_key"))
        row["sms_api_key"] = "••••" + row["sms_api_key"][-4:] if row.get("sms_api_key") else ""
        row["whatsapp_api_token"] = "••••" + row["whatsapp_api_token"][-4:] if row.get("whatsapp_api_token") else ""
        row["email_api_key"] = "••••" + row["email_api_key"][-4:] if row.get("email_api_key") else ""
    return row


def update_messaging_settings(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    current = dict(conn.execute("SELECT * FROM messaging_settings WHERE id = 1").fetchone())
    fields = [
        "sms_provider",
        "sms_api_key",
        "sms_sender_id",
        "dlt_entity_id",
        "whatsapp_provider",
        "whatsapp_api_token",
        "whatsapp_phone_number_id",
        "email_provider",
        "email_api_key",
        "from_email",
    ]
    updates: Dict[str, Any] = {}
    for f in fields:
        if f in data:
            val = str(data[f] or "").strip()
            # Ignore masked UI echo values
            if f in ("sms_api_key", "whatsapp_api_token", "email_api_key") and val.startswith("••••"):
                updates[f] = current[f]
            else:
                updates[f] = val
        else:
            updates[f] = current[f]

    with conn:
        conn.execute(
            """
            UPDATE messaging_settings SET
              sms_provider = ?, sms_api_key = ?, sms_sender_id = ?, dlt_entity_id = ?,
              whatsapp_provider = ?, whatsapp_api_token = ?, whatsapp_phone_number_id = ?,
              email_provider = ?, email_api_key = ?, from_email = ?, updated_at = datetime('now')
            WHERE id = 1
            """,
            tuple(updates[f] for f in fields),
        )
    return get_messaging_settings(conn, mask_secrets=True)


def list_message_templates(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    return [dict(r) for r in conn.execute("SELECT * FROM message_templates ORDER BY id ASC").fetchall()]


def upsert_message_template(conn: sqlite3.Connection, data: Dict[str, Any]) -> Dict[str, Any]:
    key = (data.get("template_key") or "").strip()
    if not key:
        raise ValueError("template_key is required")
    channel = (data.get("channel") or "all").strip()
    with conn:
        conn.execute(
            """
            INSERT INTO message_templates (template_key, channel, title_en, title_hi, subject_en, subject_hi, body_en, body_hi, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(template_key) DO UPDATE SET
              channel = excluded.channel,
              title_en = excluded.title_en,
              title_hi = excluded.title_hi,
              subject_en = excluded.subject_en,
              subject_hi = excluded.subject_hi,
              body_en = excluded.body_en,
              body_hi = excluded.body_hi,
              is_active = excluded.is_active,
              updated_at = datetime('now')
            """,
            (
                key,
                channel,
                (data.get("title_en") or key).strip(),
                (data.get("title_hi") or key).strip(),
                (data.get("subject_en") or "").strip(),
                (data.get("subject_hi") or "").strip(),
                (data.get("body_en") or "").strip(),
                (data.get("body_hi") or "").strip(),
                1 if data.get("is_active", 1) else 0,
            ),
        )
    return dict(conn.execute("SELECT * FROM message_templates WHERE template_key = ?", (key,)).fetchone())


def _dispatch_live_channel(channel: str, recipient: str, subject: str, body: str, settings: Dict[str, Any]) -> tuple[str, str]:
    """Dispatch notification via configured live SMS, WhatsApp, or Email gateway; never raises."""
    if not recipient:
        return "sandbox_preview", "skipped_no_recipient"

    try:
        if channel == "sms":
            prov = settings.get("sms_provider") or "none"
            key = settings.get("sms_api_key") or ""
            if prov in ("", "none") or not key:
                return "sandbox_preview", "queued_preview"
            if prov == "fast2sms":
                req = urllib.request.Request(
                    "https://www.fast2sms.com/dev/bulkV2",
                    data=json.dumps({"route": "q", "message": body[:160], "numbers": re.sub(r"\D+", "", recipient)[-10:]}).encode("utf-8"),
                    headers={"authorization": key, "Content-Type": "application/json"},
                    method="POST",
                )
                urllib.request.urlopen(req, timeout=6).read()
                return prov, "sent_live"
            if prov == "msg91":
                req = urllib.request.Request(
                    "https://control.msg91.com/api/v5/flow/",
                    data=json.dumps({"sender": settings.get("sms_sender_id") or "BZRCHL", "mobiles": re.sub(r"\D+", "", recipient), "VAR1": body[:160]}).encode("utf-8"),
                    headers={"authkey": key, "Content-Type": "application/json"},
                    method="POST",
                )
                urllib.request.urlopen(req, timeout=6).read()
                return prov, "sent_live"
            return prov, "ready_for_gateway"

        if channel == "whatsapp":
            prov = settings.get("whatsapp_provider") or "none"
            tok = settings.get("whatsapp_api_token") or ""
            if prov in ("", "none") or not tok:
                return "sandbox_preview", "queued_preview"
            if prov == "meta_cloud" and settings.get("whatsapp_phone_number_id"):
                pid = settings["whatsapp_phone_number_id"]
                req = urllib.request.Request(
                    f"https://graph.facebook.com/v19.0/{pid}/messages",
                    data=json.dumps({"messaging_product": "whatsapp", "to": re.sub(r"\D+", "", recipient), "type": "text", "text": {"body": body}}).encode("utf-8"),
                    headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                    method="POST",
                )
                urllib.request.urlopen(req, timeout=6).read()
                return prov, "sent_live"
            return prov, "ready_for_gateway"

        if channel == "email":
            prov = settings.get("email_provider") or "none"
            key = settings.get("email_api_key") or ""
            if prov in ("", "none") or not key or "@" not in recipient:
                return "sandbox_preview", "queued_preview"
            if prov == "resend":
                req = urllib.request.Request(
                    "https://api.resend.com/emails",
                    data=json.dumps({"from": settings.get("from_email") or "shopman@bazarchalo.com", "to": [recipient], "subject": subject, "text": body}).encode("utf-8"),
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    method="POST",
                )
                urllib.request.urlopen(req, timeout=6).read()
                return prov, "sent_live"
            if prov == "smtp" and settings.get("smtp_host"):
                msg = EmailMessage()
                msg["Subject"] = subject
                msg["From"] = settings.get("from_email") or "shopman@bazarchalo.com"
                msg["To"] = recipient
                msg.set_content(body)
                port = int(settings.get("smtp_port") or 587)
                with smtplib.SMTP(settings["smtp_host"], port, timeout=6) as srv:
                    srv.starttls()
                    srv.login(settings.get("smtp_user") or msg["From"], key)
                    srv.send_message(msg)
                return prov, "sent_live"
            return prov, "ready_for_gateway"
    except Exception as exc:
        return settings.get(f"{channel}_provider") or "gateway", f"failed:{str(exc)[:120]}"
    return "sandbox_preview", "queued_preview"


def trigger_template_message(
    conn: sqlite3.Connection,
    template_key: str,
    recipient: str,
    context: Optional[Dict[str, Any]] = None,
    lang: str = "en",
    channel_override: Optional[str] = None,
) -> Dict[str, Any]:
    """Render a configured template, dispatch live if gateway keys exist, and log into notification_outbox."""
    tpl = conn.execute("SELECT * FROM message_templates WHERE template_key = ? AND is_active = 1", (template_key,)).fetchone()
    if not tpl:
        raise ValueError(f"Unknown or inactive template: {template_key}")

    settings = dict(conn.execute("SELECT * FROM messaging_settings WHERE id = 1").fetchone())
    ctx = context or {}
    safe_ctx = _SafeDict(ctx)
    use_hi = lang == "hi"
    subj = (tpl["subject_hi"] if use_hi else tpl["subject_en"]).format_map(safe_ctx)
    body = (tpl["body_hi"] if use_hi else tpl["body_en"]).format_map(safe_ctx)
    req_channel = channel_override or tpl["channel"]

    channels = ["email", "whatsapp", "sms"] if req_channel == "all" else [req_channel]
    last_row: Optional[Dict[str, Any]] = None
    for ch in channels:
        target_rcpt = ctx.get("email_recipient") if ch == "email" and ctx.get("email_recipient") else (
            ctx.get("phone_recipient") if ch in ("sms", "whatsapp") and ctx.get("phone_recipient") else recipient
        )
        provider_used, status = _dispatch_live_channel(ch, str(target_rcpt or ""), subj, body, settings)
        with conn:
            cur = conn.execute(
                """
                INSERT INTO notification_outbox (template_key, channel, recipient, lang, subject, rendered_body, delivery_status, provider_used)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (template_key, ch, str(target_rcpt or ""), "hi" if use_hi else "en", subj, body, status, provider_used),
            )
            last_row = dict(conn.execute("SELECT * FROM notification_outbox WHERE id = ?", (cur.lastrowid,)).fetchone())
    return last_row or {}


def notify_all_channels(
    conn: sqlite3.Connection,
    template_key: str,
    user: Optional[Dict[str, Any]] = None,
    phone: str = "",
    email: str = "",
    context: Optional[Dict[str, Any]] = None,
    lang: str = "en",
    action_type: str = "system",
) -> None:
    """Send Email + WhatsApp + SMS outbox notifications and record an in-app notification for the user."""
    ctx = dict(context or {})
    u_email = email or (user.get("email") if user else "") or ""
    u_phone = phone or (user.get("phone") if user else "") or ""
    if u_email:
        ctx["email_recipient"] = u_email
    if u_phone:
        ctx["phone_recipient"] = u_phone
    rcpt = u_phone or u_email or "admin@bazarchalo.com"
    row = trigger_template_message(conn, template_key, rcpt, ctx, lang=lang, channel_override="all")
    if user and user.get("id"):
        with conn:
            conn.execute(
                "INSERT INTO user_notifications (user_id, role, title, body, action_type) VALUES (?, ?, ?, ?, ?)",
                (user["id"], user.get("role", "customer"), row.get("subject", template_key), row.get("rendered_body", ""), action_type),
            )


def list_user_notifications(conn: sqlite3.Connection, user_id: int, limit: int = 30) -> List[Dict[str, Any]]:
    rows = conn.execute(
        "SELECT * FROM user_notifications WHERE user_id = ? ORDER BY id DESC LIMIT ?",
        (user_id, limit),
    ).fetchall()
    return [dict(r) for r in rows]


def mark_notifications_read(conn: sqlite3.Connection, user_id: int) -> None:
    with conn:
        conn.execute("UPDATE user_notifications SET is_read = 1 WHERE user_id = ?", (user_id,))


def send_otp(conn: sqlite3.Connection, phone: str, purpose: str = "verify_phone", lang: str = "en") -> Dict[str, Any]:
    """Generate a 6-digit OTP, log templated SMS/WhatsApp message, and return sandbox code if no live API key set."""
    norm = _normalize_phone(phone)
    if len(re.sub(r"\D+", "", norm)) < 10:
        raise ValueError("Please enter a valid 10-digit mobile number")

    code = "".join(str(secrets.randbelow(10)) for _ in range(6))
    expires = (datetime.now(timezone.utc) + timedelta(minutes=10)).strftime("%Y-%m-%d %H:%M:%S")
    with conn:
        conn.execute(
            "INSERT INTO otp_codes (phone, code, purpose, expires_at) VALUES (?, ?, ?, ?)",
            (norm, code, purpose, expires),
        )

    outbox = trigger_template_message(
        conn,
        "otp_verification",
        norm,
        {"otp": code},
        lang=lang,
        channel_override="sms",
    )
    is_live = outbox["provider_used"] != "sandbox_preview"
    res: Dict[str, Any] = {
        "sent": True,
        "phone": norm,
        "expires_minutes": 10,
        "delivery_mode": "gateway_configured" if is_live else "sandbox_preview",
        "provider": outbox["provider_used"],
        "outbox_id": outbox["id"],
    }
    if not is_live:
        res["preview_otp"] = code
    return res


def verify_otp(conn: sqlite3.Connection, phone: str, code: str, user_id: Optional[int] = None) -> Dict[str, Any]:
    """Verify latest matching unverified non-expired OTP and mark user's phone verified."""
    norm = _normalize_phone(phone)
    clean_code = (code or "").strip()
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    row = conn.execute(
        """
        SELECT * FROM otp_codes
        WHERE phone = ? AND code = ? AND verified_at IS NULL AND expires_at >= ?
        ORDER BY id DESC LIMIT 1
        """,
        (norm, clean_code, now_str),
    ).fetchone()
    if not row:
        raise ValueError("Invalid or expired OTP code")

    with conn:
        conn.execute("UPDATE otp_codes SET verified_at = datetime('now') WHERE id = ?", (row["id"],))
        if user_id:
            conn.execute("UPDATE users SET phone = ?, phone_verified = 1 WHERE id = ?", (norm, int(user_id)))
        conn.execute("UPDATE users SET phone_verified = 1 WHERE phone = ? OR phone = ?", (norm, norm.replace("+91", "")))
    return {"verified": True, "phone": norm}


def create_customer_order(conn: sqlite3.Connection, customer_user_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
    """Create a vendor storefront order locked behind mandatory Shopman approval before payment."""
    vendor_id = int(data.get("vendor_id") or 0)
    items = data.get("items") or []
    if not vendor_id or not isinstance(items, list) or not items:
        raise ValueError("vendor_id and at least one product item are required")

    vendor = conn.execute("SELECT id, name FROM vendors WHERE id = ?", (vendor_id,)).fetchone()
    if not vendor:
        raise ValueError("Vendor not found")

    customer = conn.execute("SELECT id, full_name, phone, email FROM users WHERE id = ?", (int(customer_user_id),)).fetchone()
    if not customer:
        raise ValueError("Customer account not found")

    parsed_items = []
    total_mrp = 0
    total_net = 0
    for it in items:
        pid = int(it["product_id"])
        qty = max(1, int(it.get("qty") or 1))
        prod = conn.execute("SELECT * FROM vendor_products WHERE id = ? AND vendor_id = ?", (pid, vendor_id)).fetchone()
        if not prod:
            raise ValueError(f"Product #{pid} does not belong to vendor #{vendor_id}")
        unit_mrp = int(prod["price_inr"] or 0)
        sale = int(prod["sale_price_inr"]) if prod["sale_price_inr"] else unit_mrp
        disc_pct = int(prod["discount_pct"] or 0)
        line_total = sale * qty
        total_mrp += unit_mrp * qty
        total_net += line_total
        parsed_items.append((pid, prod["title"], qty, sale, disc_pct, line_total))

    discount_inr = max(0, total_mrp - total_net)
    req_id = int(data["request_id"]) if data.get("request_id") else None

    with conn:
        cur = conn.execute(
            """
            INSERT INTO customer_orders (
              customer_user_id, vendor_id, request_id, total_mrp_inr, total_net_inr,
              discount_inr, payment_gate, shopman_notes
            )
            VALUES (?, ?, ?, ?, ?, ?, 'pending_shopman_approval', ?)
            """,
            (int(customer_user_id), vendor_id, req_id, total_mrp, total_net, discount_inr, (data.get("notes") or "").strip()),
        )
        order_id = cur.lastrowid
        for pid, title, qty, unit_p, d_pct, l_tot in parsed_items:
            conn.execute(
                """
                INSERT INTO customer_order_items (order_id, product_id, product_title, qty, unit_price_inr, discount_pct, line_total_inr)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (order_id, pid, title, qty, unit_p, d_pct, l_tot),
            )

    recipient = customer["phone"] or customer["email"]
    if recipient:
        trigger_template_message(
            conn,
            "vendor_order_pending_shopman",
            recipient,
            {"order_id": order_id, "vendor_name": vendor["name"], "amount": total_net},
            lang=data.get("lang", "en"),
        )
    return get_order_by_id(conn, order_id)  # type: ignore[return-value]


def approve_order_payment(conn: sqlite3.Connection, order_id: int, approver_user: Dict[str, Any], notes: str = "") -> Dict[str, Any]:
    """Shopman or Super Admin inspects and unlocks online payment for a customer order."""
    if approver_user["role"] not in ("shop_manager", "super_admin"):
        raise PermissionError("Only an assigned Shop Manager or Super Admin can unlock online payment")
    order = conn.execute("SELECT * FROM customer_orders WHERE id = ?", (int(order_id),)).fetchone()
    if not order:
        raise ValueError("Order not found")
    with conn:
        conn.execute(
            """
            UPDATE customer_orders
            SET payment_gate = 'shopman_approved',
                assigned_manager_user_id = ?,
                shopman_notes = ?,
                approved_at = datetime('now')
            WHERE id = ?
            """,
            (approver_user["id"], notes.strip() or "Verified & cleared for online settlement by Shopman", int(order_id)),
        )
    updated = get_order_by_id(conn, int(order_id))
    assert updated is not None
    if updated.get("customer_phone") or updated.get("customer_email"):
        trigger_template_message(
            conn,
            "shopman_payment_approved",
            updated.get("customer_phone") or updated.get("customer_email"),
            {
                "name": updated.get("customer_name", "Customer"),
                "order_id": order_id,
                "amount": updated["total_net_inr"],
                "vendor_name": updated.get("vendor_name", "Partner Vendor"),
            },
        )
    return updated


def pay_approved_order(conn: sqlite3.Connection, order_id: int, customer_user_id: int) -> Dict[str, Any]:
    """Complete online settlement strictly AFTER Shopman approval."""
    order = conn.execute("SELECT * FROM customer_orders WHERE id = ?", (int(order_id),)).fetchone()
    if not order:
        raise ValueError("Order not found")
    if order["customer_user_id"] != int(customer_user_id):
        raise PermissionError("You can only pay for your own orders")
    if order["payment_gate"] != "shopman_approved":
        raise PermissionError(
            "Online payment is locked until your assigned Shopman inspects the items and unlocks payment."
        )
    with conn:
        conn.execute(
            "UPDATE customer_orders SET payment_gate = 'paid', paid_at = datetime('now') WHERE id = ?",
            (int(order_id),),
        )
    return get_order_by_id(conn, int(order_id))  # type: ignore[return-value]


def get_order_by_id(conn: sqlite3.Connection, order_id: int) -> Optional[Dict[str, Any]]:
    row = conn.execute(
        """
        SELECT o.*, v.name AS vendor_name, c.full_name AS customer_name, c.phone AS customer_phone, c.email AS customer_email,
               m.full_name AS manager_name
        FROM customer_orders o
        JOIN vendors v ON v.id = o.vendor_id
        JOIN users c ON c.id = o.customer_user_id
        LEFT JOIN users m ON m.id = o.assigned_manager_user_id
        WHERE o.id = ?
        """,
        (int(order_id),),
    ).fetchone()
    if not row:
        return None
    d = dict(row)
    d["items"] = [dict(r) for r in conn.execute("SELECT * FROM customer_order_items WHERE order_id = ?", (d["id"],)).fetchall()]
    return d


def list_orders_for_viewer(conn: sqlite3.Connection, viewer: Dict[str, Any]) -> List[Dict[str, Any]]:
    where = ""
    params: Tuple[Any, ...] = ()
    role = viewer["role"]
    if role == "customer":
        where = "WHERE o.customer_user_id = ?"
        params = (viewer["id"],)
    elif role == "vendor":
        if not viewer.get("vendor_id"):
            return []
        where = "WHERE o.vendor_id = ?"
        params = (viewer["vendor_id"],)
    rows = conn.execute(
        f"""
        SELECT o.*, v.name AS vendor_name, c.full_name AS customer_name, c.phone AS customer_phone, m.full_name AS manager_name
        FROM customer_orders o
        JOIN vendors v ON v.id = o.vendor_id
        JOIN users c ON c.id = o.customer_user_id
        LEFT JOIN users m ON m.id = o.assigned_manager_user_id
        {where}
        ORDER BY o.id DESC LIMIT 60
        """,
        params,
    ).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["items"] = [dict(i) for i in conn.execute("SELECT * FROM customer_order_items WHERE order_id = ?", (d["id"],)).fetchall()]
        out.append(d)
    return out
