
def evaluate_response_with_rules(
    user_input,
    actual_response,
    expected_response
):

    actual = actual_response.strip().lower()
    expected = expected_response.strip().lower()
    user_input = user_input.strip().lower()

    accuracy = actual == expected

    # Identify the topic of the customer's question
    if "book" in user_input or "appointment" in user_input:
        relevant_keywords = [
            "appointment", "book", "booking", "schedule"
        ]

    elif "cancel" in user_input:
        relevant_keywords = [
            "cancel", "cancellation", "appointment"
        ]

    elif "available" in user_input or "availability" in user_input:
        relevant_keywords = [
            "available", "availability", "slots", "appointment"
        ]

    else:
        relevant_keywords = []

    # Check whether the response contains a relevant keyword
    relevance = (
        len(actual) > 0
        and len(user_input) > 0
        and any(word in actual for word in relevant_keywords)
    )

    # Hallucination detection is not implemented yet
    hallucination = None

    score = (
        int(relevance) * 50
        + int(accuracy) * 50
    )

    return {
        "relevance": relevance,
        "accuracy": accuracy,
        "hallucination_detected": hallucination,
        "score": score,
        "passed": relevance and accuracy
    }
