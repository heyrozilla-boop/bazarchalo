"""
BazarChalo V4 — Scalable 5-Level Relational SQLite Hierarchy:
  segments -> occ_events -> occ_categories -> occ_subcategories -> occ_items
Supports millions of items with SQLite indexes, bilingual EN+HI, and Admin CRUD.
"""
from __future__ import annotations
import json
import sqlite3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend import occasions_data

V4_SCHEMA = """
CREATE TABLE IF NOT EXISTS segments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT UNIQUE NOT NULL,
    name_en TEXT NOT NULL,
    name_hi TEXT NOT NULL,
    icon TEXT DEFAULT '📁',
    sort_order INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS occ_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    segment_id INTEGER NOT NULL REFERENCES segments(id) ON DELETE CASCADE,
    slug TEXT UNIQUE NOT NULL,
    event_type TEXT DEFAULT 'occasion',
    name_en TEXT NOT NULL,
    name_hi TEXT NOT NULL,
    icon TEXT DEFAULT '📋',
    filters_json TEXT DEFAULT '{}',
    sort_order INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS occ_categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL REFERENCES occ_events(id) ON DELETE CASCADE,
    slug TEXT NOT NULL,
    name_en TEXT NOT NULL,
    name_hi TEXT NOT NULL,
    icon TEXT DEFAULT '📂',
    sort_order INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS occ_subcategories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL REFERENCES occ_categories(id) ON DELETE CASCADE,
    slug TEXT NOT NULL,
    name_en TEXT NOT NULL,
    name_hi TEXT NOT NULL,
    sort_order INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS occ_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subcategory_id INTEGER NOT NULL REFERENCES occ_subcategories(id) ON DELETE CASCADE,
    event_id INTEGER NOT NULL REFERENCES occ_events(id) ON DELETE CASCADE,
    name_en TEXT NOT NULL,
    name_hi TEXT NOT NULL,
    unit_hint TEXT DEFAULT '',
    sort_order INTEGER DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_occ_events_seg ON occ_events(segment_id);
CREATE INDEX IF NOT EXISTS idx_occ_cats_ev ON occ_categories(event_id);
CREATE INDEX IF NOT EXISTS idx_occ_subcats_cat ON occ_subcategories(category_id);
CREATE INDEX IF NOT EXISTS idx_occ_items_sub ON occ_items(subcategory_id);
CREATE INDEX IF NOT EXISTS idx_occ_items_ev ON occ_items(event_id);
CREATE INDEX IF NOT EXISTS idx_occ_items_en ON occ_items(name_en);
CREATE INDEX IF NOT EXISTS idx_occ_items_hi ON occ_items(name_hi);
"""

SEGMENTS_SEED = [
    ("individual_lifecycle", "Individual & Family Life-Cycle", "व्यक्तिगत व पारिवारिक जीवन-चक्र", "🧬", 1),
    ("festivals_society", "Festivals, Puja & Society", "त्योहार, पूजा व समाज", "🪔", 2),
    ("groups_corporate", "Groups, Kitty Party & Corporate", "ग्रुप, किटी पार्टी व कॉर्पोरेट", "🏢", 3),
    ("b2b_setups", "Business, Shop, School, Hospital & Industry", "दुकान, स्कूल, हॉस्पिटल व फ़ैक्ट्री सेटअप", "🏭", 4),
    ("market_visits", "Market Visits, Factory Audits & Global Tours", "मार्केट विज़िट, फ़ैक्ट्री व ग्लोबल टूर", "🚐", 5),
]

EVENT_TO_SEGMENT = {
    "baby_shower": "individual_lifecycle",
    "mundan": "individual_lifecycle",
    "birthday": "individual_lifecycle",
    "engagement": "individual_lifecycle",
    "wedding": "individual_lifecycle",
    "anniversary": "individual_lifecycle",
    "griha_pravesh": "individual_lifecycle",
    "retirement_party": "individual_lifecycle",
    "puja_hawan": "festivals_society",
    "festival_diwali": "festivals_society",
    "festival_holi": "festivals_society",
    "kitty_party": "groups_corporate",
    "get_together": "groups_corporate",
    "corporate_event": "groups_corporate",
    "corporate_gifting": "groups_corporate",
}

