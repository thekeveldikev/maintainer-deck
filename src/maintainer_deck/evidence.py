from __future__ import annotations

from dataclasses import dataclass
import json
from typing import Iterable, List

from .scanner import Audit


@dataclass(frozen=True)
class EvidenceItem:
    claim: str
    status: str
    evidence: List[str]
    limits: str

    def to_dict(self) -> dict:
        return {
            "claim": self.claim,
            "status": self.status,
            "evidence": self.evidence,
            "limits": self.limits,
        }


def build_evidence_map(audit: Audit) -> List[EvidenceItem]:
    checks = {check.name: check.status for check in audit.checks}
    return [
        _item(
            checks,
            "Core checks are local-first and do not require tokens.",
            ["README practical content", "Privacy statement", "Threat model"],
            ["README.md", "PRIVACY.md", "docs/threat-model.md"],
            "This supports local-first positioning, not adoption or ecosystem importance.",
        ),
        _item(
            checks,
            "Security reporting guidance is actionable.",
            [
                "Security policy",
                "Security policy actionable content",
                "Security intake checklist",
            ],
            ["SECURITY.md", "docs/checklists/security-intake.md"],
            "This is process guidance, not a security audit or vulnerability scan.",
        ),
        _item(
            checks,
            "Release preparation guidance exists.",
            ["Changelog", "Release checklist", "Release checklist practical content"],
            ["CHANGELOG.md", "docs/checklists/release.md"],
            "This supports release hygiene, not release correctness.",
        ),
        _item(
            checks,
            "Contributor intake and review basics are documented.",
            [
                "Contributing guide",
                "Contributing guide practical content",
                "Issue templates",
                "Pull request template",
                "Pull request template practical content",
                "Pull request review checklist",
                "Issue triage checklist",
                "Label taxonomy",
            ],
            [
                "CONTRIBUTING.md",
                ".github/ISSUE_TEMPLATE/",
                ".github/pull_request_template.md",
                "docs/checklists/pr-review.md",
                "docs/checklists/issue-triage.md",
                "docs/labels.md",
            ],
            "This supports maintainer workflow readiness, not contributor adoption.",
        ),
        _item(
            checks,
            "Public wording passed claim-hygiene review.",
            ["Public claim hygiene"],
            ["maintainer-deck claims . --fail-on-findings"],
            "This only checks risky wording patterns; it cannot verify every public claim.",
        ),
        _item(
            checks,
            "No obvious secret-like values were found by the lightweight scanner.",
            ["Secret hygiene scan"],
            ["maintainer-deck secrets . --fail-on-findings"],
            "Regex checks are a safety aid, not proof that no secret exists.",
        ),
    ]


def render_evidence_markdown(items: Iterable[EvidenceItem]) -> str:
    lines = [
        "# Maintainer Deck Evidence Map",
        "",
        "Use this as cautious public-claim support, not as proof of adoption,",
        "criticality, certification, or security review.",
        "",
    ]
    for item in items:
        lines.extend(
            [
                f"## {item.claim}",
                "",
                f"Status: **{item.status.upper()}**",
                "",
                "Evidence:",
            ]
        )
        for evidence in item.evidence:
            lines.append(f"- `{evidence}`")
        lines.extend(["", f"Limit: {item.limits}", ""])
    return "\n".join(lines)


def render_evidence_json(items: Iterable[EvidenceItem]) -> str:
    return json.dumps([item.to_dict() for item in items], indent=2, sort_keys=True) + "\n"


def has_evidence_gaps(items: Iterable[EvidenceItem]) -> bool:
    return any(item.status != "supported" for item in items)


def _item(
    checks: dict[str, str],
    claim: str,
    required_checks: List[str],
    evidence: List[str],
    limits: str,
) -> EvidenceItem:
    missing = [name for name in required_checks if checks.get(name) != "pass"]
    if missing:
        return EvidenceItem(
            claim=claim,
            status="needs-review",
            evidence=[f"Missing or not passing: {', '.join(missing)}"],
            limits=limits,
        )
    return EvidenceItem(
        claim=claim,
        status="supported",
        evidence=evidence,
        limits=limits,
    )
