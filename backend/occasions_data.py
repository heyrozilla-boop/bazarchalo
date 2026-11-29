"""
BazarChalo — Massive Occasion / Purpose / Category Item Database
Every occasion, purpose, and business-setup category with detailed item checklists.
Bilingual (EN + HI). Used by search auto-complete, checklist feature, and vendor mapping.
"""

OCCASIONS = [
    {
        "slug": "birthday",
        "name_en": "Birthday Party",
        "name_hi": "जन्मदिन पार्टी",
        "icon": "🎂",
        "filters": {
            "age_groups": ["Kids (1-5)", "Kids (6-12)", "Teens (13-17)", "Adults (18-40)", "Elders (40+)"],
            "gender": ["Male", "Female", "Unisex"]
        },
        "items": [
            {"name_en": "Birthday Cake", "name_hi": "जन्मदिन केक", "category": "food"},
            {"name_en": "Balloons (Latex & Foil)", "name_hi": "गुब्बारे (लेटेक्स व फ़ॉइल)", "category": "decoration"},
            {"name_en": "Birthday Banner / Bunting", "name_hi": "जन्मदिन बैनर / बंटिंग", "category": "decoration"},
            {"name_en": "Party Caps / Hats", "name_hi": "पार्टी कैप / टोपी", "category": "accessories"},
            {"name_en": "Theme Plates & Cups", "name_hi": "थीम प्लेट और कप", "category": "crockery"},
            {"name_en": "Paper Napkins", "name_hi": "पेपर नैपकिन", "category": "crockery"},
            {"name_en": "Candles (Number & Spiral)", "name_hi": "मोमबत्तियाँ (नंबर व स्पाइरल)", "category": "decoration"},
            {"name_en": "Return Gifts / Goodie Bags", "name_hi": "रिटर्न गिफ्ट / गुडी बैग्स", "category": "gifting"},
            {"name_en": "Gift Wrapping Paper & Ribbons", "name_hi": "गिफ्ट रैपिंग पेपर व रिबन", "category": "gifting"},
            {"name_en": "Photo Booth Props", "name_hi": "फ़ोटो बूथ प्रॉप्स", "category": "decoration"},
            {"name_en": "Invitation Cards (Print/Digital)", "name_hi": "निमंत्रण पत्र (प्रिंट/डिजिटल)", "category": "stationery"},
            {"name_en": "Party Games & Activities Kit", "name_hi": "पार्टी गेम्स व एक्टिविटी किट", "category": "entertainment"},
            {"name_en": "DJ / Music System Rental", "name_hi": "DJ / म्यूजिक सिस्टम किराया", "category": "entertainment"},
            {"name_en": "Snacks & Finger Food", "name_hi": "स्नैक्स व फ़िंगर फ़ूड", "category": "food"},
            {"name_en": "Beverages (Soft Drinks/Juices)", "name_hi": "पेय पदार्थ (कोल्ड ड्रिंक/जूस)", "category": "food"},
            {"name_en": "Theme-based Dress / Costumes", "name_hi": "थीम ड्रेस / कॉस्ट्यूम", "category": "clothing"},
            {"name_en": "Table Cloth & Chair Covers", "name_hi": "टेबल कवर व चेयर कवर", "category": "decoration"},
            {"name_en": "Confetti & Streamers", "name_hi": "कॉन्फ़ेटी व स्ट्रीमर्स", "category": "decoration"},
            {"name_en": "Piñata", "name_hi": "पिनाटा", "category": "entertainment"},
            {"name_en": "LED String Lights", "name_hi": "LED लाइट माला", "category": "decoration"},
            {"name_en": "Photographer / Videographer", "name_hi": "फ़ोटोग्राफ़र / वीडियोग्राफ़र", "category": "services"},
            {"name_en": "Party Popper / Confetti Cannon", "name_hi": "पार्टी पॉपर / कॉन्फ़ेटी कैनन", "category": "decoration"},
            {"name_en": "Chocolate Fountain", "name_hi": "चॉकलेट फ़ाउंटेन", "category": "food"},
            {"name_en": "Face Painting Kit", "name_hi": "फ़ेस पेंटिंग किट", "category": "entertainment"},
            {"name_en": "Tattoo Stickers (Temporary)", "name_hi": "टैटू स्टिकर्स (अस्थायी)", "category": "entertainment"},
        ]
    },
    {
        "slug": "wedding",
        "name_en": "Wedding (शादी-ब्याह)",
        "name_hi": "शादी-ब्याह",
        "icon": "💒",
        "filters": {
            "ceremony_type": ["Hindu", "Muslim", "Sikh", "Christian", "Court Marriage", "Destination"],
            "budget": ["Budget (< ₹5L)", "Mid-Range (₹5-25L)", "Premium (₹25L-1Cr)", "Luxury (₹1Cr+)"]
        },
        "items": [
            # Bridal
            {"name_en": "Bridal Lehenga / Saree", "name_hi": "दुल्हन लहंगा / साड़ी", "category": "bridal_outfit"},
            {"name_en": "Bridal Jewellery Set (Kundan/Polki/Gold)", "name_hi": "दुल्हन ज्वेलरी सेट (कुंदन/पोलकी/गोल्ड)", "category": "jewellery"},
            {"name_en": "Bridal Makeup & Styling", "name_hi": "ब्राइडल मेकअप व स्टाइलिंग", "category": "services"},
            {"name_en": "Bridal Mehendi Artist", "name_hi": "दुल्हन मेहंदी आर्टिस्ट", "category": "services"},
            {"name_en": "Bridal Footwear (Jutti/Heels)", "name_hi": "दुल्हन जूती / हील्स", "category": "footwear"},
            {"name_en": "Bridal Clutch / Potli Bag", "name_hi": "ब्राइडल क्लच / पोटली बैग", "category": "accessories"},
            {"name_en": "Chooda & Kalire", "name_hi": "चूड़ा व कलीरे", "category": "jewellery"},
            # Groom
            {"name_en": "Groom Sherwani / Suit", "name_hi": "दूल्हा शेरवानी / सूट", "category": "groom_outfit"},
            {"name_en": "Groom Pagdi / Safa", "name_hi": "दूल्हा पगड़ी / साफ़ा", "category": "groom_outfit"},
            {"name_en": "Groom Mojari / Shoes", "name_hi": "दूल्हा मोजड़ी / शूज़", "category": "footwear"},
            {"name_en": "Groom Sehra", "name_hi": "दूल्हा सेहरा", "category": "accessories"},
            {"name_en": "Sword / Kirpan (Baraat)", "name_hi": "तलवार / कृपाण (बारात)", "category": "accessories"},
            # Family
            {"name_en": "Mother of Bride/Groom Outfits", "name_hi": "दुल्हन/दूल्हे की माँ के कपड़े", "category": "family_outfit"},
            {"name_en": "Father of Bride/Groom Outfits", "name_hi": "दुल्हन/दूल्हे के पिता के कपड़े", "category": "family_outfit"},
            {"name_en": "Siblings Outfits (Brother/Sister)", "name_hi": "भाई-बहन के कपड़े", "category": "family_outfit"},
            {"name_en": "Extended Family Outfits (चाचा-चाची, मामा-मामी, etc.)", "name_hi": "परिवार के कपड़े (चाचा-चाची, मामा-मामी आदि)", "category": "family_outfit"},
            # Venue & Decoration
            {"name_en": "Wedding Venue / Banquet Hall", "name_hi": "शादी वेन्यू / बैंक्वेट हॉल", "category": "venue"},
            {"name_en": "Mandap / Stage Decoration", "name_hi": "मंडप / स्टेज सजावट", "category": "decoration"},
            {"name_en": "Flower Decoration (Marigold, Rose, Orchid)", "name_hi": "फूलों की सजावट (गेंदा, गुलाब, ऑर्किड)", "category": "decoration"},
            {"name_en": "Lighting & Fairy Lights", "name_hi": "लाइटिंग व झालर", "category": "decoration"},
            {"name_en": "Entrance Gate Decoration", "name_hi": "प्रवेश द्वार सजावट", "category": "decoration"},
            {"name_en": "Draping & Fabric Decoration", "name_hi": "कपड़े की सजावट व ड्रेपिंग", "category": "decoration"},
            # Catering
            {"name_en": "Catering Service (Veg/Non-Veg)", "name_hi": "कैटरिंग सर्विस (शाकाहारी/मांसाहारी)", "category": "catering"},
            {"name_en": "Wedding Cake", "name_hi": "शादी का केक", "category": "food"},
            {"name_en": "Sweet Boxes / Mithai", "name_hi": "मिठाई बॉक्स", "category": "food"},
            {"name_en": "Dry Fruit Boxes", "name_hi": "ड्राई फ़्रूट बॉक्स", "category": "food"},
            {"name_en": "Chafing Dishes & Crockery Rental", "name_hi": "चेफ़िंग डिश व क्रॉकरी किराया", "category": "crockery"},
            # Puja & Rituals
            {"name_en": "Pandit / Priest", "name_hi": "पंडित जी", "category": "services"},
            {"name_en": "Havan Samagri", "name_hi": "हवन सामग्री", "category": "puja"},
            {"name_en": "Puja Thali Set", "name_hi": "पूजा थाली सेट", "category": "puja"},
            {"name_en": "Kalash & Coconut", "name_hi": "कलश व नारियल", "category": "puja"},
            {"name_en": "Mangalsutra", "name_hi": "मंगलसूत्र", "category": "jewellery"},
            {"name_en": "Sindoor & Vermilion", "name_hi": "सिंदूर", "category": "puja"},
            {"name_en": "Varmala / Jaimala", "name_hi": "वरमाला / जयमाला", "category": "puja"},
            # Gifting
            {"name_en": "Shagun Envelopes (Cash Gift)", "name_hi": "शगुन लिफ़ाफ़े", "category": "gifting"},
            {"name_en": "Wedding Gift Hampers", "name_hi": "शादी उपहार हैम्पर", "category": "gifting"},
            {"name_en": "Trousseau / Dahej Items", "name_hi": "दहेज / ट्रूसो सामान", "category": "gifting"},
            {"name_en": "Gold / Silver Coins", "name_hi": "सोने / चाँदी के सिक्के", "category": "gifting"},
            # Services
            {"name_en": "Wedding Photographer", "name_hi": "शादी फ़ोटोग्राफ़र", "category": "services"},
            {"name_en": "Videographer / Drone Coverage", "name_hi": "वीडियोग्राफ़र / ड्रोन कवरेज", "category": "services"},
            {"name_en": "DJ / Band / Orchestra", "name_hi": "DJ / बैंड / ऑर्केस्ट्रा", "category": "entertainment"},
            {"name_en": "Dhol / Nagada Players", "name_hi": "ढोल / नगाड़ा वादक", "category": "entertainment"},
            {"name_en": "Horse / Ghodi for Baraat", "name_hi": "बारात घोड़ी", "category": "services"},
            {"name_en": "Vintage Car / Luxury Car Rental", "name_hi": "विंटेज कार / लग्ज़री कार किराया", "category": "transport"},
            {"name_en": "Wedding Invitation Cards (Print/Digital/Video)", "name_hi": "शादी कार्ड (प्रिंट/डिजिटल/वीडियो)", "category": "stationery"},
            {"name_en": "Guest Welcome Kits", "name_hi": "अतिथि वेलकम किट", "category": "gifting"},
        ]
    },
    {
        "slug": "engagement",
        "name_en": "Engagement (सगाई)",
        "name_hi": "सगाई",
        "icon": "💍",
        "items": [
            {"name_en": "Engagement Rings (Couple)", "name_hi": "सगाई अँगूठी (जोड़ा)", "category": "jewellery"},
            {"name_en": "Bride Outfit (Lehenga/Gown)", "name_hi": "दुल्हन पोशाक (लहंगा/गाउन)", "category": "clothing"},
            {"name_en": "Groom Outfit (Suit/Indo-Western)", "name_hi": "दूल्हा पोशाक (सूट/इंडो-वेस्टर्न)", "category": "clothing"},
            {"name_en": "Engagement Cake", "name_hi": "सगाई केक", "category": "food"},
            {"name_en": "Stage / Venue Decoration", "name_hi": "स्टेज / वेन्यू सजावट", "category": "decoration"},
            {"name_en": "Flower Bouquets & Arrangements", "name_hi": "फूलों के गुलदस्ते व सजावट", "category": "decoration"},
            {"name_en": "Ring Ceremony Tray / Platter", "name_hi": "रिंग सेरेमनी ट्रे / थाली", "category": "accessories"},
            {"name_en": "Photographer & Videographer", "name_hi": "फ़ोटोग्राफ़र व वीडियोग्राफ़र", "category": "services"},
            {"name_en": "Invitation Cards", "name_hi": "निमंत्रण पत्र", "category": "stationery"},
            {"name_en": "Catering / Snacks", "name_hi": "कैटरिंग / स्नैक्स", "category": "food"},
            {"name_en": "Return Gifts", "name_hi": "रिटर्न गिफ्ट", "category": "gifting"},
            {"name_en": "Shagun / Cash Envelopes", "name_hi": "शगुन / लिफ़ाफ़े", "category": "gifting"},
        ]
    },
    {
        "slug": "mundan",
        "name_en": "Mundan Ceremony (मुंडन संस्कार)",
        "name_hi": "मुंडन संस्कार",
        "icon": "👶",
        "items": [
            {"name_en": "Pandit / Priest", "name_hi": "पंडित जी", "category": "services"},
            {"name_en": "Havan Samagri & Kund", "name_hi": "हवन सामग्री व कुंड", "category": "puja"},
            {"name_en": "New Clothes for Baby", "name_hi": "बच्चे के नये कपड़े", "category": "clothing"},
            {"name_en": "Gold / Silver Coin", "name_hi": "सोने / चाँदी का सिक्का", "category": "gifting"},
            {"name_en": "Puja Thali Set", "name_hi": "पूजा थाली सेट", "category": "puja"},
            {"name_en": "Kalash, Coconut, Red Cloth", "name_hi": "कलश, नारियल, लाल कपड़ा", "category": "puja"},
            {"name_en": "Janeu (Sacred Thread)", "name_hi": "जनेऊ", "category": "puja"},
            {"name_en": "Sweets & Prasad", "name_hi": "मिठाई व प्रसाद", "category": "food"},
            {"name_en": "Venue / Hall Booking", "name_hi": "वेन्यू / हॉल बुकिंग", "category": "venue"},
            {"name_en": "Decoration", "name_hi": "सजावट", "category": "decoration"},
            {"name_en": "Catering", "name_hi": "कैटरिंग", "category": "food"},
            {"name_en": "Invitation Cards", "name_hi": "निमंत्रण पत्र", "category": "stationery"},
            {"name_en": "Photographer", "name_hi": "फ़ोटोग्राफ़र", "category": "services"},
            {"name_en": "Return Gifts for Guests", "name_hi": "मेहमानों के लिए रिटर्न गिफ्ट", "category": "gifting"},
        ]
    },
    {
        "slug": "puja_hawan",
        "name_en": "Puja & Hawan (पूजा-हवन)",
        "name_hi": "पूजा-हवन / आवाहन",
        "icon": "🙏",
        "items": [
            {"name_en": "Havan Kund (Fire Pit)", "name_hi": "हवन कुंड", "category": "puja"},
            {"name_en": "Havan Samagri", "name_hi": "हवन सामग्री", "category": "puja"},
            {"name_en": "Pure Ghee (Desi)", "name_hi": "शुद्ध देसी घी", "category": "puja"},
            {"name_en": "Camphor (Kapoor)", "name_hi": "कपूर", "category": "puja"},
            {"name_en": "Agarbatti / Incense Sticks", "name_hi": "अगरबत्ती / धूपबत्ती", "category": "puja"},
            {"name_en": "Fresh Flowers & Garlands", "name_hi": "ताज़े फूल व मालाएँ", "category": "puja"},
            {"name_en": "Prasad (Fruits, Sweets, Panchamrit)", "name_hi": "प्रसाद (फल, मिठाई, पंचामृत)", "category": "food"},
            {"name_en": "Puja Thali / Aarti Thali", "name_hi": "पूजा थाली / आरती थाली", "category": "puja"},
            {"name_en": "Kalash & Coconut", "name_hi": "कलश व नारियल", "category": "puja"},
            {"name_en": "Sindoor, Roli, Akshat (Rice)", "name_hi": "सिंदूर, रोली, अक्षत", "category": "puja"},
            {"name_en": "Red / Yellow Cloth (Chunri)", "name_hi": "लाल / पीला कपड़ा (चुनरी)", "category": "puja"},
            {"name_en": "Janeu / Sacred Thread", "name_hi": "जनेऊ / पवित्र धागा", "category": "puja"},
            {"name_en": "Pandit / Priest", "name_hi": "पंडित जी", "category": "services"},
            {"name_en": "Mango Leaves & Banana Leaves", "name_hi": "आम के पत्ते व केले के पत्ते", "category": "puja"},
            {"name_en": "Diya / Oil Lamp", "name_hi": "दीया / तेल का दीपक", "category": "puja"},
            {"name_en": "Bell (Ghanti)", "name_hi": "घंटी", "category": "puja"},
            {"name_en": "Conch Shell (Shankh)", "name_hi": "शंख", "category": "puja"},
        ]
    },
    {
        "slug": "griha_pravesh",
        "name_en": "Housewarming (गृह प्रवेश)",
        "name_hi": "गृह प्रवेश",
        "icon": "🏠",
        "items": [
            {"name_en": "Puja Items (Complete Set)", "name_hi": "पूजा सामग्री (पूर्ण सेट)", "category": "puja"},
            {"name_en": "Pandit / Priest", "name_hi": "पंडित जी", "category": "services"},
            {"name_en": "Swastik & Toran for Door", "name_hi": "स्वस्तिक व तोरण (दरवाज़े पर)", "category": "decoration"},
            {"name_en": "Rangoli Materials", "name_hi": "रंगोली सामग्री", "category": "decoration"},
            {"name_en": "Home Decoration Items", "name_hi": "घर सजावट सामान", "category": "decoration"},
            {"name_en": "New Kitchen Utensils", "name_hi": "नये बर्तन", "category": "kitchen"},
            {"name_en": "Home Appliances", "name_hi": "घरेलू उपकरण", "category": "appliances"},
            {"name_en": "Furniture (Sofa, Bed, Dining)", "name_hi": "फर्नीचर (सोफा, पलंग, डाइनिंग)", "category": "furniture"},
            {"name_en": "Catering / Food", "name_hi": "कैटरिंग / भोजन", "category": "food"},
            {"name_en": "Invitation Cards", "name_hi": "निमंत्रण पत्र", "category": "stationery"},
            {"name_en": "Gifts for Guests", "name_hi": "मेहमानों के लिए उपहार", "category": "gifting"},
        ]
    },
    {
        "slug": "baby_shower",
        "name_en": "Baby Shower (गोदभराई)",
        "name_hi": "गोदभराई",
        "icon": "🤰",
        "items": [
            {"name_en": "Mom-to-Be Outfit & Accessories", "name_hi": "होने वाली माँ का पोशाक व सामान", "category": "clothing"},
            {"name_en": "Baby Shower Decoration Kit", "name_hi": "गोदभराई सजावट किट", "category": "decoration"},
            {"name_en": "Cake & Cupcakes", "name_hi": "केक व कपकेक्स", "category": "food"},
            {"name_en": "Baby Gifts & Toys", "name_hi": "बच्चे के उपहार व खिलौने", "category": "gifting"},
            {"name_en": "Photo Props & Booth", "name_hi": "फ़ोटो प्रॉप्स व बूथ", "category": "decoration"},
            {"name_en": "Games & Activities", "name_hi": "गेम्स व गतिविधियाँ", "category": "entertainment"},
            {"name_en": "Return Gifts", "name_hi": "रिटर्न गिफ्ट", "category": "gifting"},
            {"name_en": "Fruit Platter & Sweets", "name_hi": "फल प्लेटर व मिठाई", "category": "food"},
            {"name_en": "Green Bangles (Choodi)", "name_hi": "हरी चूड़ियाँ", "category": "accessories"},
        ]
    },
    {
        "slug": "anniversary",
        "name_en": "Wedding Anniversary",
        "name_hi": "शादी की सालगिरह",
        "icon": "💑",
        "items": [
            {"name_en": "Anniversary Cake", "name_hi": "सालगिरह केक", "category": "food"},
            {"name_en": "Couple Outfits", "name_hi": "कपल आउटफ़िट", "category": "clothing"},
            {"name_en": "Jewellery Gift", "name_hi": "ज्वेलरी उपहार", "category": "jewellery"},
            {"name_en": "Venue / Restaurant Booking", "name_hi": "वेन्यू / रेस्टोरेंट बुकिंग", "category": "venue"},
            {"name_en": "Flower Bouquets", "name_hi": "फूलों के गुलदस्ते", "category": "decoration"},
            {"name_en": "Photo Shoot / Album", "name_hi": "फ़ोटो शूट / एल्बम", "category": "services"},
            {"name_en": "Personalised Gifts", "name_hi": "पर्सनलाइज़्ड गिफ्ट", "category": "gifting"},
            {"name_en": "Decoration (Balloon/Candle)", "name_hi": "सजावट (गुब्बारे/मोमबत्ती)", "category": "decoration"},
        ]
    },
    {
        "slug": "festival_diwali",
        "name_en": "Diwali Shopping",
        "name_hi": "दिवाली शॉपिंग",
        "icon": "🪔",
        "items": [
            {"name_en": "Diyas & Candles", "name_hi": "दीये व मोमबत्तियाँ", "category": "decoration"},
            {"name_en": "Rangoli Colors & Stencils", "name_hi": "रंगोली रंग व स्टेंसिल", "category": "decoration"},
            {"name_en": "LED Lights / Fairy Lights", "name_hi": "LED लाइट / झालर", "category": "decoration"},
            {"name_en": "Sweets & Dry Fruit Gift Boxes", "name_hi": "मिठाई व ड्राई फ्रूट गिफ्ट बॉक्स", "category": "gifting"},
            {"name_en": "Crackers / Fireworks (Eco-friendly)", "name_hi": "पटाखे (इको-फ़्रेंडली)", "category": "entertainment"},
            {"name_en": "Puja Items (Lakshmi-Ganesh Idol)", "name_hi": "पूजा सामग्री (लक्ष्मी-गणेश मूर्ति)", "category": "puja"},
            {"name_en": "New Clothes for Family", "name_hi": "परिवार के नये कपड़े", "category": "clothing"},
            {"name_en": "Home Cleaning Supplies", "name_hi": "घर सफ़ाई सामान", "category": "household"},
            {"name_en": "Toran & Door Hangings", "name_hi": "तोरण व डोर हैंगिंग", "category": "decoration"},
            {"name_en": "Corporate Diwali Gifts", "name_hi": "कॉर्पोरेट दिवाली गिफ्ट", "category": "gifting"},
        ]
    },
    {
        "slug": "festival_holi",
        "name_en": "Holi Celebration",
        "name_hi": "होली उत्सव",
        "icon": "🎨",
        "items": [
            {"name_en": "Organic/Herbal Colors (Gulal)", "name_hi": "ऑर्गेनिक/हर्बल रंग (गुलाल)", "category": "holi"},
            {"name_en": "Water Guns (Pichkari)", "name_hi": "पिचकारी", "category": "holi"},
            {"name_en": "Water Balloons", "name_hi": "पानी वाले गुब्बारे", "category": "holi"},
            {"name_en": "Gujiya & Sweets", "name_hi": "गुजिया व मिठाई", "category": "food"},
            {"name_en": "Thandai & Drinks", "name_hi": "ठंडाई व पेय", "category": "food"},
            {"name_en": "White Holi T-Shirts", "name_hi": "सफ़ेद होली टी-शर्ट", "category": "clothing"},
            {"name_en": "DJ / Music System", "name_hi": "DJ / म्यूजिक सिस्टम", "category": "entertainment"},
            {"name_en": "Rain Dance Setup", "name_hi": "रेन डांस सेटअप", "category": "entertainment"},
        ]
    },
    {
        "slug": "retirement_party",
        "name_en": "Retirement / Farewell Party",
        "name_hi": "सेवानिवृत्ति / विदाई पार्टी",
        "icon": "🎖️",
        "items": [
            {"name_en": "Trophy / Memento", "name_hi": "ट्रॉफ़ी / स्मृति चिह्न", "category": "gifting"},
            {"name_en": "Personalised Photo Frame / Album", "name_hi": "पर्सनलाइज़्ड फ़ोटो फ़्रेम / एल्बम", "category": "gifting"},
            {"name_en": "Cake", "name_hi": "केक", "category": "food"},
            {"name_en": "Venue Decoration", "name_hi": "वेन्यू सजावट", "category": "decoration"},
            {"name_en": "Bouquet & Flowers", "name_hi": "गुलदस्ता व फूल", "category": "decoration"},
            {"name_en": "Catering / Snacks", "name_hi": "कैटरिंग / स्नैक्स", "category": "food"},
            {"name_en": "Personalised Gift / Watch", "name_hi": "पर्सनलाइज़्ड गिफ्ट / घड़ी", "category": "gifting"},
        ]
    },
]

