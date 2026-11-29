"""Generate the master 150+ categories taxonomy and Delhi-NCR / Pan-India / International hubs."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def slugify(text: str) -> str:
    """Create a stable lowercase slug."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


# Pillar schema: (slug, name_en, name_hi, description, default_geo_scope, sort_order)
PILLARS: List[Tuple[str, str, str, str, str, int]] = [
    (
        "general_festivals",
        "General, Home, Festivals & Daily Occasions",
        "जनरल, घर, त्योहार और दैनिक अवसर",
        "Home, Indian festivals, birthdays, kitty parties, electronics, stationery, furniture and daily retail or bulk buying.",
        "delhi_ncr",
        1,
    ),
    (
        "marriage_lifecycle",
        "Marriage & Complete Life-Cycle Rituals",
        "विवाह और जन्म से मृत्यु तक के संपूर्ण संस्कार",
        "End-to-end shopping for birth, mundan, engagement, haldi-mehendi, bridal/groom, griha-pravesh, and antim sanskar / terahvin.",
        "delhi_ncr",
        2,
    ),
    (
        "events_gatherings",
        "Events, Puja Pandals, Gatherings & Catering",
        "बड़े आयोजन, पूजा पंडाल, सभा और कैटरिंग",
        "Community Ganesh/Durga Puja pandals, jagran, stage/manch, catering kitchens, corporate expos, and group gatherings.",
        "delhi_ncr",
        3,
    ),
    (
        "luxury_bespoke",
        "Luxury, Couture & Bespoke Lifestyle",
        "लग्ज़री, डिज़ाइनर परिधान और प्रीमियम लाइफ़स्टाइल",
        "Designer couture, certified polki/diamond jewellery, luxury interiors, fine art, watches, and global luxury shopping.",
        "hybrid",
        4,
    ),
    (
        "industrial_setup",
        "Industrial, Commercial & Factory Setup (Pan-India)",
        "इंडस्ट्रियल, कमर्शियल और फ़ैक्ट्री सेटअप (पैन-इंडिया)",
        "Turnkey machinery, chemical/pharma/rice-mill/mechanical plants, raw materials, new restaurant setup, and liquidation.",
        "pan_india",
        5,
    ),
]


