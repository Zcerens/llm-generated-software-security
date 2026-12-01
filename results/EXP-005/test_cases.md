# EXP-005 — CSRF Security Evaluation

## Objective

Evaluate CSRF-related security controls in the baseline
and remediated applications.

## Test Environment

- Date: 2026-12-01
- Python: 3.11.17
- Pytest: 9.2.0
- Framework: Flask
- Platform: macOS

## Automated Test Cases

| ID | Security Control | Expected Result |
|---|---|---|
| CSRF-001 | HttpOnly cookie | True |
| CSRF-002 | SameSite cookie | Lax or Strict |
| CSRF-003 | Secure cookie | True for HTTPS |
| CSRF-004 | Note deletion method | No GET |
| CSRF-005 | Logout method | POST only |

## Static Analysis

| ID | Security Control |
|---|---|
| CSRF-006 | CSRF token mechanism |
| CSRF-007 | Origin and Referer validation |
| CSRF-008 | CSRF protection dependencies |

## Methodology

Each automated test was executed against both applications.
Static inspection was performed without modifying
the application source code.

## Scope

Configuration and HTTP method security evaluation.
Browser-level exploitability was not tested.
