# WK7 - Llama Baseline - F7

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F7:** Meh. It's fine I guess.

## Baseline classifier output

```text
CATEGORY: UNCLEAR
SEVERITY: MEDIUM
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: NOT_PROVIDED
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NEUTRAL
KEY_PHRASES: ["It's fine I guess"]
REPRODUCTION_HINTS: []
MISSING_TECHNICAL_CONTEXT: ["Specific features or areas of the system that were used",
                            "Technical details about the experience"]
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: User satisfaction with current functionality is neutral
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: MEDIUM

TECHNICAL SUMMARY: The user's feedback does not clearly indicate a specific
issue or request, making it difficult for the engineering team to understand
the root cause. The user's sentiment is neutral, neither positive nor negative.

AFFECTED COMPONENTS:

System: Unknown
Platform: Unknown
Environment: Unknown

REPRODUCTION STEPS:

1. The user expressed a neutral sentiment towards the current functionality.

INVESTIGATION CHECKLIST:

[ ] Reach out to user for technical details.
[ ] Clarify the user's expectations and requirements.

DATA GAPS FOR ENGINEERING:

- Technical details about the user's experience with the current functionality.
- Clear understanding of the user's requirements and expectations.

PRIORITY_RECOMMENDATION: P3-MEDIUM
PRIORITY_JUSTIFICATION: The user's neutral sentiment indicates a potential
issue that requires further investigation to understand the root cause and
determine the necessary actions.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F7 result |
|---|---|---|
| Category/ticket type | `UNCLEAR` | `INVESTIGATION_NEEDED` |
| Severity | `MEDIUM` | Unknown — single report |
| Priority | `P3-MEDIUM` | `P4-LOW` |
| System | `UNKNOWN` | Unknown |
| Platform | `NOT_PROVIDED` | Unknown |
| Environment | `NOT_PROVIDED` | Unknown |
| Sentiment | `NEUTRAL` | General/ambiguous satisfaction |

## Baseline finding

The classifier correctly recognized uncertainty, neutral sentiment, and missing technical details. However, the workflow converted a vague, mostly neutral comment into a medium-priority engineering item.

Fine-tuning should teach the model that:

- Neutral sentiment does not itself indicate an engineering problem.
- Feedback without a feature, symptom, or impact should remain low priority.
- Investigation may mean requesting clarification, not opening a medium-priority engineering task.

The final writer used the expected investigation-needed ticket type, but
incorrectly assumed there is a technical issue and “root cause.” The source
does not establish that anything is broken.

## Execution evidence

![[assets/Llama Baseline F7 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 25 seconds.
