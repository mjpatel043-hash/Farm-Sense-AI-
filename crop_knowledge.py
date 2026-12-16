"""
Bilingual (English + Hindi) Agricultural Knowledge Base & Custom Solution Engine
for Rice, Wheat, Corn, Potato, Cotton, and Soybean.

Provides actionable immediate solutions, organic/cultural care, and prevention
while enforcing strict guardrails against unsafe pesticide mixing or exact chemical dosages.
"""

from typing import Dict, List

CROP_GUIDES: Dict[str, dict] = {
    "Rice": {
        "emoji": "🌾",
        "name_hi": "धान (चावल)",
        "season": "Kharif (Monsoon) / Irrigated Rabi",
        "season_hi": "खरीफ (मानसून) / सिंचित रबी",
        "overview": (
            "Rice grows in flooded or moist lowland fields where high humidity favors fungal "
            "and bacterial leaf diseases such as Leaf Blast, Brown Spot, and Bacterial Leaf Blight."
        ),
        "overview_hi": (
            "धान नमी और पानी वाले खेतों में उगता है, जहाँ अधिक नमी के कारण झुलसा (Leaf Blast), "
            "भूरा धब्बा (Brown Spot) और जीवाणु पत्ती झुलसा जैसे रोग जल्दी फैलते हैं।"
        ),
        "scouting_tip": "Inspect 20 hills diagonally across the paddy weekly, especially after heavy dew or urea top-dressing.",
        "scouting_tip_hi": "हर सप्ताह खेत में तिरछे चलकर 20 पौधों की पत्तियाँ देखें, खासकर यूरिया डालने या भारी ओस के बाद।",
        "common_leaf_issues": [
            {
                "name": "Rice Leaf Blast",
                "name_hi": "धान का झुलसा रोग (Leaf Blast)",
                "type": "Fungal (Magnaporthe oryzae)",
                "severity": "High",
                "visual_signs": "Diamond- or spindle-shaped spots with gray/whitish centers and dark brown margins.",
                "visual_signs_hi": "पत्तियों पर आँख या हीरे (spindle) के आकार के धब्बे, बीच में भूरा-सफेद और किनारों पर गहरा भूरा रंग।",
                "look_alike": "Brown Spot has small round/oval spots, whereas Leaf Blast forms pointed diamond-shaped lesions.",
                "look_alike_hi": "भूरा धब्बा में छोटे गोल/अंडाकार दाग होते हैं, जबकि झुलसा रोग में नुकीले हीरे के आकार के धब्बे बनते हैं।",
                "preventive_steps": [
                    "STOP extra urea/nitrogen top-dressing immediately — excess nitrogen softens leaves and spreads blast fast.",
                    "Maintain shallow uniform standing water (2–5 cm); avoid alternating severe drought and flooding.",
                    "Remove heavily affected border weeds and consult your nearest KVK for approved Trichoderma/bio-control or safe management.",
                ],
                "solution_hi": [
                    "तुरंत अतिरिक्त यूरिया (नाइट्रोजन) देना बंद करें — ज्यादा यूरिया से पत्तियाँ नरम होकर रोग तेजी से फैलता है।",
                    "खेत में हल्का समान पानी (2–5 सेमी) बनाए रखें; खेत को बार-बार सूखने और भरने न दें।",
                    "मेड़ों की खरपतवार साफ करें और प्रमाणित जैविक उपचार (जैसे स्यूडोमोनास / ट्राइकोडर्मा) या सुरक्षित सलाह के लिए नजदीकी कृषि विज्ञान केंद्र (KVK) से संपर्क करें।",
                ],
            },
            {
                "name": "Rice Brown Spot",
                "name_hi": "धान का भूरा धब्बा रोग (Brown Spot)",
                "type": "Fungal (Bipolaris oryzae)",
                "severity": "Moderate",
                "visual_signs": "Small oval or circular dark-brown spots scattered across leaves, often with a yellow halo.",
                "visual_signs_hi": "पत्तियों पर छोटे गोल या अंडाकार गहरे भूरे धब्बे, जिनके चारों ओर हल्का पीला घेरा दिखता है।",
                "look_alike": "Frequently appears together with potassium or zinc deficiency in weak soils.",
                "look_alike_hi": "कमजोर मिट्टी में यह अक्सर पोटाश या जिंक की कमी के साथ दिखाई देता है।",
                "preventive_steps": [
                    "Correct soil nutrition: apply balanced Potassium (Potash) and Zinc based on Soil Health Card advice.",
                    "Add well-rotted farmyard manure/compost to improve root strength in weak patches.",
                    "Use clean certified seed and remove infected straw/stubble after harvest.",
                ],
                "solution_hi": [
                    "मिट्टी जांच के अनुसार पोटाश (Potassium) और जिंक की कमी पूरी करें — यह रोग कमजोर मिट्टी में ज्यादा आता है।",
                    "खेत में सड़ी हुई गोबर खाद या कम्पोस्ट का उपयोग बढ़ाएं ताकि पौधे मजबूत बनें।",
                    "कटाई के बाद रोगग्रस्त पुआल/ठूंठ हटाएं और अगले सीजन में स्वस्थ प्रमाणित बीज बोएं।",
                ],
            },
            {
                "name": "Bacterial Leaf Blight & Tip Yellowing",
                "name_hi": "जीवाणु पत्ती झुलसा व पत्तियों का पीला पड़ना",
                "type": "Bacterial (Xanthomonas oryzae)",
                "severity": "High",
                "visual_signs": "Water-soaked yellow-orange stripes starting from leaf tips and margins, drying to pale straw color.",
                "visual_signs_hi": "पत्ती के सिरों और किनारों से पीली-नारंगी धारियाँ शुरू होकर पूरी पत्ती सूखने लगती है।",
                "look_alike": "Resembles drought or fertilizer burn, but blight borders appear wavy and water-soaked early in the morning.",
                "look_alike_hi": "सूखे या खाद से जलने जैसा दिख सकता है, पर जीवाणु झुलसा में सुबह किनारे लहरदार और पानी-भीगे दिखते हैं।",
                "preventive_steps": [
                    "Drain excess stagnant water temporarily from the field for 2–3 days if safe for crop stage.",
                    "Stop nitrogen top-dressing during active blight spread and apply recommended Potash to strengthen cell walls.",
                    "Avoid walking through wet diseased patches into healthy fields so bacteria do not spread.",
                ],
                "solution_hi": [
                    "यदि खेत में ज्यादा पानी भरा है तो 2–3 दिन के लिए अतिरिक्त पानी निकाल दें (हल्की नमी रखें)।",
                    "रोग फैलने के दौरान यूरिया न डालें; पौधों की मजबूती के लिए संतुलित पोटाश दें।",
                    "सुबह ओस या बारिश में रोग वाले हिस्से से स्वस्थ खेत में न जाएं ताकि जीवाणु न फैलें।",
                ],
            },
        ],
        "safe_practices": [
            "Check nursery beds closely before transplanting seedlings to the main field.",
            "Apply fertilizers based on Soil Health Card test results rather than heavy urea.",
            "Keep field bunds trimmed of grassy weeds that shelter pests and fungi.",
        ],
        "safe_practices_hi": [
            "रोपाई से पहले नर्सरी के पौधों की अच्छी तरह जांच करें।",
            "अंदाजे से यूरिया डालने की बजाय मृदा स्वास्थ्य कार्ड (Soil Health Card) के अनुसार खाद दें।",
            "खेत की मेड़ों से घास-खरपतवार साफ रखें।",
        ],
    },
    "Wheat": {
        "emoji": "🌿",
        "name_hi": "गेहूँ",
        "season": "Rabi (Winter)",
        "season_hi": "रबी (सर्दियाँ)",
        "overview": (
            "Wheat is a primary Rabi cereal crop. Cool mornings, fog, and dew encourage yellow and brown rusts."
        ),
        "overview_hi": (
            "गेहूँ रबी की प्रमुख फसल है। ठंडी सुबह, कोहरा और ओस में पीला रतुआ (Yellow Rust) और भूरा रतुआ तेजी से बढ़ता है।"
        ),
        "scouting_tip": "Walk the wheat plot in a 'W' pattern weekly from January to March, checking shaded edges first.",
        "scouting_tip_hi": "जनवरी से मार्च के बीच हर सप्ताह 'W' आकार में खेत की जांच करें, खासकर छाया वाले किनारों पर।",
        "common_leaf_issues": [
            {
                "name": "Wheat Yellow Rust (Stripe Rust)",
                "name_hi": "गेहूँ का पीला रतुआ (Yellow Rust)",
                "type": "Fungal (Puccinia striiformis)",
                "severity": "High",
                "visual_signs": "Bright yellow-orange powdery pustules arranged in parallel stripes along leaf veins.",
                "visual_signs_hi": "पत्तियों की नसों के साथ सीधी पीली-नारंगी पाउडर जैसी धारियाँ बनती हैं जो हाथ में लग जाती हैं।",
                "look_alike": "Nitrogen deficiency turns whole leaves pale yellow uniformly without powdery stripes.",
                "look_alike_hi": "नाइट्रोजन की कमी से पूरी पत्ती एक समान हल्की पीली पड़ती है, इसमें पीली पाउडर वाली धारियाँ नहीं होतीं।",
                "preventive_steps": [
                    "Inspect shaded field edges near trees first; isolate or mark affected patches immediately.",
                    "Avoid over-irrigation during cold foggy spells and avoid extra nitrogen.",
                    "Report yellow rust patches promptly to your local KVK for region-approved control.",
                ],
                "solution_hi": [
                    "पेड़ों की छाया या किनारों पर पीला पाउडर दिखते ही उन हिस्सों को चिह्नित करें और अलग निगरानी करें।",
                    "कोहरे और अधिक ठंड के समय अतिरिक्त सिंचाई और अतिरिक्त यूरिया न दें।",
                    "तुरंत नजदीकी कृषि विज्ञान केंद्र (KVK) या कृषि अधिकारी से क्षेत्र-अनुमोदित सुरक्षित उपचार की सलाह लें।",
                ],
            },
            {
                "name": "Wheat Brown Rust (Leaf Rust)",
                "name_hi": "गेहूँ का भूरा रतुआ (Brown Rust)",
                "type": "Fungal (Puccinia triticina)",
                "severity": "Moderate to High",
                "visual_signs": "Scattered round to oval orange-brown powdery spots mainly on the upper leaf blade.",
                "visual_signs_hi": "पत्ती की ऊपरी सतह पर बिखरे हुए गोल नारंगी-भूरे पाउडर जैसे दाने।",
                "look_alike": "Leaf blight creates dry brown dead patches without loose orange dust.",
                "look_alike_hi": "पत्ती झुलसा में सूखे भूरे धब्बे बनते हैं, जबकि भूरे रतुआ में नारंगी पाउडर जैसा चूर्ण होता है।",
                "preventive_steps": [
                    "Avoid late sowing and excessive nitrogen top-dressing.",
                    "Brush clothes and tools after checking an infected plot before entering clean plots.",
                    "Sow rust-resistant varieties next Rabi season.",
                ],
                "solution_hi": [
                    "अतिरिक्त नाइट्रोजन/यूरिया से बचें और समय पर संतुलित सिंचाई करें।",
                    "प्रभावित खेत से स्वस्थ खेत में जाने से पहले कपड़े व औजार साफ करें।",
                    "अगली बुवाई में रतुआ-रोधी प्रमाणित किस्में चुनें।",
                ],
            },
        ],
        "safe_practices": [
            "Schedule irrigation at crown root initiation, tillering, and flowering.",
            "Avoid excess irrigation during foggy winter weeks.",
            "Use Soil Health Card guidance for balanced NPK nutrition.",
        ],
        "safe_practices_hi": [
            "सिंचाई सही अवस्थाओं (CRI, कल्ले निकलने और फूल आने) पर करें।",
            "कोहरे के दिनों में ज्यादा पानी देने से बचें।",
            "संतुलित एनपीके (NPK) खाद का प्रयोग करें।",
        ],
    },
    "Corn": {
        "emoji": "🌽",
        "name_hi": "मक्का",
        "season": "Kharif / Spring Maize",
        "season_hi": "खरीफ / बसंत मक्का",
        "overview": "Corn (Maize) grows rapidly in warm weather; lower leaves can develop fungal rust and gray leaf spot in high humidity.",
        "overview_hi": "मक्का गर्म मौसम में तेजी से बढ़ता है; अधिक नमी में निचली पत्तियों पर रतुआ व भूरे धब्बे आ सकते हैं।",
        "scouting_tip": "Inspect lower and middle leaves near tasseling for rectangular lesions or brown dust spots.",
        "scouting_tip_hi": "भुट्टे/मंजरी आने के समय निचली और बीच की पत्तियों पर आयताकार धब्बों की जांच करें।",
        "common_leaf_issues": [
            {
                "name": "Corn Common Rust",
                "name_hi": "मक्का का सामान्य रतुआ (Common Rust)",
                "type": "Fungal (Puccinia sorghi)",
                "severity": "Moderate",
                "visual_signs": "Small cinnamon-brown powdery pustules scattered on both leaf surfaces.",
                "visual_signs_hi": "पत्ती की दोनों सतहों पर छोटे भूरे-दालचीनी रंग के उभरे पाउडर वाले दाने।",
                "look_alike": "Insect specks do not release brown rust powder when rubbed.",
                "look_alike_hi": "कीट के निशानों को रगड़ने पर भूरा रतुआ पाउडर नहीं निकलता।",
                "preventive_steps": [
                    "Ensure proper plant spacing so sunlight and wind dry morning dew quickly.",
                    "Avoid waterlogging in low field pockets.",
                    "Choose locally adapted rust-tolerant maize hybrids next season.",
                ],
                "solution_hi": [
                    "खेत में जल निकासी साफ रखें ताकि पानी जमा न हो और हवा का प्रवाह बना रहे।",
                    "अधिक नाइट्रोजन से बचें और संतुलित पोटाश दें।",
                    "अगली बुवाई के लिए रतुआ-सहिष्णु मक्का संकर किस्में चुनें।",
                ],
            },
            {
                "name": "Corn Gray Leaf Spot",
                "name_hi": "मक्का का भूरा आयताकार धब्बा (Gray Leaf Spot)",
                "type": "Fungal (Cercospora zeae-maydis)",
                "severity": "High",
                "visual_signs": "Long narrow rectangular gray-to-tan lesions cleanly bounded by parallel leaf veins.",
                "visual_signs_hi": "पत्तियों की नसों के बीच लंबे आयताकार भूरे-स्लेटी धब्बे।",
                "look_alike": "Nitrogen deficiency forms a V-shaped yellowing from the leaf tip instead of rectangular blocks.",
                "look_alike_hi": "नाइट्रोजन की कमी में पत्ती के सिरे से V आकार का पीलापन होता है, आयताकार धब्बे नहीं।",
                "preventive_steps": [
                    "Rotate corn with soybean, pulses, or wheat to break fungal residue carryover.",
                    "Plough under or remove heavily infected stalks after harvest.",
                    "Consult local KVK if lesions spread above the ear leaf.",
                ],
                "solution_hi": [
                    "फसल चक्र अपनाएं (मक्का के बाद सोयाबीन या दलहन बोएं)।",
                    "कटाई के बाद संक्रमित अवशेषों को नष्ट या गहरी जुताई कर मिट्टी में मिलाएं।",
                    "यदि धब्बे भुट्टे वाली पत्ती से ऊपर जाएं तो तुरंत KVK से सलाह लें।",
                ],
            },
        ],
        "safe_practices": [
            "Keep field drainage clear during heavy monsoon rains.",
            "Remove volunteer maize plants between seasons.",
            "Scout regularly for Fall Armyworm whorl damage.",
        ],
        "safe_practices_hi": [
            "भारी बारिश में खेत से पानी निकालने की नालियाँ खुली रखें।",
            "सही पौध दूरी बनाए रखें और समय पर निराई-गुड़ाई करें।",
            "पत्तियों में इल्ली (Fall Armyworm) के लक्षण भी साथ में जांचते रहें।",
        ],
    },
    "Potato": {
        "emoji": "🥔",
        "name_hi": "आलू",
        "season": "Rabi / Cool Season",
        "season_hi": "रबी / ठंडा मौसम",
        "overview": "Potato leaves are highly sensitive to Early and Late Blight during cool, misty, or cloudy weather.",
        "overview_hi": "आलू की पत्तियाँ ठंडे, धुंध और बादल वाले मौसम में अगेती और पछेती झुलसा रोग के प्रति बहुत संवेदनशील होती हैं।",
        "scouting_tip": "Inspect undersides of lower leaves early morning for white fuzzy growth or concentric brown rings.",
        "scouting_tip_hi": "सुबह-सुबह निचली पत्तियों के नीचे सफेद फफूंद या गोल छल्लेदार धब्बों की जांच करें।",
        "common_leaf_issues": [
            {
                "name": "Potato Early Blight",
                "name_hi": "आलू का अगेती झुलसा (Early Blight)",
                "type": "Fungal (Alternaria solani)",
                "severity": "Moderate",
                "visual_signs": "Dark brown circular spots with concentric bull's-eye rings on older lower leaves.",
                "visual_signs_hi": "पुरानी निचली पत्तियों पर गहरे भूरे गोल धब्बे जिनके अंदर गोल छल्ले (rings) दिखते हैं।",
                "look_alike": "Potassium deficiency scorches leaf edges without bull's-eye rings.",
                "look_alike_hi": "पोटाश की कमी से पत्ती के किनारे झुलसते हैं, गोल छल्लेदार धब्बे नहीं बनते।",
                "preventive_steps": [
                    "Avoid evening sprinkler/overhead watering so leaves dry before nightfall.",
                    "Support plant vigor with balanced potassium and organic compost.",
                    "Rotate potatoes with cereals for 2–3 years.",
                ],
                "solution_hi": [
                    "शाम के समय ऊपर से सिंचाई न करें ताकि रात में पत्तियाँ गीली न रहें।",
                    "संतुलित पोटाश और खाद से पौधों की ताकत बढ़ाएं।",
                    "प्रभावित निचली सूखी पत्तियों को हटाकर खेत से दूर नष्ट करें।",
                ],
            },
            {
                "name": "Potato Late Blight",
                "name_hi": "आलू का पछेती झुलसा (Late Blight)",
                "type": "Oomycete (Phytophthora infestans)",
                "severity": "Very High",
                "visual_signs": "Irregular water-soaked dark blotches with pale halos and white fuzzy mold underneath.",
                "visual_signs_hi": "पत्तियों पर काले पानी-भीगे धब्बे और सुबह पत्ती के नीचे सफेद रुई जैसी फफूंद।",
                "look_alike": "Frost damage blackens exposed tips evenly without white underside mold.",
                "look_alike_hi": "पाले से केवल ऊपरी सिरे काले पड़ते हैं, पत्ती के नीचे सफेद रुई जैसी फफूंद नहीं होती।",
                "preventive_steps": [
                    "Hill soil properly around stems (earthing up) to protect tubers from spores.",
                    "Pause overhead irrigation during cloudy misty days.",
                    "Contact your local KVK urgently at the very first spot of Late Blight.",
                ],
                "solution_hi": [
                    "पौधों की जड़ों पर अच्छी मिट्टी चढ़ाएं (Earthing up) ताकि कंद सुरक्षित रहें।",
                    "बादल व कोहरे के दिनों में सिंचाई रोक दें और खेत में नमी कम रखें।",
                    "यह रोग बहुत तेजी से पूरी फसल खराब करता है — पहला लक्षण दिखते ही तुरंत KVK से सलाह लें।",
                ],
            },
        ],
        "safe_practices": [
            "Plant only certified disease-free seed tubers.",
            "Ensure ridge-and-furrow drainage so water never stands around stems.",
            "Clean tools after working in a blighted patch.",
        ],
        "safe_practices_hi": [
            "हमेशा प्रमाणित और रोग-मुक्त बीज कंद ही लगाएं।",
            "मेड़ों के बीच जल निकासी साफ रखें।",
            "खेत में काम करने के बाद औजार साफ करें।",
        ],
    },
    "Cotton": {
        "emoji": "☁️",
        "name_hi": "कपास",
        "season": "Kharif",
        "season_hi": "खरीफ",
        "overview": "Cotton thrives in warm weather; early leaf monitoring catches sucking pests, bacterial blight, and fungal leaf spots.",
        "overview_hi": "कपास गर्म मौसम की फसल है; शुरुआती पत्तियों की जांच से सफेद मक्खी, जीवाणु अंगमारी और पत्ती धब्बा रोग समय पर पकड़े जाते हैं।",
        "scouting_tip": "Turn over top and middle leaves on 15–20 plants weekly to spot whiteflies, jassids, or angular spots.",
        "scouting_tip_hi": "हर सप्ताह 15–20 पौधों की पत्तियों को पलटकर सफेद मक्खी, हरा तेला या कोणीय धब्बे देखें।",
        "common_leaf_issues": [
            {
                "name": "Bacterial Blight (Angular Leaf Spot)",
                "name_hi": "कपास का कोणीय पत्ती धब्बा (Bacterial Blight)",
                "type": "Bacterial",
                "severity": "High",
                "visual_signs": "Water-soaked angular spots bounded by leaf veins turning dark brown to black.",
                "visual_signs_hi": "नसों से घिरे पानी-भीगे कोणीय धब्बे जो बाद में गहरे भूरे-काले हो जाते हैं।",
                "look_alike": "Alternaria spots are circular with concentric rings rather than sharp vein-bound angles.",
                "look_alike_hi": "अल्टरनेरिया धब्बे गोल व छल्लेदार होते हैं, जबकि जीवाणु अंगमारी नसों से घिरे कोणीय धब्बे बनाती है।",
                "preventive_steps": [
                    "Use certified acid-delinted disease-free seed.",
                    "Remove and destroy infected crop residues after harvest.",
                    "Avoid overhead irrigation during humid evenings.",
                ],
                "solution_hi": [
                    "प्रभावित पत्तियों व अवशेषों को इकट्ठा कर नष्ट करें।",
                    "शाम के समय नमी बढ़ाने वाली सिंचाई से बचें और संतुलित खाद दें।",
                    "अनुमोदित सुरक्षित प्रबंधन के लिए नजदीकी KVK से सलाह लें।",
                ],
            },
            {
                "name": "Cotton Leaf Curl & Sucking Pest Stress",
                "name_hi": "कपास का पत्ता मरोड़ व रसचूसक कीट तनाव",
                "type": "Viral / Whitefly Vector",
                "severity": "High",
                "visual_signs": "Upward or downward leaf curling, thickened veins, or yellowing margins.",
                "visual_signs_hi": "पत्तियों का ऊपर या नीचे मुड़ना, नसों का मोटा होना और किनारों का पीला पड़ना।",
                "look_alike": "Herbicide drift or jassid burn can also curl leaves; inspect undersides for whiteflies.",
                "look_alike_hi": "खरपतवारनाशी के असर या हरा तेला से भी पत्ती मुड़ सकती है; पत्ती के नीचे सफेद मक्खी अवश्य देखें।",
                "preventive_steps": [
                    "Install yellow sticky traps (6–8 per acre) to monitor and reduce whiteflies early.",
                    "Keep field bunds free of weed hosts that shelter whiteflies.",
                    "Preserve beneficial predators like ladybird beetles.",
                ],
                "solution_hi": [
                    "सफेद मक्खी की निगरानी व रोकथाम के लिए खेत में पीले चिपचिपे जाल (Yellow Sticky Traps) लगाएं।",
                    "मेड़ों से खरपतवार हटाएं और मित्र कीटों (जैसे लेडीबर्ड बीटल) को बचाएं।",
                    "प्रभावित पौधों की शुरुआती जांच कर KVK के अनुसार सुरक्षित नीम-आधारित IPM अपनाएं।",
                ],
            },
        ],
        "safe_practices": [
            "Ensure proper field drainage so rainwater does not stagnate.",
            "Avoid excessive nitrogen fertilizer that attracts sucking pests.",
            "Preserve beneficial insects like ladybird beetles and lacewings.",
        ],
        "safe_practices_hi": [
            "खेत में बारिश का पानी न रुकने दें।",
            "अधिक यूरिया डालने से बचें क्योंकि इससे रसचूसक कीट बढ़ते हैं।",
            "मित्र कीटों का संरक्षण करें।",
        ],
    },
    "Soybean": {
        "emoji": "🫛",
        "name_hi": "सोयाबीन",
        "season": "Kharif (Monsoon)",
        "season_hi": "खरीफ (मानसून)",
        "overview": "Soybean is sensitive to monsoon waterlogging, Soybean Rust, and Yellow Mosaic Virus spread by whiteflies.",
        "overview_hi": "सोयाबीन मानसून में जलभराव, गेरुआ रोग (Rust) और सफेद मक्खी से फैलने वाले पीला मोज़ेक वायरस के प्रति संवेदनशील है।",
        "scouting_tip": "Inspect lower leaf undersides for rust pustules and watch young top leaves for bright yellow mosaic patches.",
        "scouting_tip_hi": "निचली पत्तियों के पीछे भूरे दाने और ऊपरी नई पत्तियों पर पीले-हरे चित्तीदार धब्बे देखें।",
        "common_leaf_issues": [
            {
                "name": "Soybean Rust",
                "name_hi": "सोयाबीन का गेरुआ रोग (Rust)",
                "type": "Fungal (Phakopsora pachyrhizi)",
                "severity": "High",
                "visual_signs": "Tiny tan to reddish-brown raised pustules on lower leaf undersides.",
                "visual_signs_hi": "निचली पत्तियों की उल्टी सतह पर छोटे लाल-भूरे उभरे दाने।",
                "look_alike": "Bacterial pustule shows pale halos on upper leaf surfaces.",
                "look_alike_hi": "जीवाणु दाने में पत्ती की ऊपरी सतह पर हल्का पीला घेरा दिखता है, जबकि रतुआ में नीचे उभरे दाने होते हैं।",
                "preventive_steps": [
                    "Use raised beds / broad-bed furrows to avoid monsoon waterlogging.",
                    "Ensure proper plant spacing so air reaches lower leaves.",
                    "Consult local KVK early during prolonged cloudy, humid weeks.",
                ],
                "solution_hi": [
                    "खेत में जल निकासी सुधारें ताकि पत्तियों के आसपास अधिक नमी न रहे।",
                    "घनी बुवाई न करें; हवा और धूप निचली पत्तियों तक पहुंचने दें।",
                    "रोग बढ़ने से पहले नजदीकी KVK से अनुमोदित सुरक्षित सलाह लें।",
                ],
            },
            {
                "name": "Yellow Mosaic Virus (YMV)",
                "name_hi": "पीला मोज़ेक वायरस (YMV)",
                "type": "Viral (Whitefly-transmitted)",
                "severity": "High",
                "visual_signs": "Bright yellow mottled patches alternating with green tissue on young leaves.",
                "visual_signs_hi": "नई पत्तियों पर चमकदार पीले और हरे चित्तीदार धब्बे।",
                "look_alike": "Iron chlorosis turns whole leaves pale yellow uniformly rather than mottled patches.",
                "look_alike_hi": "लौह तत्व की कमी से पूरी पत्ती एक समान पीली पड़ती है, पीले-हरे चित्तीदार धब्बे नहीं बनते।",
                "preventive_steps": [
                    "Carefully uproot and bury early infected plants away from the field to stop spread.",
                    "Use yellow sticky traps to monitor whiteflies early.",
                    "Sow YMV-tolerant varieties on recommended regional dates.",
                ],
                "solution_hi": [
                    "शुरुआत में संक्रमित 1–2 पौधों को सावधानी से उखाड़कर खेत से बाहर मिट्टी में दबा दें।",
                    "सफेद मक्खी रोकने के लिए पीले चिपचिपे जाल (Yellow Sticky Traps) लगाएं।",
                    "अगली बार पीला मोज़ेक सहिष्णु किस्मों की समय पर बुवाई करें।",
                ],
            },
        ],
        "safe_practices": [
            "Use raised beds in heavy clay soils to prevent waterlogging.",
            "Keep fields weed-free during the first 30–45 days after sowing.",
            "Consult local KVK advisories if yellowing spreads rapidly.",
        ],
        "safe_practices_hi": [
            "भारी मिट्टी में मेड़-नाली पद्धति से बुवाई करें ताकि पानी न भरे।",
            "बुवाई के पहले 30–45 दिन खेत को खरपतवार मुक्त रखें।",
            "तेजी से पीलापन फैलने पर तुरंत KVK की सलाह लें।",
        ],
    },
}