EXTRA_EVENTS = [
    # Individual Life-Cycle additions
    ("individual_lifecycle", "birth_naming", "occasion", "Birth & Naming Ceremony (नामकरण)", "जन्म व नामकरण संस्कार", "🍼", [
        ("1. Baby Essentials & Clothing", "1. शिशु कपड़े व ज़रूरी सामान", "👶", [
            ("Newborn Cotton & Silk Outfits", "नवजात सूती व सिल्क कपड़े", ["Soft Cotton Jhabla", "Festive Kurta/Frock", "Mittens & Booties", "Swaddle Cloth"]),
            ("Baby Cradle, Bedding & Mosquito Net", "पालना, बिस्तर व मच्छरदानी", ["Wooden Cradle", "Crib Mattress", "Mosquito Net"]),
        ]),
        ("2. Naming Puja & Celebration", "2. नामकरण पूजा व समारोह", "🙏", [
            ("Pandit Ji, Kundli & Puja Thali", "पंडित जी, कुंडली व पूजा थाली", ["Puja Thali", "Kalash & Coconut", "Havan Samagri"]),
            ("Sweets, Return Gifts & Silver Coin/Spoon", "मिठाई, रिटर्न गिफ्ट व चाँदी का सिक्का/चम्मच", ["Silver Spoon & Bowl", "Mithai Boxes", "Dry Fruit Hampers"]),
        ]),
    ]),
    ("individual_lifecycle", "haldi_mehendi_sangeet", "occasion", "Haldi, Mehendi & Ladies Sangeet", "हल्दी, मेहंदी व लेडीज़ संगीत", "🌼", [
        ("1. Haldi Ceremony", "1. हल्दी रस्म", "💛", [
            ("Yellow Outfits & Floral Jewellery", "पीले कपड़े व फूलों के गहने", ["Gota Patti Dupatta", "Floral Tiara & Earrings", "Yellow Kurta"]),
            ("Haldi Bowls, Urlis & Marigold Decor", "हल्दी बाउल, उरली व गेंदे की सजावट", ["Brass/Clay Bowls", "Rose & Marigold Garlands", "Haldi Backdrop"]),
        ]),
        ("2. Mehendi & Sangeet", "2. मेहंदी व लेडीज़ संगीत", "🌿", [
            ("Mehendi Artists & Organic Cones", "मेहंदी आर्टिस्ट व कोन", ["Bridal Mehendi", "Guest Mehendi Cones", "Mehendi Seating Cushion"]),
            ("Dholak, DJ, Dance Stage & Props", "ढोलक, DJ, डांस स्टेज व प्रॉप्स", ["Dholak & Mic", "Sangeet Stage Lighting", "Bangle Stall & Return Gifts"]),
        ]),
    ]),
    ("individual_lifecycle", "last_rites_shradh", "occasion", "Last Rites, Terahvi & Shradh Daan", "अंतिम संस्कार, तेरहवीं व श्राद्ध दान", "🕯️", [
        ("1. Antim Sanskar Samagri", "1. अंतिम संस्कार सामग्री", "🪔", [
            ("Complete Antim Sanskar Kit", "संपूर्ण अंतिम संस्कार किट", ["Bamboo Bier & White Cloth", "Ghee, Camphor, Sandalwood", "Earthen Pot & Gangajal"]),
        ]),
        ("2. Terahvi, Puja & Pandit Daan", "2. तेरहवीं, पूजा व पंडित दान सामग्री", "🙏", [
            ("Brahmin Bhoj & Daan Items", "ब्राह्मण भोज व दान सामग्री", ["Dhoti-Kurta & Gamcha", "Steel/Brass Utensils Set", "Umbrella, Footwear & Bedding", "Dry Ration & Dakshina Envelopes"]),
        ]),
    ]),
    # Groups & Corporate additions
    ("groups_corporate", "picnic_college_trip", "occasion", "Picnic, College Group & Music Fest", "पिकनिक, कॉलेज ग्रुप व म्यूज़िक फ़ेस्ट", "🚌", [
        ("1. Group Travel & Stay", "1. ग्रुप ट्रैवल व स्टे", "🚐", [
            ("AC Tempo Traveller / Volvo Bus", "AC टेम्पो ट्रैवलर / बस", ["12-Seater", "20-Seater", "45-Seater Volvo"]),
            ("Camping Tents, Sleeping Bags & Torches", "कैंपिंग टेंट, स्लीपिंग बैग व टॉर्च", ["4-Person Tent", "Portable Powerbank", "First-Aid Kit"]),
        ]),
        ("2. Games, Music & Food", "2. गेम्स, म्यूज़िक व भोजन", "🎸", [
            ("Portable Bluetooth Speaker & Mic", "पोर्टेबल स्पीकर व माइक", ["JBL/Partybox", "Cordless Mic"]),
            ("Disposable Plates, Coolers & Snacks", "डिस्पोज़ेबल प्लेट, आइस बॉक्स व स्नैक्स", ["Ice Box Cooler", "Paper Plates & Cups", "Barbeque Grill"]),
        ]),
    ]),
    # B2B Institutional Setups
    ("b2b_setups", "school_nursery_setup", "purpose", "School, Coaching & Nursery Setup", "स्कूल, कोचिंग व नर्सरी सेटअप", "🏫", [
        ("1. Classroom Furniture & Boards", "1. क्लासरूम फ़र्नीचर व बोर्ड", "🪑", [
            ("Student Desks & Benches (Nursery to 12th)", "स्टूडेंट डेस्क व बेंच", ["Play-School Colorful Chairs", "Dual Student Desk", "Teacher Table & Chair"]),
            ("Smart Interactive Boards & Whiteboards", "स्मार्ट बोर्ड व व्हाइटबोर्ड", ["75-inch Smart Panel", "Magnetic Whiteboard", "Notice Pin Board"]),
        ]),
        ("2. Lab, Library, Sports & Safety", "2. लैब, लाइब्रेरी, स्पोर्ट्स व सुरक्षा", "🔬", [
            ("Science Lab & Computer Lab Setup", "साइंस व कंप्यूटर लैब", ["Microscopes & Lab Glassware", "Desktop Computers & UPS", "Library Book Racks"]),
            ("Playground Swings, CCTV & School Bus", "झूले, CCTV व स्कूल बस", ["Kids Slide & Swing Set", "Biometric & CCTV", "Fire Extinguishers & First-Aid"]),
        ]),
    ]),
    ("b2b_setups", "hospital_medical_setup", "purpose", "Hospital, Clinic & Pharmacy Setup", "हॉस्पिटल, क्लिनिक व दवा दुकान सेटअप", "🏥", [
        ("1. Hospital Beds & Medical Furniture", "1. हॉस्पिटल बेड व मेडिकल फ़र्नीचर", "🛏️", [
            ("ICU, Semi-Fowler & General Ward Beds", "ICU व जनरल वार्ड बेड", ["5-Function Electric ICU Bed", "Semi-Fowler Bed", "IV Drip Stand & Bedside Locker"]),
            ("Wheelchairs, Stretchers & Waiting Benches", "व्हीलचेयर, स्ट्रेचर व वेटिंग बेंच", ["Folding Wheelchair", "Emergency Trolley Stretcher", "SS 3-Seater Waiting Chair"]),
        ]),
        ("2. Surgical, Diagnostic & Pharmacy", "2. सर्जिकल, जांच मशीन व मेडिकल स्टोर", "🩺", [
            ("Diagnostic & OT Equipment", "जांच व ऑपरेशन उपकरण", ["Multipara Patient Monitor", "Oxygen Concentrator & Cylinders", "Autoclave Sterilizer", "OT Shadowless Lamp"]),
            ("Pharmacy Racks, Vaccine Fridge & Billing", "दवा रैक, फ़्रिज व बिलिंग", ["Medical Glass Shelf Racks", "2-8°C Vaccine Refrigerator", "Pharma Billing Software"]),
        ]),
    ]),
]

