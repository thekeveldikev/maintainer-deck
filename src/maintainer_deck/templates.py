from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


@dataclass(frozen=True)
class TemplateResult:
    path: str
    status: str


STARTER_FILES: Dict[str, str] = {
    "CONTRIBUTING.md": """# Contributing

Thank you for helping improve this project.

## Before You Start

- Search existing issues first.
- Open an issue for larger changes.
- Keep pull requests focused.
- Do not include secrets, tokens, passwords, or private data.

## Local Checks

Run the project's tests and any documented checks before opening a pull request.
""",
    "SECURITY.md": """# Security Policy

Please do not report vulnerabilities in public issues.

Open a minimal public issue asking for a private security contact, without
including exploit details, secrets, or private data.

Never commit real API keys, tokens, passwords, `.env` files, private keys, or
credentials to this repository.
""",
    "PRIVACY.md": """# Privacy

This project is local-first by default.

Core commands should not require API keys, GitHub tokens, telemetry, network
requests, or cloud services.

Generated reports should avoid full local filesystem paths, but may include file
names, check results, and redacted findings. Review reports before sharing them
publicly.
""",
    "CODE_OF_CONDUCT.md": """# Code of Conduct

Be respectful, constructive, and patient. Harassment, personal attacks, and
publishing private information are not acceptable.
""",
    "CHANGELOG.md": """# Changelog

## [Unreleased]

### Added

- Initial project structure.
""",
    "ROADMAP.md": """# Roadmap

## Now

- Make the project easy to understand.
- Keep setup and contribution instructions current.
- Add tests for core behavior.

## Next

- Improve documentation.
- Collect user feedback.
- Prepare the first public release.
""",
    "GOVERNANCE.md": """# Governance

This project is maintained by its founder and early contributors.

Maintainers are responsible for reviewing issues, pull requests, releases,
documentation, and security-sensitive changes.

Prefer safe defaults, clear documentation, and human review over automatic
actions that are hard to audit.
""",
    "MAINTAINERS.md": """# Maintainers

List public maintainer handles and responsibilities here.

Do not publish private email addresses, API keys, tokens, passwords, private
support channels, or security vulnerability details in this file.

## Responsibilities

- Review issues and pull requests.
- Keep roadmap, documentation, and release notes current.
- Run local checks before commits, releases, or public pushes.
- Ask for technical review before security, dependency, automation, or release changes.
""",
    ".env.example": """# Placeholder values only.
# Copy to .env for local use and never commit real secrets.

API_KEY=replace-with-local-value-only
""",
    ".gitignore": """.env
.env.*
!.env.example
__pycache__/
.venv/
dist/
build/
*.pem
*.key
""",
    "docs/checklists/release.md": """# Release Checklist

- Run tests.
- Update CHANGELOG.md.
- Check version number.
- Run a secret scan.
- Confirm no `.env` or private files are included.
- Publish release notes.
""",
    "docs/checklists/security-intake.md": """# Security Intake Checklist

- Thank the reporter.
- Do not ask for exploit details, secrets, private data, or screenshots in public issues.
- Move security-sensitive reports to a private channel as soon as possible.
- Review SECURITY.md, PRIVACY.md, and the threat model before public follow-up.
- Avoid publishing proof-of-concept details before a fix is available.
""",
    "docs/checklists/maintainer.md": """# Maintainer Checklist

- Triage new issues.
- Label beginner-friendly tasks.
- Review open pull requests.
- Keep README and setup instructions current.
- Check security and release docs before publishing.
""",
    "docs/labels.md": """# Label Taxonomy

- `bug`: reproducible problems.
- `documentation`: docs, examples, setup, and onboarding.
- `enhancement`: practical improvements.
- `maintainer-workflow`: checklist, template, report, or process improvements.
- `good first issue`: small, safe, clearly scoped beginner tasks.
- `needs info`: more context is needed before maintainers can act.
- `security`: security-policy or safety-workflow topics without public vulnerability details.
""",
    "docs/checklists/issue-triage.md": """# Issue Triage Checklist

- Check that the issue describes a clear problem or request.
- Redirect security-sensitive reports to SECURITY.md instead of public issue details.
- Ask for missing reproduction, environment, or expected behavior details.
- Label issues consistently, including `good first issue` only for small safe tasks.
- Close duplicates politely and link the original issue.
""",
    "docs/checklists/pr-review.md": """# Pull Request Review Checklist

- Confirm the pull request explains the problem and solution.
- Run tests and documented local checks.
- Confirm no secrets, tokens, `.env` files, private paths, or personal data are included.
- Review dependency, network, automation, and GitHub Actions changes carefully.
- Ask for a smaller change or clearer explanation if the diff is hard to review.
""",
    "docs/threat-model.md": """# Threat Model

Protect secrets, private configuration, local reports, and maintainer trust.

Local-only behavior is the default. Network, API, and automation features need
explicit design review before implementation.
""",
    "docs/dependency-policy.md": """# Dependency Policy

- Prefer standard-library behavior for core features.
- Add dependencies only when they remove meaningful risk or complexity.
- Review license, maintenance status, transitive dependencies, and install impact.
- Do not require API keys, tokens, cloud accounts, or network access for core use.
- Update docs, tests, release notes, and threat-model notes when dependency behavior changes.
""",
    "docs/automation-policy.md": """# Automation Policy

- Use automation only for reviewable checks.
- Do not let automation commit, push, tag, publish, or edit public issues by default.
- Keep GitHub Actions permissions minimal.
- Do not require API keys, GitHub tokens, cloud accounts, or paid services for core checks.
- Review logs and generated reports before sharing them publicly.
""",
    "docs/adversarial-review.md": """# Adversarial Review

This is a skeptical maintainer review, not a security audit.

## Questions

- What could confuse a new contributor?
- What could expose secrets or private data?
- What could accidentally publish, tag, push, or broaden automation permissions?
- What claims are not yet supported by public evidence?
- What should wait until a maintainer can explain and review it?
""",
    "docs/ecosystem-positioning.md": """# Ecosystem Positioning

Explain how this project fits alongside existing standards, platform checks,
and security tools.

## What This Project Is

- A local-first readiness helper.
- A plain-language maintainer workflow starter.
- A starting point for human review.

## What This Project Is Not

- Not a certification program.
- Not a vulnerability scanner or security audit.
- Not a replacement for mature ecosystem standards or platform features.
- Not a reason to skip human review.

## Differentiation

Describe the narrow reason this project should exist. Be honest about maturity,
adoption, evidence, and limitations.
""",
    ".github/pull_request_template.md": """## Summary

What changed and why?

## Checks

- [ ] Tests or docs were updated if needed.
- [ ] No secrets, tokens, passwords, `.env` files, or private data are included.
- [ ] The change is focused and easy to review.
""",
    ".github/ISSUE_TEMPLATE/bug_report.yml": """name: Bug report
description: Report a reproducible problem
title: "[Bug]: "
labels: ["bug"]
body:
  - type: textarea
    id: what-happened
    attributes:
      label: What happened?
      description: Describe the problem clearly.
    validations:
      required: true
  - type: textarea
    id: steps
    attributes:
      label: Steps to reproduce
      description: List the smallest steps that show the bug.
    validations:
      required: true
""",
    ".github/ISSUE_TEMPLATE/feature_request.yml": """name: Feature request
description: Suggest an improvement
title: "[Feature]: "
labels: ["enhancement"]
body:
  - type: textarea
    id: problem
    attributes:
      label: Problem
      description: What maintainer or contributor problem would this solve?
    validations:
      required: true
  - type: textarea
    id: solution
    attributes:
      label: Proposed solution
      description: What should happen?
    validations:
      required: true
""",
    ".github/ISSUE_TEMPLATE/good_first_issue.yml": """name: Good first issue
description: Suggest a beginner-friendly task
title: "[Good first issue]: "
labels: ["good first issue"]
body:
  - type: textarea
    id: task
    attributes:
      label: Task
      description: What should a contributor change?
    validations:
      required: true
  - type: textarea
    id: done
    attributes:
      label: Definition of done
      description: How will maintainers know this is complete?
    validations:
      required: true
""",
    ".github/ISSUE_TEMPLATE/maintainer_feedback.yml": """name: Maintainer feedback
description: Share feedback after trying this project on an open source repository
title: "[Feedback]: "
labels: ["feedback"]
body:
  - type: markdown
    attributes:
      value: |
        Please do not include API keys, tokens, private repository contents, exploit details, screenshots with private data, or local filesystem paths.
  - type: textarea
    id: workflow
    attributes:
      label: Maintainer workflow
      description: Which maintainer workflow were you reviewing?
    validations:
      required: true
  - type: textarea
    id: useful
    attributes:
      label: What was useful?
      description: Name one recommendation, template, report section, or evidence item that helped.
    validations:
      required: true
  - type: textarea
    id: confusing
    attributes:
      label: What was confusing or missing?
      description: Name one thing that was unclear, too generic, too strict, or missing.
    validations:
      required: true
""",
    ".github/ISSUE_TEMPLATE/config.yml": """blank_issues_enabled: false
contact_links:
  - name: Security report
    url: https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPO/security/policy
    about: Please do not disclose vulnerabilities in public issues.
""",
}


LEAN_STARTER_PATHS = [
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "ROADMAP.md",
    ".env.example",
    ".gitignore",
    "docs/checklists/release.md",
    "docs/checklists/security-intake.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
]


def initialize_project(
    root: Path, force: bool = False, dry_run: bool = False, profile: str = "lean"
) -> List[TemplateResult]:
    if profile not in {"lean", "full"}:
        raise ValueError("Invalid init profile: use 'lean' or 'full'.")
    root = root.resolve()
    if not dry_run:
        root.mkdir(parents=True, exist_ok=True)
    results: List[TemplateResult] = []
    selected_paths = STARTER_FILES.keys() if profile == "full" else LEAN_STARTER_PATHS
    for relative_path in selected_paths:
        content = STARTER_FILES[relative_path]
        target = root / relative_path
        if target.exists() and not force:
            results.append(TemplateResult(relative_path, "skipped"))
            continue
        if dry_run:
            status = "would create" if not target.exists() else "would overwrite"
            results.append(TemplateResult(relative_path, status))
            continue
        status = "created" if not target.exists() else "written"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        results.append(TemplateResult(relative_path, status))
    return results