PURPOSES = [
    {
        "slug": "restaurant_setup",
        "name_en": "Restaurant / Café Setup",
        "name_hi": "रेस्टोरेंट / कैफ़े सेटअप",
        "icon": "🍽️",
        "items": [
            {"name_en": "Commercial Oven / Tandoor", "name_hi": "कमर्शियल ओवन / तंदूर", "category": "kitchen_equipment"},
            {"name_en": "Gas Range / Burner (Industrial)", "name_hi": "गैस रेंज / बर्नर (इंडस्ट्रियल)", "category": "kitchen_equipment"},
            {"name_en": "Exhaust Chimney & Hood", "name_hi": "एग्ज़ॉस्ट चिमनी व हुड", "category": "kitchen_equipment"},
            {"name_en": "Deep Fryer", "name_hi": "डीप फ़्रायर", "category": "kitchen_equipment"},
            {"name_en": "Refrigerator / Cold Storage", "name_hi": "रेफ़्रिजरेटर / कोल्ड स्टोरेज", "category": "kitchen_equipment"},
            {"name_en": "Dining Tables & Chairs", "name_hi": "डाइनिंग टेबल व कुर्सियाँ", "category": "furniture"},
            {"name_en": "Plates (Full, Half, Quarter)", "name_hi": "प्लेट (फ़ुल, हाफ़, क्वार्टर)", "category": "crockery"},
            {"name_en": "Bowls & Katoris", "name_hi": "कटोरी व बाउल", "category": "crockery"},
            {"name_en": "Glasses (Water, Juice, Lassi)", "name_hi": "गिलास (पानी, जूस, लस्सी)", "category": "crockery"},
            {"name_en": "Spoons, Forks, Knives", "name_hi": "चम्मच, काँटा, छुरी", "category": "crockery"},
            {"name_en": "Serving Trays & Platters", "name_hi": "सर्विंग ट्रे व प्लेटर", "category": "crockery"},
            {"name_en": "Napkins & Tissue Dispensers", "name_hi": "नैपकिन व टिश्यू डिस्पेंसर", "category": "crockery"},
            {"name_en": "Table Cloth / Mats", "name_hi": "टेबल कवर / मैट", "category": "linen"},
            {"name_en": "Menu Cards / Stands", "name_hi": "मेन्यू कार्ड / स्टैंड", "category": "stationery"},
            {"name_en": "Signboard / Neon Sign", "name_hi": "साइनबोर्ड / नियॉन साइन", "category": "signage"},
            {"name_en": "POS / Billing Machine", "name_hi": "POS / बिलिंग मशीन", "category": "electronics"},
            {"name_en": "CCTV Security Cameras", "name_hi": "CCTV सिक्योरिटी कैमरे", "category": "electronics"},
            {"name_en": "Air Conditioner / Cooler", "name_hi": "एयर कंडीशनर / कूलर", "category": "appliances"},
            {"name_en": "Wash Basin & Handwash Dispenser", "name_hi": "वॉश बेसिन व हैंडवॉश डिस्पेंसर", "category": "fixtures"},
            {"name_en": "Dustbins (Kitchen + Hall)", "name_hi": "कूड़ेदान (किचन + हॉल)", "category": "fixtures"},
            {"name_en": "Uniforms (Chef, Waiter, Manager)", "name_hi": "यूनिफ़ॉर्म (शेफ़, वेटर, मैनेजर)", "category": "clothing"},
            {"name_en": "Display Counter (Sweets/Snacks)", "name_hi": "डिस्प्ले काउंटर (मिठाई/स्नैक्स)", "category": "furniture"},
            {"name_en": "Carpet / Flooring", "name_hi": "कालीन / फ़्लोरिंग", "category": "furnishing"},
            {"name_en": "Decorative Items (Wall Art, Plants)", "name_hi": "सजावटी सामान (वॉल आर्ट, पौधे)", "category": "decoration"},
            {"name_en": "Fire Extinguisher & Safety Kit", "name_hi": "अग्निशामक व सेफ़्टी किट", "category": "safety"},
            {"name_en": "Water Purifier / RO System", "name_hi": "वॉटर प्यूरिफ़ायर / RO सिस्टम", "category": "appliances"},
            {"name_en": "Mixer Grinder / Food Processor", "name_hi": "मिक्सर ग्राइंडर / फ़ूड प्रोसेसर", "category": "kitchen_equipment"},
            {"name_en": "Chopping Board & Prep Station", "name_hi": "चॉपिंग बोर्ड व प्रेप स्टेशन", "category": "kitchen_equipment"},
            {"name_en": "Nails, Screws & Hardware", "name_hi": "कील, पेंच व हार्डवेयर", "category": "hardware"},
        ]
    },
    {
        "slug": "shoe_shop_setup",
        "name_en": "Shoe / Footwear Shop Setup",
        "name_hi": "जूते / फ़ुटवियर शॉप सेटअप",
        "icon": "👟",
        "items": [
            {"name_en": "Display Racks / Shelves", "name_hi": "डिस्प्ले रैक / शेल्फ", "category": "furniture"},
            {"name_en": "Shoe Stands / Holders", "name_hi": "शू स्टैंड / होल्डर", "category": "furniture"},
            {"name_en": "Full-Length Mirrors", "name_hi": "फ़ुल-लेंथ मिरर", "category": "furniture"},
            {"name_en": "Trial Seating / Stools", "name_hi": "ट्रायल सीटिंग / स्टूल", "category": "furniture"},
            {"name_en": "Shoe Boxes (All Sizes)", "name_hi": "शू बॉक्स (सभी साइज़)", "category": "packaging"},
            {"name_en": "Carry Bags (Paper / Fabric)", "name_hi": "कैरी बैग (पेपर / फ़ैब्रिक)", "category": "packaging"},
            {"name_en": "Billing Counter", "name_hi": "बिलिंग काउंटर", "category": "furniture"},
            {"name_en": "POS / Billing Machine", "name_hi": "POS / बिलिंग मशीन", "category": "electronics"},
            {"name_en": "Spot Lighting & Track Lights", "name_hi": "स्पॉट लाइटिंग व ट्रैक लाइट", "category": "lighting"},
            {"name_en": "Signboard & Branding", "name_hi": "साइनबोर्ड व ब्रांडिंग", "category": "signage"},
            {"name_en": "CCTV Cameras", "name_hi": "CCTV कैमरे", "category": "electronics"},
            {"name_en": "Shoe Horn & Polish Kit", "name_hi": "शू हॉर्न व पॉलिश किट", "category": "accessories"},
            {"name_en": "Air Conditioner / Fan", "name_hi": "एसी / पंखा", "category": "appliances"},
        ]
    },
    {
        "slug": "garment_shop_setup",
        "name_en": "Garment / Clothing Shop Setup",
        "name_hi": "कपड़े की दुकान सेटअप",
        "icon": "👗",
        "items": [
            {"name_en": "Mannequins (Male/Female/Kids)", "name_hi": "पुतले (पुरुष/महिला/बच्चे)", "category": "display"},
            {"name_en": "Hangers (Plastic/Wood/Metal)", "name_hi": "हैंगर (प्लास्टिक/लकड़ी/मेटल)", "category": "display"},
            {"name_en": "Display Racks & Shelves", "name_hi": "डिस्प्ले रैक व शेल्फ", "category": "furniture"},
            {"name_en": "Trial Rooms with Curtains", "name_hi": "ट्रायल रूम (पर्दे सहित)", "category": "furniture"},
            {"name_en": "Full-Length Mirrors", "name_hi": "फ़ुल-लेंथ शीशे", "category": "furniture"},
            {"name_en": "Billing Counter & Computer", "name_hi": "बिलिंग काउंटर व कंप्यूटर", "category": "electronics"},
            {"name_en": "Carry Bags (Branded)", "name_hi": "कैरी बैग (ब्रांडेड)", "category": "packaging"},
            {"name_en": "Tissue Paper for Wrapping", "name_hi": "रैपिंग टिश्यू पेपर", "category": "packaging"},
            {"name_en": "Ironing Station / Steamer", "name_hi": "आयरनिंग स्टेशन / स्टीमर", "category": "appliances"},
            {"name_en": "Tagging Gun & Price Tags", "name_hi": "टैगिंग गन व प्राइस टैग", "category": "stationery"},
            {"name_en": "Security Tags & Detector", "name_hi": "सिक्योरिटी टैग व डिटेक्टर", "category": "electronics"},
            {"name_en": "Spot Lights / Track Lighting", "name_hi": "स्पॉट लाइट / ट्रैक लाइटिंग", "category": "lighting"},
            {"name_en": "Air Conditioner", "name_hi": "एयर कंडीशनर", "category": "appliances"},
            {"name_en": "Signboard & Neon Sign", "name_hi": "साइनबोर्ड व नियॉन साइन", "category": "signage"},
            {"name_en": "CCTV Cameras", "name_hi": "CCTV कैमरे", "category": "electronics"},
        ]
    },
    {
        "slug": "jewellery_shop_setup",
        "name_en": "Jewellery Shop Setup",
        "name_hi": "ज्वेलरी शॉप सेटअप",
        "icon": "💎",
        "items": [
            {"name_en": "Glass Display Cases / Counters", "name_hi": "काँच डिस्प्ले केस / काउंटर", "category": "furniture"},
            {"name_en": "Safe / Locker (Heavy Duty)", "name_hi": "तिजोरी / लॉकर (हैवी ड्यूटी)", "category": "security"},
            {"name_en": "Electronic Weighing Machine", "name_hi": "इलेक्ट्रॉनिक तराज़ू", "category": "equipment"},
            {"name_en": "Gold / Silver Testing Kit", "name_hi": "सोना / चाँदी टेस्टिंग किट", "category": "equipment"},
            {"name_en": "Magnifying Glass / Loupe", "name_hi": "आवर्धक काँच / लूप", "category": "equipment"},
            {"name_en": "Jewellery Boxes & Pouches", "name_hi": "ज्वेलरी बॉक्स व पाउच", "category": "packaging"},
            {"name_en": "Velvet Display Trays", "name_hi": "वेलवेट डिस्प्ले ट्रे", "category": "display"},
            {"name_en": "CCTV & Alarm System", "name_hi": "CCTV व अलार्म सिस्टम", "category": "security"},
            {"name_en": "POS / Billing Software", "name_hi": "POS / बिलिंग सॉफ़्टवेयर", "category": "electronics"},
            {"name_en": "Insurance", "name_hi": "बीमा", "category": "services"},
            {"name_en": "Spot Lighting", "name_hi": "स्पॉट लाइटिंग", "category": "lighting"},
            {"name_en": "Hallmark Stamp / Certification", "name_hi": "हॉलमार्क स्टैम्प / प्रमाणन", "category": "certification"},
        ]
    },
    {
        "slug": "general_store_setup",
        "name_en": "General Store / Kirana Setup",
        "name_hi": "जनरल स्टोर / किराना सेटअप",
        "icon": "🏪",
        "items": [
            {"name_en": "Wall Shelving Units", "name_hi": "दीवार शेल्विंग यूनिट", "category": "furniture"},
            {"name_en": "Counter / Cash Counter", "name_hi": "काउंटर / कैश काउंटर", "category": "furniture"},
            {"name_en": "Electronic Weighing Machine", "name_hi": "इलेक्ट्रॉनिक तराज़ू", "category": "equipment"},
            {"name_en": "Packaging Material (Polythene, Paper)", "name_hi": "पैकेजिंग (पॉलिथीन, पेपर)", "category": "packaging"},
            {"name_en": "POS / Billing Machine", "name_hi": "POS / बिलिंग मशीन", "category": "electronics"},
            {"name_en": "Fridge / Display Cooler", "name_hi": "फ़्रिज / डिस्प्ले कूलर", "category": "appliances"},
            {"name_en": "CCTV Camera", "name_hi": "CCTV कैमरा", "category": "electronics"},
            {"name_en": "Signboard", "name_hi": "साइनबोर्ड", "category": "signage"},
        ]
    },
    {
        "slug": "salon_parlour_setup",
        "name_en": "Salon / Beauty Parlour Setup",
        "name_hi": "सैलून / ब्यूटी पार्लर सेटअप",
        "icon": "💇",
        "items": [
            {"name_en": "Styling Chairs (Hydraulic)", "name_hi": "स्टाइलिंग चेयर (हाइड्रॉलिक)", "category": "furniture"},
            {"name_en": "Wash Station / Shampoo Unit", "name_hi": "वॉश स्टेशन / शैम्पू यूनिट", "category": "furniture"},
            {"name_en": "Large Mirrors with Lights", "name_hi": "लाइट वाले बड़े शीशे", "category": "furniture"},
            {"name_en": "Hair Dryer & Straightener", "name_hi": "हेयर ड्रायर व स्ट्रेटनर", "category": "equipment"},
            {"name_en": "Scissors, Combs, Brushes Kit", "name_hi": "कैंची, कंघी, ब्रश किट", "category": "equipment"},
            {"name_en": "Towels & Capes", "name_hi": "तौलिए व केप", "category": "linen"},
            {"name_en": "UV Sterilizer", "name_hi": "UV स्टेरिलाइज़र", "category": "equipment"},
            {"name_en": "Beauty Products Stock", "name_hi": "ब्यूटी प्रोडक्ट स्टॉक", "category": "products"},
            {"name_en": "AC / Cooler", "name_hi": "एसी / कूलर", "category": "appliances"},
            {"name_en": "POS / Billing", "name_hi": "POS / बिलिंग", "category": "electronics"},
        ]
    },
    {
        "slug": "office_setup",
        "name_en": "Office / Corporate Setup",
        "name_hi": "ऑफ़िस / कॉर्पोरेट सेटअप",
        "icon": "🏢",
        "items": [
            {"name_en": "Office Desks & Workstations", "name_hi": "ऑफ़िस डेस्क व वर्कस्टेशन", "category": "furniture"},
            {"name_en": "Ergonomic Chairs", "name_hi": "एर्गोनॉमिक कुर्सियाँ", "category": "furniture"},
            {"name_en": "Computers / Laptops", "name_hi": "कंप्यूटर / लैपटॉप", "category": "electronics"},
            {"name_en": "Printers / Scanners", "name_hi": "प्रिंटर / स्कैनर", "category": "electronics"},
            {"name_en": "Air Conditioners", "name_hi": "एयर कंडीशनर", "category": "appliances"},
            {"name_en": "Water Dispenser / RO", "name_hi": "वॉटर डिस्पेंसर / RO", "category": "appliances"},
            {"name_en": "Stationery (Pens, Files, Registers)", "name_hi": "स्टेशनरी (पेन, फ़ाइल, रजिस्टर)", "category": "stationery"},
            {"name_en": "Networking (Router, LAN Cables)", "name_hi": "नेटवर्किंग (राउटर, LAN केबल)", "category": "electronics"},
            {"name_en": "CCTV & Biometric Attendance", "name_hi": "CCTV व बायोमेट्रिक अटेंडेंस", "category": "electronics"},
            {"name_en": "Fire Extinguisher", "name_hi": "अग्निशामक", "category": "safety"},
            {"name_en": "Conference Table & Projector", "name_hi": "कॉन्फ़्रेंस टेबल व प्रोजेक्टर", "category": "furniture"},
            {"name_en": "Whiteboard / Marker Board", "name_hi": "व्हाइटबोर्ड / मार्कर बोर्ड", "category": "stationery"},
        ]
    },
    {
        "slug": "factory_manufacturing",
        "name_en": "Factory / Manufacturing Setup",
        "name_hi": "फ़ैक्ट्री / मैन्युफ़ैक्चरिंग सेटअप",
        "icon": "🏭",
        "items": [
            {"name_en": "CNC Machines", "name_hi": "CNC मशीन", "category": "machinery"},
            {"name_en": "Lathe Machines", "name_hi": "लेथ मशीन", "category": "machinery"},
            {"name_en": "Welding Equipment", "name_hi": "वेल्डिंग उपकरण", "category": "machinery"},
            {"name_en": "Conveyor Belts", "name_hi": "कन्वेयर बेल्ट", "category": "machinery"},
            {"name_en": "Raw Material (Steel, Iron, Plastic)", "name_hi": "कच्चा माल (स्टील, लोहा, प्लास्टिक)", "category": "materials"},
            {"name_en": "Safety Gear (Helmets, Gloves, Goggles)", "name_hi": "सेफ़्टी गियर (हेलमेट, ग्लव्स, गॉगल)", "category": "safety"},
            {"name_en": "Packaging Machinery", "name_hi": "पैकेजिंग मशीनरी", "category": "machinery"},
            {"name_en": "Forklifts & Cranes", "name_hi": "फ़ोर्कलिफ़्ट व क्रेन", "category": "machinery"},
            {"name_en": "Generator / Power Backup", "name_hi": "जनरेटर / पावर बैकअप", "category": "electrical"},
            {"name_en": "Fire Safety Equipment", "name_hi": "अग्नि सुरक्षा उपकरण", "category": "safety"},
            {"name_en": "Quality Testing Instruments", "name_hi": "क्वालिटी टेस्टिंग उपकरण", "category": "equipment"},
            {"name_en": "Logistics & Transport", "name_hi": "लॉजिस्टिक्स व ट्रांसपोर्ट", "category": "logistics"},
        ]
    },
    {
        "slug": "export_business",
        "name_en": "Export Business Setup",
        "name_hi": "एक्सपोर्ट बिज़नेस सेटअप",
        "icon": "🚢",
        "items": [
            {"name_en": "Export Packaging (Cartons, Pallets)", "name_hi": "एक्सपोर्ट पैकेजिंग (कार्टन, पैलेट)", "category": "packaging"},
            {"name_en": "Documentation (IEC, GST, BRC)", "name_hi": "दस्तावेज़ (IEC, GST, BRC)", "category": "documentation"},
            {"name_en": "Customs Broker Services", "name_hi": "कस्टम ब्रोकर सर्विस", "category": "services"},
            {"name_en": "Quality Certification (ISO, FSSAI)", "name_hi": "क्वालिटी सर्टिफ़िकेशन (ISO, FSSAI)", "category": "certification"},
            {"name_en": "Container Booking (FCL/LCL)", "name_hi": "कंटेनर बुकिंग (FCL/LCL)", "category": "logistics"},
            {"name_en": "Freight Forwarding", "name_hi": "फ़्रेट फ़ॉरवर्डिंग", "category": "logistics"},
            {"name_en": "Product Labelling (Country-specific)", "name_hi": "प्रोडक्ट लेबलिंग (देश-अनुसार)", "category": "packaging"},
            {"name_en": "Insurance (Marine/Cargo)", "name_hi": "बीमा (मरीन/कार्गो)", "category": "services"},
        ]
    },
]