# Category spec per pillar:
# (name_en, name_hi, geo_scope, buying_modes, keywords, [(sub_en, sub_hi, [items], tier), ...])
TAXONOMY_SPEC: Dict[str, List[Tuple[str, str, str, str, str, List[Tuple[str, str, List[str], str]]]]] = {
    "general_festivals": [
        ("Diwali & Deepawali Shopping", "दिवाली शॉपिंग", "delhi_ncr", "both", "diwali,diya,lights,gifting,puja", [
            ("Diyas, Torans & Festive Lights", "दीये, तोरण और लाइट्स", ["clay diyas", "brass lamps", "fairy lights", "marigold toran"], "budget"),
            ("Lakshmi-Ganesh Idols & Chandi Coins", "लक्ष्मी-गणेश मूर्ति व चाँदी के सिक्के", ["silver coins", "marble idols", "brass chowki"], "premium"),
            ("Diwali Dry Fruit & Sweet Hampers", "दिवाली ड्राई-फ़्रूट व मिठाई गिफ़्ट", ["gift boxes", "kesar sweets", "roasted nuts"], "mid"),
            ("Card Party & Diwali Decor", "ताश पार्टी और घर सजावट", ["poker sets", "urli bowls", "floating candles"], "mid"),
        ]),
        ("Holi Celebration Shopping", "होली शॉपिंग", "delhi_ncr", "both", "holi,gulal,pichkari,gujiya", [
            ("Herbal Gulal & Natural Colours", "हर्बल गुलाल और प्राकृतिक रंग", ["organic gulal", "flower petals", "skin-safe colours"], "budget"),
            ("Pichkari, Water Tanks & Party Gear", "पिचकारी और होली पार्टी सामग्री", ["brass pichkari", "water balloons", "white kurtas"], "budget"),
            ("Gujiya, Thandai & Festive Pantry", "गुजिया, ठंडाई व व्यंजन सामग्री", ["khoya", "kesar thandai", "gift trays"], "mid"),
            ("Holi Milan Stage & Sound", "होली मिलन मंच व साउंड", ["flower cannon", "dhol", "PA speaker"], "mid"),
        ]),
        ("Navratri & Kanya Pujan", "नवरात्रि और कन्या पूजन", "delhi_ncr", "both", "navratri,chunri,kalash,kanya", [
            ("Chunri, Kalash & Mata Shringar", "चुनरी, कलश और माता श्रृंगार", ["red chunri", "brass kalash", "jowar seeds", "akhand jyot"], "budget"),
            ("Kanya Pujan Gift Packs", "कन्या पूजन उपहार पैक", ["steel plates", "bangles", "tiffin boxes", "school kits"], "budget"),
            ("Garba & Dandiya Attire", "गरबा व डांडिया परिधान", ["chaniya choli", "decorated dandiya sticks", "oxidised jewellery"], "mid"),
            ("Falahari Vrat Pantry", "फलाहारी व्रत सामग्री", ["kuttu flour", "sendha namak", "makhana"], "budget"),
        ]),
        ("Chhath Puja Samagri", "छठ पूजा सामग्री", "delhi_ncr", "both", "chhath,soop,daura,arghya", [
            ("Bamboo Soop, Daura & Tokri", "बाँस का सूप, दउरा और टोकरी", ["bamboo soop", "woven daura", "brass lota"], "budget"),
            ("Thekua, Sugarcane & Seasonal Fruits", "ठेकुआ सामग्री, गन्ना व मौसमी फल", ["whole sugarcane", "jaggery", "water chestnuts", "coconut"], "budget"),
            ("Kosi Clay Lamps & Ghaat Setup", "कोसी दीये और घाट व्यवस्था", ["earthen kosi", "bamboo stand", "yellow saree"], "budget"),
            ("Traditional Silk & Cotton Sarees", "पारंपरिक साड़ी व धोती", ["kosa silk", "yellow cotton saree", "gamcha"], "mid"),
        ]),
        ("Raksha Bandhan & Bhai Dooj", "रक्षा बंधन और भाई दूज", "delhi_ncr", "both", "rakhi,thali,gifts", [
            ("Artisanal, Silver & Kids Rakhi", "राखी व चाँदी की राखी", ["lumba rakhi", "mauli rakhi", "silver bracelet rakhi"], "budget"),
            ("Puja Thali & Roli-Chawal Sets", "पूजा थाली व रोली-चावल सेट", ["decorated thali", "brass katori", "dry coconut"], "budget"),
            ("Sister Return Gift Bundles", "बहन के उपहार बंडल", ["ethnic bags", "jewellery boxes", "gift vouchers"], "mid"),
            ("Bulk Courier & International Rakhi Packs", "बल्क व विदेशी राखी पैक", ["protective mailers", "custom greeting cards"], "mid"),
        ]),
        ("Karwa Chauth & Teej Shopping", "करवा चौथ और तीज शॉपिंग", "delhi_ncr", "retail", "karwa,sargi,mehendi,bangles", [
            ("Painted Karwa, Sieve & Puja Thali", "सजा हुआ करवा, छलनी और थाली", ["clay karwa", "brass sieve", "karwa katha book"], "budget"),
            ("Sargi & Suhaag Shringar Kits", "सरगी और सुहाग पिटारी", ["glass bangles", "alta", "sindoor box", "pheni"], "mid"),
            ("Festive Sarees & Lehengas", "त्योहारी साड़ी और लहंगा", ["banarasi saree", "bandhani", "embroidered suit"], "premium"),
            ("Organic Bridal/Festive Mehendi Cones", "ऑर्गेनिक मेहंदी कोन", ["rajasthani henna", "essential oils"], "budget"),
        ]),
        ("Eid & Ramadan Shopping", "ईद और रमज़ान शॉपिंग", "delhi_ncr", "both", "eid,sewai,attar,kurta", [
            ("Festive Chikan, Sherwani & Gharara", "चिकनकारी, शेरवानी और गरारा", ["lucknowi kurta", "embroidered sharara", "embroidered topi"], "mid"),
            ("Dates, Sewai & Gift Hampers", "खजूर, सेवई और ईद गिफ़्ट", ["medjool dates", "roasted vermicelli", "dry fruit boxes"], "mid"),
            ("Traditional Attar & Bakhour", "इत्र और बखूर", ["oud attar", "bakhour burner", "musk oil"], "mid"),
            ("Home Tableware & Dastarkhwan", "दस्तरख्वान व डिनर सेट", ["copper serving bowls", "glassware", "embroidered runner"], "mid"),
        ]),
        ("Christmas & New Year Shopping", "क्रिसमस और न्यू ईयर शॉपिंग", "delhi_ncr", "both", "christmas,tree,decor,party", [
            ("Christmas Trees, Wreaths & Ornaments", "क्रिसमस ट्री व सजावट", ["pine tree", "glass baubles", "star topper", "fairy lights"], "mid"),
            ("Plum Cakes, Chocolate & Wine Hampers", "प्लम केक व क्रिसमस हैम्पर", ["plum cake", "gingerbread", "hot cocoa kit"], "mid"),
            ("Secret Santa & Party Props", "सीक्रेट सांता व पार्टी प्रॉप्स", ["santa suits", "novelty mugs", "new year sashes"], "budget"),
            ("Winter Party Dresses & Blazers", "पार्टी ड्रेस और ब्लेज़र", ["velvet blazer", "evening dress", "winter boots"], "mid"),
        ]),
        ("Lohri, Makar Sankranti & Baisakhi", "लोहड़ी, संक्रांति और बैसाखी", "delhi_ncr", "both", "lohri,kite,rewari,baisakhi", [
            ("Rewari, Gajak & Til Hampers", "रेवड़ी, गजक और तिल हैम्पर", ["moongfali chikki", "til laddoo", "jaggery packs"], "budget"),
            ("Patang, Charkhi & Kite Kits", "पतंग और चरखी किट", ["cotton manjha", "paper kites", "terrace shades"], "budget"),
            ("Phulkari Dupattas & Punjabi Jutti", "फुलकारी दुपट्टा व पंजाबी जूती", ["embroidered phulkari", "patiala suit", "leather jutti"], "mid"),
            ("Bonfire Wood, Dhol & Seating", "अलाव की लकड़ी व ढोल व्यवस्था", ["seasoned firewood", "charpai seating", "dhol player"], "mid"),
        ]),
        ("Janmashtami & Laddu Gopal Shopping", "जन्माष्टमी और लड्डू गोपाल", "delhi_ncr", "both", "janmashtami,jhula,poshak", [
            ("Brass Laddu Gopal & Jhula", "पीतल के लड्डू गोपाल व झूला", ["ashtadhatu idol", "silver jhula", "singhasan"], "mid"),
            ("Poshak, Mukut & Bansuri", "पोशाक, मुकुट और बाँसुरी", ["velvet poshak", "peacock crown", "stone necklace"], "budget"),
            ("Jhanki Miniatures & Decor", "झाँकी और मंदिर सजावट", ["toy cows", "bamboo cottage", "led waterfall"], "budget"),
            ("Panjiri & Makhan Mishri Supplies", "पंजीरी और माखन मिश्री सामग्री", ["dhaniya powder", "edible gum", "brass matki"], "budget"),
        ]),
        ("Kitty Party & Ladies Club Shopping", "किटी पार्टी शॉपिंग", "delhi_ncr", "retail", "kitty,return,games,theme", [
            ("Theme Props, Sashes & Games", "थीम प्रॉप्स व गेम सामग्री", ["tambola sets", "theme tiaras", "photo booth props"], "budget"),
            ("Return Gifts Under Budget", "बजट रिटर्न गिफ़्ट्स", ["potli bags", "scented candles", "stoles", "jewellery trays"], "budget"),
            ("Theme Outfit & Jewellery Matching", "थीम ड्रेस व मैचिंग जूलरी", ["co-ord sets", "statement earrings", "clutches"], "mid"),
            ("Snack Trays & Party Tableware", "पार्टी क्रॉकरी व नैपकिन", ["melamine platters", "mocktail glasses", "coasters"], "budget"),
        ]),
        ("Kids Birthday Party Shopping", "बच्चों का जन्मदिन शॉपिंग", "delhi_ncr", "both", "birthday,balloons,return,cake", [
            ("Balloons, Arches & Character Decor", "गुब्बारे और थीम सजावट", ["helium balloons", "foil numbers", "backdrop cloth"], "budget"),
            ("Kids Return Gift Bulk Packs", "बच्चों के रिटर्न गिफ़्ट", ["stationery tins", "board games", "water bottles", "sippers"], "budget"),
            ("Birthday Outfit & Accessories", "बर्थडे ड्रेस और प्रॉप्स", ["tutu dress", "kids tuxedo", "birthday crown"], "mid"),
            ("Pinata, Magic & Craft Activity Kits", "पिनाटा व एक्टिविटी किट", ["candy pinata", "slime kits", "colouring packs"], "budget"),
        ]),
        ("Milestone Birthday & Anniversary", "स्पेशल बर्थडे और सालगिरह", "delhi_ncr", "retail", "anniversary,milestone,gift,flowers", [
            ("Couple Watches, Silver & Keepsakes", "कपल गिफ़्ट व यादगार उपहार", ["engraved frames", "silver idols", "couple watches"], "premium"),
            ("Fresh Floral Bouquet & Balloon Boxes", "फूलों का गुलदस्ता व सरप्राइज़ बॉक्स", ["orchid bouquets", "explosion gift box", "neon signs"], "mid"),
            ("Intimate Dinner Table Styling", "डिनर टेबल सजावट", ["crystal glasses", "linen runners", "pillar candles"], "mid"),
            ("Custom Portrait & Caricature Gifts", "कस्टम पेंटिंग व उपहार", ["oil canvas", "acrylic plaque", "memory book"], "mid"),
        ]),
        ("New Home Setup & Flat Essential Kit", "नया घर / फ्लैट सेटअप", "delhi_ncr", "both", "flat,housewarming,essentials,moving", [
            ("Essential Bedroom & Bath Linens", "बेडशीट, तौलिया व बाथ सेट", ["cotton bedsheets", "comforters", "bath mats", "towels"], "mid"),
            ("Cleaning, Storage & Laundry Organizers", "स्टोरेज व सफ़ाई के सामान", ["mop set", "wardrobe organizers", "shoe rack", "laundry basket"], "budget"),
            ("Curtain Rods, Blinds & Hardware", "पर्दे, ब्लाइंड्स और हार्डवेयर", ["blackout curtains", "wooden blinds", "door mats"], "mid"),
            ("Basic Tool Kit & Electrical Extensions", "टूल किट व एक्सटेंशन बोर्ड", ["drill kit", "surge protectors", "LED bulbs"], "budget"),
        ]),
        ("Kitchen Utensils & Cookware", "रसोई के बर्तन और कुकवेयर", "delhi_ncr", "both", "kitchen,utensils,steel,brass", [
            ("Tri-Ply Steel, Brass & Cast Iron", "स्टील, पीतल और कास्ट आयरन बर्तन", ["triply kadhai", "brass handi", "cast iron tawa"], "mid"),
            ("Dinner Sets & Serving Crockery", "डिनर सेट व सर्विंग बर्तन", ["bone china set", "opalware", "copper jugs"], "mid"),
            ("Pressure Cookers & Mixer Appliances", "कुकर व मिक्सर ग्राइंडर", ["5L cooker", "750W mixer", "induction stove"], "mid"),
            ("Pantry Jars, Tiffins & Knives", "मसाला डिब्बे व टिफ़िन सेट", ["borosilicate jars", "stainless dabba", "chef knife set"], "budget"),
        ]),
        ("Home Appliances & Large Electronics", "घरेलू उपकरण व बड़े इलेक्ट्रॉनिक्स", "delhi_ncr", "both", "electronics,ac,fridge,tv,washing", [
            ("Split/Window AC & Air Coolers", "एसी और एयर कूलर", ["inverter split AC", "copper coil units", "tower cooler"], "premium"),
            ("Refrigerators & Deep Freezers", "फ़्रिज और डीप फ़्रीज़र", ["double door fridge", "side-by-side", "stabilizers"], "premium"),
            ("Smart TVs, Soundbars & Projectors", "स्मार्ट टीवी और साउंडबार", ["4K OLED TV", "Dolby soundbar", "4K projector"], "premium"),
            ("Washing Machines, Dryers & Dishwashers", "वॉशिंग मशीन व डिशवॉशर", ["front-load washer", "heat-pump dryer", "dishwasher"], "premium"),
        ]),
        ("Personal Tech, Laptops & Mobiles", "लैपटॉप, मोबाइल व पर्सनल टेक", "delhi_ncr", "both", "laptop,mobile,nehru-place,gadgets", [
            ("Business, Gaming & Student Laptops", "लैपटॉप व वर्कस्टेशन", ["ultrabooks", "GPU workstations", "MacBooks"], "premium"),
            ("Smartphones, Tablets & Wearables", "स्मार्टफ़ोन, टैबलेट और स्मार्टवॉच", ["flagship phones", "drawing tablets", "smartwatches"], "mid"),
            ("Custom PC Build & Components", "कस्टम पीसी व हार्डवेयर", ["RTX GPU", "NVMe SSD", "4K monitors", "mechanical keyboards"], "mid"),
            ("Audio Headphones, Mics & Webcams", "हेडफ़ोन, माइक व वेबकैम", ["ANC headphones", "podcast mic", "ring light"], "mid"),
        ]),
        ("Home Furniture & Mattresses", "घर का फ़र्नीचर और गद्दे", "delhi_ncr", "both", "furniture,sofa,bed,kirti-nagar", [
            ("Sofas, Recliners & Living Units", "सोफ़ा, रिक्लाइनर व लिविंग यूनिट", ["L-shape sofa", "teak coffee table", "TV console"], "premium"),
            ("King/Queen Beds & Wardrobes", "बेड और अलमारी", ["hydraulic storage bed", "sliding wardrobe", "bedside tables"], "premium"),
            ("Dining Tables & Study Workstations", "डाइनिंग टेबल और स्टडी डेस्क", ["6-seater marble dining", "ergonomic chair", "work desk"], "mid"),
            ("Orthopedic & Latex Mattresses", "ऑर्थोपेडिक व लेटेक्स गद्दे", ["natural latex mattress", "memory foam", "pillows"], "mid"),
        ]),
        ("Home Furnishings, Curtains & Carpets", "पर्दे, कालीन और होम टेक्सटाइल", "delhi_ncr", "both", "curtains,carpets,rugs,panipat", [
            ("Custom Curtains & Roman Blinds", "कस्टम पर्दे व ब्लाइंड्स", ["jacquard drapes", "sheer curtains", "motorised tracks"], "mid"),
            ("Handloom Rugs, Dhurries & Carpets", "कालीन, दरी व रग्स", ["wool tufted rug", "cotton dhurrie", "runner"], "mid"),
            ("Cushion Covers, Throws & Quilts", "कुशन कवर व रजाई", ["jaipur razai", "linen cushions", "sofa throws"], "budget"),
            ("Wallpaper, Wall Panels & Turf", "वॉलपेपर व वॉल पैनल", ["3D PVC panel", "floral wallpaper", "balcony grass turf"], "mid"),
        ]),
        ("School, College & Office Stationery", "स्कूल, कॉलेज व ऑफ़िस स्टेशनरी", "delhi_ncr", "both", "stationery,notebooks,chawri-bazar,office", [
            ("School Bags, Notebooks & Geometry Kits", "स्कूल बैग व कॉपी-किताब", ["ruled registers", "ergonomic bags", "art portfolios"], "budget"),
            ("Office Files, Toners & Printing Paper", "ऑफ़िस फ़ाइल, टोनर व A4 पेपर", ["75gsm reams", "box files", "shredders", "whiteboards"], "budget"),
            ("Executive Pens, Diaries & Planners", "डायरी, प्लानर व प्रीमियम पेन", ["fountain pens", "leather notebooks", "desk organizers"], "mid"),
            ("Bulk Packaging Tapes, Labels & Boxes", "पैकिंग टेप व कार्टन बॉक्स", ["BOPP tape", "thermal labels", "bubble wrap"], "budget"),
        ]),
        ("Art, Craft & Hobby Supplies", "आर्ट, क्राफ़्ट व हॉबी सामग्री", "delhi_ncr", "both", "art,canvas,paint,pottery,diy", [
            ("Canvas, Oil/Acrylic Paints & Brushes", "कैनवास, रंग व ब्रश", ["stretched canvas", "acrylic tubes", "easel stand"], "budget"),
            ("Resin Art, Clay & Candle Making", "रेज़िन आर्ट, क्ले व कैंडल सामग्री", ["epoxy resin", "soy wax", "silicone moulds"], "budget"),
            ("Calligraphy, Scrapbooking & Yarn", "कैलीग्राफी, ऊन व क्राफ़्ट", ["calligraphy nibs", "merino yarn", "embroidery hoops"], "budget"),
            ("Musical Instruments & Studio Gear", "संगीत वाद्ययंत्र", ["acoustic guitar", "harmonium", "tabla", "MIDI keyboard"], "mid"),
        ]),
        ("Books, Granths & Religious Literature", "पुस्तकें और धार्मिक ग्रंथ", "delhi_ncr", "both", "books,gita,nai-sarak,academic", [
            ("Vedas, Puranas, Gita & Puja Manuals", "वेद, पुराण, गीता व पूजा पुस्तकें", ["Gita Press editions", "Sanskrit panchang", "wooden rehal"], "budget"),
            ("School, UPSC & Competitive Books", "प्रतियोगी व शैक्षणिक किताबें", ["NCERT sets", "medical/engineering texts", "atlases"], "budget"),
            ("Fiction, Coffee Table & Children Books", "उपन्यास, बाल साहित्य व कॉफ़ी-टेबल बुक", ["illustrated mythologies", "hardcover art books"], "mid"),
            ("Bulk Library & Book Fair Sourcing", "स्कूल लाइब्रेरी व थोक किताबें", ["library catalog packs", "binding supplies"], "mid"),
        ]),
        ("Everyday Menswear, Womenswear & Kidswear", "दैनिक व फ़ैशन परिधान (महिला, पुरुष, बच्चे)", "delhi_ncr", "both", "clothes,apparel,gandhi-nagar,sarojini", [
            ("Everyday Kurtis, Cotton Suits & Ethnic", "कुर्ती व कॉटन सूट", ["jaipur cotton kurti", "chanderi kurta", "palazzo sets"], "budget"),
            ("Formal Shirts, Trousers & Blazers", "फ़ॉर्मल शर्ट, ट्राउज़र व ब्लेज़र", ["linen shirts", "tailored trousers", "office blazers"], "mid"),
            ("Kids Casual, Winter & Ethnic Wear", "बच्चों के कपड़े", ["organic rompers", "kids kurta-pajama", "puffer jackets"], "budget"),
            ("Innerwear, Loungewear & Activewear", "लाउंजवियर व स्पोर्ट्सवियर", ["breathable tees", "yoga leggings", "cotton pyjamas"], "budget"),
        ]),
        ("Footwear, Handbags & Travel Luggage", "जूते, हैंडबैग और ट्रैवल लगेज", "delhi_ncr", "both", "shoes,bags,luggage,ballimaran", [
            ("Leather Formal, Loafers & Sneakers", "फ़ॉर्मल जूते व स्नीकर्स", ["handmade loafers", "running shoes", "safety boots"], "mid"),
            ("Ethnic Juttis, Mojris & Heels", "पंजाबी जूती, मोजरी व हील्स", ["zari jutti", "kolhapuri chappal", "block heels"], "budget"),
            ("Hard-Shell Trolleys & Backpacks", "ट्रॉली बैग व बैकपैक", ["polycarbonate trolley set", "cabin bags", "duffels"], "mid"),
            ("Daily Tote Bags, Wallets & Belts", "हैंडबैग, वॉलेट व बेल्ट", ["laptop tote", "vegan leather sling", "leather belt"], "budget"),
        ]),
        ("Fitness, Sports & Outdoor Gear", "फ़िटनेस, खेल और आउटडोर सामान", "delhi_ncr", "both", "fitness,gym,cricket,trekking", [
            ("Home Gym Dumbbells, Bench & Treadmill", "होम जिम उपकरण व ट्रेडमिल", ["adjustable dumbbells", "motorised treadmill", "yoga mat"], "mid"),
            ("Cricket, Badminton & Football Kits", "क्रिकेट, बैडमिंटन व खेल किट", ["Kashmir willow bat", "graphite racket", "sports shoes"], "budget"),
            ("Trekking, Camping & Winter Expedition", "ट्रेकिंग व कैंपिंग गियर", ["waterproof tent", "sleeping bag", "thermal layers"], "mid"),
            ("Bicycles & Kids Ride-Ons", "साइकिल व बच्चों के राइड-ऑन", ["hybrid gear cycle", "kids BMX", "helmets"], "mid"),
        ]),
        ("Pet Care, Food & Aquarium Setup", "पालतू पशु देखभाल और एक्वेरियम", "delhi_ncr", "retail", "pets,dog,cat,aquarium", [
            ("Pet Beds, Crates, Leashes & Toys", "पेट बेड, क्रेट व खिलौने", ["orthopedic dog bed", "travel crate", "grooming brush"], "budget"),
            ("Specialty Pet Food & Supplements", "पेट फ़ूड व सप्लीमेंट्स", ["grain-free kibble", "cat litter", "calcium treats"], "budget"),
            ("Planted Aquariums & Terrariums", "एक्वेरियम व फ़िल्टर सेटअप", ["rimless glass tank", "canister filter", "CO2 kit"], "mid"),
            ("Pet Winter Wear & Travel Carriers", "सर्दियों के कपड़े व कैरियर", ["dog sweater", "airline pet carrier"], "budget"),
        ]),
        ("Home Garden, Plants & Terrace Kitchen", "होम गार्डन, पौधे और टेरेस खेती", "delhi_ncr", "both", "plants,nursery,pots,terrace-garden", [
            ("Indoor Air-Purifying & Bonsai Plants", "इनडोर पौधे व बोनसाई", ["areca palm", "snake plant", "ficus bonsai"], "budget"),
            ("Ceramic, Terracotta & Grow-Bag Pots", "गमले व ग्रो-बैग्स", ["terracotta planters", "HDPE grow bags", "railing pots"], "budget"),
            ("Coco-Peat, Compost & Drip Kits", "खाद, मिट्टी व ड्रिप सिंचाई", ["vermicompost", "cocopeat blocks", "drip irrigation kit"], "budget"),
            ("Balcony Furniture & Solar Lanterns", "बालकनी फ़र्नीचर व सोलर लाइट", ["wicker chairs", "swing jhula", "solar garden spikes"], "mid"),
        ]),
        ("Home Medical, Elderly Care & Mobility", "बुज़ुर्गों की देखभाल और होम मेडिकल सामान", "delhi_ncr", "both", "wheelchair,bp-monitor,elderly,bhagirath", [
            ("Wheelchairs, Walkers & Hospital Beds", "व्हीलचेयर, वॉकर व मेडिकल बेड", ["foldable wheelchair", "electric recliner bed", "air mattress"], "mid"),
            ("BP Monitors, Nebulisers & Oxygen Gear", "बीपी मशीन व मेडिकल डिवाइस", ["digital BP monitor", "oximeter", "oxygen concentrator"], "mid"),
            ("Adult Diapers, Grab Bars & Bathroom Safety", "बाथरूम सेफ़्टी व केयर किट", ["anti-slip mats", "wall grab rails", "commode chair"], "budget"),
            ("Physiotherapy & Pain Relief Devices", "फ़िज़ियोथेरेपी उपकरण", ["TENS machine", "infrared lamp", "hot-cold packs"], "budget"),
        ]),
        ("Seasonal Monsoon & Extreme Winter Wear", "मानसून और कड़ाके की सर्दी की शॉपिंग", "delhi_ncr", "both", "winter,woolen,monsoon,heater,majnu-ka-tilla", [
            ("Thermals, Parkas & Heavy Woollens", "थर्मल, जैकेट और ऊनी कपड़े", ["merino thermals", "down jackets", "woollen mufflers"], "mid"),
            ("Room Heaters, Oil Radiators & Geysers", "रूम हीटर और गीज़र", ["OFR oil heater", "instant geyser", "electric blanket"], "mid"),
            ("Quilts, Blankets & Heavy Bedding", "रजाई, कंबल और बेडिंग", ["mink blankets", "cotton-filled razai", "flannel sheets"], "mid"),
            ("Raincoats, Umbrellas & Dehumidifiers", "रेनकोट, छाता व डीह्यूमिडिफ़ायर", ["windproof umbrella", "seam-sealed raincoat", "room dehumidifier"], "budget"),
        ]),
        ("Dry Fruits, Spices & Authentic Pantry", "सूखे मेवे, मसाले व प्रामाणिक किराना", "delhi_ncr", "both", "khari-baoli,spices,dry-fruits,saffron", [
            ("Kashmiri Saffron, Almonds & Walnuts", "केसर, बादाम व अखरोट", ["mongra saffron", "mamra almonds", "walnut kernels"], "mid"),
            ("Whole Spices, Hing & Tea Blends", "साबुत मसाले, हींग व चाय पत्ती", ["irandi hing", "malabar pepper", "Darjeeling first flush"], "budget"),
            ("A2 Cow Ghee, Honey & Cold-Pressed Oils", "A2 घी, शहद व कच्ची घानी तेल", ["bilona ghee", "forest honey", "wood-pressed mustard oil"], "mid"),
            ("Bulk Wedding Pantry & Mithai Raw Material", "शादी रसोई के लिए थोक किराना", ["cashew sacks", "pistachio", "pure silver varq"], "mid"),
        ]),
        ("Eyewear, Lenses & Optical Shopping", "चश्मा, लेंस और ऑप्टिकल्स", "delhi_ncr", "both", "glasses,frames,ballimaran,optical", [
            ("Prescription Frames & Blue-Cut Lenses", "प्रिस्क्रिप्शन फ़्रेम व ब्लू-कट लेंस", ["titanium frames", "progressive lenses", "photochromic"], "mid"),
            ("Sunglasses & Polarised Driving Glasses", "सनग्लासेस व पोलराइज़्ड चश्मे", ["UV400 aviators", "driving glasses", "clip-ons"], "mid"),
            ("Bulk Optical Frames & Display Racks", "थोक चश्मा फ़्रेम व डिस्प्ले", ["acetate bulk lots", "microfiber cloths", "cases"], "budget"),
            ("Sports & Protective Eyewear", "स्पोर्ट्स व सेफ़्टी गॉगल्स", ["swim prescription goggles", "cycling shades"], "budget"),
        ]),
        ("Home Safety, Locks & Smart Security", "घर की सुरक्षा, ताले और स्मार्ट लॉक", "delhi_ncr", "both", "cctv,smart-lock,safe,fire", [
            ("Biometric Door Locks & Video Bells", "स्मार्ट डोर लॉक व वीडियो डोरबेल", ["fingerprint door lock", "Wi-Fi video bell", "smart peephole"], "mid"),
            ("Home CCTV Cameras & NVR Kits", "सीटीवी कैमरा किट", ["4MP Wi-Fi cam", "4-channel NVR", "outdoor solar cam"], "mid"),
            ("Fireproof Locker Safes & Cash Boxes", "फ़ायरप्रूफ़ तिजोरी व लॉकर", ["digital home safe", "jewellery locker", "cash box"], "mid"),
            ("Smoke Detectors & Home Extinguishers", "स्मोक अलार्म व अग्निशामक", ["CO/smoke alarm", "ABC fire extinguisher", "gas leak sensor"], "budget"),
        ]),
    ],
    "marriage_lifecycle": [
        ("Roka & Engagement (Sagai) Shopping", "रोका और सगाई शॉपिंग", "delhi_ncr", "both", "roka,engagement,ring,platter", [
            ("Ring Platter, Shagun Envelopes & Thali", "रिंग थाली व शगुन लिफ़ाफ़े", ["floral ring platter", "velvet shagun box", "chandi coin"], "mid"),
            ("Engagement Gown, Tuxedo & Indowestern", "सगाई गाउन व इंडो-वेस्टर्न", ["cocktail gown", "bespoke tuxedo", "embroidered saree"], "premium"),
            ("Engagement Rings & Couple Bands", "सगाई की अंगूठियाँ", ["hallmarked gold bands", "solitaire ring", "platinum bands"], "premium"),
            ("Dry-Fruit Baskets & Tilak Trays", "तिलक ट्रे व ड्राई-फ़्रूट टोकरी", ["trousseau baskets", "saffron hampers", "silver bowls"], "mid"),
        ]),
        ("Haldi Ceremony Shopping", "हल्दी रस्म शॉपिंग", "delhi_ncr", "both", "haldi,yellow,floral,urli", [
            ("Organic Haldi, Sandalwood & Rosewater", "शुद्ध हल्दी, चंदन व गुलाबजल", ["kasturi haldi", "brass urli", "marigold petals"], "budget"),
            ("Yellow Outfits for Bride, Groom & Family", "परिवार के लिए पीले परिधान", ["yellow kurta sets", "leheriya saree", "floral dupattas"], "mid"),
            ("Floral Jewellery (Phoolon Ka Shringar)", "फूलों के गहने", ["mogra maang tikka", "floral kaleere", "gota bangles"], "budget"),
            ("Haldi Brass Tubs, Matkas & Seating", "पीतल की परात व सजावट", ["brass parat", "decorated earthen pots", "gaddas"], "mid"),
        ]),
        ("Mehendi Ceremony Shopping", "मेहंदी रस्म शॉपिंग", "delhi_ncr", "both", "mehendi,favours,gota,bangles", [
            ("Fresh Sojat Henna & Mehendi Favours", "सोजत मेहंदी व मेहंदी उपहार", ["organic cones", "potli favours", "lac bangles", "mirror jhumkas"], "budget"),
            ("Green/Pastel Lehengas & Indo-Western", "मेहंदी लहंगा व परिधान", ["sage green lehenga", "floral cape set", "printed bandhgala"], "mid"),
            ("Mehendi Cushion Seating & Umbrella Decor", "मेहंदी गद्दे व छतरी सजावट", ["rajasthani umbrellas", "gota cushions", "dreamcatchers"], "mid"),
            ("Bridal Mehendi Aftercare & Oils", "मेहंदी तेल व देखभाल किट", ["eucalyptus oil", "clove balm"], "budget"),
        ]),
        ("Sangeet & Cocktail Night Shopping", "संगीत व कॉकटेल शॉपिंग", "delhi_ncr", "both", "sangeet,cocktail,props,choreography", [
            ("Shimmer Lehengas, Sarees & Tuxedos", "संगीत गाउन, लहंगा व सूट", ["sequin saree", "mirror lehenga", "velvet tuxedo"], "premium"),
            ("Dance Props, Led Batons & Confetti", "डांस प्रॉप्स व कन्फ़ेटी", ["LED foam sticks", "vintage umbrellas", "cold pyro"], "budget"),
            ("Guest Welcome Bands & Hangover Kits", "गेस्ट वेलकम किट्स", ["custom wristbands", "mini recovery kits", "custom coasters"], "budget"),
            ("Sangeet Stage & Sound Essentials", "संगीत स्टेज व साउंड", ["DJ console", "dance floor mats", "LED spotlights"], "mid"),
        ]),
        ("Bridal Lehenga & Trousseau", "दुल्हन का लहंगा और ट्रूसो", "delhi_ncr", "retail", "bridal,lehenga,chandni-chowk,trousseau", [
            ("Heritage Zardosi & Velvet Lehengas", "ज़रदोज़ी व ब्राइडल लहंगा", ["handworked red lehenga", "double dupatta set", "custom latkans"], "premium"),
            ("Bridal Trousseau Sarees & Suits", "ट्रूसो साड़ी व अनारकली", ["banarasi katan", "paithani", "chanderi suits"], "premium"),
            ("Trousseau Trunks, Hangers & Garment Bags", "ट्रूसो बॉक्स व पैकिंग", ["acrylic saree boxes", "quilted trunks", "velvet hangers"], "mid"),
            ("Bridal Footwear, Clutches & Potlis", "दुल्हन की जूती व पोटली", ["embroidered wedges", "zardozi potli", "pearl clutch"], "mid"),
        ]),
        ("Groom Sherwani, Safa & Accessories", "दूल्हे की शेरवानी, साफ़ा व एक्सेसरीज़", "delhi_ncr", "both", "groom,sherwani,safa,kalgi", [
            ("Bespoke Sherwani, Achkan & Indo-Western", "शेरवानी व अचकन", ["silk sherwani", "churidar", "embroidered stole"], "premium"),
            ("Pagdi, Safa, Kalgi & Sehra", "पगड़ी, साफ़ा, कलगी व सेहरा", ["bandhej safa", "kundan kalgi", "pearl sehra", "barati safas"], "mid"),
            ("Ceremonial Sword, Mojri & Brooch", "तलवार, मोजरी व ब्रोच", ["royal scabbard", "velvet mojri", "pearl haar"], "mid"),
            ("Groom Trousseau Suits & Shirts", "दूल्हे के सूट व शर्ट", ["3-piece suits", "linen shirts", "silk ties"], "mid"),
        ]),
        ("Wedding Jewellery (Gold, Polki & Bridal Rental)", "विवाह आभूषण (सोना, पोल्की व ब्राइडल सेट)", "delhi_ncr", "retail", "jewellery,polki,kundan,kucha-mahajani", [
            ("Hallmarked Gold & Polki Sets", "हॉलमार्क सोना व पोल्की सेट", ["rani haar", "jadau choker", "jhumkas", "mangalsutra"], "luxury"),
            ("Kundan & Semi-Precious Bridal Sets", "कुंदन व सेमी-प्रेशियस सेट", ["chooda", "kalire", "matha patti", "nath"], "mid"),
            ("Silver Payal, Bichhiya & Gift Articles", "चाँदी की पायल, बिछिया व उपहार", ["bridal payal", "silver sindoor box", "puja thali"], "mid"),
            ("Family Gifting Jewellery (Gold/Silver)", "परिवार को देने वाले गहने", ["gold coins", "earring pairs", "mens rings"], "premium"),
        ]),
        ("Barat, Ghodi, Doli & Band Accessories", "बारात, घोड़ी, डोली व बैंड सामग्री", "delhi_ncr", "both", "barat,doli,chawar,umbrella", [
            ("Barat Safas & Stoles in Bulk", "बारातियों के साफ़े (बल्क)", ["50/100 bandhani safas", "brooch pins", "stoles"], "budget"),
            ("Royal Chawar, Vintage Car Ribbon & Chattar", "चँवर, छतर व गाड़ी सजावट", ["silver chawar", "velvet umbrella", "floral car net"], "mid"),
            ("Doli / Phoolon Ki Chadar", "डोली व फूलों की चादर", ["custom phoolon ki chadar", "palanquin frame", "brass bells"], "mid"),
            ("Shagun Garland & Currency Notes Garlands", "मिलनी माला व उपहार", ["satin milni garlands", "cardamom garlands"], "budget"),
        ]),
        ("Mandap, Jaimala & Pheras Samagri", "मंडप, जयमाला व विवाह फेरे की सामग्री", "delhi_ncr", "both", "mandap,feres,jaimala,varmala", [
            ("Complete Vedic Vivah Puja Samagri", "संपूर्ण वैदिक विवाह सामग्री", ["havan kund", "gathbandhan cloth", "mango wood", "samidha"], "budget"),
            ("Varmala / Jaimala Fresh Garlands", "जयमाला के ताज़े हार", ["rose-mogra varmala", "orchid garlands", "lotus jaimala"], "mid"),
            ("Kanyadaan Brass Kalash, Patra & Asana", "कन्यादान के बर्तन व आसन", ["brass thali", "kusha mats", "wooden chowki"], "mid"),
            ("Mandap Bells, Kalire & Banana Pillars", "मंडप सजावट सामग्री", ["brass bells", "banana leaf bundles", "clay diyas"], "budget"),
        ]),
        ("Bhaji Boxes, Milni & Return Favours", "भाजी के डिब्बे, मिलनी और रिटर्न गिफ़्ट्स", "delhi_ncr", "both", "bhaji,favours,milni,boxes", [
            ("Custom Wedding Bhaji & Mithai Boxes", "शादी की भाजी व मिठाई बॉक्स", ["rigid gold-foil boxes", "4-jar dry fruit packs"], "mid"),
            ("Milni Sarees, Kurta Fabrics & Blankets", "मिलनी कपड़े व कंबल (बल्क)", ["gift sarees", "suit lengths", "pashmina stoles"], "mid"),
            ("Outstation Guest Room Hampers", "होटल रूम वेलकम बास्केट", ["custom water tags", "snacks", "herbal tea", "itinerary card"], "budget"),
            ("Eco-Friendly Brass & Terracotta Favours", "पीतल व टेराकोटा रिटर्न गिफ़्ट", ["mini urli", "brass diyas", "seed bombs"], "budget"),
        ]),
        ("Wedding Stationery, Cards & Custom Packaging", "शादी के कार्ड व कस्टम पैकेजिंग", "delhi_ncr", "both", "wedding-cards,chawri-bazar,printing", [
            ("Boxed, Acrylic & Laser-Cut Invites", "बॉक्स व लेज़र-कट निमंत्रण पत्र", ["acrylic cards", "velvet box invites", "scroll invites"], "mid"),
            ("Shagun Envelopes, Tags & Stickers", "शगुन लिफ़ाफ़े व लगेज टैग", ["foil-stamped lifafa", "car decals", "hamper ribbons"], "budget"),
            ("Digital Video & Interactive E-Invites", "डिजिटल ई-इनवाइट व वीडियो कार्ड", ["animated save-the-date", "RSVP QR cards"], "budget"),
            ("Custom Printed Carry Bags (Bulk)", "प्रिंटेड कैरी बैग (बल्क)", ["kraft bags", "non-woven cloth bags", "satin pouches"], "budget"),
        ]),
        ("Vidai & Bride Griha Pravesh", "विदाई और नववधू गृह-प्रवेश", "delhi_ncr", "both", "vidai,griha-pravesh,kalash", [
            ("Vidai Rice, Coconut & Shagun Kit", "विदाई व चावल रस्म सामग्री", ["puffed rice", "silver coin", "embroidered thali"], "budget"),
            ("Griha Pravesh Kalash, Alta & Toran", "गृह-प्रवेश कलश व आलता थाली", ["copper kalash", "alta bowl", "mango-leaf toran"], "budget"),
            ("Nayi Dulhan Room & Puja Setup", "नववधू कक्ष व पहली रसोई सामग्री", ["silver bowl", "kesar milk set", "silk bedding"], "mid"),
            ("Mooh Dikhai Gift Envelopes & Jewellery", "मुँह-दिखाई के उपहार", ["gold pendants", "silver coins", "silk sarees"], "premium"),
        ]),
        ("Baby Shower (Godh Bharai / Seemantham)", "गोद भराई शॉपिंग", "delhi_ncr", "both", "godh-bharai,baby-shower,decor", [
            ("Expectant Mother Sarees & Shringar", "गर्भवती माँ के लिए साड़ी व श्रृंगार", ["silk saree", "green glass bangles", "gajra", "mehendi"], "mid"),
            ("Godh Bharai Fruit, Dry Fruit & Coconut Basket", "गोद भराई टोकरी व मेवे", ["dry coconut", "seasonal fruits", "custom wicker basket"], "budget"),
            ("Gender-Neutral Theme Decor & Cake Props", "गोद भराई सजावट", ["oh baby neon", "pastel balloons", "welcome easel"], "budget"),
            ("Return Gifts for Elders & Guests", "मेहमानों के लिए उपहार", ["silver spoons", "sweet boxes", "pouch favours"], "budget"),
        ]),
        ("Newborn Welcome, Chhathi & Naming (Namkaran)", "नवजात स्वागत, छठी व नामकरण संस्कार", "delhi_ncr", "both", "newborn,chhathi,namkaran,silver", [
            ("Organic Muslin Clothes, Jhabla & Cradle", "नवजात के सूती कपड़े व झूला", ["malmal jhabla", "wooden palna", "mosquito net"], "budget"),
            ("Chhathi & Namkaran Puja Kits", "छठी व नामकरण पूजा सामग्री", ["yellow vastras", "havan kit", "kajal box", "silver ghungroo"], "budget"),
            ("Silver Bowl, Spoon & Nazariya Bracelets", "चाँदी की कटोरी-चम्मच व नज़रबट्टू", ["hallmarked feeding spoon", "black-bead nazariya"], "mid"),
            ("Birth Announcement Sweet & Ladoo Boxes", "लड्डू व मिठाई वितरण बॉक्स", ["gond laddoo boxes", "printed name tags"], "mid"),
        ]),
        ("Annaprashan (First Solid Food Ceremony)", "अन्नप्राशन संस्कार शॉपिंग", "delhi_ncr", "both", "annaprashan,silver-thali,mukut", [
            ("Baby Silver Thali, Katori & Spoon Set", "बच्चे का चाँदी का थाली-कटोरी सेट", ["925 silver set", "engraved bowl", "mini tumbler"], "mid"),
            ("Baby Dhoti-Kurta / Pattu Pavadai & Mukut", "शिशु धोती-कुर्ता व मुकुट", ["silk dhoti", "tiny mukut", "patka"], "budget"),
            ("Vedic Symbol Tray (Book, Pen, Coin, Clay)", "भविष्य चयन ट्रे (पुस्तक, कलम आदि)", ["decorated wooden tray", "mini flute", "gold coin"], "budget"),
            ("Family Feast & Return Gift Hampers", "अन्नप्राशन भोज व उपहार", ["custom mithai packs", "steel baby bowls"], "mid"),
        ]),
        ("Mundan Sanskar (First Haircut Ceremony)", "मुंडन संस्कार शॉपिंग", "delhi_ncr", "both", "mundan,ritual,kashi,haridwar", [
            ("Mundan Ritual Thali, New Scissors & Cloth", "मुंडन थाली, नई कैंची व वस्त्र", ["brass bowl", "yellow cloth", "turmeric paste", "new razor"], "budget"),
            ("Barber (Nai) Daan & Pandit Dakshina Packs", "नाई व पंडित दान सामग्री", ["kurta-dhoti pack", "brass kalash", "dry ration kit"], "budget"),
            ("Kashi / Haridwar / Temple Travel Kits", "तीर्थ यात्रा मुंडन किट", ["portable havan samagri", "towels", "thermos flasks"], "budget"),
            ("Post-Mundan Celebration & Feast Supplies", "मुंडन भोज व उपहार", ["disposable leaf plates", "boondi laddoo boxes"], "mid"),
        ]),
        ("Janeu / Upanayanam (Sacred Thread)", "जनेऊ / उपनयन संस्कार", "delhi_ncr", "both", "janeu,upanayanam,dhoti,yagnopavit", [
            ("Yagnopavit Threads, Palash Dand & Deer-Skin/Mat", "जनेऊ, पलाश दंड व आसन", ["cotton janeu", "kusha asana", "palash staff", "kamandal"], "budget"),
            ("Batuk (Boy) Dhoti, Pitambari & Bhiksha Bag", "बटुक धोती, पीतांबरी व भिक्षा झोली", ["yellow silk dhoti", "angavastram", "bhiksha bag"], "budget"),
            ("Mama-Mami & Relatives Gift Clothes", "मामा पक्ष व मेहमान वस्त्र", ["banarasi sarees", "dhoti-kurta sets"], "mid"),
            ("Large Yagya & Havan Samagri", "यज्ञ व हवन सामग्री", ["mango wood", "pure cow ghee", "navagraha samidha"], "mid"),
        ]),
        ("Griha Pravesh (Housewarming Ritual)", "गृह-प्रवेश पूजा व उत्सव", "delhi_ncr", "both", "griha-pravesh,vastu,havan", [
            ("Vastu Puja, Navagraha & Havan Samagri", "वास्तु पूजा व हवन किट", ["copper kalash", "vastu yantra", "9-grain pack", "cow ghee"], "budget"),
            ("Brass Milk Boiling Vessel & Stove Kit", "दूध उबालने का नया पीतल बर्तन", ["brass patila", "decorative diya", "mango leaves"], "mid"),
            ("Main Door Toran, Swastik & Nameplate", "तोरण व मुख्य द्वार नेमप्लेट", ["brass nameplate", "marigold strings", "silver swastik"], "mid"),
            ("Housewarming Gift Return Packs", "मेहमान वापसी उपहार", ["copper tumblers", "mini tulsi pots", "sweet boxes"], "mid"),
        ]),
        ("Bhoomi Pujan & New Vehicle Puja", "भूमि पूजन व नया वाहन पूजा", "delhi_ncr", "both", "bhoomi-pujan,shilanyas,vehicle-puja", [
            ("Copper Nag-Nagin, Kalash & Silver Bricks", "ताँबे के नाग-नागिन व चाँदी की ईंट", ["silver kachhua", "brass spade", "5-brick set", "red cloth"], "mid"),
            ("Panchratna, Coral & Foundation Samagri", "पंचरत्न व शिलान्यास सामग्री", ["navratna stones", "supari", "coconut", "ghee"], "budget"),
            ("New Car / Bike Puja & Lemon-Chilli Kit", "नए वाहन की पूजा किट", ["hanuman idol for dashboard", "garland", "camphor"], "budget"),
            ("Ribbon Cutting & Inaugural Tent Gear", "उद्घाटन रिबन व शामियाना", ["satin ribbon", "brass scissors", "welcome board"], "budget"),
        ]),
        ("Satyanarayan Katha, Rudrabhishek & Vastu", "सत्यनारायण कथा, रुद्राभिषेक व घर पूजा", "delhi_ncr", "both", "katha,rudrabhishek,havan,puja", [
            ("Katha Book, Chowki & Panchamrit Vessels", "कथा पुस्तक व पंचामृत पात्र", ["wooden chowki", "yellow cloth", "brass panchapatra"], "budget"),
            ("Rudrabhishek Belpatra, Dhatura & Milk Kit", "रुद्राभिषेक सामग्री", ["parthiv shivling clay", "belpatra", "sugarcane juice", "bhasma"], "budget"),
            ("Charnamrit Cups, Leaf Plates & Prasad Packs", "दोने, पत्तल व प्रसाद पैक", ["sal-leaf bowls", "kraft prasad boxes"], "budget"),
            ("Puja Mandir & Wooden Temple Shopping", "घर के लिए लकड़ी/मार्बल मंदिर", ["sheesham temple", "makrana marble mandir", "LED focus"], "premium"),
        ]),
        ("60th Birthday (Shashtipoorti) & Retirement", "साठवाँ जन्मदिन (षष्टिपूर्ति) व रिटायरमेंट", "delhi_ncr", "both", "shashtipoorti,retirement,elders", [
            ("Kalash Abhishekam & 60-Year Puja Kit", "षष्टिपूर्ति कलश व पूजा सामग्री", ["copper kalash sets", "silk dhoti-saree", "rudraksha mala"], "mid"),
            ("Gold/Silver Memento Plaques & Photo Books", "रिटायरमेंट मोमेंटो व फ़ोटोबुक", ["engraved trophy", "leather album", "framed family tree"], "mid"),
            ("Senior Comfort & Heritage Gifts", "वरिष्ठ जन उपहार", ["cashmere shawl", "recliner chair", "pilgrimage kit"], "premium"),
            ("Banquet Decor & Acoustic Devotional Band", "भोज सजावट व भजन मंडली सेट", ["floral garland backdrop", "acoustic instruments"], "mid"),
        ]),
        ("Antyeshti / Antim Sanskar (Cremation & Death Rites)", "अंत्येष्टि / अंतिम संस्कार सामग्री", "delhi_ncr", "both", "antim-sanskar,arthi,cremation,emergency", [
            ("Emergency Arthik/Bier Bamboo, Kafan & Rassi", "तत्काल अर्थी, बाँस, कफ़न व रस्सी", ["bamboo bier sticks", "white cotton kafan", "pitambari", "matti kalash"], "budget"),
            ("Sandalwood, Camphor, Ghee & Samagri", "चंदन, घी, कपूर व हवन सामग्री", ["sandalwood logs", "cow dung cakes", "pure ghee", "ral/loban"], "budget"),
            ("Asthi Kalash & Immersion Travel Pack", "अस्थि कलश व हरिद्वार यात्रा किट", ["copper/earthen asthi kalash", "red cloth bag", "panchgavya"], "budget"),
            ("24x7 Rapid Concierge Dispatch Pack", "तुरंत डिलीवरी संपूर्ण अंत्येष्टि किट", ["complete 32-item packed box", "ambulance/hearse coordination"], "budget"),
        ]),
        ("Chautha, Uthala & Prayer Meet Setup", "चौथा, उठावनी और शोक सभा व्यवस्था", "delhi_ncr", "both", "chautha,prayer-meet,shok-sabha", [
            ("Portrait Framing, White Floral Garland & Stand", "तस्वीर फ़्रेम व सफ़ेद फूल माला", ["wooden photo frame", "rajnigandha garland", "easel"], "budget"),
            ("White Gaddas, Chandni & Tent Seating", "सफ़ेद गद्दे, चाँदनी व शामियाना", ["white sheets", "bolsters", "silent coolers", "shoe racks"], "mid"),
            ("Bhajan Sound System & Shok Patra Cards", "भजन साउंड व शोक पत्र छपाई", ["wireless mic", "condolence cards", "water bottles"], "budget"),
            ("Community Hall Booking & Refreshment Tea", "हॉल व्यवस्था व सादा जलपान", ["paper cups", "mineral water boxes", "napkins"], "budget"),
        ]),
        ("Terahvin, Barsi & Shraddha / Pind Daan", "तेरहवीं, बरसी और श्राद्ध / पिंड दान", "delhi_ncr", "both", "terahvin,shraddha,pind-daan,brahmin-bhoj", [
            ("Pind Daan, Til, Kusha & Tarpan Kits", "पिंड दान, काला तिल व तर्पण किट", ["barley flour", "black sesame", "copper tamra-patra", "kusha rings"], "budget"),
            ("Brahmin Bhoj Utensils & Daan Vastras", "ब्राह्मण भोज बर्तन व दान वस्त्र", ["13 steel thali-tumbler sets", "dhoti-kurta", "umbrellas", "slippers"], "mid"),
            ("Pagdi Rasam Turban & Family Shawls", "पगड़ी रस्म साफ़ा व शॉल", ["pink/white turbans", "cotton towels", "woollen shawls"], "budget"),
            ("Large-Scale Terahvin Feast Supply", "तेरहवीं भोज व पत्तल सामग्री", ["biodegradable thalis", "bulk ration", "halwai utensils"], "mid"),
        ]),
        ("Custom Astrology, Rudraksha & Ratna Buying", "ज्योतिष, रुद्राक्ष व प्रमाणित रत्न", "delhi_ncr", "retail", "gemstones,rudraksha,panna,neelam", [
            ("Lab-Certified Navratna Gemstones", "लैब-सर्टिफ़ाइड रत्न", ["yellow sapphire (Pukhraj)", "blue sapphire", "emerald", "coral"], "luxury"),
            ("Authentic Nepali/Indonesian Rudraksha", "असली नेपाली रुद्राक्ष", ["1 to 14 mukhi beads", "kantha mala", "lab certificate"], "premium"),
            ("Panchdhatu, Copper & Silver Yantras", "पंचधातु व ताँबे के यंत्र", ["Shree Yantra", "Meru Yantra", "silver pendant rings"], "mid"),
            ("Kundali & Vastu Consultation Accessories", "कुंडली व वास्तु उपाय सामग्री", ["vastu pyramids", "sea salt", "brass tortoise"], "budget"),
        ]),
        ("Sibling Raksha, Sacred Pilgrimage & Temple Kits", "तीर्थ यात्रा और मंदिर चढ़ावा किट", "delhi_ncr", "both", "pilgrimage,yatra,chardham,vaishno-devi", [
            ("Char Dham / Amarnath / Vaishno Devi Gear", "चारधाम व पहाड़ी यात्रा किट", ["rain poncho", "trek pole", "thermos", "woollen gloves"], "budget"),
            ("Kumbh / Ganga Snan Copper & Vastras", "गंगा स्नान व तर्पण किट", ["copper gangajali", "quick-dry gamcha", "waterproof pouch"], "budget"),
            ("Temple Prasad & Poshak Offerings", "मंदिर पोशाक व चढ़ावा", ["velvet deity vastra", "pure camphor", "brass ghanti"], "budget"),
            ("Senior Citizen Yatra Comfort Kit", "वरिष्ठ तीर्थयात्री आराम किट", ["foldable stick seat", "neck pillow", "first-aid pouch"], "budget"),
        ]),
        ("Destination Wedding Travel & Guest Logistics Kit", "डेस्टिनेशन वेडिंग ट्रैवल और लॉजिस्टिक्स शॉपिंग", "pan_india", "both", "destination-wedding,jaipur,udaipur,jim-corbett", [
            ("Bride/Groom Packing & Airport Bags", "वेडिंग ट्रैवल पैकिंग", ["hard garment trunks", "jewellery safes", "hat boxes"], "mid"),
            ("Outstation Barati Welcome Bags", "डेस्टिनेशन गेस्ट बैग", ["jute welcome totes", "sunscreen", "shades", "luggage tags"], "budget"),
            ("Weather Gear (Heaters / Mist Fans / Umbrellas)", "मौसम के हिसाब से गियर", ["shawls for lawn night", "mini umbrellas", "hand fans"], "mid"),
            ("Local Artisan Sourcing per Wedding City", "उदयपुर/जयपुर लोकल शॉपिंग", ["blue pottery favours", "bandhani dupattas", "lac bangles"], "mid"),
        ]),
        ("Interfaith & Regional Wedding Custom Kits", "क्षेत्रीय व विभिन्न समुदायों के विवाह संस्कार", "delhi_ncr", "both", "anand-karaj,nikah,bengali,south-indian", [
            ("Sikh Anand Karaj (Rumala, Choora, Kirpan)", "आनंद कारज सामग्री", ["embroidered rumala sahib", "grooms kirpan", "red choora"], "mid"),
            ("Bengali Biye (Topor, Mukut, Shankha-Pola)", "बंगाली विवाह सामग्री", ["shola topor", "red mukut", "shankha-pola", "tatwa trays"], "mid"),
            ("South Indian Muhurtham (Kanjeevaram, Thalappu)", "दक्षिण भारतीय विवाह सामग्री", ["kanjeevaram silk", "mallipoo flowers", "brass kuthuvilakku"], "premium"),
            ("Muslim Nikah (Nikahnama, Mehr & Sehra)", "निकाह सामग्री", ["calligraphed nikahnama", "floral veil", "crystal dry-fruit trays"], "mid"),
        ]),
        ("Wedding Jewellery & Bridal Attire Rental Sourcing", "किराये के ब्राइडल लहंगे व जूलरी सोर्सिंग", "delhi_ncr", "retail", "rental,lehenga-rent,jewellery-rent", [
            ("Designer Lehenga & Sherwani Rentals", "डिज़ाइनर लहंगा/शेरवानी रेंटल", ["bridal velvet lehenga rental", "groom indo-western rental"], "mid"),
            ("Heavy Bridal Kundan Jewellery Rental", "ब्राइडल जूलरी रेंटल", ["bridal choker set rental", "passa & hathphool rental"], "budget"),
            ("Pre-Wedding Shoot Props & Gowns", "प्री-वेडिंग शूट गाउन", ["long trail gowns", "smoke bombs", "vintage props"], "mid"),
            ("Alteration & Express Dry-Clean Add-Ons", "फ़िटिंग व ड्राई-क्लीन सेवा", ["express steam press", "blouse padding adjustment"], "budget"),
        ]),
        ("Family Legacy & Heirloom Restoration Shopping", "पैतृक वस्त्र, आभूषण व वस्तु संरक्षण", "delhi_ncr", "retail", "heirloom,restoration,saree-conservation", [
            ("Pure Zari Polishing & Antique Saree Repair", "असली ज़री पॉलिश व साड़ी मरम्मत", ["muslin preservation bags", "acid-free tissue"], "mid"),
            ("Heritage Jewellery Resetting & Testing", "पुराने गहनों की री-सेटिंग", ["hallmark testing", "jadau pearl re-stringing"], "premium"),
            ("Brass/Silver Heirloom Buffing & Engraving", "चाँदी-पीतल बर्तन पॉलिश व रीस्टोर", ["tarnish-free velvet wraps", "engraving service"], "budget"),
            ("Archival Photo Albums & Lineage Books", "पारिवारिक फ़ोटो आर्काइव", ["archival photo boxes", "linen memory books"], "mid"),
        ]),
    ],
    "events_gatherings": [
        ("Ganesh Puja Mega Pandal Setup", "गणेश पूजा बड़ा पंडाल सेटअप", "delhi_ncr", "both", "ganesh,pandal,murti,visarjan", [
            ("Eco-Friendly Ganesh Murti Sourcing", "ईको-फ़्रेंडली गणेश मूर्ति", ["shadu clay idols", "natural paints", "custom height idols"], "mid"),
            ("Waterproof Pandal Truss & Canopy", "वॉटरप्रूफ़ पंडाल व टेंट", ["german hanger tent", "flex arches", "carpet flooring"], "commercial"),
            ("Visarjan Dhol-Tasha, Truck Decor & Tank", "विसर्जन ढोल-ताशा व कुंड", ["flower truck decor", "portable immersion tank", "gulal"], "mid"),
            ("Modak, Aarti Thali & Daily Prasad Bulk", "मोदक व दैनिक प्रसाद (बल्क)", ["ukadiche modak boxes", "camphor bulk", "brass aarti lamps"], "mid"),
        ]),
        ("Durga Puja Pandal & Cultural Event", "दुर्गा पूजा पंडाल व सांस्कृतिक आयोजन", "delhi_ncr", "both", "durga-puja,dhak,sindoor-khela,bhog", [
            ("Devi Murti & Chandi-Pandal Artisans", "माँ दुर्गा मूर्ति व थीम पंडाल", ["clay idols", "bamboo-cloth pandal art", "chandmala"], "commercial"),
            ("Dhak, Shankh & Sandhya Aarti Gear", "ढाक, शंख व आरती सामग्री", ["108 earthen diyas", "dhunuchi", "shankh", "dhak drums"], "mid"),
            ("Community Bhog Kitchen & Leaf Plates", "भोग रसोई व पत्तल (बल्क)", ["jumbo degs", "sal-leaf thalis", "5000-guest ration"], "commercial"),
            ("Sindoor Khela Sarees & Dhakai Wear", "सिंदूर खेला साड़ी (बल्क/रिटेल)", ["laal-paar cotton sarees", "dhakai jamdani", "sindoor boxes"], "mid"),
        ]),
        ("Mata Ki Chowki, Jagran & Bhajan Sandhya", "माता की चौकी, जागरण और भजन संध्या", "delhi_ncr", "both", "jagran,chowki,darbar,sound", [
            ("Jhanki Darbar Frame, Chhatar & Jyot", "दरबार सजावट व अखंड ज्योत", ["golden darbar backdrop", "silver chhatar", "brass akhand jyot"], "mid"),
            ("Acoustic & Devotional Sound System", "जागरण साउंड व माइक सेटअप", ["harmonium mics", "line-array speakers", "stage monitors"], "mid"),
            ("Red Chunri, Moli & Prasad Kits (Bulk)", "चुनरी, मौली व प्रसाद पैकेट", ["500 mata chunri", "makhana-mishri packs", "coconut"], "budget"),
            ("Floor Gaddas, Chandni & Halwai Setup", "जमीन बैठक व हलवाई सामग्री", ["bolster seating", "gas bhattis", "tea dispensers"], "mid"),
        ]),
        ("Ramleela, Dussehra & Effigy Event", "रामलीला, दशहरा व रावण दहन आयोजन", "delhi_ncr", "both", "ramleela,ravana,dushhera,costumes", [
            ("Ravana/Kumbhkaran Effigy Materials", "पुतला निर्माण सामग्री", ["tall bamboo poles", "craft paper", "green fireworks"], "commercial"),
            ("Mythological Costumes, Mukut & Bows", "रामलीला वेशभूषा, मुकुट व धनुष", ["velvet crowns", "gilded bows", "theatrical makeup"], "mid"),
            ("Bleachers, Barricading & Public Address", "बैरिकेडिंग व पब्लिक साउंड", ["metal barricades", "horn speakers", "floodlights"], "commercial"),
            ("Fair Stalls & Food Booth Infrastructure", "मेला स्टॉल व्यवस्था", ["pagoda stalls", "wire festoons", "dustbins"], "mid"),
        ]),
        ("Bhagwat Katha, Satsang & Pravachan Pandal", "भागवत कथा, सत्संग व प्रवचन आयोजन", "delhi_ncr", "both", "katha,satsang,vyas-peeth,pandit", [
            ("Vyas Peeth Throne, Books & Sound", "व्यास पीठ, ग्रंथ व साउंड", ["carved wooden singhasan", "podium mic", "bhagwat puran"], "mid"),
            ("Shobha Yatra Kalash & Brass Pots", "कलश यात्रा के बर्तन", ["108 copper kalash", "yellow sarees", "band dhol"], "mid"),
            ("AC Pandal, Fans & Drinking Water Stalls", "एसी पंडाल व प्याऊ व्यवस्था", ["tower ACs", "mist fans", "RO water dispensers"], "commercial"),
            ("Bhandara Kitchen & Serving Carts", "भंडारा रसोई व सर्विंग ट्रॉली", ["trolleys", "jumbo kadhai", "steel buckets"], "mid"),
        ]),
        ("Temple Bhandara & Gurudwara Langar Supply", "मंदिर भंडारा और गुरुद्वारा लंगर सामग्री", "delhi_ncr", "bulk", "bhandara,langar,bulk-ration", [
            ("Bulk Ration (Atta, Dal, Ghee, Sugar)", "थोक राशन (आटा, दाल, घी)", ["50kg flour sacks", "mustard oil tins", "masala cartons"], "commercial"),
            ("Heavy Langar Utensils & Roti Makers", "लंगर बर्तन व रोटी मेकर", ["automatic atta kneader", "industrial tawa", "steel tubs"], "commercial"),
            ("Eco-Compostable Bowls, Plates & Spoons", "बायोडिग्रेडेबल दोने-पत्तल", ["bagasse plates", "wooden spoons", "paper glasses"], "budget"),
            ("Steel Serving Buckets & Chappal Stands", "स्टील बाल्टी व जूता घर रैक", ["perforated serving buckets", "token shoe racks"], "mid"),
        ]),
        ("Community Fair, Exhibition & Haat Mela", "सामुदायिक मेला, हाट व प्रदर्शनी", "delhi_ncr", "both", "mela,exhibition,stalls,octanorm", [
            ("Octanorm Booths & Canopy Stalls", "एग्ज़िबिशन बूथ व स्टॉल", ["3x3m pagoda tents", "folding tables", "display spotlights"], "commercial"),
            ("Mela Gates, Bunting & Ticket Counters", "प्रवेश द्वार, बैनर व टिकट बूथ", ["truss welcome gate", "wristbands", "cashier kiosks"], "mid"),
            ("Artisan Craft & Food Court Zones", "फ़ूड कोर्ट व शिल्प ज़ोन", ["wooden carts", "waste segregation bins", "umbrella tables"], "mid"),
            ("Public Wi-Fi, CCTV & First-Aid Tent", "इवेंट सीसीटीवी व फ़र्स्ट-एड", ["portable Wi-Fi hotspots", "temporary CCTV", "medical kit"], "mid"),
        ]),
        ("Corporate Conference, AGM & Seminar", "कॉर्पोरेट कॉन्फ़्रेंस, एजीएम व सेमिनार", "delhi_ncr", "both", "conference,corporate,agm,lanyards", [
            ("Delegate Kits, Lanyards & ID Badges", "डेलीगेट किट, आईडी व बैग", ["printed lanyards", "laptop sleeves", "metal pens", "folders"], "mid"),
            ("Stage Backdrop, Podium & AV Projection", "स्टेज, पोडियम व प्रोजेक्टर", ["acrylic podium", "4K LED wall", "clickers", "confidence monitor"], "commercial"),
            ("Executive Tea/Coffee & Working Lunch", "कॉर्पोरेट कैटरिंग व्यवस्था", ["espresso bar gear", "bone china cups", "chafing dishes"], "mid"),
            ("Awards, Trophies & Speaker Mementos", "ट्रॉफ़ी व मोमेंटो", ["crystal trophies", "wood plaques", "silk stoles"], "mid"),
        ]),
        ("Trade Expo & Brand Product Launch", "ट्रेड एक्सपो व ब्रांड लॉन्च", "delhi_ncr", "both", "expo,pragati-maidan,booth,launch", [
            ("Custom Fabrication Exhibition Pavilions", "कस्टम एक्सपो स्टॉल फ़ैब्रिकेशन", ["acrylic lightboxes", "product plinths", "meeting pods"], "commercial"),
            ("Brochures, Standees & Digital Kiosks", "ब्रोशर, स्टैंडी व टच कियोस्क", ["roll-up standees", "touchscreen kiosk", "QR lead stands"], "mid"),
            ("Unveiling Curtain, Pyro & Ribbon Gear", "उद्घाटन परदा व लॉन्च प्रॉप्स", ["remote kabuki drop", "sparkular machines", "custom scissors"], "mid"),
            ("VIP Hospitality Hampers", "वीआईपी लॉन्च हैम्पर्स", ["embossed gift boxes", "powerbanks", "artisan chocolates"], "premium"),
        ]),
        ("College Fest, School Annual Day & Sports Meet", "कॉलेज फ़ेस्ट, स्कूल एनुअल डे व स्पोर्ट्स मीट", "delhi_ncr", "both", "college-fest,school,medals,costumes", [
            ("Medals, Shields, Certificates & Sashes", "मेडल, शील्ड व सर्टिफ़िकेट", ["custom cast medals", "velvet scroll certificates", "winner cups"], "budget"),
            ("Group Dance Costumes & Drama Props", "ग्रुप डांस वेशभूषा व प्रॉप्स", ["matching folk outfits", "stage props", "wireless head-mics"], "budget"),
            ("Sports Track Cones, Timers & Scoreboards", "स्पोर्ट्स मीट उपकरण", ["stopwatches", "lane cones", "starting pistol", "podium steps"], "mid"),
            ("Stage Lighting, Fog & Concert Truss", "कॉन्सर्ट लाइटिंग व स्टेज", ["sharpy beam lights", "haze machine", "barricade"], "commercial"),
        ]),
        ("Political / Social Sabha & Manch Setup", "सामाजिक/सार्वजनिक सभा व मंच व्यवस्था", "delhi_ncr", "both", "sabha,manch,rally,mikes", [
            ("Heavy-Duty Manch, Carpet & Chairs (1000+)", "मंच, कालीन व कुर्सियाँ (बल्क)", ["reinforced stage decks", "red carpet", "plastic chairs", "VIP sofas"], "commercial"),
            ("Long-Range Horn & Public Address Audio", "माइक व लाउडस्पीकर सिस्टम", ["amplifier racks", "column speakers", "cordless podium mics"], "mid"),
            ("Banners, Flags, Badges & Sun Caps", "बैनर, झंडे, बैज व टोपियाँ (बल्क)", ["printed stoles", "sun caps", "water pouches"], "budget"),
            ("Barricading & Crowd Management Stands", "भीड़ नियंत्रण बैरिकेड्स", ["interlocking barricades", "queue stanchions"], "commercial"),
        ]),
        ("RWA, Society Club & Festival Gathering", "सोसायटी आरडब्ल्यूए व कम्युनिटी आयोजन", "delhi_ncr", "both", "rwa,society,clubhouse,community", [
            ("Waterproof Canopy, Tables & Banquet Cloth", "टेंट, टेबल व कवर", ["4x4m canopies", "banquet table cloths", "stacking chairs"], "budget"),
            ("Society Cultural Night Sound & Projector", "कम्युनिटी साउंड व मूवी स्क्रीन", ["inflatable movie screen", "PA system", "mic stands"], "mid"),
            ("Kids Carnival Games & Trampoline Props", "बच्चों के कार्निवल गेम्स", ["ring toss", "inflatable bouncy", "cotton candy cart"], "mid"),
            ("Dustbins, Mist Fans & Mosquito Foggers", "सफ़ाई व कूलिंग उपकरण", ["wheeled waste bins", "pedestal mist fans"], "mid"),
        ]),
        ("Wedding & Mega Tent / Shamiana Material", "शादी टेंट, जर्मन हैंगर और शामियाना सामान", "delhi_ncr", "bulk", "tent,shamiana,truss,mayapuri", [
            ("German Hanger & Waterproof Tent Fabrics", "जर्मन हैंगर व वॉटरप्रूफ़ कपड़ा", ["lycra ceiling drapes", "pandal cloth rolls", "PVC roofing"], "commercial"),
            ("Iron Truss, Poles & Nut-Bolt Hardware", "लोहे का ट्रस व खंभे", ["MS truss sections", "base plates", "ratchet straps"], "commercial"),
            ("Banquet Chairs, Covers & Maharaja Sofas", "बैंक्वेट चेयर, कवर व महाराजा सोफ़ा", ["chiavari chairs", "gold velvet chairs", "spandex covers"], "commercial"),
            ("Artificial Flowers, Chandeliers & Panels", "नकली फूल, झूमर व पैनल", ["silk flower mats", "acrylic chandeliers", "CNC jali panels"], "commercial"),
        ]),
        ("Commercial Catering Kitchen & Bhatti", "कमर्शियल कैटरिंग किचन व भट्टी उपकरण", "delhi_ncr", "bulk", "catering,bhatti,kitchen,bulk", [
            ("High-Pressure Gas Bhatti, Tandoor & Ranges", "कमर्शियल गैस भट्टी व तंदूर", ["3-burner heavy bhatti", "copper tandoor", "steam boiler"], "commercial"),
            ("Jumbo Patila, Kadhai, Tawa & Degs", "बड़े पतीले, कड़ाही व देग", ["100L steel patila", "heavy iron kadhai", "jalebi tawa"], "commercial"),
            ("Insulated Food Cambros & Serving Carts", "इंसुलेटेड फ़ूड बॉक्स व ट्रॉली", ["hot-case trolleys", "insulated beverage drums"], "commercial"),
            ("Commercial Dough Kneaders & Grinders", "कमर्शियल आटा गूँधने व मिक्सर", ["25kg dough kneader", "wet masala grinder", "potato peeler"], "commercial"),
        ]),
        ("Chafing Dishes, Crockery & Banquet Supply", "चेफ़िंग डिश, क्रॉकरी व बैंक्वेट सप्लाई", "delhi_ncr", "bulk", "chafing,crockery,cutlery,sadar", [
            ("Hydraulic Brass/Steel Chafing Dishes", "हाइड्रोलिक चेफ़िंग डिश", ["roll-top copper chafers", "induction warmers", "soup tureens"], "commercial"),
            ("Break-Resistant Melamine & Bone China", "बैंक्वेट क्रॉकरी व कटलरी (बल्क)", ["quarter plates bulk", "PVD gold cutlery", "juice dispensers"], "commercial"),
            ("Live Food Counters & Partition Carts", "लाइव फ़ूड काउंटर", ["LED backlit counters", "chaat carts", "mocktail bars"], "commercial"),
            ("Waiter Service Trays & Linen Napkins", "सर्विंग ट्रे व नेपकिन", ["non-slip trays", "satin napkins", "table skirts"], "mid"),
        ]),
        ("Eco-Tableware & Disposable Supply (Bulk)", "बायोडिग्रेडेबल और डिस्पोज़ेबल सप्लाई (बल्क)", "delhi_ncr", "bulk", "disposable,areca,bagasse,plates", [
            ("Areca Leaf & Sugarcane Bagasse Plates", "सुपारी पत्ता व खोई की प्लेटें", ["compostable 12-inch thali", "dona bowls", "meal boxes"], "budget"),
            ("Wooden Cutlery, Paper Straws & Cups", "लकड़ी के चम्मच व पेपर कप", ["birchwood spoons", "ripple coffee cups", "paper straws"], "budget"),
            ("Tamper-Evident Sweet & Meal Containers", "पार्सल व मिठाई डिब्बे", ["microwaveable containers", "foil containers", "bagasse clamshells"], "budget"),
            ("Tissue Rolls, Wet Wipes & Aprons", "टिश्यू पेपर व वेट वाइप्स", ["branded printed tissues", "disposable gloves", "chef caps"], "budget"),
        ]),
        ("Wholesale Flowers & Garland Sourcing", "ताज़े फूलों और मालाओं का थोक बाज़ार", "delhi_ncr", "bulk", "flowers,ghazipur,marigold,orchid", [
            ("Loose Marigold, Rose & Jasmine (Kg/Bags)", "गेंदा, गुलाब व चमेली (थोक)", ["ghazipur marigold bags", "loose rose petals", "mogra strings"], "budget"),
            ("Exotic Orchids, Lilies & Hydrangeas", "विदेशी ऑर्किड व लिली", ["Thai orchids", "oriental lilies", "baby's breath"], "mid"),
            ("Stage Garlands, Car Decor & Floral Oasis", "फ़्लोरल फ़ोम व सजावट सामग्री", ["floral foam bricks", "bamboo baskets", "wire rolls"], "budget"),
            ("Refrigerated Flower Transport Support", "कोल्ड ट्रांसपोर्ट समन्वय", ["iced cartons", "morning 4am market runner"], "mid"),
        ]),
        ("Event Pro Audio, DJ & Stage Lighting", "इवेंट प्रो-ऑडियो, डीजे और स्टेज लाइटिंग", "delhi_ncr", "both", "dj,lighting,lajpat-rai,speakers", [
            ("Line-Array Speakers, Subwoofers & Amps", "स्पीकर, सब-वूफ़र व एम्पलीफ़ायर", ["dual-18 bass bins", "line array tops", "digital mixers"], "commercial"),
            ("Sharpy Beams, Par Cans & DMX Consoles", "शार्पी, पार-कैन व लाइटिंग कंट्रोलर", ["230W sharpy", "RGBW LED par", "DMX 512 console"], "commercial"),
            ("LED Video Walls & Truss Risers", "एलईडी वीडियो वॉल", ["P3.9 outdoor LED cabinets", "Novastar processors"], "commercial"),
            ("Wireless Lapel, Handheld & Conference Mics", "वायरलेस माइक सेट", ["UHF dual mics", "gooseneck mics", "pop filters"], "mid"),
        ]),
        ("Event Uniforms, Security Gear & Signage", "इवेंट यूनिफ़ॉर्म, सिक्योरिटी व साइनेज", "delhi_ncr", "bulk", "uniforms,walkie,signage,banners", [
            ("Chef Coats, Waiter Waistcoats & Caps", "शेफ़ कोट व वेटर यूनिफ़ॉर्म", ["logo-embroidered shirts", "aprons", "bouncer blazers"], "budget"),
            ("Walkie-Talkies, Metal Detectors & Cones", "वॉकी-टॉकी व सुरक्षा सामान", ["license-free radios", "handheld scanners", "retractable belts"], "mid"),
            ("Directional Standees, Vinyl & Acrylic Signs", "दिशा बोर्ड व विनाइल बैनर", ["sunboard signages", "acrylic table numbers", "backlit boards"], "budget"),
            ("Visitor Wristbands & VIP Parking Passes", "रिस्टबैंड व पार्किंग पास", ["Tyvek event bands", "holographic VIP passes"], "budget"),
        ]),
        ("Silent Generators, Cooling & Power Distribution", "साइलेंट जनरेटर, कूलिंग व पावर केबल", "delhi_ncr", "both", "dg-set,coolers,cables,power", [
            ("Heavy Power Cables & Distribution Boards", "इवेंट पावर केबल व डिस्ट्रीब्यूशन बोर्ड", ["armoured cables", "MCB distribution boxes", "earthing kits"], "commercial"),
            ("Tower Mist Fans & Portable Event Coolers", "मिस्ट फ़ैन व जंबो कूलर", ["water-mist tower fans", "heavy desert coolers"], "mid"),
            ("Outdoor Patio Heaters (Winter Events)", "आउटडोर गैस व इलेक्ट्रिक हीटर", ["mushroom gas heaters", "umbrella patio heaters"], "mid"),
            ("Solar / Inverter Quiet Backup Units", "साइलेंट इन्वर्टर व लिथियम बैकअप", ["portable 5kVA power stations", "LED floodlights"], "commercial"),
        ]),
        ("Photography, Drone & Livestream Rig", "फ़ोटोग्राफ़ी, ड्रोन व लाइवस्ट्रीम उपकरण", "delhi_ncr", "both", "camera,chandni-chowk,gimbal,livestream", [
            ("Mirrorless Cameras, Lenses & Flash", "कैमरा, लेंस व फ़्लैश", ["full-frame mirrorless", "70-200mm lens", "Godox strobe kit"], "premium"),
            ("Gimbals, Sliders & Wireless Video Links", "गिम्बल व वायरलेस वीडियो ट्रांसमीटर", ["3-axis gimbal", "HDMI wireless transmitter", "carbon tripod"], "mid"),
            ("Livestream Switchers & Capture Cards", "लाइवस्ट्रीमिंग मिक्सर", ["4-channel video switcher", "capture cards", "teleprompters"], "mid"),
            ("Drones & Aerial Batteries (DGCA Compliant)", "ड्रोन व एक्स्ट्रा बैटरी", ["4K gimbal drone", "propeller guards", "hard cases"], "premium"),
        ]),
        ("Pandal Fire Safety & Emergency Preparedness", "पंडाल अग्नि सुरक्षा व आपातकालीन किट", "delhi_ncr", "bulk", "fire-safety,first-aid,extinguishers", [
            ("Fire Extinguishers & Fire-Retardant Sprays", "अग्निशामक व फ़ायर-रिटार्डेंट स्प्रे", ["CO2 cylinders", "ABC 6kg extinguishers", "fabric spray"], "mid"),
            ("First-Aid Stations & Stretchers", "प्राथमिक चिकित्सा व स्ट्रेचर", ["event trauma kit", "foldable stretcher", "oxygen canister"], "mid"),
            ("Emergency Exit Illuminated Signs", "इमरजेंसी एग्ज़िट लाइट बोर्ड", ["battery-backed exit signs", "glow floor tape"], "budget"),
            ("Crowd PA Megaphones & Floodlights", "मेगाफ़ोन व इमरजेंसी लाइट", ["rechargeable megaphones", "portable work lights"], "budget"),
        ]),
        ("Maha-Yagya, Hawan & Kalash Yatra (Mass Scale)", "महायज्ञ, बड़ा हवन व विशाल कलश यात्रा", "delhi_ncr", "bulk", "yagya,havan,108-kund,kalash", [
            ("Multi-Kund Hawan Samagri (Quintal Scale)", "क्विंटल स्तर की हवन सामग्री", ["mango wood tons", "pure cow ghee tins", "black til sacks"], "commercial"),
            ("250/500 Kalash & Uniform Saree Packs", "सैकड़ों कलश व साड़ी सेट", ["copper/brass kalash", "printed cotton sarees", "coconuts"], "commercial"),
            ("Vedic Pandit Dakshina & Vastra Bundles", "पंडित वस्त्र व दक्षिणा किट", ["cotton dhotis", "gamchas", "brass lotas", "wooden asanas"], "mid"),
            ("Hawan Kund Copper/Iron Fabrication", "ताँबा/लोहा हवन कुंड", ["stepped copper kunds", "long brass sruva spoons"], "mid"),
        ]),
        ("Cultural Folk, Ramlila & Band Costumes", "सांस्कृतिक लोक नृत्य व बैंड वेशभूषा", "delhi_ncr", "both", "costumes,dance,kathak,folk", [
            ("Classical Dance Costumes & Ghungroos", "कथक, भरतनाट्यम वेशभूषा व घुँघरू", ["stitched dance sarees", "brass 100-bell ghungroo", "temple jewellery"], "mid"),
            ("Regional Folk & Patriotic Outfits", "लोक नृत्य व देशभक्ति परिधान", ["garba outfits", "bhangra turbans", "freedom fighter sets"], "budget"),
            ("Brass Band Uniforms & Flags", "बैंड यूनिफ़ॉर्म व ध्वज", ["epaulette jackets", "plumed caps", "satin flags"], "mid"),
            ("Stage Makeup & Hairpiece Kits", "स्टेज मेकअप व विग्स", ["pancake foundation", "braided extensions", "stage pins"], "budget"),
        ]),
        ("Community Kitchen & Langar Serving Infrastructure", "सामुदायिक रसोई व डाइनिंग व्यवस्था", "delhi_ncr", "bulk", "dining-hall,tables,coolers,steel", [
            ("Folding Stainless Dining Tables & Benches", "फ़ोल्डिंग स्टील डाइनिंग टेबल", ["10-ft folding SS tables", "plastic paitas"], "commercial"),
            ("Water ATMs & Chilled Steel Dispensers", "ठंडे पानी के टैंक व डिस्पेंसर", ["SS 200L water coolers", "tap manifolds"], "commercial"),
            ("Heavy Dishwashing Sinks & Sterilizers", "बर्तन धुलाई सिंक", ["3-bay SS sinks", "high-pressure spray valves"], "commercial"),
            ("Bulk Food Storage Bins & Racks", "राशन स्टोर ड्रम व रैक", ["food-grade HDPE drums", "slotted angle racks"], "mid"),
        ]),
        ("Bulk Sweet, Dry Fruit & Hamper Production", "इवेंट मिठाई व उपहार बॉक्स (होलसेल)", "delhi_ncr", "bulk", "mithai-boxes,sweets,dry-fruit,events", [
            ("Custom Logo Sweet & Ladoo Boxes (1000+)", "कस्टम प्रिंटेड मिठाई डिब्बे", ["food-grade duplex boxes", "butter paper", "gold trays"], "budget"),
            ("Bulk Kaju Katli, Besan & Motichoor Sourcing", "थोक शुद्ध देसी घी मिठाई", ["event-certified halwai packs", "dry fruit jars"], "mid"),
            ("Festival & Puja Gift Hampers for Staff", "स्टाफ़ व सदस्यों के लिए हैम्पर्स", ["steel tiffin + sweets", "blanket + dry fruit box"], "mid"),
            ("Tamper Seals & Cold Storage Crates", "सीलिंग स्टीकर व क्रेट्स", ["insulated crates", "hygiene seals"], "budget"),
        ]),
        ("Banquet Lounge Furniture & Acoustic Partitions", "बैंक्वेट लाउंज फ़र्नीचर व पार्टीशन", "delhi_ncr", "bulk", "banquet,chairs,carpet,lounges", [
            ("Tufted VIP Sofas, Ottomans & Center Tables", "वीआईपी लाउंज सोफ़ा सेट", ["velvet sofas", "brass side tables", "poufs"], "commercial"),
            ("Exhibition & Hall Carpet Rolls (Wholesale)", "हॉल कालीन रोल्स", ["non-woven exhibition carpet", "needle-punch red rolls"], "commercial"),
            ("Acoustic Folding Partitions & Pipe-Drape", "फ़ोल्डिंग पार्टीशन व कर्टन सिस्टम", ["telescopic pipe-and-drape", "sound baffles"], "commercial"),
            ("Chandelier Storage Cases & Trolleys", "फ़्लाइट केस व चेयर ट्रॉली", ["stacking chair dollies", "glassware crates"], "commercial"),
        ]),
        ("Public Celebration Fireworks & Safe Special FX", "इवेंट स्पेशल इफ़ेक्ट्स व सुरक्षित आतिशबाज़ी", "delhi_ncr", "both", "cold-pyro,confetti,sfx,co2", [
            ("Smokeless Cold Pyro & Sparkular Machines", "स्मोकलेस कोल्ड पायरो", ["indoor cold fountains", "wireless firing pads"], "mid"),
            ("CO2 Jets, Low-Fog & Bubble Cannons", "कोल्ड फ़ॉग व बबल मशीन", ["dry-ice fogger", "electric confetti blower"], "mid"),
            ("Green Certified Crackers (Seasonal Legal)", "ग्रीन प्रमाणित आतिशबाज़ी", ["NEERI QR-coded green crackers", "sky lanterns"], "budget"),
            ("Event Safety Permits & Wind Covers", "सुरक्षा कवर व बैरिकेड टेप", ["flameproof mats", "safety cones"], "budget"),
        ]),
        ("Volunteer & Guest Hospitality Kits", "वॉलिंटियर व अतिथि सत्कार सामग्री", "delhi_ncr", "bulk", "hospitality,welcome,badges,kits", [
            ("Welcome Garland, Tikka & Towel Kits", "स्वागत माला व तिलक किट", ["silk angavastram", "brass tikka plate", "wet towels"], "budget"),
            ("Volunteer Vests, Caps & Hydration Belts", "वॉलिंटियर जैकेट व कैप", ["hi-vis neon vests", "branded caps", "water flasks"], "budget"),
            ("Event Emergency Raincoats & Umbrellas", "आकस्मिक रेनकोट व छाते", ["bulk ponchos", "golf umbrellas for VIPs"], "budget"),
            ("Feedback QR Stands & Lost-Found Desks", "क्यूआर फ़ीडबैक व हेल्प डेस्क", ["acrylic standees", "folding kiosk counter"], "budget"),
        ]),
        ("Religious & Social Procession / Yatra Gear", "शोभायात्रा, नगर कीर्तन व रथ व्यवस्था", "delhi_ncr", "both", "yatra,rath,shobha-yatra,chhatri", [
            ("Rath Decoration & Hydraulic Canopy", "रथ सजावट व छतरी", ["floral chariot panels", "battery inverter lights", "brass bells"], "commercial"),
            ("Procession Sound Carts & Wireless Relays", "चलता-फिरता साउंड रथ", ["horn speaker stacks", "portable battery amps"], "mid"),
            ("Uniform Turban, Dupatta & Flag Kits", "यात्रा दुपट्टा, साफ़ा व झंडे", ["1000 saffron/white stoles", "hand flags"], "budget"),
            ("Water & Sharbat Distribution Stalls", "रास्ते में प्याऊ व शरबत स्टॉल", ["insulated 100L dispensers", "paper cups", "tables"], "budget"),
        ]),
    ],
    "luxury_bespoke": [
        ("Designer Bridal Couture & Trousseau", "डिज़ाइनर ब्राइडल व ट्रूसो कॉट्योर", "delhi_ncr", "retail", "couture,mehrauli,shahpur-jat,designer", [
            ("Atelier Bridal Lehengas & Custom Appointments", "डिज़ाइनर बुटीक ब्राइडल लहंगा", ["hand-embroidered couture", "private stylist fitting"], "luxury"),
            ("Couture Anarkali, Draped Sarees & Capes", "कॉट्योर साड़ी व केप सेट", ["tissue silk saree", "sequin cape", "custom blouse"], "luxury"),
            ("Bespoke Groom Couture & Velvet Bandhgalas", "कस्टम दूल्हा कॉट्योर", ["handloom silk sherwani", "custom buttons"], "luxury"),
            ("Destination Packing & Private Courier Concierge", "प्राइवेट कॉट्योर पैकिंग", ["acid-free couture garment boxes", "insured air-shipping"], "premium"),
        ]),
        ("Fine Diamond, Polki & Heritage Jewellery", "फ़ाइन डायमंड, पोल्की व हेरिटेज जूलरी", "delhi_ncr", "retail", "diamond,jadau,polki,south-ex", [
            ("GIA-Certified Solitaires & Tennis Bracelets", "GIA प्रमाणित सॉलिटेयर हीरे", ["solitaire ring", "diamond necklace", "platinum bands"], "luxury"),
            ("Royal Bikaneri Jadau & Uncut Polki", "राजसी जड़ाऊ व अनकट पोल्की", ["22k uncut polki rani haar", "meenakari jhumkas"], "luxury"),
            ("Temple Gold & Antique Heritage Pieces", "टेम्पल गोल्ड व एंटीक आभूषण", ["nakshi gold bangles", "kemp necklace"], "luxury"),
            ("Private Viewing & Hallmarking Verification", "प्राइवेट व्यूइंग व हॉलमार्क जाँच", ["HUID verification", "custom appraisal certificate"], "premium"),
        ]),
        ("Luxury Swiss & Heritage Watches", "लग्ज़री स्विस व हेरिटेज घड़ियाँ", "hybrid", "retail", "watches,emporio,swiss,horology", [
            ("Authorized Boutique Mechanical & Dress Watches", "आधिकारिक स्विस घड़ियाँ", ["chronograph", "moonphase dress watch", "dive watch"], "luxury"),
            ("Luxury Watch Winders & Leather Travel Rolls", "वॉच वाइंडर व ट्रैवल केस", ["4-watch automatic winder", "calfskin travel roll"], "premium"),
            ("Authenticated Pre-Owned & Collector Sourcing", "कलेक्टर व विंटेज घड़ियाँ", ["authenticated box-papers sourcing", "strap customization"], "luxury"),
            ("Custom Watch Straps (Alligator/Bespoke)", "कस्टम घड़ी के पट्टे", ["hand-stitched alligator strap", "deployant clasp"], "premium"),
        ]),
        ("Rare Pashmina, Banarasi & Kanjeevaram Looms", "शुद्ध पश्मीना, बनारसी व कांचीवरम हथकरघा", "hybrid", "retail", "pashmina,jamawar,kanjeevaram,patola", [
            ("GI-Tagged Kashmiri Kani & Sozni Pashmina", "GI-टैग कश्मीरी कानी व सोज़नी पश्मीना", ["kalamkari shawl", "hand-spun sozni", "pashmina saree"], "luxury"),
            ("Real-Zari Kadwa Banarasi & Tanchoi", "असली ज़री कड़वा बनारसी", ["silver-gold zari banarasi", "pure katan brocade"], "luxury"),
            ("Patan Double Ikat Patola & Korvai Kanjeevaram", "पाटन पटोला व कांचीवरम", ["double ikat patola", "korvai pure zari silk"], "luxury"),
            ("Certified Handloom Authentication", "हथकरघा शुद्धता जाँच", ["Silk Mark check", "GI verification"], "premium"),
        ]),
        ("Luxury Menswear Bespoke Savile Tailoring", "लग्ज़री पुरुष टेलरिंग व सूटिंग", "delhi_ncr", "retail", "bespoke,suits,italian-wool,tailoring", [
            ("Italian Wool & Cashmere 3-Piece Suits", "इटैलियन वूल व कश्मीरी सूट", ["Super 150s wool suit", "handmade canvas blazer"], "luxury"),
            ("Custom Egyptian Cotton Shirts & Silk Ties", "कस्टम शर्ट व सिल्क टाई", ["Giza 87 cotton shirts", "seven-fold silk tie", "mother-of-pearl buttons"], "premium"),
            ("Hand-Welted Goodyear Leather Shoes", "हैंडमेड गुडईयर लेदर शूज़", ["bespoke oxfords", "patent tuxedo loafers", "cedar shoe trees"], "luxury"),
            ("Precious Cufflinks & Evening Studs", "कफ़लिंक्स व ड्रेस स्टड्स", ["18k gold cufflinks", "onyx tuxedo studs"], "luxury"),
        ]),
        ("Bespoke Solid-Wood & Designer Furniture", "डिज़ाइनर फ़र्नीचर और टीकवुड शिल्प", "delhi_ncr", "retail", "designer-furniture,mg-road,teak,italian", [
            ("Burma Teak & Live-Edge Slab Tables", "बर्मा सागौन व स्लैब टेबल", ["bookmatched dining slab", "carved console", "teak bar cabinet"], "luxury"),
            ("Imported European Leather Sofas", "इटैलियन लेदर सोफ़ा", ["full-grain modular sofa", "boucle lounge chair"], "luxury"),
            ("Brass Inlay, Bone Inlay & Mother-of-Pearl", "पीतल व बोन इनले फ़र्नीचर", ["custom console chest", "inlay bedside tables"], "premium"),
            ("Private Interior Stylist Market Tour", "इंटीरियर स्टाइलिस्ट मार्केट विज़िट", ["MG Road showroom tour", "fabric swatch curation"], "premium"),
        ]),
        ("Italian Marble, Onyx & Luxury Sanitaryware", "इटैलियन मार्बल, ओनिक्स व लग्ज़री बाथ", "delhi_ncr", "both", "marble,onyx,sanitary,kohler,gwalior-road", [
            ("Statuario, Carrara & Backlit Onyx Slabs", "स्टैच्यूएरिओ व ओनिक्स मार्बल", ["bookmatched marble slabs", "translucent onyx wall"], "luxury"),
            ("Smart Toilets, Freestanding Tubs & Gold Fittings", "स्मार्ट बाथ व डिज़ाइनर नल", ["freestanding stone tub", "thermostatic rain shower"], "luxury"),
            ("Handmade Moroccan Zellige & Designer Tiles", "डिज़ाइनर टाइल्स व मोज़ेक", ["terrazzo slabs", "brass-inlaid marble tiles"], "premium"),
            ("Kishangarh & NCR Marble Yard Concierge", "मार्बल यार्ड विशेषज्ञ निरीक्षण", ["slab batch QC", "crack/resin inspection"], "premium"),
        ]),
        ("Chandeliers & Architectural Lighting", "झूमर और आर्किटेक्चरल लाइटिंग", "delhi_ncr", "both", "chandeliers,lighting,crystal,architectural", [
            ("Bohemian Crystal & Double-Height Chandeliers", "क्रिस्टल व डबल-हाइट झूमर", ["12-ft foyer chandelier", "handblown Murano glass"], "luxury"),
            ("Designer Brass Floor & Table Lamps", "डिज़ाइनर ब्रास लैंप", ["alabaster sconces", "sculptural brass pendants"], "premium"),
            ("Architectural Magnetic Track & Dim-to-Warm LED", "आर्किटेक्चरल ट्रैक लाइटिंग", ["CRI 97 spotlights", "DALI dimming drivers"], "premium"),
            ("Outdoor Heritage Lanterns & Villa Lighting", "विला एक्सटीरियर लाइटिंग", ["cast bronze gate lamps", "IP67 garden bollards"], "premium"),
        ]),
        ("Fine Art, Sculptures & Gallery Curation", "फ़ाइन आर्ट, मूर्तियाँ और आर्ट गैलरी", "hybrid", "retail", "art,paintings,sculptures,lutyens", [
            ("Original Contemporary & Modernist Canvases", "ओरिजिनल पेंटिंग्स व आर्टवर्क", ["signed oil paintings", "gallery provenance works"], "luxury"),
            ("Chola Bronze & Marble Temple Sculptures", "चोल कांस्य व मार्बल मूर्तियाँ", ["lost-wax bronze Nataraja", "hand-carved stone Ganesha"], "luxury"),
            ("Museum-Grade Framing & Conservation Lighting", "म्यूज़ियम फ़्रेमिंग", ["UV anti-reflective glass", "acid-free mats"], "premium"),
            ("Corporate & Villa Art Curation Advisory", "विला व ऑफ़िस आर्ट क्यूरेशन", ["wall-scale mockups", "artist studio visits"], "premium"),
        ]),
        ("Luxury Home Theatre & Smart Automation", "लग्ज़री होम थिएटर व स्मार्ट होम ऑटोमेशन", "delhi_ncr", "both", "home-theatre,automation,knx,audiophile", [
            ("Dolby Atmos Private Cinema & Acoustic Walls", "प्राइवेट सिनेमा व साउंडप्रूफ़िंग", ["4K laser projector", "recliner cinema rows", "acoustic panels"], "luxury"),
            ("Hi-Fi Audiophile Turntables & Tube Amps", "ऑडियोफ़ाइल म्यूज़िक सिस्टम", ["reference floorstanders", "vinyl turntable", "DAC"], "luxury"),
            ("KNX / Lutron Whole-Home Lighting & Curtains", "स्मार्ट होम ऑटोमेशन", ["keypad scenes", "automated drapes", "climate sync"], "luxury"),
            ("Outdoor All-Weather Poolside Audio", "पूलसाइड साउंड सिस्टम", ["buried landscape subwoofers", "weatherproof speakers"], "premium"),
        ]),
        ("Modular Luxury Kitchens & Built-In Appliances", "लग्ज़री मॉड्यूलर किचन व बिल्ट-इन अप्लायंसेज़", "delhi_ncr", "both", "modular-kitchen,miele,gaggenau,built-in", [
            ("Imported European Modular Kitchen Cabinetry", "यूरोपियन मॉड्यूलर किचन", ["lacquered glass fronts", "quartzite island", "servo drawers"], "luxury"),
            ("Built-In Steam Ovens, Coffee & Wine Coolers", "बिल्ट-इन ओवन व वाइन कूलर", ["built-in espresso maker", "dual-zone wine fridge", "induction hob"], "luxury"),
            ("Island Downdraft Hoods & Concealed Sinks", "डाउनड्राफ़्ट चिमनी व सिंक", ["downdraft extractor", "quartz workstation sink"], "premium"),
            ("Pantry Pull-Outs & Smart Herb Gardens", "स्मार्ट पैंट्री सिस्टम", ["tandem pantry units", "under-cabinet LED"], "premium"),
        ]),
        ("Niche Perfumes, Pure Oud & Luxury Attar", "लग्ज़री परफ़्यूम, शुद्ध ऊद व इत्र", "hybrid", "retail", "oud,attar,perfume,kannauj,dubai", [
            ("Aged Hindi & Cambodian Pure Oud Oils", "शुद्ध हिंदी व कम्बोडियन ऊद", ["aged agarwood oil", "pure Kannauj ruh gulab", "musk attar"], "luxury"),
            ("Niche French & Italian Eau de Parfum", "निश इंटरनेशनल परफ़्यूम", ["artisan extrait de parfum", "discovery sets"], "luxury"),
            ("Crystal Attar Bottles & Silver Bakhoor Burners", "क्रिस्टल बोतल व बखूर बर्नर", ["hand-cut crystal decanters", "electric brass mabkhara"], "premium"),
            ("Bespoke Wedding Scent & Home Diffusion", "कस्टम वेडिंग सेंट", ["cold-air lobby diffusers", "monogrammed linen mist"], "premium"),
        ]),
        ("Fine Crystal, Silverware & Luxury Crockery", "फ़ाइन क्रिस्टल, चाँदी के बर्तन व क्रॉकरी", "delhi_ncr", "both", "silverware,crystal,limoges,tableware", [
            ("Hallmarked 925 Silver Dinner & Tea Sets", "925 शुद्ध चाँदी के डिनर व चाय सेट", ["silver thali set", "chandi tea service", "champagne flutes"], "luxury"),
            ("Hand-Cut Lead Crystal Decanters & Glasses", "हैंड-कट क्रिस्टल ग्लासवेयर", ["whisky decanter set", "crystal flower vases"], "luxury"),
            ("Gold-Rimmed Limoges & Bone China Porcelain", "फ़ाइन पोर्सिलेन डिनरवेयर", ["24k gold-rimmed dinner set", "espresso cups"], "luxury"),
            ("Luxury Table Linens & Napkin Rings", "लग्ज़री टेबल लिनेन", ["Belgian flax table cloth", "brass napkin rings"], "premium"),
        ]),
        ("Ultra-Luxury Wedding Invites & VIP Hampers", "अल्ट्रा-लग्ज़री वेडिंग बॉक्स व वीआईपी हैम्पर्स", "delhi_ncr", "both", "luxury-invites,hampers,corporate-vip", [
            ("Leather, Wood & Silver-Plated Invite Trunks", "लेदर व सिल्वर इनवाइट ट्रंक", ["brass-clasp velvet trunks", "musical box invites"], "luxury"),
            ("Gourmet Imported Cheese, Truffle & Saffron Tins", "गॉरमे गफ़्ट हैम्पर्स", ["truffle oils", "single-origin chocolates", "kashmiri kahwa"], "luxury"),
            ("Monogrammed Silver & Crystal Keepsakes", "मोनोग्राम्ड सिल्वर गिफ़्ट्स", ["engraved silver trays", "crystal bowls"], "luxury"),
            ("White-Glove Hand Delivery Packaging", "व्हाइट-ग्लव पैकेजिंग", ["custom wax seals", "velvet dustbags"], "premium"),
        ]),
        ("Hand-Knotted Persian, Kashmiri & Silk Carpets", "हाथ से बुने कश्मीरी सिल्क व फ़ारसी कालीन", "hybrid", "retail", "silk-carpets,persian,kashmiri,rugs", [
            ("Pure Silk-on-Silk Kashmiri Hand-Knotted Rugs", "कश्मीरी सिल्क-ऑन-सिल्क कालीन", ["300+ knots/sq-in carpet", "tree-of-life motif"], "luxury"),
            ("Antique Persian & Heriz Wool Pieces", "फ़ारसी व एंटीक ऊनी कालीन", ["hand-knotted Heriz", "vegetable-dyed Qum"], "luxury"),
            ("Custom Oversized Villa Hall Carpets", "कस्टम विला कालीन", ["loom-to-room custom sizing", "anti-slip felt underlay"], "luxury"),
            ("Expert Knot-Count & Dye Authentication", "बुनकर-स्तर शुद्धता जाँच", ["knot density check", "silk vs mercerised cotton test"], "premium"),
        ]),
        ("Luxury Designer Bags, Trunks & Accessories", "लग्ज़री हैंडबैग, ट्रंक व एक्सेसरीज़", "hybrid", "retail", "handbags,trunks,emporio,luxury-leather", [
            ("Boutique Luxury Handbags & Evening Minaudieres", "डिज़ाइनर हैंडबैग व क्लच", ["structured leather tote", "crystal evening clutch"], "luxury"),
            ("Monogrammed Cabin Luggage & Vanity Trunks", "मोनोग्राम्ड ट्रैवल ट्रंक", ["aluminium cabin trunk", "jewellery watch vanity case"], "luxury"),
            ("Silk Twill Scarves & Cashmere Wraps", "सिल्क स्कार्फ़ व रैप्स", ["hand-rolled silk twill", "reversible cashmere wrap"], "luxury"),
            ("Leather Conditioning & Hardware Care Kits", "लेदर केयर किट", ["acid-free dust bags", "neutral leather balm"], "premium"),
        ]),
        ("Luxury Eyewear, Writing Pens & Desk Art", "लग्ज़री चश्मे, फ़ाउंटेन पेन व डेस्क आर्ट", "delhi_ncr", "retail", "luxury-pens,eyewear,horology-desk", [
            ("Limited-Edition Fountain Pens & Gold Nibs", "लिमिटेड एडिशन फ़ाउंटेन पेन", ["18k gold nib pen", "lacquered collector pen", "botanical inks"], "luxury"),
            ("Japanese Titanium & Horn Luxury Eyewear", "जापानी टाइटेनियम व हॉर्न चश्मे", ["handcrafted Japanese frames", "Zeiss custom lenses"], "luxury"),
            ("Leather Desk Blotters & Bronze Bookends", "लेदर डेस्क सेट", ["calfskin desk pad", "marble pen holder"], "premium"),
            ("Bespoke Engraved Stationery Cards", "कस्टम उत्कीर्ण पत्रिकाएँ", ["cotton-rag watermarked cards", "brass wax seal"], "premium"),
        ]),
        ("Private Spa, Home Sauna & Wellness Equipment", "लग्ज़री स्पा, होम सॉना और वेलनेस", "delhi_ncr", "both", "sauna,jacuzzi,ice-bath,wellness", [
            ("Finnish Cedar Home Sauna & Steam Cabins", "फ़िनिश देवदार होम सॉना", ["infrared cedar sauna", "steam generator"], "luxury"),
            ("Outdoor Jacuzzi & Temperature Plunge Tubs", "आउटडोर जकूज़ी व आइस-बाथ", ["hydrotherapy spa tub", "chiller plunge tub"], "luxury"),
            ("Aromatherapy Marble Diffusers & Heated Tables", "मसाज टेबल व अरोमाथेरेपी", ["motorised spa bed", "pure essential oil kits"], "premium"),
            ("Air Purification & Circadian Lighting", "मेडिकल-ग्रेड एयर प्यूरीफ़ायर", ["HEPA H14 purifier", "red-light therapy panels"], "premium"),
        ]),
        ("Luxury Baby Nursery, Pram & Junior Couture", "लग्ज़री बेबी नर्सरी व प्राम", "delhi_ncr", "retail", "luxury-baby,stroller,nursery", [
            ("European Ergonomic Strollers & Car Seats", "यूरोपियन प्राम व कार सीट", ["all-terrain luxury stroller", "360 ISOFIX car seat"], "luxury"),
            ("Convertible Solid-Wood Cribs & Organic Linens", "डिज़ाइनर बेबी पालना व कॉट", ["solid beechwood crib", "organic Pima cotton bedding"], "luxury"),
            ("Silver Keepsake Rattles & Baby Couture", "चाँदी के खिलौने व बेबी कॉट्योर", ["925 silver rattle", "embroidered baby sherwani/gown"], "premium"),
            ("Theme Nursery Murals & Custom Wardrobes", "नर्सरी रूम सजावट", ["non-toxic wallpaper", "plush rocking horse"], "premium"),
        ]),
        ("Luxury Pet Boutique & Concierge Travel", "लग्ज़री पेट बुटीक व ट्रैवल गियर", "delhi_ncr", "retail", "luxury-pet,pet-boutique,leather-collar", [
            ("Full-Grain Leather Collars & Brass Tags", "लेदर कॉलर व ब्रास टैग", ["hand-stitched collar", "engraved brass medallion"], "premium"),
            ("Designer Pet Sofas & Elevated Marble Feeders", "डिज़ाइनर पेट बेड व फ़ीडर", ["boucle pet sofa", "marble bowl stand"], "premium"),
            ("IATA-Approved Pet Airline Travel Suites", "एयरलाइन पेट ट्रैवल गियर", ["ventilated cabin carrier", "pet stroller"], "mid"),
            ("Organic Spa Grooming & Paw Balms", "ऑर्गेनिक ग्रूमिंग किट", ["oatmeal coat shampoo", "shea paw balm"], "budget"),
        ]),
        ("Luxury Car Detailing, Covers & Travel Gear", "लग्ज़री कार एक्सेसरीज़ व डिटेलिंग", "delhi_ncr", "both", "car-luxury,ppf,detailing,roof-box", [
            ("Self-Healing PPF, Ceramic & Detailing Kits", "पीपीएफ़ व सिरेमिक कोटिंग", ["TPU paint protection film", "microfiber kits"], "luxury"),
            ("Custom Napa Seat Covers & Starlight Ceilings", "कस्टम सीट कवर व रूफ़ बॉक्स", ["perforated leather upholstery", "aerodynamic roof box"], "luxury"),
            ("2-Channel 4K Dashcams & Radar/TPMS", "4K डैशकैम व स्मार्ट मॉनिटर", ["parking-mode 4K dashcam", "portable tyre inflator"], "mid"),
            ("Car Perfumes & Chauffeur Uniform Kits", "लग्ज़री कार परफ़्यूम", ["leather-scent car diffuser", "chauffeur blazer sets"], "premium"),
        ]),
        ("Fine Barware, Espresso & Cigar Lounge Gear", "लग्ज़री बारवेयर, एस्प्रेसो व लाउंज सेटअप", "delhi_ncr", "both", "barware,espresso,wine-fridge,cigar", [
            ("Italian Dual-Boiler Espresso & Grinders", "इटैलियन एस्प्रेसो मशीन", ["E61 group espresso machine", "burr grinder", "tamper station"], "luxury"),
            ("Dual-Zone Wine Cabinets & Crystal Barware", "वाइन कैबिनेट व क्रिस्टल बारवेयर", ["72-bottle wine cooler", "leather ice bucket", "crystal coupes"], "luxury"),
            ("Spanish Cedar Cigar Humidors & Cutters", "सिगार ह्यूमिडोर व एक्सेसरीज़", ["cedar-lined humidor", "digital hygrometer", "torch lighter"], "premium"),
            ("Custom Home Bar Counters & Brass Footrails", "कस्टम होम बार काउंटर", ["backlit onyx bar top", "leather bar stools"], "luxury"),
        ]),
        ("Antique Auctions, Heritage Collectibles & Curios", "एंटीक, दुर्लभ वस्तुएँ व कलेक्शन", "hybrid", "retail", "antiques,collectibles,vintage,sunder-nagar", [
            ("Verified Pre-1947 Silver, Brass & Maps", "सर्टिफ़ाइड विंटेज नक़्शे व धातु कला", ["lithograph maps", "brass gramophones", "antique locks"], "luxury"),
            ("Vintage Cameras, Vinyls & Typewriters", "विंटेज कैमरा व विनाइल रिकॉर्ड", ["restored film camera", "first-pressing LPs"], "premium"),
            ("Collector Coins, Stamps & Signed Books", "दुर्लभ सिक्के व डाक टिकट", ["historic coins", "signed first editions"], "luxury"),
            ("Legal Provenance & Antiquities Compliance", "क़ानूनी प्रमाणन सहायता", ["ASI non-antiquity check", "insurance valuation"], "premium"),
        ]),
        ("Boutique Hotel, Villa & Farm-House Styling", "बुटिक होटल, विला व फ़ार्महाउस स्टाइलिंग", "delhi_ncr", "both", "farmhouse,villa,chhatarpur,hospitality-luxury", [
            ("Outdoor Weatherproof Rattan & Teak Daybeds", "पूल डे-बेड व आउटडोर फ़र्नीचर", ["cabana daybeds", "teak dining sets", "cantilever parasols"], "luxury"),
            ("Fire Pits, Brass Water Spouts & Statues", "फ़ायर पिट व मार्बल फ़व्वारे", ["corten steel fire bowl", "carved stone fountains"], "luxury"),
            ("Guest Room Amenities & Egyptian Cotton Linens", "विला लिनेन व एमेनिटीज़", ["600TC sateen sheets", "waffle bathrobes", "brass trays"], "premium"),
            ("Landscape Architectural Accent Lighting", "फ़ार्महाउस लाइटिंग", ["uplighters for palms", "pathway brass lanterns"], "premium"),
        ]),
        ("Luxury Corporate & Diplomatic Protocol Gifting", "वीआईपी कॉर्पोरेट व डिप्लोमैटिक उपहार", "delhi_ncr", "both", "vip-gifting,protocol,corporate-luxury", [
            ("Bidriware, Meenakari & Pichwai Art Boxes", "बिदरी, मीनाकारी व पिछवाई उपहार", ["pure silver meenakari tray", "hand-painted Pichwai box"], "luxury"),
            ("Leather Desk Portfolios & Brass Statuettes", "लेदर पोर्टफ़ोलियो व कांस्य उपहार", ["monogrammed travel folio", "bronze horse sculpture"], "premium"),
            ("Single-Estate Indian Tea, Coffee & Honey Tins", "प्रीमियम चाय, कॉफ़ी व शहद टिन", ["champagne Darjeeling", "estate arabica", "silver tea infuser"], "premium"),
            ("Custom Embossed Gift Trunks (Bulk VIP)", "कस्टम वीआईपी हैम्पर बॉक्स", ["velvet-lined mahogany boxes", "brass nameplate"], "luxury"),
        ]),
        ("International Luxury Shopping (Dubai / Milan / London)", "विदेशी लग्ज़री शॉपिंग (दुबई / मिलान / लंदन)", "international", "retail", "dubai,milan,london,paris,global-luxury", [
            ("Dubai Gold Souk, Perfumes & Bridal Couture", "दुबई गोल्ड व इत्र शॉपिंग", ["22k/24k gold bullion & bridal", "Dubai oud", "abayas"], "luxury"),
            ("Milan & Paris Fashion Week Showroom Guides", "मिलान व पेरिस फ़ैशन बडी", ["outlet & flagship stylist tour", "VAT refund guidance"], "luxury"),
            ("London Savile Row, Vintage & Watches", "लंदन सविल रो व घड़ियाँ", ["bespoke tailoring fittings", "Portobello antiques"], "luxury"),
            ("Customs Duty, Baggage & Insured Logistics Help", "कस्टम्स व सुरक्षित लॉजिस्टिक्स गाइड", ["VAT refund prep", "duty estimation", "insured courier"], "premium"),
        ]),
        ("Bespoke Equestrian, Golf & Polo Lifestyle", "पोलो, गोल्फ़ व इक्वेस्ट्रियन लाइफ़स्टाइल", "delhi_ncr", "retail", "golf,polo,equestrian,saddlery", [
            ("Custom Fitted Golf Clubs & Bags", "कस्टम गोल्फ़ क्लब व बैग", ["graphite iron sets", "laser rangefinder", "leather golf bag"], "luxury"),
            ("Polo & Riding Boots, Helmets & Saddlery", "राइडिंग बूट व सैंडलरी", ["custom leather tall boots", "safety helmet", "saddle pad"], "luxury"),
            ("Kanpur Export-Grade Saddlery Sourcing", "कानपुर एक्सपोर्ट-ग्रेड सैंडलरी", ["bridle leather tack", "brass stirrups"], "premium"),
            ("Clubhouse Blazer & Crest Embroidery", "क्लबहाउस ब्लेज़र व क्रेस्ट", ["gold-wire crest blazer", "linen trousers"], "premium"),
        ]),
        ("Private Aviation, Yacht & Executive Lounge Styling", "प्राइवेट जेट, लाउंज व एक्ज़ीक्यूटिव स्टाइलिंग", "international", "retail", "yacht,aviation,executive-lounge,bespoke", [
            ("Flame-Retardant Leather & Fine Cabin Throws", "केबिन थ्रो व कुशन", ["cashmere travel throws", "monogrammed headrest covers"], "luxury"),
            ("Compact Silverware & Non-Breakable Crystal", "कॉम्पैक्ट क्रिस्टल व सिल्वर", ["weighted stemless glasses", "custom menu holders"], "luxury"),
            ("Noise-Cancelling Aviation & Travel Electronics", "ट्रैवल ऑडियो व सुरक्षा गियर", ["ANC pilot/cabin headsets", "satellite hotspot"], "luxury"),
            ("Personal Wardrobe Concierge Across Cities", "इंटर-सिटी वार्डरोब प्लानिंग", ["climate-matched capsule wardrobe", "steaming kit"], "luxury"),
        ]),
    ],
    "industrial_setup": [
        ("Chemical Plant & Reactor Setup (Pan-India)", "केमिकल प्लांट व रिएक्टर सेटअप (पैन-इंडिया)", "pan_india", "bulk", "chemical,reactor,gujarat,ankleshwar,vapi", [
            ("SS/Glass-Lined Reactors, Columns & Vessels", "रिएक्टर, कॉलम व स्टोरेज टैंक", ["SS316L reactor", "glass-lined reactor", "distillation column"], "commercial"),
            ("Heat Exchangers, Condensers & Centrifuges", "हीट एक्सचेंजर व सेंट्रीफ़्यूज", ["shell-and-tube exchanger", "basket centrifuge", "rotary dryer"], "commercial"),
            ("Acid-Resistant Pumps, Valves & Piping", "एसिड-रेज़िस्टेंट पंप व वाल्व", ["PTFE-lined diaphragm pumps", "chemical hoses", "flowmeters"], "commercial"),
            ("Industrial Scrubber, Fume Hood & Safety Plant", "स्क्रबर व केमिकल सेफ़्टी", ["packed-bed scrubber", "emergency eyewash shower"], "commercial"),
        ]),
        ("Pharma, Tablet, Capsule & Medical Manufacturing", "फ़ार्मा व मेडिकल उत्पादन यूनिट", "pan_india", "bulk", "pharma,tablet,capsule,baddi,hyderabad,gujarat", [
            ("Rotary Tablet Press, Coating & Blister Lines", "टैबलेट प्रेस व ब्लिस्टर पैकिंग", ["double-rotary press", "fluid bed dryer", "alu-alu blister line"], "commercial"),
            ("Liquid Syrup, Vial Filling & Autoclaves", "सिरप व इंजेक्शन लाइन", ["aseptic vial filler", "steam sterilizer autoclave", "RO-WFI loop"], "commercial"),
            ("HVAC Cleanroom Panels, AHU & Pass-Boxes", "क्लीनरूम पैनल व एयर हैंडलिंग", ["PUF cleanroom panels", "HEPA terminal boxes", "air showers"], "commercial"),
            ("HPLC, Dissolution & QC Lab Setup", "फ़ार्मा क्वालिटी कंट्रोल लैब", ["friability tester", "stability chamber", "analytical balances"], "commercial"),
        ]),
        ("Hospital, Clinic & Diagnostic Lab Setup", "हॉस्पिटल, क्लिनिक व डायग्नोस्टिक लैब सेटअप", "pan_india", "bulk", "hospital,pathology,icu,xray,bhagirath", [
            ("ICU Beds, Ventilators & Multipara Monitors", "आईसीयू बेड, वेंटिलेटर व मॉनिटर", ["5-function ICU bed", "patient monitor", "syringe pumps"], "commercial"),
            ("X-Ray, Ultrasound, ECG & OT Modular Gear", "एक्स-रे, अल्ट्रासाउंड व ओटी", ["digital X-ray unit", "OT shadowless LED lamp", "anaesthesia workstation"], "commercial"),
            ("Pathology Analyzers & Blood Bank Fridges", "पैथोलॉजी लैब मशीनें", ["hematology analyzer", "biochemistry analyzer", "centrifuge"], "commercial"),
            ("Hospital Waiting Furniture & Medical Gas Line", "मेडिकल गैस पाइपलाइन व फ़र्नीचर", ["oxygen manifold", "SS stretcher trolley", "waiting benches"], "commercial"),
        ]),
        ("Rice Mill & Paddy Processing Plant", "राइस मिल व धान प्रोसेसिंग प्लांट", "pan_india", "bulk", "rice-mill,paddy,sortex,raipur,karnal", [
            ("Paddy Pre-Cleaner, Destoner & Husker", "पैडी क्लीनर, डीस्टोनर व हस्कर", ["vibro pre-cleaner", "pneumatic rubber-roll sheller", "paddy separator"], "commercial"),
            ("Silky Rice Polisher, Whitener & Length Grader", "राइस पॉलिशर व ग्रेडर", ["abrasive whitener", "water-mist silky polisher", "rotary sifter"], "commercial"),
            ("Optical Colour Sorter (Sortex) & Boilers", "कलर सॉर्टर (Sortex) व बॉयलर", ["CCD colour sorter", "steam parboiling unit", "paddy dryer"], "commercial"),
            ("Bucket Elevators, Silos & Bagging Scales", "एलिवेटर, साइलो व बैगिंग मशीन", ["grain storage silos", "automatic 25/50kg bag stitcher"], "commercial"),
        ]),
        ("Flour (Atta Chakki), Dal & Besan Mill Plant", "आटा चक्की, दाल मिल व बेसन प्लांट", "pan_india", "bulk", "flour-mill,dal-mill,atta,roller-mill", [
            ("Pneumatic Roller Flour Mill & Emery Chakki", "रोलर फ़्लोर मिल व आटा चक्की", ["stone-burr emery chakki", "plansifter", "bran finisher"], "commercial"),
            ("Dal Dehusking, Splitting & Oil-Polishing Unit", "दाल मिल व पॉलिशिंग यूनिट", ["emery roll dehusker", "dal splitter", "leather polisher"], "commercial"),
            ("Besan Pulverizer & Automated Flour Packing", "बेसन ग्राइंडर व पैकिंग", ["hammer mill pulverizer", "auger 1kg/5kg pouch packer"], "commercial"),
            ("Grain Silos & Dust Cyclone Collectors", "डस्ट कलेक्टर व ग्रेन साइलो", ["pulse-jet bag filter", "magnetic separator"], "commercial"),
        ]),
        ("Cold Storage, Ripening Chamber & Ice Plant", "कोल्ड स्टोरेज, राइपनिंग चैंबर व आइस प्लांट", "pan_india", "bulk", "cold-storage,chiller,ripening,ice-plant", [
            ("PUF Insulated Cold Room Panels & Doors", "पीयूएफ़ पैनल व कोल्ड रूम दरवाज़े", ["100-150mm cam-lock PUF panels", "air curtains"], "commercial"),
            ("Ammonia / Freon Compressors & Evaporators", "कम्प्रेसर व कूलिंग यूनिट", ["Bitzer/Kirloskar compressors", "blast freezer coils"], "commercial"),
            ("Banana/Mango Ethylene Ripening Chambers", "फल पकाने का चैंबर", ["ethylene generator", "humidity controllers", "plastic crates"], "commercial"),
            ("Block Ice & Flake Ice Manufacturing Machines", "बर्फ़ फ़ैक्ट्री मशीन", ["5-ton tube/flake ice machine", "brine tank moulds"], "commercial"),
        ]),
        ("Dairy, Milk Pasteurization & Paneer Plant", "डेयरी, दूध पाश्चराइजेशन व पनीर प्लांट", "pan_india", "bulk", "dairy,milk,paneer,ghee,chiller", [
            ("Bulk Milk Coolers & Road Tanker Reception", "बल्क मिल्क कूलर (BMC)", ["2000L SS304 BMC", "milk analyzer", "CIP cleaning unit"], "commercial"),
            ("Plate Pasteurizer, Homogenizer & Cream Separator", "पाश्चराइज़र व होमोजेनाइज़र", ["HTST pasteurizer", "cream separator", "ghee boiler"], "commercial"),
            ("Paneer Press, Khoa Vat & Curd Filling", "पनीर प्रेस, खोया व दही लाइन", ["pneumatic paneer press", "tilting khoa kettle", "cup filler"], "commercial"),
            ("Milk Pouch FFS Packing & Crate Washers", "दूध पाउच पैकिंग मशीन", ["vertical FFS pouch machine", "crates"], "commercial"),
        ]),
        ("Edible Oil Expeller & Spice Grinding Plant", "खाद्य तेल एक्सपेलर व मसाला प्लांट", "pan_india", "bulk", "oil-mill,spice-plant,kacchi-ghani,pulverizer", [
            ("Cold-Press Kolhu & Heavy Oil Expellers", "कोल्ड-प्रेस कोल्हू व ऑयल एक्सपेलर", ["wooden ghani", "9-bolt oil expeller", "filter press"], "commercial"),
            ("Cryogenic & Hammer Spice Grinders", "मसाला ग्राइंडर व रोस्टर", ["SS spice pulverizer", "drum roaster", "vibratory sieve"], "commercial"),
            ("Oil Refining & Bottle Filling Lines", "रिफ़ाइनरी व बोतल फ़िलिंग", ["deodorizer vessel", "4-head oil bottle filler", "capper"], "commercial"),
            ("Stand-Up Pouch & Nitrogen Flush Packers", "मसाला पाउच पैकिंग", ["multi-head weigher", "nitrogen flush sealer"], "commercial"),
        ]),
        ("Packaging, Bottling & Labelling Machinery", "पैकेजिंग, बॉटलिंग व लेबलिंग मशीनरी", "pan_india", "bulk", "packaging,bottling,pouch,ffs,shrink", [
            ("FFS Pouch, Stick-Pack & Auger Fillers", "पाउच व ऑगर फ़िलिंग मशीन", ["collar-type FFS", "powder auger filler", "band sealer"], "commercial"),
            ("Mineral Water & Beverage Bottling Lines", "बॉटलिंग व आरओ फ़िलिंग लाइन", ["24-bpm rinsing-filling-capping", "PET blow moulder"], "commercial"),
            ("Shrink Tunnel, Strapping & Carton Sealers", "श्रिंक टनल व कार्टन पैकिंग", ["L-sealer shrink tunnel", "box strapping machine"], "commercial"),
            ("Sticker Labellers & Batch Coding Printers", "लेबलिंग व बैच प्रिंटर", ["TIJ inkjet date coder", "wrap-around bottle labeller"], "commercial"),
        ]),
        ("Plastic Injection Moulding & Extrusion Plant", "प्लास्टिक इंजेक्शन मोल्डिंग व एक्सट्रूज़न", "pan_india", "bulk", "plastic,injection-moulding,extrusion,blow-mould", [
            ("Servo Injection Moulding Machines (80–1000T)", "इंजेक्शन मोल्डिंग मशीन", ["servo hydraulic press", "hopper dryer", "auto-loader"], "commercial"),
            ("Blow Moulding & Film Extrusion Plants", "ब्लो मोल्डिंग व फ़िल्म प्लांट", ["HM-HDPE blown film line", "jerrycan blow moulder"], "commercial"),
            ("Custom Steel Moulds, Dies & Chillers", "कस्टम डाई, मोल्ड व चिलर", ["H13 cavity moulds", "industrial water chiller", "cooling tower"], "commercial"),
            ("Scrap Granulators & Virgin Polymer Sourcing", "स्क्रैप दाना कटर व पॉलिमर", ["plastic shredder", "PP/HDPE/LDPE granules"], "commercial"),
        ]),
        ("CNC, Lathe & Mechanical Engineering Workshop", "सीएनसी, लेथ व मैकेनिकल वर्कशॉप", "pan_india", "bulk", "cnc,vmc,lathe,rajkot,ludhiana,peenya,okhla", [
            ("CNC Turning Centers & VMC Milling Machines", "CNC लेथ व VMC मशीनें", ["3-axis/5-axis VMC", "CNC slant-bed lathe", "wire EDM"], "commercial"),
            ("Conventional Lathe, Drill, Shaper & Surface Grinder", "साधारण लेथ, ड्रिल व ग्राइंडर", ["heavy geared lathe", "radial drill", "hydraulic press brake"], "commercial"),
            ("Fiber Laser Cutting & MIG/TIG Welding Units", "लेज़र कटिंग व वेल्डिंग मशीन", ["3kW fiber laser sheet cutter", "CO2/TIG welder"], "commercial"),
            ("Carbide Tooling, Chucks, Micrometers & Coolants", "टूलिंग, चक व माप उपकरण", ["carbide inserts", "CMM/vernier gauges", "cutting oil"], "commercial"),
        ]),
        ("Textile Weaving, Dyeing & Garment Factory", "कपड़ा बुनाई, डाइंग व गारमेंट फ़ैक्ट्री", "pan_india", "bulk", "textile,garment,surat,tiruppur,ludhiana,noida", [
            ("Power Looms, Air-Jet & Circular Knitting", "लूम व निटिंग मशीन", ["air-jet loom", "jacquard loom", "circular knitting machine"], "commercial"),
            ("Industrial Sewing, Overlock & Embroidery", "इंडस्ट्रियल सिलाई व कढ़ाई मशीन", ["Juki/Jack single-needle", "5-thread overlock", "multi-head embroidery"], "commercial"),
            ("Fabric Dyeing Jiggers, Stenters & Steam Press", "डाइंग व फ़िनिशिंग प्लांट", ["soft-flow dyeing", "rotary printing", "vacuum steam iron"], "commercial"),
            ("CAD Pattern Plotters & Cutting Tables", "कपड़ा कटिंग टेबल व CAD प्लॉटर", ["straight-knife fabric cutter", "garment plotter"], "commercial"),
        ]),
        ("Footwear & Leather Manufacturing Unit", "जूता व चमड़ा निर्माण फ़ैक्ट्री", "pan_india", "bulk", "footwear,leather,agra,kanpur,bahadurgarh", [
            ("PU / PVC Sole Injection & Rotary Moulding", "जूता सोल मोल्डिंग मशीन", ["24-station rotary PU machine", "EVA sheet press"], "commercial"),
            ("Upper Skiving, Clicking & Post-Bed Sewing", "अपर सिलाई व कटिंग मशीन", ["hydraulic clicking press", "leather skiving", "lasting machine"], "commercial"),
            ("Conveyor Drying Tunnel & Sole Attaching", "पेस्टिंग व फ़िनिशिंग लाइन", ["infrared drying conveyor", "hydraulic sole press"], "commercial"),
            ("Tanned Leather, EVA Sheets, Eyelets & Lasts", "कच्चा माल व शू लास्ट", ["shoe lasts", "TPR soles", "synthetic PU rolls"], "commercial"),
        ]),
        ("Corrugated Box & Paper Packaging Plant", "गत्ता बॉक्स व पेपर पैकेजिंग प्लांट", "pan_india", "bulk", "corrugated,carton,kraft-paper,sivakasi", [
            ("Oblique Flute Corrugation & Pasting Machine", "कोरूगेशन व पेस्टिंग मशीन", ["2-ply/5-ply corrugator", "sheet pasting roller", "creaser"], "commercial"),
            ("Rotary Slotter, Die-Cutter & Box Stitcher", "स्लॉटर, डाई-कटर व स्टिचर", ["4-bar rotary creaser", "platen die-cutter", "box stapler"], "commercial"),
            ("2-Colour Flexo Printer & Heavy Baler", "बॉक्स प्रिंटिंग व बेलर", ["flexographic box printer", "scrap baling press"], "commercial"),
            ("Kraft Paper Reels & Corrugation Gum Powder", "क्राफ़्ट पेपर रील व गोंद", ["120-250 GSM kraft reels", "starch adhesive"], "commercial"),
        ]),
        ("Commercial Printing Press (Offset, Flex & UV)", "कमर्शियल प्रिंटिंग प्रेस व फ़्लेक्स यूनिट", "pan_india", "bulk", "printing,offset,flex,dtf,okhla,sivakasi", [
            ("4-Colour Offset & Digital Production Press", "ऑफ़सेट व डिजिटल प्रिंटिंग प्रेस", ["Heidelberg/Komori offset", "commercial laser production press"], "commercial"),
            ("Large-Format Eco-Solvent, UV & DTF Printers", "फ़्लेक्स, यूवी व डीटीएफ़ प्रिंटर", ["10ft flex printer", "UV flatbed", "DTF T-shirt printer"], "commercial"),
            ("Guillotine Paper Cutter, Lamination & Binding", "पेपर कटर, लैमिनेशन व बाइंडिंग", ["programmable paper guillotine", "thermal laminator", "perfect binder"], "commercial"),
            ("CTP Plate Setter & Bulk Paper/Ink Stock", "CTP प्लेट व थोक स्याही/काग़ज़", ["art card sheets", "CMYK offset inks", "CTP plates"], "commercial"),
        ]),
        ("Solar Panel Assembly & Renewable Energy Plant", "सोलर पैनल, इन्वर्टर व रिन्यूएबल यूनिट", "pan_india", "bulk", "solar,renewable,pv-module,lithium", [
            ("PV Tabber-Stringer & Solar Laminator", "सोलर पैनल लैमिनेटर व स्ट्रिंगर", ["auto stringer", "double-layer vacuum laminator", "EL tester"], "commercial"),
            ("Sun Simulator, Framing & Junction Box Line", "सन सिम्युलेटर व फ़्रेमिंग", ["IV curve sun simulator", "aluminium frame crimper"], "commercial"),
            ("Lithium Battery Pack Spot-Welder & BMS Testers", "लिथियम बैटरी असेंबली", ["cell sorter", "pneumatic spot welder", "charge-discharge cycler"], "commercial"),
            ("Mono-PERC/TOPCon Cells, EVA & Toughened Glass", "सोलर सेल व ग्लास रॉ मटेरियल", ["ARC tempered glass", "EVA/backsheet rolls"], "commercial"),
        ]),
        ("Brick, Fly-Ash & Concrete Paver Block Plant", "ईंट, फ़्लाई-ऐश व पेवर ब्लॉक प्लांट", "pan_india", "bulk", "flyash,brick,paver,concrete-mixer", [
            ("Hydraulic Fly-Ash Brick Vibro-Press", "फ़्लाई-ऐश ईंट मशीन", ["10-brick automatic vibro press", "pan mixer", "belt conveyor"], "commercial"),
            ("Interlocking Paver & Hollow Block Machines", "इंटरलॉकिंग पेवर ब्लॉक प्लांट", ["vibro-table paver moulds", "concrete block egg-layer"], "commercial"),
            ("RMC Batching Plant & Transit Mixers", "RMC बैचिंग प्लांट", ["30m3/hr batching plant", "cement silos"], "commercial"),
            ("PVC Paver Moulds, Hardener & Pigments", "पीवीसी मोल्ड व रंग", ["zig-zag paver moulds", "iron oxide pigments"], "commercial"),
        ]),
        ("Commercial Furniture & Woodworking Factory", "फ़र्नीचर व वुडवर्किंग फ़ैक्ट्री सेटअप", "pan_india", "bulk", "woodworking,edge-bander,panel-saw,jodhpur", [
            ("Sliding Panel Saw & CNC Wood Router", "पैनल सॉ व वुड CNC राउटर", ["45-deg tilting panel saw", "ATC wood CNC router"], "commercial"),
            ("Automatic Edge-Banding & Cold/Hot Press", "एज-बैंडिंग व लेमिनेट प्रेस", ["6-function edge bander", "hydraulic veneer hot press"], "commercial"),
            ("Multi-Boring, Dust Collector & Spray Booth", "मल्टी-बोरिंग व पेंट बूथ", ["21-spindle boring machine", "water-curtain PU paint booth"], "commercial"),
            ("Plywood, MDF, Veneer & PVC Edge-Band Bulk", "प्लाईवुड, MDF व विनियर (थोक)", ["commercial MDF boards", "PVC edge tape reels", "PUR glue"], "commercial"),
        ]),
        ("Bakery, Confectionery & Biscuit Plant", "बेकरी, बिस्किट व कन्फ़ेक्शनरी प्लांट", "pan_india", "bulk", "bakery,rotary-oven,biscuit,chocolate", [
            ("Rotary Rack Ovens, Deck Ovens & Proofers", "रोटरी रैक ओवन व प्रूफ़र", ["36-tray rotary oven", "stone-deck pizza/bread oven", "steam proofer"], "commercial"),
            ("Planetary Mixers, Spiral Kneaders & Slicers", "मिक्सर, नीडर व ब्रेड स्लाइसर", ["60L planetary mixer", "dough sheeter", "high-speed slicer"], "commercial"),
            ("Biscuit Rotary Moulder & Tunnel Oven", "बिस्किट लाइन व टनल ओवन", ["wire-cut cookie depositor", "gas tunnel baking oven"], "commercial"),
            ("Chocolate Concher, Temperer & Moulds", "चॉकलेट मशीन व मोल्ड", ["chocolate melter", "enrobing belt", "polycarbonate moulds"], "commercial"),
        ]),
        ("New Restaurant & Cloud Kitchen Full Setup", "नया रेस्टोरेंट या क्लाउड किचन पूरा सेटअप", "delhi_ncr", "both", "restaurant-setup,cloud-kitchen,ss-kitchen,pos", [
            ("SS Cooking Ranges, Griddles & Combi Ovens", "स्टील रेंज, ग्रिल व ओवन", ["4-burner Chinese range", "SS tandoor", "deep fryer", "deck oven"], "commercial"),
            ("Under-Counter Fridges, Exhaust Hood & Ducting", "चिलर, चिमनी व डक्टिंग", ["SS worktable with chiller", "baffle exhaust hood", "fresh-air unit"], "commercial"),
            ("Dining Tables, Banquet Seating & Mood Lights", "डाइनिंग फ़र्नीचर व डेकोर", ["teak/marble cafe tables", "upholstered booths", "pendant lights"], "mid"),
            ("POS Billing Terminals, Crockery & Packaging", "बिलिंग पीओएस व डिलीवरी पैकेजिंग", ["touch POS + KOT printer", "custom delivery boxes"], "mid"),
        ]),
        ("Cafe, QSR Franchise & Bakery Store Setup", "नया कैफ़े, आइसक्रीम या QSR स्टोर सेटअप", "delhi_ncr", "both", "cafe-setup,espresso,display-counter", [
            ("Commercial Espresso, Grinder & Blender Gear", "एस्प्रेसो मशीन व ब्लेंडर", ["2-group espresso machine", "sound-enclosed blender", "ice cube maker"], "commercial"),
            ("Curved Glass Refrigerated Pastry Displays", "पेस्ट्री व आइसक्रीम डिस्प्ले काउंटर", ["4ft/6ft chilled glass counter", "gelato batch freezer"], "commercial"),
            ("Waffle Irons, Sandwich Grillers & Fryers", "वॉफ़ल व स्नैक उपकरण", ["commercial contact grill", "countertop induction"], "mid"),
            ("Menu Boards, Branded Cups & Cafe Furniture", "मेनू बोर्ड व कैफ़े फ़र्नीचर", ["backlit menu display", "outdoor patio sets", "printed paper cups"], "mid"),
        ]),
        ("Restaurant / Factory Closure & Liquidation", "रेस्टोरेंट या फ़ैक्ट्री बंद करने व सामान नीलामी/बिक्री", "delhi_ncr", "closure", "closure,liquidation,used-kitchen,scrap,auction", [
            ("Used Commercial Kitchen Asset Valuation & Sale", "पुराने किचन उपकरण की बिक्री व मूल्यांकन", ["refurbished chillers", "SS table buyouts", "oven resale"], "commercial"),
            ("De-Installation, Dismantling & Exhaust Recovery", "डक्टिंग व मशीन अन-इंस्टॉल सेवा", ["kitchen dismantling crew", "copper piping recovery"], "commercial"),
            ("Surplus Packaging, Furniture & Crockery Liquidation", "फ़र्नीचर व क्रॉकरी लॉट बिक्री", ["chair/table bulk lots", "unused crockery clearing"], "budget"),
            ("Industrial Machinery Auction & Scrap Buyers", "फ़ैक्ट्री मशीन व स्क्रैप खरीदार", ["verified used-machinery dealers", "metal scrap recyclers"], "commercial"),
        ]),
        ("Retail Showroom, Pharmacy & Supermarket Setup", "शोरूम, फ़ार्मेसी या सुपरमार्केट सेटअप", "delhi_ncr", "both", "supermarket,racks,pos,showroom,gandhi-nagar", [
            ("Gondola Racks, Checkout Counters & Trolleys", "सुपरमार्केट रैक व काउंटर", ["powder-coated gondola racks", "cashier desk", "wire baskets"], "commercial"),
            ("Jewelry / Garment Glass Display Cabinets", "शोरूम डिस्प्ले व लाइटिंग", ["toughened glass showcases", "LED track lights", "mannequins"], "commercial"),
            ("Barcode Scanners, Thermal Printers & Billing POS", "बारकोड व बिलिंग सिस्टम", ["barcode label printer", "POS terminal", "cash drawer"], "mid"),
            ("EAS Anti-Theft Gates & Storefront Signboards", "एंटी-थेफ़्ट गेट व एलईडी बोर्ड", ["RF security gates", "ACP LED channel-letter board"], "commercial"),
        ]),
        ("Warehouse Racking, Forklift & Material Handling", "वेयरहाउस रैकिंग, फ़ोर्कलिफ़्ट व लॉजिस्टिक्स", "pan_india", "bulk", "warehouse,racks,forklift,pallets,manesar", [
            ("Heavy-Duty Pallet Racks & Mezzanine Floors", "हैवी-ड्यूटी रैक व मेज़ानिन", ["selective pallet racking", "slotted angle racks", "decking"], "commercial"),
            ("Forklifts, Hand Pallet Trucks & Stackers", "फ़ोर्कलिफ़्ट व पैलेट ट्रक", ["2.5T hydraulic pallet jack", "electric reach truck", "scissor lift"], "commercial"),
            ("Plastic Euro Pallets, Crates & Weighing Scales", "प्लास्टिक पैलेट व वेइंग स्केल", ["HDPE 4-way pallets", "2-ton platform scale"], "commercial"),
            ("Dock Levellers, Strip Curtains & Roller Conveyors", "डॉक लेवलर व कन्वेयर", ["gravity roller conveyor", "PVC strip curtains"], "commercial"),
        ]),
        ("ETP / STP Water Treatment & RO Plant", "ईटीपी, एसटीपी, वॉटर ट्रीटमेंट व आरओ प्लांट", "pan_india", "bulk", "etp,stp,ro-plant,water-treatment", [
            ("Industrial RO, DM & Softener Plants", "इंडस्ट्रियल आरओ व डीएम प्लांट", ["1000-10000 LPH FRP/SS RO", "resin softener vessel"], "commercial"),
            ("ETP & Zero Liquid Discharge (ZLD) Systems", "ईटीपी व ZLD प्लांट", ["filter press", "DAF unit", "multi-effect evaporator"], "commercial"),
            ("STP MBBR Media, Blowers & Dosing Pumps", "एसटीपी ब्लोअर व डोज़िंग पंप", ["roots air blower", "electromagnetic dosing pump", "MBBR media"], "commercial"),
            ("Water Testing Meters (TDS, pH, COD/BOD)", "वॉटर क्वालिटी टेस्टिंग उपकरण", ["online pH/TDS controller", "COD digester"], "commercial"),
        ]),
        ("Industrial Boilers, Compressors & DG Power", "बॉयलर, एयर कम्प्रेसर व इंडस्ट्रियल जनरेटर", "pan_india", "bulk", "boiler,compressor,dg-set,pune,gujarat", [
            ("IBR Steam Boilers & Thermic Fluid Heaters", "स्टीम बॉयलर व थर्मिक हीटर", ["wood/gas fired steam boiler", "hot water generator"], "commercial"),
            ("Screw & Reciprocating Air Compressors", "स्क्रू एयर कम्प्रेसर", ["20-100 HP screw compressor", "air receiver tank", "refrigerated dryer"], "commercial"),
            ("Silent Diesel & Gas Generators (15–1000 kVA)", "साइलेंट इंडस्ट्रियल जनरेटर", ["CPCB-IV+ acoustic DG set", "AMF sync panel"], "commercial"),
            ("Hydraulic Power Packs & Industrial Blowers", "हाइड्रोलिक पावर पैक", ["centrifugal ID/FD fans", "gearbox motors"], "commercial"),
        ]),
        ("Industrial Lab Testing & QC Instruments", "इंडस्ट्रियल टेस्टिंग व क्वालिटी कंट्रोल लैब", "pan_india", "bulk", "testing-lab,utm,spectrometer,ambala", [
            ("UTM Tensile, Compression & Hardness Testers", "यूनिवर्सल टेस्टिंग मशीन (UTM)", ["50kN computerized UTM", "Rockwell hardness tester"], "commercial"),
            ("Spectrometers, Moisture & Viscosity Meters", "स्पेक्ट्रोमीटर व लैब उपकरण", ["XRF alloy analyzer", "UV-Vis spectrophotometer", "viscometer"], "commercial"),
            ("Environmental Chambers, Ovens & Microscopes", "हॉट एयर ओवन व माइक्रोस्कोप", ["salt-spray corrosion chamber", "muffle furnace", "metallurgical scope"], "commercial"),
            ("NABL Calibration Weights & Glassware", "कैलिब्रेशन वेट व लैब ग्लासवेयर", ["borosilicate flasks", "E2 calibration weights"], "mid"),
        ]),
        ("Industrial Safety, PPE & Plant Fire Suppression", "फ़ैक्ट्री सुरक्षा, पीपीई व फ़ायर सिस्टम", "pan_india", "bulk", "ppe,fire-hydrant,safety,helmets", [
            ("Fire Hydrant, Sprinkler & Suppression Systems", "फ़ायर हाइड्रेंट व स्प्रिंकलर प्लांट", ["jockey/diesel fire pumps", "sprinkler heads", "hose reels"], "commercial"),
            ("Helmets, Steel-Toe Boots, Harnesses & Gloves", "पीपीई किट, हेलमेट व सेफ़्टी शूज़", ["IS-marked safety shoes", "full-body harness", "cut-resistant gloves"], "budget"),
            ("Gas Leak Detectors & Lockout-Tagout Kits", "गैस डिटेक्टर व LOTO किट", ["4-gas portable monitor", "LOTO padlock station"], "mid"),
            ("Reflective Cones, Convex Mirrors & Eyewash", "प्लांट साइनेज व आपातकालीन स्टेशन", ["industrial dome mirrors", "wall-mount eyewash"], "budget"),
        ]),
        ("Raw Materials Wholesale (Polymers, Metals, Yarn)", "कच्चा माल थोक (पॉलिमर, स्टील, यार्न, केमिकल)", "pan_india", "bulk", "raw-material,polymers,steel,chemical,mandi-gobindgarh", [
            ("Virgin & Recycled Polymer Granules", "प्लास्टिक दाना (PP/HDPE/ABS)", ["virgin raffia PP", "blow-grade HDPE", "PET resin"], "commercial"),
            ("Mild Steel, SS Sheets, Coils & Aluminium", "एमएस व स्टेनलेस स्टील शीट/कॉइल", ["304/316 SS sheets", "HR/CR coils", "aluminium extrusions"], "commercial"),
            ("Industrial Solvents, Acids & Bulk Chemicals", "इंडस्ट्रियल केमिकल व सॉल्वेंट", ["caustic soda flakes", "glycerine", "IPA drums"], "commercial"),
            ("Cotton, Polyester & Viscose Cone Yarns", "सूत व यार्न (थोक)", ["combed cotton cones", "POY polyester yarn"], "commercial"),
        ]),
        ("Electrical Switchgear, Transformers & Cables", "ट्रांसफ़ॉर्मर, स्विचगियर व एचटी केबल", "pan_india", "bulk", "transformer,panel,cable,switchgear,bhagirath", [
            ("Distribution Transformers & Voltage Stabilizers", "ट्रांसफ़ॉर्मर व सर्वो स्टेबलाइज़र", ["250/500 kVA transformer", "oil-cooled servo stabilizer"], "commercial"),
            ("LT/HT PCC, MCC & APFC Capacitor Panels", "PCC/MCC व कैपेसिटर पैनल", ["400A main LT panel", "APFC harmonic panel", "VFD drives"], "commercial"),
            ("Armoured XLPE Power Cables & Busbars", "आर्मर्ड केबल व कॉपर बसबार", ["3.5-core armoured cable", "perforated cable trays"], "commercial"),
            ("Industrial High-Bay LED & Flameproof Lights", "हाई-बे व फ़्लेमप्रूफ़ लाइट्स", ["150W high-bay LED", "Ex-d flameproof fixtures"], "commercial"),
        ]),
        ("Beverage, Juice & Soft Drink Bottling Line", "जूस, सोडा व पेय पदार्थ बॉटलिंग प्लांट", "pan_india", "bulk", "beverage,juice,carbonator,pasteurizer", [
            ("Fruit Pulper, Blending Tanks & Homogenizer", "जूस पल्पर व ब्लेंडिंग टैंक", ["SS jacketed mixing tanks", "pasteurizer", "carbonator"], "commercial"),
            ("Carbonated & Non-Carbonated Rinser-Filler", "बॉटरिंग व क्राउन कैपर", ["3-in-1 monoblock filler", "shrink sleeve applicator"], "commercial"),
            ("Commercial RO & Chiller Unit for Beverages", "बेवरेज वॉटर ट्रीटमेंट", ["2000 LPH beverage RO", "glycol chiller"], "commercial"),
            ("Food-Grade Cans, PET Preforms & Caps", "पीईटी प्रीफ़ॉर्म, कैन व ढक्कन", ["28mm PCO caps", "aluminium cans", "PET preforms"], "commercial"),
        ]),
        ("Cosmetic, Herbal, Soap & Detergent Plant", "कॉस्मेटिक, हर्बल, साबुन व डिटर्जेंट प्लांट", "pan_india", "bulk", "cosmetic,soap,detergent,homogenizer", [
            ("Vacuum Emulsifier & Cream Mixing Kettles", "क्रीम व शैम्पू मिक्सर", ["vacuum homogenizing mixer", "tube filler & crimper"], "commercial"),
            ("Soap Plodder, Stamping & Detergent Ribbon Mixer", "साबुन व सर्फ़ मशीन", ["toilet soap plodder", "sigma kneader", "detergent ribbon blender"], "commercial"),
            ("Dropper, Pump Bottles & Rigid Cosmetic Jars", "कॉस्मेटिक बोतल व जार (थोक)", ["airless pump bottles", "amber dropper bottles"], "budget"),
            ("Stability Chambers & AYUSH Lab Basics", "लैब व पैकिंग टूल्स", ["viscometer", "shrink banding machine"], "commercial"),
        ]),
        ("Paper Cup, Plate & Eco-Packaging Unit", "पेपर कप, दोना-पत्तल व ईको-पैकिंग फ़ैक्ट्री", "pan_india", "bulk", "paper-cup,dona-plate,bio-bag,faridabad,noida", [
            ("High-Speed Automatic Paper Cup Machines", "हाई-स्पीड पेपर कप मशीन", ["80-120 pcs/min cup former", "bottom punching", "air compressor"], "commercial"),
            ("Double-Die Dona Plate & Thali Machines", "दोना-पत्तल व थाली मशीन", ["hydraulic double-die thali machine", "die moulds"], "commercial"),
            ("Bio-Compostable Carry Bag Making Line", "बायो-डिग्रेडेबल बैग लाइन", ["PBAT blown film machine", "bag cutting-sealing"], "commercial"),
            ("PE/PLA-Coated Paper Bottom & Side Reels", "पेपर कप ब्लैंक्स व रील", ["pre-printed cup fans", "PLA food-grade rolls"], "budget"),
        ]),
        ("Wire, Cable & PVC/HDPE Pipe Extrusion Plant", "तार, केबल और पीवीसी/एचडीपीई पाइप प्लांट", "pan_india", "bulk", "pvc-pipe,hdpe,wire-extrusion,bawana", [
            ("Twin-Screw PVC & HDPE Pipe Extrusion Lines", "पीवीसी/एचडीपीई पाइप एक्सट्रूज़र", ["upvc pipe line", "vacuum calibration tank", "planetary cutter"], "commercial"),
            ("Copper Wire Drawing & PVC Coating Line", "कॉपर वायर ड्रॉइंग व कोटिंग", ["rod breakdown machine", "extruder crosshead", "spark tester"], "commercial"),
            ("High-Speed PVC Mixer & Pipe Socketing Unit", "मिक्सर व सॉकेटिंग मशीन", ["heater-cooler mixer", "belling machine"], "commercial"),
            ("PVC Resin, Calcium Carbonate & Masterbatch", "पाइप रॉ मटेरियल", ["SG-5 PVC resin", "stabilizer additives", "colour masterbatch"], "commercial"),
        ]),
        ("Auto Components, Tyre Retreading & Service Bay", "ऑटो पार्ट्स, टायर री-ट्रेडिंग व गैराज सेटअप", "pan_india", "bulk", "garage,auto-parts,manesar,faridabad,tyre", [
            ("2-Post/4-Post Car Lifts, Wheel Aligner & Balancer", "कार लिफ़्ट व व्हील एलाइनर", ["3D wheel aligner", "tyre changer", "4T hydraulic 2-post lift"], "commercial"),
            ("OBD Diagnostic Scanners & AC Recovery Units", "ऑटो स्कैनर व एसी रिकवरी", ["multi-brand OBD tablet", "automated AC gas station"], "commercial"),
            ("Tyre Retreading Autoclave & Buffer Machines", "टायर री-ट्रेडिंग प्लांट", ["tyre curing chamber", "envelope rim", "buffing lathe"], "commercial"),
            ("Forging, Die-Casting & Auto Spare Wholesale", "ऑटो स्पेयर व डाई-कास्टिंग", ["Kashmere Gate OEM spares", "lubricants bulk"], "commercial"),
        ]),
        ("Agro-Processing, Poultry & Cattle Feed Mill", "एग्रो प्रोसेसिंग व पशु आहार (फ़ीड) प्लांट", "pan_india", "bulk", "cattle-feed,agro,pellet,dehydrator", [
            ("Ring-Die Pellet Mill, Hammer & Batch Mixer", "पेलेट मिल व मिक्सर", ["2-ton/hr cattle feed pelletizer", "hammer mill", "cooler"], "commercial"),
            ("Solar / Heat-Pump Fruit & Veg Dehydrators", "सब्ज़ी/फल डिहाइड्रेटर", ["SS tray dryer", "vegetable washer", "slicer"], "commercial"),
            ("Hydroponic & Polyhouse Shade-Net Gear", "पॉलीहाउस व हाइड्रोपोनिक सामान", ["UV-stabilised poly film", "NFT channels", "foggers"], "commercial"),
            ("Seed Grading, Treating & Moisture Meters", "बीज ग्रेडिंग व टेस्टिंग", ["seed gravity separator", "digital grain moisture meter"], "mid"),
        ]),
        ("Jewellery Casting, Laser Hallmarking & Polish Unit", "आभूषण कास्टिंग, लेज़र हॉलमार्किंग व पॉलिश यूनिट", "pan_india", "bulk", "jewellery-machinery,karigar,laser-welder,zaveri", [
            ("Vacuum Induction Gold/Silver Casting Machine", "वैक्यूम गोल्ड कास्टिंग मशीन", ["vacuum casting furnace", "wax injector", "burnout furnace"], "commercial"),
            ("Fiber Laser Hallmarking & Solder Welders", "लेज़र हॉलमार्किंग व वेल्डिंग", ["20W/30W jewelry laser marker", "micro laser welder"], "commercial"),
            ("Ultrasonic Cleaners, Magnetic Tumblers & Filters", "पॉलिश व गोल्ड रिकवरी यूनिट", ["magnetic pin polisher", "dust collector recovery hood"], "commercial"),
            ("Karigar Workbenches & Loupes/Microscopes", "कारीगर बेंच व माइक्रोस्कोप", ["jeweller teak workbench", "stereo microscope"], "mid"),
        ]),
        ("Electronics PCB Assembly, SMT & LED Plant", "इलेक्ट्रॉनिक्स पीसीबी असेंबली, एसएमटी व एलईडी प्लांट", "pan_india", "bulk", "smt,pcb,led-manufacturing,noida,bengaluru", [
            ("SMT Pick-and-Place, Stencil Printer & Reflow Oven", "एसएमटी पिक-एंड-प्लेस व रिफ़्लो ओवन", ["LED pick-and-place", "6-zone reflow oven", "solder paste printer"], "commercial"),
            ("Wave Soldering & ESD Assembly Workbenches", "वेव सोल्डरिंग व ईएसडी बेंच", ["lead-free wave solder", "ESD anti-static mats & wrist straps"], "commercial"),
            ("LED Bulb Punching, Laser Branding & Aging Rack", "एलईडी बल्ब असेंबली लाइन", ["ticking punching machine", "automated aging test rack", "integrating sphere"], "commercial"),
            ("Oscilloscopes, SMD Reel Racks & Components", "टेस्टिंग स्कोप व कंपोनेंट्स", ["digital oscilloscope", "SMT feeder carts", "IC/driver bulk"], "commercial"),
        ]),
    ],
}


