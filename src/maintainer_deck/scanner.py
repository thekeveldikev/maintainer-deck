from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re
from typing import Iterable, List, Optional

from .claim_scan import ClaimFinding, scan_for_claims
from .secret_scan import SecretFinding, scan_for_secrets


@dataclass(frozen=True)
class Check:
    category: str
    name: str
    status: str
    message: str
    recommendation: str
    weight: int = 1

    def to_dict(self) -> dict:
        return {
            "category": self.category,
            "name": self.name,
            "status": self.status,
            "message": self.message,
            "recommendation": self.recommendation,
            "weight": self.weight,
        }


@dataclass(frozen=True)
class Audit:
    path: str
    checks: List[Check]
    secret_findings: List[SecretFinding]
    claim_findings: List[ClaimFinding] = field(default_factory=list)

    @property
    def score(self) -> int:
        total = sum(check.weight for check in self.checks)
        if total == 0:
            return 0
        points = 0.0
        for check in self.checks:
            if check.status == "pass":
                points += check.weight
            elif check.status == "warn":
                points += check.weight * 0.5
        return round((points / total) * 100)

    @property
    def summary(self) -> dict:
        return {
            "pass": sum(1 for check in self.checks if check.status == "pass"),
            "warn": sum(1 for check in self.checks if check.status == "warn"),
            "fail": sum(1 for check in self.checks if check.status == "fail"),
        }

    def top_actions(self, limit: int = 5) -> List[Check]:
        needs_work = [check for check in self.checks if check.status in {"fail", "warn"}]
        return sorted(needs_work, key=lambda check: (check.status != "fail", -check.weight))[
            :limit
        ]

    def to_dict(self) -> dict:
        return {
            "path": self.path,
            "score": self.score,
            "summary": self.summary,
            "checks": [check.to_dict() for check in self.checks],
            "secret_findings": [finding.to_dict() for finding in self.secret_findings],
            "claim_findings": [finding.to_dict() for finding in self.claim_findings],
        }


def scan_repository(path: Path) -> Audit:
    root = path.resolve()
    if not root.exists():
        raise FileNotFoundError(f"Repository path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")

    secret_findings = scan_for_secrets(root)
    claim_findings = scan_for_claims(root)
    checks: List[Check] = []
    checks.extend(_governance_checks(root))
    checks.extend(_onboarding_checks(root))
    checks.extend(_security_checks(root, secret_findings))
    checks.extend(_release_checks(root))
    checks.extend(_quality_checks(root))
    checks.extend(_content_quality_checks(root))
    checks.extend(_publication_checks(root, claim_findings))
    return Audit(
        path=_display_path(root),
        checks=checks,
        secret_findings=secret_findings,
        claim_findings=claim_findings,
    )


def _display_path(root: Path) -> str:
    return root.name or "."


def _governance_checks(root: Path) -> Iterable[Check]:
    yield _exists(
        root,
        ["README.md", "README.rst", "README.txt"],
        "Governance",
        "README",
        "README exists.",
        "Add a README that explains the project, audience, installation, usage, and status.",
        weight=3,
    )
    yield _exists(
        root,
        ["LICENSE", "LICENSE.md", "COPYING"],
        "Governance",
        "License",
        "License exists.",
        "Add a clear open source license such as MIT or Apache-2.0.",
        weight=3,
    )
    yield _exists(
        root,
        ["CODE_OF_CONDUCT.md", ".github/CODE_OF_CONDUCT.md"],
        "Governance",
        "Code of conduct",
        "Code of conduct exists.",
        "Add CODE_OF_CONDUCT.md so contributors know expected behavior.",
    )
    yield _exists(
        root,
        ["ROADMAP.md", "docs/roadmap.md", "docs/ROADMAP.md"],
        "Governance",
        "Roadmap",
        "Roadmap exists.",
        "Add ROADMAP.md with near-term and non-goal guidance.",
    )
    yield _exists(
        root,
        ["GOVERNANCE.md", ".github/GOVERNANCE.md", "docs/GOVERNANCE.md"],
        "Governance",
        "Governance",
        "Governance guidance exists.",
        "Add GOVERNANCE.md so maintainers can explain decision-making and project boundaries.",
    )
    yield _exists(
        root,
        ["MAINTAINERS.md", ".github/MAINTAINERS.md", "docs/MAINTAINERS.md"],
        "Governance",
        "Maintainer roles",
        "Maintainer role guidance exists.",
        "Add MAINTAINERS.md so contributors know who maintains the project and what responsibilities maintainers hold.",
    )
    yield _exists(
        root,
        ["docs/ecosystem-positioning.md", "ECOSYSTEM_POSITIONING.md"],
        "Governance",
        "Ecosystem positioning",
        "Ecosystem positioning guidance exists.",
        "Add ecosystem positioning notes so maintainers can explain what the project complements and what it does not claim to replace.",
    )


