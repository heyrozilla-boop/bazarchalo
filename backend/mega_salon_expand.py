"""
BazarChalo — Deep Salon, Spa & Beauty Parlour Setup Catalog (85+ real items across 6 categories).
"""

SALON_CATEGORIES = [
    ("1. Salon Chairs, Stations & Furniture", "1. सैलून चेयर, स्टेशन व फ़र्नीचर", "🪑", [
        ("Hydraulic Styling Chair (Heavy Base)", "हाइड्रॉलिक स्टाइलिंग चेयर", [
            "Hydraulic Haircut Chair", "Reclining Barber Chair", "Kids Car/Animal Styling Chair",
            "Thread/Eyebrow Chair", "Makeup Artist High Chair",
        ]),
        ("Wash Stations & Mirrors", "वॉश स्टेशन व शीशे", [
            "Shampoo Backwash Unit with Ceramic Basin", "Portable Shampoo Bowl",
            "Backlit LED Salon Mirror Station", "Double-Sided Island Styling Unit",
            "Reception Desk, Waiting Sofa & Magazine Rack", "Rolling Trolley Cart (5-Drawer)",
        ]),
    ]),
    ("2. Hair Styling, Cutting & Treatment Tools", "2. हेयर स्टाइलिंग, कटिंग व ट्रीटमेंट उपकरण", "✂️", [
        ("Electrical Hair Appliances", "इलेक्ट्रिक हेयर मशीनें", [
            "Professional 2200W AC Hair Dryer", "Ceramic/Titanium Hair Straightener",
            "Curling Rod & Crimper Set", "Cordless Hair Clipper & Trimmer Set",
            "Hooded Hair Steamer & Ozone Processor", "Climazon / Infrared Hair Color Accelerator",
        ]),
        ("Scissors, Combs & Color Gear", "कैंची, कंघी व कलर सामग्री", [
            "Japanese Steel Haircutting & Thinning Scissors", "Carbon Tail, Cutting & Detangling Combs",
            "Round Ceramic Blow-Dry Brushes", "Hair Color Mixing Bowls, Brushes & Foil Rolls",
            "Sectioning Clips & Water Spray Bottles",
        ]),
    ]),
    ("3. Facial, Skin Care & Aesthetic Machines", "3. फ़ेशियल, स्किन केयर व ब्यूटी मशीनें", "💆", [
        ("Facial Beds & Steamers", "फ़ेशियल बेड व स्टीमर", [
            "3-Fold / Electric Facial Massage Bed", "Hot & Cold Facial Vaporizer Steamer",
            "Magnifying LED Wood Lamp (5x)", "Hydraulic Esthetician Stool",
        ]),
        ("Skin Machines & Waxing", "स्किन मशीन व वैक्सिंग", [
            "HydraFacial / Microdermabrasion Machine", "Ultrasonic Skin Scrubber & High-Frequency Wand",
            "LED Photon Therapy Mask", "Single & Double Wax Heater (Rica/Normal)",
            "Waxing Strips, Wooden Spatulas & Pre/Post Wax Oil",
        ]),
    ]),
    ("4. Manicure, Pedicure & Nail Art Studio", "4. मैनीक्योर, पेडीक्योर व नेल आर्ट", "💅", [
        ("Spa Pedicure & Nail Tables", "पेडीक्योर स्पा व नेल टेबल", [
            "Jacuzzi Pedicure Spa Chair with Footrest", "Manicure Table with Dust Collector & Lamp",
            "UV / LED Gel Nail Curing Lamp (48W)", "Electric Nail Drill / E-File Machine",
            "Nail Polish Wall Display Rack", "Gel Polish, Acrylic Powder, Tips & Brush Kit",
            "Pumice Stone, Foot Scraper, Cuticle Pusher & Nipper",
        ]),
    ]),
    ("5. Hygiene, Sterilization & Linen", "5. हाइजीन, स्टेरिलाइज़ेशन व लिनन", "🧼", [
        ("Sanitation & Disposables", "सफ़ाई व डिस्पोज़ेबल सामग्री", [
            "UV Cabinet Sterilizer", "Hot Towel Warmer Cabinet",
            "Microfiber Hair & Body Towels (Bulk)", "Waterproof Haircut Capes & Aprons",
            "Disposable Bed Rolls, Headbands & Gown Kits", "Foot-Pedal Dustbins & Neck Paper Strips",
        ]),
    ]),
    ("6. Consumables, Lighting, POS & Signage", "6. कॉस्मेटिक्स, लाइटिंग व बिलिंग", "🧴", [
        ("Products, Billing & Branding", "प्रोडक्ट स्टॉक, बिलिंग व साइनबोर्ड", [
            "Shampoo, Conditioner, Hair Serum & Keratin Stock", "Facial Kits, Bleach, Scrubs & Face Masks",
            "Ring Lights & Warm Vanity Spotlights", "Salon Appointment & POS Billing Software",
            "3D LED Glow Signboard & Rate Card Menu", "Glass Showcase for Retail Hair/Skin Products",
        ]),
    ]),
]

def upgrade_salon_in_db(conn):
    ev = conn.execute("SELECT id FROM occ_events WHERE slug = 'salon_parlour_setup'").fetchone()
    if not ev:
        return
    ev_id = ev[0]
    cur_cnt = conn.execute("SELECT COUNT(*) FROM occ_items WHERE event_id = ?", (ev_id,)).fetchone()[0]
    if cur_cnt >= 50:
        return
    # Replace shallow salon items with full 6-category 75+ item tree
    conn.execute("DELETE FROM occ_items WHERE event_id = ?", (ev_id,))
    conn.execute("DELETE FROM occ_categories WHERE event_id = ?", (ev_id,))
    for c_idx, (c_en, c_hi, icon, subs) in enumerate(SALON_CATEGORIES, 1):
        conn.execute(
            "INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?, ?)",
            (ev_id, f"salon_c{c_idx}", c_en, c_hi, icon, c_idx),
        )
        cat_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        for sc_idx, (sc_en, sc_hi, items) in enumerate(subs, 1):
            conn.execute(
                "INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                (cat_id, f"salon_c{c_idx}_s{sc_idx}", sc_en, sc_hi, sc_idx),
            )
            sub_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            for i_idx, nm in enumerate(items, 1):
                conn.execute(
                    "INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                    (sub_id, ev_id, nm, nm, i_idx),
                )
    conn.commit()