# Flatten for search index
def build_search_index():
    """Build a flat list of all searchable items with metadata."""
    index = []
    for occ in OCCASIONS:
        for item in occ["items"]:
            index.append({
                "type": "occasion",
                "occasion_slug": occ["slug"],
                "occasion_en": occ["name_en"],
                "occasion_hi": occ["name_hi"],
                "icon": occ["icon"],
                "name_en": item["name_en"],
                "name_hi": item["name_hi"],
                "item_category": item["category"],
            })
    for pur in PURPOSES:
        for item in pur["items"]:
            index.append({
                "type": "purpose",
                "purpose_slug": pur["slug"],
                "purpose_en": pur["name_en"],
                "purpose_hi": pur["name_hi"],
                "icon": pur["icon"],
                "name_en": item["name_en"],
                "name_hi": item["name_hi"],
                "item_category": item["category"],
            })
    return index

SEARCH_INDEX = build_search_index()

def autocomplete(query, lang="en", limit=15):
    """Return matching items for autocomplete."""
    q = query.lower().strip()
    if not q:
        return []
    results = []
    seen = set()
    name_key = "name_hi" if lang == "hi" else "name_en"
    for entry in SEARCH_INDEX:
        name = entry[name_key].lower()
        name_en = entry["name_en"].lower()
        if q in name or q in name_en:
            label = entry[name_key]
            if label not in seen:
                seen.add(label)
                ctx_key = "occasion_" + lang if entry["type"] == "occasion" else "purpose_" + lang
                ctx_slug = entry.get("occasion_slug") or entry.get("purpose_slug")
                ctx_name = entry.get(ctx_key, "")
                results.append({
                    "label": label,
                    "type": entry["type"],
                    "context": ctx_name,
                    "icon": entry["icon"],
                    "slug": ctx_slug,
                    "item_category": entry["item_category"],
                })
            if len(results) >= limit:
                break
    # Also match occasion/purpose names themselves
    for occ in OCCASIONS:
        occ_name = occ["name_hi" if lang == "hi" else "name_en"].lower()
        if q in occ_name and occ["name_en"] not in seen:
            seen.add(occ["name_en"])
            results.insert(0, {
                "label": occ["name_hi" if lang == "hi" else "name_en"],
                "type": "occasion",
                "context": f"{len(occ['items'])} items",
                "icon": occ["icon"],
                "slug": occ["slug"],
                "item_category": "occasion",
            })
    for pur in PURPOSES:
        pur_name = pur["name_hi" if lang == "hi" else "name_en"].lower()
        if q in pur_name and pur["name_en"] not in seen:
            seen.add(pur["name_en"])
            results.insert(0, {
                "label": pur["name_hi" if lang == "hi" else "name_en"],
                "type": "purpose",
                "context": f"{len(pur['items'])} items",
                "icon": pur["icon"],
                "slug": pur["slug"],
                "item_category": "purpose",
            })
    return results[:limit]

