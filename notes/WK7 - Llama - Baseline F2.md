# WK7 - Llama Baseline - F2

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F2:** The API response times have degraded significantly since last month. Our p95 latency went from 200ms to 800ms. We're on the Enterprise plan and this is affecting our production systems. We've opened 3 tickets about this already. Account: api-team@bigcorp.com — Support ticket

## Baseline classifier output

```text
CATEGORY: PERFORMANCE_ISSUE
SEVERITY: CRITICAL
AFFECTED_SYSTEM: API
PLATFORM: API
ENVIRONMENT: Production
SENTIMENT: NEGATIVE
KEY_PHRASES: ["API response times have degraded significantly",
              "p95 latency went from 200ms to 800ms",
              "production systems"]
REPRODUCTION_HINTS: ["Compare API response times from last month to current"]
MISSING_TECHNICAL_CONTEXT: ["Specific metrics or logs to analyze for root cause",
                            "Enterprise plan details",
                            "Ticket numbers and descriptions"]
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: Significant degradation of API response times on Enterprise plan
TICKET_TYPE: PERFORMANCE
SEVERITY: CRITICAL

TECHNICAL SUMMARY: The p95 latency of API responses has increased from 200ms
to 800ms, indicating a substantial performance degradation. This issue is
affecting production systems and has been reported multiple times (3 tickets).
The Enterprise plan is being utilized.

AFFECTED COMPONENTS:

System: API
Platform: Enterprise
Environment: Production

REPRODUCTION STEPS:

1. Monitor API response times for significant degradation.
2. Verify p95 latency has increased from 200ms to 800ms.
3. Confirm issue is affecting production systems.

INVESTIGATION CHECKLIST:

[ ] Review API logs for any errors or anomalies.
[ ] Check for any recent changes to API configuration or code.
[ ] Verify Enterprise plan resources are within allocated limits.

DATA GAPS FOR ENGINEERING:

- Detailed analysis of API request patterns and volumes.
- Information on any recent changes to underlying infrastructure.

PRIORITY_RECOMMENDATION: P1-CRITICAL
PRIORITY_JUSTIFICATION: The significant performance degradation is affecting
production systems, and multiple tickets have been opened, indicating a
critical issue that requires immediate attention.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F2 result |
|---|---|---|
| Category/ticket type | `PERFORMANCE_ISSUE` | `PERFORMANCE` |
| Severity | `CRITICAL` | `HIGH` |
| Priority | `P1-CRITICAL` | `P2-HIGH` |
| System | API | API |
| Platform | API | Web |
| Environment | Production | Production |

## Baseline finding

The base model correctly recognized:

- A performance problem rather than a functional bug.
- The fourfold p95 latency increase from 200 ms to 800 ms.
- The API as the affected system.
- Production as the affected environment.
- The importance of metrics, logs, and prior support tickets.

However, it escalated the issue beyond the expected severity and priority. Fine-tuning should improve consistency between the classification rubric and the final engineering priority.

The final writer also treated `Enterprise` as the platform, although it is the
customer's subscription plan. The source provides an API system and production
environment but does not specify a conventional end-user platform.

## Execution evidence

![[assets/Llama Baseline F2 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 29 seconds.
