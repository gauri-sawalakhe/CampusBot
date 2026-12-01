import pytest

from campusbot.analytics import most_asked_questions
from campusbot.faq import (
    FAQ,
    available_categories,
    faqs_in_category,
    load_faq_csv,
    retrieve_faq,
)
from campusbot.feedback import record_feedback
from campusbot.intent_detection import detect_intent
from campusbot.memory import resolve_followup
from campusbot.multilingual import detect_language, expand_multilingual_query


def test_faq_csv_validates_required_columns_and_reads_source():
    records = load_faq_csv(
        b"question,answer,category,source\nLibrary hours,See notice,Library,Handbook"
    )
    assert records == [FAQ("Library hours", "See notice", "Library", "Handbook")]


@pytest.mark.parametrize(
    ("content", "message"),
    [
        (b"question,category\nLibrary hours,Library", "question and answer"),
        (b"question,answer\nLibrary hours,", "Row 2"),
    ],
)
def test_faq_csv_rejects_missing_columns_and_incomplete_rows(content, message):
    with pytest.raises(ValueError, match=message):
        load_faq_csv(content)


def test_faq_retrieval_returns_actual_match_and_rejects_unrelated_query():
    entries = [FAQ("Library opening hours", "Check the official notice.", "Library")]
    match = retrieve_faq("What are the library hours?", entries)
    assert match is not None
    assert match.faq.answer == "Check the official notice."
    assert retrieve_faq("weather forecast", entries) is None


def test_category_explorer_uses_only_loaded_categories_and_groups_translations():
    entries = [
        FAQ("Library hours", "See notice.", "Library"),
        FAQ("Library access", "See policy.", "ग्रंथालय"),
        FAQ("Exam dates", "See calendar.", "Examinations"),
        FAQ("Registrar contact", "See directory.", "Registrar"),
    ]
    assert available_categories(entries) == ["Examinations", "Library", "Registrar"]
    assert [faq.question for faq in faqs_in_category(entries, "Library")] == [
        "Library hours",
        "Library access",
    ]


def test_custom_faq_topics_remain_searchable_without_a_known_intent_term():
    entry = FAQ(
        "How do I contact the registrar?",
        "Use the official registrar directory.",
        "Registrar",
        "Student services",
    )
    assert detect_intent(entry.question) == "out_of_scope"
    match = retrieve_faq(entry.question, [entry])
    assert match is not None
    assert match.faq.answer == entry.answer


def test_faq_retrieval_matches_translated_question_topic():
    from campusbot.multilingual import expand_multilingual_query

    entries = [FAQ("ग्रंथालयाची वेळ काय आहे?", "सूचना पहा.", "ग्रंथालय")]
    match = retrieve_faq(expand_multilingual_query("What are the library hours?"), entries)
    assert match is not None
    assert match.faq.answer == "सूचना पहा."


def test_intents_cover_conversation_and_out_of_scope():
    assert detect_intent("Hello!") == "greeting"
    assert detect_intent("What can you do?") == "small_talk"
    assert detect_intent("weather forecast") == "out_of_scope"
    assert detect_intent("library timings") == "faq"
    assert detect_intent("Hello, what are the library timings?") == "faq"
    assert detect_intent("What is the college attendance policy?") == "faq"
    assert detect_intent("और रविवार?") == "followup"


def test_followup_uses_prior_question_and_translates_topic_terms():
    query = resolve_followup("And Sunday?", "What are library timings?")
    assert "library timings" in query
    chained_query = resolve_followup("What about Monday?", query)
    assert "library timings" in chained_query
    assert "Sunday" in chained_query
    expanded = expand_multilingual_query("ग्रंथालयाची वेळ काय आहे?")
    assert "library" in expanded
    assert "ग्रंथालय" in expand_multilingual_query("library timings")
    assert detect_language("ग्रंथालयाची वेळ काय आहे?") == "Marathi"
    assert detect_language("पुस्तकालय का समय क्या है?") == "Hindi"
    assert "timing" not in expand_multilingual_query("sometimes")
    assert "policy" in expand_multilingual_query("college rules")


def test_session_analytics_and_feedback():
    assert most_asked_questions(["fees", "library", "fees"]) == [
        ("fees", 2),
        ("library", 1),
    ]
    feedback = {}
    record_feedback(feedback, 3, "up")
    assert feedback == {"3": "up"}
