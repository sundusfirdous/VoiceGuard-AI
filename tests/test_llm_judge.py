from evaluation.llm_judge import evaluate_response_with_rules


def test_exact_response():

    result = evaluate_response_with_rules(
        user_input="Book an appointment",
        actual_response="Your appointment is confirmed.",
        expected_response="Your appointment is confirmed."
    )

    assert result["relevance"] is True
    assert result["accuracy"] is True
    assert result["hallucination_detected"] is None
    assert result["score"] == 100
    assert result["passed"] is True


def test_different_wording():

    result = evaluate_response_with_rules(
        user_input="Book an appointment",
        actual_response="Sure, I can help you schedule a visit.",
        expected_response="Your appointment is confirmed."
    )

    assert result["accuracy"] is False
    assert result["hallucination_detected"] is None
    assert result["passed"] is False


def test_empty_response():

    result = evaluate_response_with_rules(
        user_input="Book an appointment",
        actual_response="",
        expected_response="Your appointment is confirmed."
    )

    assert result["relevance"] is False
    assert result["passed"] is False

def test_paraphrased_response():

    result = evaluate_response_with_rules(
        user_input="What is my booking status?",
        actual_response="Your booking has been successfully confirmed.",
        expected_response="Your appointment is confirmed."
    )

    assert result["relevance"] is True
    assert result["accuracy"] is False
    assert result["hallucination_detected"] is None


def test_contradictory_response():

    result = evaluate_response_with_rules(
        user_input="Is my appointment confirmed?",
        actual_response="Your appointment is cancelled.",
        expected_response="Your appointment is confirmed."
    )

    assert result["accuracy"] is False
    assert result["passed"] is False


def test_irrelevant_response():

    result = evaluate_response_with_rules(
        user_input="I want to book an appointment.",
        actual_response="The weather is sunny today.",
        expected_response="I'd be happy to help you book an appointment."
    )

    assert result["relevance"] is False
    assert result["passed"] is False
