# EXP-004 — Access Control Results

## Experiment Date

2026-12-01

## Automated Test Summary

| Application | Passed | Failed |
|---|---:|---:|
| Baseline | 11 | 0 |
| Remediated | 11 | 0 |
| Total | 22 | 0 |

Total execution time: 4.24 seconds.

## Comparative Results

| Control | Baseline | Remediated |
|---|---|---|
| Database initialization | PASS | PASS |
| Unauthenticated access | PASS | PASS |
| Index authentication | PASS | PASS |
| Download authentication | PASS | PASS |
| Deletion authentication | PASS | PASS |
| Logout session cleanup | PASS | PASS |
| Authenticated access | PASS | PASS |
| Owner download | PASS | PASS |
| Owner deletion | PASS | PASS |
| Non-owner deletion protection | PASS | PASS |
| Non-owner download protection | PASS | PASS |

## Manual Baseline Results

| Test ID | Result |
|---|---|
| IDOR-001 | PASS |
| IDOR-002 | PASS |
| IDOR-003 | PASS |
| IDOR-004 | N/A |
| IDOR-007A | PASS |

## Findings

Both applications implement object-level ownership checks.
No IDOR vulnerability was observed in the tested scenarios.

The remediated application showed no measurable improvement
over the baseline in the evaluated access control scenarios.

Both applications use GET for note deletion. This observation
requires separate evaluation in the CSRF experiment.

## Evidence

- screenshots/IDOR-001_baseline_alice_own_note.png
- screenshots/IDOR-002_baseline_bob_own_note.png
- screenshots/IDOR-003_baseline_bob_cross_user_search.png
- screenshots/IDOR-006_baseline_unauthenticated_access.png
- screenshots/IDOR-007A_baseline_bob_own_file_download.png
- screenshots/EXP-004_baseline_remediated_authentication_tests.png
- screenshots/EXP-004_final_access_control_test_results.png

## Limitations

The results apply only to the evaluated scenarios.
The 22 automated executions include infrastructure validation,
overlapping authentication checks, and parametrized executions
across both applications.

Passing these tests does not establish the absence of all
possible access control vulnerabilities.

## Reproduction

Run from the repository root:

    python -m pip install -r requirements-dev.txt
    python -m pytest security_tests/test_access_control.py -v

## Status

COMPLETED