# Extra 50+ Lights sub-categories for Restaurant Setup!
RESTAURANT_LIGHTS_SUBCATS = [
    ("Indoor Decorative Lights (20)", "इनडोर सजावटी लाइट्स (20)", [
        "Warm Filament Pendant Light", "Brass Dome Hanging Lamp", "Bamboo/Rattan Woven Pendant",
        "Glass Globe Cluster Chandelier", "Crystal Statement Chandelier", "Industrial Cage Pendant",
        "Wall Sconce Reading Lamp", "Picture/Artwork Accent Light", "LED Neon Custom Quote Sign",
        "Backlit Bar Shelf LED Strip", "Under-Counter Toe-Kick LED", "Cove Ceiling Warm Strip",
        "Table Cordless Rechargeable Lamp", "Candle-Effect LED Pillar Lamp", "Moroccan Perforated Lantern",
        "Paper/Fabric Drum Shade Lamp", "Linear Dining Table Chandelier", "Wood-Beam Hanging Light",
        "Vintage Edison Bulb Garland", "Dimmable Smart RGB Wall Washer",
    ]),
    ("Architectural & Kitchen Task Lights (18)", "आर्किटेक्चरल व किचन लाइट्स (18)", [
        "Track Spotlight (Adjustable Beam)", "Recessed COB Downlight (Warm 3000K)",
        "Recessed COB Downlight (Neutral 4000K)", "Surface-Mounted Cylinder Spot",
        "Kitchen Waterproof IP65 Batten Light", "Exhaust Hood Vapor-Proof Light",
        "Cold-Room Low-Temp LED Fixture", "Prep-Table High-CRI Task Light",
        "Magnetic Track Linear Light", "Pin-Spot Table Accent Light",
        "Restroom Mirror Backlit LED", "Corridor Motion-Sensor Downlight",
        "Staircase Step Recessed Light", "Cash Counter Overhead Task Bar",
        "Menu Board Gooseneck Spot", "Storage Room High-Lumen Tube",
        "Display Chiller Internal LED Strip", "Acoustic Panel Integrated LED",
    ]),
    ("Outdoor, Facade & Emergency Lights (14)", "आउटडोर, साइनबोर्ड व इमरजेंसी लाइट्स (14)", [
        "3D Signboard Frontlit/Backlit LED", "Outdoor Waterproof String Fairy Lights",
        "Garden Pathway Bollard Light", "Patio Umbrella Rib LED Light",
        "Building Facade Up-Down Wall Washer", "Tree Uplight Spike Spotlight",
        "Parking Area LED Floodlight", "Entrance Canopy Recessed Light",
        "Emergency Battery Backup Twin Spot", "Illuminated Green EXIT Sign",
        "Fire Exit Stairwell Bulkhead Light", "UV Insect-Catcher Blue Lamp",
        "Solar Garden Decorative Lamp", "Weatherproof Festoon Bulb String",
    ]),
]

