"""Small rule-based intent detection for English, Hindi, and Marathi."""

import re

from campusbot.multilingual import COLLEGE_TERMS


GREETINGS = (
    "hello", "hi", "hey", "good morning", "good afternoon", "good evening",
    "नमस्ते", "नमस्कार", "हॅलो",
)
FAREWELLS = (
    "bye", "goodbye", "see you", "thank you", "thanks", "धन्यवाद", "शुभेच्छा",
    "पुन्हा भेटू", "आभारी आहे",
)
SMALL_TALK = (
    "how are you", "what can you do", "who are you", "तुम कैसे हो",
    "तुम्ही कसे आहात", "तू काय करू शकतोस", "आप कौन हैं", "तुम कौन हो",
    "तुम्ही कोण आहात",
)
OUT_OF_SCOPE = (
    "weather", "stock price", "recipe", "write me a poem",
    "मौसम", "रेसिपी", "हवामान",
)
FOLLOWUP_PATTERNS = (
    r"^(and|what about|how about)\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday|weekend|there|that|those|it)\b",
    r"^(tell me more|more details|and then|what else|why|when|where|how much)\b",
    r"^(और|और बताएं|उसके बारे में|वहाँ|वह|अधिक जानकारी)",
    r"^(आणि|आणखी सांगा|त्याबद्दल|तिथे|ते|अधिक माहिती)",
)
FOLLOWUP_FRAGMENTS = (
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
    "sunday", "weekend", "there", "that", "those", "it",
    "सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार",
    "तिथे", "त्याबद्दल", "सोमवारी", "मंगळवारी", "बुधवारी", "गुरुवारी",
    "शुक्रवारी", "शनिवारी", "रविवारी",
)


def _is_standalone_phrase(text: str, phrases: tuple[str, ...]) -> bool:
    normalized = re.sub(r"[^\w\s]", "", text.casefold()).strip()
    return any(normalized == phrase.casefold() for phrase in phrases)


def _contains_college_term(text: str) -> bool:
    for term in COLLEGE_TERMS:
        normalized_term = term.casefold()
        if normalized_term.isascii():
            if re.search(rf"(?<!\w){re.escape(normalized_term)}(?!\w)", text):
                return True
        elif normalized_term in text:
            return True
    return False


def is_followup(text: str) -> bool:
    normalized = re.sub(r"[^\w\s]", "", text.casefold()).strip()
    if any(re.search(pattern, normalized) for pattern in FOLLOWUP_PATTERNS):
        return True
    return normalized in FOLLOWUP_FRAGMENTS


def detect_intent(text: str) -> str:
    normalized = text.casefold().strip()
    if not normalized:
        return "out_of_scope"
    if is_followup(normalized):
        return "followup"
    if _is_standalone_phrase(normalized, GREETINGS):
        return "greeting"
    if _is_standalone_phrase(normalized, FAREWELLS):
        return "farewell"
    if _is_standalone_phrase(normalized, SMALL_TALK):
        return "small_talk"
    if _is_standalone_phrase(normalized, OUT_OF_SCOPE):
        return "out_of_scope"
    if _contains_college_term(normalized):
        return "faq"
    return "out_of_scope"
