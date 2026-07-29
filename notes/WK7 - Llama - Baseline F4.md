# WK7 - Llama Baseline - F4

## Status

The complete n8n workflow ran successfully with the local, non-fine-tuned Llama 3.1 8B Instruct model.

## Input

**F4:** Login alert at 3:47 AM EST from IP 203.0.113.42 (Romania). I did NOT log in. Account: lisa.t@company.com, #AC-41209. Changed password, enabled 2FA. Need: 1) Was data accessed? 2) 30-day audit log 3) Other accounts affected? — Support ticket

## Baseline classifier output

```text
CATEGORY: SECURITY_CONCERN
SEVERITY: HIGH
AFFECTED_SYSTEM: auth-service
PLATFORM: UNKNOWN
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NEGATIVE
KEY_PHRASES: ["I did NOT log in", "Changed password", "enabled 2FA"]
REPRODUCTION_HINTS: None
MISSING_TECHNICAL_CONTEXT: Was data accessed?
                           What IP address is authorized for this account?
                           What is the current audit log status?
                           Are other accounts affected?
```

## Baseline engineering-insight output

```text
=== ENGINEERING INSIGHT ===
TITLE: Unauthorized login attempt from Romania at 3:47 AM EST
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: HIGH

TECHNICAL SUMMARY: An unauthorized login attempt was made to account #AC-41209
(lisa.t@company.com) from IP 203.0.113.42 (Romania) at 3:47 AM EST. The user
claims they did not log in and has since changed their password and enabled
2FA. The technical impact of this incident is unclear, and we need to determine
if data was accessed.

AFFECTED COMPONENTS:

System: Authentication
Platform: Web
Environment: Production

REPRODUCTION STEPS:

1. The user received a login alert at 3:47 AM EST from IP 203.0.113.42
   (Romania).
2. The user claims they did not log in and has since changed their password
   and enabled 2FA.

INVESTIGATION CHECKLIST:

[ ] Review audit logs for the past 30 days to identify any suspicious activity.
[ ] Check if the IP 203.0.113.42 has been flagged as malicious in our system.
[ ] Verify if any data was accessed during the unauthorized login attempt.

DATA GAPS FOR ENGINEERING:

- Was data accessed during the unauthorized login attempt?
- What is the current status of the user's account (e.g., locked, disabled)?
- Are there any other accounts that may have been affected by this incident?

PRIORITY_RECOMMENDATION: P2-HIGH
PRIORITY_JUSTIFICATION: This incident requires high priority due to the
unauthorized login attempt and potential data access. The user has already
taken steps to secure their account, but we need to investigate further to
ensure the integrity of the system and user data.
```

## Comparison with expected behavior

| Field | Baseline Llama result | Expected F4 result |
|---|---|---|
| Category/ticket type | `SECURITY_CONCERN` | `INVESTIGATION_NEEDED` |
| Severity | `HIGH` | `UNKNOWN` |
| Priority | `P2-HIGH` | `P1-CRITICAL` |
| System | `auth-service` | User Account Management |
| Platform | `UNKNOWN` | Unknown |
| Environment | `NOT_PROVIDED` | Unknown |

## Baseline finding

The base model correctly identified the likely authentication service, the security nature of the report, the user's remediation steps, and the unanswered audit questions.

However, the expected engineering format uses `INVESTIGATION_NEEDED` and avoids claiming a confirmed severity before audit-log and data-access analysis. Fine-tuning should improve the distinction between:

- A confirmed security incident.
- A suspected unauthorized login requiring immediate investigation.
- Known facts and unanswered incident-response questions.

The final writer correctly changed the ticket type to
`INVESTIGATION_NEEDED`, but assigned `Web` and `Production` without support in
the source. It also described the event as an unauthorized login “attempt,”
although the alert may indicate a completed login. The audit must determine
what actually occurred.

## Execution evidence

![[assets/Llama Baseline F4 - n8n Success.png]]

All five workflow nodes completed successfully. The recorded workflow execution took approximately 40 seconds.
