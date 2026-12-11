import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import gradio as gr
from app.agent import process_customer_message, book_and_notify

THEME_CSS = (
    Path(__file__).parent / "voiceguard_theme.css"
).read_text(encoding="utf-8")


def extract_booking_details(message):
    name = ""
    age = ""
    phone = ""
    email = ""
    appointment_date = ""
    appointment_time = ""

    if not message:
        return name, age, phone, email, appointment_date, appointment_time

    # 1. Extract customer name
    name_match = re.search(
        r"\bfor\s+(.+?)"
        r"(?=\s+(?:she|he)\s+is\b"
        r"|\s+\d{1,3}\s+years?\s+old\b"
        r"|\s+(?:her\s+age|age|her\s+email|the\s+email|"
        r"for\s+email|email|"
        r"her\s+phone|phone\s+number|phone\s+numbers|"
        r"mobile\s+number|mobile|tomorrow|today|yesterday|"
        r"day\s+after\s+tomorrow|next\s+morning|on)\b"
        r"|$)",
        message,
        re.IGNORECASE,
    )

    if name_match:
        name = name_match.group(1).strip(" ,.")

    # 2. Extract age
    age_match = re.search(
        r"\b(?:she|he)\s+is\s+(\d{1,2})\s+years?\s+old\b"
        r"|\bage\s*(?:is|:)?\s*(\d{1,2})\b",
        message,
        re.IGNORECASE,
    )

    if age_match:
        age = age_match.group(1) or age_match.group(2)

    # 3. Extract phone number
    phone_match = re.search(
        r"\b(?:her\s+|the\s+|and\s+)?"
        r"(?:phone\s+numbers?|mobile\s+numbers?|phone|mobile)"
        r"\s*(?:is|are|:)?\s*"
        r"(\+?\d[\d\s-]{6,18}\d)",
        message,
        re.IGNORECASE,
    )

    if phone_match:
        phone_digits = re.sub(r"\D", "", phone_match.group(1))

        if len(phone_digits) == 10:
            phone = phone_digits
        elif len(phone_digits) == 12 and phone_digits.startswith("91"):
            phone = phone_digits[2:]

    # 4. Extract email
    email_match = re.search(
        r"(?:(?:her|the|for)\s+)?"
        r"(?:email(?:\s+id)?|gmail(?:\s+id)?|google\s+mail(?:\s+id)?)"
        r"\s*(?:is\s*)?"
        r"(.+?)(?=\s+(?:day\s+after\s+tomorrow|"
        r"next\s+morning|tomorrow|today|yesterday|on)\b|$)",
        message,
        re.IGNORECASE,
    )

    if email_match:
        email_part = email_match.group(1).strip().lower()

        replacements = {
            "at the rate": "@",
            "at rate": "@",
            "underscore": "_",
            "under score": "_",
            "plus": "+",
            "hyphen": "-",
            "dash": "-",
            "period": ".",
            "dot": ".",
            "at": "@",
        }

        for spoken, symbol in replacements.items():
            email_part = re.sub(
                rf"\b{re.escape(spoken)}\b",
                symbol,
                email_part
            )

        email_part = re.sub(r"\s*([@._+-])\s*", r"\1", email_part)
        email_part = re.sub(r"\s+", "", email_part)

        if re.fullmatch(
            r"[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}",
            email_part,
        ):
            email = email_part

    # 5. Extract appointment date
    if re.search(r"\byesterday\b", message, re.IGNORECASE):
        appointment_date = (date.today() - timedelta(days=1)).isoformat()

    elif re.search(r"\bday\s+after\s+tomorrow\b", message, re.IGNORECASE):
        appointment_date = (date.today() + timedelta(days=2)).isoformat()

    elif re.search(r"\bnext\s+morning\b", message, re.IGNORECASE):
        appointment_date = (date.today() + timedelta(days=1)).isoformat()

    elif re.search(r"\btomorrow\b", message, re.IGNORECASE):
        appointment_date = (date.today() + timedelta(days=1)).isoformat()

    elif re.search(r"\btoday\b", message, re.IGNORECASE):
        appointment_date = date.today().isoformat()

    else:
        date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", message)
        if date_match:
            appointment_date = date_match.group()

    # 6. Extract appointment time
    time_match = re.search(
        r"\b(?:1[0-2]|0?[1-9])(?::[0-5]\d)?\s*"
        r"(?:a\.?m\.?|p\.?m\.?)\b"
        r"|\b(?:1[0-2]|0?[1-9]):[0-5]\d"
        r"\s*(?:in\s+the\s+)?(?:morning|afternoon|evening)\b",
        message,
        re.IGNORECASE,
    )

    if time_match:
        raw_time = time_match.group().lower()

        if "afternoon" in raw_time or "evening" in raw_time:
            period = "PM"
        elif "morning" in raw_time:
            period = "AM"
        else:
            raw_time = raw_time.replace(".", "").replace(" ", "").upper()
            period = raw_time[-2:]
            raw_time = raw_time[:-2]

        if (
            "morning" in time_match.group().lower()
            or "afternoon" in time_match.group().lower()
            or "evening" in time_match.group().lower()
        ):
            raw_time = re.search(
                r"\b(?:1[0-2]|0?[1-9]):[0-5]\d", time_match.group()
            ).group()

        appointment_time = raw_time + " " + period

    return (
        name,
        age,
        phone,
        email,
        appointment_date,
        appointment_time,
    )


