# Roadmap

Maintainer Deck is intentionally small at the start. The goal is to earn trust
by doing a few maintainer workflows clearly and safely.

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

## v0.1.x - Real Maintainer Feedback

- Ask a small group of maintainers for specific workflow feedback after the
  repository is public.
- Track only feedback that points to a real maintainer task, confusion, or gap.
- Turn repeated feedback into issues before adding new documents or automation.
- Do not use stars, forks, or vague praise as proof of adoption.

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
