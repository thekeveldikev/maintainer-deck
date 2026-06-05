# Planned Issues

These drafts can be opened as GitHub issues after the repository is public.

## Improve HTML Report Accessibility

Labels: `enhancement`, `accessibility`, `reporting`

Maintainer Deck supports HTML output. Improve the report for accessibility,
print readability, and maintainer handoff.

Definition of done:

- Headings and tables remain readable with browser zoom.
- Print styles work for release review meetings.
- Accessibility checks are documented.
- Tests continue to cover escaping user-controlled text.

## Add Funding And Citation Checks

Labels: `good first issue`, `checks`

Add optional checks for `FUNDING.yml` and `CITATION.cff`, because many OSS
projects need clearer support and citation paths.

Definition of done:

- Scanner detects `.github/FUNDING.yml`.
- Scanner detects `CITATION.cff`.
- Missing files produce practical recommendations.
- Tests cover present and missing cases.

## Improve Language-Specific Test Detection

Labels: `good first issue`, `checks`

The current test detection is intentionally simple. Improve it for Rust, Go,
Java, and PHP projects.

Definition of done:

- Rust projects with `Cargo.toml` and tests are detected.
- Go projects with `go test` patterns are detected.
- Java projects with Maven or Gradle test folders are detected.
- Tests cover each new ecosystem.

## Improve Doctor Guidance For Specific Audiences

Labels: `enhancement`, `documentation`

The `doctor` command gives a plain-language next-step summary. Improve it with
audience-aware guidance for documentation maintainers, release managers, and
security reviewers.

Definition of done:

- Add an optional audience flag or clearly documented output sections.
- Keep output local-only and deterministic.
- Add tests for the new guidance.
- Update the non-technical maintainer guide.

## Add Codex Workflow Examples To Reports

Labels: `enhancement`, `documentation`

Maintainer Deck has safe Codex workflow guidance. Add optional report text that
links relevant findings to safe, bounded Codex task prompts.

Definition of done:

- Report output suggests prompts only as optional human-reviewed next steps.
- No prompt asks users to paste secrets or private `.env` files.
- Tests cover the added report wording.
- `docs/codex-workflows.md` remains the source of detailed guidance.

## Add Checklist-Result Examples For Common Repository Types

Labels: `documentation`, `good first issue`

The checklist-result docs explain how human-facing reports and JSON scoring
work. Add concrete examples for a small library, a documentation-only project,
and a CLI tool.

Definition of done:

- Add example checklist results with explanation.
- Avoid presenting check counts or JSON scores as security, quality, or
  adoption guarantees.
- Link examples from `docs/scoring.md`.

## Add Outreach Templates For Maintainer Communities

Labels: `documentation`, `community`

The outreach guide explains principles and one short request. Add a few
community-specific templates that maintainers can adapt without spamming or
overstating adoption.

Definition of done:

- Add templates for GitHub Discussions, a personal social post, and a feedback
  issue.
- Include a reminder not to ask for star swaps.
- Keep wording honest about project maturity.

## Add Optional GitHub Metadata Import Design

Labels: `design`, `security`

Design an optional future command that can read public GitHub repository metadata
without requiring write permissions or long-lived tokens.

Definition of done:

- Document proposed permissions.
- Document privacy and rate-limit tradeoffs.
- Explain how local-only mode remains the default.
- Do not implement network access in this issue.

## Expand Threat Model For Optional Integrations

Labels: `security`, `documentation`

Maintainer Deck is local-first today. If optional GitHub metadata import or AI
guidance is added later, the threat model should be expanded before
implementation.

Definition of done:

- Document token, network, and data-sharing risks.
- Explain required permissions in plain language.
- Keep local-only mode as the default.
- Update `PRIVACY.md` and `docs/threat-model.md`.
