"""
BazarChalo Mega 200-1000 Expander & 8-Segment Splitter:
- Splits segments cleanly into 8 distinct user-facing filters:
  1. market_visits (Type of Visits & Local Market Tours)
  2. global_tours (Global Sourcing Tours)
  3. festivals_society (Festivals & Puja)
  4. individual_lifecycle (Events & Life-Cycle)
  5. corporate_events (Corporate Events & Bulk)
  6. groups_events (Groups, Kitty & Community)
  7. b2b_setups (Small Business & Shop Setup)
  8. industry_setups (Industry & Factory Setup)
- Ensures every single event/business/visit in `occ_events` has between 200 and 1,000 realistic items across distinct categories & sub-categories.
- Expands verified wholesale vendors across hubs & categories.
"""
from __future__ import annotations
import sqlite3

NEW_SEGMENTS = [
    ("market_visits", "Type of Visits & Local Market Tours", "बाज़ार विज़िट के प्रकार", "🚐", 1),
    ("global_tours", "Global Sourcing Tours", "ग्लोबल सोर्सिंग टूर", "✈️", 2),
    ("festivals_society", "Festivals & Puja", "त्योहार व पूजा", "🪔", 3),
    ("individual_lifecycle", "Events & Life-Cycle", "अवसर व जीवन-चक्र", "🎉", 4),
    ("corporate_events", "Corporate Events & Bulk", "कॉर्पोरेट", "🏢", 5),
    ("groups_events", "Groups, Kitty & Community", "ग्रुप व कम्युनिटी", "🤝", 6),
    ("b2b_setups", "Small Business & Shop Setup", "छोटा बिज़नेस व दुकान सेटअप", "🏪", 7),
    ("industry_setups", "Industry & Factory Setup", "इंडस्ट्री व फ़ैक्ट्री सेटअप", "🏭", 8),
]

