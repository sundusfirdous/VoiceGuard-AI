
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app.agent import process_customer_message

def test_booking_intent():

    result = process_customer_message(
        "I want to book an appointment"
    )

    assert result["intent"] == "book_appointment"
    assert result["action"] == "create_appointment"
    assert result["status"] == "awaiting_customer_details"


def test_availability_intent():

    result = process_customer_message(
        "Are any slots available?"
    )

    assert result["intent"] == "check_availability"
    assert result["action"] == "check_appointment_slots"


def test_cancellation_intent():

    result = process_customer_message(
        "I want to cancel my appointment"
    )

    assert result["intent"] == "cancel_appointment"
    assert result["action"] == "cancel_appointment"


def test_general_query():

    result = process_customer_message(
        "What is your address?"
    )

    assert result["intent"] == "general_query"
    assert result["action"] == "no_booking"
