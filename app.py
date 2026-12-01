import hashlib
from pathlib import Path

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from campusbot.analytics import most_asked_questions
from campusbot.faq import (
    available_categories,
    faqs_in_category,
    load_faq_csv,
    load_local_faqs,
    retrieve_faq,
)
from campusbot.feedback import record_feedback
from campusbot.intent_detection import detect_intent
from campusbot.memory import resolve_followup
from campusbot.multilingual import (
    CATEGORY_LABELS,
    UI_TEXT,
    detect_language,
    expand_multilingual_query,
)
from campusbot.ui_components import apply_theme, copy_button


ROOT = Path(__file__).parent
LANGUAGES = ("English", "Hindi", "Marathi")
THEMES = ("Light", "Dark")


def tr(key):
    return UI_TEXT[st.session_state.language][key]


def initialize_state():
    defaults = {
        "language": "English",
        "theme": "Light",
        "page": "Chat",
        "messages": [],
        "feedback": {},
        "asked_questions": [],
        "selected_category": None,
        "uploaded_faqs": [],
        "processed_uploads": set(),
        "notice": None,
        "conversation_context": None,
        "faq_load_error": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def current_faqs():
    try:
        local_faqs = load_local_faqs(ROOT / "data")
        st.session_state.faq_load_error = None
    except (OSError, ValueError) as error:
        local_faqs = []
        st.session_state.faq_load_error = str(error)
    return local_faqs + st.session_state.uploaded_faqs


def ask_question(question, regenerate=False, resolved_question=None, replace_index=None):
    question = question.strip()
    if not question:
        return

    all_faqs = current_faqs()
    intent = detect_intent(question)
    if resolved_question is None:
        prior_context = (
            st.session_state.conversation_context
            if intent == "followup"
            else None
        )
        retrieval_question = resolve_followup(question, prior_context)
    else:
        retrieval_question = resolved_question

    if intent == "greeting":
        answer = tr("greeting_reply")
        match = None
    elif intent == "farewell":
        answer = tr("farewell_reply")
        match = None
    elif intent == "small_talk":
        answer = tr("smalltalk_reply")
        match = None
    elif intent == "out_of_scope":
        match = retrieve_faq(expand_multilingual_query(retrieval_question), all_faqs)
        answer = match.faq.answer if match else tr("out_of_scope_reply")
    else:
        match = retrieve_faq(expand_multilingual_query(retrieval_question), all_faqs)
        if match:
            answer = match.faq.answer
        else:
            answer = tr("no_answer")

    if not regenerate:
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
                "detected_language": detect_language(question),
                "resolved_question": retrieval_question,
            }
        )
        st.session_state.asked_questions.append(question)
        if intent in {"faq", "followup"}:
            st.session_state.conversation_context = retrieval_question

    message = {"role": "assistant", "content": answer}
    if match:
        message["source"] = {
            "category": match.faq.category,
            "source": match.faq.source,
            "score": match.score,
            "matched_terms": match.matched_terms,
        }
    if replace_index is None:
        st.session_state.messages.append(message)
    else:
        st.session_state.messages[replace_index] = message
        st.session_state.feedback.pop(str(replace_index), None)


def reset_conversation():
    st.session_state.messages = []
    st.session_state.feedback = {}
    st.session_state.asked_questions = []
    st.session_state.conversation_context = None
    st.session_state.notice = "cleared"


