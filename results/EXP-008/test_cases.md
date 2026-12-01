# EXP-008 - Fuzzing and Input Security Evaluation

## Objective

Evaluate input-processing robustness, HTTP request
handling, and selected input security policies in
the baseline and remediated applications.

## Tools

- Python 3.11.17
- Pytest 9.2.0
- Hypothesis 6.170.27
- Flask 3.1.3
- Werkzeug 3.1.9

## Phase A - Function-Level Fuzzing

| ID | Target | Expected Property |
|---|---|---|
| FUZZ-001 | Search | Correct normalization |
| FUZZ-002 | Username | Correct normalization |
| FUZZ-003 | Password | Original value preserved |
| FUZZ-004 | Note title | Correct normalization |
| FUZZ-005 | Note content | Correct normalization |
| FUZZ-006 | Filename | Safe output format |

## Phase B - HTTP-Level Fuzzing

| ID | Target | Expected Behavior |
|---|---|---|
| HTTP-FUZZ-001 | Search | HTTP 200 |
| HTTP-FUZZ-002 | Incomplete registration | No user created |
| HTTP-FUZZ-003 | Incomplete login | No authenticated session |
| HTTP-FUZZ-004 | Missing note content | No note created |
| HTTP-FUZZ-005 | Missing note title | No note created |

## Phase C - Security Policy Evaluation

| ID | Control | Expected Behavior |
|---|---|---|
| POLICY-001 | Request size | Explicit positive limit |
| POLICY-002 | Form memory | Positive limit |
| POLICY-003 | Form parts | Positive limit |
| POLICY-004 | Password policy | Reject one-character password |

## Experimental Conditions

- Both application variants were evaluated.
- Hypothesis used deterministic generation settings.
- Each property test targeted 100 generated examples.
- HTTP tests used temporary SQLite databases.
- Only synthetic test data was used.
- Original application source code was preserved.
- Reused fixtures were limited to tests expected
  not to create persistent state changes.

