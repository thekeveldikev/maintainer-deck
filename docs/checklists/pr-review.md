# Pull Request Review Checklist

Use this checklist before approving or merging a pull request.

## Review Context

- The pull request explains the problem and the proposed solution.
- The change is focused enough to review in one sitting.
- The author notes any behavior, documentation, dependency, or release impact.
- The pull request does not claim adoption, security guarantees, or user impact
  without evidence.

## Local Checks

Run:

```powershell
python scripts/preflight.py
python -m maintainer_deck publish-check .
```

For security-sensitive changes, also run:

```powershell
python -m maintainer_deck secrets .. --fail-on-findings
```

## Safety Review

- No `.env` file is included.
- No API keys, GitHub tokens, passwords, private keys, or credentials are
  included.
- No private local paths, screenshots, personal emails, or account dashboards
  are included.
- GitHub Actions permissions did not become broader without a clear reason.
- Dependency changes follow `docs/dependency-policy.md`.
- No network access, API dependency, or cloud service was added without a design
  issue and threat-model review.
- No automatic commit, push, tag, release, issue, or pull request behavior was
  added without maintainer approval.

## Documentation Review

- README, docs, examples, or checklists were updated when behavior changed.
- New contributor-facing text is understandable without deep technical context.
- Security, privacy, and threat-model docs still describe the current behavior.
- Release notes or changelog entries are prepared when the change is
  user-visible.

## Decision

Approve only when:

- The change is understandable.
- The tests and local checks pass.
- The safety review does not reveal secrets or hidden automation.
- The diff matches the stated intent.

If something feels unclear, ask for a smaller pull request, a test, or a plain
language explanation before merging.
