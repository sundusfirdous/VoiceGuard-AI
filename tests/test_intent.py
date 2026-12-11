
import pytest

from app.intent import recognize_intent


@pytest.mark.parametrize(
    "user_input, expected_intent",
    [
        ("I want to book an appointment", "book_appointment"),
        ("Are any slots available?", "check_availability"),
        ("I want to cancel my appointment", "cancel_appointment"),
        ("What is your address?", "general_query"),
    ]
)
def test_intent_recognition(user_input, expected_intent):

    actual_intent = recognize_intent(user_input)

    assert actual_intent == expected_intent
