
from evaluation.local_llm_judge import evaluate_with_llm_judge


def test_llm_judge_detects_wrong_booking_status():

    result = evaluate_with_llm_judge(
        user_input="Is my appointment confirmed?",
        actual_response="Your appointment is cancelled.",
        expected_response="Your appointment is confirmed."
    )

    print("\nLLM Judge Result:", result)

    assert result["contradiction"] is True
    assert result["accuracy"] is False


def test_llm_judge_accepts_correct_response():

    result = evaluate_with_llm_judge(
        user_input="Is my appointment confirmed?",
        actual_response="Your appointment is confirmed.",
        expected_response="Your appointment is confirmed."
    )

    print("\nLLM Judge Result:", result)

    assert result["accuracy"] is True
    assert result["contradiction"] is False
    assert result["score"] >= 80


def test_llm_judge_detects_unsupported_claim():

    result = evaluate_with_llm_judge(
        user_input="What is my appointment status?",
        actual_response="Your appointment is confirmed and your doctor is Dr. Smith.",
        expected_response="Your appointment is confirmed."
    )

    print("\nLLM Judge Result:", result)

    assert result["hallucination"] is True
