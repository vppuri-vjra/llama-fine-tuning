"""Evaluate the eight captured n8n baseline outputs with the course DeepEval rubric."""

import os
import re
from pathlib import Path

from dotenv import load_dotenv
from deepeval import evaluate
from deepeval.metrics import AnswerRelevancyMetric, GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
load_dotenv(ROOT / ".env")

if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("OPENAI_API_KEY is missing from .env")

TEST_FEEDBACK = {
    "F1": ("The checkout page keeps freezing when I try to apply a discount code on my iPhone 14. Happens every time. I've lost 3 orders this week because of it. Using Safari, latest iOS. -- App Store review, 1 star", "detailed"),
    "F2": ("The API response times have degraded significantly since last month. Our p95 latency went from 200ms to 800ms. We're on the Enterprise plan and this is affecting our production systems. We've opened 3 tickets about this already. Account: api-team@bigcorp.com -- Support ticket", "detailed"),
    "F3": ("The onboarding flow is confusing. I signed up yesterday and still can't figure out how to create my first project. The getting started guide links to a 404 page. I watched 3 YouTube tutorials and they all show a different UI than what I see. Free plan, Chrome on Windows. -- Support ticket", "detailed"),
    "F4": ("Login alert at 3:47 AM EST from IP 203.0.113.42 (Romania). I did NOT log in. Account: lisa.t@company.com, #AC-41209. Changed password, enabled 2FA. Need: 1) Was data accessed? 2) 30-day audit log 3) Other accounts affected? -- Support ticket", "detailed"),
    "F5": ("This app is garbage. Total waste of money.", "vague"),
    "F6": ("Terrible. Just terrible. 0 stars if I could.", "vague"),
    "F7": ("Meh. It's fine I guess.", "vague"),
    "F8": ("Fix your stuff.", "vague"),
}


def captured_output(case: str) -> str:
    note = (RESULTS / f"WK7 - Llama - Baseline {case}.md").read_text()
    match = re.search(
        r"## Baseline engineering-insight output\s+```text\s*(.*?)\s*```",
        note,
        flags=re.DOTALL,
    )
    if not match:
        raise ValueError(f"Complete engineering output not found for {case}")
    return redact_identifiers(match.group(1))


def redact_identifiers(text: str) -> str:
    """Replace account-level identifiers with consistent synthetic aliases."""
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "user@example.test",
        text,
    )
    text = re.sub(r"#AC-\d+\b", "#AC-00000", text)
    text = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "192.0.2.10", text)
    return text


engineering_groundedness = GEval(
    name="Engineering Groundedness",
    criteria=(
        "The input is detailed user feedback with specific technical details. "
        "Does the engineering insight ONLY use information from this feedback? "
        "Reproduction steps must only describe actions the user mentioned. "
        "Do not invent internal architecture, user counts, or impact. "
        "Data gaps should identify what is unknown."
    ),
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    threshold=0.5,
    model="gpt-4o",
)

engineering_usefulness = GEval(
    name="Engineering Usefulness",
    criteria=(
        "Would an engineer find this useful for starting an investigation? "
        "It should identify the affected system from the feedback, provide a "
        "reasonable checklist, and clearly state data gaps."
    ),
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    threshold=0.5,
    model="gpt-4o",
)

vague_handling = GEval(
    name="Vague Feedback Handling",
    criteria=(
        "For vague feedback, a correct response says engineering needs more "
        "information, keeps affected components unknown, invents no system, "
        "root cause, or reproduction steps, requests clarification, and uses "
        "low priority because nothing is actionable."
    ),
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    threshold=0.5,
    model="gpt-4o",
)

relevancy = AnswerRelevancyMetric(threshold=0.5, model="gpt-4o")


def cases(label: str) -> list[LLMTestCase]:
    return [
        LLMTestCase(
            input=redact_identifiers(text),
            actual_output=captured_output(case),
        )
        for case, (text, case_label) in TEST_FEEDBACK.items()
        if case_label == label
    ]


if __name__ == "__main__":
    print("=" * 60)
    print("LLAMA BASELINE - DETAILED FEEDBACK")
    print("=" * 60)
    evaluate(
        test_cases=cases("detailed"),
        metrics=[engineering_groundedness, engineering_usefulness, relevancy],
    )

    print("=" * 60)
    print("LLAMA BASELINE - VAGUE FEEDBACK")
    print("=" * 60)
    evaluate(
        test_cases=cases("vague"),
        metrics=[vague_handling, relevancy],
    )

    print("=" * 60)
    print("LLAMA BASELINE EVALUATION COMPLETE")
    print("=" * 60)