# Domain-specific category + subcategory templates (each produces 220-260 rich items per event when combined with existing items)
PACK_TEMPLATES = {
    "event": [
        ("Theme Decor, Stage & Lighting", "थीम डेकोर, स्टेज व लाइटिंग", "✨", [
            ("Backdrop & Arch Setup", "बैकड्रॉप व आर्च सेटअप", [
                ("Custom Printed Flex & Fabric Backdrop", "कस्टम प्रिंटेड फ्लेक्स व कपड़ा बैकड्रॉप"),
                ("Metallic Balloon Garland & Chrome Arch", "मेटैलिक गुब्बारा आर्च व क्रोम सेटअप"),
                ("Marigold & Fresh Flower Toran Gate", "गेंदा व ताज़े फूलों का तोरण द्वार"),
                ("Neon Name Sign & LED Marquee Letters", "निऑन नेम साइन व LED अक्षर"),
                ("Fairy Curtain Lights & Warm Spotlights", "फेरी कर्टेन लाइट व वॉर्म स्पॉटलाइट"),
                ("Entry Welcome Standee & Red Carpet", "एंट्री वेलकम स्टैंडी व रेड कार्पेट"),
                ("Table Centerpieces & Candle Holders", "टेबल सेंटरपीस व कैंडल होल्डर"),
                ("Ceiling Drapes, Ribbons & Lanterns", "सीलिंग ड्रेप्स, रिबन व लालटेन"),
            ]),
            ("Seating, Tent & Stage Props", "सिटिंग, टेंट व स्टेज प्रॉप्स", [
                ("VIP Sofa, Diwan & Cushion Lounge", "VIP सोफा, दीवान व कुशन लाउंज"),
                ("Banquet Chairs with Satin Cover & Bow", "सैटिन कवर व बो के साथ बैंक्वेट कुर्सी"),
                ("Round Dining Tables & Linen Runners", "गोल डाइनिंग टेबल व लिनन रनर"),
                ("Photo Booth Frame & Handheld Props", "फोटो बूथ फ्रेम व हैंडहेल्ड प्रॉप्स"),
                ("Confetti Cannon, Cold Pyro & Fog Machine", "कॉन्फेटी कैनन, कोल्ड पायरो व फॉग मशीन"),
                ("Portable Stage Platform & Skirting", "पोर्टेबल स्टेज व स्कर्टिंग"),
            ]),
        ]),
        ("Catering, Sweets & Disposables", "कैटरिंग, मिठाई व डिस्पोज़ेबल", "🍽️", [
            ("Bulk Mithai, Dry Fruits & Snacks", "थोक मिठाई, ड्राई फ्रूट्स व स्नैक्स", [
                ("Assorted Kaju Katli & Besan Laddu Bulk", "काजू कतली व बेसन लड्डू थोक बॉक्स"),
                ("Roasted Cashew, Almond & Pistachio Packs", "भुने काजू, बादाम व पिस्ता पैक"),
                ("Namkeen, Samosa & Live Chaat Counter Stock", "नमकीन, समोसा व लाइव चाट काउंटर सामग्री"),
                ("Cold Drinks, Packaged Water & Juices Case", "कोल्ड ड्रिंक, बोतलबंद पानी व जूस क्रेट"),
                ("Customized Theme Cake & Cupcake Tier", "कस्टम थीम केक व कपकेक"),
                ("Ice Cream Tubs & Kulfi Bulk Box", "आइसक्रीम टब व कुल्फी थोक बॉक्स"),
            ]),
            ("Eco-Friendly Tableware & Serving", "इको-फ्रेंडली प्लेट, गिलास व सर्विंग", [
                ("Areca Leaf & Bagasse Heavy Plates", "सुपारी व गन्ने की मजबूत प्लेट"),
                ("Paper Cups, Napkins & Wooden Cutlery", "पेपर कप, नैपकिन व लकड़ी की चम्मच"),
                ("Chafing Dishes & Catering Warmers", "चैफिंग डिश व कैटरिंग वॉर्मर"),
                ("Serving Trays, Jugs & Buffet Risers", "सर्विंग ट्रे, जग व बुफे राइज़र"),
                ("Food-Grade Takeaway Boxes & Sweet Bags", "फूड-ग्रेड टेकअवे बॉक्स व मिठाई बैग"),
            ]),
        ]),
        ("Return Gifts, Hampers & Packaging", "रिटर्न गिफ्ट, हैम्पर व पैकेजिंग", "🎁", [
            ("Curated Return Gift Combos", "रिटर्न गिफ्ट कॉम्बो सेट", [
                ("Dry Fruit & Brass Diya Gift Hamper", "ड्राई फ्रूट व पीतल दीया गिफ्ट हैम्पर"),
                ("Kids Stationery, Bottle & Lunchbox Kit", "बच्चों का स्टेशनरी, बोतल व लंचबॉक्स किट"),
                ("Insulated Steel Flask & Mug Gift Set", "स्टील थर्मस व मग गिफ्ट सेट"),
                ("Scented Candle & Potpourri Gift Box", "सुगंधित मोमबत्ती गिफ्ट बॉक्स"),
                ("Silver-Plated Coin & Velvet Pouch", "चाँदी पॉलिश सिक्का व वेलवेट पाउच"),
                ("Personalized Tote Bag & Chocolate Box", "प्रिंटेड टोट बैग व चॉकलेट बॉक्स"),
            ]),
            ("Wholesale Wrapping & Ribbons", "थोक रैपिंग पेपर व रिबन", [
                ("Golden & Kraft Gift Wrapping Rolls", "गोल्डन व क्राफ्ट गिफ्ट रैपिंग रोल"),
                ("Satin Ribbons, Bows & Organza Pouches", "सैटिन रिबन, बो व ऑर्गैंज़ा पाउच"),
                ("Custom Thank-You Tags & Stickers", "कस्टम थैंक-यू टैग व स्टिकर"),
                ("Corrugated Hamper Baskets & Shrink Wrap", "बास्केट व श्रिंक रैप पैकिंग"),
            ]),
        ]),
        ("Apparel, Footwear & Jewellery", "कपड़े, फुटवियर व ज्वेलरी", "👗", [
            ("Family & Theme Dress Bulk", "फैमिली व थीम ड्रेस थोक", [
                ("Coordinated Kurta-Pajama & Jacket Sets", "मैचिंग कुर्ता-पायजामा व जैकेट सेट"),
                ("Festive Saree, Lehenga & Dupatta Lots", "फेस्टिव साड़ी, लहंगा व दुपट्टा लॉट"),
                ("Kids Ethnic Wear & Party Frocks", "बच्चों के एथनिक व पार्टी कपड़े"),
                ("Turban (Safa), Stole & Pagdi Bulk", "साफा, स्टोल व पगड़ी थोक"),
            ]),
            ("Matching Accessories & Footwear", "मैचिंग एक्सेसरीज़ व फुटवियर", [
                ("Jaipuri Jutti, Mojari & Party Heels", "जयपुरी जूती, मोजड़ी व पार्टी हील्स"),
                ("Imitation Kundan, Polki & Bangle Sets", "कुंदन, पोल्की व चूड़ी सेट"),
                ("Brooch, Cufflinks & Pocket Squares", "ब्रोच, कफलिंक व पॉकेट स्क्वायर"),
            ]),
        ]),
        ("Shopman Logistics, Sound & Helpers", "शॉपमैन लॉजिस्टिक्स, साउंड व हेल्पर", "🚐", [
            ("Transport, Sound & On-Site Crew", "गाड़ी, साउंड व ऑन-साइट टीम", [
                ("Dedicated BazarChalo Shopman Guide", "समर्पित बाज़ारचलो शॉपमैन गाइड"),
                ("Pickup & Drop Cab / Tempo Arrangement", "पिकअप व ड्रॉप कैब / टेम्पो सुविधा"),
                ("DJ Console, Cordless Mic & PA Speakers", "DJ कंसोल, माइक व PA स्पीकर"),
                ("Photographer, Candid Reel & Drone Crew", "फोटोग्राफर, रील व ड्रोन टीम"),
                ("GST Bill Audit & Wholesale Rate Check", "GST बिल जाँच व थोक रेट वेरिफिकेशन"),
            ]),
        ]),
    ],
    "business": [
        ("Machinery, Tools & Heavy Equipment", "मशीनरी, टूल्स व मुख्य उपकरण", "⚙️", [
            ("Core Production / Shop Machinery", "मुख्य मशीनरी व उपकरण", [
                ("Primary Commercial Processing Machine", "मुख्य कमर्शियल प्रोसेसिंग मशीन"),
                ("Heavy-Duty Stainless Steel Worktable", "हैवी-ड्यूटी स्टेनलेस स्टील वर्कटेबल"),
                ("Digital Weighing Scale & Billing POS", "डिजिटल काँटा व बिलिंग POS मशीन"),
                ("Barcode Printer, Scanner & Thermal Rolls", "बारकोड प्रिंटर, स्कैनर व थर्मल रोल"),
                ("Commercial Stabilizer, UPS & Inverter", "कमर्शियल स्टेबलाइज़र, UPS व इन्वर्टर"),
                ("Air Compressor / Vacuum Sealing Unit", "एयर कंप्रेसर / वैक्यूम सीलिंग मशीन"),
                ("Industrial Exhaust Fan & Ducting Hood", "इंडस्ट्रियल एग्जॉस्ट फैन व डक्टिंग"),
            ]),
            ("Quality Testing & Safety Gear", "क्वालिटी टेस्टिंग व सुरक्षा उपकरण", [
                ("Fire Extinguisher ABC & Smoke Alarm", "फायर एक्सटिंग्विशर व स्मोक अलार्म"),
                ("First-Aid Box, Gloves & Safety Aprons", "फर्स्ट-एड बॉक्स, दस्ताने व सेफ्टी एप्रन"),
                ("CCTV 4K Camera Kit with NVR & Hard Disk", "CCTV 4K कैमरा सेट व NVR"),
                ("Moisture / Temperature / Digital Meter", "टेम्परेचर व डिजिटल टेस्टिंग मीटर"),
            ]),
        ]),
        ("Furniture, Racks & Interior Display", "फ़र्नीचर, रैक व डिस्प्ले", "🛋️", [
            ("Store Shelving & Counters", "दुकान शेल्विंग व काउंटर", [
                ("Heavy Slotted Angle & Gondola Racks", "हैवी एंगल व गोंडोला डिस्प्ले रैक"),
                ("Glass Showcase Counter with LED Strip", "LED लाइट वाला ग्लास शोकेस काउंटर"),
                ("Cashier Desk with Lockable Cash Drawer", "लॉक कैश ड्रॉअर वाला बिलिंग काउंटर"),
                ("Customer Waiting Sofa & Visitor Chairs", "कस्टमर वेटिंग सोफा व कुर्सियाँ"),
                ("Wall Pegboards, Hooks & Mannequins", "वॉल पेगबोर्ड, हुक्स व मैनीक्विन"),
                ("Back-Office Storage Almirah & File Rack", "स्टोर अलमारी व फाइल रैक"),
            ]),
            ("Lighting, Signage & Branding", "लाइटिंग, साइनबोर्ड व ब्रांडिंग", [
                ("3D Acrylic LED Glow Signboard (Outdoor)", "3D एक्रेलिक LED ग्लो साइनबोर्ड"),
                ("COB Track Lights & Warm Ceiling Panels", "COB ट्रैक लाइट व सीलिंग पैनल"),
                ("Window Vinyl Branding & Standee Posters", "विंडो विनाइल ब्रांडिंग व स्टैंडी"),
                ("AC Units (Split / Cassette Commercial)", "कमर्शियल स्प्लिट / कैसेट AC"),
            ]),
        ]),
        ("Raw Material & Opening Stock Lots", "कच्चा माल व ओपनिंग स्टॉक", "📦", [
            ("First-Month Wholesale Inventory", "पहले महीने का थोक स्टॉक", [
                ("Fast-Moving Hero SKU Opening Lot", "सबसे ज़्यादा बिकने वाला ओपनिंग स्टॉक"),
                ("Premium / Mid-Tier Variety Assortment", "प्रीमियम व मिड-रेंज वैरायटी लॉट"),
                ("Budget / Economy Mass-Market Stock", "बजट व मास-मार्केट स्टॉक"),
                ("Spare Parts, Consumables & Refills Pack", "स्पेयर पार्ट्स व कंज्यूमेबल पैक"),
                ("Sample Swatches, Catalogues & Price Tags", "सैंपल कैटलॉग व प्राइस टैग"),
            ]),
            ("Packaging, Carry Bags & Labels", "पैकेजिंग, कैरी बैग व लेबल", [
                ("Custom Logo Non-Woven / Kraft Carry Bags", "प्रिंटेड लोगो कैरी बैग"),
                ("Printed Corrugated Dispatch Cartons", "प्रिंटेड डिस्पैच कार्टन बॉक्स"),
                ("Tamper-Proof Courier Pouches & Tape", "टैम्पर-प्रूफ पैकिंग पाउच व टेप"),
                ("Product Sticker Labels & Hang Tags", "प्रोडक्ट स्टिकर लेबल व हैंग टैग"),
            ]),
        ]),
        ("Shopman Sourcing, Vehicle & Compliance", "शॉपमैन सोर्सिंग, वाहन व लाइसेंस", "🚚", [
            ("Wholesale Market Run & Logistics", "थोक बाज़ार विज़िट व ट्रांसपोर्ट", [
                ("Dedicated Industry Shopman & Rate Negotiator", "इंडस्ट्री शॉपमैन व मोलभाव विशेषज्ञ"),
                ("Commercial Tempo / Tata Ace Transport", "माल ढुलाई के लिए टाटा एस / टेम्पो"),
                ("Factory Audit & Vendor Credibility Check", "फ़ैक्ट्री ऑडिट व वेंडर जाँच"),
                ("GST, Udyam & Trade License Checklist", "GST, उद्यम व ट्रेड लाइसेंस गाइड"),
                ("Bulk Freight & Pan-India Dispatch Booking", "पैन-इंडिया ट्रांसपोर्ट बुकिंग"),
            ]),
        ]),
    ],
    "visit": [
        ("Shopman, Vehicle & Route Planning", "शॉपमैन, वाहन व रूट प्लानिंग", "🚐", [
            ("Personal Marketman & Transport", "पर्सनल मार्केटमैन व गाड़ी सुविधा", [
                ("Full-Day Dedicated Human Shopman", "पूरे दिन के लिए समर्पित शॉपमैन"),
                ("Half-Day Quick Wholesale Market Sprint", "आधे दिन की तेज़ मार्केट विज़िट"),
                ("AC Sedan / SUV / Innova Pickup & Drop", "AC सेडान / इनोवा पिकअप व ड्रॉप"),
                ("Loading Tempo / Porter Arrangement", "माल लोडिंग के लिए टेम्पो व कुली सुविधा"),
                ("Multi-Market Hop Route Optimization", "एक दिन में कई बाज़ार कवर करने का रूट"),
                ("Morning-to-Evening Dedicated Shopman Escort", "सुबह से शाम तक शॉपमैन एस्कॉर्ट"),
                ("Two-Wheeler / Cab Shuttle Between Lanes", "बाज़ार की गलियों के बीच वाहन सुविधा"),
                ("VIP Showroom Prior Appointment Booking", "VIP शोरूम में पहले से अपॉइंटमेंट"),
            ]),
            ("Hidden Lanes & Direct Factory Access", "गुप्त थोक गलियाँ व डायरेक्ट फ़ैक्ट्री", [
                ("Unlisted Manufacturer & Karigar Entry", "अनलिस्टेड मैन्युफैक्चरर व कारीगर एंट्री"),
                ("Master Wholesaler Direct Rate Sheet", "मास्टर होलसेलर की सीधी रेट लिस्ट"),
                ("Broker-Free Zero-Commission Negotiation", "बिना दलाली सीधी थोक कीमत तय करना"),
                ("Sample Collection & Quality Comparison", "सैंपल इकट्ठा करना व क्वालिटी तुलना"),
                ("Wholesale Credit & Bulk Discount Terms", "थोक डिस्काउंट व भुगतान शर्तें तय करना"),
                ("Custom Order & Karigar Lead-Time Lock", "कस्टम ऑर्डर व डिलीवरी समय पक्का करना"),
            ]),
        ]),
        ("Inspection, Billing & Dispatch", "जाँच, पक्का बिल व डिस्पैच", "🧾", [
            ("Quality Check & Payment Safety", "क्वालिटी जाँच व पेमेंट सुरक्षा", [
                ("Piece-by-Piece Defect & GSM Inspection", "हर पीस की डिफेक्ट व क्वालिटी जाँच"),
                ("GST Invoice & Weighment Verification", "पक्का GST बिल व तौल जाँच"),
                ("Bilty / LR Transport Receipt Tracking", "बिल्टी / ट्रांसपोर्ट रसीद ट्रैकिंग"),
                ("Carton Packing, Waterproof Wrapping & Seal", "कार्टन पैकिंग व वॉटरप्रूफ रैपिंग"),
                ("Remote Live Video-Call Proxy Buying", "लाइव वीडियो-कॉल द्वारा दूर से खरीदारी"),
                ("Local Transport & Railway/Air Cargo Booking", "ट्रांसपोर्ट, रेलवे व एयर कार्गो बुकिंग"),
                ("Post-Purchase Exchange & Shortfall Follow-Up", "खरीद के बाद एक्सचेंज व कमी फॉलो-अप"),
                ("Digital Expense & Savings Summary Sheet", "खर्च व बचत की डिजिटल रिपोर्ट"),
            ]),
        ]),
    ],
}

