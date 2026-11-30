"""
BazarChalo — 150 Distinct Business & Shop Setups Generator.
Each business has 3 structured Categories (Store Fixtures & Furniture, Core Equipment & Stock,
Billing/Branding/Safety) with domain-specific items (EN + HI) stored in SQLite.
"""

COMMON_OPS_ITEMS = [
    ("Billing Counter, POS Machine & Barcode Scanner", "बिलिंग काउंटर, POS मशीन व बारकोड स्कैनर"),
    ("3D LED Fascia Signboard & Branding", "3D LED साइनबोर्ड व ब्रांडिंग"),
    ("CCTV Cameras, NVR & Wi-Fi", "CCTV कैमरे, NVR व वाई-फ़ाई"),
    ("Carry Bags, Packaging Boxes & Tape", "कैरी बैग, पैकेजिंग बॉक्स व टेप"),
    ("Fire Extinguisher, First-Aid & GST Display", "अग्निशामक, फ़र्स्ट-एड व GST बोर्ड"),
    ("Split AC / Ceiling Fans & LED Track Lights", "AC, पंखे व LED ट्रैक लाइट्स"),
]

# (slug, name_en, name_hi, icon, [domain_specific_items_en_hi])
BUSINESS_CATALOG = [
    # Food, Grocery & Spices (20)
    ("grocery_supermarket", "Grocery & Mini Supermarket Setup", "ग्रोसरी व मिनी सुपरमार्केट", "🛒", [
        ("Gondola Shelving Racks & End-Caps", "गोंडोला रैक व शेल्फ़"), ("Shopping Trolleys & Hand Baskets", "शॉपिंग ट्रॉली व बास्केट"),
        ("Visi Cooler & Deep Freezer", "विज़ी कूलर व डीप फ़्रीज़र"), ("Electronic Weighing Scale & Labeler", "डिजिटल तराज़ू व लेबल प्रिंटर"),
        ("Staples, Pulses, Oil & Packaged FMCG Stock", "दाल, चावल, तेल व FMCG स्टॉक"),
    ]),
    ("spice_masala_shop", "Spices, Dry Fruits & Masala Shop", "मसाला व ड्राई फ़्रूट दुकान", "🌶️", [
        ("Airtight Acrylic / Glass Spice Jars & Scoops", "एयरटाइट मसाला जार व स्कूप"), ("Commercial Masala Grinder / Pulverizer", "मसाला चक्की / ग्राइंडर"),
        ("Vacuum Pouch Sealer & Nitrogen Pack Machine", "वैक्यूम पाउच सीलिंग मशीन"), ("Whole Spices, Saffron & Dry Fruits Bulk Stock", "खड़े मसाले व ड्राई फ़्रूट थोक"),
    ]),
    ("bakery_cake_shop", "Bakery, Cake & Pastry Shop", "बेकरी व केक शॉप", "🥐", [
        ("Deck Oven & Rotary Rack Oven", "डेक व रोटरी ओवन"), ("Planetary Dough Mixer & Whisk", "प्लैनेटरी मिक्सर"),
        ("Curved Glass Cold Cake Display Counter", "ग्लास केक डिस्प्ले काउंटर"), ("Cake Turntables, Moulds, Nozzles & Boxes", "केक मोल्ड, नोज़ल व बॉक्स"),
    ]),
    ("sweet_mithai_shop", "Sweet (Mithai) & Namkeen Shop", "मिठाई व नमकीन दुकान", "🍬", [
        ("Khoa / Mawa Making Kadhai Machine", "मावा / खोया मशीन"), ("Glass Mithai Display Counters (Warm & Cold)", "मिठाई ग्लास काउंटर"),
        ("Namkeen Fryer, Sev Machine & Packaging", "नमकीन फ़्रायर व सेव मशीन"), ("Silver Vark, Sweet Boxes & Butter Paper", "मिठाई डिब्बे व बटर पेपर"),
    ]),
    ("dairy_milk_parlour", "Dairy, Paneer & Ice-Cream Parlour", "डेयरी व आइसक्रीम पार्लर", "🥛", [
        ("Bulk Milk Chiller & Cream Separator", "मिल्क चिलर व क्रीम सेपरेटर"), ("Paneer Press & Khoya Bhatti", "पनीर प्रेस मशीन"),
        ("Ice-Cream Scooping Freezer & Cone Dispenser", "आइसक्रीम फ़्रीज़र व कोन स्टैंड"), ("Milk Cans, Lactometer & Pouch Packing", "दूध केन व पैकिंग सामग्री"),
    ]),
    ("fruit_vegetable_mart", "Fresh Fruits & Vegetable Mart", "फल व सब्ज़ी मार्ट", "🥬", [
        ("Slanted Crates & Wooden/SS Produce Racks", "फल-सब्ज़ी डिस्प्ले रैक व क्रेट"), ("Mist Humidifier & Cold Display", "मिस्ट कूलर व कोल्ड डिस्प्ले"),
        ("Digital Hanging & Platform Weighing Scale", "डिजिटल तराज़ू"), ("Mesh Bags, Punnet Boxes & Cling Wrap", "नेट बैग व पैकिंग बॉक्स"),
    ]),
    ("tea_coffee_stall", "Tea, Chai & Kulhad Bar Setup", "चाय व कुल्हड़ बार सेटअप", "🫖", [
        ("SS Tea Boiler Urn & Induction Burners", "चाय बॉयलर व इंडक्शन"), ("Clay Kulhad Bulk Stock & Holders", "कुल्हड़ थोक व स्टैंड"),
        ("Snack Warmer Showcase (Samosa/Patties)", "समोसा/पैटीज़ वॉर्मर"), ("Tea Leaves, Masala & Paper Cups", "चाय पत्ती व पेपर कप"),
    ]),
    ("juice_smoothie_bar", "Fresh Juice & Shake Bar", "जूस व शेक बार", "🥤", [
        ("Cold-Press Juicer & Citrus Squeezer", "कोल्ड-प्रेस जूसर"), ("Heavy-Duty Smoothie Blender & Ice Crusher", "स्मूदी ब्लेंडर व आइस क्रशर"),
        ("Sugarcane Juice Machine (SS)", "गन्ना जूस मशीन"), ("PET Bottles, Straws & Fruit Display Rack", "बोतल, स्ट्रॉ व फल रैक"),
    ]),
    ("cloud_kitchen", "Cloud Kitchen / Tiffin Service", "क्लाउड किचन / टिफ़िन सर्विस", "🍱", [
        ("Commercial Gas Ranges & Exhaust Hood", "कमर्शियल गैस रेंज व चिमनी"), ("Under-Counter Chiller & Deep Freezer", "अंडर-काउंटर चिलर व फ़्रीज़र"),
        ("Meal Trays, Foil Containers & Sealing Machine", "मील ट्रे व फ़ॉइल पैकिंग"), ("Delivery Thermal Bags & KOT Printer", "डिलीवरी बैग व KOT प्रिंटर"),
    ]),
    ("fast_food_qsr", "Fast Food, Burger & Pizza QSR", "फ़ास्ट फ़ूड, बर्गर व पिज़्ज़ा शॉप", "🍕", [
        ("Pizza Oven, Griller & Deep Fryer", "पिज़्ज़ा ओवन, ग्रिलर व फ़्रायर"), ("Bain-Marie & Topping Chiller Counter", "टॉपिंग चिलर काउंटर"),
        ("Menu Lightbox Board & Order Token Display", "डिजिटल मेन्यू बोर्ड व टोकन"), ("Pizza Boxes, Burger Wraps & Tissue", "पिज़्ज़ा बॉक्स व रैपिंग पेपर"),
    ]),
    ("meat_fish_shop", "Hygienic Meat, Chicken & Fish Shop", "मीट, चिकन व फ़िश शॉप", "🍗", [
        ("SS Cutting Table & Bone Saw Machine", "SS कटिंग टेबल व कटर"), ("Glass-Front Chiller Display & Deep Freezer", "चिलर डिस्प्ले व फ़्रीज़र"),
        ("Vacuum Sealer & Tray Wrapping Machine", "वैक्यूम सीलर व ट्रे पैकिंग"), ("High-Pressure Washer & Fly Catcher", "हाई-प्रेशर वॉशर"),
    ]),
    ("organic_health_store", "Organic, Millets & Health Food Store", "ऑर्गेनिक व हेल्थ फ़ूड स्टोर", "🌾", [
        ("Wooden Eco-Display Racks & Bins", "वुडन डिस्प्ले रैक"), ("Cold-Pressed Oil Expeller (Mini)", "कोल्ड-प्रेस ऑयल मशीन"),
        ("Glass Jars, Kraft Pouches & Organic Stock", "क्राफ़्ट पाउच व ऑर्गेनिक स्टॉक"),
    ]),
    ("pan_mouth_freshener", "Paan, Mukhwas & Beverage Kiosk", "पान व मुखवास कियोस्क", "🌿", [
        ("Illuminated Glass Paan Counter", "ग्लास पान काउंटर"), ("Silver Bowls, Supari Cutter & Visi Cooler", "कटोरी, सरौता व कूलर"),
    ]),
    ("ice_factory_cold", "Ice Cube & Cold Storage Unit", "आइस फ़ैक्ट्री व कोल्ड स्टोरेज", "🧊", [
        ("Commercial Ice Cube / Flake Maker", "आइस क्यूब मेकर मशीन"), ("Insulated PUF Cold Room Panels & Compressor", "कोल्ड रूम पैनल व कंप्रेसर"),
    ]),
    ("water_ro_plant", "Mineral Water & RO Bottling Plant", "मिनरल वॉटर व RO प्लांट", "💧", [
        ("2000 LPH Commercial RO + UV + Ozonator", "कमर्शियल RO प्लांट"), ("20L Jar Washing, Filling & Capping Machine", "जार वॉशिंग व फ़िलिंग मशीन"),
    ]),
    ("flour_atta_chakki", "Flour Mill (Atta Chakki) & Oil Mill", "आटा चक्की व तेल मिल", "🌾", [
        ("Commercial Stone/Pulverizer Atta Chakki", "कमर्शियल आटा चक्की"), ("Mustard/Groundnut Oil Expeller & Filter", "तेल एक्सपेलर व फ़िल्टर"),
    ]),
    ("catering_business", "Outdoor Event Catering Business", "इवेंट कैटरिंग बिज़नेस", "🍛", [
        ("Chafing Dishes, Tandoor & Bulk Bhatti (50+)", "चेफ़िंग डिश, तंदूर व भट्टी"), ("1000+ Plates, Bowls, Spoons & Forks", "1000+ प्लेट, बाउल व चम्मच"),
        ("Insulated Hot Cases, Cambros & Serving Trolleys", "हॉट केस व सर्विंग ट्रॉली"), ("Waiter Uniforms & Loader Tempo", "वेटर यूनिफ़ॉर्म व लोडर टेम्पो"),
    ]),
    ("hotel_banquet", "Hotel, Resort & Banquet Hall Setup", "होटल, रिसॉर्ट व बैंक्वेट हॉल", "🏨", [
        ("Hotel Beds, Mattresses, Wardrobes & Linen", "होटल बेड, गद्दे व लिनन"), ("Banquet Chairs, Round Tables & Stage", "बैंक्वेट कुर्सियाँ व स्टेज"),
        ("Keycard Door Locks, Intercom & PMS Software", "कीकार्ड लॉक व होटल सॉफ़्टवेयर"), ("Commercial Laundry Washer & Dryer", "कमर्शियल लॉन्ड्री मशीन"),
    ]),
    ("pg_hostel_setup", "PG / Student Hostel Setup", "PG / छात्र हॉस्टल सेटअप", "🛏️", [
        ("Bunk / Single Beds, Study Desks & Almirahs", "बेड, स्टडी डेस्क व अलमारी"), ("Mess Dining Tables, Kitchen & Water Coolers", "मेस टेबल व वॉटर कूलर"),
        ("Biometric Entry, Wi-Fi & Washing Machines", "बायोमेट्रिक गेट व वॉशिंग मशीन"),
    ]),
    ("pet_food_store", "Pet Shop, Food & Grooming Parlour", "पेट शॉप व ग्रूमिंग पार्लर", "🐾", [
        ("Pet Food Display Racks & Storage Bins", "पेट फ़ूड रैक व बिन"), ("Grooming Tub, Dryer & Clippers", "ग्रूमिंग टब, ड्रायर व क्लिपर"),
        ("Cages, Leashes, Collars & Aquarium Tanks", "केज़, पट्टे व एक्वेरियम"),
    ]),

    # Fashion, Beauty, Jewellery & Lifestyle (20)
    ("cosmetics_beauty_store", "Beauty Products & Cosmetics Store", "ब्यूटी प्रोडक्ट व कॉस्मेटिक्स शॉप", "💄", [
        ("Backlit Glass Makeup & Lipstick Display Towers", "LED मेकअप डिस्प्ले टावर"), ("Tester Mirror Stations & Stools", "टेस्टर मिरर व स्टूल"),
        ("Skincare, Makeup, Perfume & Haircare Stock", "स्किनकेयर, मेकअप व परफ़्यूम स्टॉक"), ("Drawer Organizers & Velvet Trays", "ऑर्गनाइज़र ट्रे"),
    ]),
    ("bridal_boutique", "Bridal Lehenga & Designer Boutique", "ब्राइडल लहंगा व बुटीक", "👰", [
        ("Bridal Glass Showcases & Heavy Hangers", "ब्राइडल ग्लास शोकेस"), ("Industrial Sewing, Overlock & Embroidery Machines", "सिलाई व एम्ब्रॉयडरी मशीन"),
        ("Dress Forms (Mannequins), Cutting Table & Steam Iron", "पुतले, कटिंग टेबल व स्टीम आयरन"),
    ]),
    ("tailoring_alteration", "Menswear Tailoring & Bespoke Studio", "टेलरिंग व सूट स्टूडियो", "🪡", [
        ("Juki/Jack Lockstitch, Buttonhole & Overlock Machines", "सिलाई, काज-बटन व ओवरलॉक मशीन"), ("Steam Boiler Iron & Vacuum Press Table", "वैक्यूम प्रेस टेबल"),
        ("Suiting/Shirting Fabric Racks & Measurement Kit", "फ़ैब्रिक रैक व नाप किट"),
    ]),
    ("saree_ethnic_showroom", "Saree & Ethnic Wear Showroom", "साड़ी व एथनिक शोरूम", "🥻", [
        ("Padded Gaddi Seating & White Sheet Platforms", "गद्दी सीटिंग प्लेटफ़ॉर्म"), ("Saree Rolling/Polishing Machine & Wooden Boxes", "साड़ी पॉलिश व बॉक्स"),
        ("High-CRI Spotlights & Full-Length Mirrors", "स्पॉटलाइट व बड़े शीशे"),
    ]),
    ("kids_wear_store", "Kids Wear & Baby Products Store", "किड्स वियर व बेबी स्टोर", "🧸", [
        ("Child Mannequins, Colourful Racks & Toy Display", "किड्स पुतले व रंगीन रैक"), ("Strollers, Cribs, Diapers & Baby Apparel Stock", "स्ट्रॉलर, पालना व कपड़े"),
    ]),
    ("sportswear_gym_wear", "Sports Goods & Activewear Shop", "स्पोर्ट्स गुड्स व जिम वियर शॉप", "⚽", [
        ("Bat, Racket & Ball Wall Display Grids", "बैट, रैकेट व बॉल रैक"), ("Athletic Mannequins & Jersey Racks", "स्पोर्ट्स पुतले व जर्सी रैक"),
    ]),
    ("watch_eyewear_optical", "Optical, Sunglasses & Watch Store", "चश्मा (ऑप्टिकल) व घड़ी शॉप", "👓", [
        ("Lockable Eyewear Wall Rods & Mirror Columns", "चश्मा डिस्प्ले रॉड व मिरर"), ("Auto-Refractometer, Lensometer & Eye-Testing Chair", "आँख जांच मशीन व चेयर"),
        ("Lens Edger Machine & Ultrasonic Cleaner", "लेंस एडजर व क्लीनर"),
    ]),
    ("bags_luggage_store", "Bags, Luggage & Travel Gear Shop", "बैग, ट्रॉली व लगेज शॉप", "🧳", [
        ("Tiered Heavy-Duty Luggage Platforms", "लगेज डिस्प्ले प्लेटफ़ॉर्म"), ("Handbag Pegboards & Wallet Glass Counters", "हैंडबैग व पर्स काउंटर"),
    ]),
    ("imitation_jewellery", "Artificial / Imitation Jewellery & Bangles", "इमिटेशन ज्वेलरी व चूड़ी शॉप", "📿", [
        ("Rotating Necklace & Earring Display Stands", "घूमने वाले ज्वेलरी स्टैंड"), ("Bangle Rods & Velvet Cushion Trays", "चूड़ी रॉड व वेलवेट ट्रे"),
    ]),
    ("perfume_attar_boutique", "Perfume, Attar & Fragrance Bar", "परफ़्यूम व इत्र बुटीक", "🧴", [
        ("Backlit Glass Fragrance Shelves", "ग्लास परफ़्यूम शेल्फ़"), ("Decanting Pipettes, Atomizers & Gift Boxes", "एटमाइज़र व गिफ्ट बॉक्स"),
    ]),
    ("lingerie_innerwear", "Innerwear & Loungewear Store", "इनरवियर व लाउंजवियर शॉप", "🧦", [
        ("Drawer Partition Cabinets & Peg Walls", "पार्टीशन कैबिनेट"), ("Trial Room & Discreet Packaging", "ट्रायल रूम व पैकेजिंग"),
    ]),
    ("laundry_dryclean", "Dry Cleaning & Steam Laundry Shop", "ड्राई क्लीनिंग व लॉन्ड्री शॉप", "🧺", [
        ("Commercial Washer-Extractor & Tumble Dryer", "कमर्शियल वॉशर व ड्रायर"), ("Hydro-Carbon Dry Clean Machine & Spotting Table", "ड्राई क्लीन मशीन"),
        ("Steam Ironing Table & Garment Conveyor Rack", "स्टीम प्रेस व हैंगर रैक"),
    ]),
    ("footwear_repair_care", "Sneaker Care & Leather Repair Studio", "स्नीकर केयर व लेदर रिपेयर", "👞", [
        ("Shoe Patcher Sewing Machine & Sole Press", "सोल प्रेस व सिलाई मशीन"), ("Steam Cleaner, Ozone Deodorizer & Brushes", "स्टीम क्लीनर व ओज़ोन मशीन"),
    ]),
    ("gift_novelty_shop", "Gifts, Toys & Novelty Store", "गिफ्ट, खिलौने व नॉवेल्टी शॉप", "🎁", [
        ("Glass Shelving & Birthday/Festive Impulse Racks", "ग्लास शेल्फ़ व गिफ्ट रैक"), ("Gift Wrapping Counter, Ribbons & Greeting Cards", "गिफ्ट रैपिंग काउंटर"),
    ]),
    ("flower_bouquet_shop", "Florist & Bouquet Studio", "फूल व बुके स्टूडियो", "💐", [
        ("Glass Floral Chiller (Cooler)", "फ़्लावर चिलर फ़्रिज"), ("Oasis Foam, Wrapping Sheets, Ribbons & Vases", "ओएसिस फ़ोम, रैप व गुलदस्ते"),
    ]),
    ("tattoo_piercing_studio", "Tattoo & Piercing Studio", "टैटू व पियर्सिंग स्टूडियो", "🎨", [
        ("Hydraulic Tattoo Chair & Armrest", "टैटू चेयर व आर्मरेस्ट"), ("Autoclave Sterilizer, Tattoo Machines & Inks", "स्टेरिलाइज़र, मशीन व इंक"),
    ]),
    ("bridal_makeup_academy", "Makeup Academy & Studio", "मेकअप एकेडमी व स्टूडियो", "💋", [
        ("Hollywood Vanity Mirror Stations & Ring Lights", "वैनिटी मिरर व रिंग लाइट"), ("Airbrush Compressor, Pro Makeup Kits & Brushes", "एयरब्रश व प्रो मेकअप किट"),
    ]),
    ("spa_ayurveda_center", "Ayurvedic Spa & Wellness Center", "आयुर्वेदिक स्पा व वेलनेस सेंटर", "🧘", [
        ("Shirodhara Wooden Dhroni & Steam Bath Box", "शिरोधारा द्रोणी व स्टीम बॉक्स"), ("Massage Tables, Herbal Oils & Diffusers", "मसाज टेबल व हर्बल ऑयल"),
    ]),
    ("textile_wholesale_gaddi", "Wholesale Cloth / Fabric Trading Shop", "थोक कपड़ा व्यापार दुकान", "🧵", [
        ("White Gaddi Mattress Seating & Bolsters", "सफ़ेद गद्दी व तकिए"), ("Fabric Roll Inspection & Cutting Table", "थान कटिंग टेबल"),
    ]),
    ("leather_goods_shop", "Leather Belts, Wallets & Jackets Shop", "लेदर जैकेट, बेल्ट व पर्स शॉप", "🧥", [
        ("Wooden Wall Pegs & Spotlit Jacket Racks", "जैकेट रैक व लेदर स्टैंड"), ("Belt & Wallet Tiered Acrylic Displays", "बेल्ट व पर्स डिस्प्ले"),
    ]),

    # Health, Education & Professional Offices (20)
    ("pharmacy_medical", "Pharmacy / Chemist Store Setup", "मेडिकल स्टोर / फ़ार्मेसी", "💊", [
        ("Pigeonhole Medicine Drawer Racks", "दवा दराज़ रैक"), ("2-8°C Vaccine & Insulin Refrigerator", "वैक्सीन फ़्रिज"),
        ("Pharma Batch/Expiry Billing Software", "फ़ार्मा बिलिंग सॉफ़्टवेयर"),
    ]),
    ("diagnostic_pathology", "Pathology & Diagnostic Lab Setup", "पैथोलॉजी व जांच लैब", "🔬", [
        ("Biochemistry Analyzer, CBC Hematology & Centrifuge", "CBC व बायोकेमिस्ट्री मशीन"), ("Phlebotomy Chair, Microscope & Cold Storage", "सैंपल चेयर व माइक्रोस्कोप"),
    ]),
    ("dental_clinic", "Dental Clinic Setup", "डेंटल क्लिनिक सेटअप", "🦷", [
        ("Hydraulic Dental Chair with LED Light & Scaler", "डेंटल चेयर यूनिट"), ("Dental X-Ray (RVG), Autoclave & Compressor", "डेंटल एक्स-रे व ऑटोक्लेव"),
    ]),
    ("physiotherapy_clinic", "Physiotherapy & Rehab Clinic", "फ़िज़ियोथेरेपी क्लिनिक", "🩻", [
        ("IFT, TENS, Ultrasound & Traction Unit", "IFT, TENS व ट्रैक्शन मशीन"), ("Treatment Couches, Parallel Bars & Exercise Gear", "ट्रीटमेंट बेड व एक्सरसाइज़ सेट"),
    ]),
    ("veterinary_clinic", "Veterinary Clinic Setup", "पशु चिकित्सालय / वेट क्लिनिक", "🐕", [
        ("SS Examination Table & Surgery Lamp", "SS जांच टेबल व OT लाइट"), ("Animal Weighing Scale, Kennels & Vaccines", "पशु तराज़ू व केनल"),
    ]),
    ("coaching_institute", "Coaching Center & Computer Institute", "कोचिंग व कंप्यूटर इंस्टीट्यूट", "🎓", [
        ("Student Tablet-Arm Chairs & Podium", "छात्र कुर्सियाँ व पोडियम"), ("Interactive Flat Panel (75\") / Projector & Mic", "स्मार्ट बोर्ड व प्रोजेक्टर"),
        ("20+ Desktop PCs, Networking & Server UPS", "कंप्यूटर लैब व UPS"),
    ]),
    ("play_school_daycare", "Play School, Creche & Daycare", "प्ले स्कूल व डे-केयर", "🎠", [
        ("Non-Toxic Kids Tables, Chairs & Foam Mats", "किड्स फ़र्नीचर व फ़ोम मैट"), ("Indoor Slides, Ball Pool, Montessori Toys & CCTV", "स्लाइड्स, बॉल पूल व खिलौने"),
    ]),
    ("library_reading_room", "24x7 Study Library & Reading Room", "स्टडी लाइब्रेरी व रीडिंग रूम", "📖", [
        ("Partitioned Study Cubicles with Desk Lamps & Sockets", "स्टडी केबिन, लैंप व प्लग"), ("Ergonomic Mesh Chairs, Lockers & Silent AC", "कुर्सियाँ, लॉकर व AC"),
    ]),
    ("coworking_space", "Coworking Space & Shared Office", "को-वर्किंग स्पेस व शेयर्ड ऑफ़िस", "💻", [
        ("Modular Workstations, Phone Booths & Lounge Sofas", "वर्कस्टेशन व फ़ोन बूथ"), ("Conference Room TV, Dual ISP Router & Coffee Machine", "कॉन्फ़्रेंस रूम व कॉफ़ी मशीन"),
    ]),
    ("gym_fitness_center", "Commercial Gym & Fitness Studio", "कमर्शियल जिम व फ़िटनेस सेंटर", "🏋️", [
        ("Commercial Treadmills, Cross-Trainers & Spin Bikes", "कमर्शियल ट्रेडमिल व साइकिल"), ("Smith Machine, Cable Crossover, Dumbbells & Plates", "जिम मशीनें, डंबल व प्लेट्स"),
        ("Rubber Gym Flooring, Wall Mirrors & Lockers", "रबर फ़्लोरिंग, शीशे व लॉकर"),
    ]),
    ("yoga_pilates_studio", "Yoga, Zumba & Dance Studio", "योगा, ज़ुम्बा व डांस स्टूडियो", "🩰", [
        ("Wooden/Vinyl Sprung Flooring & Wall Mirrors", "डांस फ़्लोर व वॉल मिरर"), ("Yoga Mats, Blocks, Aerial Silks & Sound System", "योगा मैट व साउंड सिस्टम"),
    ]),
    ("travel_agency_office", "Travel Agency & Visa Desk Office", "ट्रैवल एजेंसी व वीज़ा ऑफ़िस", "✈️", [
        ("Client Consultation Desks, World Map Wall & PCs", "डेस्क, वर्ल्ड मैप व PC"), ("Multi-Function Printer, Scanner & Passport Safe", "प्रिंटर व लॉकर"),
    ]),
    ("real_estate_office", "Real Estate & Architecture Studio", "रियल एस्टेट व आर्किटेक्ट ऑफ़िस", "🏗️", [
        ("Large Conference Table & Project Model Display", "कॉन्फ़्रेंस टेबल व मॉडल डिस्प्ले"), ("A1 Plotter Printer, Large Monitors & Sofas", "प्लॉटर प्रिंटर व मॉनिटर"),
    ]),
    ("photography_studio", "Photo, Video & Podcast Studio", "फ़ोटो, वीडियो व पॉडकास्ट स्टूडियो", "📸", [
        ("Motorized Backdrop Roller, Green Screen & Cyclorama", "बैकड्रॉप रोलर व ग्रीन स्क्रीन"), ("Godox Strobes, Softboxes, Gimbal & Acoustic Foam", "स्टूडियो लाइट्स व साउंड फ़ोम"),
    ]),
    ("printing_flex_shop", "Digital Printing, Flex & Xerox Shop", "प्रिंटिंग, फ़्लेक्स व ज़ेरॉक्स शॉप", "🖨️", [
        ("Konica/Xerox Production Color Printer", "प्रोडक्शन कलर प्रिंटर"), ("Solvent/Eco-Solvent Flex Printer & Plotter", "फ़्लेक्स प्रिंटर व प्लॉटर"),
        ("Spiral Binding, Lamination & Paper Guillotine Cutter", "बाइंडिंग, लेमिनेशन व कटर"),
    ]),
    ("cyber_cafe_csc", "CSC Center, E-Mitra & Cyber Café", "CSC केंद्र व साइबर कैफ़े", "🖥️", [
        ("5-10 Desktops, Biometric Scanner & Webcam", "कंप्यूटर व बायोमेट्रिक स्कैनर"), ("Laser Printer, Color Inkjet & Laminator", "लेज़र प्रिंटर व लेमिनेटर"),
    ]),
    ("bookstore_stationary", "Bookstore & Art Supply Shop", "किताबें व आर्ट सप्लाई शॉप", "📚", [
        ("Slanted Book Display Racks & Magazine Stands", "बुक रैक व मैगज़ीन स्टैंड"), ("School Books, Novels, Canvas & Art Supplies", "किताबें, कैनवास व आर्ट सामग्री"),
    ]),
    ("music_instrument_shop", "Musical Instruments & Sound Shop", "संगीत वाद्ययंत्र व साउंड शॉप", "🎸", [
        ("Guitar Wall Hangers & Keyboard Tiered Stands", "गिटार व कीबोर्ड स्टैंड"), ("Harmonium, Tabla, Drum Kits & PA Speakers", "हारमोनियम, तबला, ड्रम व स्पीकर"),
    ]),
    ("astrology_puja_store", "Puja Samagri, Idols & Vastu Store", "पूजा सामग्री, मूर्ति व वास्तु स्टोर", "🪔", [
        ("Brass Idols, Kalash & Hawan Samagri Racks", "पीतल मूर्ति व पूजा सामग्री रैक"), ("Rudraksha, Gemstones, Incense & Diyas Stock", "रुद्राक्ष, रत्न, अगरबत्ती व दीये"),
    ]),
    ("event_management_office", "Event Planner & Tent House Godown", "इवेंट प्लानर व टेंट हाउस", "⛺", [
        ("Truss, German Hanger Tents & Pandal Cloth", "जर्मन हैंगर टेंट व पंडाल"), ("DJ Line Array Speakers, LED Wall & Moving Heads", "DJ स्पीकर, LED वॉल व लाइट्स"),
        ("Banquet Chairs, VIP Sofas & Generator Set", "कुर्सियाँ, VIP सोफ़ा व जनरेटर"),
    ]),

    # Electronics, Mobile, Hardware, Home & Auto (25)
    ("mobile_repair_store", "Mobile Phone & Repair Center", "मोबाइल शॉप व रिपेयर सेंटर", "📱", [
        ("Glass Mobile Display Counter & Accessory Pegwall", "मोबाइल ग्लास काउंटर व रैक"), ("SMD Rework Station, Microscope & OCA Laminator", "SMD मशीन, माइक्रोस्कोप व OCA"),
    ]),
    ("computer_laptop_shop", "Laptop, PC & CCTV Sales/Repair", "लैपटॉप, PC व CCTV शॉप", "💻", [
        ("ESD Repair Bench, Oscilloscope & Toolkits", "ESD रिपेयर बेंच व टूलकिट"), ("SSDs, RAMs, Routers, CCTV Kits & Monitors", "SSD, RAM, राउटर व CCTV स्टॉक"),
    ]),
    ("home_appliances_shop", "Electronics & Home Appliances Showroom", "इलेक्ट्रॉनिक्स व होम अप्लायंस शोरूम", "📺", [
        ("TV Wall Mounts, Fridge/Washing Machine Platforms", "TV वॉल माउंट व प्लेटफ़ॉर्म"), ("Stabilizer Demo Rack, AC & Kitchen Appliances", "AC, फ़्रिज व किचन अप्लायंस"),
    ]),
    ("electrical_lighting_shop", "Electricals, Wires, Switches & LED Shop", "इलेक्ट्रिकल, वायर व लाइटिंग शॉप", "💡", [
        ("Cable Reel Dispensing Racks & Bulb Tester Board", "केबल रील रैक व टेस्टर बोर्ड"), ("Chandelier Ceiling Grid & Spotlight Demo Wall", "झूमर व लाइट डेमो वॉल"),
    ]),
    ("hardware_tools_shop", "Hardware, Fasteners & Power Tools Shop", "हार्डवेयर, नट-बोल्ट व टूल्स शॉप", "🔧", [
        ("Compartment Bin Racks for Nails, Screws & Bolts", "कील, पेंच व नट-बोल्ट बिन रैक"), ("Bosch/Makita Drill, Grinder & Wrench Display", "पावर टूल्स डिस्प्ले"),
    ]),
    ("paint_sanitary_tiles", "Paints, Sanitaryware & Tiles Showroom", "पेंट, सैनिटरी व टाइल्स शोरूम", "🎨", [
        ("Automatic Paint Tinting & Shaker Machine", "पेंट मिक्सिंग व शेकर मशीन"), ("Sliding Tile Display Racks & Bathroom Mockups", "स्लाइडिंग टाइल्स व बाथरूम रैक"),
    ]),
    ("plumbing_bath_fittings", "Plumbing Pipes & Bath Fittings Shop", "प्लंबिंग पाइप व बाथ फ़िटिंग शॉप", "🚿", [
        ("Cantilever Pipe Racks (CPVC/UPVC/GI)", "पाइप रैक"), ("Faucet, Shower & Washbasin Wall Display", "नल, शॉवर व बेसिन डिस्प्ले"),
    ]),
    ("plywood_laminate_shop", "Plywood, Timber & Laminate Showroom", "प्लाईवुड, वुड व लैमिनेट शोरूम", "🪵", [
        ("Vertical Sheet Racks & Sunmica/Laminate Swatch Stands", "प्लाईवुड रैक व सनमाइका स्टैंड"), ("Adhesives, Edge-Banding & Door Hardware Display", "फ़ेविकोल व डोर हार्डवेयर"),
    ]),
    ("furniture_showroom", "Home & Office Furniture Showroom", "होम व ऑफ़िस फ़र्नीचर शोरूम", "🛋️", [
        ("Room Mockup Zones (Sofa, Bed, Dining, Wardrobes)", "सोफ़ा, बेड व डाइनिंग ज़ोन"), ("Fabric/Leatherette Swatch Catalog & Tempo Delivery", "कैटलॉग व डिलीवरी टेम्पो"),
    ]),
    ("mattress_furnishing", "Mattress, Curtains & Home Furnishing", "गद्दे, पर्दे व होम फ़र्निशिंग", "🛏️", [
        ("Mattress Vertical Stacking Rack & Try-Bed", "गद्दा रैक व डेमो बेड"), ("Curtain Rod Display, Bedsheets & Carpets", "पर्दे, बेडशीट व कालीन"),
    ]),
    ("kitchenware_utensils", "Bartaan (Utensils) & Kitchen Crockery Shop", "बर्तन व किचन क्रॉकरी शॉप", "🍳", [
        ("Heavy Steel/Copper/Non-Stick Tiered Wall Racks", "स्टील व तांबे के बर्तन रैक"), ("Dinner Sets, Pressure Cookers, Spoons & Plates", "डिनर सेट, कुकर, चम्मच व प्लेट"),
    ]),
    ("glass_mirror_aluminium", "Glass, Mirror & Aluminium Fabrication Shop", "ग्लास, शीशा व एल्युमिनियम शॉप", "🪟", [
        ("A-Frame Glass Storage Racks & Cutting Table", "ग्लास कटिंग टेबल व रैक"), ("Aluminium Section Cutter & Silicone Gun", "एल्युमिनियम कटर मशीन"),
    ]),
    ("auto_spare_parts", "Automobile Spare Parts & Lubricants Shop", "ऑटो स्पेयर पार्ट्स व ऑयल शॉप", "🚗", [
        ("Slotted Angle Spare Part Racks & Gasket Hooks", "स्पेयर पार्ट्स रैक"), ("Engine Oil, Filters, Clutch Plates & Brake Pads", "इंजन ऑयल, फ़िल्टर व ब्रेक पैड"),
    ]),
    ("car_detailing_wash", "Car Wash, Detailing & PPF Studio", "कार वॉश, डिटेलिंग व PPF स्टूडियो", "🚘", [
        ("High-Pressure Foam Washer & Hydraulic Car Lift", "हाई-प्रेशर फ़ोम वॉशर व लिफ़्ट"), ("Rotary/DA Polishers, Ceramic Coating & PPF Roll", "पॉलिशर, सिरेमिक व PPF"),
    ]),
    ("two_wheeler_service", "Bike & Scooter Service Center", "बाइक व स्कूटर सर्विस सेंटर", "🏍️", [
        ("Pneumatic Two-Wheeler Ramp Lift", "बाइक रैम्प लिफ़्ट"), ("Air Compressor, Impact Wrench & Battery Charger", "एयर कंप्रेसर व चार्जर"),
    ]),
    ("tyre_wheel_alignment", "Tyre Showroom & 3D Wheel Alignment", "टायर शोरूम व व्हील अलाइनमेंट", "🛞", [
        ("3D Wheel Alignment & Automatic Tyre Changer", "3D व्हील अलाइनमेंट व चेंजर"), ("Wheel Balancer & Nitrogen Inflator", "व्हील बैलेंसर व नाइट्रोजन"),
    ]),
    ("ev_charging_station", "EV Scooter Showroom & Battery Station", "EV स्कूटर शोरूम व चार्जिंग", "🔋", [
        ("EV Display Turntable & Diagnostic Tester", "EV डिस्प्ले व टेस्टर"), ("Fast Chargers & Lithium Battery Safety Rack", "फ़ास्ट चार्जर व बैटरी रैक"),
    ]),
    ("solar_energy_agency", "Solar Panel & Inverter Dealership", "सोलर पैनल व इन्वर्टर शॉप", "☀️", [
        ("Demo Solar Panels, MPPT Inverters & Batteries", "सोलर पैनल, इन्वर्टर व बैटरी"), ("Earthing Kit, MC4 Crimping Tools & Ladders", "अर्थिंग किट व क्रिम्पिंग टूल्स"),
    ]),
    ("agriculture_seeds_fert", "Agri Seeds, Fertilizer & Pesticide Shop", "खाद, बीज व कृषि केंद्र", "🌱", [
        ("Moisture-Proof Pallets & Bag Racks", "खाद-बीज पैलेट रैक"), ("Sprayers, Drip Pipes, Hybrid Seeds & Nutrients", "स्प्रेयर, ड्रिप पाइप व बीज"),
    ]),
    ("nursery_garden_center", "Plant Nursery & Garden Decor Center", "प्लांट नर्सरी व गार्डन सेंटर", "🪴", [
        ("Shade Net House, Drip Irrigation & Grow Bags", "शेड नेट, ड्रिप व ग्रो बैग"), ("Ceramic/FRP Planters, Vermicompost & Tools", "गमले, वर्मीकम्पोस्ट व टूल्स"),
    ]),
    ("bicycle_ebike_shop", "Bicycle & E-Cycle Showroom", "साइकिल व ई-साइकिल शोरूम", "🚲", [
        ("2-Tier Bicycle Floor & Wall Racks", "साइकिल रैक"), ("Assembly Stand, Air Pump, Helmets & Locks", "पंप, हेलमेट व लॉक"),
    ]),
    ("watch_clock_repair", "Watch & Wall Clock Showroom", "घड़ी व वॉल क्लॉक शोरूम", "⌚", [
        ("Wall Clock Grid Panel & Watch Case Opener", "वॉल क्लॉक पैनल व रिपेयर टूल्स"),
    ]),
    ("carpet_flooring_store", "Carpet, Wallpaper & Artificial Grass Shop", "कालीन, वॉलपेपर व आर्टिफ़िशियल घास", "🧶", [
        ("Carpet Roll Stand & Wallpaper Catalogs", "कालीन रोल स्टैंड व वॉलपेपर"),
    ]),
    ("plastic_packaging_mart", "Packaging Materials & Disposable Mart", "पैकेजिंग व डिस्पोज़ेबल थोक शॉप", "📦", [
        ("Stretch Film, Bubble Wrap, Corrugated Boxes & Tape", "बबल रैप, कार्टन बॉक्स व टेप"), ("Paper Cups, Plates, Containers & Carry Bags", "पेपर कप, प्लेट व बैग"),
    ]),
    ("battery_inverter_shop", "Inverter, UPS & Automotive Battery Shop", "इन्वर्टर व बैटरी शॉप", "⚡", [
        ("Heavy-Duty Battery Steel Racks & Load Tester", "बैटरी रैक व लोड टेस्टर"), ("Distilled Water, Hydrometer & Trolleys", "डिस्टिल्ड वॉटर व ट्रॉली"),
    ]),

    # Manufacturing, Workshops & B2B Trade (25+)
    ("garment_factory_unit", "Garment Stitching & Export Factory", "गारमेंट सिलाई व एक्सपोर्ट फ़ैक्ट्री", "🧵", [
        ("50+ Industrial Sewing, Overlock & Flatlock Machines", "सिलाई, ओवरलॉक व फ़्लैटलॉक"), ("Layer Spreading & Straight Knife Cutting Machine", "फ़ैब्रिक कटिंग मशीन"),
        ("Boiler Steam Press, Stain Remover & Checking Tables", "बॉयलर स्टीम प्रेस व चेकिंग टेबल"),
    ]),
    ("shoe_manufacturing", "Footwear Manufacturing Unit", "जूता बनाने की फ़ैक्ट्री", "🥾", [
        ("PVC/PU Sole Injection Moulding Machine", "सोल मोल्डिंग मशीन"), ("Clicking Press, Skiving & Upper Stitching Machines", "कटिंग प्रेस व स्टिचिंग"),
    ]),
    ("corrugated_box_plant", "Corrugated Carton Box Manufacturing", "कार्टन बॉक्स फ़ैक्ट्री", "📦", [
        ("Paper Corrugation, Pasting & Rotary Creasing Machine", "कोरूगेशन व क्रीज़िंग मशीन"), ("Slotter, Box Stitching & Flexo Printing Machine", "स्लॉटर व स्टिचिंग मशीन"),
    ]),
    ("paper_cup_plate_unit", "Paper Cup & Dona-Pattal Manufacturing", "पेपर कप व दोना-पत्तल फ़ैक्ट्री", "🥤", [
        ("High-Speed Automatic Paper Cup Forming Machine", "पेपर कप मशीन"), ("Hydraulic Double-Die Dona/Plate Machine", "दोना-पत्तल मशीन"),
    ]),
    ("furniture_carpentry_unit", "Modular Kitchen & Furniture Factory", "मॉड्यूलर किचन व फ़र्नीचर फ़ैक्ट्री", "🪚", [
        ("Panel Saw, Automatic Edge Bander & Multi-Boring", "पैनल सॉ व एज बैंडर मशीन"), ("Dust Collector, Spray Paint Booth & Wood Router", "डस्ट कलेक्टर व राउटर"),
    ]),
    ("bakery_commissary", "Industrial Bread, Biscuit & Rusk Plant", "इंडस्ट्रियल ब्रेड व बिस्किट प्लांट", "🍞", [
        ("Rotary Rack Oven (36/72 Trays) & Spiral Mixer", "रोटरी ओवन व स्पाइरल मिक्सर"), ("Bread Slicer, Dough Divider & Flow-Wrap Packer", "स्लाइसर व पैकिंग मशीन"),
    ]),
    ("spice_packaging_plant", "Spice Grinding & Pouch Packing Factory", "मसाला पिसाई व पाउच पैकिंग प्लांट", "🌶️", [
        ("Impact Pulverizer (SS 304) & Vibro Sifter", "SS पल्वराइज़र व छाननी"), ("Multi-Head Weigher & FFS Pouch Packing Machine", "FFS पाउच पैकिंग मशीन"),
    ]),
    ("cold_storage_warehouse", "Warehouse, Logistics & Fulfillment Hub", "गोदाम व लॉजिस्टिक्स हब", "🏭", [
        ("Heavy-Duty Pallet Racking & Dock Levelers", "पैलेट रैक व डॉक लेवलर"), ("Electric Stacker, Reach Truck & Barcode WMS", "इलेक्ट्रिक स्टैकर व WMS"),
    ]),
    ("steel_fabrication_shop", "Steel Gate, Grill & Fabrication Workshop", "स्टील गेट व फ़ैब्रिकेशन वर्कशॉप", "🔥", [
        ("ARC/MIG/TIG Welding Machines & Chop Saw", "वेल्डिंग व कटिंग मशीन"), ("Angle Grinder, Pipe Bender & Air Spray Gun", "ग्राइंडर, पाइप बेंडर व पेंट गन"),
    ]),
    ("upvc_window_factory", "uPVC Door & Window Manufacturing", "uPVC दरवाज़ा-खिड़की फ़ैक्ट्री", "🪟", [
        ("Double-Head Cutting Saw & Single-Head Welder", "कटिंग सॉ व वेल्डर"), ("Corner Cleaner & Copy Router Machine", "कॉर्नर क्लीनर व कॉपी राउटर"),
    ]),
    ("led_bulb_assembly", "LED Bulb & Tube Light Assembly Unit", "LED बल्ब असेंबली यूनिट", "💡", [
        ("Punching, Pressing & Soldering Stations", "पंचिंग व सोल्डरिंग स्टेशन"), ("Aging Rack, Lux Meter & Laser Marking Machine", "एजिंग रैक व लेज़र मार्किंग"),
    ]),
    ("detergent_soap_unit", "Detergent Powder & Liquid Soap Plant", "डिटर्जेंट व लिक्विड सोप प्लांट", "🧼", [
        ("Ribbon Blender Mixer & Cage Mill", "रिबन ब्लेंडर व केज मिल"), ("Liquid Filling Line & Pouch Sealing Machine", "लिक्विड फ़िलिंग मशीन"),
    ]),
    ("agarbatti_dhoop_unit", "Agarbatti & Dhoop Cone Manufacturing", "अगरबत्ती व धूप कोन फ़ैक्ट्री", "🪔", [
        ("High-Speed Agarbatti Making Machine & Dryer", "अगरबत्ती मशीन व ड्रायर"), ("Perfume Dipping Tank & Box Packaging", "इत्र डिपिंग टैंक व पैकिंग"),
    ]),
    ("plastic_moulding_unit", "Plastic Household & Bucket Moulding", "प्लास्टिक मोल्डिंग फ़ैक्ट्री", "🪣", [
        ("Horizontal Injection Moulding Machine & Chiller", "इंजेक्शन मोल्डिंग व चिलर"), ("Scrap Grinder & Hopper Dryer", "स्क्रैप ग्राइंडर व हॉपर ड्रायर"),
    ]),
    ("concrete_block_paver", "Fly-Ash Brick & Paver Block Plant", "फ़्लाई-ऐश ईंट व पेवर ब्लॉक प्लांट", "🧱", [
        ("Hydraulic Vibro Brick Making Machine & Pan Mixer", "ईंट मशीन व पैन मिक्सर"), ("Belt Conveyor & Hydraulic Hand Stacker", "बेल्ट कन्वेयर व स्टैकर"),
    ]),
    ("stone_marble_yard", "Granite, Marble & Stone Cutting Yard", "मार्बल व ग्रेनाइट यार्ड", "🪨", [
        ("Gantry Bridge Cutter & Line Polishing Machine", "ब्रिज कटर व पॉलिशिंग मशीन"), ("Forklift / Gantry Crane & Water Recycling Pit", "फ़ोर्कलिफ़्ट व क्रेन"),
    ]),
    ("dairy_milk_processing", "Milk Pasteurization & Pouch Plant", "मिल्क प्रोसेसिंग प्लांट", "🥛", [
        ("HTST Pasteurizer, Homogenizer & Chillers", "पाश्चराइज़र व होमोजेनाइज़र"), ("Milk Pouch FFS Machine & Insulated Tanker", "मिल्क पाउच पैकिंग मशीन"),
    ]),
    ("poultry_feed_mill", "Cattle & Poultry Feed Mill", "पशु व मुर्गी दाना फ़ैक्ट्री", "🌽", [
        ("Hammer Mill Grinder, Mixer & Pellet Machine", "हैमर मिल व पेलेट मशीन"), ("Bag Stitching Machine & Platform Scale", "बोरा सिलाई मशीन व काँटा"),
    ]),
    ("ro_plant_bottling", "Packaged Drinking Water Bottling Line", "बोतलबंद पानी प्लांट", "🍾", [
        ("PET Blow Moulding Machine", "PET बोतल ब्लोइंग मशीन"), ("24-BPM Rinsing-Filling-Capping Monoblock", "फ़िलिंग-कैपिंग मोनोब्लॉक"),
        ("Shrink Sleeve Tunnel & Batch Date Coder", "लेबल टनल व बैच कोडर"),
    ]),
    ("printing_packaging_press", "Offset Printing & Packaging Press", "ऑफ़सेट प्रिंटिंग प्रेस", "🗞️", [
        ("4-Color Offset Printing Machine", "4-कलर ऑफ़सेट प्रिंटिंग"), ("Die-Cutting, Creasing & UV Coating Machine", "डाई-कटिंग व UV कोटिंग"),
    ]),
    ("jewellery_casting_unit", "Gold & Silver Jewellery Manufacturing", "ज्वेलरी मैन्युफ़ैक्चरिंग यूनिट", "💍", [
        ("Vacuum Wax Injector & Burnout Furnace", "वैक्स इंजेक्टर व भट्टी"), ("Laser Soldering, Ultrasonic & Magnetic Polisher", "लेज़र सोल्डरिंग व पॉलिशर"),
    ]),
    ("solar_module_assembly", "Solar Panel Assembly & Testing", "सोलर पैनल असेंबली", "🔋", [
        ("Cell Tabber-Stringer & Laminator", "सेल स्ट्रिंगर व लैमिनेटर"), ("Sun Simulator Flash Tester", "सन सिम्युलेटर टेस्टर"),
    ]),
    ("cnc_job_work_shop", "Precision CNC & VMC Job-Work Shop", "CNC व VMC जॉब-वर्क शॉप", "⚙️", [
        ("3-Axis / 4-Axis VMC & CNC Turning Center", "VMC व CNC मशीन"), ("CMM, Height Gauge, Micrometers & Coolant", "माप उपकरण व कूलेंट"),
    ]),
    ("import_export_house", "Global Import-Export Trading House", "ग्लोबल इम्पोर्ट-एक्सपोर्ट हाउस", "🚢", [
        ("Export Palletization, Strapping & Stretch Wrapper", "पैलेट व स्ट्रैपिंग मशीन"), ("IEC/DGFT/Customs Desk & Container Booking", "कस्टम व कंटेनर डेस्क"),
    ]),
    ("ecommerce_fulfillment", "E-Commerce & D2C Brand Warehouse", "ई-कॉमर्स व D2C वेयरहाउस", "📲", [
        ("Picking Trolleys, Packing Stations & Thermal Printers", "पैकिंग स्टेशन व प्रिंटर"), ("Photo Lightbox, Barcode Scanners & WMS", "प्रोडक्ट फ़ोटो बॉक्स व स्कैनर"),
    ]),
]

