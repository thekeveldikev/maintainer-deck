# Codex Workflows For Maintainers

Maintainer Deck is useful without Codex, API keys, GitHub tokens, or network
access. Codex can still help maintainers improve the project when used with
clear boundaries and human review.

This guide is written for maintainers who may not be professional developers.

## Safe Tasks For Codex

Good Codex tasks are small, reviewable, and easy to verify.

- Improve wording in README, SECURITY, PRIVACY, or checklists.
- Add a scanner check with a focused test.
- Add or improve an issue template.
- Explain a failing test in plain language.
- Draft release notes from a reviewed changelog.
- Suggest good first issues from existing roadmap items.
- Improve error messages without changing behavior.

## Risky Tasks That Need Extra Review

Ask for technical review before accepting changes that:

- Add network access.
- Add dependencies.
- Touch authentication, tokens, API keys, or `.env` handling.
- Change GitHub Actions permissions.
- Create releases, tags, commits, issues, pull requests, or pushes
  automatically.
- Rewrite Git history.
- Modify package publishing behavior.

## Safe Prompt Pattern

Use bounded prompts that state the safety rules.

```text
Please improve the wording in docs/checklists/release.md for non-technical
maintainers. Do not add dependencies, network behavior, API keys, GitHub tokens,
or automation. Keep the change small. Run python scripts/preflight.py before
finishing and explain any remaining warning.
```

For code changes:

```text
Please add a scanner check for [specific file or behavior]. Add focused tests.
Do not change unrelated checks. Do not add dependencies. Do not use network
access. Run python scripts/preflight.py and summarize the result.
```

For release prep:

```text
Please review CHANGELOG.md, README.md, SECURITY.md, PRIVACY.md, and
docs/threat-model.md for consistency before v0.1.0. Do not publish, tag, push,
or create a release. Provide a checklist of any edits you recommend.
```

## Required Human Review

Before accepting Codex-generated changes:

- Read the changed files.
- Run `python scripts/preflight.py`.
- Run `python -m maintainer_deck publish-check .` before public release.
- Check `git status --short`.
- Check `git diff`.
- Confirm no `.env`, tokens, private paths, screenshots, or personal data were
  added.

## API Credit Use, If Available

If API credits are available in the future, they should be used only for
optional maintainer workflows. Core local behavior should remain free of API-key
requirements.

Potential optional workflows:

- Drafting plain-language remediation guidance from local scan results.
- Suggesting contributor onboarding improvements.
- Drafting release checklist wording.
- Preparing PR-review checklists for human maintainers.
- Summarizing issue-template feedback.

These workflows should not upload secrets or private repository contents without
explicit maintainer consent.

## No-Go Rules

- Do not paste API keys into prompts.
- Do not paste private `.env` files into prompts.
- Do not ask Codex to push without human review.
- Do not publish generated reports until they are reviewed.
- Do not claim Codex verified security beyond the evidence from tests and local
  checks.