LABEL_EXPLANATIONS: Dict[str, dict] = {
    "Rice___Leaf_Blast": {
        "display_name": "Rice — Leaf Blast (Suspected)",
        "display_name_hi": "धान — झुलसा रोग (Leaf Blast की संभावना)",
        "summary": "The image visually matches **Rice Leaf Blast** (diamond/spindle-shaped lesions with gray centers and dark brown borders).",
        "summary_hi": "यह पत्ती **धान के झुलसा रोग (Leaf Blast)** से मिलती है, जिसमें आँख/हीरे के आकार के भूरे किनारे व बीच में सलेटी धब्बे बनते हैं।",
        "immediate_steps": [
            "Stop urea / nitrogen top-dressing immediately — extra nitrogen makes blast spread rapidly.",
            "Keep shallow, uniform water (2–5 cm) in the paddy; avoid drying and re-flooding cycles.",
            "Check neighboring plants across 15–20 hills to see if spindle lesions are spreading.",
        ],
        "immediate_steps_hi": [
            "तुरंत अतिरिक्त यूरिया (नाइट्रोजन) डालना बंद करें — ज्यादा यूरिया से झुलसा रोग तेजी से बढ़ता है।",
            "खेत में हल्का समान पानी (2–5 सेमी) बनाए रखें; खेत को बार-बार सूखने न दें।",
            "आसपास के 15–20 पौधों की जांच करें कि ऐसे ही धब्बे कितनी तेजी से फैल रहे हैं।",
        ],
        "safe_care": [
            "Apply balanced Potassium (Potash) if soil is deficient to strengthen leaf tissue.",
            "Keep field bunds clear of grassy host weeds and improve airflow.",
            "Contact your nearest Krishi Vigyan Kendra (KVK) for approved bio-control (e.g., Pseudomonas/Trichoderma) or safe region-specific treatment.",
        ],
        "safe_care_hi": [
            "मृदा जांच के अनुसार संतुलित पोटाश (Potash) देने से पत्तियाँ मजबूत होती हैं।",
            "मेड़ों से घास-खरपतवार हटाएं और अधिक घनी रोपाई न रखें।",
            "नजदीकी कृषि विज्ञान केंद्र (KVK) से प्रमाणित जैविक (ट्राइकोडर्मा/स्यूडोमोनास) या सुरक्षित उपचार की सलाह लें।",
        ],
    },
    "Rice___Brown_Spot": {
        "display_name": "Rice — Brown Spot (Suspected)",
        "display_name_hi": "धान — भूरा धब्बा रोग (Brown Spot की संभावना)",
        "summary": "The image visually matches **Rice Brown Spot** (oval dark-brown spots often linked with humid weather and low soil potassium/zinc).",
        "summary_hi": "यह पत्ती **धान के भूरे धब्बे (Brown Spot)** से मिलती है, जो अक्सर नमी व मिट्टी में पोटाश/जिंक की कमी होने पर दिखता है।",
        "immediate_steps": [
            "Inspect lower and middle leaves across weak or poorly drained field patches.",
            "Check Soil Health Card recommendations for Potassium and Zinc deficiency.",
            "Avoid water stress — maintain steady moisture without deep stagnation.",
        ],
        "immediate_steps_hi": [
            "खेत के कमजोर या कम उपजाऊ हिस्सों में निचली और बीच की पत्तियों की जांच करें।",
            "मिट्टी में पोटाश और जिंक की कमी की जांच करें।",
            "खेत में नमी का संतुलन बनाए रखें — पौधों को सूखे का तनाव न होने दें।",
        ],
        "safe_care": [
            "Incorporate organic compost / farmyard manure and balanced Potash nutrition.",
            "Remove infected straw and stubble after harvest instead of leaving it in the field.",
            "Consult your local KVK for certified seed treatment and bio-fungicide options next season.",
        ],
        "safe_care_hi": [
            "सड़ी हुई गोबर खाद/कम्पोस्ट और संतुलित पोटाश-जिंक से फसल को मजबूत बनाएं।",
            "कटाई के बाद रोगग्रस्त पुआल और ठूंठ खेत से हटाएं।",
            "अगली फसल के लिए KVK से प्रमाणित बीज व बीजोपचार की सलाह लें।",
        ],
    },
    "Rice___Healthy": {
        "display_name": "Rice — Appears Healthy",
        "display_name_hi": "धान — पत्ती स्वस्थ दिखाई देती है",
        "summary": "No prominent Leaf Blast or Brown Spot lesions were strongly detected in this rice leaf photo.",
        "summary_hi": "इस धान की पत्ती में झुलसा या भूरे धब्बे के गंभीर लक्षण नहीं दिख रहे हैं।",
        "immediate_steps": [
            "Continue weekly scouting across 15–20 hills in a diagonal pattern.",
            "Keep split nitrogen doses moderate rather than heavy single applications.",
        ],
        "immediate_steps_hi": [
            "हर सप्ताह खेत के अलग-अलग कोनों में 15–20 पौधों की नियमित जांच जारी रखें।",
            "यूरिया एक साथ ज्यादा न डालकर संतुलित मात्रा में दें।",
        ],
        "safe_care": [
            "Maintain clean bunds and proper shallow water depth (2–5 cm).",
            "Follow Soil Health Card guidance for balanced NPK and micronutrients.",
        ],
        "safe_care_hi": [
            "मेड़ों को साफ रखें और हल्का पानी (2–5 सेमी) बनाए रखें।",
            "संतुलित उर्वरक और समय पर सिंचाई अपनाएं।",
        ],
    },
    "Wheat___Brown_Rust": {
        "display_name": "Wheat — Brown Rust (Suspected)",
        "display_name_hi": "गेहूँ — भूरा रतुआ (Brown Rust की संभावना)",
        "summary": "Visually resembles **Wheat Brown Rust**, showing scattered orange-brown powdery pustules on upper leaf surfaces.",
        "summary_hi": "यह पत्ती **गेहूँ के भूरे रतुआ** से मिलती है, जिसमें ऊपरी सतह पर नारंगी-भूरे पाउडर जैसे दाने दिखते हैं।",
        "immediate_steps": [
            "Check nearby wheat rows to estimate spread across the plot.",
            "Do not walk from affected patches straight into healthy plots without brushing clothes/tools.",
            "Avoid extra nitrogen top-dressing while rust is active.",
        ],
        "immediate_steps_hi": [
            "आसपास की गेहूँ की कतारों में देखें कि भूरे दाने कितनी दूर तक फैले हैं।",
            "प्रभावित हिस्से से सीधे स्वस्थ खेत में न जाएं ताकि फफूंद के बीजाणु न फैलें।",
            "अतिरिक्त यूरिया न डालें।",
        ],
        "safe_care": [
            "Consult your local KVK/agriculture officer for region-approved management.",
            "Plan rust-resistant wheat varieties for next Rabi sowing.",
        ],
        "safe_care_hi": [
            "नजदीकी कृषि विज्ञान केंद्र (KVK) से क्षेत्र-अनुमोदित सुरक्षित उपाय पूछें।",
            "अगले रबी सीजन में रतुआ-रोधी किस्मों की बुवाई करें।",
        ],
    },
    "Wheat___Yellow_Rust": {
        "display_name": "Wheat — Yellow / Stripe Rust (Suspected)",
        "display_name_hi": "गेहूँ — पीला रतुआ (Yellow Rust की संभावना)",
        "summary": "Visually resembles **Wheat Yellow Rust**, forming yellow-orange powdery stripes along leaf veins.",
        "summary_hi": "यह पत्ती **गेहूँ के पीले रतुआ** से मिलती है, जिसमें नसों के साथ पीली पाउडर वाली धारियाँ बनती हैं।",
        "immediate_steps": [
            "Check shaded edges near trees or bunds where yellow rust starts first.",
            "Pause excess irrigation during cold, foggy mornings.",
            "Notify your local KVK or agriculture extension officer promptly if stripes are spreading.",
        ],
        "immediate_steps_hi": [
            "पेड़ों की छाया या खेत के किनारों पर तुरंत जांच करें जहाँ यह रोग सबसे पहले शुरू होता है।",
            "कोहरे और ठंड में अतिरिक्त सिंचाई रोक दें।",
            "धारियाँ बढ़ने पर तुरंत नजदीकी KVK या कृषि अधिकारी को सूचित करें।",
        ],
        "safe_care": [
            "Avoid heavy nitrogen doses and diversify resistant varieties across plots.",
        ],
        "safe_care_hi": [
            "अधिक नाइट्रोजन से बचें और अगले साल रतुआ-रोधी किस्में लगाएं।",
        ],
    },
    "Wheat___Healthy": {
        "display_name": "Wheat — Appears Healthy",
        "display_name_hi": "गेहूँ — पत्ती स्वस्थ दिखाई देती है",
        "summary": "The wheat leaf appears largely free of rust pustules or severe striping.",
        "summary_hi": "गेहूँ की यह पत्ती रतुआ और गंभीर धब्बों से मुक्त दिखाई देती है।",
        "immediate_steps": ["Continue weekly scouting during cool, dewy mornings."],
        "immediate_steps_hi": ["ठंडी सुबहों में साप्ताहिक निरीक्षण जारी रखें।"],
        "safe_care": ["Follow timely irrigation and balanced Soil Health Card fertilization."],
        "safe_care_hi": ["सही समय पर सिंचाई और संतुलित खाद प्रबंधन अपनाएं।"],
    },
    "Corn___Common_Rust": {
        "display_name": "Corn — Common Rust (Suspected)",
        "display_name_hi": "मक्का — सामान्य रतुआ (Common Rust)",
        "summary": "Visually resembles **Corn Common Rust** (cinnamon-brown powdery pustules on leaf blades).",
        "summary_hi": "यह पत्ती **मक्का के रतुआ रोग** से मिलती है, जिसमें भूरे-दालचीनी रंग के पाउडर वाले दाने बनते हैं।",
        "immediate_steps": [
            "Inspect lower and middle leaves across several rows.",
            "Ensure field drainage is clear and avoid extra nitrogen.",
        ],
        "immediate_steps_hi": [
            "निचली और बीच की पत्तियों की जांच करें और खेत में जल निकासी साफ रखें।",
            "अतिरिक्त यूरिया न डालें।",
        ],
        "safe_care": ["Consult local KVK if pustules spread rapidly on young plants."],
        "safe_care_hi": ["यदि छोटे पौधों पर दाने तेजी से बढ़ें तो KVK से सलाह लें।"],
    },
    "Corn___Gray_Leaf_Spot": {
        "display_name": "Corn — Gray Leaf Spot (Suspected)",
        "display_name_hi": "मक्का — भूरा आयताकार धब्बा (Gray Leaf Spot)",
        "summary": "Visually resembles **Corn Gray Leaf Spot** (narrow rectangular gray-tan lesions between veins).",
        "summary_hi": "यह पत्ती **मक्का के ग्रे लीफ स्पॉट** से मिलती है, जिसमें नसों के बीच आयताकार भूरे धब्बे होते हैं।",
        "immediate_steps": ["Check lower canopy progress and keep drainage channels open."],
        "immediate_steps_hi": ["निचली पत्तियों से ऊपर फैलाव की जांच करें और जल निकासी सुधारें।"],
        "safe_care": ["Rotate maize with pulses/soybean next season and manage crop residue."],
        "safe_care_hi": ["अगले सीजन में फसल चक्र अपनाएं और संक्रमित डंठल नष्ट करें।"],
    },
    "Corn___Healthy": {
        "display_name": "Corn — Appears Healthy",
        "display_name_hi": "मक्का — पत्ती स्वस्थ दिखाई देती है",
        "summary": "No strong rust or gray leaf spot pattern was detected.",
        "summary_hi": "मक्का की पत्ती पर रतुआ या गंभीर धब्बे नहीं दिख रहे हैं।",
        "immediate_steps": ["Continue weekly scouting for both leaf spots and Fall Armyworm."],
        "immediate_steps_hi": ["साप्ताहिक जांच और जल निकासी व्यवस्था बनाए रखें।"],
        "safe_care": ["Maintain balanced NPK nutrition and clean bunds."],
        "safe_care_hi": ["संतुलित खाद और मेड़ों की सफाई बनाए रखें।"],
    },
    "Potato___Early_Blight": {
        "display_name": "Potato — Early Blight (Suspected)",
        "display_name_hi": "आलू — अगेती झुलसा (Early Blight)",
        "summary": "Visually resembles **Potato Early Blight** (circular brown spots with concentric rings).",
        "summary_hi": "यह पत्ती **आलू के अगेती झुलसा** से मिलती है, जिसमें गोल छल्लेदार भूरे धब्बे दिखते हैं।",
        "immediate_steps": [
            "Avoid evening overhead irrigation so foliage dries before night.",
            "Remove heavily yellowed bottom leaves and destroy away from the plot.",
        ],
        "immediate_steps_hi": [
            "शाम को ऊपर से सिंचाई बंद करें ताकि रात में पत्तियाँ सूखी रहें।",
            "निचली सूखी रोगग्रस्त पत्तियों को हटाकर खेत से दूर नष्ट करें।",
        ],
        "safe_care": ["Support plant vigor with balanced Potassium and rotate crops next season."],
        "safe_care_hi": ["संतुलित पोटाश दें और नजदीकी KVK से सुरक्षित सलाह लें।"],
    },
    "Potato___Late_Blight": {
        "display_name": "Potato — Late Blight (Suspected)",
        "display_name_hi": "आलू — पछेती झुलसा (Late Blight)",
        "summary": "Visually resembles **Potato Late Blight**, a fast-spreading condition requiring urgent KVK verification.",
        "summary_hi": "यह पत्ती **आलू के पछेती झुलसा** से मिलती है, जो ठंडे-कोहरे में तेजी से फसल नुकसान करता है।",
        "immediate_steps": [
            "Check leaf undersides early morning for white fuzzy mold.",
            "Ensure soil is hilled around stems and stop irrigation during cloudy, misty weather.",
            "Contact your nearest KVK urgently for field confirmation.",
        ],
        "immediate_steps_hi": [
            "सुबह पत्ती के नीचे सफेद रुई जैसी फफूंद देखें और कोहरे में सिंचाई रोक दें।",
            "जड़ों पर मिट्टी चढ़ाएं (Earthing up) ताकि आलू के कंद सुरक्षित रहें।",
            "तुरंत नजदीकी कृषि विज्ञान केंद्र (KVK) से संपर्क करें।",
        ],
        "safe_care": ["Clean tools after touching blighted plants and never dump infected tubers near fields."],
        "safe_care_hi": ["प्रभावित पौधों को छूने के बाद औजार साफ करें।"],
    },
    "Potato___Healthy": {
        "display_name": "Potato — Appears Healthy",
        "display_name_hi": "आलू — पत्ती स्वस्थ दिखाई देती है",
        "summary": "No prominent Early Blight or Late Blight lesions detected.",
        "summary_hi": "आलू की पत्ती झुलसा रोग से मुक्त दिखाई देती है।",
        "immediate_steps": ["Continue morning checks during foggy or humid days."],
        "immediate_steps_hi": ["कोहरे और नमी वाले दिनों में सुबह नियमित निरीक्षण करते रहें।"],
        "safe_care": ["Maintain good ridge drainage and certified seed practices."],
        "safe_care_hi": ["मेड़ों में जल निकासी और स्वस्थ बीज का उपयोग जारी रखें।"],
    },
}


