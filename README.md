# 🎙️ VoiceGuard AI – Voice Agent Quality Engineering Playground

![Playwright UI Tests](https://github.com/sundusfirdous/VoiceGuard-AI/actions/workflows/voiceguard-ci.yml/badge.svg)

An end-to-end Voice AI testing and evaluation project designed to validate voice-driven appointment booking workflows through functional testing, API testing, browser automation, and AI response evaluation.

VoiceGuard AI simulates a customer interacting with an AI voice agent, extracts appointment details from the conversation, validates booking information, processes appointment requests, and generates confirmation emails.

The project demonstrates how Quality Engineering can be applied to traditional applications as well as AI-powered conversational systems.

---

## 🚀 Key Features

### 1. Voice AI and Conversation Processing
- Processes customer messages and identifies user intent.
- Supports appointment booking, availability checks, cancellations, and general queries.
- Extracts customer details from voice transcripts.
- Normalizes spoken phone numbers and email addresses.
- Recognizes relative appointment dates and spoken times.

### 2. Appointment Booking
- Validates customer and appointment information.
- Handles successful and duplicate booking scenarios.
- Rejects invalid or incomplete booking details.
- Handles backend service failures and request timeouts.

### 3. Voice Interaction UI
- Interactive Gradio-based voice playground.
- Browser-based speech recognition.
- Simulated speech transcript testing.
- Manual booking fields for functional validation.
- Responsive, futuristic dark-themed dashboard.

### 4. Email Notification Testing
- Generates appointment confirmation emails.
- Validates recipient email addresses.
- Handles missing or invalid booking information.
- Tests booking behavior when email delivery fails.

### 5. AI Quality Evaluation
- Intent recognition evaluation.
- Golden dataset validation.
- Semantic response evaluation.
- LLM-as-a-Judge testing.
- Local LLM Judge evaluation.
- Booking accuracy and response correctness checks.

---

## 🏗️ Project Architecture

```text
Customer Voice / Text
        |
        v
Gradio Voice Playground
        |
        v
Voice Transcript Processing
        |
        v
Intent Recognition
        |
        v
AI Agent
        |
        v
Booking Detail Extraction
        |
        v
Booking Validation
        |
        v
Appointment Processing
        |
        v
Email Confirmation
        |
        v
Response Generation
        |
        v
AI Quality Evaluation
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| UI Framework | Gradio |
| Backend API | FastAPI |
| Browser Automation | Playwright |
| Test Framework | Pytest |
| API Automation | REST Assured |
| Java Testing | Java, Maven |
| AI Evaluation | LLM Judge, Local LLM Judge |
| Semantic Evaluation | Semantic Evaluator |
| Test Data | JSON Golden Datasets |
| Reporting | Pytest Reports |
| CI/CD | GitHub Actions |
| Version Control | Git and GitHub |

---

## 📂 Project Structure

```text
VoiceGuard-AI/
│
├── .github/
│   └── workflows/
│       └── voiceguard-ci.yml
│
├── .vscode/
│   └── settings.json
│
├── app/
│   ├── agent.py
│   ├── booking.py
│   ├── email_sender.py
│   ├── email_service.py
│   ├── intent.py
│   ├── main.py
│   └── __init__.py
│
├── config/
│
├── datasets/
│   ├── golden_dataset.json
│   └── response_dataset.json
│
├── evaluation/
│   ├── booking_evaluator.py
│   ├── booking_runner.py
│   ├── evaluator.py
│   ├── llm_judge.py
│   ├── local_llm_judge.py
│   ├── response_runner.py
│   ├── runner.py
│   └── semantic_evaluator.py
│
├── reports/
│
├── rest-assured-tests/
│   ├── src/
│   │   └── test/
│   │       └── java/
│   │           └── tests/
│   │               └── BookingApiTest.java
│   └── pom.xml
│
├── tests/
│   ├── playwright/
│   │   ├── conftest.py
│   │   ├── test_voice_playground.py
│   │   └── test_voice_transcript_mock.py
│   │
│   ├── test_agent.py
│   ├── test_agent_booking.py
│   ├── test_booking.py
│   ├── test_booking_evaluator.py
│   ├── test_dataset_api.py
│   ├── test_email_sender.py
│   ├── test_email_service.py
│   ├── test_evaluator.py
│   ├── test_evaluator_dataset.py
│   ├── test_golden_dataset.py
│   ├── test_golden_intents.py
│   ├── test_intent.py
│   ├── test_llm_judge.py
│   ├── test_local_llm_judge.py
│   ├── test_main.py
│   ├── test_semantic_evaluator.py
│   └── test_voice_extraction.py
│
├── ui/
│   ├── dashboard.py
│   ├── voiceguard_theme.css
│   ├── voice_playground.py
│   └── voice_playground_backup.py
│
├── .gitignore
├── README.md
├── requirements.txt
└── requirements-lock.txt
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later (use a Python version compatible with the installed dependencies).
- Git
- Java and Maven (for REST Assured tests)
- Chromium browser for Playwright testing

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd VoiceGuard-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Playwright Browser

```bash
playwright install chromium
```

### Step 5: Configure Environment Variables

Configure the environment variables required by the application and email service.

Keep credentials and API keys in your local `.env` file. Never commit `.env` or other secrets to GitHub.

---

## ▶️ Running the Application

Start the VoiceGuard AI playground:

```bash
python ui/voice_playground.py
```

Open the local URL displayed in the terminal:

```text
http://127.0.0.1:7860
```

Use the playground to enter customer messages, simulate voice transcripts, provide appointment information, and inspect the agent's responses.

---
![alt text](LAYOUT.png)
![alt text](<CORRECT 4.png>)
![alt text](CORRECT2.png)
![alt text](CORRECT1.png)

## 🧪 Test Automation

VoiceGuard AI includes multiple layers of automated testing.

### 1. Run the Complete Pytest Suite

From the project root:

```bash
pytest tests/ -v
```

### 2. Run Playwright UI Tests

```bash
pytest tests/playwright/ -v
```

These tests validate:
- Application loading.
- UI placeholders.
- Microphone controls.
- Manual booking fields.
- Missing booking information.
- Non-booking intent.
- Simulated speech transcript integration.

### 3. Run Individual Test Modules

Example:

```bash
pytest tests/test_agent.py -v
```

```bash
pytest tests/test_booking.py -v
```

```bash
pytest tests/test_voice_extraction.py -v
```

### 4. Run REST Assured API Tests

Navigate to the REST Assured project:

```bash
cd rest-assured-tests
```

Execute Maven tests:

```bash
mvn clean test
```

---

## 🤖 AI Evaluation Framework

The project includes dedicated evaluation components to assess the quality and correctness of AI responses.

| Evaluation Component | Purpose |
|---|---|
| Intent Evaluator | Checks whether customer intent is correctly identified |
| Booking Evaluator | Validates appointment booking outcomes |
| Golden Dataset | Tests predefined customer scenarios |
| Semantic Evaluator | Evaluates responses with similar or different meanings |
| LLM Judge | Evaluates response correctness and relevance |
| Local LLM Judge | Checks incorrect booking status and unsupported claims |

The golden datasets provide repeatable scenarios for evaluating agent behavior.

---

## 📊 Test Execution Results

<details>
<summary><strong>Latest verified Pytest execution</strong></summary>

| Metric | Result |
|---|---:|
| Total Test Cases | 76 |
| Passed | 76 |
| Failed | 0 |
| Pass Percentage | 100% |
| Execution Status | PASSED |

**Execution command:**

```bash
pytest tests/ -v
```

**Final result:**

```text
==================================
76 passed
==================================
```
![alt text](<correct 5.png>)
The 76-test result represents the Python pytest suite, including Playwright tests. REST Assured Maven tests are a separate execution.

</details>

---

## 🔄 CI/CD Integration

The project includes a GitHub Actions workflow:

```text
.github/workflows/voiceguard-ci.yml
```

This workflow is intended for automated testing through GitHub Actions.

Review the workflow configuration and repository secrets before relying on it for CI execution.

---

## 🎯 Quality Engineering Coverage

| Testing Area | Coverage |
|---|---|
| Functional Testing | Appointment booking and validation |
| UI Testing | Gradio interface |
| Browser Automation | Playwright |
| API Testing | FastAPI and REST Assured |
| Integration Testing | Agent, booking, and email workflows |
| Negative Testing | Invalid and missing inputs |
| AI Testing | Intent and response evaluation |
| Semantic Testing | Meaning and response comparison |
| LLM Evaluation | LLM Judge and Local LLM Judge |
| Dataset Testing | Golden dataset validation |

---

## 💡 Project Highlights

- Built an end-to-end Voice AI quality engineering playground.
- Automated functional and browser-level scenarios using Pytest and Playwright.
- Validated appointment booking, duplicate requests, and invalid inputs.
- Tested voice transcript extraction and normalization.
- Implemented AI response evaluation using semantic and LLM-based approaches.
- Validated email generation and failure-handling scenarios.
- Achieved 76/76 passing tests in the latest verified pytest execution.

---

## 👩‍💻 Author

**Sundus Firdous**

Quality Engineering | SDET | AI Testing | Test Automation

---

## 📌 Disclaimer

This is a quality engineering demonstration project. Voice recognition, appointment processing, and email integrations depend on the configured runtime environment and services.
