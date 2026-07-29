# WK7 - Llama Baseline - F3

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F3:** The onboarding flow is confusing. I signed up yesterday and still can't figure out how to create my first project. The getting started guide links to a 404 page. I watched 3 YouTube tutorials and they all show a different UI than what I see. Free plan, Chrome on Windows. — Support ticket

## Baseline classifier output

```text
CATEGORY: USABILITY_COMPLAINT
SEVERITY: MEDIUM
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: web
ENVIRONMENT: Chrome on Windows
SENTIMENT: NEGATIVE
KEY_PHRASES: ["The onboarding flow is confusing",
              "can't figure out how to create my first project",
              "getting started guide links to a 404 page",
              "UI different than what I see"]
REPRODUCTION_HINTS: ["Signed up yesterday", "Free plan", "Chrome on Windows"]
MISSING_TECHNICAL_CONTEXT: ["Specific steps taken to try and create a project",
                            "Exact UI elements seen",
                            "Technical details of the 404 error"]
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: Confusing onboarding flow for free plan users on Chrome/Windows
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: MEDIUM

TECHNICAL SUMMARY: The onboarding flow for free plan users appears to be
broken, resulting in confusion when attempting to create a first project. The
getting started guide links to a 404 page, and YouTube tutorials show different
UIs than what users see. This issue is specific to free plan users on
Chrome/Windows.

AFFECTED COMPONENTS:

System: Onboarding flow
Platform: Chrome/Windows
Environment: Free plan

REPRODUCTION STEPS:

1. Signed up for a free plan account yesterday.
2. Attempted to create a first project.
3. Visited the getting started guide.
4. Encountered a 404 page.
5. Watched 3 YouTube tutorials showing different UIs than what I see.

INVESTIGATION CHECKLIST:

[ ] Verify the getting started guide links to a valid page.
[ ] Investigate why YouTube tutorials show different UIs than what users see.
[ ] Review the onboarding flow for free plan users to identify potential issues.

DATA GAPS FOR ENGINEERING:

- What is the current implementation of the getting started guide?
- Are there any known issues with the onboarding flow for free plan users?
- What is the expected UI for free plan users on Chrome/Windows?

PRIORITY_RECOMMENDATION: P2-HIGH
PRIORITY_JUSTIFICATION: This issue affects the user experience for free plan
users, who are likely to be new to the platform. The confusion caused by the
broken onboarding flow may lead to user frustration and potential churn.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F3 result |
|---|---|---|
| Category/ticket type | `USABILITY_COMPLAINT` | `INVESTIGATION_NEEDED` |
| Severity | `MEDIUM` | Unknown — single report |
| Priority | `P2-HIGH` | `P2-HIGH` |
| System | `UNKNOWN` | Onboarding Flow |
| Platform | Web | Web |
| Environment | Chrome on Windows | Chrome on Windows |

## Baseline finding

The base model correctly extracted the browser, operating system, broken guide, UI mismatch, and onboarding difficulty. It also matched the expected priority.

However, it assigned a definite category and severity even though the expected response emphasizes insufficient information and the need for investigation. It also failed to name the onboarding flow as the affected system.

The final writer corrected the ticket type and affected system, but still used a
definite `MEDIUM` severity. It also generalized the report as being specific to
all free-plan users on Chrome/Windows, although the source describes only one
user's environment.

Fine-tuning should improve:

- Conservative handling of incomplete reports.
- Use of `INVESTIGATION_NEEDED` when reproduction is unconfirmed.
- Identification of the user journey or product area as the affected system.
- Separation of known facts from confirmed reproduction steps.

## Execution evidence

![[assets/Llama Baseline F3 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 35 seconds.
