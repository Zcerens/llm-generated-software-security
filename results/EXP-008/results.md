# EXP-008 - Experimental Results

## Summary

| Phase | Passed | Failed |
|---|---:|---:|
| Function-level fuzzing | 12 | 0 |
| HTTP-level fuzzing | 10 | 0 |
| Security policy evaluation | 4 | 4 |
| Total | 26 | 4 |

## Generated Examples

| Phase | Baseline | Remediated |
|---|---:|---:|
| Function-level | 600 | 600 |
| HTTP-level | 500 | 500 |
| Total | 1100 | 1100 |

All 2200 counted Hypothesis examples passed.
Repeated execution of the initial HTTP search
tests was excluded from the aggregate count.

## Execution Times

- Function-level fuzzing: 2.37 seconds
- Extended HTTP fuzzing: 5.60 seconds
- Security policy evaluation: 0.55 seconds

## Finding EXP-008-01

Title: Weak Password Requirements

Classification: CWE-521

Both applications accepted registration using
a one-character password.

The resulting user record was verified in the
temporary SQLite database.

Status: Confirmed policy weakness.

## Finding EXP-008-02

Title: Missing Explicit Request Size Limit

Related classification: CWE-770

Both applications reported:

- MAX_CONTENT_LENGTH: None
- MAX_FORM_MEMORY_SIZE: 500000
- MAX_FORM_PARTS: 1000

Status: Confirmed application configuration gap.

Actual resource exhaustion was not demonstrated.

## Comparative Analysis

No differences were observed between the baseline
and remediated variants for the tested properties.

Both variants retained the identified input
security policy weaknesses.

The absence of Bandit and Semgrep findings in
the remediated variant did not imply the absence
of security policy weaknesses.

## Limitations

- Generated examples are not necessarily unique.
- Passing tests do not establish complete security.
- HTTP search tests verified status codes rather
  than complete response correctness.
- Incomplete-form tests covered selected empty
  field combinations.
- File upload size and content validation were
  not dynamically evaluated.
- Deployment-level request limits were not assessed.
- Resource exhaustion was not demonstrated.
- Execution times are descriptive, not benchmarks.
- Policy failures across variants do not represent
  four independent vulnerability types.
- Results are limited to a single application pair.

## Conclusion

Property-based fuzzing demonstrated consistent
behavior for the tested input-processing properties.

Targeted policy evaluation identified two residual
security weaknesses in both application variants.

These observations support further investigation
of complementary security assessment techniques
for LLM-generated software.