def _onboarding_checks(root: Path) -> Iterable[Check]:
    yield _exists(
        root,
        ["CONTRIBUTING.md", ".github/CONTRIBUTING.md", "docs/CONTRIBUTING.md"],
        "Contributor Onboarding",
        "Contributing guide",
        "Contributing guide exists.",
        "Add CONTRIBUTING.md with setup, test, and PR instructions.",
        weight=2,
    )
    yield _glob_exists(
        root,
        [".github/ISSUE_TEMPLATE/*"],
        "Contributor Onboarding",
        "Issue templates",
        "Issue templates exist.",
        "Add issue templates for bugs, feature requests, and maintainer workflow ideas.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/labels.md", "LABELS.md", ".github/labels.yml", ".github/labels.yaml"],
        "Contributor Onboarding",
        "Label taxonomy",
        "Label taxonomy exists.",
        "Add a label taxonomy so maintainers can triage issues and pull requests consistently.",
    )
    yield _label_consistency_check(root)
    yield _exists(
        root,
        [
            ".github/pull_request_template.md",
            ".github/PULL_REQUEST_TEMPLATE.md",
            "pull_request_template.md",
        ],
        "Contributor Onboarding",
        "Pull request template",
        "Pull request template exists.",
        "Add a pull request template to make review context consistent.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/good-first-issues.md", "GOOD_FIRST_ISSUES.md"],
        "Contributor Onboarding",
        "Good first issue guide",
        "Good first issue guide exists.",
        "Add a short guide listing beginner-friendly contribution ideas.",
    )


def _security_checks(root: Path, secret_findings: List[SecretFinding]) -> Iterable[Check]:
    yield _exists(
        root,
        ["SECURITY.md", ".github/SECURITY.md"],
        "Security",
        "Security policy",
        "Security policy exists.",
        "Add SECURITY.md with safe vulnerability reporting instructions.",
        weight=3,
    )
    if (root / ".env").exists():
        yield Check(
            "Security",
            ".env handling",
            "fail",
            ".env exists at the repository root.",
            "Remove .env from the repository and keep only .env.example with placeholders.",
            weight=3,
        )
    else:
        yield Check(
            "Security",
            ".env handling",
            "pass",
            ".env is not present at the repository root.",
            "Keep real credentials outside Git and use .env.example for placeholders.",
            weight=3,
        )
    yield _exists(
        root,
        [".gitignore"],
        "Security",
        ".gitignore",
        ".gitignore exists.",
        "Add .gitignore and include .env, build output, caches, and private key files.",
        weight=2,
    )
    yield _exists(
        root,
        [".env.example"],
        "Security",
        ".env.example",
        ".env.example exists.",
        "Add .env.example with placeholders only if configuration is needed.",
    )
    yield _exists(
        root,
        ["PRIVACY.md", "docs/privacy.md", "docs/PRIVACY.md"],
        "Security",
        "Privacy statement",
        "Privacy statement exists.",
        "Add PRIVACY.md to explain local-first behavior, telemetry, reports, and data handling.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/threat-model.md", "THREAT_MODEL.md", "docs/THREAT_MODEL.md"],
        "Security",
        "Threat model",
        "Threat model exists.",
        "Add a threat model that explains assets, boundaries, risks, mitigations, and non-goals.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/dependency-policy.md", "DEPENDENCY_POLICY.md"],
        "Security",
        "Dependency policy",
        "Dependency policy exists.",
        "Add a dependency policy for reviewing supply-chain, license, network, and credential risks.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/automation-policy.md", "AUTOMATION_POLICY.md"],
        "Security",
        "Automation policy",
        "Automation policy exists.",
        "Add an automation policy for reviewing CI, release, credential, and publication risks.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/checklists/security-intake.md", "SECURITY_INTAKE_CHECKLIST.md"],
        "Security",
        "Security intake checklist",
        "Security intake checklist exists.",
        "Add a security intake checklist for handling sensitive reports without public disclosure.",
        weight=2,
    )
    if secret_findings:
        yield Check(
            "Security",
            "Secret hygiene scan",
            "fail",
            f"{len(secret_findings)} possible secret finding(s) detected.",
            "Review the redacted findings, remove real secrets, rotate exposed credentials, and clean history if needed.",
            weight=4,
        )
    else:
        yield Check(
            "Security",
            "Secret hygiene scan",
            "pass",
            "No obvious secret-like values were found.",
            "Continue reviewing generated content and commits before publishing.",
            weight=4,
        )


