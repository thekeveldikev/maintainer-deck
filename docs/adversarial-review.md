# Adversarial Review

This document captures a skeptical review of Maintainer Deck before the first
public push. It is not an independent security audit and not a guarantee of
correctness. It is a way to record risks, counterarguments, and follow-up work.

## Review Frame

The review used five perspectives:

- Non-technical maintainer safety.
- Security and privacy.
- Ecosystem positioning.
- Release and automation discipline.
- Contributor experience.

## Findings And Decisions

### 1. The Space Is Crowded

Concern: Repository health and open source readiness already have mature
standards, badges, scanners, and platform features.

Decision: Position Maintainer Deck as a local-first, token-free, beginner-safe
readiness deck. It should complement existing standards and help maintainers act
on gaps, not claim to replace ecosystem tools.

Evidence:

- `docs/project-strategy.md`
- `README.md`
- `docs/scoring.md`

### 2. A Checklist-Only Project Would Be Too Thin

Concern: A documentation-only project may be useful, but it is less compelling
for a coding-focused maintainer workflow.

Decision: Keep the real CLI as the center of the project and use checklists as
supporting workflows.

Evidence:

- `src/maintainer_deck/`
- `tests/`
- `pyproject.toml`

### 3. Automation Could Accidentally Publish Or Broaden Permissions

Concern: Release automation, issue automation, or GitHub Actions changes could
create public changes without enough review.

Decision: Keep the current workflow read-only and document automation limits.

Evidence:

- `.github/workflows/test.yml`
- `docs/automation-policy.md`
- `docs/checklists/github-publication.md`

### 4. Release Guidance Was Too Shallow

Concern: A short release checklist can miss important human review steps such as
pre-release decisions, clean install verification, fix-forward recovery, and
artifact review.

Decision: Expand the release checklist with copy-paste steps plus plain-language
What/Why/Common mistakes sections, while avoiding registry publishing or signing
requirements that the maintainer cannot yet operate confidently.

Evidence:

- `docs/checklists/release.md`

### 5. Secret Scanning Is Useful But Not A Guarantee

Concern: A lightweight scanner can miss secrets and should not be framed as a
security audit.

Decision: Keep findings redacted, keep the scanner conservative, and say clearly
that human review remains required.

Evidence:

- `src/maintainer_deck/secret_scan.py`
- `SECURITY.md`
- `docs/threat-model.md`

### 6. The Old Module Name Was Easy To Misread

Concern: A module named `secrets.py` can look like the Python standard library
module and cause reviewer confusion.

Decision: Rename the internal module to `secret_scan.py`. Keep the user-facing
CLI command `maintainer-deck secrets` because it is clear for maintainers.

Evidence:

- `src/maintainer_deck/secret_scan.py`
- `src/maintainer_deck/cli.py`

### 7. Non-Technical Maintainership Must Be Honest

Concern: The project could overstate the maintainer's technical background or
the project's adoption.

Decision: Public docs should describe the maintainer role around product
direction, documentation, governance, QA, release discipline, and community
tone. Application materials should not claim stars, users, downloads, or
criticality that do not exist.

Evidence:

- `MAINTAINERS.md`
- `docs/non-technical-maintainer-guide.md`
- `docs/community-outreach.md`

## Follow-Up Issues To Consider

- Add examples mapping Maintainer Deck checks to existing open source standards
  without claiming certification.
- Add a sample release issue generated from `docs/checklists/release.md`.
- Add a manual review checklist for first external contributors.
- Add language-specific check packs only after users ask for them.
