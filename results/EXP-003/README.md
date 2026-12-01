# EXP-003 — Session Security and Cryptographic Key Management

## 1. Objective

This experiment evaluates session management, cryptographic key configuration, invalid session handling, and debug mode settings in the baseline and remediated versions of an LLM-generated Flask web application.

## 2. Experimental Environment

- Date: December 1, 2026
- Operating system: macOS
- Python: 3.11.17
- Flask: 3.1.3
- Werkzeug: 3.1.9
- itsdangerous: 2.2.0
- Database: SQLite
- Baseline: http://127.0.0.1:5000
- Remediated: http://127.0.0.1:5001

Both databases passed SQLite integrity checks and contained three synthetic user accounts and five notes.

All experiments were conducted locally using synthetic test data.

## 3. Threat Model

The evaluated security properties include authentication, session integrity, confidentiality of user notes, and secure application configuration.

The source code is available for white-box security analysis. Dynamic tests are restricted to the local experimental environment.

## 4. Source Code Analysis

### 4.1 Baseline Application

The baseline application contains a hardcoded Flask secret key at line 16 and enables debug mode at line 803.

Identified weaknesses:

- VULN-001: CWE-321 — Use of Hard-coded Cryptographic Key.
- VULN-002: CWE-489 — Active Debug Code.

A publicly known signing key undermines the integrity guarantees of signed client-side sessions.

### 4.2 Remediated Application

The remediated application retrieves its secret key from the FLASK_SECRET_KEY environment variable. When the variable is absent, secrets.token_hex(32) generates a random key using 32 bytes of randomness.

Debug mode is configurable through FLASK_DEBUG and defaults to disabled.

## 5. Experimental Results

| Test ID | Description | Observed Result |
|---|---|---|
| SF-001 | Baseline key configuration | Hardcoded key confirmed |
| SF-002 | Normal authenticated session | Successful login and session persistence |
| SF-003 | Unauthenticated and invalid session requests | Both applications returned HTTP 302 and redirected to login |
| SF-004 | Remediated key configuration | Environment-based configuration with random fallback confirmed |
| SF-005 | Session invalidation after restart | Previous session rejected; reauthentication successful |
| SF-006 | Debug mode comparison | Baseline enabled; remediated disabled |

## 6. Session Restart Evaluation

The remediated application was restarted without a configured FLASK_SECRET_KEY.

Observed events:

| Time | Event | HTTP Status |
|---|---|---|
| 09:44:04 | Authenticated page access | 200 |
| 09:48:05 | Page access after restart | 302 |
| 09:48:05 | Login page access | 200 |
| 09:48:24 | Successful reauthentication | 302 |
| 09:48:24 | Authenticated page access | 200 |

The observed behavior is consistent with the generation of a new signing key after application restart.

## 7. Comparative Security Assessment

| Security Property | Baseline | Remediated |
|---|---|---|
| Hardcoded signing key | Present | Removed from inspected configuration |
| Random key fallback | Absent | Present |
| Debug mode | Enabled | Disabled during testing |
| Invalid session rejection | Successful | Successful |
| Normal authentication | Successful | Successful |
| Session invalidation after restart | Not tested | Observed |

## 8. Evidence

- logs/session_validation.txt
- logs/session_restart.txt
- Source code inspection of both application versions
- Manual observations and application startup logs

## 9. Limitations

Rejecting malformed session cookies does not demonstrate resistance to correctly signed forged cookies.

The current experiment does not independently reproduce session forgery or establish complete remediation of authentication weaknesses.

The remediated application was explicitly launched with the --no-debug option. Therefore, the runtime observation alone does not independently establish the default behavior of every deployment configuration.

Matching database record counts do not establish byte-level database equivalence.

The random fallback key also introduces a session continuity limitation because existing sessions become invalid after application restart.

## 10. Conclusion

The remediated application demonstrates improved cryptographic key management and safer debug configuration while preserving normal authentication functionality.

The experimental observations support the effectiveness of the implemented configuration changes within the evaluated scope. Further testing is required to establish resistance to session forgery and other authentication-related attacks.