if __name__ == "__main__":
    idx = build_search_index()
    print(f"Total searchable items: {len(idx)}")
    print(f"Occasions: {len(OCCASIONS)}")
    print(f"Purposes: {len(PURPOSES)}")
    # Test autocomplete
    print("\n--- Autocomplete 'cake' ---")
    for r in autocomplete("cake"):
        print(f"  {r['icon']} {r['label']} ({r['context']})")
    print("\n--- Autocomplete 'कैटरिंग' (hi) ---")
    for r in autocomplete("कैटरिंग", lang="hi"):
        print(f"  {r['icon']} {r['label']} ({r['context']})")

# ── Additional Occasions, Group Gatherings & Corporate Buying ───────────
OCCASIONS.extend([
    {
        "slug": "kitty_party",
        "name_en": "Kitty Party & Ladies Meet",
        "name_hi": "किटी पार्टी व महिला मिलन",
        "icon": "👜",
        "items": [
            {"name_en": "Theme Dress / Saree Code", "name_hi": "थीम ड्रेस / साड़ी कोड", "category": "clothing"},
            {"name_en": "Return Gifts & Hampers", "name_hi": "रिटर्न गिफ्ट व हैम्पर", "category": "gifting"},
            {"name_en": "Tambola / Housie & Party Games", "name_hi": "तंबोला / हाउज़ी व पार्टी गेम्स", "category": "entertainment"},
            {"name_en": "Snacks, Starters & Mocktails", "name_hi": "स्नैक्स, स्टार्टर व मॉकटेल", "category": "food"},
            {"name_en": "Crockery & Serving Platters", "name_hi": "क्रॉकरी व सर्विंग प्लेटर", "category": "crockery",
             "variants": ["Dinner Plate", "Quarter Plate", "Dessert Plate", "Soup Bowl"]},
            {"name_en": "Cutlery & Spoons Set", "name_hi": "कटलरी व चम्मच सेट", "category": "crockery",
             "variants": ["Tablespoon", "Teaspoon", "Serving Spoon", "Coffee Spoon", "Dessert Spoon"]},
            {"name_en": "Cafe / Lounge Table Booking", "name_hi": "कैफ़े / लाउंज टेबल बुकिंग", "category": "venue"},
            {"name_en": "Photo Props & Backdrop", "name_hi": "फ़ोटो प्रॉप्स व बैकड्रॉप", "category": "decoration"},
        ]
    },
    {
        "slug": "get_together",
        "name_en": "Get-Together & Reunion",
        "name_hi": "गेट-टुगेदर व रीयूनियन",
        "icon": "🥂",
        "items": [
            {"name_en": "Venue / Farmhouse / Banquet", "name_hi": "वेन्यू / फ़ार्महाउस / बैंक्वेट", "category": "venue"},
            {"name_en": "Buffet Catering & Live Counters", "name_hi": "बुफ़े कैटरिंग व लाइव काउंटर", "category": "catering"},
            {"name_en": "Plates & Serving Crockery", "name_hi": "प्लेट व सर्विंग क्रॉकरी", "category": "crockery",
             "variants": ["Full Dinner Plate", "Half Quarter Plate", "Snack Plate", "Soup Bowl"]},
            {"name_en": "Spoons & Cutlery", "name_hi": "चम्मच व कटलरी", "category": "crockery",
             "variants": ["Tablespoon", "Teaspoon", "Serving Spoon", "Coffee Spoon", "Dessert Spoon"]},
            {"name_en": "Music / Acoustic DJ / Mic", "name_hi": "म्यूजिक / DJ / माइक", "category": "entertainment"},
            {"name_en": "Group Souvenirs & Mugs", "name_hi": "ग्रुप स्मृति चिह्न व मग", "category": "gifting"},
            {"name_en": "Group Transport / Tempo Traveller", "name_hi": "ग्रुप ट्रांसपोर्ट / टेम्पो ट्रैवलर", "category": "transport"},
        ]
    },
    {
        "slug": "corporate_event",
        "name_en": "Corporate Event & Office Party",
        "name_hi": "कॉर्पोरेट इवेंट व ऑफ़िस पार्टी",
        "icon": "🏛️",
        "items": [
            {"name_en": "Conference / Banquet Hall", "name_hi": "कॉन्फ़्रेंस / बैंक्वेट हॉल", "category": "venue"},
            {"name_en": "Stage Backdrop & LED Wall", "name_hi": "स्टेज बैकड्रॉप व LED वॉल", "category": "decoration"},
            {"name_en": "Audio-Visual, Mic & Projector", "name_hi": "ऑडियो-विज़ुअल, माइक व प्रोजेक्टर", "category": "electronics"},
            {"name_en": "Trophies, Shields & Certificates", "name_hi": "ट्रॉफ़ी, शील्ड व सर्टिफ़िकेट", "category": "gifting"},
            {"name_en": "Employee Welcome / Award Kits", "name_hi": "कर्मचारी वेलकम / अवॉर्ड किट", "category": "gifting"},
            {"name_en": "Corporate Catering & High Tea", "name_hi": "कॉर्पोरेट कैटरिंग व हाई-टी", "category": "catering"},
            {"name_en": "Event Photographer & Videographer", "name_hi": "इवेंट फ़ोटोग्राफ़र व वीडियोग्राफ़र", "category": "services"},
            {"name_en": "ID Lanyards & Visitor Badges", "name_hi": "ID लैनयार्ड व विज़िटर बैज", "category": "stationery"},
        ]
    },
    {
        "slug": "corporate_gifting",
        "name_en": "Corporate & Office Gift Buying",
        "name_hi": "कॉर्पोरेट व ऑफ़िस गिफ्टिंग",
        "icon": "🎁",
        "items": [
            {"name_en": "Branded Diaries & Metal Pens", "name_hi": "ब्रांडेड डायरी व मेटल पेन", "category": "stationery"},
            {"name_en": "Custom Coffee Mugs & Flasks", "name_hi": "कस्टम कॉफ़ी मग व फ़्लास्क", "category": "gifting"},
            {"name_en": "Dry Fruit & Gourmet Hampers", "name_hi": "ड्राई फ़्रूट व गॉरमेट हैम्पर", "category": "food"},
            {"name_en": "Tech Gadgets (Powerbank, Earbuds)", "name_hi": "टेक गैजेट्स (पावरबैंक, ईयरबड्स)", "category": "electronics"},
            {"name_en": "Branded T-Shirts, Hoodies & Caps", "name_hi": "ब्रांडेड टी-शर्ट, हुडी व कैप", "category": "clothing"},
            {"name_en": "Laptop Bags & Backpacks", "name_hi": "लैपटॉप बैग व बैकपैक", "category": "accessories"},
            {"name_en": "Silver Coins & Festive Idols", "name_hi": "चाँदी के सिक्के व मूर्तियाँ", "category": "gifting"},
            {"name_en": "Luxury Gift Packaging & Ribbons", "name_hi": "लग्ज़री गिफ्ट पैकेजिंग व रिबन", "category": "packaging"},
        ]
    },
])

