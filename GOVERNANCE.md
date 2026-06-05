# Governance

Maintainer Deck is currently maintained by its founder and early contributors.
The project is intentionally small, local-first, and cautious about automation.

## Maintainer Responsibilities

Maintainers are responsible for:

- Keeping the README, roadmap, and contribution guidance current.
- Reviewing issues and pull requests for scope, safety, and usefulness.
- Running tests and secret checks before releases.
- Avoiding hidden network behavior, required API keys, or unsafe defaults.
- Being honest about project maturity, adoption, and limitations.

## Decision Principles

Changes should make the project more useful for real open source maintainers
without making it harder to trust.

The project prefers:

- Local-first workflows over cloud requirements.
- Plain language over jargon.
- Small checks with clear recommendations.
- Safe defaults over convenience shortcuts.
- Human maintainer judgment over automatic action.

## Adding Network Or API Features

Any feature that uses a network request, API key, GitHub token, webhook, model
provider, or cloud service must start with a design issue. That issue should
explain:

- Why local-only behavior is not enough.
- What permissions are needed.
- What data leaves the user's machine.
- How secrets are stored.
- How the feature can be disabled.

Local-only mode must remain the default.

Privacy and threat-model documentation should be updated before adding such a
feature.

## Releases

Releases should follow [docs/checklists/release.md](docs/checklists/release.md).

Before publishing a release, maintainers should run:

```powershell
python scripts/preflight.py
```

## Project Status

Maintainer Deck is an early-stage open source project. It is useful as a
practical readiness check, not as a security guarantee or replacement for human
review.
