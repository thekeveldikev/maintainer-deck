import unittest

from maintainer_deck.evidence import (
    build_evidence_map,
    has_evidence_gaps,
    render_evidence_json,
    render_evidence_markdown,
)
from maintainer_deck.scanner import Audit, Check


class EvidenceTests(unittest.TestCase):
    def test_supported_items_include_limits(self) -> None:
        audit = Audit(
            path="example",
            checks=[
                Check("Documentation Quality", "README practical content", "pass", "", ""),
                Check("Security", "Privacy statement", "pass", "", ""),
                Check("Security", "Threat model", "pass", "", ""),
                Check("Security", "Security policy", "pass", "", ""),
                Check("Documentation Quality", "Security policy actionable content", "pass", "", ""),
                Check("Security", "Security intake checklist", "pass", "", ""),
                Check("Release Readiness", "Changelog", "pass", "", ""),
                Check("Release Readiness", "Release checklist", "pass", "", ""),
                Check("Documentation Quality", "Release checklist practical content", "pass", "", ""),
                Check("Contributor Onboarding", "Contributing guide", "pass", "", ""),
                Check("Documentation Quality", "Contributing guide practical content", "pass", "", ""),
                Check("Contributor Onboarding", "Issue templates", "pass", "", ""),
                Check("Contributor Onboarding", "Pull request template", "pass", "", ""),
                Check("Documentation Quality", "Pull request template practical content", "pass", "", ""),
                Check("Quality", "Pull request review checklist", "pass", "", ""),
                Check("Quality", "Issue triage checklist", "pass", "", ""),
                Check("Contributor Onboarding", "Label taxonomy", "pass", "", ""),
                Check("Publication Readiness", "Public claim hygiene", "pass", "", ""),
                Check("Security", "Secret hygiene scan", "pass", "", ""),
            ],
            secret_findings=[],
        )

        items = build_evidence_map(audit)
        markdown = render_evidence_markdown(items)

        self.assertFalse(has_evidence_gaps(items))
        self.assertIn("SUPPORTED", markdown)
        self.assertIn("not as proof of adoption", markdown)
        self.assertIn("security audit", markdown)

    def test_missing_checks_create_evidence_gaps(self) -> None:
        audit = Audit(
            path="example",
            checks=[
                Check("Governance", "README", "pass", "", ""),
            ],
            secret_findings=[],
        )

        items = build_evidence_map(audit)
        json_text = render_evidence_json(items)

        self.assertTrue(has_evidence_gaps(items))
        self.assertIn("needs-review", json_text)
        self.assertIn("Missing or not passing", json_text)


if __name__ == "__main__":
    unittest.main()