CUSTOM_RICE_SYMPTOMS = {
    "Diamond / spindle gray spots (Leaf Blast)": {
        "label_hi": "हीरे/आँख जैसे सलेटी धब्बे (झुलसा / Leaf Blast)",
        "issue_en": "Rice Leaf Blast (Fungal)",
        "issue_hi": "धान का झुलसा रोग (Leaf Blast)",
        "steps_en": [
            "Stop urea/nitrogen application immediately — extra nitrogen speeds up fungal lesion growth.",
            "Keep steady shallow water (2–5 cm); do not let the paddy dry and crack.",
            "Trim grassy weeds on field bunds and apply balanced Potash if deficient.",
            "Ask your local KVK for approved Trichoderma / Pseudomonas bio-control or safe management.",
        ],
        "steps_hi": [
            "तुरंत यूरिया (नाइट्रोजन) देना बंद करें — ज्यादा यूरिया से झुलसा रोग तेजी से फैलता है।",
            "खेत में 2–5 सेमी हल्का समान पानी बनाए रखें; खेत को सूखने न दें।",
            "मेड़ों की घास साफ करें और पोटाश की कमी पूरी करें।",
            "नजदीकी KVK से प्रमाणित जैविक (ट्राइकोडर्मा / स्यूडोमोनास) या सुरक्षित उपचार की सलाह लें।",
        ],
    },
    "Small oval dark-brown spots (Brown Spot)": {
        "label_hi": "छोटे अंडाकार गहरे भूरे धब्बे (Brown Spot)",
        "issue_en": "Rice Brown Spot (Nutrient + Fungal Stress)",
        "issue_hi": "धान का भूरा धब्बा रोग (पोषण कमी व फफूंद)",
        "steps_en": [
            "Check for Potassium and Zinc deficiency — Brown Spot thrives in nutrient-weak soils.",
            "Apply recommended Potash / Zinc sulfate and well-decomposed compost per Soil Health Card.",
            "Keep steady field moisture and clear infected straw after harvest.",
        ],
        "steps_hi": [
            "मिट्टी में पोटाश और जिंक की कमी की जांच कर उन्हें संतुलित मात्रा में दें।",
            "खेत में सड़ी गोबर खाद/कम्पोस्ट का प्रयोग बढ़ाएं और नमी बनाए रखें।",
            "कटाई के बाद रोगग्रस्त पुआल खेत से हटाएं और अगली बार स्वस्थ बीज बोएं।",
        ],
    },
    "Yellowing leaves & drying tips (Blight / Nitrogen / Zinc Stress)": {
        "label_hi": "पत्तियों का पीला पड़ना व सिरे सूखना (झुलसा / पोषण कमी)",
        "issue_en": "Bacterial Leaf Blight or Nutrient Deficiency",
        "issue_hi": "जीवाणु पत्ती झुलसा या जिंक/नाइट्रोजन की कमी",
        "steps_en": [
            "Check leaf edges: wavy yellow-orange drying stripes from tips indicate Bacterial Leaf Blight; uniform yellowing of older leaves indicates Nitrogen/Zinc stress.",
            "If Bacterial Blight: drain excess standing water for 2–3 days, stop urea, and apply Potash.",
            "If uniform yellowing with rusty lower spots (Khaira): check Zinc deficiency with your local KVK.",
        ],
        "steps_hi": [
            "पत्ती की जांच करें: किनारों से लहरदार पीली-नारंगी धारियाँ जीवाणु झुलसा हैं, जबकि एकसमान पीलापन जिंक/नाइट्रोजन की कमी हो सकता है।",
            "जीवाणु झुलसा होने पर 2–3 दिन अतिरिक्त पानी निकाल दें, यूरिया रोकें और पोटाश दें।",
            "खैरा रोग (जिंक की कमी) के लक्षण दिखने पर KVK की सलाह से जिंक की पूर्ति करें।",
        ],
    },
    "White / rotting patches near water line (Sheath Blight)": {
        "label_hi": "पानी के स्तर के पास सफेद/सड़न धब्बे (Sheath Blight)",
        "issue_en": "Rice Sheath Blight",
        "issue_hi": "धान का शीथ ब्लाइट (तना सड़न रोग)",
        "steps_en": [
            "Drain excess standing water briefly to lower humidity around the lower stem.",
            "Avoid excessive nitrogen and remove floating debris/weeds between rice hills.",
            "Consult local KVK for approved Trichoderma or safe management options.",
        ],
        "steps_hi": [
            "पौधे के निचले हिस्से में नमी कम करने के लिए कुछ दिन अतिरिक्त पानी निकाल दें।",
            "अधिक यूरिया से बचें और पौधों के बीच तैरती खरपतवार साफ करें।",
            "सुरक्षित जैविक नियंत्रण (ट्राइकोडर्मा) के लिए KVK से सलाह लें।",
        ],
    },
    "Folded or chewed leaves (Leaf Folder / Pest Stress)": {
        "label_hi": "मुड़ी या कटी हुई पत्तियाँ (पत्ता लपेटक कीट)",
        "issue_en": "Rice Leaf Folder / Insect Pest Stress",
        "issue_hi": "धान का पत्ता लपेटक कीट (Leaf Folder)",
        "steps_en": [
            "Open 4–5 folded leaves to check for green caterpillars inside.",
            "Run a light rope gently across the crop canopy (with shallow water below) to dislodge larvae into water, or place bamboo bird perches (8–10/acre).",
            "Avoid unnecessary broad-spectrum sprays that kill helpful spiders and frogs; use neem-based IPM per KVK advice.",
        ],
        "steps_hi": [
            "मुड़ी हुई 4–5 पत्तियों को खोलकर देखें कि अंदर हरी इल्ली है या नहीं।",
            "खेत में हल्का पानी रखकर पौधों के ऊपर रस्सी फेरें (रस्सी विधि) या प्रति एकड़ 8–10 पक्षी बैठने के डंडे (Bird Perches) लगाएं।",
            "मित्र कीटों (मकड़ी, मेंढक) को बचाने के लिए अंधाधुंध छिड़काव न करें; KVK की सलाह से नीम-आधारित सुरक्षित IPM अपनाएं।",
        ],
    },
}


