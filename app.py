import streamlit as st

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CampusBot | College Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. TRANSLATIONS
# =========================================================

T = {
    "English": {
        "brand": "CampusBot",
        "tagline": "Your Campus. Your Answers. Anytime.",
        "nav": "Navigation",
        "chat_page": "💬 Chat Assistant",
        "about_page": "ℹ️ About CampusBot",
        "help_page": "❓ Help & Support",
        "language": "Language",
        "theme": "Appearance",
        "light": "☀️ Light",
        "dark": "🌙 Dark",
        "new_chat": "＋ New Chat",
        "clear": "🗑️ Clear Chat",
        "welcome": "Welcome to CampusBot! 👋",
        "description": "Your smart college assistant. Get help with academics, examinations, library information and campus life.",
        "suggestions": "What can I help you with?",
        "library": "📚 Library timings",
        "exam": "📝 Exam timetable",
        "admission": "🎓 Admission details",
        "holidays": "📅 College holidays",
        "chat_title": "Your Conversation",
        "placeholder": "Ask anything about your college...",
        "empty": "Your conversation will appear here.",
        "thinking": "CampusBot is thinking...",
        "answer": "Thank you for your question! 😊 I am CampusBot. The official college FAQ knowledge base will provide verified information here once connected.",
        "feedback": "Was this answer helpful?",
        "liked": "Thanks for your feedback!",
        "disliked": "Thanks! We'll work to improve this answer.",
        "about_title": "About CampusBot 🎓",
        "about_text": "CampusBot is an AI-powered college assistant designed to help students find college information quickly and easily.",
        "about_1": "Get answers to frequently asked college questions.",
        "about_2": "Explore academic, examination and library information.",
        "about_3": "Use the interface in English, Hindi or Marathi.",
        "about_4": "Get a convenient student-friendly chat experience.",
        "help_title": "How to use CampusBot",
        "help_1": "Choose your preferred language from the sidebar.",
        "help_2": "Select Light or Dark appearance.",
        "help_3": "Click a suggested question or type your own question.",
        "help_4": "Use New Chat to start another conversation.",
        "help_5": "Use the feedback buttons to rate sample answers.",
        "footer": "Made for students, with ❤️",
        "cleared": "Your conversation has been cleared.",
        "welcome_note": "Ask your first question to get started!",
        "demo_notice": "Demo mode: answers are sample responses until the college FAQ backend is connected."
    },

    "Hindi": {
        "brand": "कैंपसबॉट",
        "tagline": "आपका कैंपस। आपके जवाब। कभी भी।",
        "nav": "नेविगेशन",
        "chat_page": "💬 चैट सहायक",
        "about_page": "ℹ️ कैंपसबॉट के बारे में",
        "help_page": "❓ सहायता",
        "language": "भाषा",
        "theme": "दिखावट",
        "light": "☀️ लाइट",
        "dark": "🌙 डार्क",
        "new_chat": "＋ नई चैट",
        "clear": "🗑️ चैट साफ़ करें",
        "welcome": "कैंपसबॉट में आपका स्वागत है! 👋",
        "description": "आपका स्मार्ट कॉलेज सहायक। पढ़ाई, परीक्षा, लाइब्रेरी और कॉलेज जीवन से जुड़ी जानकारी प्राप्त करें।",
        "suggestions": "मैं आपकी कैसे मदद कर सकता हूँ?",
        "library": "📚 लाइब्रेरी का समय",
        "exam": "📝 परीक्षा समय-सारणी",
        "admission": "🎓 प्रवेश की जानकारी",
        "holidays": "📅 कॉलेज की छुट्टियाँ",
        "chat_title": "आपकी बातचीत",
        "placeholder": "अपने कॉलेज से जुड़ा कोई भी प्रश्न पूछें...",
        "empty": "आपकी बातचीत यहाँ दिखाई देगी।",
        "thinking": "कैंपसबॉट सोच रहा है...",
        "answer": "आपके प्रश्न के लिए धन्यवाद! 😊 मैं कैंपसबॉट हूँ। कॉलेज का आधिकारिक FAQ सिस्टम जुड़ने के बाद यहाँ सत्यापित जानकारी मिलेगी।",
        "feedback": "क्या यह जवाब उपयोगी था?",
        "liked": "आपकी प्रतिक्रिया के लिए धन्यवाद!",
        "disliked": "धन्यवाद! हम इस जवाब को बेहतर बनाने का प्रयास करेंगे।",
        "about_title": "कैंपसबॉट के बारे में 🎓",
        "about_text": "कैंपसबॉट एक AI कॉलेज सहायक है, जो छात्रों को कॉलेज की जानकारी जल्दी और आसानी से खोजने में मदद करता है।",
        "about_1": "कॉलेज के सामान्य प्रश्नों के उत्तर प्राप्त करें।",
        "about_2": "पढ़ाई, परीक्षा और लाइब्रेरी की जानकारी प्राप्त करें।",
        "about_3": "अंग्रेज़ी, हिंदी या मराठी में इंटरफ़ेस का उपयोग करें।",
        "about_4": "छात्रों के लिए आसान चैट अनुभव प्राप्त करें।",
        "help_title": "कैंपसबॉट का उपयोग कैसे करें",
        "help_1": "साइडबार से अपनी पसंदीदा भाषा चुनें।",
        "help_2": "लाइट या डार्क थीम चुनें।",
        "help_3": "सुझाए गए प्रश्न पर क्लिक करें या अपना प्रश्न लिखें।",
        "help_4": "नई बातचीत शुरू करने के लिए नई चैट चुनें।",
        "help_5": "जवाब को रेट करने के लिए प्रतिक्रिया बटन दबाएँ।",
        "footer": "छात्रों के लिए, ❤️ के साथ बनाया गया",
        "cleared": "आपकी बातचीत साफ़ कर दी गई है।",
        "welcome_note": "शुरू करने के लिए अपना पहला प्रश्न पूछें!",
        "demo_notice": "डेमो मोड: कॉलेज FAQ सिस्टम जुड़ने तक नमूना जवाब दिखाए जाएँगे।"
    },

    "Marathi": {
        "brand": "कॅम्पसबॉट",
        "tagline": "तुमचा कॅम्पस। तुमची उत्तरे। कधीही।",
        "nav": "नेव्हिगेशन",
        "chat_page": "💬 चॅट सहाय्यक",
        "about_page": "ℹ️ कॅम्पसबॉटबद्दल",
        "help_page": "❓ मदत",
        "language": "भाषा",
        "theme": "दिसण्याची पद्धत",
        "light": "☀️ लाइट",
        "dark": "🌙 डार्क",
        "new_chat": "＋ नवीन चॅट",
        "clear": "🗑️ चॅट साफ करा",
        "welcome": "कॅम्पसबॉटमध्ये तुमचे स्वागत आहे! 👋",
        "description": "तुमचा स्मार्ट कॉलेज सहाय्यक. अभ्यास, परीक्षा, ग्रंथालय आणि कॉलेज जीवनाबद्दल माहिती मिळवा.",
        "suggestions": "मी तुम्हाला कशी मदत करू शकतो?",
        "library": "📚 ग्रंथालयाची वेळ",
        "exam": "📝 परीक्षेचे वेळापत्रक",
        "admission": "🎓 प्रवेशाची माहिती",
        "holidays": "📅 कॉलेजच्या सुट्ट्या",
        "chat_title": "तुमचा संवाद",
        "placeholder": "तुमच्या कॉलेजशी संबंधित कोणताही प्रश्न विचारा...",
        "empty": "तुमचा संवाद येथे दिसेल.",
        "thinking": "कॅम्पसबॉट विचार करत आहे...",
        "answer": "तुमच्या प्रश्नाबद्दल धन्यवाद! 😊 मी कॅम्पसबॉट आहे. कॉलेजची अधिकृत FAQ प्रणाली जोडल्यानंतर येथे पडताळलेली माहिती मिळेल.",
        "feedback": "हे उत्तर उपयुक्त होते का?",
        "liked": "तुमच्या अभिप्रायाबद्दल धन्यवाद!",
        "disliked": "धन्यवाद! आम्ही हे उत्तर अधिक चांगले करण्याचा प्रयत्न करू.",
        "about_title": "कॅम्पसबॉटबद्दल 🎓",
        "about_text": "कॅम्पसबॉट हा AI कॉलेज सहाय्यक आहे. तो विद्यार्थ्यांना कॉलेजची माहिती जलद आणि सहज शोधण्यात मदत करतो.",
        "about_1": "कॉलेजच्या सामान्य प्रश्नांची उत्तरे मिळवा.",
        "about_2": "अभ्यास, परीक्षा आणि ग्रंथालयाची माहिती मिळवा.",
        "about_3": "इंग्रजी, हिंदी किंवा मराठीमध्ये इंटरफेस वापरा.",
        "about_4": "विद्यार्थ्यांसाठी सोपा चॅट अनुभव मिळवा.",
        "help_title": "कॅम्पसबॉट कसा वापरावा",
        "help_1": "साइडबारमधून तुमची आवडती भाषा निवडा.",
        "help_2": "लाइट किंवा डार्क थीम निवडा.",
        "help_3": "सुचवलेल्या प्रश्नावर क्लिक करा किंवा स्वतःचा प्रश्न विचारा.",
        "help_4": "नवीन संवाद सुरू करण्यासाठी नवीन चॅट निवडा.",
        "help_5": "उत्तराला रेटिंग देण्यासाठी अभिप्राय बटणे वापरा.",
        "footer": "विद्यार्थ्यांसाठी, ❤️ सह तयार केलेले",
        "cleared": "तुमचा संवाद साफ करण्यात आला आहे.",
        "welcome_note": "सुरुवात करण्यासाठी तुमचा पहिला प्रश्न विचारा!",
        "demo_notice": "डेमो मोड: कॉलेज FAQ प्रणाली जोडेपर्यंत नमुना उत्तरे दाखवली जातील."
    }
}

