import streamlit as st

# Page configuration
st.set_page_config(
    page_title="CampusBot",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #F8FAFC;
}

.main-title {
    color: #172554;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    color: #64748B;
    font-size: 16px;
}

.stChatMessage {
    border-radius: 12px;
}

div.stButton > button {
    border-radius: 10px;
    border: 1px solid #2563EB;
    color: #2563EB;
    background-color: white;
}

div.stButton > button:hover {
    background-color: #2563EB;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎓 CampusBot")
    st.caption("Your Campus. Your Answers. Anytime.")

    st.divider()

    st.subheader("Navigation")

    if st.button("🏠 Home", use_container_width=True):
        st.session_state.messages = []

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("🌐 Select Language")

    language = st.selectbox(
        "Choose your language",
        ["English", "Hindi", "Marathi"]
    )

    st.divider()

    st.caption("CampusBot | College FAQ Assistant")

# Main page
st.markdown(
    '<div class="main-title">Hello! Welcome to CampusBot 👋</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your AI-powered college assistant. Ask me anything about your campus!</div>',
    unsafe_allow_html=True
)

st.write("")

# Suggested questions
st.subheader("💡 Suggested Questions")

col1, col2 = st.columns(2)

with col1:
    if st.button("📚 Library timings", use_container_width=True):
        st.session_state.user_question = "What are the library timings?"

    if st.button("📝 Exam timetable", use_container_width=True):
        st.session_state.user_question = "Where can I find the exam timetable?"

with col2:
    if st.button("🎓 Admission details", use_container_width=True):
        st.session_state.user_question = "What are the admission details?"

    if st.button("📅 College holidays", use_container_width=True):
        st.session_state.user_question = "Tell me about college holidays."

st.divider()

st.subheader("💬 Chat with CampusBot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Handle suggested question
question = st.session_state.pop("user_question", None)

# Chat input
user_input = st.chat_input("Ask your college-related question...")

if user_input:
    question = user_input

# Temporary sample response
if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    answer = (
        "Thank you for your question! 😊 "
        "I am CampusBot. The college information system "
        "will be connected here soon."
    )

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)

# Footer
st.divider()
st.caption("© 2026 CampusBot | Made for Students ❤️")