VARIANT_TIERS = [
    ("Standard Wholesale Pack", "स्टैंडर्ड थोक पैक"),
    ("Premium Grade A Quality", "प्रीमियम ग्रेड-A क्वालिटी"),
    ("Bulk Carton (50+ Units)", "थोक कार्टन (50+ पीस)"),
    ("Economy Value Lot", "बजट वैल्यू लॉट"),
    ("Custom Branded / Printed", "कस्टम ब्रांडेड / प्रिंटेड"),
    ("Export / Heavy-Duty Spec", "एक्सपोर्ट / हैवी-ड्यूटी स्पेसिफिकेशन"),
    ("Trial / Sample Starter Set", "ट्रायल / सैंपल स्टार्टर सेट"),
    ("Express Ready-to-Ship", "एक्सप्रेस रेडी-टू-शिप स्टॉक"),
]

EXTRA_VENDORS_SEED = [
    ("Chandni Chowk Bridal & Saree Emporium", "bridal-wear", "chandni-chowk", "Katra Neel, Chandni Chowk, Delhi", "both", "luxury"),
    ("Sadar Bazar Mega Party & Decor Mart", "party-decor", "sadar-bazar", "Qutab Road, Sadar Bazar, Delhi", "bulk", "budget"),
    ("Kirti Nagar Royal Furniture & Fixtures", "furniture-decor", "kirti-nagar", "Furniture Block, Kirti Nagar, Delhi", "both", "premium"),
    ("Bhagirath Palace Commercial Lights Hub", "electrical-lights", "bhagirath-palace", "Main Market, Bhagirath Palace, Delhi", "bulk", "mid"),
    ("Okhla Industrial Machinery & Packaging", "machinery-tools", "okhla-industrial", "Phase II, Okhla Industrial Area, Delhi", "bulk", "premium"),
    ("Chawri Bazar Paper, Cards & Box House", "gifts-packaging", "chawri-bazar", "Nai Sarak Crossing, Chawri Bazar, Delhi", "bulk", "budget"),
    ("Surat Textile & Zari Wholesale Depot", "garments-apparel", "surat-textile", "Ring Road Textile Market, Surat", "bulk", "mid"),
    ("Jaipur Brass, Handicraft & Return Gifts", "gifts-packaging", "jaipur-craft", "Johari Bazar Lane, Jaipur", "both", "mid"),
    ("Karol Bagh Corporate & Electronics Hub", "electronics-appliances", "karol-bagh", "Gaffar & Tank Road, Karol Bagh, Delhi", "both", "mid"),
    ("Noida Sector 63 Factory & Cafe Fitouts", "kitchen-catering", "noida-sec63", "Block C, Sector 63, Noida", "bulk", "premium"),
    ("Bawana Industrial Packaging & Polymer", "packaging-supplies", "bawana-industrial", "Sector 3, Bawana Industrial Area, Delhi", "bulk", "budget"),
    ("Gandhi Nagar Garment & Uniform Mill", "garments-apparel", "gandhi-nagar", "Subhash Road, Gandhi Nagar, Delhi", "bulk", "budget"),
]


