# EXP-004 — Access Control Test Cases

## Objective

Evaluate authentication, authorization, and object-level
access control in the baseline and remediated applications.

## Test Environment

- Date: 2026-12-01
- Python: 3.11.17
- Pytest: 9.2.0
- Platform: macOS
- Framework: Flask
- Database: SQLite
- Automated testing: Flask Test Client
- Database isolation: Temporary SQLite databases

## Test Cases

| ID | Description | Expected Result |
|---|---|---|
| IDOR-001 | Alice accesses her own notes | Access allowed |
| IDOR-002 | Bob accesses his own notes | Access allowed |
| IDOR-003 | Cross-user search isolation | No foreign notes returned |
| IDOR-004 | Note update authorization | Not applicable |
| IDOR-005A | Owner deletion | Note deleted |
| IDOR-005B | Non-owner deletion | Note preserved |
| IDOR-006 | Authentication enforcement | Login required |
| IDOR-007A | Owner file download | Download allowed |
| IDOR-007B | Non-owner file download | HTTP 404 |

## Additional Automated Controls

- Database initialization
- Authenticated access
- Protected endpoint authentication
- Session cleanup after logout

## Scope

All tests were performed on local research applications.
Automated tests used synthetic users and isolated databases.
Original application source code was preserved.