# =========================================================
# 3. SESSION STATE
# =========================================================

defaults = {
    "language": "English",
    "theme": "Light",
    "page": "Chat",
    "messages": [],
    "feedback": {},
    "notice": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Current translation
t = T[st.session_state.language]

# =========================================================
# 4. SIDEBAR CONTROLS
# =========================================================

with st.sidebar:

    st.markdown(
        f"<h1 style='margin-bottom:0'>🎓 {t['brand']}</h1>",
        unsafe_allow_html=True
    )

    st.caption(t["tagline"])
    st.divider()

    st.subheader(t["nav"])

    pages = ["Chat", "About", "Help"]

    page_labels = {
        "Chat": t["chat_page"],
        "About": t["about_page"],
        "Help": t["help_page"]
    }

    st.radio(
        t["nav"],
        pages,
        format_func=lambda x: page_labels[x],
        key="page",
        label_visibility="collapsed"
    )

    st.divider()

    # Language
    st.subheader("🌐 " + t["language"])

    language_labels = {
        "English": "English",
        "Hindi": "हिन्दी",
        "Marathi": "मराठी"
    }

    st.selectbox(
        t["language"],
        ["English", "Hindi", "Marathi"],
        format_func=lambda x: language_labels[x],
        key="language",
        label_visibility="collapsed"
    )

    # Refresh translation after selection
    t = T[st.session_state.language]

    st.divider()

    # Theme
    st.subheader("🎨 " + t["theme"])

    theme_labels = {
        "Light": t["light"],
        "Dark": t["dark"]
    }

    st.radio(
        t["theme"],
        ["Light", "Dark"],
        format_func=lambda x: theme_labels[x],
        key="theme",
        label_visibility="collapsed"
    )

    st.divider()

    # Chat management
    if st.button(t["new_chat"], use_container_width=True):
        st.session_state.messages = []
        st.session_state.feedback = {}
        st.session_state.notice = "cleared"
        st.session_state.page = "Chat"
        st.rerun()

    if st.button(t["clear"], use_container_width=True):
        st.session_state.messages = []
        st.session_state.feedback = {}
        st.session_state.notice = "cleared"
        st.rerun()

    st.divider()
    st.caption(t["footer"])

# =========================================================
# 5. THEME STYLING
# =========================================================

if st.session_state.theme == "Dark":
    BG = "#0B1220"
    SIDEBAR = "#111C30"
    CARD = "#18263D"
    TEXT = "#F1F5F9"
    MUTED = "#A9B9CE"
    ACCENT = "#60A5FA"
    BORDER = "#2B3B54"
    USER_BUBBLE = "#173B64"
    BOT_BUBBLE = "#18263D"
else:
    BG = "#F5F8FE"
    SIDEBAR = "#EAF1FC"
    CARD = "#FFFFFF"
    TEXT = "#172554"
    MUTED = "#64748B"
    ACCENT = "#2563EB"
    BORDER = "#DCE6F5"
    USER_BUBBLE = "#DBEAFE"
    BOT_BUBBLE = "#FFFFFF"

st.markdown(f"""
<style>

.stApp {{
    background-color: {BG};
    color: {TEXT};
}}

.block-container {{
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

[data-testid="stSidebar"] {{
    background-color: {SIDEBAR};
}}

[data-testid="stSidebar"] * {{
    color: {TEXT};
}}

h1, h2, h3, p, label, .stMarkdown {{
    color: {TEXT};
}}

[data-testid="stCaptionContainer"] p {{
    color: {MUTED};
}}

.stButton > button {{
    width: 100%;
    min-height: 44px;
    border-radius: 12px;
    border: 1px solid {BORDER};
    background-color: {CARD};
    color: {TEXT};
    font-weight: 600;
    transition: 0.2s;
}}

.stButton > button:hover {{
    border-color: {ACCENT};
    color: {ACCENT};
}}

[data-testid="stChatMessage"] {{
    background-color: {BOT_BUBBLE};
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 12px;
}}

[data-testid="stChatInput"] {{
    background-color: {CARD};
    border: 1px solid {BORDER};
    border-radius: 16px;
}}

[data-testid="stChatInput"] textarea {{
    color: {TEXT};
}}

[data-baseweb="select"] > div {{
    background-color: {CARD};
    color: {TEXT};
    border-color: {BORDER};
}}

[data-testid="stRadio"] label {{
    color: {TEXT};
}}

hr {{
    border-color: {BORDER};
}}

.campus-card {{
    background-color: {CARD};
    border: 1px solid {BORDER};
    padding: 22px;
    border-radius: 18px;
    margin-bottom: 14px;
}}

.campus-subtitle {{
    color: {MUTED};
    font-size: 14px;
}}

.campus-pill {{
    display: inline-block;
    background-color: {USER_BUBBLE};
    color: {ACCENT};
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 13px;
    margin: 3px;
}}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 6. HELPER: SAMPLE RESPONSE
# =========================================================

def get_sample_response(question, language):
    """
    Temporary response for UI testing.
    Replace this function with the team's RAG chatbot
    when the backend is integrated.
    """
    return T[language]["answer"]


# =========================================================
# 7. CHAT PAGE
# =========================================================

if st.session_state.page == "Chat":

    st.title(t["welcome"])
    st.write(t["description"])

    if st.session_state.notice == "cleared":
        st.success(t["cleared"])
        st.session_state.notice = None

    st.markdown(
        f"<p class='campus-subtitle'>{t['demo_notice']}</p>",
        unsafe_allow_html=True
    )

    st.divider()

    # Suggested questions
    st.subheader(t["suggestions"])

    suggestions = [
        ("library", "What are the library timings?"),
        ("exam", "Where can I find the exam timetable?"),
        ("admission", "Tell me about admission details."),
        ("holidays", "Tell me about college holidays.")
    ]

    left, right = st.columns(2)

    for index, (key, english_question) in enumerate(suggestions):

        column = left if index % 2 == 0 else right

        with column:
            if st.button(t[key], key=f"suggestion_{key}"):
                translated_questions = {
                    "library": {
                        "English": "What are the library timings?",
                        "Hindi": "लाइब्रेरी का समय क्या है?",
                        "Marathi": "ग्रंथालयाची वेळ काय आहे?"
                    },
                    "exam": {
                        "English": "Where can I find the exam timetable?",
                        "Hindi": "मुझे परीक्षा समय-सारणी कहाँ मिलेगी?",
                        "Marathi": "मला परीक्षेचे वेळापत्रक कुठे मिळेल?"
                    },
                    "admission": {
                        "English": "Tell me about admission details.",
                        "Hindi": "मुझे प्रवेश की जानकारी दें।",
                        "Marathi": "मला प्रवेशाची माहिती द्या."
                    },
                    "holidays": {
                        "English": "Tell me about college holidays.",
                        "Hindi": "मुझे कॉलेज की छुट्टियों के बारे में बताएं।",
                        "Marathi": "मला कॉलेजच्या सुट्ट्यांबद्दल सांगा."
                    }
                }

                st.session_state.pending_question = translated_questions[key][
                    st.session_state.language
                ]

    st.divider()

    st.subheader(t["chat_title"])

    # Display conversation
    if not st.session_state.messages:
        st.info(t["welcome_note"])
        st.caption(t["empty"])

    for index, message in enumerate(st.session_state.messages):

        avatar = "🧑‍🎓" if message["role"] == "user" else "🎓"

        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

            if message["role"] == "assistant":

                st.caption(t["feedback"])

                col_like, col_dislike, col_status = st.columns(
                    [1, 1, 5]
                )

                with col_like:
                    if st.button("👍", key=f"like_{index}"):
                        st.session_state.feedback[str(index)] = "like"
                        st.rerun()

                with col_dislike:
                    if st.button("👎", key=f"dislike_{index}"):
                        st.session_state.feedback[str(index)] = "dislike"
                        st.rerun()

                with col_status:
                    feedback = st.session_state.feedback.get(str(index))

                    if feedback == "like":
                        st.caption(t["liked"])
                    elif feedback == "dislike":
                        st.caption(t["disliked"])

    # Chat input
    user_input = st.chat_input(t["placeholder"])

    # Process suggested question or typed question
    question = None

    if st.session_state.get("pending_question"):
        question = st.session_state.pending_question
        st.session_state.pending_question = None

    elif user_input:
        question = user_input.strip()

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.spinner(t["thinking"]):
            answer = get_sample_response(
                question,
                st.session_state.language
            )

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()


# =========================================================
# 8. ABOUT PAGE
# =========================================================

elif st.session_state.page == "About":

    st.title(t["about_title"])

    st.markdown(
        f"<div class='campus-card'>{t['about_text']}</div>",
        unsafe_allow_html=True
    )

    st.subheader(t["suggestions"])

    st.markdown(f"""
    <div class="campus-card">
        <p>🎓 {t['about_1']}</p>
        <p>📚 {t['about_2']}</p>
        <p>🌐 {t['about_3']}</p>
        <p>💬 {t['about_4']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(t["footer"])


# =========================================================
# 9. HELP PAGE
# =========================================================

elif st.session_state.page == "Help":

    st.title(t["help_title"])

    help_items = [
        t["help_1"],
        t["help_2"],
        t["help_3"],
        t["help_4"],
        t["help_5"]
    ]

    for index, item in enumerate(help_items, start=1):
        st.markdown(
            f"""
            <div class="campus-card">
                <strong>{index}.</strong> {item}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(t["footer"])