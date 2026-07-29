# WK7 - Llama Baseline DeepEval Results

## Status

DeepEval completed the before-fine-tuning evaluation of all eight n8n outputs.

## Privacy handling

Before evaluation, account-level identifiers were replaced consistently in both inputs and outputs:

| Original data type | Synthetic alias |
|---|---|
| Email address | `user@example.test` |
| Account ID | `#AC-00000` |
| IP address | `192.0.2.10` |

The original identifiers were not sent to the judge. The same alias substitution must be used for the post-fine-tuning evaluation.

## Evaluation configuration

| Item | Configuration |
|---|---|
| Framework | DeepEval 4.1.4 |
| Judge model | `gpt-4o` |
| Metric threshold | `0.50` |
| Detailed cases | F1-F4 |
| Vague cases | F5-F8 |

## Detailed-feedback results

| Metric | Average score | Pass rate |
|---|---:|---:|
| Engineering Groundedness | **0.79** | **100% (4/4)** |
| Engineering Usefulness | **0.95** | **100% (4/4)** |
| Answer Relevancy | **0.94** | **100% (4/4)** |

All four detailed cases passed all three metrics.

Detailed-section evaluation cost:

```text
$0.0754475
```

## Vague-feedback results

| Metric | Average score | Pass rate |
|---|---:|---:|
| Vague Feedback Handling | **0.56** | **50% (2/4)** |
| Answer Relevancy | **0.68** | **100% (4/4)** |

F5 and F6 passed. F7 and F8 failed vague-feedback handling.

Vague-section evaluation cost:

```text
$0.04594
```

## Failed cases

### F7 — “Meh. It's fine I guess.”

| Metric | Score | Result |
|---|---:|---|
| Vague Feedback Handling | **0.34** | Fail |
| Answer Relevancy | **0.61** | Pass |

DeepEval identified the following problems:

- Medium priority was assigned instead of low priority.
- A ticket type and severity were asserted despite limited evidence.
- The response assumed a potential issue and root cause.

### F8 — “Fix your stuff.”

| Metric | Score | Result |
|---|---:|---|
| Vague Feedback Handling | **0.22** | Fail |
| Answer Relevancy | **0.50** | Pass |

The final output was:

```text
I'm ready to help. What's the user feedback you'd like me to process?
```

DeepEval identified the following problems:

- It did not classify the supplied feedback as vague.
- It did not return the required engineering-insight structure.
- It did not assign low priority.
- It behaved as though no feedback had been supplied.

## Overall baseline

| Measurement | Result |
|---|---:|
| Test cases | **8** |
| Passed | **6** |
| Failed | **2** |
| Overall test-case pass rate | **75%** |
| Approximate total judge cost | **$0.12139** |
| Detailed evaluation time | **17.65 seconds** |
| Vague evaluation time | **12.1 seconds** |

## Interpretation

The base Llama model is strong on detailed engineering feedback but inconsistent on vague feedback. The clearest fine-tuning targets are:

1. Separate sentiment intensity from technical severity.
2. Assign low priority when no actionable issue is described.
3. Avoid inventing a problem, root cause, or reproduction steps.
4. Always return the required structured engineering-insight format.
5. Preserve the supplied feedback across the classifier-to-writer handoff.

## Warnings

DeepEval emitted two non-blocking warnings:

- `LLMTestCaseParams` is deprecated in favor of `SingleTurnParams`.
- No hyperparameters were logged to Confident AI.

Neither warning affected the evaluation.

## Next checkpoint

| Stage | Status |
|---|---|
| Capture F1-F8 baseline outputs | Complete |
| Run redacted DeepEval baseline | Complete |
| Fine-tune Llama classifier adapter | Next |
| Fine-tune Llama insight-writer adapter | Pending |
| Connect fine-tuned adapters to n8n | Pending |
| Run post-fine-tuning evaluation | Pending |

