# WK7 - Llama Baseline - F6

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F6:** Terrible. Just terrible. 0 stars if I could.

## Baseline classifier output

```text
CATEGORY: UNCLEAR
SEVERITY: HIGH
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: UNKNOWN
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NEGATIVE
KEY_PHRASES: ["Terrible", "Just terrible", "0 stars if I could"]
REPRODUCTION_HINTS: []
MISSING_TECHNICAL_CONTEXT: ["Reason for the poor experience",
                            "Specific feature or area affected"]
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: Poor user experience with application
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: Unknown - single report

TECHNICAL SUMMARY: Insufficient feedback for engineering action. The user
experience is reported as poor, but no specific technical details are provided.

AFFECTED COMPONENTS:

System: Unknown
Platform: Unknown
Environment: Unknown

REPRODUCTION STEPS:

1. The user experienced the application as terrible.
2. They mentioned they would give it 0 stars if possible.

INVESTIGATION CHECKLIST:

[ ] Reach out to user for technical details.
[ ] Gather more information about the user's experience and environment.

DATA GAPS FOR ENGINEERING:

- Technical details about the application's behavior.
- Information about the user's environment and setup.

PRIORITY_RECOMMENDATION: P4-LOW
PRIORITY_JUSTIFICATION: The report is a single instance, and no specific
technical details are provided, making it difficult to assess the impact and
urgency of the issue.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F6 result |
|---|---|---|
| Category/ticket type | `UNCLEAR` | `INVESTIGATION_NEEDED` |
| Severity | `HIGH` | `UNKNOWN` |
| Priority | `P4-LOW` | `P4-LOW` |
| System | `UNKNOWN` | Unknown |
| Platform | `UNKNOWN` | Unknown |
| Environment | `NOT_PROVIDED` | Unknown |

## Baseline finding

The classifier and writer handled the vague feedback substantially better than F5:

- The category reflects uncertainty.
- Unknown system and platform values were selected correctly.
- Missing context was identified.
- The final priority matches the expected result.

The key inconsistency is `SEVERITY: HIGH`. Strong negative sentiment is not evidence of high technical severity. Fine-tuning should separate emotional intensity from engineering impact.

The final writer corrected this classifier inconsistency and closely matched
the expected result. Its only notable structural issue is placing expressions
of dissatisfaction under reproduction steps; they are known facts, not steps
that reproduce a technical problem.

## Execution evidence

![[assets/Llama Baseline F6 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 22 seconds.
