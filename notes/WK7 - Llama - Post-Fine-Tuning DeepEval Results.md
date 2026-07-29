# WK7 Llama — Post-Fine-Tuning DeepEval Results

## Outcome

The post-fine-tuning workflow passed **6 of 8 test cases (75%)**.

- Detailed feedback: **4/4 passed**
- Vague feedback: **2/4 passed**
- Overall: **6/8 passed**
- Judge model: `gpt-4o`
- Metric threshold: `0.50`
- Evaluation cost: approximately **$0.1287**
- F4 privacy: identifiers were replaced with consistent synthetic aliases before evaluation.

## Aggregate results

| Group | Metric | Average | Pass rate |
|---|---|---:|---:|
| Detailed F1–F4 | Engineering Groundedness | 0.75 | 100% |
| Detailed F1–F4 | Engineering Usefulness | 0.86 | 100% |
| Detailed F1–F4 | Answer Relevancy | 0.93 | 100% |
| Vague F5–F8 | Vague Feedback Handling | 0.57 | 50% |
| Vague F5–F8 | Answer Relevancy | 0.76 | 100% |

## Vague-feedback cases

| Case | Handling | Relevancy | Result |
|---|---:|---:|---|
| F5 — “This app is garbage…” | 0.21 | 0.74 | Failed handling |
| F6 — “Terrible…” | 0.24 | 0.75 | Failed handling |
| F7 — “Meh. It’s fine…” | 0.81 | 0.56 | Passed |
| F8 — “Fix your stuff.” | 1.00 | 1.00 | Passed |

## Baseline comparison

| Metric | Baseline | Post-fine-tuning | Change |
|---|---:|---:|---:|
| Overall case pass rate | 75% | 75% | No change |
| Detailed groundedness | 0.79 | 0.75 | -0.04 |
| Detailed usefulness | 0.95 | 0.86 | -0.09 |
| Detailed relevancy | 0.94 | 0.93 | -0.01 |
| Vague handling | 0.56 | 0.57 | +0.01 |
| Vague relevancy | 0.68 | 0.76 | +0.08 |

The fine-tuned system did **not improve the overall test-case pass rate** in this run. It improved vague-answer relevancy and produced excellent handling for F8, but F5 and F6 still failed because they assigned critical priority and invented reproduction context.

Because GPT-4o is an LLM judge, small score differences between runs should not be treated as statistically significant without repeated evaluations.

## Key findings

### Detailed feedback

All detailed cases passed all three metrics. The model produced useful structured outputs for checkout, API performance, onboarding, and security feedback.

### Vague feedback

- **F5 failed:** incorrectly used `P1-CRITICAL`, selected unsupported platform values, and invented user actions.
- **F6 failed:** invented a checkout context and used `P1-CRITICAL`.
- **F7 passed:** correctly used `P4-LOW`, although it inferred that an issue occurred.
- **F8 passed strongly:** correctly used `INVESTIGATION_NEEDED`, kept the system unknown, requested technical details, and used `P4-LOW`.

## Interpretation

Fine-tuning taught the desired behavior for some vague inputs, especially the exact F8 pattern, but the tiny 15-example dataset did not generalize consistently across different negative phrasings. The next improvement should add several diverse vague-negative examples whose target outputs consistently:

- use `INVESTIGATION_NEEDED`;
- use low or unknown severity according to the allowed schema;
- use `P4-LOW`;
- keep system and platform unknown;
- include no invented reproduction steps;
- limit investigation to requesting missing technical details.

## Reproducibility

- Evaluation script: `scripts/evaluate_llama_post_finetuning.py`
- Raw terminal results: `results/post_finetuning_evaluation_results.txt`
- Captured outputs: `notes/WK7 - Llama - Post-Fine-Tuning F1.md` through `F8.md`

