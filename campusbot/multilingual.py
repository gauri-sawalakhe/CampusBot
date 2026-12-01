"""UI labels and conservative English/Hindi/Marathi FAQ query expansion."""

import re


UI_TEXT = {
    "English": {
        "brand": "CampusBot", "tagline": "Your Campus. Your Answers. Anytime.",
        "language": "Language", "theme": "Appearance", "light": "☀️ Light",
        "dark": "🌙 Dark", "navigation": "Navigation", "page_chat": "💬 Chat",
        "page_categories": "📂 Categories", "page_analytics": "📊 Analytics",
        "page_admin": "⚙️ FAQ Admin", "page_about": "ℹ️ About",
        "page_help": "❓ Help", "new_chat": "＋ New Chat",
        "session_note": "Conversation data stays in this browser session.",
        "welcome": "Welcome to CampusBot 👋",
        "description": "Ask about campus life. Answers come only from the available college FAQ sources.",
        "suggestions": "Suggested questions", "category_cards": "Browse available categories",
        "no_dataset": "No FAQ dataset is connected yet. Upload a verified CSV in FAQ Admin to enable college answers.",
        "placeholder": "Ask about your college...", "thinking": "Searching verified FAQ sources...",
        "cleared": "Conversation cleared.", "copy": "Copy answer",
        "copy_success": "Copied", "copy_failed": "Could not copy this answer.",
        "source_label": "Source: {category} · {source}",
        "relevance": "Retrieval confidence (query-match score): {score}% ({label}) · matched terms: {terms}",
        "relevance_high": "strong", "relevance_moderate": "partial",
        "feedback_prompt": "Was this response helpful?",
        "helpful": "Helpful", "not_helpful": "Not helpful",
        "regenerate": "↻ Regenerate", "thanks_feedback": "Thanks for your feedback.",
        "greeting_reply": "Hello! I can help find information in the college FAQ sources available to this session.",
        "farewell_reply": "You're welcome. Come back whenever you need help with college FAQs.",
        "smalltalk_reply": "I'm CampusBot, a college FAQ assistant. I can search verified FAQ entries for you.",
        "out_of_scope_reply": "I can help with college information available in the FAQ sources, but not with that request.",
        "no_answer": "I couldn't find a sufficiently relevant answer in the available FAQ sources. Please check with the college office for verified information.",
        "categories_title": "Browse FAQ categories",
        "categories_intro": "Choose a category to see questions from the loaded FAQ data. Categories without entries won't show invented answers.",
        "category_empty": "No questions from this category are present in the available FAQ dataset.",
        "analytics_title": "Session analytics", "analytics_empty": "Ask a few FAQ questions to see session-level trends.",
        "feedback_total": "Recorded feedback",
        "admin_title": "FAQ source manager",
        "admin_intro": "Upload a UTF-8 CSV containing verified college FAQ rows. Uploaded entries are held in this browser session only.",
        "csv_format": "Required columns: question, answer. Optional: category, source (or source_info).",
        "upload_csv": "Upload FAQ CSV", "upload_success": "Loaded {count} FAQ entries for this session.",
        "upload_error": "Could not load this file: {error}",
        "already_uploaded": "This file has already been loaded in this session.",
        "faq_count": "Available FAQ entries", "deployed_app": "Open configured CampusBot URL",
        "deployment_unconfigured": "Set APP_URL in Streamlit secrets to show a deployment link or enable a deployment QR code.",
        "about_title": "About CampusBot 🎓",
        "about_text": "CampusBot is a student-friendly interface for finding college information.",
        "about_grounding": "This workspace contains no official FAQ dataset or existing RAG service. Answers appear only when a verified FAQ row is available; answers are not generated or translated.",
        "help_title": "How to use CampusBot",
        "help_items": [
            "Choose English, Hindi, or Marathi for the interface.",
            "Load a verified FAQ CSV in FAQ Admin; required columns are question and answer.",
            "Use categories to browse questions from loaded source data.",
            "Ask a question or a short follow-up in the chat.",
            "Review the source and matched terms shown with retrieved answers.",
            "Start a new chat to clear conversation and session analytics.",
        ],
        "help_grounding": "Hindi and Marathi query terms are mapped conservatively to FAQ concepts. FAQ answer text stays exactly as provided by its source.",
    },
    "Hindi": {
        "brand": "कैंपसबॉट", "tagline": "आपका कैंपस। आपके जवाब। कभी भी।",
        "language": "भाषा", "theme": "दिखावट", "light": "☀️ लाइट",
        "dark": "🌙 डार्क", "navigation": "नेविगेशन", "page_chat": "💬 चैट",
        "page_categories": "📂 श्रेणियाँ", "page_analytics": "📊 आँकड़े",
        "page_admin": "⚙️ FAQ प्रबंधन", "page_about": "ℹ️ परिचय",
        "page_help": "❓ सहायता", "new_chat": "＋ नई चैट",
        "session_note": "बातचीत का डेटा इसी ब्राउज़र सत्र में रहता है।",
        "welcome": "कैंपसबॉट में आपका स्वागत है 👋",
        "description": "कॉलेज से जुड़ा प्रश्न पूछें। उत्तर उपलब्ध कॉलेज FAQ स्रोतों से ही मिलते हैं।",
        "suggestions": "सुझाए गए प्रश्न", "category_cards": "उपलब्ध श्रेणियाँ देखें",
        "no_dataset": "अभी कोई FAQ डेटा उपलब्ध नहीं है। कॉलेज के उत्तरों के लिए सत्यापित CSV अपलोड करें।",
        "placeholder": "अपने कॉलेज के बारे में पूछें...", "thinking": "सत्यापित FAQ स्रोत खोज रहे हैं...",
        "cleared": "बातचीत साफ़ कर दी गई।", "copy": "उत्तर कॉपी करें",
        "copy_success": "कॉपी हो गया", "copy_failed": "उत्तर कॉपी नहीं हो सका।",
        "source_label": "स्रोत: {category} · {source}",
        "relevance": "खोज मिलान स्तर (स्कोर): {score}% ({label}) · मिले शब्द: {terms}",
        "relevance_high": "मज़बूत", "relevance_moderate": "आंशिक",
        "feedback_prompt": "क्या यह जवाब उपयोगी था?",
        "helpful": "उपयोगी", "not_helpful": "उपयोगी नहीं",
        "regenerate": "↻ फिर से खोजें", "thanks_feedback": "आपकी प्रतिक्रिया के लिए धन्यवाद।",
        "greeting_reply": "नमस्ते! मैं इस सत्र के उपलब्ध कॉलेज FAQ स्रोतों में जानकारी खोज सकता हूँ।",
        "farewell_reply": "धन्यवाद। कॉलेज FAQ में मदद चाहिए तो फिर आइए।",
        "smalltalk_reply": "मैं कैंपसबॉट, कॉलेज FAQ सहायक हूँ। सत्यापित FAQ प्रविष्टियाँ खोज सकता हूँ।",
        "out_of_scope_reply": "मैं उपलब्ध FAQ स्रोतों में कॉलेज की जानकारी खोज सकता हूँ, लेकिन इस अनुरोध में मदद नहीं कर सकता।",
        "no_answer": "उपलब्ध FAQ स्रोतों में पर्याप्त रूप से प्रासंगिक उत्तर नहीं मिला। सत्यापित जानकारी के लिए कॉलेज कार्यालय से पूछें।",
        "categories_title": "FAQ श्रेणियाँ देखें",
        "categories_intro": "लोड किए गए FAQ डेटा के प्रश्न देखने के लिए श्रेणी चुनें।",
        "category_empty": "उपलब्ध FAQ डेटा में इस श्रेणी के प्रश्न नहीं हैं।",
        "analytics_title": "सत्र के आँकड़े", "analytics_empty": "सत्र के रुझान देखने के लिए कुछ FAQ प्रश्न पूछें।",
        "feedback_total": "प्रतिक्रियाएँ",
        "admin_title": "FAQ स्रोत प्रबंधन",
        "admin_intro": "सत्यापित कॉलेज FAQ वाला UTF-8 CSV अपलोड करें। अपलोड की गई प्रविष्टियाँ केवल इस ब्राउज़र सत्र में रहेंगी।",
        "csv_format": "ज़रूरी कॉलम: question, answer. वैकल्पिक: category, source या source_info।",
        "upload_csv": "FAQ CSV अपलोड करें", "upload_success": "इस सत्र के लिए {count} FAQ प्रविष्टियाँ लोड हुईं।",
        "upload_error": "फ़ाइल लोड नहीं हुई: {error}",
        "already_uploaded": "यह फ़ाइल इस सत्र में पहले ही लोड हो चुकी है।",
        "faq_count": "उपलब्ध FAQ प्रविष्टियाँ", "deployed_app": "कॉन्फ़िगर किया गया CampusBot URL खोलें",
        "deployment_unconfigured": "तैनाती लिंक दिखाने के लिए Streamlit secrets में APP_URL सेट करें।",
        "about_title": "कैंपसबॉट के बारे में 🎓",
        "about_text": "कैंपसबॉट कॉलेज की जानकारी खोजने के लिए विद्यार्थियों हेतु बनाया गया इंटरफ़ेस है।",
        "about_grounding": "इस कार्यक्षेत्र में आधिकारिक FAQ डेटा या RAG सेवा मौजूद नहीं है। उत्तर केवल सत्यापित FAQ पंक्ति मिलने पर दिखता है; उत्तर बनाया या अनुवादित नहीं जाता।",
        "help_title": "कैंपसबॉट का उपयोग",
        "help_items": [
            "इंटरफ़ेस के लिए हिंदी, मराठी या अंग्रेज़ी चुनें।",
            "FAQ Admin में सत्यापित FAQ CSV लोड करें।",
            "लोड किए गए प्रश्न श्रेणियों से देखें।",
            "चैट में प्रश्न या छोटा अनुवर्ती प्रश्न पूछें।",
            "उत्तर के साथ दिखाए गए स्रोत और मिले शब्द देखें।",
            "नई चैट चुनने से बातचीत और सत्र आँकड़े मिटेंगे।",
        ],
        "help_grounding": "हिंदी/मराठी प्रश्नों के शब्द सावधानीपूर्वक FAQ अवधारणाओं से जोड़े जाते हैं। उत्तर का मूल स्रोत-पाठ नहीं बदलता।",
    },
    "Marathi": {
        "brand": "कॅम्पसबॉट", "tagline": "तुमचा कॅम्पस। तुमची उत्तरे। कधीही।",
        "language": "भाषा", "theme": "दिसण्याची पद्धत", "light": "☀️ लाइट",
        "dark": "🌙 डार्क", "navigation": "नेव्हिगेशन", "page_chat": "💬 चॅट",
        "page_categories": "📂 श्रेणी", "page_analytics": "📊 आकडेवारी",
        "page_admin": "⚙️ FAQ व्यवस्थापन", "page_about": "ℹ️ माहिती",
        "page_help": "❓ मदत", "new_chat": "＋ नवीन चॅट",
        "session_note": "संवादाचा डेटा या ब्राउझर सत्रातच राहतो.",
        "welcome": "कॅम्पसबॉटमध्ये तुमचे स्वागत आहे 👋",
        "description": "कॉलेजविषयी विचारा. उत्तरे उपलब्ध कॉलेज FAQ स्रोतांमधूनच मिळतात.",
        "suggestions": "सुचवलेले प्रश्न", "category_cards": "उपलब्ध श्रेणी पहा",
        "no_dataset": "अद्याप FAQ डेटा उपलब्ध नाही. कॉलेजच्या उत्तरांसाठी सत्यापित CSV अपलोड करा.",
        "placeholder": "तुमच्या कॉलेजविषयी विचारा...", "thinking": "सत्यापित FAQ स्रोत शोधत आहे...",
        "cleared": "संवाद साफ केला.", "copy": "उत्तर कॉपी करा",
        "copy_success": "कॉपी केले", "copy_failed": "उत्तर कॉपी करता आले नाही.",
        "source_label": "स्रोत: {category} · {source}",
        "relevance": "शोध जुळणी स्तर (गुण): {score}% ({label}) · जुळलेले शब्द: {terms}",
        "relevance_high": "मजबूत", "relevance_moderate": "अंशतः",
        "feedback_prompt": "हे उत्तर उपयुक्त होते का?",
        "helpful": "उपयुक्त", "not_helpful": "उपयुक्त नाही",
        "regenerate": "↻ पुन्हा शोधा", "thanks_feedback": "अभिप्रायाबद्दल धन्यवाद.",
        "greeting_reply": "नमस्कार! या सत्रातील उपलब्ध कॉलेज FAQ स्रोतांमध्ये माहिती शोधू शकतो.",
        "farewell_reply": "धन्यवाद. कॉलेज FAQ मदतीसाठी पुन्हा या.",
        "smalltalk_reply": "मी कॅम्पसबॉट, कॉलेज FAQ सहाय्यक आहे. सत्यापित FAQ नोंदी शोधू शकतो.",
        "out_of_scope_reply": "उपलब्ध FAQ स्रोतांमधील कॉलेजची माहिती शोधू शकतो; या विनंतीत मदत करू शकत नाही.",
        "no_answer": "उपलब्ध FAQ स्रोतांमध्ये पुरेसे संबंधित उत्तर सापडले नाही. सत्यापित माहितीसाठी कॉलेज कार्यालयाशी संपर्क साधा.",
        "categories_title": "FAQ श्रेणी पहा",
        "categories_intro": "लोड केलेल्या FAQ मधील प्रश्न पाहण्यासाठी श्रेणी निवडा.",
        "category_empty": "उपलब्ध FAQ मध्ये या श्रेणीतील प्रश्न नाहीत.",
        "analytics_title": "सत्राची आकडेवारी", "analytics_empty": "सत्रातील कल पाहण्यासाठी काही FAQ प्रश्न विचारा.",
        "feedback_total": "अभिप्राय",
        "admin_title": "FAQ स्रोत व्यवस्थापन",
        "admin_intro": "सत्यापित कॉलेज FAQ असलेली UTF-8 CSV अपलोड करा. नोंदी फक्त या ब्राउझर सत्रात राहतील.",
        "csv_format": "आवश्यक स्तंभ: question, answer. ऐच्छिक: category, source किंवा source_info.",
        "upload_csv": "FAQ CSV अपलोड करा", "upload_success": "या सत्रासाठी {count} FAQ नोंदी लोड केल्या.",
        "upload_error": "ही फाइल लोड झाली नाही: {error}",
        "already_uploaded": "ही फाइल या सत्रात आधीच लोड केली आहे.",
        "faq_count": "उपलब्ध FAQ नोंदी", "deployed_app": "कॉन्फिगर केलेला CampusBot URL उघडा",
        "deployment_unconfigured": "तैनाती दुवा दाखवण्यासाठी Streamlit secrets मध्ये APP_URL सेट करा.",
        "about_title": "कॅम्पसबॉटविषयी 🎓",
        "about_text": "कॉलेजची माहिती शोधण्यासाठी कॅम्पसबॉट हा विद्यार्थ्यांसाठीचा इंटरफेस आहे.",
        "about_grounding": "या कार्यक्षेत्रात अधिकृत FAQ डेटा किंवा RAG सेवा नाही. सत्यापित FAQ नोंद उपलब्ध असेल तेव्हाच उत्तर दिसेल; उत्तर तयार किंवा भाषांतरित केले जात नाही.",
        "help_title": "कॅम्पसबॉट कसा वापरावा",
        "help_items": [
            "इंटरफेससाठी मराठी, हिंदी किंवा इंग्रजी निवडा.",
            "FAQ Admin मध्ये सत्यापित FAQ CSV लोड करा.",
            "श्रेणींमधून लोड केलेले प्रश्न पहा.",
            "चॅटमध्ये प्रश्न किंवा छोटा पूरक प्रश्न विचारा.",
            "उत्तरासोबत दाखवलेला स्रोत आणि जुळलेले शब्द पहा.",
            "नवीन चॅट निवडल्यास संवाद व सत्राची आकडेवारी पुसली जाईल.",
        ],
        "help_grounding": "मराठी/हिंदी प्रश्नांतील शब्द FAQ संकल्पनांशी सावधपणे जोडले जातात. उत्तराचा मूळ स्रोत मजकूर बदलत नाही.",
    },
}


