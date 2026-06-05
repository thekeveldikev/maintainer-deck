# Threat Model

Maintainer Deck helps maintainers catch obvious repository-readiness and secret
hygiene issues. It is not a vulnerability scanner, penetration test, or
professional security audit.

## Assets We Want To Protect

- API keys, tokens, passwords, and private keys.
- `.env` files and local configuration.
- Private repository contents.
- Local filesystem paths that may reveal sensitive context.
- Maintainer trust in published reports and recommendations.

## Trust Boundaries

Maintainer Deck runs locally. In the current MVP, it should not cross these
boundaries:

- No network access for core commands.
- No cloud service dependency.
- No GitHub token or API key requirement.
- No automatic commits.
- No automatic pushes.
- No automatic issue, pull request, tag, or release creation.

## Main Risks

### Accidental Secret Publication

A maintainer may accidentally commit `.env`, tokens, private keys, or generated
reports that include sensitive context.

Mitigations:

- `.env` and common key formats are ignored in `.gitignore`.
- The secret scan redacts findings before printing.
- Reports show the repository folder name instead of the full local path.
- `publish-check` fails when warnings or possible secrets remain.
- Release docs tell maintainers to run preflight and review Git status.

### False Confidence

A clean checklist result or high JSON score could be mistaken for a guarantee
that the project is secure, adopted, important, or ready for public trust.

Mitigations:

- Reports state that Maintainer Deck is not a security guarantee.
- Human-facing reports lead with check counts instead of a prominent numeric
  score.
- Security docs explain that human review is still required.
- The tool focuses on practical readiness, not exploit discovery.

### Placeholder Publication

A maintainer may publish a repository with placeholder URLs or inaccurate
metadata.

Mitigations:

- The scanner warns about repository metadata placeholders.
- `publish-check` blocks public-release readiness until warnings are resolved.
- The `metadata` command previews changes before writing.

### Unsafe Future Integrations

Future GitHub or AI integrations could introduce token handling, data sharing,
or permission risks.

Mitigations:

- Governance requires design review before network or API features.
- Dependency changes require review under `docs/dependency-policy.md`.
- Automation changes require review under `docs/automation-policy.md`.
- Privacy docs require optional, documented, off-by-default network behavior.
- Local-only mode remains a project principle.

## Out Of Scope

- Detecting every possible secret format.
- Determining whether dependencies are vulnerable.
- Proving a repository is safe to deploy.
- Replacing human security review.
- Rewriting Git history after an exposure.

## Maintainer Review Checklist

Before publishing:

- Run `python scripts/preflight.py`.
- Run `python -m maintainer_deck publish-check .`.
- Confirm `.env` is absent from Git.
- Confirm generated reports do not include private data before sharing.
- Confirm no public text claims security guarantees.
