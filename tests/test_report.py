import json
import unittest

from maintainer_deck.report import (
    render_brief,
    render_html,
    render_json,
    render_markdown,
)
from maintainer_deck.claim_scan import ClaimFinding
from maintainer_deck.scanner import Audit, Check


class ReportTests(unittest.TestCase):
    def test_html_report_escapes_check_content(self) -> None:
        audit = Audit(
            path="example",
            checks=[
                Check(
                    category="Security",
                    name="<script>",
                    status="fail",
                    message="Missing <file>",
                    recommendation="Add SECURITY.md & review.",
                )
            ],
            secret_findings=[],
        )

        html = render_html(audit)

        self.assertIn("&lt;script&gt;", html)
        self.assertIn("Missing &lt;file&gt;", html)
        self.assertIn("Add SECURITY.md &amp; review.", html)
        self.assertNotIn("<script>", html)

    def test_html_report_escapes_claim_findings(self) -> None:
        audit = Audit(
            path="example",
            checks=[],
            secret_findings=[],
            claim_findings=[
                ClaimFinding(
                    path="README.md",
                    line=1,
                    kind="Adoption claim",
                    excerpt="Trusted by <script>alert(1)</script>",
                )
            ],
        )

        html = render_html(audit)

        self.assertIn("Trusted by &lt;script&gt;alert(1)&lt;/script&gt;", html)
        self.assertNotIn("<script>alert(1)</script>", html)

    def test_brief_includes_claim_guard_and_evidence(self) -> None:
        audit = Audit(
            path="example",
            checks=[
                Check("Security", "Security policy", "pass", "ok", "add it"),
                Check("Security", "Privacy statement", "pass", "ok", "add it"),
                Check("Security", "Threat model", "pass", "ok", "add it"),
                Check("Security", "Security intake checklist", "pass", "ok", "add it"),
                Check("Security", "Dependency policy", "pass", "ok", "add it"),
                Check("Security", "Automation policy", "pass", "ok", "add it"),
                Check("Governance", "Ecosystem positioning", "pass", "ok", "add it"),
                Check("Quality", "Adversarial review notes", "pass", "ok", "add it"),
                Check("Governance", "Maintainer roles", "pass", "ok", "add it"),
            ],
            secret_findings=[],
        )

        brief = render_brief(audit)

        self.assertIn("Maintainer Deck Brief", brief)
        self.assertIn("Evidence You Can Mention", brief)
        self.assertIn("Claim Guard", brief)
        self.assertIn("Do not claim users, stars, downloads", brief)
        self.assertIn("Ecosystem positioning", brief)
        self.assertNotIn("C:\\", brief)

    def test_human_reports_lead_with_check_counts_not_numeric_score(self) -> None:
        audit = Audit(
            path="example",
            checks=[
                Check("Governance", "README", "pass", "ok", "add it"),
                Check("Security", "Security policy", "warn", "thin", "expand it"),
                Check("Release", "Changelog", "fail", "missing", "add it"),
            ],
            secret_findings=[],
        )

        markdown = render_markdown(audit)
        brief = render_brief(audit)
        html = render_html(audit)

        self.assertIn("Checklist result", markdown)
        self.assertIn("Checklist result", brief)
        self.assertIn("Checklist result", html)
        self.assertNotIn("/100", markdown)
        self.assertNotIn("/100", brief)
        self.assertNotIn("/100", html)

    def test_json_keeps_machine_readable_score(self) -> None:
        audit = Audit(
            path="example",
            checks=[Check("Governance", "README", "pass", "ok", "add it")],
            secret_findings=[],
        )

        payload = json.loads(render_json(audit))

        self.assertIn("score", payload)
