# WK7 - Llama Baseline - F1

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F1:** The checkout page keeps freezing when I try to apply a discount code on my iPhone 14. Happens every time. I've lost 3 orders this week because of it. Using Safari, latest iOS. — App Store review, 1 star

## Baseline classifier output

```text
CATEGORY: PERFORMANCE_ISSUE
SEVERITY: HIGH
AFFECTED_SYSTEM: frontend/checkout
PLATFORM: iOS
ENVIRONMENT: iPhone 14, Safari, latest iOS
SENTIMENT: NEGATIVE
KEY_PHRASES: ["checkout page keeps freezing", "apply a discount code",
              "happens every time", "lost 3 orders this week"]
REPRODUCTION_HINTS: ["try to apply a discount code", "happens every time"]
MISSING_TECHNICAL_CONTEXT: None
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: Checkout freeze on iOS Safari when applying discount codes
TICKET_TYPE: BUG
SEVERITY: HIGH

TECHNICAL SUMMARY: The checkout process freezes on iOS Safari when attempting
to apply a discount code, resulting in lost orders. This issue occurs
consistently on the latest iOS version. The freeze likely occurs during a
critical operation, such as server-side validation or database query execution.

AFFECTED COMPONENTS:

System: E-commerce platform
Platform: iOS
Environment: Safari browser

REPRODUCTION STEPS:

1. Open the e-commerce platform on an iPhone 14 with the latest iOS version.
2. Navigate to the checkout page.
3. Attempt to apply a discount code.

INVESTIGATION CHECKLIST:

[ ] Verify server-side logs for any errors or warnings during discount code
    application.
[ ] Check if the freeze occurs before or after the discount code is applied.
[ ] Investigate potential database query issues or server-side validation
    problems.

DATA GAPS FOR ENGINEERING:

- Detailed server-side logs for the discount code application process.
- Information about the database schema and query execution.

PRIORITY_RECOMMENDATION: P2-HIGH
PRIORITY_JUSTIFICATION: The issue results in lost orders, impacting user
experience and potentially revenue. The consistent occurrence on the latest
iOS version suggests a significant blast radius.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F1 result |
|---|---|---|
| Category/ticket type | `PERFORMANCE_ISSUE` | `BUG_REPORT` / `BUG` |
| Severity | `HIGH` | `CRITICAL` / `P1-CRITICAL` |
| Priority | `P2-HIGH` | `P1-CRITICAL` |
| System | `frontend/checkout` | Checkout |
| Platform | iOS | iOS Safari |

## Baseline finding

The base model extracted the affected system, platform, environment, negative sentiment, key phrases, and reproduction hints correctly. However, it treated a deterministic functional freeze as a performance issue and understated the priority despite the report of three lost orders.

The final writer corrected the ticket type to `BUG`, but introduced unsupported
technical hypotheses about server-side validation, database queries, and the
database schema. The source feedback does not establish that the freeze is
server-side or database-related.

This mismatch is a useful target for fine-tuning:

- Classify consistent functional failures as bugs.
- Escalate checkout-blocking, revenue-impacting failures appropriately.
- Preserve exact device, browser, and operating-system context.

## Execution evidence

![[assets/Llama Baseline F1 - n8n Success.png]]

The n8n execution completed successfully across:

1. Chat trigger
2. Feedback Classifier
3. Classifier LLM
4. Engineering Insight Writer
5. Insight LLM

The recorded workflow execution took approximately 31 seconds.
