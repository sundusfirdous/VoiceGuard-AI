
import json
from pathlib import Path

from app.intent import recognize_intent


DATASET_PATH = (
    Path(__file__).parent.parent
    / "datasets"
    / "golden_dataset.json"
)


def load_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def test_golden_dataset_intent_recognition():

    dataset = load_dataset()

    for scenario in dataset:
        actual_intent = recognize_intent(
            scenario["user_input"]
        )

        expected_intent = scenario["expected_intent"]

        assert actual_intent == expected_intent, (
            f"Scenario {scenario['test_id']} failed. "
            f"Expected: {expected_intent}, "
            f"Actual: {actual_intent}"
        )
