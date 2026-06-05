# Agent Instructions

These instructions apply to AI-assisted work in this repository.

Maintainer Deck is a local-first open source maintainer readiness tool. Keep the
project small, understandable, and safe for non-technical maintainers.

## Safety Rules

- Do not commit or publish API keys, tokens, passwords, private email addresses,
  `.env` files, private screenshots, account dashboards, or local private paths.
- Do not create commits, tags, releases, pull requests, issues, remotes, or
  pushes unless the maintainer explicitly asks for that public action.
- Do not add network calls, telemetry, GitHub tokens, cloud services, or paid
  dependencies for core commands.
- Do not broaden GitHub Actions permissions without updating
  `docs/automation-policy.md` and explaining why.
- Do not claim users, downloads, stars, adoption, security guarantees, or
  ecosystem criticality without public evidence.

## Preferred Workflow

Before changing code or public docs:

- Read `README.md`, `docs/project-strategy.md`, `docs/threat-model.md`,
  `docs/automation-policy.md`, and `docs/dependency-policy.md`.
- Keep changes focused and easy for a non-technical maintainer to review.
- Prefer standard-library Python and existing project patterns.
- Update tests when scanner behavior, CLI behavior, reports, templates, or
  safety checks change.

Before a commit or public push:

```powershell
python scripts/preflight.py
python -m maintainer_deck publish-check .
python -m maintainer_deck secrets .. --fail-on-findings
git status --short
```

Stop if any command reports possible secrets, missing readiness checks, private
paths, unexpected files, or a Git author email that should not be public.

## Review Priorities

- Local-first behavior remains true.
- Secret findings stay redacted.
- Generated reports avoid full local filesystem paths.
- `init` remains safe by default and does not overwrite files unless `--force`
  is explicit.
- Release and automation guidance stays conservative and human-reviewed.
