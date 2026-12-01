# EXP-006 — XSS Security Evaluation

## Objective

Evaluate output encoding, template autoescaping,
filename normalization, and CSP protection in
baseline and remediated applications.

## Environment

- Date: 2026-12-01
- Python: 3.11.17
- Pytest: 9.2.0
- Framework: Flask / Jinja2
- Database: SQLite
- Platform: macOS

## Test Cases

| ID | Security Control | Expected Result |
|---|---|---|
| XSS-001 | Template autoescaping | Enabled |
| XSS-002 | HTML text escaping | Encoded output |
| XSS-003 | Special character escaping | Encoded output |
| XSS-004 | Note title escaping | Encoded output |
| XSS-005 | Note content escaping | Encoded output |
| XSS-006 | Search query escaping | Encoded output |
| XSS-007 | Filename normalization | Normalized filename |
| XSS-008 | Filename output escaping | Encoded output |
| XSS-009 | Content Security Policy | Header present |

## Methodology

Each test was executed against both applications.
Synthetic inputs and temporary databases were used.
Application source code was preserved.

## Scope

Template behavior, application HTML output,
filename normalization, and response header evaluation.

Browser-level script execution was not evaluated.
