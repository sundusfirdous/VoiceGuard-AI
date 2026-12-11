import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.booking import appointments

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_appointments():
    appointments.clear()


def test_successful_booking():
    payload = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2026-12-11",
        "appointment_time": "11:00 AM"
    }

    response = client.post("/appointments", json=payload)

    assert response.status_code == 200
    assert response.json()["status"] == "confirmed"
    assert response.json()["customer_name"] == "Sundus"


def test_duplicate_booking():
    payload = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2026-12-11",
        "appointment_time": "11:00 AM"
    }

    client.post("/appointments", json=payload)
    response = client.post("/appointments", json=payload)

    assert response.status_code == 409
    assert response.json()["detail"] == "This appointment slot is already booked"


def test_missing_email():
    payload = {
        "customer_name": "Sundus",
        "appointment_date": "2026-12-11",
        "appointment_time": "11:00 AM"
    }

    response = client.post("/appointments", json=payload)

    assert response.status_code == 422


def test_invalid_email():
    payload = {
        "customer_name": "Aisha",
        "email": "aishaexample.com",
        "appointment_date": "2026-12-14",
        "appointment_time": "11:00 AM"
    }

    response = client.post("/appointments", json=payload)

    assert response.status_code == 422
