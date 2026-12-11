
from playwright.sync_api import expect


def test_simulated_speech_transcript_populates_booking_fields(page):

    # Mock browser SpeechRecognition API
    page.add_init_script("""
class FakeSpeechRecognition {
    constructor() {
        window.__voiceRecognition = this;
        this.lang = "";
        this.continuous = false;
        this.interimResults = false;
        this.maxAlternatives = 1;
    }

    start() {
        const transcript =
            "Book an appointment for Sundus Firdous she is 32 years old " +
            "her phone number is 9876543210 " +
            "her email is sundusfirdous687@gmail.com tomorrow at 11:00 AM";

        setTimeout(() => {
            if (this.onresult) {
                this.onresult({
                    resultIndex: 0,
                    results: [{
                        0: {
                            transcript: transcript,
                            confidence: 1.0
                        },
                        isFinal: true
                    }]
                });
            }
        }, 100);
    }

    stop() {
        if (this.onend) {
            this.onend();
        }
    }
}

Object.defineProperty(window, "SpeechRecognition", {
    configurable: true,
    value: FakeSpeechRecognition
});

Object.defineProperty(window, "webkitSpeechRecognition", {
    configurable: true,
    value: FakeSpeechRecognition
});
    """)
    page.reload()
    expect(page.get_by_role("button", name="🎤 Start Speaking")).to_be_visible()

    # Start simulated recording
    page.get_by_role(
        "button", name="🎤 Start Speaking"
    ).click()

    expect(page.get_by_text("Listening...")).to_be_visible()

    # Wait for simulated transcript
    page.wait_for_timeout(300)

    # Stop recording
    page.get_by_role(
        "button", name="⏹ Stop Recording"
    ).click()

    # Verify transcript
    expect(page.get_by_label("Customer Message")).to_have_value(
        "Book an appointment for Sundus Firdous she is 32 years old "
        "her phone number is 9876543210 "
        "her email is sundusfirdous687@gmail.com tomorrow at 11:00 AM"
    )

    # Verify extracted booking fields
    expect(page.get_by_label("Customer Name")).to_have_value(
        "Sundus Firdous"
    )
    expect(page.get_by_label("Customer Age")).to_have_value("32")
    expect(page.get_by_label("Phone Number")).to_have_value(
        "9876543210"
    )
    expect(page.get_by_label("Email Address")).to_have_value(
        "sundusfirdous687@gmail.com"
    )
    expect(page.get_by_label("Appointment Time")).to_have_value(
        "11:00 AM"
    )
