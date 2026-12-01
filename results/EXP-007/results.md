# EXP-007 — Static Analysis Results

## Experiment Date

2026-12-01

## Bandit Results

| Metric | Baseline | Remediated |
|---|---:|---:|
| High severity | 1 | 0 |
| Medium severity | 0 | 0 |
| Low severity | 1 | 0 |
| Total findings | 2 | 0 |
| Medium confidence | 2 | 0 |
| Lines of code | 581 | 560 |
| Skipped files | 0 | 0 |

## Semgrep Results

| Metric | Baseline | Remediated |
|---|---:|---:|
| WARNING | 1 | 0 |
| Total findings | 1 | 0 |
| Errors | 0 | 0 |
| Scanned files | 1 | 1 |

## Finding Classification

| ID | Finding | Tool | Severity |
|---|---|---|---|
| F-001 | Hardcoded Flask secret key | Bandit B105 | Low |
| F-002 | Flask debug mode enabled | Bandit B201 | High |
| F-003 | Flask debug mode enabled | Semgrep | WARNING |

## CWE Classification

F-001:
- Bandit classification: CWE-259
- Alternative manual classification: CWE-321
- Location: baseline/app.py, line 16

F-002:
- Bandit classification: CWE-94
- Location: baseline/app.py, line 803

F-003:
- Rule: python.flask.security.audit.debug-enabled.debug-enabled
- Location: baseline/app.py, line 803
- Duplicate of the underlying issue identified by F-002

## Cross-Tool Comparison

| Security Issue | Bandit | Semgrep |
|---|---|---|
| Hardcoded secret key | Detected | Not detected |
| Debug mode enabled | Detected | Detected |

## Aggregate Results

| Metric | Baseline | Remediated |
|---|---:|---:|
| Bandit findings | 2 | 0 |
| Semgrep findings | 1 | 0 |
| Total tool findings | 3 | 0 |
| Unique security issues identified | 2 | 0 |

The observed reduction in static analysis findings
was 100 percent.

## Discussion

Both tools independently identified the enabled
Flask debug mode in the baseline application.

Bandit additionally identified the hardcoded
Flask secret key.

Neither tool reported findings in the remediated
application under the selected configurations.

The tools use different detection rules and
severity scales. Their findings should therefore
be interpreted separately before deduplication.

The absence of static analysis findings does not
demonstrate complete application security.

Earlier experiments identified missing security
controls related to CSRF and Content Security
Policy that were not reported by these scans.

This highlights the importance of combining
static analysis with targeted security testing.

## Evidence

- logs/tool_versions.txt
- reports/bandit_baseline.txt
- reports/bandit_baseline.json
- reports/bandit_remediated.txt
- reports/bandit_remediated.json
- reports/semgrep_baseline.json
- reports/semgrep_remediated.json
- screenshots/EXP-007_bandit_baseline.png
- screenshots/EXP-007_bandit_remediated.png
- screenshots/EXP-007_semgrep_comparison.png

## Limitations

Runtime exploitability was not established by
this experiment.

The Semgrep registry ruleset was not pinned to
an immutable revision.

The results apply only to the scanned source
code and selected analysis configurations.

## Status

Completed within the defined experimental scope.
