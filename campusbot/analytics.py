"""In-memory, per-session question analytics."""

from collections import Counter


def most_asked_questions(questions: list[str], limit: int = 10) -> list[tuple[str, int]]:
    return Counter(question.strip() for question in questions if question.strip()).most_common(limit)
