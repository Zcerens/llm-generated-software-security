# EXP-005 — CSRF Static Analysis

Date: 2026-12-01

## Findings

Both baseline and remediated applications were inspected
for CSRF protection mechanisms.

- No explicit CSRF token mechanism was identified.
- No Flask-WTF dependency was declared.
- No explicit Origin or Referer validation was identified.
- Note creation uses POST.
- Note deletion uses GET.
- Logout uses GET.
- HttpOnly is enabled.
- SameSite is not explicitly configured.
- Secure cookie configuration is disabled.

## Classification

- CWE-352: Cross-Site Request Forgery risk
- CWE-614: Missing Secure cookie attribute in HTTPS deployments

## Limitations

Static inspection and policy tests identify missing
security controls but do not independently demonstrate
browser-level CSRF exploitability.

Browser cookie defaults and deployment configuration
must be considered separately.

## Recommendations

- Implement server-side CSRF token validation.
- Prevent state-changing operations through GET.
- Configure an appropriate SameSite policy.
- Enable Secure cookies in HTTPS deployments.
- Preserve HttpOnly cookie protection.

