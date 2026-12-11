
from evaluation.evaluator import evaluate_conversation


def test_perfect_evaluation():

    expected = {
        "expected_intent": "book_appointment",
        "expected_action": "create_appointment",
        "expected_status": "confirmed"
    }

    actual = {
        "intent": "book_appointment",
        "action": "create_appointment",
        "status": "confirmed"
    }

    result = evaluate_conversation(expected, actual)

    assert result["score"] == 100.0
    assert result["passed"] is True


def test_incorrect_intent():

    expected = {
        "expected_intent": "book_appointment",
        "expected_action": "create_appointment",
        "expected_status": "confirmed"
    }

    actual = {
        "intent": "cancel_appointment",
        "action": "create_appointment",
        "status": "confirmed"
    }

    result = evaluate_conversation(expected, actual)

    assert result["score"] == 66.67
    assert result["passed"] is False
