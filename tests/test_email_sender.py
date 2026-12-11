import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.email_sender import send_email

def test_successful_email_delivery():

    email_data = {
        "to": "sundus.test@example.com",
        "subject": "Appointment Confirmed",
        "body": "Your appointment is confirmed."
    }

    result = send_email(email_data)

    assert result["success"] is True
    assert result["status"] == "sent"
    assert result["recipient"] == "sundus.test@example.com"


def test_email_delivery_rejects_missing_recipient():

    email_data = {
        "subject": "Appointment Confirmed",
        "body": "Your appointment is confirmed."
    }

    result = send_email(email_data)

    assert result["success"] is False
    assert result["message"] == "Invalid or missing recipient email"


def test_email_delivery_rejects_invalid_recipient():

    email_data = {
        "to": "invalid-email",
        "subject": "Appointment Confirmed",
        "body": "Your appointment is confirmed."
    }

    result = send_email(email_data)

    assert result["success"] is False
    assert result["message"] == "Invalid or missing recipient email"
