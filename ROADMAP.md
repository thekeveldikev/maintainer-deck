# Roadmap

Maintainer Deck starts narrow on purpose: local checks, clear reports, and
safer public wording. New features should come from maintainer problems we can
describe plainly, not from adding process for its own sake.

## v0.1.0 - Local Readiness MVP

- Scan local repositories for OSS maintenance files.
- Check a few core documents for practical content instead of file existence
  alone.
- Generate Markdown, JSON, and HTML reports.
- Detect obvious `.env` and secret hygiene risks.
- Explain next steps with `doctor`.
- Generate evidence and public-claim guidance with `brief` and `claims`.
- Block premature public release with `publish-check`.
- Preview and apply public GitHub metadata updates with `metadata`.
- Create a lean starter template set without overwriting files by default.
- Provide tests and GitHub Actions for the project itself.

## v0.1.x - Listen to Maintainers

- Share the project with maintainers who handle triage, releases,
  documentation, security intake, or contributor onboarding.
- Ask what felt useful, confusing, missing, or heavier than it needed to be.
- Turn repeated feedback into issues with concrete examples.
- Keep the project useful for quiet repositories too; stars and forks are
  context, not proof.

## v0.2.0 - Better Guidance

- Add language-aware checks for Python, JavaScript, TypeScript, Rust, and Go.
- Improve recommendations for release workflows.
- Improve the HTML report's accessibility and visual polish.
- Add audience-aware `doctor` guidance for documentation maintainers, release
  managers, and security reviewers.
- Add examples for small libraries, CLI tools, and documentation-only projects.

## v0.3.0 - Maintainer Workflow Packs

- Add optional packs for issue triage, release preparation, security intake, and
  contributor onboarding.
- Add optional report sections that connect findings to safe, human-reviewed
  Codex workflow prompts.
- Expand docs for non-technical maintainers who coordinate code work with Codex.

## Future Possibilities

- Optional GitHub metadata import without requiring write permissions.
- Optional OpenAI-assisted report drafting with strict `.env` handling.
- Repository badges for readiness categories.
- Maintainer interview templates for handoff and governance planning.

## Non-Goals

- No autonomous code changes.
- No automatic pull requests.
- No secret upload.
- No required cloud service.
- No pretending that a checklist replaces human maintenance judgment.
