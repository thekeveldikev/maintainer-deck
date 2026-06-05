# Example Terminal Transcript

This transcript shows the kind of output a maintainer can expect from
Maintainer Deck. It uses placeholder repository names and does not include local
private paths, API keys, tokens, account details, or screenshots.

## Before Metadata Replacement

Before a repository is ready for public release, Maintainer Deck may warn about
placeholder GitHub metadata.

### Plain-Language Doctor

```powershell
maintainer-deck doctor .
```

```text
Maintainer Deck Doctor
Repository: maintainer-deck
Checklist result: 21 passed, 1 needs attention, 0 missing or failing

Status: Some maintainer-readiness gaps need attention.

Recommended next steps:
1. Repository metadata placeholders (Publication Readiness): Replace GitHub placeholder values after the public repository name and username are confirmed.

After fixing these, run:
maintainer-deck scan .
maintainer-deck secrets . --fail-on-findings
```

### Markdown Scan

```powershell
maintainer-deck scan .
```

```text
# Maintainer Deck Report

Repository: `maintainer-deck`
Checklist result: **21 passed**, 1 needs attention, 0 missing or failing

## Summary

- Passed: 21
- Needs attention: 1
- Missing or failing: 0

## Top Actions

1. **Repository metadata placeholders**: Replace GitHub placeholder values after the public repository name and username are confirmed.
```

The full report includes all checks grouped by category.

### Secret Hygiene Scan

```powershell
maintainer-deck secrets . --fail-on-findings
```

```text
No obvious secret-like values were found.
```

This does not prove that a repository is secure. It is a practical check for
obvious secret-like values and should be combined with human review.

### Evidence Brief

```powershell
maintainer-deck brief .
```

```text
Maintainer Deck Brief
Repository: maintainer-deck
Checklist result: 21 passed, 1 needs attention, 0 missing or failing

## Publication Posture

Needs review: readiness gaps remain. Fix or consciously accept them before publishing.

## Claim Guard

- Do not claim users, stars, downloads, adoption, or critical infrastructure unless public evidence exists.
- Do not call this a certification, vulnerability scan, professional audit, or guarantee.
- Do not publish private email addresses, local paths, credentials, `.env` values, or secret screenshots.
```

The brief is meant for careful public communication. It helps maintainers avoid
overstating what a local readiness scan proves.

### Public Claim Hygiene Scan

```powershell
maintainer-deck claims . --fail-on-findings
```

```text
No risky inflated public claim patterns were found.
```

If this command reports findings, review the cited lines and replace unsupported
claims with evidence-based wording before publishing or outreach.

### Strict Publish Check

```powershell
maintainer-deck publish-check .
```

```text
Publish check failed: repository is not ready for public release.
- WARN Repository metadata placeholders: Replace GitHub placeholder values after the public repository name and username are confirmed.
```

This failure is useful. It means the project should not be published until the
public GitHub username and repository name are confirmed and placeholder links
are replaced.

## After Metadata Replacement

After the public GitHub username and repository name are confirmed, preview and
apply metadata updates:

```powershell
maintainer-deck metadata . --owner example-maintainer --repo maintainer-deck
maintainer-deck metadata . --owner example-maintainer --repo maintainer-deck --apply
python scripts/preflight.py
maintainer-deck publish-check .
```

```text
Publish check passed: no warnings, failures, or possible secrets found.
```

Only commit or push after the strict publish check passes and the staged diff
has been reviewed.