# Auto-add 40+ additional specialized micro-businesses so total distinct Business Setups exceeds 150!
EXTRA_MICRO_BIZ = [
    ("ice_cream_cart_kiosk", "Ice Cream & Gelato Cart Kiosk", "आइसक्रीम कार्ट कियोस्क", "🍨"),
    ("waffle_crepe_stall", "Waffle, Pancake & Crepe Kiosk", "वॉफ़ल व पैनकेक कियोस्क", "🧇"),
    ("momos_rolls_kiosk", "Momos, Rolls & Street Food Cart", "मोमोज़ व रोल कार्ट", "🥟"),
    ("chaat_golgappa_stall", "Hygienic Chaat & Golgappa Counter", "हाइजीनिक चाट व गोलगप्पा काउंटर", "🍲"),
    ("biryani_handi_outlet", "Biryani & Kebab Takeaway Outlet", "बिरयानी व कबाब आउटलेट", "🍚"),
    ("south_indian_tiffin", "South Indian Dosa & Idli Outlet", "डोसा व इडली आउटलेट", "🥞"),
    ("chocolate_gift_boutique", "Artisan Chocolate & Hamper Boutique", "चॉकलेट व हैम्पर बुटीक", "🍫"),
    ("dry_fruit_gift_box", "Wedding Bhaji & Dry Fruit Box Maker", "शादी भाजी व ड्राई फ्रूट बॉक्स", "🥜"),
    ("candle_diya_workshop", "Scented Candle & Festive Diya Studio", "सेंटेड कैंडल व दीया स्टूडियो", "🕯️"),
    ("pottery_ceramic_studio", "Pottery, Terracotta & Ceramic Shop", "मिट्टी व सेरामिक स्टूडियो", "🏺"),
    ("handicraft_brass_shop", "Moradabad Brass & Handicraft Showroom", "पीतल व हैंडीक्राफ्ट शोरूम", "🪔"),
    ("silver_utensils_shop", "Silverware, Coins & Gift Showroom", "चाँदी के बर्तन व सिक्के शोरूम", "🪙"),
    ("wedding_card_studio", "Luxury Boxed Wedding Card Studio", "लग्ज़री शादी कार्ड स्टूडियो", "💌"),
    ("trousseau_packing_studio", "Bridal Trousseau Packing Studio", "ट्रूसो पैकिंग स्टूडियो", "🎀"),
    ("balloon_party_store", "Party Supplies, Balloons & Return Gifts", "पार्टी सप्लाई व गुब्बारे शॉप", "🎈"),
    ("costume_rental_shop", "Fancy Dress & Bridal Jewellery Rental", "फ़ैंसी ड्रेस व ज्वेलरी रेंटल", "🎭"),
    ("tent_light_sound_hire", "DJ, Sound & Stage Truss Rental", "DJ, साउंड व स्टेज रेंटल", "🔊"),
    ("generator_ac_rental", "Silent DG Set & Tent AC Rental", "जनरेटर व टेंट AC रेंटल", "🔌"),
    ("ambulance_oxygen_service", "Home ICU, Oxygen & Medical Rental", "ऑक्सीजन व मेडिकल उपकरण रेंटल", "🚑"),
    ("optical_lens_lab", "Optical Lens Grinding & Fitting Lab", "ऑप्टिकल लेंस लैब", "🔬"),
    ("hearing_aid_clinic", "Hearing Aid & Audiology Clinic", "हियरिंग एड क्लिनिक", "👂"),
    ("ayurvedic_herbal_store", "Ayurvedic Herbs & Jadi-Booti Store", "आयुर्वेदिक जड़ी-बूटी स्टोर", "🌿"),
    ("homeopathy_pharmacy", "Homeopathic Clinic & Dispensary", "होम्योपैथिक क्लिनिक व डिस्पेंसरी", "🧪"),
    ("nutrition_supplement_shop", "Gym Protein & Supplement Store", "जिम प्रोटीन व सप्लीमेंट शॉप", "💪"),
    ("aquarium_pet_fish", "Aquarium, Exotic Fish & Plant Shop", "एक्वेरियम व फ़िश शॉप", "🐠"),
    ("sewing_machine_dealer", "Sewing Machine Sales & Service", "सिलाई मशीन शोरूम व रिपेयर", "🪡"),
    ("power_tool_rental", "Construction & Power Tool Rental", "कंस्ट्रक्शन टूल्स रेंटल", "🛠️"),
    ("scaffolding_shuttering", "Scaffolding & Shuttering Material Yard", "सेंटरिंग व शटरिंग यार्ड", "🏗️"),
    ("cement_steel_sariya", "Cement, TMT Sariya & Sand Depot", "सीमेंट, सरिया व बालू डिपो", "🧱"),
    ("modular_wardrobe_studio", "Modular Wardrobe & Kitchen Studio", "मॉड्यूलर किचन स्टूडियो", "🗄️"),
    ("cctv_security_integrator", "CCTV, Biometric & Smart Lock Agency", "CCTV व स्मार्ट लॉक एजेंसी", "📹"),
    ("intercom_fire_alarm", "Fire Alarm, Hydrant & Sprinkler Agency", "फ़ायर अलार्म व सेफ़्टी एजेंसी", "🚨"),
    ("car_accessories_stereo", "Car Stereo, Seat Cover & Accessories", "कार एक्सेसरीज़ व सीट कवर", "🎶"),
    ("helmet_riding_gear", "Helmet & Biker Riding Gear Store", "हेलमेट व राइडिंग गियर शॉप", "🪖"),
    ("tractor_agri_spares", "Tractor & Farm Machinery Spares Shop", "ट्रैक्टर व कृषि पार्ट्स शॉप", "🚜"),
    ("generator_pump_shop", "Submersible Pump, Motor & Pipe Shop", "सबमर्सिबल पंप व मोटर शॉप", "🚿"),
    ("bearing_belt_industrial", "Industrial Bearing, V-Belt & Valve Shop", "बियरिंग, बेल्ट व वाल्व शॉप", "⚙️"),
    ("welding_rod_gas_depot", "Welding Rods, Safety Gear & Gas Depot", "वेल्डिंग रॉड व सेफ़्टी डिपो", "⚡"),
    ("chemical_lab_reagents", "Lab Glassware & Industrial Chemicals", "लैब ग्लासवेयर व केमिकल", "⚗️"),
    ("school_uniform_shoes", "School Uniforms, Ties & Shoes Store", "स्कूल यूनिफ़ॉर्म व शूज़ शॉप", "🎒"),
    ("sports_trophy_awards", "Trophies, Medals & Memento Maker", "ट्रॉफ़ी व मेडल शॉप", "🏆"),
    ("rubber_stamp_engraving", "Rubber Stamp, Laser Engraving & Signage", "मोहर, लेज़र उत्कीर्णन व साइन", "🏷️"),
    ("courier_cargo_franchise", "Courier, Parcel & Air Cargo Desk", "कूरियर व कार्गो बुकिंग", "📮"),
    ("gold_loan_jewel_valuer", "Jewellery Valuation & Gold Testing Center", "गोल्ड टेस्टिंग व वैल्यूएशन", "⚖️"),
    ("real_estate_staging", "Home Staging & Interior Styling Agency", "होम स्टेजिंग व इंटीरियर", "🛋️"),
    ("cold_pressed_juice_plant", "Bottled Juice & Mocktail Bottling Unit", "जूस बॉटलिंग यूनिट", "🧃"),
    ("mushroom_hydroponic_farm", "Mushroom & Hydroponic Farm Setup", "मशरूम व हाइड्रोपोनिक फ़ार्म", "🍄"),
    ("poultry_layer_farm", "Modern Poultry & Broiler Farm Setup", "पोल्ट्री फ़ार्म सेटअप", "🐔"),
    ("dairy_farm_shed", "Modern 20-Cow Dairy Farm Setup", "डेयरी फ़ार्म सेटअप", "🐄"),
    ("rice_dal_mill_mini", "Mini Rice Mill & Dal Mill Plant", "मिनी राइस व दाल मिल", "🌾"),
    ("rooftop_cafe_lounge", "Rooftop Café & Lounge Bar Setup", "रूफ़टॉप कैफ़े व लाउंज", "🌆"),
    ("food_truck_trailer", "Custom Food Truck & Kitchen Trailer", "फ़ूड ट्रक व किचन ट्रेलर", "🚚"),
    ("cinema_auditorium_setup", "Mini Theatre & Auditorium Setup", "मिनी थियेटर व ऑडिटोरियम", "🎬"),
    ("banquet_tent_decor", "Wedding Lawn & Banquet Decor Inventory", "वेडिंग लॉन व डेकोर स्टॉक", "💒"),
    ("corporate_merch_house", "Corporate T-Shirt, Mug & Merch Printing", "कॉर्पोरेट मर्चेंडाइज़ प्रिंटिंग", "👕"),
    ("tshirt_dtf_sublimation", "DTF & Sublimation T-Shirt Print Studio", "टी-शर्ट प्रिंटिंग स्टूडियो", "🖨️"),
    ("hotel_linen_manufacturer", "Hotel Bedsheet, Towel & Linen Trading", "होटल लिनन व तौलिया व्यापार", "🛏️"),
    ("hospital_disposables", "Hospital Disposables, Gloves & Mask Depot", "हॉस्पिटल डिस्पोज़ेबल डिपो", "🩺"),
    ("solar_cold_storage", "Solar Micro Cold Storage Setup", "सोलर कोल्ड स्टोरेज", "❄️"),
    ("car_battery_tyre_mobile", "Mobile Tyre & Battery Rescue Van", "मोबाइल टायर व बैटरी वैन", "🚐"),
    ("petrol_pump_convenience", "Highway Mart & Petrol Pump Kiosk", "हाईवे मार्ट व कियोस्क", "⛽"),
    ("temple_pandal_supplies", "Temple & Pandal Sound, Light & Brass", "मंदिर व पंडाल सामग्री", "🔔"),
    ("music_recording_room", "Music Recording & Dubbing Studio", "रिकॉर्डिंग व डबिंग स्टूडियो", "🎙️"),
    ("gaming_zone_vr", "Arcade Gaming Zone & VR Lounge", "गेमिंग ज़ोन व VR लाउंज", "🎮"),
    ("snooker_pool_club", "Snooker, Pool & Table Tennis Club", "स्नूकर व पूल क्लब", "🎱"),
]