PURPOSES.extend([
    {
        "slug": "stationery_shop_setup",
        "name_en": "Paper & Stationery Shop Setup",
        "name_hi": "कागज़ व स्टेशनरी शॉप सेटअप",
        "icon": "📚",
        "items": [
            {"name_en": "Display Racks & Pigeonhole Shelves", "name_hi": "डिस्प्ले रैक व शेल्फ", "category": "furniture"},
            {"name_en": "Notebooks, Registers & A4 Paper Reams", "name_hi": "नोटबुक, रजिस्टर व A4 पेपर रीम", "category": "stationery"},
            {"name_en": "Pens, Pencils, Markers & Art Supplies", "name_hi": "पेन, पेंसिल, मार्कर व आर्ट सामग्री", "category": "stationery"},
            {"name_en": "Photocopier & Spiral Binding Machine", "name_hi": "फ़ोटोकॉपी व स्पाइरल बाइंडिंग मशीन", "category": "equipment"},
            {"name_en": "Billing Counter & Barcode Scanner", "name_hi": "बिलिंग काउंटर व बारकोड स्कैनर", "category": "electronics"},
            {"name_en": "School Bags, Bottles & Geometry Boxes", "name_hi": "स्कूल बैग, बोतल व ज्योमेट्री बॉक्स", "category": "accessories"},
        ]
    },
    {
        "slug": "coffee_house_setup",
        "name_en": "Coffee House / Bakery Café Setup",
        "name_hi": "कॉफ़ी हाउस / बेकरी कैफ़े सेटअप",
        "icon": "☕",
        "items": [
            {"name_en": "Commercial Espresso & Coffee Machine", "name_hi": "कमर्शियल एस्प्रेसो व कॉफ़ी मशीन", "category": "kitchen_equipment"},
            {"name_en": "Pastry & Cake Glass Display Chiller", "name_hi": "पेस्ट्री व केक ग्लास डिस्प्ले चिलर", "category": "kitchen_equipment"},
            {"name_en": "Coffee Cups, Mugs & Saucers", "name_hi": "कॉफ़ी कप, मग व सॉसर", "category": "crockery",
             "variants": ["Espresso Cup", "Cappuccino Mug", "Latte Glass", "Serving Saucer"]},
            {"name_en": "Spoons & Stirrers", "name_hi": "चम्मच व स्टिरर", "category": "crockery",
             "variants": ["Coffee Spoon", "Teaspoon", "Dessert Spoon", "Wooden Stirrer"]},
            {"name_en": "Lounge Sofas & High Bar Stools", "name_hi": "लाउंज सोफ़ा व हाई बार स्टूल", "category": "furniture"},
            {"name_en": "Ambient Pendant Lighting & Neon Sign", "name_hi": "पेंडेंट लाइटिंग व नियॉन साइन", "category": "lighting"},
            {"name_en": "Takeaway Cups, Sleeves & Paper Bags", "name_hi": "टेकअवे कप, स्लीव्स व पेपर बैग", "category": "packaging"},
        ]
    },
])

