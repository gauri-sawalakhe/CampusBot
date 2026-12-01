"""Session-local feedback helpers."""


def record_feedback(feedback: dict[str, str], message_index: int, rating: str) -> None:
    if rating not in {"up", "down"}:
        raise ValueError("rating must be 'up' or 'down'")
    feedback[str(message_index)] = rating
