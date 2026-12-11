from difflib import SequenceMatcher
import re

CONTRADICTION_GROUPS = [
    {"confirmed", "cancelled"},
    {"approved", "rejected"},
    {"success", "failure"},
    {"available", "unavailable"},
    {"booked", "unbooked"}
]


def has_contradiction(actual, expected):

    actual_words = set(re.findall(r"\b\w+\b", actual.lower()))
    expected_words = set(re.findall(r"\b\w+\b", expected.lower()))

    for group in CONTRADICTION_GROUPS:

        actual_conflicts = actual_words.intersection(group)
        expected_conflicts = expected_words.intersection(group)

        if actual_conflicts and expected_conflicts:
            if actual_conflicts != expected_conflicts:
                return True

    return False


def evaluate_semantic_similarity(
    actual_response,
    expected_response
):

    actual = actual_response.strip().lower()
    expected = expected_response.strip().lower()

    similarity = SequenceMatcher(
        None,
        actual,
        expected
    ).ratio()

    contradiction = has_contradiction(actual, expected)

    score = round(similarity * 100, 2)

    return {
        "similarity_score": score,
        "contradiction_detected": contradiction,
        "passed": score >= 70 and not contradiction
    }