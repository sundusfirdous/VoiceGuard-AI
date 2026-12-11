
import json
from pathlib import Path

from evaluation.evaluator import evaluate_conversation
from app.agent import process_customer_message


DATASET_PATH = (
    Path(__file__).parent.parent
    / "datasets"
    / "golden_dataset.json"
)


def test_evaluate_golden_scenarios():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    for scenario in dataset:

        # Execute the actual agent
        actual = process_customer_message(
            scenario["user_input"]
        )

        # Compare actual output with expected output
        result = evaluate_conversation(
            scenario,
            actual
        )

        assert result["passed"] is True, (
            f"Evaluation failed for {scenario['test_id']}: "
            f"{result}"
        )
