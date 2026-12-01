# EXP-007 — Static Application Security Testing

## Objective

Evaluate and compare the baseline and remediated
applications using automated static analysis tools.

## Tools

- Bandit 1.9.4
- Semgrep 1.187.0
- Python 3.11.17
- macOS

## Scope

- applications/baseline/app.py
- applications/remediated/app.py

## Test Cases

| ID | Tool | Application |
|---|---|---|
| SAST-001 | Bandit | Baseline |
| SAST-002 | Bandit | Remediated |
| SAST-003 | Semgrep | Baseline |
| SAST-004 | Semgrep | Remediated |

## Methodology

Bandit was executed recursively against both
application directories using its default rules.

Semgrep was executed against both application
directories using the p/python ruleset.

Text and JSON reports were retained where applicable.

Findings were compared by rule identifier, severity,
source location, and underlying security issue.

Duplicate findings across tools were distinguished
from unique security issues.

No application source code was modified during
this experiment.

## Limitations

Static analysis does not establish the absence of
all vulnerabilities.

The Semgrep registry ruleset was not pinned to an
immutable revision, which limits exact reproducibility.
