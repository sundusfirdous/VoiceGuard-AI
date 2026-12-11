from evaluation.semantic_evaluator import evaluate_semantic_similarity


def test_exact_match():

    result = evaluate_semantic_similarity(
        "Your appointment is confirmed.",
        "Your appointment is confirmed."
    )

    assert result["passed"] is True
    assert result["contradiction_detected"] is False


def test_similar_wording():

    result = evaluate_semantic_similarity(
        "Your booking is confirmed.",
        "Your appointment is confirmed."
    )

    assert result["passed"] is True


def test_contradictory_response():

    result = evaluate_semantic_similarity(
        "Your appointment is cancelled.",
        "Your appointment is confirmed."
    )

    assert result["contradiction_detected"] is True
    assert result["passed"] is False


def test_completely_different_response():

    result = evaluate_semantic_similarity(
        "The weather is sunny today.",
        "Your appointment is confirmed."
    )

    assert result["passed"] is False