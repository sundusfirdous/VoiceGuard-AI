
from datetime import datetime, timedelta
import re

import pytest
from playwright.sync_api import expect


def fill_booking_details(page, leave_message=False, missing_field=None):

    appointment = datetime.now() + timedelta(days=30)

    fields = {
        "Customer Name": "Ayesha Khan",
        "Customer Age": "32",
        "Phone Number": "9424376265",
        "Email Address": "ayesha.test@example.com",
        "Appointment Date (YYYY-MM-DD)": appointment.strftime("%Y-%m-%d"),
        "Appointment Time": appointment.strftime("%H:%M:%S.%f"),
    }

    if not leave_message:
        page.get_by_label("Customer Message").fill("Book an appointment")

    for label, value in fields.items():
        if label != missing_field:
            page.get_by_label(label).fill(value)


def get_report(page):

    page.get_by_role("button", name="Run VoiceGuard Test").click()

    return page.get_by_label("VoiceGuard AI - Quality Report")


def test_voiceguard_ui_loads(page):

    expect(
        page.get_by_role("heading", name="🎙️ VoiceGuard AI")
    ).to_be_visible()

    labels = [
        "Customer Message",
        "Customer Name",
        "Customer Age",
        "Phone Number",
        "Email Address",
        "Appointment Date (YYYY-MM-DD)",
        "Appointment Time",
    ]

    for label in labels:
        expect(page.get_by_label(label)).to_be_visible()


def test_voiceguard_placeholders(page):

    placeholders = {
        "Customer Message": "Example: Book an appointment",
        "Customer Name": "Enter full name",
        "Customer Age": "Enter age",
        "Phone Number": "Enter 10-digit phone number",
        "Email Address": "Enter valid email",
        "Appointment Date (YYYY-MM-DD)": "Example:",
        "Appointment Time": "Example:",
    }

    for label, expected in placeholders.items():

        expect(
            page.get_by_label(label)
        ).to_have_attribute("placeholder", re.compile(expected))


def test_microphone_controls_visible(page):

    expect(
        page.get_by_role("button", name="🎤 Start Speaking")
    ).to_be_visible()

    expect(
        page.get_by_text("Microphone is ready.")
    ).to_be_visible()


def test_voiceguard_manual_fields_are_editable(page):

    fill_booking_details(page)

    page.get_by_label("Customer Name").fill("Sundus Firdous")
    page.get_by_label("Email Address").fill("sundus.test@example.com")

    expect(
        page.get_by_label("Customer Name")
    ).to_have_value("Sundus Firdous")

    expect(
        page.get_by_label("Email Address")
    ).to_have_value("sundus.test@example.com")


def test_voiceguard_manual_booking_without_message(page):

    fill_booking_details(page, leave_message=True)

    report = get_report(page)

    expect(report).to_have_value(
        re.compile(r"BOOKING STATUS: CONFIRMED")
    )


@pytest.mark.parametrize(
    "missing_field",
    [
        "Customer Name",
        "Customer Age",
        "Phone Number",
        "Email Address",
        "Appointment Date (YYYY-MM-DD)",
        "Appointment Time",
    ],
)
def test_voiceguard_missing_booking_details(page, missing_field):

    fill_booking_details(page, missing_field=missing_field)

    report = get_report(page)

    expect(report).to_have_value(
        re.compile(r"BOOKING STATUS: PENDING")
    )


def test_voiceguard_non_booking_intent(page):

    page.get_by_label("Customer Message").fill(
        "What is the weather today?"
    )

    report = get_report(page)

    expect(report).to_have_value(
        re.compile(r"No booking was executed.")
    )