def _release_checks(root: Path) -> Iterable[Check]:
    yield _exists(
        root,
        ["CHANGELOG.md", "HISTORY.md"],
        "Release Readiness",
        "Changelog",
        "Changelog exists.",
        "Add CHANGELOG.md and update it before each release.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/checklists/release.md", "RELEASE_CHECKLIST.md"],
        "Release Readiness",
        "Release checklist",
        "Release checklist exists.",
        "Add a release checklist covering tests, changelog, version, and secret review.",
        weight=2,
    )
    yield _glob_exists(
        root,
        [".github/workflows/*.yml", ".github/workflows/*.yaml"],
        "Release Readiness",
        "Continuous integration",
        "GitHub Actions workflow exists.",
        "Add a minimal CI workflow for tests if the project contains code.",
    )


def _quality_checks(root: Path) -> Iterable[Check]:
    if _has_tests(root):
        yield Check(
            "Quality",
            "Tests",
            "pass",
            "Test files or test directories exist.",
            "Keep tests focused on maintainer-facing behavior.",
            weight=3,
        )
    else:
        yield Check(
            "Quality",
            "Tests",
            "warn",
            "No obvious tests were found.",
            "Add a small test suite for scanners, templates, and command output.",
            weight=3,
        )
    yield _exists(
        root,
        ["docs/checklists/maintainer.md", "MAINTAINER_CHECKLIST.md"],
        "Quality",
        "Maintainer checklist",
        "Maintainer checklist exists.",
        "Add a maintainer checklist for triage, review, docs, and release hygiene.",
    )
    yield _exists(
        root,
        ["docs/checklists/issue-triage.md", "ISSUE_TRIAGE_CHECKLIST.md"],
        "Quality",
        "Issue triage checklist",
        "Issue triage checklist exists.",
        "Add an issue triage checklist covering labels, missing context, duplicates, and security-sensitive reports.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/checklists/pr-review.md", "PR_REVIEW_CHECKLIST.md"],
        "Quality",
        "Pull request review checklist",
        "Pull request review checklist exists.",
        "Add a pull request review checklist covering context, tests, docs, and security-sensitive changes.",
        weight=2,
    )
    yield _exists(
        root,
        ["docs/adversarial-review.md", "ADVERSARIAL_REVIEW.md"],
        "Quality",
        "Adversarial review notes",
        "Adversarial review notes exist.",
        "Add skeptical review notes covering positioning, safety, release, automation, and contributor risks.",
    )


