import os
import smtplib
from pathlib import Path
from email.message import EmailMessage

from dotenv import load_dotenv


# Load credentials from project root .env
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)


def send_email(email_data):

    recipient = email_data.get("to")

    if not recipient or "@" not in recipient:
        return {
            "success": False,
            "status": "failed",
            "message": "Invalid or missing recipient email"
        }

    sender = os.getenv("SMTP_EMAIL")
    password = os.getenv("SMTP_PASSWORD")
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))

    if not sender or not password:
        return {
            "success": False,
            "status": "failed",
            "message": "SMTP credentials are missing"
        }

    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = email_data.get(
        "subject", "Your Appointment is Confirmed"
    )
    message.set_content(email_data.get("body", ""))

    try:
        with smtplib.SMTP(
            smtp_server, smtp_port, timeout=15
        ) as server:

            server.ehlo()
            server.starttls()
            server.ehlo()

            server.login(sender, password.replace(" ", ""))
            server.send_message(message)

        return {
            "success": True,
            "status": "sent",
            "message": "Email accepted by Gmail SMTP server",
            "recipient": recipient
        }

    except smtplib.SMTPAuthenticationError:
        return {
            "success": False,
            "status": "failed",
            "message": "Gmail authentication failed. Check App Password."
        }

    except smtplib.SMTPRecipientsRefused:
        return {
            "success": False,
            "status": "failed",
            "message": "Recipient email was rejected by SMTP server"
        }

    except (smtplib.SMTPException, OSError) as error:
        return {
            "success": False,
            "status": "failed",
            "message": f"SMTP delivery failed: {error}"
        }
