# Release Checklist

Use this checklist before publishing a release. It is written for cautious
maintainers: verify first, publish later, and stop whenever a step is unclear.

## Copy-Paste Checklist

Copy this block into a release issue and replace `vX.Y.Z` before you start.

```text
## Release vX.Y.Z

### Decide
- [ ] Release scope is clear and small enough to review
- [ ] Version number chosen with semantic-versioning intent
- [ ] Pre-release decision made: stable release or release candidate
- [ ] No known security-sensitive report is still unresolved

### Verify
- [ ] `main` points to the exact commit intended for release
- [ ] Working tree is clean
- [ ] `python scripts/preflight.py` passes
- [ ] `python -m maintainer_deck publish-check .` passes
- [ ] `python -m maintainer_deck claims . --fail-on-findings` passes
- [ ] `python -m maintainer_deck secrets .. --fail-on-findings` passes
- [ ] Editable install works in a clean environment
- [ ] README installation and usage examples still work

### Prepare
- [ ] `CHANGELOG.md` has a dated `vX.Y.Z` section
- [ ] Version references are updated where applicable
- [ ] Release notes summarize user-visible changes
- [ ] Breaking changes and migrations are explicit, if any
- [ ] `PRIVACY.md`, `SECURITY.md`, and `docs/threat-model.md` still match behavior
- [ ] Dependency, automation, and publication changes were reviewed

### Ship
- [ ] Tag is created only after all checks pass
- [ ] GitHub Release notes are reviewed before publishing
- [ ] Generated artifacts or reports are reviewed before sharing
- [ ] Package-registry publishing is skipped unless intentionally prepared
- [ ] Optional provenance or attestation is considered for future package releases

### After
- [ ] Public links open correctly
- [ ] GitHub Actions pass without secrets
- [ ] Follow-up issues are opened for known gaps
- [ ] Feedback request is factual and does not claim adoption
- [ ] Next `Unreleased` section is opened if using one
```

## Decide

### Release Scope Is Clear

What: Write down what the release includes and what it does not include.

Why: A release should be a reviewable milestone, not a pile of unrelated last
minute changes.

Common mistakes: Adding a tiny fix after checks have already passed, or mixing
docs, security behavior, packaging, and automation changes without a fresh
review.

### Version Number Is Chosen Intentionally

What: Use semantic-versioning intent:

- Patch: fixes and documentation improvements.
- Minor: new checks, commands, templates, or user-visible behavior that should
  not break existing use.
- Major: breaking command, output, configuration, or policy changes.

Why: Users need to understand upgrade risk.

Common mistakes: Calling a behavior change a patch release, or changing command
output without mentioning it.

### Pre-Release Decision Is Explicit

What: Decide whether the release is stable or a release candidate such as
`v1.0.0-rc.1`.

Why: Early projects often benefit from feedback before making a release feel
final.

Common mistakes: Publishing a major or risky change as a final release before
any external review.

### Security-Sensitive Reports Are Not Ignored

What: Check whether any private or security-sensitive report is unresolved.

Why: Publishing while a sensitive issue is still being triaged can accidentally
expose timing, affected areas, or incomplete fixes.

Common mistakes: Mentioning vulnerability details in public release notes before
maintainers are ready to disclose them.

## Verify

### `main` Points To The Intended Commit

What: Confirm the release commit is the exact commit you tested.

Why: Tags and releases should describe reproducible state.

Common mistakes: Testing one commit but tagging another, or releasing with local
uncommitted changes.

### Working Tree Is Clean

What: Run:

```powershell
git status --short
```

Why: A dirty working tree means the release may depend on changes nobody else
has.

Common mistakes: Forgetting generated local reports, edited screenshots, or
temporary notes.

### Preflight Passes

What: Run:

```powershell
python scripts/preflight.py
```

Why: This project treats tests, readiness scanning, secret hygiene, git status,
and Git author email privacy as one release gate.

Common mistakes: Running only tests and skipping secret or publication checks.

### Publish-Check Passes

What: Run:

```powershell
python -m maintainer_deck publish-check .
```