# Add hierarchical variants to common items across existing occasions/purposes
ITEM_VARIANTS = {
    "Plates": ["Dinner Plate", "Quarter Plate", "Dessert Plate", "Soup Bowl"],
    "Spoons": ["Tablespoon", "Teaspoon", "Serving Spoon", "Coffee Spoon", "Dessert Spoon"],
    "Glasses": ["Water Glass", "Juice Glass", "Lassi Tumbler", "Mocktail Glass"],
}
for group in (OCCASIONS, PURPOSES):
    for entry in group:
        for it in entry["items"]:
            if "variants" not in it:
                for kw, vars_list in ITEM_VARIANTS.items():
                    if kw.lower() in it["name_en"].lower():
                        it["variants"] = vars_list
                        break

SEARCH_INDEX = build_search_index()

# Upgrade restaurant_setup with full 14-category 191-item hierarchy
from backend import restaurant_mega
for pur in PURPOSES:
    if pur["slug"] == "restaurant_setup":
        pur["items"] = restaurant_mega.get_flat_items()
        pur["categories"] = restaurant_mega.RESTAURANT_CATEGORIES
        break

SEARCH_INDEX = build_search_index()

# Wire MEGA_OCCASION_CATS and MEGA_PURPOSE_CATS + auto-group remaining slugs
from backend import mega_categories

