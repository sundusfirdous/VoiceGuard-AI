
import httpx
from app.email_service import generate_confirmation_email
from app.intent import recognize_intent
from app.email_sender import send_email

API_BASE_URL = "http://127.0.0.1:8000"


def process_customer_message(user_input: str):

    intent = recognize_intent(user_input)
  
    if intent == "book_appointment":
        return {
            "intent": intent,
            "action": "create_appointment",
            "status": "awaiting_customer_details"
        }

    elif intent == "check_availability":
        return {
            "intent": intent,
            "action": "check_appointment_slots",
            "status": "availability_check_required"
        }

    elif intent == "cancel_appointment":
        return {
            "intent": intent,
            "action": "cancel_appointment",
            "status": "awaiting_appointment_id"
        }

    else:
        return {
            "intent": intent,
            "action": "no_booking",
            "status": "general_response_required"
        }
    

def generate_agent_response(user_input: str):

    result = process_customer_message(user_input)

    if result["intent"] == "book_appointment":
        return "I'd be happy to help you book an appointment. Please share your details."

    elif result["intent"] == "check_availability":
        return "I'll help you check the available appointment slots."

    elif result["intent"] == "cancel_appointment":
        return "I can help cancel your appointment. Please share your appointment ID."

    else:
        return "I'm here to help with your appointment-related questions."
    

def execute_booking(customer_details: dict):

    try:
        response = httpx.post(
            f"{API_BASE_URL}/appointments",
            json=customer_details,
            timeout=10
        )

        return {
            "status_code": response.status_code,
            "response": response.json()
        }

    except httpx.ConnectError:
        return {
            "status_code": 503,
            "response": {
                "error": "Booking service is unavailable"
            }
        }

    except httpx.TimeoutException:
        return {
            "status_code": 504,
            "response": {
                "error": "Booking request timed out"
            }
        }



def book_and_notify(customer_details: dict):

    booking_result = execute_booking(customer_details)

    if booking_result["status_code"] != 200:
        return {
            "booking": booking_result,
            "email": None,
            "email_delivery": None
        }

    email_result = generate_confirmation_email(
        booking_result["response"]
    )

    delivery_result = send_email(email_result)

    return {
        "booking": booking_result,
        "email": email_result,
        "email_delivery": delivery_result
    }


