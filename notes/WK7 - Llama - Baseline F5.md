# WK7 - Llama Baseline - F5

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F5:** This app is garbage. Total waste of money.

## Baseline classifier output

```text
CATEGORY: USABILITY_COMPLAINT
SEVERITY: HIGH
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: web / iOS / Android / API / desktop / UNKNOWN
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NEGATIVE
KEY_PHRASES: ["This app is garbage", "Total waste of money"]
REPRODUCTION_HINTS: None
MISSING_TECHNICAL_CONTEXT: None
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: App performance and user experience issues
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: UNKNOWN - single report

TECHNICAL SUMMARY: Insufficient feedback for engineering action. The app's
performance and user experience are reportedly subpar, but no specific
technical issues or symptoms are described.

AFFECTED COMPONENTS:

System: Entire application
Platform: Not specified
Environment: Not specified

REPRODUCTION STEPS:

1. Users launch the app.
2. Users interact with the app.

INVESTIGATION CHECKLIST:

[ ] Reach out to user for technical details.
[ ] Review user feedback and comments for any specific issues or complaints.
[ ] Investigate possible performance bottlenecks or bugs in the app.

DATA GAPS FOR ENGINEERING:

- Specific technical issues or symptoms.
- Reproduction steps for the issue.
- User's environment and platform details.

PRIORITY_RECOMMENDATION: P4-LOW
PRIORITY_JUSTIFICATION: This is a single report with no specific technical
issues or symptoms described, and no clear impact on users or data integrity
risk.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F5 result |
|---|---|---|
| Category/ticket type | `USABILITY_COMPLAINT` | `INVESTIGATION_NEEDED` |
| Severity | `HIGH` | `UNKNOWN` |
| Priority | `P4-LOW` | `P4-LOW` |
| System | `UNKNOWN` | Unknown |
| Platform | Multiple placeholder choices | Unknown |
| Environment | `NOT_PROVIDED` | Unknown |

## Baseline finding

The final writer handled the vague feedback appropriately by assigning low priority and explaining that the report is not actionable.

The classifier was less reliable:

- It assigned a specific complaint category without supporting detail.
- It assigned `HIGH` severity without evidence of technical impact.
- It emitted the entire platform-choice template instead of selecting `UNKNOWN`.
- It claimed no missing technical context even though virtually all technical context is missing.

Fine-tuning should teach the classifier to return `UNCLEAR` or the workflow's investigation-needed equivalent, use unknown fields consistently, and explicitly identify the missing details.

The final writer corrected the category and severity, but it also:

- Claimed that app performance is subpar without evidence of a performance
  symptom.
- Used “launch the app” and “interact with the app” as reproduction steps even
  though no issue can be reproduced from the report.
- Suggested investigating performance bottlenecks before obtaining actionable
  technical details.

## Execution evidence

![[assets/Llama Baseline F5 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 24 seconds.