CAT_LABELS = {
    "clothing": ("Outfits & Apparel", "परिधान व कपड़े", "👗"),
    "bridal_outfit": ("Bridal Wear", "दुल्हन परिधान", "👰"),
    "groom_outfit": ("Groom Wear", "दूल्हा पोशाक", "🤵"),
    "family_outfit": ("Family Outfits", "परिवार के कपड़े", "👨‍👩‍👧‍👦"),
    "jewellery": ("Jewellery & Ornaments", "आभूषण व गहने", "💍"),
    "decoration": ("Decoration & Lighting", "सजावट व लाइटिंग", "✨"),
    "food": ("Food, Cake & Sweets", "भोजन, केक व मिठाई", "🎂"),
    "catering": ("Catering & Buffets", "कैटरिंग व बुफ़े", "🍛"),
    "crockery": ("Crockery, Plates & Spoons", "क्रॉकरी, प्लेट व चम्मच", "🍽️"),
    "gifting": ("Gifts, Hampers & Shagun", "गिफ्ट, हैम्पर व शगुन", "🎁"),
    "puja": ("Puja, Hawan & Rituals", "पूजा, हवन व सामग्री", "🙏"),
    "venue": ("Venue & Hall", "वेन्यू व हॉल", "🏛️"),
    "services": ("Services & Staff", "सेवाएँ व स्टाफ़", "📸"),
    "entertainment": ("Music, Games & DJ", "संगीत, गेम्स व DJ", "🎶"),
    "stationery": ("Cards & Stationery", "निमंत्रण कार्ड व स्टेशनरी", "✉️"),
    "transport": ("Transport & Vehicles", "वाहन व ट्रांसपोर्ट", "🚗"),
    "furniture": ("Furniture & Fixtures", "फ़र्नीचर व काउंटर", "🪑"),
    "electronics": ("POS, CCTV & Electronics", "POS, CCTV व इलेक्ट्रॉनिक्स", "🖥️"),
    "appliances": ("Appliances & Cooling", "उपकरण व कूलिंग", "❄️"),
    "packaging": ("Packaging & Carry Bags", "पैकेजिंग व कैरी बैग", "📦"),
    "lighting": ("Lighting & Signboards", "लाइटिंग व साइनबोर्ड", "💡"),
    "equipment": ("Equipment & Tools", "मशीनरी व उपकरण", "⚙️"),
    "security": ("Security & Safes", "सुरक्षा व लॉकर", "🔒"),
    "safety": ("Safety & Fire Equipment", "सुरक्षा व अग्निशामक", "🧯"),
    "certification": ("Licenses & Certifications", "लाइसेंस व प्रमाणन", "📜"),
    "logistics": ("Logistics & Freight", "लॉजिस्टिक्स व ट्रांसपोर्ट", "🚢"),
    "documentation": ("Export & Trade Docs", "दस्तावेज़ व कस्टम", "📑"),
    "linen": ("Linen & Towels", "लिनन व तौलिए", "🧺"),
    "accessories": ("Accessories & Misc", "अन्य सहायक सामग्री", "👜"),
}

