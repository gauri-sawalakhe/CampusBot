"""CSV FAQ loading and transparent lightweight retrieval."""

import csv
import io
import math
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from campusbot.multilingual import CONCEPTS


STOP_WORDS = {
    "what", "are", "the", "is", "a", "an", "of", "in", "on", "at", "for", "to",
    "and", "about", "me", "tell", "please", "का", "की", "के", "क्या", "है", "में",
    "कहाँ", "मुझे", "बताएं", "और", "काय", "आहे", "आहेत", "मला", "ची", "चे", "चा",
}

CATEGORY_ALIASES = {
    "Examinations": ("examination", "exam", "test", "परीक्षा"),
    "Library": ("library", "libraries", "ग्रंथालय", "पुस्तकालय", "वाचनालय"),
    "Fees": ("fee", "fees", "tuition", "शुल्क", "फीस", "फी"),
    "Hostel": ("hostel", "dorm", "वसतिगृह", "छात्रावास"),
    "Transportation": ("transport", "transportation", "bus", "वाहतूक", "परिवहन"),
    "Placements": ("placement", "job", "नोकरी", "प्लेसमेंट"),
    "Admissions": ("admission", "प्रवेश", "दाखिला"),
    "Scholarships": ("scholarship", "शिष्यवृत्ती", "छात्रवृत्ती"),
    "Attendance": ("attendance", "उपस्थिती", "हजेरी", "उपस्थिति"),
    "ID Cards": ("identity", "id card", "ओळखपत्र", "पहचान पत्र"),
    "Clubs": ("club", "क्लब", "मंडळ"),
    "Canteen": ("canteen", "cafe", "cafeteria", "कॅन्टीन", "कैंटीन"),
    "College Rules": ("rule", "policy", "नियम"),
    "Holidays": ("holiday", "vacation", "सुट्टी", "छुट्टी"),
}


@dataclass(frozen=True)
class FAQ:
    question: str
    answer: str
    category: str = "General"
    source: str = "FAQ dataset"


@dataclass(frozen=True)
class FAQMatch:
    faq: FAQ
    score: float
    matched_terms: tuple[str, ...]


def load_faq_csv(content: bytes, filename: str = "FAQ CSV") -> list[FAQ]:
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise UnicodeDecodeError(
            error.encoding, error.object, error.start, error.end,
            f"{filename} must be a UTF-8 encoded CSV.",
        ) from error
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames:
        raise ValueError("CSV is empty or has no header row.")
    normalized = {name.strip().casefold(): name for name in reader.fieldnames if name}
    if "question" not in normalized or "answer" not in normalized:
        raise ValueError("CSV must include question and answer columns.")

    result = []
    for line_number, row in enumerate(reader, start=2):
        question = (row.get(normalized["question"]) or "").strip()
        answer = (row.get(normalized["answer"]) or "").strip()
        if not question and not answer:
            continue
        if not question or not answer:
            raise ValueError(f"Row {line_number} must have both question and answer.")
        category_key = normalized.get("category")
        source_key = normalized.get("source") or normalized.get("source_info")
        category = (row.get(category_key) or "").strip() if category_key else ""
        source = (row.get(source_key) or "").strip() if source_key else ""
        result.append(
            FAQ(
                question=question,
                answer=answer,
                category=category or "General",
                source=source or filename,
            )
        )
    if not result:
        raise ValueError("CSV contains no FAQ rows.")
    return result


def load_local_faqs(directory: Path) -> list[FAQ]:
    if not directory.exists():
        return []
    faqs = []
    for path in sorted(directory.glob("*.csv")):
        faqs.extend(load_faq_csv(path.read_bytes(), filename=path.name))
    return faqs


def canonical_category(category: str) -> str:
    normalized = category.strip().casefold()
    for canonical, aliases in CATEGORY_ALIASES.items():
        if normalized == canonical.casefold():
            return canonical
        for alias in aliases:
            candidate = alias.casefold()
            if candidate.isascii():
                if re.search(rf"(?<!\w){re.escape(candidate)}(?!\w)", normalized):
                    return canonical
            elif candidate in normalized:
                return canonical
    return category.strip() or "General"


def available_categories(faqs: Iterable[FAQ]) -> list[str]:
    categories = dict.fromkeys(canonical_category(faq.category) for faq in faqs)
    preferred_order = list(CATEGORY_ALIASES)
    known = [category for category in preferred_order if category in categories]
    custom = sorted(category for category in categories if category not in CATEGORY_ALIASES)
    return known + custom


def faqs_in_category(faqs: Iterable[FAQ], category: str) -> list[FAQ]:
    return [faq for faq in faqs if canonical_category(faq.category) == category]


def _tokens(text: str) -> set[str]:
    normalized = text.casefold()
    tokens = {
        token
        for token in re.findall(r"[^\W_]+", normalized, flags=re.UNICODE)
        if len(token) > 1 and token not in STOP_WORDS
    }
    for concept in CONCEPTS:
        matched_aliases = set()
        for alias in concept:
            if alias.isascii():
                found = re.search(rf"(?<!\w){re.escape(alias.casefold())}(?!\w)", normalized)
            else:
                found = alias.casefold() in normalized
            if found:
                matched_aliases.update(re.findall(r"[^\W_]+", alias.casefold(), flags=re.UNICODE))
        if matched_aliases:
            canonical = next(
                (
                    alias.casefold()
                    for alias in concept
                    if re.fullmatch(r"[a-z]+", alias.casefold())
                ),
                None,
            )
            tokens.difference_update(matched_aliases)
            if canonical:
                tokens.add(canonical)
    return tokens


def retrieve_faq(query: str, faqs: Iterable[FAQ], minimum_score: float = 0.12) -> FAQMatch | None:
    if not 0 <= minimum_score <= 1:
        raise ValueError("minimum_score must be between 0 and 1.")
    query_tokens = _tokens(query)
    if not query_tokens:
        return None

    documents = list(faqs)
    if not documents:
        return None
    doc_tokens = [_tokens(f"{faq.question} {faq.category}") for faq in documents]
    document_frequency = {
        term: sum(term in terms for terms in doc_tokens)
        for term in query_tokens
    }
    weighted_query = {
        term: 1 + math.log((len(documents) + 1) / (document_frequency[term] + 1))
        for term in query_tokens
    }

    best = None
    for faq, terms in zip(documents, doc_tokens):
        matched = query_tokens & terms
        if not matched:
            continue
        weighted_match = sum(weighted_query[term] for term in matched)
        score = weighted_match / sum(weighted_query.values())
        if best is None or score > best.score:
            best = FAQMatch(faq, score, tuple(sorted(matched)))
    return best if best and best.score >= minimum_score else None
