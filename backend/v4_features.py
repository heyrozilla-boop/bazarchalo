"""
BazarChalo V4.1 — Vendor Checklist Mapping, Geo/Map Coordinates & SEO Settings.
"""
from __future__ import annotations
import json
import math
import sqlite3

V4_EXT_SCHEMA = """
CREATE TABLE IF NOT EXISTS vendor_item_map (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vendor_id INTEGER NOT NULL,
    event_slug TEXT NOT NULL,
    item_name TEXT NOT NULL,
    created_at TEXT DEFAULT (datetime('now')),
    UNIQUE(vendor_id, event_slug, item_name)
);

CREATE TABLE IF NOT EXISTS seo_settings (
    id INTEGER PRIMARY KEY CHECK(id = 1),
    meta_title TEXT DEFAULT 'BazarChalo.com | Guided Shopping & Pan-India Procurement Concierge',
    meta_description TEXT DEFAULT 'India complete shopping & B2B procurement concierge from needle to ship across 58 domestic and global hubs.',
    meta_keywords TEXT DEFAULT 'BazarChalo, Chandni Chowk bridal, wedding shopping tour, restaurant setup wholesale, industrial procurement India',
    ga_measurement_id TEXT DEFAULT '',
    whatsapp_number TEXT DEFAULT '+91-98110-00000',
    updated_at TEXT DEFAULT (datetime('now'))
);
"""

HUB_COORDS = {
    "delhi_ncr": (28.6139, 77.2090),
    "pan_india": (21.1458, 79.0882),
    "international": (25.2048, 55.2708),
}

CITY_COORDS = {
    "New Delhi": (28.6505, 77.2303),
    "Chandni Chowk": (28.6506, 77.2303),
    "Karol Bagh": (28.6514, 77.1907),
    "South Extension": (28.5682, 77.2205),
    "Gurugram": (28.4595, 77.0266),
    "Noida": (28.5355, 77.3910),
    "Surat": (21.1702, 72.8311),
    "Pune": (18.5204, 73.8567),
    "Ahmedabad": (23.0225, 72.5714),
    "Jaipur": (26.9124, 75.7873),
    "Mumbai": (19.0760, 72.8777),
    "Bhiwandi": (19.2813, 73.0483),
    "Ludhiana": (30.9010, 75.8573),
    "Moradabad": (28.8386, 78.7733),
    "Dubai": (25.2048, 55.2708),
    "Milan": (45.4642, 9.1900),
    "Bangkok": (13.7563, 100.5018),
    "Guangzhou": (23.1291, 113.2644),
}