Why: `publish-check` fails if any scanner warning, failure, or possible secret
remains.

Common mistakes: Treating a warning as harmless without documenting why it is
acceptable.

### Workspace Secret Scan Passes

What: Run from this repository:

```powershell
python -m maintainer_deck secrets .. --fail-on-findings
```

Why: This checks the surrounding project workspace, not only the repository
folder.

Common mistakes: Keeping private drafts, screenshots, or `.env` files too close
to files that will be published.

### Clean Install Works

What: Install in a clean virtual environment and run at least:

```powershell
python -m pip install -e .
maintainer-deck --help
maintainer-deck doctor .
```

Why: Passing tests is not the same as a usable command-line tool.

Common mistakes: Forgetting packaging metadata or console-script behavior.

## Prepare

### Changelog Is Dated

What: Move release notes into a dated version section in `CHANGELOG.md`.

Why: Users should not have to read commits to understand a release.

Common mistakes: Dumping raw commit messages, forgetting the date, or describing
internal implementation details instead of user-visible changes.

### Version References Are Consistent

What: Check `pyproject.toml`, release notes, documentation, and any examples for
version references.

Why: Mismatched versions make installs, bug reports, and release notes harder to
trust.

Common mistakes: Tagging `v0.2.0` while package metadata still says `0.1.0`.

### Safety Docs Still Match Behavior

What: Re-read `PRIVACY.md`, `SECURITY.md`, `docs/threat-model.md`,
`docs/dependency-policy.md`, and `docs/automation-policy.md`.

Why: Safety documentation is part of the product. If behavior changed, the docs
must change too.

Common mistakes: Adding network behavior, dependencies, GitHub Actions
permissions, or generated reports without updating the risk model.

## Ship

### Tag Only After Verification

What: Create a tag only after checks pass and the release commit is final.

Why: Tags are copied by users, tooling, and mirrors. Treat them as public
bookmarks.

Common mistakes: Retagging after a mistake instead of publishing a follow-up
fix.

### Review GitHub Release Notes Before Publishing

What: Keep release notes factual, short, and linked to the relevant files or
issues.

Why: Release notes are public project communication.

Common mistakes: Claiming security guarantees, adoption, downloads, or broad
ecosystem importance without evidence.

### Avoid Package-Registry Publishing Until Prepared

What: Skip PyPI or other package registries unless the release plan explicitly
covers artifacts, clean install verification, credentials, and rollback.

Why: Many registries do not allow overwriting the same version. A broken publish
often needs a new version to fix.

Common mistakes: Publishing from a local machine with unclear credentials or
unverified artifacts.

### Provenance Is Optional For Now

What: For future package releases, consider signed tags, GitHub artifact
attestations, or other provenance mechanisms after the maintainer understands
them.

Why: Provenance can improve supply-chain trust, but it should not be added until
the maintainer can operate and explain it.

Common mistakes: Adding signing or release automation before documenting who can
use it and how failures are handled.

## After

### Confirm Public Links And CI

What: Open the public repository, README, release notes, issue templates, and CI
run.

Why: The release is not done until users can see and use it.

Common mistakes: Announcing before GitHub Actions finish or before README links
are checked.

### Ask For Feedback Honestly

What: Use `docs/community-outreach.md` and `docs/feedback.md` to ask for
maintainer feedback.

Why: Feedback helps the project more than artificial stars.

Common mistakes: Trading stars, inflating activity, or implying adoption that
does not exist.

## If Something Goes Wrong

Prefer fixing forward.

- If release notes are wrong, edit the GitHub Release and explain the
  correction.
- If a tag points to the wrong commit, ask for technical review before changing
  history.
- If a package registry release is broken, publish a new patch version rather
  than trying to overwrite the same version.
- If a secret was exposed, stop public work, rotate the credential, remove the
  secret from current files, and get help reviewing history before any push.

## Related References

- `docs/checklists/github-publication.md`
- `docs/automation-policy.md`
- `docs/dependency-policy.md`
- `docs/checklists/security-intake.md`