def _content_quality_checks(root: Path) -> Iterable[Check]:
    yield _content_has_terms(
        root,
        ["README.md", "README.rst", "README.txt"],
        "Documentation Quality",
        "README practical content",
        ["install", "usage", "security"],
        "README includes practical setup, usage, and safety context.",
        "Expand the README beyond a title so it explains installation, usage, and safety limits.",
        weight=2,
    )
    yield _content_has_terms(
        root,
        ["SECURITY.md", ".github/SECURITY.md"],
        "Documentation Quality",
        "Security policy actionable content",
        ["vulnerab", "public issue", "private"],
        "Security policy gives actionable reporting guidance.",
        "Expand SECURITY.md so reporters know not to post sensitive details publicly and how private follow-up happens.",
        weight=2,
    )
    yield _content_has_terms(
        root,
        ["docs/checklists/release.md", "RELEASE_CHECKLIST.md"],
        "Documentation Quality",
        "Release checklist practical content",
        ["test", "changelog", "secret", "release notes"],
        "Release checklist covers tests, changelog, secret review, and release notes.",
        "Expand the release checklist so it covers tests, changelog updates, secret review, and release notes.",
        weight=2,
    )
    yield _content_has_terms(
        root,
        ["CONTRIBUTING.md", ".github/CONTRIBUTING.md", "docs/CONTRIBUTING.md"],
        "Documentation Quality",
        "Contributing guide practical content",
        ["test", "pull request", "secret"],
        "Contributing guide covers local checks, pull requests, and secret hygiene.",
        "Expand the contributing guide so contributors know how to test, open pull requests, and avoid secrets.",
        weight=2,
    )
    yield _content_has_terms(
        root,
        [
            ".github/pull_request_template.md",
            ".github/PULL_REQUEST_TEMPLATE.md",
            "pull_request_template.md",
        ],
        "Documentation Quality",
        "Pull request template practical content",
        ["summary", "tests", "secrets"],
        "Pull request template asks for context, test status, and secret review.",
        "Expand the pull request template so reviewers see the summary, test status, and secret-hygiene confirmation.",
        weight=2,
    )


def _publication_checks(root: Path, claim_findings: List[ClaimFinding]) -> Iterable[Check]:
    files_to_check = [
        "README.md",
        "pyproject.toml",
        ".github/ISSUE_TEMPLATE/config.yml",
    ]
    placeholders = ["YOUR-GITHUB-USERNAME", "YOUR-REPO"]
    findings: List[str] = []
    for relative_path in files_to_check:
        path = root / relative_path
        if not path.exists():
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if any(placeholder in text for placeholder in placeholders):
            findings.append(relative_path)

    if findings:
        yield Check(
            "Publication Readiness",
            "Repository metadata placeholders",
            "warn",
            "Unreplaced publication placeholders found in: " + ", ".join(findings),
            "Replace GitHub placeholder values after the public repository name and username are confirmed.",
            weight=2,
        )
    else:
        yield Check(
            "Publication Readiness",
            "Repository metadata placeholders",
            "pass",
            "No publication placeholders were found in repository metadata.",
            "Keep public repository URLs current after renames or transfers.",
            weight=2,
        )

    if claim_findings:
        yield Check(
            "Publication Readiness",
            "Public claim hygiene",
            "warn",
            f"{len(claim_findings)} risky public claim pattern(s) found.",
            "Run `maintainer-deck claims .` and replace unsupported claims with evidence-based wording.",
            weight=2,
        )
    else:
        yield Check(
            "Publication Readiness",
            "Public claim hygiene",
            "pass",
            "No risky inflated public claim patterns were found.",
            "Keep public wording evidence-based before releases, outreach, or applications.",
            weight=2,
        )


def _exists(
    root: Path,
    candidates: List[str],
    category: str,
    name: str,
    pass_message: str,
    recommendation: str,
    weight: int = 1,
) -> Check:
    for candidate in candidates:
        if (root / candidate).exists():
            return Check(category, name, "pass", pass_message, recommendation, weight)
    return Check(category, name, "fail", f"{name} is missing.", recommendation, weight)


def _glob_exists(
    root: Path,
    patterns: List[str],
    category: str,
    name: str,
    pass_message: str,
    recommendation: str,
    weight: int = 1,
) -> Check:
    for pattern in patterns:
        if any(root.glob(pattern)):
            return Check(category, name, "pass", pass_message, recommendation, weight)
    return Check(category, name, "fail", f"{name} is missing.", recommendation, weight)


