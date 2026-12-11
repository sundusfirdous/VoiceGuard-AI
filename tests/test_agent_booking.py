import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from datetime import datetime
from unittest.mock import patch

import httpx

from app.agent import execute_booking, book_and_notify
from app.booking import appointments

def test_agent_executes_booking():

    appointments.clear()

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    result = execute_booking(customer_details)

    assert result["status_code"] == 200
    assert result["response"]["customer_name"] == "Sundus"
    assert result["response"]["status"] == "confirmed"



def test_agent_duplicate_booking():

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2027-01-15",
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    first_result = execute_booking(customer_details)
    second_result = execute_booking(customer_details)

    assert first_result["status_code"] == 200
    assert second_result["status_code"] == 409



def test_agent_invalid_booking():

    appointments.clear()

    customer_details = {
        "customer_name": "Sundus",
        "appointment_date": "2026-12-12",
        "appointment_time": "02:00 PM"
    }

    result = execute_booking(customer_details)

    assert result["status_code"] == 422


def test_agent_handles_server_unavailable():

    with patch(
        "app.agent.httpx.post",
        side_effect=httpx.ConnectError("Server unavailable")
    ):

        result = execute_booking({
            "customer_name": "Sundus",
            "email": "sundus.test@example.com",
            "appointment_date": "2027-01-20",
            "appointment_time": "10:00 AM"
        })

    assert result["status_code"] == 503
    assert result["response"]["error"] == "Booking service is unavailable"


def test_agent_handles_request_timeout():

    with patch(
        "app.agent.httpx.post",
        side_effect=httpx.TimeoutException("Request timed out")
    ):

        result = execute_booking({
            "customer_name": "Sundus",
            "email": "sundus.test@example.com",
            "appointment_date": "2027-01-21",
            "appointment_time": "11:00 AM"
        })

    assert result["status_code"] == 504
    assert result["response"]["error"] == "Booking request timed out"


def test_booking_generates_confirmation_email():

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    result = book_and_notify(customer_details)

    assert result["booking"]["status_code"] == 200

    assert result["email"]["to"] == "sundus.test@example.com"

    assert result["email"]["subject"] == "Your Appointment is Confirmed"

    assert "Sundus" in result["email"]["body"]

    assert customer_details["appointment_date"] in result["email"]["body"]


def test_no_email_when_booking_fails():

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2027-02-16",
        "appointment_time": "10:00 AM"
    }

    with patch(
        "app.agent.execute_booking",
        return_value={
            "status_code": 409,
            "response": {
                "detail": "This appointment slot is already booked"
            }
        }
    ):

        with patch(
            "app.agent.generate_confirmation_email"
        ) as mock_email:

            result = book_and_notify(customer_details)

    assert result["booking"]["status_code"] == 409
    assert result["email"] is None

    mock_email.assert_not_called()


def test_booking_generates_and_delivers_email():

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    result = book_and_notify(customer_details)

    assert result["booking"]["status_code"] == 200

    assert result["email"]["to"] == "sundus.test@example.com"

    assert result["email_delivery"]["success"] is True

    assert result["email_delivery"]["status"] == "sent"

    assert result["email_delivery"]["recipient"] == "sundus.test@example.com"


def test_booking_succeeds_when_email_delivery_fails():

    customer_details = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    with patch(
        "app.agent.send_email",
        return_value={
            "success": False,
            "status": "failed",
            "message": "Email service unavailable"
        }
    ):

        result = book_and_notify(customer_details)

    assert result["booking"]["status_code"] == 200
    assert result["email"] is not None
    assert result["email_delivery"]["success"] is False
    assert result["email_delivery"]["status"] == "failed"
