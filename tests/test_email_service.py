
from app.email_service import generate_confirmation_email


def test_confirmation_email_generation():

    appointment = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2027-01-22",
        "appointment_time": "10:00 AM"
    }

    email = generate_confirmation_email(appointment)

    assert email["to"] == "sundus.test@example.com"
    assert email["subject"] == "Your Appointment is Confirmed"
    assert "Sundus" in email["body"]
    assert "2027-01-22" in email["body"]
    assert "10:00 AM" in email["body"]
    assert "confirmed" in email["body"].lower()


import pytest


def test_confirmation_email_rejects_missing_email():

    appointment = {
        "customer_name": "Sundus",
        "appointment_date": "2027-01-22",
        "appointment_time": "10:00 AM"
    }

    with pytest.raises(ValueError, match="Missing required field: email"):
        generate_confirmation_email(appointment)


@pytest.mark.parametrize(
    "missing_field",
    ["customer_name", "appointment_date", "appointment_time"]
)
def test_confirmation_email_rejects_missing_required_fields(missing_field):

    appointment = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2027-01-22",
        "appointment_time": "10:00 AM"
    }

    appointment.pop(missing_field)

    with pytest.raises(
        ValueError,
        match=f"Missing required field: {missing_field}"
    ):
        generate_confirmation_email(appointment)