def _apply_mega_and_group(collection, mega_map):
    for entry in collection:
        slug = entry["slug"]
        if slug in mega_map:
            cats = mega_map[slug]
            entry["categories"] = cats
            flat = []
            for c in cats:
                for en, hi in c["items"]:
                    flat.append({"name_en": en, "name_hi": hi, "category": c["cat_slug"]})
            entry["items"] = flat
        elif "categories" not in entry:
            grouped = {}
            for it in entry["items"]:
                ck = it.get("category", "general")
                grouped.setdefault(ck, []).append((it["name_en"], it["name_hi"]))
            cats = []
            for idx, (ck, pairs) in enumerate(grouped.items(), 1):
                en_lbl, hi_lbl, icon = CAT_LABELS.get(ck, (ck.replace("_", " ").title(), ck, "📁"))
                cats.append({
                    "cat_slug": ck,
                    "cat_en": f"{idx}. {en_lbl}",
                    "cat_hi": f"{idx}. {hi_lbl}",
                    "icon": icon,
                    "items": pairs,
                })
            entry["categories"] = cats

_apply_mega_and_group(OCCASIONS, mega_categories.MEGA_OCCASION_CATS)
_apply_mega_and_group(PURPOSES, mega_categories.MEGA_PURPOSE_CATS)

SEARCH_INDEX = build_search_index()
