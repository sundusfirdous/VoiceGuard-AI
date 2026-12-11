
import json
from pathlib import Path

from app.agent import process_customer_message
from evaluation.evaluator import evaluate_conversation


DATASET_PATH = (
    Path(__file__).parent.parent
    / "datasets"
    / "golden_dataset.json"
)


def run_golden_dataset():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    reports = []

    for scenario in dataset:

        actual = process_customer_message(
            scenario["user_input"]
        )

        result = evaluate_conversation(
            scenario,
            actual
        )

        reports.append(result)

    total = len(reports)
    passed = sum(report["passed"] for report in reports)
    failed = total - passed

    pass_rate = (passed / total * 100) if total else 0

    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "pass_rate": round(pass_rate, 2),
        "reports": reports
    }


if __name__ == "__main__":

    report = run_golden_dataset()

    print("\n========== VOICEGUARD AI ==========")
    print("       GOLDEN DATASET REPORT")
    print("===================================")

    print(f"Total Scenarios : {report['total']}")
    print(f"Passed          : {report['passed']}")
    print(f"Failed          : {report['failed']}")
    print(f"Pass Rate       : {report['pass_rate']}%")

    print("\n---------- SCENARIO DETAILS ----------")

    for item in report["reports"]:

        status = "PASS" if item["passed"] else "FAIL"

        print(
            f"{item['test_id']} | "
            f"{status} | "
            f"Score: {item['score']}%"
        )

    print("===================================")
