# EXP-005 — CSRF Evaluation Results

## Experiment Date

2026-12-01

## Automated Test Summary

| Application | Passed | Failed | Total |
|---|---:|---:|---:|
| Baseline | 1 | 4 | 5 |
| Remediated | 1 | 4 | 5 |
| Total | 2 | 8 | 10 |

Initial execution time: 0.25 seconds.

## Comparative Results

| Security Control | Baseline | Remediated |
|---|---|---|
| HttpOnly | PASS | PASS |
| Explicit SameSite policy | FAIL | FAIL |
| Secure cookie policy | FAIL | FAIL |
| Deletion HTTP method | FAIL | FAIL |
| Logout HTTP method | FAIL | FAIL |

## Observed Configuration

| Configuration | Baseline | Remediated |
|---|---|---|
| SESSION_COOKIE_HTTPONLY | True | True |
| SESSION_COOKIE_SAMESITE | None | None |
| SESSION_COOKIE_SECURE | False | False |
| Note deletion | GET | GET |
| Logout | GET | GET |

## Static Analysis Results

No explicit CSRF token mechanism, Origin validation,
or Referer validation was identified in either application.

No Flask-WTF dependency was declared.

## Findings

Both applications exhibit identical results for the
evaluated CSRF-related security controls.

State-changing GET endpoints and missing explicit
CSRF protection indicate potential CSRF exposure.

No measurable improvement was observed in the
remediated application for the selected criteria.

## Classification

- CWE-352: Potential CSRF exposure
- CWE-614: Missing Secure cookie attribute for HTTPS

## Evidence

- static_analysis.md
- logs/csrf_policy_tests.txt
- screenshots/EXP-005_csrf_policy_test_execution.png
- screenshots/EXP-005_csrf_policy_test_summary.png

## Limitations

Eight failed test executions represent four failed
security criteria evaluated across two applications.

Python None does not mean an explicit SameSite=None
cookie attribute.

The Secure cookie criterion applies to HTTPS deployment.

Browser-level CSRF exploitability was not demonstrated.
The findings must not be interpreted as eight distinct
confirmed vulnerabilities.

## Reproduction

    python -m pytest security_tests/test_csrf.py -v

## Status

COMPLETED — Static and policy evaluation scope.