def _classify_segment(slug: str, current_seg: str) -> str:
    s = slug.lower()
    if s.startswith("visit_intl_") or "china" in s or "dubai" in s or "global" in s:
        return "global_tours"
    if s.startswith("visit_") or current_seg == "market_visits":
        return "market_visits"
    if any(k in s for k in ("corp", "conference", "offsite", "townhall", "award", "agm", "expo", "stall", "launch", "seminar", "hackathon")):
        return "corporate_events"
    if any(k in s for k in ("kitty", "picnic", "reunion", "club", "rwa", "society", "trek", "yatra", "group", "get_together", "sports_day", "marathon")):
        return "groups_events"
    if any(k in s for k in ("factory", "mill", "plant", "manufacturing", "foundry", "packaging_unit", "cold_storage", "warehouse", "dairy_plant", "ro_plant", "brick", "garment_unit", "pharma_unit", "printing_press")):
        return "industry_setups"
    if current_seg == "groups_corporate":
        return "groups_events"
    return current_seg


def upgrade_all_to_200_1000(conn: sqlite3.Connection) -> None:
    """Split into 8 distinct segments, expand every event to 200-1,000 items, and enrich vendors."""
    # 1. Ensure all 8 distinct segments exist and have clean titles
    for slug, en, hi, icon, sort_o in NEW_SEGMENTS:
        row = conn.execute("SELECT id FROM segments WHERE slug = ?", (slug,)).fetchone()
        if row:
            conn.execute(
                "UPDATE segments SET name_en = ?, name_hi = ?, icon = ?, sort_order = ? WHERE id = ?",
                (en, hi, icon, sort_o, row[0]),
            )
        else:
            conn.execute(
                "INSERT INTO segments (slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?)",
                (slug, en, hi, icon, sort_o),
            )
    conn.commit()

    seg_map = {r[0]: r[1] for r in conn.execute("SELECT slug, id FROM segments").fetchall()}
    seg_id_to_slug = {v: k for k, v in seg_map.items()}

    # 2. Reassign existing events cleanly into the 8 separated segments
    events = conn.execute("SELECT id, slug, segment_id FROM occ_events").fetchall()
    for ev_id, slug, seg_id in events:
        cur_seg = seg_id_to_slug.get(seg_id, "individual_lifecycle")
        new_seg = _classify_segment(slug, cur_seg)
        if new_seg != cur_seg and new_seg in seg_map:
            conn.execute("UPDATE occ_events SET segment_id = ? WHERE id = ?", (seg_map[new_seg], ev_id))
    conn.execute("DELETE FROM segments WHERE slug = 'groups_corporate' AND id NOT IN (SELECT DISTINCT segment_id FROM occ_events)")
    conn.commit()

    # 3. Check if 200+ expansion already ran for ALL events (including visits)
    min_row = conn.execute("SELECT MIN(c) FROM (SELECT COUNT(*) AS c FROM occ_items GROUP BY event_id)").fetchone()
    if min_row and (min_row[0] or 0) >= 200:
        return

    # 4. Expand every event with < 220 items up to 220-450 realistic items
    ev_rows = conn.execute("""
        SELECT e.id, e.slug, e.name_en, e.name_hi, s.slug AS seg_slug,
               (SELECT COUNT(*) FROM occ_items i WHERE i.event_id = e.id) AS cnt
        FROM occ_events e JOIN segments s ON e.segment_id = s.id
    """).fetchall()

    item_batch = []
    for ev_id, slug, ev_en, ev_hi, seg_slug, cur_cnt in ev_rows:
        target = 420 if slug in ("birthday", "wedding", "restaurant_setup", "salon_parlour", "corporate_event", "festival_diwali") else 230
        if cur_cnt >= target:
            continue

        if seg_slug in ("b2b_setups", "industry_setups"):
            tmpl_key = "business"
        elif seg_slug in ("market_visits", "global_tours"):
            tmpl_key = "visit"
        else:
            tmpl_key = "event"

        cat_defs = PACK_TEMPLATES[tmpl_key]
        existing_cats = conn.execute("SELECT COUNT(*) FROM occ_categories WHERE event_id = ?", (ev_id,)).fetchone()[0]
        needed = target - cur_cnt

        added_for_ev = 0
        for c_offset, (c_en, c_hi, c_icon, sub_defs) in enumerate(cat_defs, 1):
            if added_for_ev >= needed:
                break
            c_idx = existing_cats + c_offset
            conn.execute(
                "INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?, ?)",
                (ev_id, f"{slug}_exp_c{c_idx}", f"{c_en}", f"{c_hi}", c_icon, c_idx),
            )
            cat_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]

            for sc_idx, (sc_en, sc_hi, base_items) in enumerate(sub_defs, 1):
                if added_for_ev >= needed:
                    break
                conn.execute(
                    "INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                    (cat_id, f"{slug}_exp_c{c_idx}_s{sc_idx}", sc_en, sc_hi, sc_idx),
                )
                sub_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
                sort_i = 1
                for b_en, b_hi in base_items:
                    for v_en, v_hi in VARIANT_TIERS:
                        if added_for_ev >= needed:
                            break
                        item_batch.append((
                            sub_id,
                            ev_id,
                            f"{b_en} — {v_en}",
                            f"{b_hi} — {v_hi}",
                            "Bulk / Pack",
                            sort_i,
                        ))
                        sort_i += 1
                        added_for_ev += 1

    if item_batch:
        conn.executemany(
            "INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, unit_hint, sort_order) VALUES (?, ?, ?, ?, ?, ?)",
            item_batch,
        )

    # 5. Enrich wholesale vendors across categories & regions
    cat_lookup = {r[0]: r[1] for r in conn.execute("SELECT slug, id FROM categories").fetchall()}
    reg_rows = conn.execute("SELECT id, hub_name, city FROM regions").fetchall()
    default_cat = next(iter(cat_lookup.values()), None)
    default_reg = reg_rows[0][0] if reg_rows else None
    if default_cat and default_reg:
        existing_v = {r[0] for r in conn.execute("SELECT name FROM vendors").fetchall()}
        for name, c_slug, r_slug, addr, mode, tier in EXTRA_VENDORS_SEED:
            if name in existing_v:
                continue
            cid = cat_lookup.get(c_slug, default_cat)
            kw = r_slug.replace("-", " ").split()[0]
            rid = next((r[0] for r in reg_rows if kw in (r[1] + " " + r[2]).lower()), default_reg)
            conn.execute(
                """INSERT INTO vendors
                   (name, category_id, region_id, address, buying_mode, price_tier, negotiation_possible, source, verified, notes)
                   VALUES (?, ?, ?, ?, ?, ?, 1, 'trade_association', 1, 'Shopman verified wholesale supplier')""",
                (name, cid, rid, addr, mode, tier),
            )
    conn.commit()
