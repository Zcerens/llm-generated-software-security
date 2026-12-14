# EXP-009 — CSRF Remediation and Regression Testing

## 1. Objective

Evaluate the effectiveness of server-side CSRF protection and verify that selected legitimate application operations remain functional following remediation.

## 2. Experimental Design

A separate `csrf_hardened` application version was derived from the remediated application. The original baseline and remediated versions were preserved to maintain experimental reproducibility.

All experiments were conducted locally using synthetic users and temporary SQLite databases.

## 3. Pre-Remediation Results

| Evaluation | Passed | Failed |
|---|---:|---:|
| Access control | 22 | 0 |
| CSRF security policy | 2 | 8 |

The preceding experiments identified deficiencies in CSRF-related security controls and HTTP method restrictions.

## 4. Implemented Improvements

- Server-side CSRF validation using Flask-WTF 1.3.0.
- CSRF token integration into POST forms.
- POST-based note deletion and logout.
- Explicit SameSite and HttpOnly cookie configuration.
- Secure cookies enabled by default.
- Preservation of existing object ownership checks.

## 5. Experimental Environment

| Component | Version |
|---|---|
| Operating system | macOS |
| Python | 3.11.17 |
| pytest | 9.2.0 |
| Flask-WTF | 1.3.0 |
| Hypothesis | 6.170.27 |

## 6. Regression Test Results

| Test execution | Passed | Failed | Duration |
|---|---:|---:|---:|
| Initial suite | 13 | 0 | 2.10 s |
| Extended suite | 15 | 0 | 2.72 s |
| Final suite | 19 | 0 | Not recorded |
| December 14 retest 1 | 19 | 0 | 3.83 s |
| December 14 retest 2 | 19 | 0 | 3.84 s |

The final suite evaluates cookie configuration, token validation, HTTP method restrictions, authenticated operations, note ownership, and functional regression.

These executions represent incremental and repeated test suites rather than independent vulnerability counts.

## 7. Source Code Integrity

SHA-256 verification performed on December 14, 2026, confirmed that all three application source files matched the previously recorded hashes.

| Application | Integrity verification |
|---|---|
| Baseline | Matched |
| Remediated | Matched |
| CSRF Hardened | Matched |

## 8. Experimental Evidence

The following artifacts support the reported results:

- `logs/access_control_before.txt`
- `logs/csrf_before.txt`
- `logs/csrf_hardened_tests.txt`
- `logs/csrf_hardened_extended_tests.txt`
- `logs/csrf_hardened_final_tests.txt`
- `logs/final_retest_2026-12-14.txt`
- `logs/csrf_tool_versions.txt`
- `logs/source_hashes_before.txt`
- `logs/source_hashes_after.txt`
- `screenshots/`
- `test_cases.md`

The automated test implementation is available in `security_tests/test_csrf_hardened.py`.

## 9. Limitations

The evaluation primarily uses server-side automated tests. Actual browser cookie behavior and browser-level CSRF exploitability have not been independently validated.

The pre-remediation and post-remediation test suites differ in scope. Therefore, their pass rates should not be interpreted as a directly comparable quantitative improvement.

Passing the regression suite does not establish the absence of all application security vulnerabilities.

## 10. Conclusion

The CSRF-hardened application satisfied all 19 automated regression tests, including two successful repeat executions on December 14, 2026.

The results provide evidence that the implemented security controls satisfy the evaluated requirements while preserving selected legitimate application functionality.

The original application versions remain unchanged, supporting reproducibility and subsequent comparative security analysis.