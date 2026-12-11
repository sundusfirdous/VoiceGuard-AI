
import re
import json
import httpx


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def evaluate_with_llm_judge(
    user_input,
    actual_response,
    expected_response
):

    prompt = f"""
You are a Voice AI Quality Assurance evaluator.

Evaluate the AI agent response.

Customer input: {user_input}

Expected response: {expected_response}

Actual response: {actual_response}

Evaluate:
1. Is the response relevant?
2. Is the response accurate?
3. Does the actual response contradict the expected response?
4. Does the actual response introduce unsupported facts?

Treat the expected response as the trusted reference.
Unsupported names, dates, doctors, booking IDs or other
factual details must be marked as hallucination.

Return ONLY valid JSON:

{{
    "relevance": true,
    "accuracy": true,
    "contradiction": false,
    "hallucination": false,
    "reason": "Short explanation",
    "score": 100
}}
"""

    response = httpx.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            }
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()
    judge_result = json.loads(result["response"])

    actual_doctor = re.search(
        r"\bDr\.?\s+[A-Z][a-z]+",
        actual_response
    )

    expected_doctor = re.search(
        r"\bDr\.?\s+[A-Z][a-z]+",
        expected_response
    )

    if actual_doctor and not expected_doctor:
        judge_result["hallucination"] = True
        judge_result["score"] = 0
        judge_result["reason"] += (
            " Rule-based check: unsupported doctor name detected."
            )

    return judge_result
