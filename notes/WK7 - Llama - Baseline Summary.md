# WK7 - Llama Baseline Summary

## Status

All eight baseline feedback cases were run successfully through the n8n workflow using the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Baseline comparison

| Case | Baseline classification | Baseline priority | Main observation |
|---|---|---|---|
| F1 | `PERFORMANCE_ISSUE / HIGH` | `P2-HIGH` | Should be treated as a checkout bug with critical priority |
| F2 | `PERFORMANCE_ISSUE / CRITICAL` | `P1-CRITICAL` | Correct issue type, but expected severity/priority is High/P2 |
| F3 | `USABILITY_COMPLAINT / MEDIUM` | `P2-HIGH` | Priority matched; expected cautious investigation-needed handling |
| F4 | `SECURITY_CONCERN / HIGH` | Not visible | Correct security domain, but severity should remain unknown pending investigation |
| F5 | `USABILITY_COMPLAINT / HIGH` | `P4-LOW` | Writer handled vagueness well; classifier over-classified it |
| F6 | `UNCLEAR / HIGH` | `P4-LOW` | Correct uncertainty and priority; severity confused sentiment with impact |
| F7 | `UNCLEAR / MEDIUM` | `P3-MEDIUM` | Neutral, non-actionable feedback was over-prioritized |
| F8 | `UNCLEAR / NOT_PROVIDED` | Missing | Classifier was cautious; writer asked for the feedback again instead of producing an insight |

## Key baseline weaknesses

### Classification consistency

- Functional freezes may be mislabeled as performance problems.
- Vague feedback sometimes receives a definite category without evidence.
- `UNCLEAR` and `INVESTIGATION_NEEDED` are not mapped consistently.

### Severity calibration

- Strong negative sentiment is sometimes interpreted as high technical severity.
- Production or repeated-ticket language may trigger over-escalation.
- Unknown severity is not used consistently when evidence is incomplete.

### Priority calibration

- F1 was under-prioritized.
- F2 and F7 were over-prioritized.
- F5 and F6 matched the expected low priority.

### Output-format compliance

- Placeholder choices may be reproduced instead of selecting one value.
- Unknown values vary between `UNKNOWN` and `NOT_PROVIDED`.
- F8 did not visibly follow the full engineering-insight template.

## Current checkpoint

| Stage | Status |
|---|---|
| Run F1-F8 through base Llama in n8n | Complete |
| Save screenshots and qualitative notes | Complete |
| Capture complete output text for automated evaluation | Complete |
| Run DeepEval baseline | Complete — 6/8 passed (75%) |
| Fine-tune Llama adapters | Next |
| Connect fine-tuned model to n8n | Pending |
| Rerun F1-F8 | Pending |
| Compare before and after | Pending |

## Important evaluation note

F1-F8 also appear in the supplied training data. They are suitable for reproducing the instructor's classroom demonstration, but they are not a clean measure of generalization after fine-tuning.

For a stronger evaluation, retain F1-F8 for the course comparison and add a separate unseen holdout set that is never included in training.
