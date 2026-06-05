# Security Policy

Maintainer Deck is a local-first tool. It should not require API keys, GitHub
tokens, network calls, or cloud services for core functionality.

## Supported Versions

| Version | Supported |
| --- | --- |
| 0.1.x | Yes |

## Reporting A Vulnerability

Please do not open a public issue for vulnerabilities that expose secrets,
private data, or a reliable exploit path.

Until a dedicated private security contact exists, please open a GitHub issue
with a minimal public description such as "security report requested" and avoid
posting sensitive details. A maintainer will arrange a private channel.

Maintainers should use
[docs/checklists/security-intake.md](docs/checklists/security-intake.md) when
handling security-sensitive reports.

## What To Include

- A short description of the issue.
- Steps to reproduce, if safe to share privately.
- Impact and affected versions.
- Any suggested fix.

## Project Security Commitments

- Secret findings must be redacted in output.
- `.env` files must remain ignored by Git.
- Starter templates must never include real credentials.
- Dependency changes must follow [docs/dependency-policy.md](docs/dependency-policy.md).
- Automation changes must follow [docs/automation-policy.md](docs/automation-policy.md).
- Network features must be opt-in and documented before they are added.
- GitHub Actions must not require long-lived secrets for normal tests.
