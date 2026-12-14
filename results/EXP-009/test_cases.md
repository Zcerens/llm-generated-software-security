# EXP-009 - Controlled CSRF Demonstration

## Objective

Evaluate the security implications of missing
CSRF protections in a controlled local environment.

## Experimental Scope

- Baseline application
- Remediated application
- Synthetic users and notes
- Isolated temporary SQLite databases
- Local test environment only

## Test Cases

| ID | Objective |
|---|---|
| CSRF-009-01 | Establish initial application state |
| CSRF-009-02 | Verify state-changing HTTP methods |
| CSRF-009-03 | Evaluate CSRF protection behavior |
| CSRF-009-04 | Compare application state |
| CSRF-009-05 | Evaluate remediation |
| CSRF-009-06 | Verify functional regression |

## Success Criteria

State-changing operations must require appropriate
HTTP methods and valid CSRF protection.

Unauthorized requests must not modify stored data.

Legitimate authenticated operations must remain
functional after remediation.

## Research Integrity

The original baseline source code must be preserved.

No artificial vulnerabilities will be introduced.

Browser-level exploitability must be distinguished
from server-side policy weaknesses.

All conclusions must be supported by experimental
evidence.