CONCEPTS = (
    ("library", "libraries", "लाइब्रेरी", "पुस्तकालय", "ग्रंथालय", "वाचनालय"),
    ("timing", "timings", "hours", "opening hours", "time", "समय", "वक्त", "वेळ", "वेळा", "samay", "vel"),
    ("exam", "exams", "examination", "परीक्षा", "परीक्षेचा", "परीक्षेचे"),
    ("fee", "fees", "tuition", "शुल्क", "फीस", "फी", "शुल्काची"),
    ("hostel", "dorm", "वसतिगृह", "छात्रावास", "हॉस्टेल"),
    ("bus", "transport", "transportation", "बस", "वाहतूक", "परिवहन", "बसची"),
    ("placement", "placements", "job", "नोकरी", "प्लेसमेंट", "नियुक्ती"),
    ("admission", "admissions", "प्रवेश", "दाखिला"),
    ("scholarship", "scholarships", "शिष्यवृत्ती", "छात्रवृत्ती"),
    ("attendance", "उपस्थिती", "हजेरी", "उपस्थिति"),
    ("holiday", "holidays", "सुट्टी", "सुट्ट्या", "छुट्टी", "छुट्टियाँ"),
    ("id card", "identity card", "ओळखपत्र", "पहचान पत्र", "आयडी कार्ड"),
    ("canteen", "cafeteria", "कॅन्टीन", "कॅन्टीनचे", "कैंटीन"),
    ("club", "clubs", "क्लब", "मंडळ"),
    ("rule", "rules", "policy", "policies", "नियम", "नियमावली"),
)
COLLEGE_TERMS = tuple(
    term for concept in CONCEPTS if concept[0] != "timing" for term in concept
) + (
    "college", "campus", "university", "student", "कॉलेज", "महाविद्यालय", "विद्यार्थी",
)