def format_label_for_display(raw_label: str, lang: str = "en") -> str:
    if raw_label in LABEL_EXPLANATIONS:
        key = "display_name_hi" if lang == "hi" else "display_name"
        return LABEL_EXPLANATIONS[raw_label].get(key, LABEL_EXPLANATIONS[raw_label]["display_name"])
    return raw_label.replace("___", " — ").replace("_", " ").strip()


def get_explanation_for_label(raw_label: str, selected_crop: str, lang: str = "en") -> dict:
    is_hi = lang == "hi"
    if raw_label in LABEL_EXPLANATIONS:
        item = LABEL_EXPLANATIONS[raw_label]
        return {
            "display_name": item["display_name_hi"] if is_hi else item["display_name"],
            "summary": item["summary_hi"] if is_hi else item["summary"],
            "immediate_steps": item["immediate_steps_hi"] if is_hi else item["immediate_steps"],
            "safe_care": item["safe_care_hi"] if is_hi else item["safe_care"],
        }

    readable = format_label_for_display(raw_label, lang=lang)
    if "Invalid" in raw_label:
        return {
            "display_name": "अस्पष्ट / पत्ती की फोटो साफ नहीं है" if is_hi else "Unclear / Not a Recognizable Leaf Image",
            "summary": (
                "मॉडल ने इस फोटो को **अस्पष्ट (Invalid)** माना है। धुंधली फोटो या पीछे बहुत ज्यादा भीड़ होने पर ऐसा होता है।"
                if is_hi else
                "The Vision Transformer classified this image as **Invalid / Unclear**. This happens when the photo is blurry or cluttered."
            ),
            "immediate_steps": (
                ["दिन के साफ उजाले में केवल एक पत्ती की नजदीकी फोटो लें।", "पत्ती के पीछे सादा कागज या साफ पृष्ठभूमि रखें।"]
                if is_hi else
                ["Retake a sharp close-up of a single leaf in bright natural daylight.", "Place plain paper or clean background behind the leaf."]
            ),
            "safe_care": (
                ["नीचे दिए गए 'कस्टम लक्षण समाधान' से अपनी समस्या चुनकर तुरंत सही उपाय देखें।"]
                if is_hi else
                ["Use the Custom Symptom-to-Solution Finder below to get tailored steps for your crop."]
            ),
        }

    return {
        "display_name": readable,
        "summary": (
            f"मॉडल का करीबी मिलान **{readable}** रहा, जबकि आपने **{selected_crop}** चुना है। छाया या कैमरा कोण से ऐसा हो सकता है।"
            if is_hi else
            f"The pretrained model's closest visual match was **{readable}**, whereas you selected **{selected_crop}**."
        ),
        "immediate_steps": (
            ["सुनिश्चित करें कि ऊपर सही फसल चुनी गई है और एक ही पत्ती की साफ फोटो अपलोड करें।"]
            if is_hi else
            ["Verify the selected crop above and upload a clear single-leaf daylight close-up."]
        ),
        "safe_care": (
            [f"नीचे '{selected_crop}' के कस्टम लक्षण समाधान और नजदीकी KVK की मदद लें।"]
            if is_hi else
            [f"Review the {selected_crop} Disease Atlas and consult your nearest KVK."]
        ),
    }


