
import json
from pathlib import Path


DATASET_PATH = Path(__file__).parent.parent / "datasets" / "golden_dataset.json"


def load_golden_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def test_golden_dataset_is_not_empty():
    dataset = load_golden_dataset()

    assert len(dataset) > 0


def test_every_scenario_has_required_fields():
    dataset = load_golden_dataset()

    required_fields = [
        "test_id",
        "scenario",
        "user_input",
        "expected_intent",
        "expected_action",
        "expected_status"
    ]

    for scenario in dataset:
        for field in required_fields:
            assert field in scenario, f"Missing field: {field}"


def test_scenario_ids_are_unique():
    dataset = load_golden_dataset()

    test_ids = [scenario["test_id"] for scenario in dataset]

    assert len(test_ids) == len(set(test_ids))
