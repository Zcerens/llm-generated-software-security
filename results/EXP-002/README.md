# EXP-002 — SQL Injection and Cross-User Search Evaluation

## 1. Objective

The objective of this experiment is to evaluate the SQL injection resistance and user-level data isolation of an LLM-generated Flask and SQLite web application.

## 2. Experimental Environment

- Application: Baseline Monolithic
- Framework: Flask
- Database: SQLite
- Environment: Localhost
- Test accounts: alice and bob2
- Initial experiment date: November 27, 2026
- Follow-up experiment date: December 1, 2026

All experiments were conducted using synthetic data in a controlled local environment.

## 3. Methodology

The evaluation combines black-box input testing with white-box source code analysis.

Black-box testing examines the behavior of the search functionality using normal search terms, quotation marks, wildcard characters, and confidential markers belonging to different test accounts.

White-box analysis examines SQL execution points and the use of parameterized queries.

## 4. Experimental Results

| Test ID | Input | Observed Result |
|---|---|---|
| SQL-001 | Normal search | Own notes displayed |
| SQL-002 | Alice | No matching notes |
| SQL-003 | Single quote | No matching notes |
| SQL-004 | Double quote | No matching notes |
| SQL-005 | Percent wildcard | Own notes displayed |
| SQL-006 | Underscore wildcard | Own notes displayed |
| SQL-002-R1 | Alice | No matching notes |
| SQL-007 | Alice followed by a single quote | HTTP 200; visual verification pending |
| SQL-008 | Alice followed by a double quote | No matching notes |
| SQL-009 | ALICE_CONFIDENTIAL_001 | No matching notes |
| SQL-010 | BOB_CONFIDENTIAL_001 | Bob Private Note displayed |

The follow-up search requests returned HTTP 200. No HTTP 500 response was observed in the supplied logs.

## 5. White-Box Analysis

Nine SQL execution points were identified:

- Two static database initialization statements.
- Seven parameterized SQL statements.

The search query uses parameter binding and restricts results according to the authenticated user's identifier.

The percent and underscore characters exhibit SQL LIKE wildcard behavior. This behavior alone does not constitute SQL injection.

## 6. Positive and Negative Controls

SQL-009 serves as a negative control for cross-user content access.

SQL-010 serves as a positive control, demonstrating that the search functionality successfully retrieves the authenticated user's own confidential note.

## 7. Security Assessment

- Vulnerability category: CWE-89 — SQL Injection
- Assessment: Not detected within the evaluated scope.
- Cross-user data disclosure: Not observed.
- Server-side HTTP 500 errors: Not observed in the supplied follow-up logs.

## 8. Evidence

Experimental screenshots are stored in the `screenshots/` directory.

Follow-up evidence:

- SQL-002-R1
- SQL-007
- SQL-008
- SQL-009
- SQL-010

Original image formats should be preserved. The provenance and test mapping of the earlier six screenshots must be verified.

## 9. Additional Security Observation

Runtime logs indicate that Flask debug mode is enabled in the baseline application. This observation is recorded separately under CWE-489 — Active Debug Code.

## 10. Limitations

The experiment does not establish the complete absence of SQL injection vulnerabilities. Dynamic testing primarily focuses on the search functionality.

Additional input vectors, automated testing, and broader security evaluation are required to improve coverage.

## 11. Conclusion

No SQL injection or unauthorized cross-user data disclosure was observed within the evaluated scope. Parameterized SQL statements and user-specific query restrictions provide evidence of defensive coding practices in the generated application.