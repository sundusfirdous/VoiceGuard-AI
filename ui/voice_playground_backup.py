import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import gradio as gr
from app.agent import process_customer_message, book_and_notify


def test_voice_agent(message, name, email, appointment_date, appointment_time):

    if message and message.strip():
        result = process_customer_message(message)

    if result["intent"] != "book_appointment":
        return f"""
VOICEGUARD AI - CONVERSATION REPORT

Detected Intent : {result['intent']}
Action          : {result['action']}
Status          : {result['status']}

No booking was executed.
"""

    if result["intent"] != "book_appointment":
        return f"""
VOICEGUARD AI - CONVERSATION REPORT

Detected Intent : {result['intent']}
Action          : {result['action']}
Status          : {result['status']}

No booking was executed.
"""

    if not all([name, email, appointment_date, appointment_time]):
        return """
BOOKING STATUS: PENDING

Please provide all customer details:
- Customer name
- Email
- Appointment date
- Appointment time
"""

    customer_details = {
        "customer_name": name,
        "email": email,
        "appointment_date": appointment_date,
        "appointment_time": appointment_time
    }

    booking_result = book_and_notify(customer_details)

    booking = booking_result["booking"]
    email_result = booking_result["email"]
    delivery = booking_result["email_delivery"]

    if booking["status_code"] == 200:

        response = booking["response"]

        return f"""
========================================
       VOICEGUARD AI - BOOKING REPORT
========================================

BOOKING STATUS: CONFIRMED

Customer Name : {response['customer_name']}
Email         : {response['email']}
Appointment ID: {response['id']}
Date          : {response['appointment_date']}
Time          : {response['appointment_time']}

----------------------------------------
EMAIL NOTIFICATION
----------------------------------------

Email Generation : {"SUCCESS" if email_result else "FAILED"}
Email Delivery   : {"SUCCESS" if delivery and delivery['success'] else "FAILED"}

Delivery Message:
{delivery['message'] if delivery else 'Not attempted'}

----------------------------------------
OVERALL RESULT: SUCCESS
========================================

Note: Email delivery is currently simulated.
"""

    else:

        error_details = booking["response"].get("detail", booking["response"])

        return f"""
========================================
       VOICEGUARD AI - BOOKING REPORT
========================================

BOOKING STATUS: FAILED

HTTP Status Code: {booking['status_code']}

Error Details:
{error_details}

----------------------------------------
EMAIL NOTIFICATION
----------------------------------------

Email Generation : NOT ATTEMPTED
Email Delivery   : NOT ATTEMPTED

----------------------------------------
OVERALL RESULT: BOOKING REJECTED
========================================
"""


demo = gr.Interface(
    fn=test_voice_agent,
    inputs=[
        gr.Textbox(label="Customer Message", placeholder="I want to book an appointment"),
        gr.Textbox(label="Customer Name"),
        gr.Textbox(label="Email"),
        gr.Textbox(label="Appointment Date (YYYY-MM-DD)"),
        gr.Textbox(label="Appointment Time (e.g. 10:00 AM)")
    ],
    outputs=gr.Textbox(label="VoiceGuard AI - Quality Report", lines=22),
    title="🎙️ VoiceGuard AI - Appointment Booking",
    description=(
        "Test Voice AI intent recognition, appointment booking, "
        "email generation and API validation."
    )
)


if __name__ == "__main__":
    demo.launch()