def ensure_v4_ext_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(V4_EXT_SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM seo_settings").fetchone()[0] == 0:
        conn.execute("INSERT INTO seo_settings (id) VALUES (1)")
    # Seed initial vendor-item mappings for demo vendors if empty
    if conn.execute("SELECT COUNT(*) FROM vendor_item_map").fetchone()[0] == 0:
        vendors = conn.execute("SELECT id, name FROM vendors LIMIT 12").fetchall()
        sample_maps = [
            ("wedding", "Bridal Lehenga (Red / Velvet / Silk)"),
            ("wedding", "Kundan / Polki / Jadau Bridal Set"),
            ("restaurant_setup", "Commercial 2/3/4-Burner Gas Range"),
            ("restaurant_setup", "Full Dinner Plate (10-11 inch)"),
            ("restaurant_setup", "Tablespoon (Main Course Spoon)"),
            ("birthday", "Custom Theme Birthday Cake (Eggless/Regular)"),
            ("factory_manufacturing", "CNC Turning & VMC Machining Centers"),
        ]
        for idx, (vid, _) in enumerate(vendors):
            ev, it = sample_maps[idx % len(sample_maps)]
            conn.execute("INSERT OR IGNORE INTO vendor_item_map (vendor_id, event_slug, item_name) VALUES (?, ?, ?)", (vid, ev, it))
    conn.commit()

def set_vendor_checklist_items(conn: sqlite3.Connection, vendor_id: int, event_slug: str, item_names: list):
    conn.execute("DELETE FROM vendor_item_map WHERE vendor_id = ? AND event_slug = ?", (vendor_id, event_slug))
    for nm in item_names:
        conn.execute(
            "INSERT OR IGNORE INTO vendor_item_map (vendor_id, event_slug, item_name) VALUES (?, ?, ?)",
            (vendor_id, event_slug, nm),
        )
    conn.commit()
    return {"ok": True, "count": len(item_names)}

def get_vendor_checklist_items(conn: sqlite3.Connection, vendor_id: int):
    rows = conn.execute("SELECT event_slug, item_name FROM vendor_item_map WHERE vendor_id = ?", (vendor_id,)).fetchall()
    return [{"event_slug": r[0], "item_name": r[1]} for r in rows]

def match_vendors_for_event(conn: sqlite3.Connection, event_slug: str):
    rows = conn.execute("""
        SELECT v.id, v.name, v.city, v.buying_mode, v.rating, GROUP_CONCAT(m.item_name, ' | ')
        FROM vendor_item_map m
        JOIN vendors v ON v.id = m.vendor_id
        WHERE m.event_slug = ?
        GROUP BY v.id
    """, (event_slug,)).fetchall()
    return [{"id": r[0], "name": r[1], "city": r[2], "buying_mode": r[3], "rating": r[4], "matched_items": r[5]} for r in rows]

def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    return round(2 * r * math.asin(math.sqrt(a)), 1)

def get_map_points(conn: sqlite3.Connection, origin_lat: float = 28.6139, origin_lng: float = 77.2090):
    vendors = conn.execute("""
        SELECT v.id, v.name, v.city, v.buying_mode, v.rating, r.name AS hub_name, r.section
        FROM vendors v LEFT JOIN regions r ON v.region_id = r.id
        LIMIT 40
    """).fetchall()
    points = []
    for i, (vid, name, city, mode, rating, hub, sec) in enumerate(vendors):
        base = CITY_COORDS.get(city or "", CITY_COORDS.get(hub or "", HUB_COORDS.get(sec or "delhi_ncr", (28.6139, 77.2090))))
        # Slight deterministic offset so overlapping pins in same city are clickable
        lat = base[0] + ((i % 5) - 2) * 0.008
        lng = base[1] + (((i // 5) % 5) - 2) * 0.008
        dist = haversine_km(origin_lat, origin_lng, lat, lng)
        points.append({
            "id": vid, "name": name, "city": city or hub or "India",
            "buying_mode": mode, "rating": rating, "section": sec or "delhi_ncr",
            "lat": round(lat, 5), "lng": round(lng, 5), "distance_km": dist,
        })
    return points

def get_seo_settings(conn: sqlite3.Connection):
    row = conn.execute("SELECT meta_title, meta_description, meta_keywords, ga_measurement_id, whatsapp_number FROM seo_settings WHERE id = 1").fetchone()
    if not row:
        return {}
    return {
        "meta_title": row[0], "meta_description": row[1], "meta_keywords": row[2],
        "ga_measurement_id": row[3], "whatsapp_number": row[4],
    }

def update_seo_settings(conn: sqlite3.Connection, payload: dict):
    conn.execute("""
        UPDATE seo_settings
        SET meta_title = ?, meta_description = ?, meta_keywords = ?, ga_measurement_id = ?, whatsapp_number = ?, updated_at = datetime('now')
        WHERE id = 1
    """, (
        payload.get("meta_title", ""), payload.get("meta_description", ""),
        payload.get("meta_keywords", ""), payload.get("ga_measurement_id", ""),
        payload.get("whatsapp_number", "+91-98110-00000"),
    ))
    conn.commit()
    return get_seo_settings(conn)
