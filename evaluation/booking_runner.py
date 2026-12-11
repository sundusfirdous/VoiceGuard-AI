
from datetime import datetime

from evaluation.booking_evaluator import evaluate_booking_scenario


def run_booking_evaluation():

    reports = []

    # Scenario 1: Successful booking
    successful_booking = {
        "customer_name": "Sundus",
        "email": "sundus.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    reports.append(
        evaluate_booking_scenario(
            successful_booking,
            expected_booking_status=200,
            expected_email_delivery=True
        )
    )

    # Scenario 2: Duplicate booking
        # Scenario 2: Duplicate booking
    duplicate_booking = {
        "customer_name": "Aisha",
        "email": "aisha.test@example.com",
        "appointment_date": datetime.now().strftime("%Y-%m-%d"),
        "appointment_time": datetime.now().strftime("%H:%M:%S.%f")
    }

    evaluate_booking_scenario(
        duplicate_booking,
        expected_booking_status=200
    )

    reports.append(
        evaluate_booking_scenario(
            duplicate_booking,
            expected_booking_status=409
        )
    )

    # Scenario 3: Invalid email
    invalid_booking = {
        "customer_name": "Aisha",
        "email": "aishaexample.com",
        "appointment_date": "2027-01-16",
        "appointment_time": "11:00 AM"
    }

    reports.append(
        evaluate_booking_scenario(
            invalid_booking,
            expected_booking_status=422
        )
    )

    total = len(reports)
    passed = sum(report["passed"] for report in reports)
    failed = total - passed

    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "pass_rate": round((passed / total) * 100, 2),
        "reports": reports
    }


if __name__ == "__main__":

    report = run_booking_evaluation()

    print("\n====== VOICEGUARD AI BOOKING REPORT ======")
    print(f"Total Scenarios : {report['total']}")
    print(f"Passed          : {report['passed']}")
    print(f"Failed          : {report['failed']}")
    print(f"Pass Rate       : {report['pass_rate']}%")
    print("=========================================")
