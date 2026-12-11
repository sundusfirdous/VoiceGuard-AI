
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from evaluation.runner import run_golden_dataset
from evaluation.booking_runner import run_booking_evaluation
from evaluation.response_runner import run_response_evaluation
from evaluation.local_llm_judge import evaluate_with_llm_judge

st.set_page_config(
    page_title="VoiceGuard AI",
    page_icon="🎙️",
    layout="wide"
)

st.title("🎙️ VoiceGuard AI")
st.subheader("Voice AI Quality Engineering Platform")

st.write(
    "Test, evaluate and monitor Voice AI agents "
    "using automated quality engineering."
)

st.divider()

# Conversation Evaluation

st.header("📊 Conversation Quality Evaluation")

if st.button("Run Golden Dataset Evaluation"):

    try:
        st.session_state["golden_report"] = run_golden_dataset()
    except Exception as error:
        st.error(f"Conversation evaluation failed: {error}")


if "golden_report" in st.session_state:

    report = st.session_state["golden_report"]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Scenarios", report["total"])
    col2.metric("Passed", report["passed"])
    col3.metric("Failed", report["failed"])
    col4.metric("Pass Rate", f"{report['pass_rate']}%")

    st.subheader("Conversation Scenario Results")

    for item in report["reports"]:

        status = "✅ PASSED" if item["passed"] else "❌ FAILED"

        with st.expander(
            f"{item['test_id']} - {item['scenario']} - {status}"
        ):

            st.write("Evaluation Checks:")

            for check, result in item["results"].items():

                st.write(
                    f"{check}: {'✅ Passed' if result else '❌ Failed'}"
                )

            st.write(
                f"Score: {item['score']}%"
            )


st.divider()

# Booking Evaluation

st.header("📅 Booking Quality Evaluation")

if st.button("Run Booking Evaluation"):

    try:
        st.session_state["booking_report"] = run_booking_evaluation()
    except Exception as error:
        st.error(f"Booking evaluation failed: {error}")


if "booking_report" in st.session_state:

    report = st.session_state["booking_report"]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Scenarios", report["total"])
    col2.metric("Passed", report["passed"])
    col3.metric("Failed", report["failed"])
    col4.metric("Pass Rate", f"{report['pass_rate']}%")

    st.subheader("Booking Scenario Results")

    for index, item in enumerate(report["reports"], start=1):

        status = "✅ PASSED" if item["passed"] else "❌ FAILED"

        with st.expander(f"Scenario {index} - {status}"):

            st.write(
                "Booking Status Code:",
                item["booking_status_code"]
            )

            st.write("Validation Checks:")

            for check, result in item["checks"].items():

                st.write(
                    f"{check}: {'✅ Passed' if result else '❌ Failed'}"
                )


st.divider()

st.divider()

# Response Quality Evaluation

st.header("🧠 Response Quality Evaluation")

if st.button("Run Response Evaluation"):

    try:
        st.session_state["response_report"] = (
            run_response_evaluation()
        )
    except Exception as error:
        st.error(f"Response evaluation failed: {error}")


if "response_report" in st.session_state:

    report = st.session_state["response_report"]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Scenarios", report["total"])
    col2.metric("Passed", report["passed"])
    col3.metric("Failed", report["failed"])
    col4.metric("Pass Rate", f"{report['pass_rate']}%")

    st.subheader("Response Scenario Results")

    for item in report["reports"]:

        status = "✅ PASSED" if item["passed"] else "❌ FAILED"

        with st.expander(f"{item['test_id']} - {status}"):

            for check, result in item.items():

                if isinstance(result, bool):
                    st.write(
                        f"{check}: {'✅ Passed' if result else '❌ Failed'}"
                    )

            st.write(f"Score: {item['score']}%")

st.divider()

# Local LLM Judge Evaluation
st.header("🤖 Local LLM-as-a-Judge Evaluation")

st.write(
    "Evaluate AI responses using a locally running Ollama model."
)

judge_user_input = st.text_input(
    "Customer Input",
    value="What is my appointment status?"
)

judge_expected_response = st.text_area(
    "Expected Response",
    value="Your appointment is confirmed."
)

judge_actual_response = st.text_area(
    "Actual Agent Response",
    value="Your appointment is confirmed and your doctor is Dr. Smith."
)

if st.button("Evaluate with Local LLM Judge"):
    try:
        with st.spinner("Running local LLM evaluation..."):

            judge_result = evaluate_with_llm_judge(
                user_input=judge_user_input,
                expected_response=judge_expected_response,
                actual_response=judge_actual_response
            )

        st.metric("Quality Score", f"{judge_result['score']}%")

        st.write(
            "Relevance:",
            "✅ Passed" if judge_result["relevance"] else "❌ Failed"
        )

        st.write(
            "Accuracy:",
            "✅ Passed" if judge_result["accuracy"] else "❌ Failed"
        )

        st.write(
            "Contradiction:",
            "❌ Detected" if judge_result["contradiction"] else "✅ Not detected"
        )

        st.write(
            "Hallucination:",
            "❌ Detected" if judge_result["hallucination"] else "✅ Not detected"
        )

        st.write("Reason:", judge_result["reason"])

    except Exception as error:
        st.error(f"LLM Judge evaluation failed: {error}")
        st.info("Check that Ollama is running and llama3.2:3b is available.")

# Quality Engineering Modules

st.header("Quality Engineering Modules")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Test Automation")
    st.write("API, booking and email workflow testing.")

    st.subheader("Golden Dataset")
    st.write("Validate agent responses against expected outcomes.")

with col2:

    st.subheader("LLM Evaluation")
    st.write(
    "Local Ollama LLM-as-a-Judge with "
    "rule-based hallucination detection."
)

    st.subheader("Voice Playground")
    st.write("Current text-based agent playground.")

st.divider()

st.caption(
    "VoiceGuard AI | Python | FastAPI | Pytest | Streamlit | Gradio"
)
