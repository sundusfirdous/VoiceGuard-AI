
def generate_confirmation_email(appointment):

    required_fields = [
        "customer_name",
        "email",
        "appointment_date",
        "appointment_time"
    ]

    for field in required_fields:
        if not appointment.get(field):
            raise ValueError(f"Missing required field: {field}")

    customer_name = appointment["customer_name"]
    customer_email = appointment["email"]
    appointment_date = appointment["appointment_date"]
    appointment_time = appointment["appointment_time"]

    subject = "Your Appointment is Confirmed"

    body = f"""
    Hello {customer_name},

    Your appointment has been successfully confirmed.

    Appointment Details:
    Date: {appointment_date}
    Time: {appointment_time}

    Thank you for choosing our service.

    Regards,
    VoiceGuard AI Team
    """

    return {
        "to": customer_email,
        "subject": subject,
        "body": body.strip()
    }