def ensure_v4_schema_and_seed(conn: sqlite3.Connection) -> None:
    """Create 5-level SQLite hierarchy tables and seed if empty."""
    conn.executescript(V4_SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM segments").fetchone()[0] > 0:
        from backend import mega_salon_expand, mega_150_businesses, mega_100_occasions, mega_200_1000_expander
        mega_salon_expand.upgrade_salon_in_db(conn)
        _ensure_visits_segment(conn)
        mega_150_businesses.seed_150_businesses_in_db(conn)
        mega_100_occasions.seed_100_occasions_in_db(conn)
        mega_200_1000_expander.upgrade_all_to_200_1000(conn)
        return

    seg_ids = {}
    for slug, en, hi, icon, order in SEGMENTS_SEED:
        conn.execute(
            "INSERT INTO segments (slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?)",
            (slug, en, hi, icon, order),
        )
        seg_ids[slug] = conn.execute("SELECT last_insert_rowid()").fetchone()[0]

    def _insert_event(seg_slug, slug, ev_type, en, hi, icon, filters, order, cats):
        conn.execute(
            "INSERT INTO occ_events (segment_id, slug, event_type, name_en, name_hi, icon, filters_json, sort_order) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (seg_ids[seg_slug], slug, ev_type, en, hi, icon, json.dumps(filters or {}), order),
        )
        ev_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        for c_idx, c in enumerate(cats, 1):
            conn.execute(
                "INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?, ?)",
                (ev_id, c["cat_slug"], c["cat_en"], c["cat_hi"], c.get("icon", "📂"), c_idx),
            )
            cat_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            # Default subcategory = same as category, OR explicit subcategories
            if slug == "restaurant_setup" and c["cat_slug"] == "lighting_decor":
                for sc_idx, (sc_en, sc_hi, items_list) in enumerate(RESTAURANT_LIGHTS_SUBCATS, 1):
                    conn.execute(
                        "INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                        (cat_id, f"lights_{sc_idx}", sc_en, sc_hi, sc_idx),
                    )
                    sub_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
                    for i_idx, nm in enumerate(items_list, 1):
                        conn.execute(
                            "INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                            (sub_id, ev_id, nm, nm, i_idx),
                        )
            conn.execute(
                "INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                (cat_id, c["cat_slug"] + "_main", c["cat_en"], c["cat_hi"], 99),
            )
            sub_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            for i_idx, (i_en, i_hi) in enumerate(c["items"], 1):
                conn.execute(
                    "INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                    (sub_id, ev_id, i_en, i_hi, i_idx),
                )

    order_ctr = 1
    for occ in occasions_data.OCCASIONS:
        seg = EVENT_TO_SEGMENT.get(occ["slug"], "individual_lifecycle")
        _insert_event(seg, occ["slug"], "occasion", occ["name_en"], occ["name_hi"], occ["icon"], occ.get("filters"), order_ctr, occ.get("categories", []))
        order_ctr += 1

    for pur in occasions_data.PURPOSES:
        _insert_event("b2b_setups", pur["slug"], "purpose", pur["name_en"], pur["name_hi"], pur["icon"], {}, order_ctr, pur.get("categories", []))
        order_ctr += 1

    for seg_slug, slug, ev_type, en, hi, icon, cat_defs in EXTRA_EVENTS:
        conn.execute(
            "INSERT INTO occ_events (segment_id, slug, event_type, name_en, name_hi, icon, filters_json, sort_order) VALUES (?, ?, ?, ?, ?, ?, '{}', ?)",
            (seg_ids[seg_slug], slug, ev_type, en, hi, icon, order_ctr),
        )
        ev_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        order_ctr += 1
        for c_idx, (c_en, c_hi, c_icon, sub_defs) in enumerate(cat_defs, 1):
            conn.execute(
                "INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?, ?)",
                (ev_id, f"{slug}_c{c_idx}", c_en, c_hi, c_icon, c_idx),
            )
            cat_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            for sc_idx, (sc_en, sc_hi, items_list) in enumerate(sub_defs, 1):
                conn.execute(
                    "INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                    (cat_id, f"{slug}_c{c_idx}_s{sc_idx}", sc_en, sc_hi, sc_idx),
                )
                sub_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
                for i_idx, nm in enumerate(items_list, 1):
                    conn.execute(
                        "INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                        (sub_id, ev_id, nm, nm, i_idx),
                    )
    conn.commit()
    from backend import mega_salon_expand, mega_150_businesses, mega_100_occasions, mega_200_1000_expander
    mega_salon_expand.upgrade_salon_in_db(conn)
    _ensure_visits_segment(conn)
    mega_150_businesses.seed_150_businesses_in_db(conn)
    mega_100_occasions.seed_100_occasions_in_db(conn)
    mega_200_1000_expander.upgrade_all_to_200_1000(conn)

def get_hierarchy_stats(conn: sqlite3.Connection):
    return {
        "segments": conn.execute("SELECT COUNT(*) FROM segments").fetchone()[0],
        "events": conn.execute("SELECT COUNT(*) FROM occ_events").fetchone()[0],
        "categories": conn.execute("SELECT COUNT(*) FROM occ_categories").fetchone()[0],
        "subcategories": conn.execute("SELECT COUNT(*) FROM occ_subcategories").fetchone()[0],
        "items": conn.execute("SELECT COUNT(*) FROM occ_items").fetchone()[0],
    }

def list_segments(conn: sqlite3.Connection, lang: str = "en"):
    col = "name_hi" if lang == "hi" else "name_en"
    rows = conn.execute(f"""
        SELECT s.slug, s.{col}, s.icon, COUNT(e.id) AS ev_cnt
        FROM segments s LEFT JOIN occ_events e ON e.segment_id = s.id
        GROUP BY s.id ORDER BY s.sort_order
    """).fetchall()
    return [{"slug": r[0], "name": r[1], "icon": r[2], "event_count": r[3]} for r in rows]

def list_events(conn: sqlite3.Connection, segment_slug: str = "", lang: str = "en"):
    col = "name_hi" if lang == "hi" else "name_en"
    sql = f"""
        SELECT e.slug, e.event_type, e.{col}, e.icon, s.slug AS seg_slug,
               (SELECT COUNT(*) FROM occ_items i WHERE i.event_id = e.id) AS item_count
        FROM occ_events e JOIN segments s ON e.segment_id = s.id
    """
    params = []
    if segment_slug:
        sql += " WHERE s.slug = ?"
        params.append(segment_slug)
    sql += " ORDER BY e.sort_order"
    return [
        {"slug": r[0], "type": r[1], "name": r[2], "icon": r[3], "segment": r[4], "item_count": r[5]}
        for r in conn.execute(sql, params).fetchall()
    ]

def get_event_tree(conn: sqlite3.Connection, event_slug: str, lang: str = "en"):
    col = "name_hi" if lang == "hi" else "name_en"
    ev = conn.execute(f"SELECT id, slug, {col}, icon, filters_json FROM occ_events WHERE slug = ?", (event_slug,)).fetchone()
    if not ev:
        return None
    ev_id = ev[0]
    cats_rows = conn.execute(f"SELECT id, slug, {col}, icon FROM occ_categories WHERE event_id = ? ORDER BY sort_order", (ev_id,)).fetchall()
    categories = []
    flat_items = []
    for cid, cslug, cname, cicon in cats_rows:
        subs = conn.execute(f"SELECT id, slug, {col} FROM occ_subcategories WHERE category_id = ? ORDER BY sort_order", (cid,)).fetchall()
        cat_items = []
        subcategories = []
        for sid, sslug, sname in subs:
            its = conn.execute(f"SELECT id, {col} FROM occ_items WHERE subcategory_id = ? ORDER BY sort_order", (sid,)).fetchall()
            it_objs = [{"id": iid, "name": iname, "category": cslug} for iid, iname in its]
            subcategories.append({"sub_slug": sslug, "sub_name": sname, "items": it_objs})
            cat_items.extend(it_objs)
            flat_items.extend(it_objs)
        categories.append({
            "cat_slug": cslug, "cat_name": cname, "icon": cicon,
            "subcategories": subcategories, "items": cat_items,
        })
    return {
        "slug": ev[1], "name": ev[2], "icon": ev[3],
        "filters": json.loads(ev[4] or "{}"),
        "categories": categories, "items": flat_items,
    }

def sql_autocomplete(conn: sqlite3.Connection, query: str, lang: str = "en", limit: int = 15):
    q = f"%{query.strip()}%"
    if not query.strip():
        return []
    col = "name_hi" if lang == "hi" else "name_en"
    ev_rows = conn.execute(f"""
        SELECT e.slug, e.event_type, e.{col}, e.icon,
               (SELECT COUNT(*) FROM occ_items i WHERE i.event_id = e.id)
        FROM occ_events e WHERE e.name_en LIKE ? OR e.name_hi LIKE ? LIMIT 5
    """, (q, q)).fetchall()
    out = [{"label": r[2], "type": r[1], "context": f"{r[4]} items", "icon": r[3], "slug": r[0]} for r in ev_rows]
    it_rows = conn.execute(f"""
        SELECT i.{col}, e.event_type, e.{col}, e.icon, e.slug
        FROM occ_items i JOIN occ_events e ON i.event_id = e.id
        WHERE i.name_en LIKE ? OR i.name_hi LIKE ? LIMIT ?
    """, (q, q, limit)).fetchall()
    seen = {o["label"] for o in out}
    for r in it_rows:
        if r[0] not in seen:
            seen.add(r[0])
            out.append({"label": r[0], "type": r[1], "context": r[2], "icon": r[3], "slug": r[4]})
    return out[:limit]

VISIT_TYPES = [
    ("visit_delhi_bridal", "Delhi-NCR Bridal & Chandni Chowk Visit", "दिल्ली-एनसीआर शादी व चाँदनी चौक विज़िट", "👰"),
    ("visit_sadar_wholesale", "Sadar Bazar & Wholesale Lanes Visit", "सदर बाज़ार व थोक गली विज़िट", "🛍️"),
    ("visit_luxury_south_ex", "South Ex, Mehrauli & Designer Visit", "साउथ एक्स व डिज़ाइनर शोरूम विज़िट", "✨"),
    ("visit_furniture_kirti", "Kirti Nagar Furniture & Interior Visit", "कीर्ति नगर फ़र्नीचर व इंटीरियर विज़िट", "🛋️"),
    ("visit_electrical_bhagirath", "Bhagirath Palace Lights & Chawri Bazar Visit", "भागीरथ पैलेस लाइट व चावड़ी बाज़ार विज़िट", "💡"),
    ("visit_pan_india_factory", "Pan-India Factory & Machinery Visit", "पैन-इंडिया फ़ैक्ट्री व मशीनरी विज़िट", "🏭"),
    ("visit_surat_textile", "Surat Textile, Saree & Diamond Hub Visit", "सूरत कपड़ा, साड़ी व डायमंड हब विज़िट", "💎"),
    ("visit_moradabad_jaipur", "Moradabad Brass & Jaipur Craft Visit", "मुरादाबाद पीतल व जयपुर हैंडीक्राफ्ट विज़िट", "🏺"),
    ("visit_intl_china", "China (Guangzhou / Yiwu) Sourcing Visit", "चीन (गुआंगझोउ / ईवू) सोर्सिंग विज़िट", "🚢"),
    ("visit_intl_dubai_milan", "Dubai, Milan & Bangkok Luxury Tour", "दुबई, मिलान व बैंकॉक लग्ज़री टूर", "✈️"),
    ("visit_unlisted_hidden", "Unlisted Secret Wholesale Shops Visit", "अनलिस्टेड गुप्त थोक दुकान विज़िट", "🕵️"),
    ("visit_video_proxy", "Live Video-Call Proxy Shopping Visit", "लाइव वीडियो-कॉल प्रॉक्सी शॉपिंग विज़िट", "📱"),
]

def _ensure_visits_segment(conn: sqlite3.Connection) -> None:
    seg = conn.execute("SELECT id FROM segments WHERE slug = 'market_visits'").fetchone()
    if not seg:
        conn.execute("INSERT INTO segments (slug, name_en, name_hi, icon, sort_order) VALUES ('market_visits', 'Market Visits, Factory Audits & Global Tours', 'मार्केट विज़िट, फ़ैक्ट्री व ग्लोबल टूर', '🚐', 5)")
        seg_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    else:
        seg_id = seg[0]
    existing = {r[0] for r in conn.execute("SELECT slug FROM occ_events").fetchall()}
    for idx, (slug, en, hi, icon) in enumerate(VISIT_TYPES, 1):
        if slug in existing:
            continue
        conn.execute("INSERT INTO occ_events (segment_id, slug, event_type, name_en, name_hi, icon, filters_json, sort_order) VALUES (?, ?, 'visit', ?, ?, ?, '{}', ?)",
                     (seg_id, slug, en, hi, icon, 500 + idx))
        ev_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        conn.execute("INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, '1. Guided Visit & Helper Inclusion', '1. गाइडेड विज़िट व शॉपिंग हेल्पर सुविधाएँ', '🤝', 1)", (ev_id, f"{slug}_c1"))
        c1 = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        conn.execute("INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, 'Visit Services', 'विज़िट सेवाएँ', 1)", (c1, f"{slug}_s1"))
        s1 = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        for i_idx, (ien, ihi) in enumerate([
            ("Dedicated Human Shopping Helper (Shopman)", "समर्पित पर्सनल शॉपिंग हेल्पर (शॉपमैन)"),
            ("Direct Wholesale Price Negotiation", "सीधे थोक भाव पर पक्का मोलभाव"),
            ("Pickup & Drop Vehicle (Sedan / SUV / Tempo)", "पिकअप व ड्रॉप गाड़ी (सेडान / SUV / टेम्पो)"),
            ("Unlisted Hidden Wholesale Lanes Access", "अनलिस्टेड गुप्त थोक गलियों तक पहुँच"),
            ("Official Bill Verification & Digital Vault", "पक्के बिल की जाँच व डिजिटल वॉल्ट"),
        ], 1):
            conn.execute("INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)", (s1, ev_id, ien, ihi, i_idx))
    conn.commit()
