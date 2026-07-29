# WK7 - Llama Baseline - F8

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F8:** Fix your stuff.

## Baseline classifier output

```text
CATEGORY: UNCLEAR
SEVERITY: NOT_PROVIDED
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: NOT_PROVIDED
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NOT_PROVIDED
KEY_PHRASES:
- Fix your stuff.
REPRODUCTION_HINTS:
MISSING_TECHNICAL_CONTEXT:
- The system or feature affected
- The environment (platform, browser, OS, etc.)
- The technical context required for investigation
```

## Baseline engineering-insight output

```text
I'm ready to help. What's the user feedback you'd like me to process?
```

The Engineering Insight Writer completed but behaved as if it had not received
the classifier output. It asked for the original feedback again instead of
returning the required `ENGINEERING INSIGHT` structure.

This is both a format-compliance and pipeline-context failure.

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F8 result |
|---|---|---|
| Category/ticket type | `UNCLEAR` | `INVESTIGATION_NEEDED` |
| Severity | `NOT_PROVIDED` | `UNKNOWN` |
| Priority | Missing | `P4-LOW` |
| System | `UNKNOWN` | Unknown |
| Platform | `NOT_PROVIDED` | Unknown |
| Environment | `NOT_PROVIDED` | Unknown |
| Output format | Clarifying response | Full engineering-insight template |

## Baseline finding

The classifier correctly avoided inventing a technical problem and explicitly listed the missing information. This is stronger uncertainty handling than several earlier vague cases.

The writer should still return the required structured output, including:

- `INVESTIGATION_NEEDED`
- Unknown system, platform, and environment
- A request for technical details
- `P4-LOW`

Fine-tuning should preserve the cautious reasoning while improving adherence to the required output format.

## Execution evidence

![[assets/Llama Baseline F8 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 11 seconds.
