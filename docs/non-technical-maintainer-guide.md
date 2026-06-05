# Guide For Non-Technical Maintainers

You do not need to be a programmer to make an open source project easier to
maintain. Maintainers also own clarity, safety, documentation, release rhythm,
community tone, and review discipline.

Maintainer Deck is designed to support that work without asking for API keys,
GitHub tokens, or cloud access.

## What You Can Safely Own

- Writing clear project goals and non-goals.
- Keeping README, roadmap, changelog, and release notes understandable.
- Reviewing whether issues include enough context.
- Asking contributors to avoid secrets, private data, and oversized changes.
- Running preflight checks before publishing changes.
- Deciding which future work belongs on the roadmap.

## A Safe Weekly Routine

Run this from the project folder:

```powershell
python scripts/preflight.py
```

For a shorter plain-language summary, run:

```powershell
python -m maintainer_deck doctor .
```

Before publishing publicly, run the stricter check:

```powershell
python -m maintainer_deck publish-check .
```

If it reports GitHub metadata placeholders, preview the update first:

```powershell
python -m maintainer_deck metadata . --owner YOUR-GITHUB-USERNAME --repo YOUR-REPO
```

Only after reviewing the preview, apply it:

```powershell
python -m maintainer_deck metadata . --owner YOUR-GITHUB-USERNAME --repo YOUR-REPO --apply
```

Then review:

- Did tests pass?
- Did the checklist result stay clear enough for human review?
- Did the secret scan report anything?
- Does `git status` show only files you expected?

If anything looks surprising, stop and ask for a technical review before
committing or publishing.

## Before Making A Repository Public

- Confirm `.env` does not exist in the repository.
- Confirm `.env.example` contains placeholders only.
- Read `SECURITY.md`.
- Read `PRIVACY.md`.
- Read `docs/threat-model.md`.
- Read `docs/codex-workflows.md` before asking Codex to make changes.
- Read `CONTRIBUTING.md`.
- Run `python scripts/preflight.py`.
- Preview and apply repository metadata only after confirming the public GitHub
  username and repository name.
- Run `python -m maintainer_deck publish-check .`.
- Read `docs/use-cases.md` for the workflow that matches your situation.
- Read `docs/community-outreach.md` before asking for public feedback.
- Use `docs/checklists/github-publication.md` before sharing a new public
  repository link widely.
- Do not publish screenshots that show API keys, private email addresses,
  tokens, local private paths, or account dashboards.
- Confirm your Git author email is safe to publish before making commits that
  may later be pushed to GitHub. See
  [git-author-email-privacy.md](git-author-email-privacy.md).

For a step-by-step Windows publishing path, read
[windows-first-publish-guide.md](windows-first-publish-guide.md).

## Working With Codex Or Technical Contributors

Good requests are specific and bounded:

```text
Please add a test for dry-run behavior in the init command. Do not change
network behavior, do not add dependencies, and run preflight before finishing.
```

Riskier requests need extra review:

- Anything involving API keys.
- Anything involving GitHub tokens.
- Anything that publishes, deploys, tags, or pushes automatically.
- Anything that adds network calls.
- Anything that changes dependency or package publishing behavior.

More examples are in [codex-workflows.md](codex-workflows.md).

For plain-language definitions of common project terms, read
[glossary.md](glossary.md).

## Useful Maintainer Questions

- Is this change understandable to a new contributor?
- Does this change make review easier?
- Does this change introduce hidden costs or credentials?
- Can the project still run locally without secrets?
- Is the README still true?
