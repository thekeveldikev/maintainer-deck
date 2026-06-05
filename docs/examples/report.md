# Example Maintainer Deck Report

```text
Maintainer Deck Report
Repository: example-project
Checklist result: 14 passed, 3 needs attention, 2 missing or failing

Summary:
- 14 checks passed
- 3 checks need attention
- 2 checks are missing

Top actions:
1. Add SECURITY.md so users know how to report vulnerabilities.
2. Add a pull request template to make reviews more consistent.
3. Add a release checklist before publishing v0.1.0.

Security:
- PASS: .env is not present in the repository root.
- PASS: No obvious secret-like values were found.
- FAIL: SECURITY.md is missing.

Contributor Onboarding:
- PASS: README.md exists.
- PASS: CONTRIBUTING.md exists.
- WARN: Issue templates are missing.

Release Readiness:
- PASS: CHANGELOG.md exists.
- FAIL: Release checklist is missing.
```

The exact checklist result depends on repository contents and may change as
Maintainer Deck adds more checks. It does not prove adoption, security,
criticality, or ecosystem importance.
