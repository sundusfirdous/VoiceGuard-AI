
import json
from pathlib import Path

from fastapi.testclient import TestClient
from app.main import app
from app.booking import appointments

client = TestClient(app)

DATASET_PATH = (
    Path(__file__).parent.parent
    / "datasets"
    / "golden_dataset.json"
)


def load_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def test_golden_booking_scenario():
    appointments.clear()

    dataset = load_dataset()

    scenario = next(
        item for item in dataset
        if item["test_id"] == "VD001"
    )

    payload = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": "2026-12-11",
        "appointment_time": "10:00 AM"
    }

    response = client.post("/appointments", json=payload)

    assert response.status_code == 200
    assert response.json()["status"] == "confirmed"
