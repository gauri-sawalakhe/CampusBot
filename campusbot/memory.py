"""Per-Streamlit-session context helpers for incomplete follow-up questions."""

from campusbot.intent_detection import is_followup


def resolve_followup(question: str, previous_question: str | None) -> str:
    if previous_question and is_followup(question):
        return f"{previous_question} {question}"
    return question