def _content_has_terms(
    root: Path,
    candidates: List[str],
    category: str,
    name: str,
    required_terms: List[str],
    pass_message: str,
    recommendation: str,
    weight: int = 1,
) -> Check:
    for candidate in candidates:
        path = root / candidate
        if not path.exists():
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
        except OSError:
            return Check(
                category,
                name,
                "warn",
                f"{candidate} could not be read.",
                recommendation,
                weight,
            )
        missing = [term for term in required_terms if term.lower() not in text]
        if not missing:
            return Check(category, name, "pass", pass_message, recommendation, weight)
        return Check(
            category,
            name,
            "warn",
            f"{candidate} is present but appears too thin; missing cues: {', '.join(missing)}.",
            recommendation,
            weight,
        )
    return Check(
        category,
        name,
        "fail",
        f"{name} could not be assessed because the expected file is missing.",
        recommendation,
        weight,
    )


def _label_consistency_check(root: Path) -> Check:
    used_labels = sorted(_labels_used_by_templates_and_planned_issues(root))
    if not used_labels:
        return Check(
            "Contributor Onboarding",
            "Label consistency",
            "pass",
            "No issue-template or planned-issue labels were found to cross-check.",
            "Keep labels documented when templates or planned issues start using them.",
        )

    label_doc = _first_existing(root, ["docs/labels.md", "LABELS.md"])
    if label_doc is None:
        return Check(
            "Contributor Onboarding",
            "Label consistency",
            "fail",
            "Labels are used by templates or planned issues, but no label taxonomy file was found.",
            "Document every label used by issue templates and planned issues in docs/labels.md.",
            weight=2,
        )

    try:
        text = label_doc.read_text(encoding="utf-8", errors="ignore").lower()
    except OSError:
        return Check(
            "Contributor Onboarding",
            "Label consistency",
            "warn",
            f"{label_doc.name} could not be read.",
            "Document every label used by issue templates and planned issues in docs/labels.md.",
            weight=2,
        )

    missing = [label for label in used_labels if f"`{label.lower()}`" not in text]
    if missing:
        return Check(
            "Contributor Onboarding",
            "Label consistency",
            "warn",
            "Labels are used but not documented: " + ", ".join(missing) + ".",
            "Update docs/labels.md so every issue-template and planned-issue label has a clear meaning.",
            weight=2,
        )
    return Check(
        "Contributor Onboarding",
        "Label consistency",
        "pass",
        "Issue-template and planned-issue labels are documented.",
        "Keep docs/labels.md current when labels change.",
        weight=2,
    )


def _labels_used_by_templates_and_planned_issues(root: Path) -> set[str]:
    labels: set[str] = set()
    for path in (root / ".github" / "ISSUE_TEMPLATE").glob("*.yml"):
        labels.update(_extract_yaml_labels(path))
    for path in [root / "docs" / "planned-issues.md"]:
        labels.update(_extract_markdown_labels(path))
    return labels


def _extract_yaml_labels(path: Path) -> set[str]:
    if not path.exists():
        return set()
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return set()
    labels: set[str] = set()
    for match in re.finditer(r"(?m)^labels:\s*\[(.*?)\]\s*$", text):
        labels.update(_split_label_list(match.group(1)))
    for match in re.finditer(r'(?m)^labels:\s*["\']?([^"\'\n\[]+)["\']?\s*$', text):
        labels.update(_split_label_list(match.group(1)))
    return labels


def _extract_markdown_labels(path: Path) -> set[str]:
    if not path.exists():
        return set()
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return set()
    labels: set[str] = set()
    for match in re.finditer(r"(?m)^Labels:\s*(.+)$", text):
        labels.update(_split_label_list(match.group(1).replace("`", "")))
    return labels


def _split_label_list(raw: str) -> set[str]:
    labels = set()
    for part in raw.split(","):
        label = part.strip().strip("\"'")
        if label:
            labels.add(label)
    return labels


def _first_existing(root: Path, candidates: List[str]) -> Optional[Path]:
    for candidate in candidates:
        path = root / candidate
        if path.exists():
            return path
    return None


def _has_tests(root: Path) -> bool:
    if any((root / name).exists() for name in ["tests", "test", "__tests__"]):
        return True
    patterns = ["test_*.py", "*_test.py", "*.test.js", "*.test.ts", "*.spec.js", "*.spec.ts"]
    return any(match for pattern in patterns for match in root.rglob(pattern))