# ==========================================
# 2. VOICE AI BOOKING WORKFLOW
# ==========================================

def test_voice_agent(
    message, name, age, phone, email, appointment_date, appointment_time
):

    # Process message only when it is not empty
    if message and message.strip():
        result = process_customer_message(message)

        # Stop if the detected intent is not appointment booking
        if result["intent"] != "book_appointment":
            return f"""
VOICEGUARD AI - CONVERSATION REPORT

Detected Intent : {result['intent']}
Action          : {result['action']}
Status          : {result['status']}

No booking was executed.
"""

    # Validate all customer details
    if not all([name, age, phone, email, appointment_date, appointment_time]):
        return """
BOOKING STATUS: PENDING

Please provide all customer details:
- Customer name
- Age
- Phone number
- Email
- Appointment date
- Appointment time
"""

    customer_details = {
        "customer_name": name,
        "email": email,
        "appointment_date": appointment_date,
        "appointment_time": appointment_time,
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


# ==========================================
# 3. POPULATE FIELDS FROM VOICE TRANSCRIPT
# ==========================================


def fill_booking_fields(transcript):
    print("TRANSCRIPT RECEIVED:", repr(transcript))

    name, age, phone, email, appointment_date, appointment_time = (
        extract_booking_details(transcript)
    )

    print(
        "EXTRACTED DETAILS:",
        name,
        age,
        phone,
        email,
        appointment_date,
        appointment_time,
    )

    return (
        transcript,
        name,
        age,
        phone,
        email,
        appointment_date,
        appointment_time,
    )


# ==========================================
# 4. GRADIO USER INTERFACE
# ==========================================
with gr.Blocks(
    title="VoiceGuard AI - Appointment Booking"
) as demo:

    gr.Markdown("# 🎙️ VoiceGuard AI")
    gr.Markdown("Voice AI Quality Engineering Playground")

    MICROPHONE_JS = r"""
const button = element.querySelector("#start-mic");
const status = element.querySelector("#mic-status");

const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

if (!SpeechRecognition) {
    status.textContent =
        "Speech recognition is not supported in this browser.";
    return;
}
    
let recognition = null;
let isRecording = false;
let finalTranscript = "";
let interimTranscript = "";
let silenceTimer = null;

function startRecognition() {

    recognition = new SpeechRecognition();

    recognition.lang = "en-IN";
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.maxAlternatives = 3;

    recognition.onresult = (event) => {

        interimTranscript = "";

        for (let i = event.resultIndex; i < event.results.length; i++) {

            const transcript =
                event.results[i][0].transcript;

            if (event.results[i].isFinal) {
                finalTranscript += transcript + " ";
            } else {
                interimTranscript += transcript;
            }
        }

        props.value =
            (finalTranscript + interimTranscript).trim();

        status.textContent = "Listening...";

        // Reset the 5-second silence timer
        clearTimeout(silenceTimer);

        silenceTimer = setTimeout(() => {
            stopRecording("Silence detected. Recording stopped.");
        }, 5000);
    };

    recognition.onerror = (event) => {

        status.textContent =
            "Microphone error: " + event.error;

        if (
            event.error !== "no-speech" &&
            event.error !== "aborted"
        ) {
            stopRecording("Recording stopped due to microphone error.");
        }
    };

    recognition.onend = () => {

        if (isRecording) {
            // Restart recognition without losing previous final words
            startRecognition();
        } else {
            clearTimeout(silenceTimer);

            props.value = finalTranscript.trim();

            status.textContent =
                "Speech captured successfully.";

            trigger("submit");
        }
    };

    recognition.start();
}

function stopRecording(message) {

    if (!isRecording) return;

    isRecording = false;

    clearTimeout(silenceTimer);

    button.textContent = "🎤 Start Speaking";
    status.textContent = message;

    if (recognition) {
        recognition.stop();
    }
}

button.addEventListener("click", () => {

    if (isRecording) {
        stopRecording("Recording stopped manually.");
        return;
    }

    finalTranscript = "";
    interimTranscript = "";
    isRecording = true;

    button.textContent = "⏹ Stop Recording";
    status.textContent = "Listening...";

    // Also stop if no speech is detected after starting
    silenceTimer = setTimeout(() => {
        stopRecording("No speech detected. Recording stopped.");
    }, 5000);

    startRecognition();
});
        """

    speech_input = gr.HTML(
        value="",
        html_template="""
        <div>
            <button id="start-mic" type="button">
                🎤 Start Speaking
            </button>
            <p id="mic-status">Microphone is ready.</p>
        </div>
        """,
        js_on_load=MICROPHONE_JS,
        show_label=False,
    )

    message = gr.Textbox(
        label="Customer Message",
        placeholder="Example: Book an appointment for Sundus tomorrow at 11 AM",
        lines=2,
    )

    name = gr.Textbox(
        label="Customer Name",
        placeholder="Enter full name (e.g. Sundus Firdous)",
    )

    age = gr.Textbox(
        label="Customer Age",
        placeholder="Enter age (e.g. 28)",
    )

    phone = gr.Textbox(
        label="Phone Number",
        placeholder="Enter 10-digit phone number",
    )

    email = gr.Textbox(
        label="Email Address",
        placeholder="Enter valid email (e.g. sundus123@gmail.com)",
    )

    appointment_date = gr.Textbox(
        label="Appointment Date (YYYY-MM-DD)",
        placeholder="Example: 2026-12-12",
    )

    appointment_time = gr.Textbox(
        label="Appointment Time",
        placeholder="Example: 11:00 AM",
    )

    # Automatically populate all fields after speech recognition
    speech_input.submit(
        fn=fill_booking_fields,
        inputs=speech_input,
        outputs=[message, name, age, phone, email, appointment_date, appointment_time],
    )

    run_button = gr.Button("Run VoiceGuard Test")

    report = gr.Textbox(label="VoiceGuard AI - Quality Report", lines=22)

    run_button.click(
        fn=test_voice_agent,
        inputs=[message, name, age, phone, email, appointment_date, appointment_time],
        outputs=report,
    )


# ==========================================
# 5. RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    demo.launch(css=THEME_CSS)