def get_custom_crop_solution(selected_crop: str, symptom_query: str, lang: str = "en") -> dict:
    """
    Match a farmer's custom symptom description or preset problem to an actionable solution.
    Works in both English and Hindi.
    """
    is_hi = lang == "hi"
    q = symptom_query.lower().strip()

    # Safety check for chemical dosage requests
    unsafe_words = ["dosage", "dose", "ml", "mix", "chemical", "spray", "pesticide", "fungicide", "दवा", "मात्रा", "स्प्रे", "मिलाएं"]
    if any(w in q for w in unsafe_words):
        return {
            "title": "सुरक्षित कृषि सुरक्षा नियम" if is_hi else "Safe Crop Protection Notice",
            "steps": (
                [
                    "फसल की अवस्था और जिले के अनुसार सही दवा व मात्रा अलग होती है, इसलिए FarmSense AI रासायनिक दवा मिलाने या सटीक मात्रा नहीं बताता।",
                    "तुरंत उपाय: अतिरिक्त यूरिया रोकें, खेत में जल निकासी सुधारें और 2–3 प्रभावित पत्तियाँ नजदीकी कृषि विज्ञान केंद्र (KVK) ले जाएं।",
                ]
                if is_hi else
                [
                    "Safe chemical selection and exact ml/liter dosages depend on district regulations and crop stage, so FarmSense AI never prescribes pesticide mixing recipes.",
                    "Immediate safe action: pause excess nitrogen, manage field drainage, and show 2–3 affected leaves to your nearest Krishi Vigyan Kendra (KVK).",
                ]
            ),
        }

    # Special rich Rice matcher
    if selected_crop == "Rice":
        if symptom_query in CUSTOM_RICE_SYMPTOMS:
            item = CUSTOM_RICE_SYMPTOMS[symptom_query]
            return {
                "title": item["issue_hi"] if is_hi else item["issue_en"],
                "steps": item["steps_hi"] if is_hi else item["steps_en"],
            }
        keyword_map = [
            (["blast", "diamond", "spindle", "झुलसा", "हीरे", "आँख"], "Diamond / spindle gray spots (Leaf Blast)"),
            (["brown", "oval", "भूरा", "धब्बे", "spot"], "Small oval dark-brown spots (Brown Spot)"),
            (["yellow", "tip", "पीला", "पीली", "खैरा", "blight", "dry", "सूख"], "Yellowing leaves & drying tips (Blight / Nitrogen / Zinc Stress)"),
            (["sheath", "water line", "सड़न", "rot", "white"], "White / rotting patches near water line (Sheath Blight)"),
            (["fold", "chew", "worm", "कीट", "इल्ली", "मुड़", "लपेट"], "Folded or chewed leaves (Leaf Folder / Pest Stress)"),
        ]
        for keys, preset_key in keyword_map:
            if any(k in q for k in keys):
                item = CUSTOM_RICE_SYMPTOMS[preset_key]
                return {
                    "title": item["issue_hi"] if is_hi else item["issue_en"],
                    "steps": item["steps_hi"] if is_hi else item["steps_en"],
                }

    # General crop guide matcher across all 6 crops
    guide = CROP_GUIDES.get(selected_crop, CROP_GUIDES["Rice"])
    for issue in guide["common_leaf_issues"]:
        tokens = [t.strip("()/,") for t in (issue["name"] + " " + issue.get("visual_signs", "")).lower().split() if len(t) > 3]
        if any(tok in q for tok in tokens) or any(w in q for w in ["पीला", "धब्बा", "रतुआ", "झुलसा", "मरोड़"]):
            steps = issue.get("solution_hi" if is_hi else "preventive_steps", issue["preventive_steps"])
            return {
                "title": issue["name_hi"] if is_hi else issue["name"],
                "steps": steps,
            }

    # Default actionable solution for the selected crop
    first_issue = guide["common_leaf_issues"][0]
    steps = first_issue.get("solution_hi" if is_hi else "preventive_steps", first_issue["preventive_steps"])
    extra = guide["safe_practices_hi"] if is_hi else guide["safe_practices"]
    return {
        "title": f"{guide['name_hi']} — प्रमुख समाधान" if is_hi else f"{selected_crop} — Recommended Action Plan",
        "steps": steps + extra[:2],
    }


