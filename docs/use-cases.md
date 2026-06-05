# Use Cases

Maintainer Deck is built for practical open source maintenance work. These use
cases describe when a maintainer might run it and what decision it helps with.

## Before Making A Repository Public

Run:

```powershell
maintainer-deck doctor .
maintainer-deck publish-check .
```

This helps catch missing maintainer documents, unreplaced GitHub placeholders,
and obvious secret hygiene issues before a repository is public.

Useful for:

- New open source projects.
- Internal projects moving into public view.
- Non-technical founders preparing a project for contributor feedback.

## Before Public Claims Or Applications

Run:

```powershell
maintainer-deck brief .
maintainer-deck evidence .
maintainer-deck claims . --fail-on-findings
```

Then review [evidence-brief.md](evidence-brief.md) before writing README claims,
release announcements, grant applications, community posts, or program
applications.

This helps maintainers separate:

- What the repository can support with local evidence.
- What still needs public evidence.
- What a non-technical maintainer can own.
- What needs technical review.

The brief is especially useful when a project is early and should avoid claiming
stars, downloads, adoption, criticality, certification, or security review it
does not yet have.

## Before Asking For Contributors

Run:

```powershell
maintainer-deck scan . --format html --output maintainer-report.html
```

Then review contributor-facing items:

- README.
- CONTRIBUTING.
- Issue templates.
- Pull request template.
- Good first issue guide.
- Code of conduct.

This helps maintainers avoid inviting contributors into an unclear process.

## When Triaging Issues

Run:

```powershell
maintainer-deck doctor .
```

Then use [checklists/issue-triage.md](checklists/issue-triage.md) to check:

- Does the issue include enough context to act?
- Does it need a label from [labels.md](labels.md), such as `bug`,
  `documentation`, `enhancement`, or `needs info`?
- Is it a duplicate?
- Is it small and safe enough for `good first issue`?
- Does it contain security-sensitive or private information that should not be
  discussed publicly?

This helps maintainers keep issue queues readable without encouraging public
disclosure of secrets or vulnerability details.

## When Handling Security Reports

Read:

- `SECURITY.md`
- `docs/checklists/security-intake.md`
- `PRIVACY.md`
- `docs/threat-model.md`

Then run:

```powershell
python scripts/preflight.py
maintainer-deck secrets .. --fail-on-findings
```

This helps maintainers handle sensitive reports without asking reporters to
publish secrets, exploit details, private repository contents, or screenshots in
public issues. It is not a security audit.

## Before A Release

Run:

```powershell
python scripts/preflight.py
```

Then use:

- `CHANGELOG.md`.
- `docs/checklists/release.md`.
- `SECURITY.md`.
- `PRIVACY.md`.
- `docs/threat-model.md`.

This helps maintainers check release hygiene before tagging or publishing.

## Before Adding Automation

Read:

- `GOVERNANCE.md`.
- `PRIVACY.md`.
- `docs/dependency-policy.md`.
- `docs/threat-model.md`.
- `docs/codex-workflows.md`.

Maintainer Deck is intentionally local-first. Any future automation that uses
GitHub tokens, API keys, model providers, or network access should start with a
design issue and human review.

## Before Adding Dependencies

Read:

- `docs/dependency-policy.md`
- `docs/checklists/pr-review.md`
- `docs/threat-model.md`

Then check whether the dependency affects install steps, licenses, transitive
packages, network access, credentials, GitHub Actions, or release behavior.
Maintainer Deck does not currently perform dependency vulnerability analysis.

## When Reviewing A Pull Request

Run:

```powershell
python scripts/preflight.py
maintainer-deck secrets . --fail-on-findings
```

Then use [checklists/pr-review.md](checklists/pr-review.md) to check:

- Did the PR add new dependencies?
- Did it change GitHub Actions permissions?
- Did it touch `.env`, tokens, keys, or credentials?
- Did it change publishing, release, or metadata behavior?
- Did docs, examples, or release notes change when behavior changed?

This does not replace code review. It gives maintainers a repeatable safety
habit.

## When Asking Codex For Help

Use the bounded prompts in `docs/codex-workflows.md`.

Good tasks:

- Improve documentation wording.
- Add a focused scanner check.
- Add tests for one behavior.
- Draft release-note wording from reviewed changes.

Avoid asking Codex to publish, push, tag, or handle secrets automatically.
