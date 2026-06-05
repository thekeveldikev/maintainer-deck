# Changelog

All notable changes to Maintainer Deck will be documented in this file.

The format is based on Keep a Changelog, and this project uses semantic versioning
while it is public and installable.

## [0.1.0] - 2026-06-05

### Added

- Initial local-first repository readiness scanner.
- Markdown, JSON, and HTML report output.
- Plain-language `doctor` command for next-step guidance.
- Evidence-based `brief` command for safe public claims, maintainer lanes, and
  next human actions.
- `evidence` command for mapping cautious public claims to repository evidence
  and explicit limits.
- Maintainer feedback issue template for collecting concrete workflow feedback
  without asking for stars or private data.
- Label consistency check so issue-template and planned-issue labels stay
  documented in the label taxonomy.
- Public claim hygiene scan and publication check for unsupported adoption,
  certification, audit, criticality, or metric wording.
- Practical content checks for README, SECURITY.md, release checklist,
  CONTRIBUTING.md, and pull request template files so empty placeholder
  documents no longer create full confidence.
- Human-facing reports lead with concrete checklist counts instead of a
  prominent numeric score.
- Lean `init` profile by default, with `--profile full` for the larger optional
  policy/template set.
- Publication placeholder warning for public repository metadata.
- Strict `publish-check` command for public release readiness.
- Explicit `metadata` command for previewing and applying public GitHub URLs.
- Privacy and threat-model readiness checks.
- Safe Codex-assisted maintainer workflow guide.
- Packaging metadata compatible with current setuptools license handling.
- Privacy-friendly report titles that avoid full local filesystem paths.
- Windows first-publish guide for non-technical maintainers.
- Plain-language glossary for non-technical maintainers.
- Curated terminal transcript showing safe command output without private paths.
- Preflight reminder to verify Git author email privacy before committing.
- Git author email privacy guide for first-time public commits.
- Stricter GitHub owner and repository metadata validation.
- Dependency policy and scanner check for supply-chain review readiness.
- Automation policy, scanner check, and hardened GitHub Actions defaults for
  reviewable CI behavior.
- GitHub Actions and local preflight now run evidence, public-claim,
  publish-readiness, and secret-hygiene gates.
- Claim-scan guard logic tightened so nearby generic disclaimer words do not
  hide real inflated claims.
- `doctor` and `brief` now return a non-zero exit code when risky public claims
  are present.
- GitHub Actions now includes Python 3.13 and 3.14 in the test matrix.
- GitHub publication checklist for safe public repository settings.
- Expanded release checklist with copy-paste issue block, release rationale,
  pre-release, verification, fix-forward, and provenance guidance.
- Adversarial review notes and scanner check covering positioning, automation,
  release, privacy, and non-technical maintainer risks.
- Ecosystem positioning notes and scanner check clarifying that Maintainer Deck
  complements existing standards and audits instead of replacing them.
- `AGENTS.md` with safety rules for AI-assisted maintainer work.
- Internal secret scanner module renamed from `secrets.py` to `secret_scan.py`
  to avoid confusion with Python's standard-library module name.
- Security intake checklist and scanner check for sensitive reports.
- Issue triage checklist and scanner check for triage readiness.
- Label taxonomy and scanner check for consistent issue triage.
- Maintainer roles file and scanner check for public maintainer responsibility
  clarity.
- Pull request review checklist and scanner check for review readiness.
- Maintainer use-case and scoring documentation.
- Ethical community outreach and feedback guidance.
- Lightweight redacted secret hygiene scan.
- Safe starter template generation.
- Open source project documentation and checklists.
