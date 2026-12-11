import json
from pathlib import Path
from evaluation.llm_judge import evaluate_response_with_rules
from app.agent import generate_agent_response


def run_response_evaluation():

    dataset_path = Path("datasets/response_dataset.json")

    with open(dataset_path, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    reports = []

    for item in dataset:

        # Temporary sample response for evaluator testing
        actual_response = generate_agent_response(
    item["user_input"]
)
        print(item["test_id"], ":", actual_response)

        result = evaluate_response_with_rules(
            user_input=item["user_input"],
            actual_response=actual_response,
            expected_response=item["expected_response"]
        )

        result["test_id"] = item["test_id"]
        reports.append(result)

    total = len(reports)
    passed = sum(item["passed"] for item in reports)

    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round((passed / total) * 100, 2),
        "reports": reports
    }


if __name__ == "__main__":
    print(run_response_evaluation())