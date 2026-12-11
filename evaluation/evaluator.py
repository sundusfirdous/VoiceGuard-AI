
def evaluate_conversation(expected, actual):

    results = {
        "intent_match": (
            expected["expected_intent"] == actual["intent"]
        ),
        "action_match": (
            expected["expected_action"] == actual["action"]
        ),
        "status_match": (
            expected["expected_status"] == actual["status"]
        )
    }

    total_checks = len(results)
    passed_checks = sum(results.values())

    score = (passed_checks / total_checks) * 100

    return {
        "test_id": expected.get("test_id", "UNKNOWN"),
        "scenario": expected.get("scenario", "Unknown scenario"),
        "results": results,
        "passed_checks": passed_checks,
        "total_checks": total_checks,
        "score": round(score, 2),
        "passed": passed_checks == total_checks
    }