def seed_150_businesses_in_db(conn):
    seg_row = conn.execute("SELECT id FROM segments WHERE slug = 'b2b_setups'").fetchone()
    if not seg_row:
        return
    seg_id = seg_row[0]
    existing_slugs = {r[0] for r in conn.execute("SELECT slug FROM occ_events").fetchall()}
    order = conn.execute("SELECT COALESCE(MAX(sort_order), 50) FROM occ_events").fetchone()[0] + 1

    # Build combined list
    all_biz = list(BUSINESS_CATALOG)
    for slug, en, hi, icon in EXTRA_MICRO_BIZ:
        all_biz.append((slug, en, hi, icon, [
            (f"{en.split(' ')[0]} Core Equipment & Machinery", f"{hi} मुख्य मशीनरी व उपकरण"),
            (f"{en.split(' ')[0]} Display Racks, Counters & Storage", f"{hi} डिस्प्ले रैक व काउंटर"),
            (f"{en.split(' ')[0]} Opening Inventory & Raw Stock", f"{hi} शुरुआती स्टॉक व माल"),
        ]))

    for slug, en, hi, icon, specific_items in all_biz:
        if slug in existing_slugs:
            continue
        conn.execute(
            "INSERT INTO occ_events (segment_id, slug, event_type, name_en, name_hi, icon, filters_json, sort_order) VALUES (?, ?, 'purpose', ?, ?, ?, '{}', ?)",
            (seg_id, slug, en, hi, icon, order),
        )
        ev_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        order += 1

        # Category 1: Core Equipment & Stock
        conn.execute("INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?, 1)",
                     (ev_id, "core", "1. Core Equipment, Furniture & Opening Stock", "1. मुख्य उपकरण, फ़र्नीचर व स्टॉक", icon))
        c1 = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        conn.execute("INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, 1)",
                     (c1, "core_sub", "Essential Setup Items", "ज़रूरी सेटअप आइटम्स"))
        s1 = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        for idx, (i_en, i_hi) in enumerate(specific_items, 1):
            conn.execute("INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                         (s1, ev_id, i_en, i_hi, idx))

        # Category 2: Billing, Branding, Packaging & Safety
        conn.execute("INSERT INTO occ_categories (event_id, slug, name_en, name_hi, icon, sort_order) VALUES (?, ?, ?, ?, ?, 2)",
                     (ev_id, "ops", "2. Billing, Signage, Packaging & Safety", "2. बिलिंग, साइनबोर्ड, पैकेजिंग व सुरक्षा", "🖥️"))
        c2 = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        conn.execute("INSERT INTO occ_subcategories (category_id, slug, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, 1)",
                     (c2, "ops_sub", "Operations & Compliance", "संचालन व सुरक्षा"))
        s2 = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        for idx, (i_en, i_hi) in enumerate(COMMON_OPS_ITEMS, 1):
            conn.execute("INSERT INTO occ_items (subcategory_id, event_id, name_en, name_hi, sort_order) VALUES (?, ?, ?, ?, ?)",
                         (s2, ev_id, i_en, i_hi, idx))

    conn.commit()