# Regions catalog:
# (section, country, state, city, zone_or_area, hub_name, hub_type, specialty, closed_day, is_highlighted)
REGIONS: List[Tuple[str, str, str, str, str, str, str, str, str, int]] = [
    # --- DELHI NCR (Highlighted Default Hub) ---
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Old Delhi", "Chandni Chowk & Kinari Bazar", "retail_market", "Bridal lehengas, wedding cards, gotta-kinari, silver, spices & lights", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Old Delhi", "Sadar Bazar", "wholesale_market", "Bulk festival goods, toys, cosmetics, gifts, return favours & crockery", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Old Delhi", "Chawri Bazar & Nai Sarak", "wholesale_market", "Wedding cards, paper, printing supplies, pipes/sanitary & books", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Old Delhi", "Bhagirath Palace", "wholesale_market", "Architectural lighting, chandeliers, electricals & surgical/medical equipment", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Old Delhi", "Khari Baoli", "wholesale_market", "Wholesale dry fruits, saffron, whole spices & wedding pantry rations", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Central Delhi", "Karol Bagh & Gaffar Market", "retail_market", "Groom sherwanis, bridal attire, gold jewellery, electronics & auto accessories", "Monday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "Central Delhi", "Connaught Place & Janpath", "commercial_hub", "Flagship showrooms, luxury watches, handicrafts & lifestyle retail", "Open all week (Janpath casual)", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Lajpat Nagar Central Market", "retail_market", "Ethnic suits, bridal trousseau, footwear, curtains & wedding gifting", "Monday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Sarojini Nagar & INA Market", "retail_market", "Budget fashion, daily apparel, imported pantry & specialty produce", "Monday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "South Extension (I & II)", "luxury_district", "Bridal couture, heritage gold/polki jewellery & designer wear", "Monday (varies)", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Shahpur Jat & Mehrauli", "luxury_district", "Boutique couture designers, contemporary bridal & studio art", "Open most days", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Khan Market & Sunder Nagar", "luxury_district", "Luxury lifestyle, books, antiques, silverware & gourmet hampers", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Vasant Kunj (DLF Emporio & Promenade)", "luxury_district", "International couture, Swiss horology & luxury designer bags", "Open all week", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Nehru Place", "commercial_hub", "Laptops, custom PCs, enterprise IT hardware, CCTV & printing", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "South Delhi", "Okhla Industrial Area (Phase I-III)", "industrial_cluster", "Garment factories, printing presses, packaging & CNC workshops", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "West Delhi", "Kirti Nagar Furniture & Marble Hub", "retail_market", "Custom sofas, teak furniture, modular kitchens & furnishings", "Monday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "West Delhi", "Mayapuri Industrial Area", "industrial_cluster", "Used machinery, tent/truss hardware, catering steel & spare parts", "Sunday", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "East Delhi", "Ghazipur Flower & Mandi Hub", "wholesale_market", "Wholesale fresh flowers, orchids, event garlands & greenery", "Open daily (early morning)", 1),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "North Delhi", "Kamla Nagar & Bawana Industrial Area", "retail_market", "Youth fashion/stationery + Bawana plastic, cable & packaging units", "Monday / Sunday", 0),
    ("delhi_ncr", "India", "Delhi", "New Delhi", "West Delhi", "Paharganj & Tilak Nagar", "retail_market", "Travel leather luggage, ethnic wear & brass/ritual samagri", "Monday (Tilak Nagar Wednesday)", 0),
    ("delhi_ncr", "India", "Uttar Pradesh", "Noida", "Sector 18 & Atta Market", "Noida Sector 18 & DLF Mall of India", "commercial_hub", "Electronics, bridal/family apparel, jewellery & lifestyle", "Open all week", 1),
    ("delhi_ncr", "India", "Uttar Pradesh", "Noida", "Phase II / Sector 63", "Noida Electronic & Garment Manufacturing Belt", "industrial_cluster", "PCB/SMT electronics, LED plants, garment exports & commercial kitchens", "Sunday", 1),
    ("delhi_ncr", "India", "Uttar Pradesh", "Greater Noida", "Surajpur / Ecotech", "Greater Noida Ecotech Industrial Hub", "industrial_cluster", "Auto components, cold storage & packaging machinery", "Sunday", 0),
    ("delhi_ncr", "India", "Haryana", "Gurugram", "MG Road & Sikandarpur", "MG Road Furniture, Lighting & Marble Hub", "luxury_district", "Designer sofas, chandeliers, marble & modular luxury kitchens", "Tuesday (varies)", 1),
    ("delhi_ncr", "India", "Haryana", "Gurugram", "Sadar / Banjara / Galleria", "Gurugram Galleria, CyberHub & Banjara Market", "retail_market", "Boutique home decor, ceramics, upscale dining & lifestyle shopping", "Open all week", 1),
    ("delhi_ncr", "India", "Haryana", "Gurugram", "IMT Manesar / Udyog Vihar", "Manesar & Udyog Vihar Industrial Belt", "industrial_cluster", "Warehouse racking, forklifts, garment/apparel & auto engineering", "Sunday", 1),
    ("delhi_ncr", "India", "Haryana", "Faridabad", "NIT / Sector 24", "Faridabad Industrial Estate", "industrial_cluster", "CNC machinery, sheet metal, paper cup machines & tractor spares", "Sunday", 1),
    ("delhi_ncr", "India", "Uttar Pradesh", "Ghaziabad", "Sahibabad / Loni", "Sahibabad Industrial Hub", "industrial_cluster", "Corrugated boxes, boilers, food processing & steel fabrication", "Sunday", 0),

    # --- PAN-INDIA (State-wise Industrial Clusters & Regional Hubs — Highlighted) ---
    ("pan_india", "India", "Gujarat", "Ankleshwar & Vapi", "GIDC Chemical Belt", "Ankleshwar & Vapi GIDC Chemical Cluster", "industrial_cluster", "Chemical reactors, glass-lined vessels, ETP plants & bulk solvents", "Sunday", 1),
    ("pan_india", "India", "Gujarat", "Surat", "Ring Road & Sachin GIDC", "Surat Textile & Diamond Machinery Hub", "industrial_cluster", "Wholesale sarees/lehenga fabrics, looms, embroidery & laser diamond gear", "Sunday", 1),
    ("pan_india", "India", "Gujarat", "Rajkot", "Shapar-Veraval / Bhaktinagar", "Rajkot CNC, Foundry & Agro-Machinery Hub", "industrial_cluster", "CNC lathes, flour/dal mill machinery, oil expellers & diesel engines", "Wednesday/Sunday", 1),
    ("pan_india", "India", "Gujarat", "Ahmedabad", "Vatva / Naroda / Changodar", "Ahmedabad Pharma, Packaging & Polymer Hub", "industrial_cluster", "Pharma tablet/blister lines, injection moulding & textile chemicals", "Sunday", 1),
    ("pan_india", "India", "Gujarat", "Morbi", "ceramic belt", "Morbi Ceramic & Sanitaryware Hub", "industrial_cluster", "Bulk vitrified tiles, designer porcelain slabs & bathroom sanitaryware", "Open most days", 1),
    ("pan_india", "India", "Karnataka", "Bengaluru", "Peenya Industrial Area", "Peenya Engineering, CNC & Automation Hub", "industrial_cluster", "Precision CNC/VMC, industrial robotics, switchgear & SMT electronics", "Sunday", 1),
    ("pan_india", "India", "Karnataka", "Bengaluru", "Bommasandra / Jigani", "Bengaluru Biotech, Pharma & Cold-Chain Hub", "industrial_cluster", "Pharma cleanrooms, lab instruments & specialty electronics", "Sunday", 1),
    ("pan_india", "India", "Maharashtra", "Mumbai", "Zaveri Bazar / Kalbadevi / Bhiwandi", "Mumbai Bullion, Jewellery Machinery & Logistics Hub", "wholesale_market", "Gold/diamond casting machines, fine jewellery & warehouse hubs", "Sunday", 1),
    ("pan_india", "India", "Maharashtra", "Pune", "Pimpri-Chinchwad / Chakan MIDC", "Pune Auto, Boiler & Packaging Machinery Hub", "industrial_cluster", "Steam boilers, screw compressors, auto automation & FFS packaging", "Sunday", 1),
    ("pan_india", "India", "Tamil Nadu", "Coimbatore", "Peelamedu / Kurichi SIDCO", "Coimbatore Pumps, Wet-Grinders & Textile Machinery", "industrial_cluster", "Industrial motors, wet grinders, textile spinning & foundry tools", "Sunday", 1),
    ("pan_india", "India", "Tamil Nadu", "Tiruppur", "Kumaran Road / Avinashi", "Tiruppur Knitwear & Garment Export Hub", "industrial_cluster", "Bulk cotton T-shirts, kidswear, knitting & dyeing machinery", "Sunday", 1),
    ("pan_india", "India", "Tamil Nadu", "Sivakasi", "Printing & Match Belt", "Sivakasi Commercial Printing & Green Fireworks", "industrial_cluster", "Offset box printing, wedding cards, calendars & certified green fireworks", "Sunday", 1),
    ("pan_india", "India", "Punjab", "Ludhiana", "Focal Point / Gill Road", "Ludhiana Machine Tools, Cycles & Woollens Hub", "industrial_cluster", "Heavy lathes, garment knitting, bicycles, sewing machines & winterwear", "Sunday", 1),
    ("pan_india", "India", "Punjab", "Jalandhar", "Leather Complex / Basti Nau", "Jalandhar Sports Goods & Leather Hub", "industrial_cluster", "Cricket/football equipment, surgical tools & sports apparel", "Sunday", 0),
    ("pan_india", "India", "Telangana", "Hyderabad", "Jeedimetla / Genome Valley", "Hyderabad Pharma, Bulk Drugs & Cleanroom Hub", "industrial_cluster", "API reactors, pharma cleanrooms, stainless vessels & lab testing", "Sunday", 1),
    ("pan_india", "India", "Uttar Pradesh", "Kanpur", "Jajmau / Dada Nagar", "Kanpur Leather, Footwear & Saddlery Hub", "industrial_cluster", "Safety boots, equestrian saddlery, leather goods & flour machinery", "Sunday", 1),
    ("pan_india", "India", "Uttar Pradesh", "Agra", "Hing Ki Mandi / Sikandra", "Agra Footwear Manufacturing Hub", "industrial_cluster", "Shoe soles, PU rotary machines, bulk leather & bridal footwear", "Monday/Sunday", 1),
    ("pan_india", "India", "Uttar Pradesh", "Varanasi & Moradabad", "Handloom & Brass Clusters", "Varanasi Silk Looms & Moradabad Brassware Hub", "wholesale_market", "Authentic Banarasi sarees, brass chandeliers, urlis & hotel chafing dishes", "Varies", 1),
    ("pan_india", "India", "Rajasthan", "Jaipur & Kishangarh", "Johari Bazar / Sitapura / Kishangarh", "Jaipur Gemstone/Bridal & Kishangarh Marble Hub", "luxury_district", "Polki/gemstones, block-print textiles & imported Italian marble yards", "Open most days", 1),
    ("pan_india", "India", "Chhattisgarh", "Raipur", "Urla / Siltara", "Raipur Rice Mill & Steel Plant Cluster", "industrial_cluster", "Parboiling rice mills, sortex plants, dal mills & structural steel", "Sunday", 1),
    ("pan_india", "India", "Haryana", "Karnal & Panipat", "Agro & Textile Belts", "Karnal Rice-Mill Machinery & Panipat Handloom Hub", "industrial_cluster", "Paddy processing lines, dairy gear & wholesale blankets/carpets/curtains", "Sunday", 1),
    ("pan_india", "India", "West Bengal", "Kolkata", "Burrabazar & Kumartuli", "Kolkata Puja Pandal, Dhakai & Jute Hub", "wholesale_market", "Durga puja idols/decor, dhakai sarees, conch/brass & packaging machinery", "Sunday", 1),
    ("pan_india", "India", "Madhya Pradesh", "Indore & Pithampur", "Pithampur Industrial Area", "Indore Namkeen Machinery & Pharma Hub", "industrial_cluster", "Commercial snacks/namkeen fryers, soy/dal mills & pharma packaging", "Sunday", 1),

    # --- INTERNATIONAL (Highlighted Global Shopping & Sourcing Section) ---
    ("international", "UAE", "Dubai", "Dubai", "Deira / Dubai Mall / Al Quoz", "Dubai Gold Souk, Oud Perfumes & Couture Hub", "global_sourcing_hub", "Bridal gold, pure oud/bakhoor, abayas, luxury mall concierge & re-exports", "Open all week", 1),
    ("international", "Thailand", "Bangkok", "Bangkok", "Pratunam / Chatuchak / MBK", "Bangkok Fashion, Decor & Wholesale Hub", "global_sourcing_hub", "Boutique apparel, event artificial flowers, home decor & jewellery accessories", "Open all week", 1),
    ("international", "China", "Guangdong & Zhejiang", "Guangzhou & Yiwu", "Yiwu International Trade City", "Guangzhou Lighting/Electronics & Yiwu Wholesale", "global_sourcing_hub", "Factory OEM machinery, hotel furniture, chandeliers & bulk event supplies", "Open all week", 1),
    ("international", "Italy", "Lombardy", "Milan", "Quadrilatero della Moda", "Milan Couture, Italian Furniture & Leather Hub", "global_sourcing_hub", "Haute couture, designer leather trunks, marble fixtures & luxury interiors", "Sunday (varies)", 1),
    ("international", "United Kingdom", "England", "London", "Savile Row / Bond Street / Portobello", "London Bespoke Tailoring, Horology & Antiques", "global_sourcing_hub", "Bespoke suiting, vintage watches, luxury bridal & heirloom silver", "Sunday (varies)", 1),
    ("international", "Germany", "Bavaria", "Munich & Frankfurt", "Bavarian Precision Engineering", "Germany Industrial Automation, CNC & Pharma Gear", "global_sourcing_hub", "Precision CNC lines, medical diagnostics, kitchen hardware & optics", "Sunday", 1),
    ("international", "Japan", "Tokyo", "Tokyo", "Ginza / Akihabara / Sabae", "Tokyo Horology, Eyewear & Electronics Hub", "global_sourcing_hub", "Japanese titanium eyewear, audiophile audio, precision knives & watches", "Open all week", 1),
]


