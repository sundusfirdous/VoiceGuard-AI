
from app.agent import book_and_notify


def evaluate_booking_scenario(
    customer_details,
    expected_booking_status,
    expected_email_delivery=None
):

    result = book_and_notify(customer_details)

    booking_status = result["booking"]["status_code"]

    booking_passed = (
        booking_status == expected_booking_status
    )

    email_delivery_passed = None

    if expected_email_delivery is not None:

        delivery = result["email_delivery"]

        email_delivery_passed = (
            delivery is not None
            and delivery["success"] == expected_email_delivery
        )

    checks = {
        "booking_status": booking_passed
    }

    if email_delivery_passed is not None:
        checks["email_delivery"] = email_delivery_passed

    passed = all(checks.values())

    return {
        "scenario": "Booking Workflow Evaluation",
        "booking_status_code": booking_status,
        "checks": checks,
        "passed": passed
    }