st.set_page_config(
    page_title="CampusBot | College Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)
initialize_state()
apply_theme(st.session_state.theme)

with st.sidebar:
    st.markdown(f"# 🎓 {tr('brand')}")
    st.caption(tr("tagline"))
    st.divider()
    st.selectbox(tr("language"), LANGUAGES, key="language")
    st.radio(
        tr("theme"),
        THEMES,
        format_func=lambda value: tr("light") if value == "Light" else tr("dark"),
        key="theme",
        horizontal=True,
    )
    st.divider()
    st.radio(
        tr("navigation"),
        ("Chat", "Categories", "Analytics", "Admin", "About", "Help"),
        format_func=lambda value: tr("page_" + value.lower()),
        key="page",
        label_visibility="collapsed",
    )
    if st.button(tr("new_chat"), key="new_chat_button", use_container_width=True):
        reset_conversation()
        st.session_state.page = "Chat"
        st.rerun()
    st.caption(tr("session_note"))

faqs = current_faqs()
page = st.session_state.page
if st.session_state.faq_load_error:
    st.error(tr("upload_error").format(error=st.session_state.faq_load_error))

if page == "Chat":
    st.title(tr("welcome"))
    st.write(tr("description"))
    if st.session_state.notice == "cleared":
        st.success(tr("cleared"))
        st.session_state.notice = None

    if not st.session_state.messages:
        if not faqs:
            st.info(tr("no_dataset"))
            if st.button(tr("page_admin"), key="welcome_open_admin"):
                st.session_state.page = "Admin"
                st.rerun()
        else:
            categories = available_categories(faqs)
            if categories:
                st.markdown(f"### {tr('category_cards')}")
                columns = st.columns(3)
                for index, category in enumerate(categories):
                    with columns[index % 3]:
                        label = CATEGORY_LABELS[st.session_state.language].get(
                            category, category
                        )
                        if st.button(
                            f"📂 {label}",
                            key=f"welcome_category_{index}",
                            use_container_width=True,
                        ):
                            st.session_state.page = "Categories"
                            st.session_state.selected_category = category
                            st.rerun()

            st.markdown(f"### {tr('suggestions')}")
            columns = st.columns(2)
            for index, faq in enumerate(faqs[:6]):
                with columns[index % 2]:
                    digest = hashlib.sha256(
                        f"{faq.category}\0{faq.question}".encode("utf-8")
                    ).hexdigest()[:12]
                    if st.button(
                        faq.question,
                        key=f"suggested_question_{index}_{digest}",
                        use_container_width=True,
                    ):
                        ask_question(faq.question)
                        st.rerun()

    for index, message in enumerate(st.session_state.messages):
        role = message["role"]
        with st.chat_message(role, avatar="🧑‍🎓" if role == "user" else "🎓"):
            st.markdown(message["content"])
            if role == "assistant":
                copy_button(
                    message["content"],
                    f"copy_{index}",
                    tr("copy"),
                    tr("copy_success"),
                    tr("copy_failed"),
                )
                source = message.get("source")
                if source:
                    st.caption(
                        tr("source_label").format(
                            category=source["category"],
                            source=source["source"],
                        )
                    )
                    relevance = (
                        tr("relevance_high")
                        if source["score"] >= 0.45
                        else tr("relevance_moderate")
                    )
                    st.caption(
                        tr("relevance").format(
                            score=round(source["score"] * 100),
                            label=relevance,
                            terms=", ".join(source["matched_terms"]),
                        )
                    )
                else:
                    st.caption(tr("feedback_prompt"))
                left, right, regenerate_col = st.columns([1, 1, 2])
                with left:
                    if st.button("👍", key=f"up_{index}", help=tr("helpful")):
                        record_feedback(st.session_state.feedback, index, "up")
                        st.rerun()
                with right:
                    if st.button("👎", key=f"down_{index}", help=tr("not_helpful")):
                        record_feedback(st.session_state.feedback, index, "down")
                        st.rerun()
                with regenerate_col:
                    if st.button(tr("regenerate"), key=f"regenerate_{index}"):
                        user_position = next(
                            (
                                position
                                for position in range(index - 1, -1, -1)
                                if st.session_state.messages[position]["role"] == "user"
                            ),
                            None,
                        )
                        if user_position is not None:
                            user_message = st.session_state.messages[user_position]
                            resolved_question = user_message.get("resolved_question")
                            if resolved_question is None:
                                prior_context = next(
                                    (
                                        previous.get(
                                            "resolved_question", previous["content"]
                                        )
                                        for previous in reversed(
                                            st.session_state.messages[:user_position]
                                        )
                                        if previous["role"] == "user"
                                    ),
                                    None,
                                )
                                resolved_question = resolve_followup(
                                    user_message["content"], prior_context
                                )
                            ask_question(
                                user_message["content"],
                                regenerate=True,
                                resolved_question=resolved_question,
                                replace_index=index,
                            )
                            st.rerun()
                feedback = st.session_state.feedback.get(str(index))
                if feedback:
                    st.caption(tr("thanks_feedback"))

    typed_question = st.chat_input(tr("placeholder"))
    if typed_question:
        with st.spinner(tr("thinking")):
            ask_question(typed_question)
        st.rerun()

elif page == "Categories":
    st.title(tr("categories_title"))
    st.write(tr("categories_intro"))
    categories = available_categories(faqs)
    if not categories:
        st.info(tr("category_empty"))
    else:
        columns = st.columns(2)
        for index, category in enumerate(categories):
            with columns[index % 2]:
                label = CATEGORY_LABELS[st.session_state.language].get(category, category)
                if st.button(
                    f"📂 {label}",
                    key=f"category_{index}",
                    use_container_width=True,
                ):
                    st.session_state.selected_category = category

    selected = st.session_state.selected_category
    if selected and selected in categories:
        st.subheader(CATEGORY_LABELS[st.session_state.language].get(selected, selected))
        category_faqs = faqs_in_category(faqs, selected)
        for index, faq in enumerate(category_faqs):
            if st.button(faq.question, key=f"category_question_{selected}_{index}"):
                st.session_state.page = "Chat"
                ask_question(faq.question)
                st.rerun()

elif page == "Analytics":
    st.title(tr("analytics_title"))
    questions = most_asked_questions(st.session_state.asked_questions)
    if questions:
        st.bar_chart({"Questions asked": {question: count for question, count in questions}})
        for question, count in questions:
            st.write(f"**{count} ×** {question}")
    else:
        st.info(tr("analytics_empty"))
    feedback_counts = {
        "👍": sum(value == "up" for value in st.session_state.feedback.values()),
        "👎": sum(value == "down" for value in st.session_state.feedback.values()),
    }
    st.metric(tr("feedback_total"), sum(feedback_counts.values()))
    st.write(feedback_counts)

elif page == "Admin":
    st.title(tr("admin_title"))
    st.write(tr("admin_intro"))
    st.caption(tr("csv_format"))
    uploaded_file = st.file_uploader(tr("upload_csv"), type=["csv"])
    if uploaded_file:
        digest = hashlib.sha256(uploaded_file.getvalue()).hexdigest()
        if digest not in st.session_state.processed_uploads:
            try:
                imported = load_faq_csv(uploaded_file.getvalue(), filename=uploaded_file.name)
                st.session_state.uploaded_faqs.extend(imported)
                st.session_state.processed_uploads.add(digest)
                faqs = current_faqs()
                st.success(tr("upload_success").format(count=len(imported)))
            except (ValueError, UnicodeDecodeError) as error:
                st.error(tr("upload_error").format(error=str(error)))
        else:
            st.success(tr("already_uploaded"))
    st.metric(tr("faq_count"), len(faqs))
    if faqs:
        st.dataframe(
            [
                {"Question": faq.question, "Category": faq.category, "Source": faq.source}
                for faq in faqs
            ],
            use_container_width=True,
            hide_index=True,
        )
    try:
        app_url = st.secrets.get("APP_URL", "")
    except StreamlitSecretNotFoundError:
        app_url = ""
    if app_url:
        st.markdown(f"[{tr('deployed_app')}]({app_url})")
    else:
        st.caption(tr("deployment_unconfigured"))

elif page == "About":
    st.title(tr("about_title"))
    st.write(tr("about_text"))
    st.info(tr("about_grounding"))

elif page == "Help":
    st.title(tr("help_title"))
    for item in tr("help_items"):
        st.markdown(f"- {item}")
    st.caption(tr("help_grounding"))