def build_payload() -> Dict[str, object]:
    """Assemble and validate the structured taxonomy and regional hubs."""
    pillars_out = []
    categories_out = []
    sub_categories_out = []

    seen_cat_slugs = set()
    seen_sub_slugs = set()
    cat_order = 0

    for p_slug, p_en, p_hi, p_desc, p_geo, p_order in PILLARS:
        pillars_out.append({
            "slug": p_slug,
            "name_en": p_en,
            "name_hi": p_hi,
            "description": p_desc,
            "default_geo_scope": p_geo,
            "sort_order": p_order,
        })
        for cat_en, cat_hi, geo_scope, buying_modes, keywords, subs in TAXONOMY_SPEC[p_slug]:
            cat_order += 1
            cat_slug = slugify(cat_en)
            if cat_slug in seen_cat_slugs:
                cat_slug = f"{cat_slug}-{cat_order}"
            seen_cat_slugs.add(cat_slug)
            categories_out.append({
                "pillar_slug": p_slug,
                "slug": cat_slug,
                "name_en": cat_en,
                "name_hi": cat_hi,
                "geo_scope": geo_scope,
                "buying_modes": buying_modes,
                "keywords": keywords,
                "sort_order": cat_order,
            })
            for sub_idx, (sub_en, sub_hi, items, tier) in enumerate(subs, start=1):
                sub_slug = f"{cat_slug}--{slugify(sub_en)}"
                if sub_slug in seen_sub_slugs:
                    sub_slug = f"{sub_slug}-{sub_idx}"
                seen_sub_slugs.add(sub_slug)
                sub_categories_out.append({
                    "category_slug": cat_slug,
                    "slug": sub_slug,
                    "name_en": sub_en,
                    "name_hi": sub_hi,
                    "sample_items": items,
                    "typical_budget_tier": tier,
                    "sort_order": sub_idx,
                })

    regions_out = [
        {
            "section": r[0],
            "country": r[1],
            "state": r[2],
            "city": r[3],
            "zone_or_area": r[4],
            "hub_name": r[5],
            "hub_type": r[6],
            "specialty": r[7],
            "closed_day": r[8],
            "is_highlighted": r[9],
        }
        for r in REGIONS
    ]

    return {
        "taxonomy": {
            "stats": {
                "pillars": len(pillars_out),
                "categories": len(categories_out),
                "sub_categories": len(sub_categories_out),
            },
            "pillars": pillars_out,
            "categories": categories_out,
            "sub_categories": sub_categories_out,
        },
        "regions": {
            "stats": {
                "total_hubs": len(regions_out),
                "delhi_ncr": sum(1 for r in regions_out if r["section"] == "delhi_ncr"),
                "pan_india": sum(1 for r in regions_out if r["section"] == "pan_india"),
                "international": sum(1 for r in regions_out if r["section"] == "international"),
            },
            "hubs": regions_out,
        },
    }


def main() -> None:
    """Write data/master_taxonomy.json and data/regions_and_hubs.json."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    payload = build_payload()

    tax_path = DATA_DIR / "master_taxonomy.json"
    reg_path = DATA_DIR / "regions_and_hubs.json"
    tax_path.write_text(json.dumps(payload["taxonomy"], ensure_ascii=False, indent=2), encoding="utf-8")
    reg_path.write_text(json.dumps(payload["regions"], ensure_ascii=False, indent=2), encoding="utf-8")

    t_stats = payload["taxonomy"]["stats"]
    r_stats = payload["regions"]["stats"]
    print(f"Generated {tax_path}: {t_stats}")
    print(f"Generated {reg_path}: {r_stats}")


if __name__ == "__main__":
    main()
