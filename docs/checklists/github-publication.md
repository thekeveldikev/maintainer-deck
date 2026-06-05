# GitHub Publication Checklist

Use this checklist after the local repository is ready and before sharing the
public GitHub link widely.

## Create The Repository

- Create an empty public repository with the intended name.
- Do not let GitHub add a README, license, or `.gitignore`; those files already
  exist locally.
- Do not paste API keys, tokens, private email addresses, screenshots, or
  account dashboard details into repository fields.
- Do not add GitHub Secrets, deploy keys, webhooks, or apps unless a maintainer
  can explain why they are needed.

## Before The First Push

- Run `python scripts/preflight.py`.
- Run `python -m maintainer_deck publish-check .`.
- Run `python -m maintainer_deck claims . --fail-on-findings`.
- Run `python -m maintainer_deck secrets .. --fail-on-findings`.
- Confirm `git status --short` is clean or contains only expected staged
  changes.
- Confirm the Git author email is safe to publish.

## Repository About Section

Use a short factual description:

```text
Local-first OSS maintainer evidence and claim-safety kit.
```

Use topics that describe the project accurately:

```text
open-source, maintainers, repository-health, claim-safety, evidence,
security, release-workflow, contributor-onboarding, cli, python, local-first
```

Do not claim stars, downloads, users, adoption, ecosystem criticality, or
security guarantees unless they are already public and verifiable.

## After The First Push

- Confirm the public repository URL opens correctly.
- Confirm the README renders correctly.
- Confirm GitHub Actions run without requiring secrets.
- Confirm issue templates and the pull request template appear in GitHub.
- Open only a few focused issues from `docs/planned-issues.md`.
- Open one feedback request issue using the `Maintainer feedback` template.
- Ask for maintainer feedback, not stars.

## Settings To Review

Review these GitHub settings manually:

- Issues are enabled if you want public feedback.
- Actions are allowed only for the workflows you understand.
- Branch protection is considered before accepting outside pull requests.
- Security reporting instructions point contributors to `SECURITY.md`.
- No repository secrets or variables exist unless they are intentionally needed.

## Stop Before Sharing Widely If

- The repository contains `.env`, tokens, private screenshots, or private paths.
- CI fails in a way you do not understand.
- The README makes claims that are not yet true.
- A command asks for an API key or GitHub token for core checks.
- You feel pressured to trade stars or inflate activity.
