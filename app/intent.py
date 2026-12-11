

def recognize_intent(user_input: str):

    text = user_input.lower()

    # Cancellation must be checked first
    if "cancel" in text:
        return "cancel_appointment"

    elif "available" in text or "availability" in text:
        return "check_availability"

    elif "book" in text or "appointment" in text:
        return "book_appointment"

    else:
        return "general_query"