CATEGORY_LABELS = {
    "English": {},
    "Hindi": {
        "Examinations": "परीक्षा", "Library": "पुस्तकालय", "Fees": "शुल्क",
        "Hostel": "छात्रावास", "Transportation": "परिवहन", "Placements": "प्लेसमेंट",
        "Admissions": "प्रवेश", "Scholarships": "छात्रवृत्ति", "Attendance": "उपस्थिति",
        "ID Cards": "पहचान पत्र", "Clubs": "क्लब", "Canteen": "कैंटीन",
        "College Rules": "कॉलेज के नियम", "Holidays": "छुट्टियाँ",
    },
    "Marathi": {
        "Examinations": "परीक्षा", "Library": "ग्रंथालय", "Fees": "शुल्क",
        "Hostel": "वसतिगृह", "Transportation": "वाहतूक", "Placements": "प्लेसमेंट",
        "Admissions": "प्रवेश", "Scholarships": "शिष्यवृत्ती", "Attendance": "उपस्थिती",
        "ID Cards": "ओळखपत्र", "Clubs": "क्लब", "Canteen": "कॅन्टीन",
        "College Rules": "कॉलेजचे नियम", "Holidays": "सुट्ट्या",
    },
}


def detect_language(text: str) -> str:
    if any("\u0900" <= char <= "\u097f" for char in text):
        marathi_markers = (
            "आहे", "आहेत", "काय", "मला", "तुमचा", "तुमची", "ग्रंथालय",
            "वसतिगृह", "माहिती", "कुठे", "सांगा", "करायचे",
        )
        hindi_markers = (
            "है", "हैं", "क्या", "मुझे", "आपका", "आपकी", "पुस्तकालय",
            "छात्रावास", "जानकारी", "कहाँ", "बताएं", "करना",
        )
        marathi_score = sum(marker in text for marker in marathi_markers)
        hindi_score = sum(marker in text for marker in hindi_markers)
        return "Marathi" if marathi_score > hindi_score else "Hindi"
    normalized = text.casefold()
    roman_marathi = ("kay aahe", "kuthe aahe", "mahitii", "sanga", "mahit ahe")
    if any(marker in normalized for marker in roman_marathi):
        return "Marathi"
    roman_hindi = ("kya hai", "batao", "kaise", "kitna")
    if any(marker in normalized for marker in roman_hindi):
        return "Hindi"
    return "English"


def expand_multilingual_query(text: str) -> str:
    normalized = text.casefold()
    expanded = [text]
    for concept in CONCEPTS:
        matched = False
        for term in concept:
            candidate = term.casefold()
            if candidate.isascii():
                matched = bool(
                    re.search(rf"(?<!\w){re.escape(candidate)}(?!\w)", normalized)
                )
            else:
                matched = candidate in normalized
            if matched:
                break
        if matched:
            expanded.extend(concept)
    return " ".join(dict.fromkeys(expanded))