def search_crop_diseases(query: str) -> List[dict]:
    q = query.strip().lower()
    results: List[dict] = []
    for crop_name, guide in CROP_GUIDES.items():
        for issue in guide["common_leaf_issues"]:
            haystack = " ".join([
                crop_name,
                guide.get("name_hi", ""),
                issue["name"],
                issue.get("name_hi", ""),
                issue.get("type", ""),
                issue["visual_signs"],
                issue.get("visual_signs_hi", ""),
                issue.get("look_alike", ""),
                " ".join(issue["preventive_steps"]),
            ]).lower()
            if not q or q in haystack:
                results.append({"crop": crop_name, "emoji": guide["emoji"], **issue})
    return results


def offline_chat_fallback(user_question: str, selected_crop: str, lang: str = "en") -> str:
    is_hi = lang == "hi"
    sol = get_custom_crop_solution(selected_crop, user_question, lang=lang)
    steps_md = "\n".join(f"- {s}" for s in sol["steps"])
    if is_hi:
        return (
            f"**{sol['title']} ({CROP_GUIDES[selected_crop]['name_hi']})**\n\n"
            f"**सही और सुरक्षित समाधान:**\n{steps_md}\n\n"
            "*स्रोत: ऑफलाइन कृषि ज्ञान कोष (नजदीकी KVK से पुष्टि अवश्य करें)*"
        )
    return (
        f"**{sol['title']} ({selected_crop})**\n\n"
        f"**Recommended Action & Safe Solution:**\n{steps_md}\n\n"
        "*Source: Offline Agricultural Knowledge Base (confirm treatment with your local KVK).*"
    )
