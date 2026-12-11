
from datetime import datetime, timedelta

from evaluation.booking_evaluator import evaluate_booking_scenario
from app.booking import appointments


def test_successful_booking_evaluation():

    appointments.clear()

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    result = evaluate_booking_scenario(
        customer_details,
        expected_booking_status=200,
        expected_email_delivery=True
    )

    assert result["passed"] is True
    assert result["checks"]["booking_status"] is True
    assert result["checks"]["email_delivery"] is True


def test_duplicate_booking_evaluation():

    appointments.clear()
    appointment = datetime.now()

    customer_details = {
        "customer_name": "Aisha",
        "email": "aisha.test@example.com",
        "appointment_date": (appointment + timedelta(days=30)).strftime("%Y-%m-%d"),
        "appointment_time": appointment.strftime("%H:%M:%S.%f"),
    }

    # First booking should succeed
    first_result = evaluate_booking_scenario(
        customer_details,
        expected_booking_status=200
    )

    # Second booking should be rejected
    second_result = evaluate_booking_scenario(
        customer_details,
        expected_booking_status=409
    )
    print("\nFIRST BOOKING RESULT:", first_result)
    print("\nSECOND BOOKING RESULT:", second_result)

    assert first_result["passed"] is True
    assert second_result["passed"] is True
    assert second_result["booking_status_code"] == 409



def test_invalid_email_booking_evaluation():

    appointments.clear()

    customer_details = {
        "customer_name": "Aisha",
        "email": "aishaexample.com",
        "appointment_date": "2027-01-16",
        "appointment_time": "11:00 AM"
    }

    result = evaluate_booking_scenario(
        customer_details,
        expected_booking_status=422
    )

    assert result["passed"] is True
    assert result["booking_status_code"] == 422
