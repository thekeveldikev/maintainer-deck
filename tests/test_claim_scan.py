from pathlib import Path
import tempfile
import unittest

from maintainer_deck.claim_scan import scan_for_claims


class ClaimScanTests(unittest.TestCase):
    def test_detects_inflated_public_claims(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Maintainer Deck is critical infrastructure used by thousands.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertGreaterEqual(len(findings), 1)
            self.assertEqual(findings[0].path, "README.md")
            self.assertIn("claim", findings[0].kind.lower())

    def test_ignores_guardrail_examples(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Public wording to avoid:\n"
                "\n"
                "Maintainer Deck is critical infrastructure.\n"
                "\n"
                "Prefer evidence-based wording instead.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(findings, [])

    def test_disclaimer_line_does_not_hide_later_adoption_claim(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Maintainer Deck is not a security audit.\n"
                "Maintainer Deck is trusted by thousands.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].kind, "Adoption claim")

    def test_unrelated_no_line_does_not_hide_certification_or_adoption_claims(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "There is no roadmap yet.\n"
                "Maintainer Deck is certified and used by thousands.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(
                {finding.kind for finding in findings},
                {"Certification claim", "Adoption claim"},
            )

    def test_same_line_negated_claim_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Maintainer Deck is not critical infrastructure.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(findings, [])

    def test_wrapped_disclaimer_sentence_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Maintainer Deck does not prove that a project is adopted, important,\n"
                "secure, audited, or critical infrastructure.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(findings, [])

    def test_same_line_disclaimer_does_not_hide_next_sentence_claim(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Maintainer Deck is not a security audit. It is trusted by thousands.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].kind, "Adoption claim")

    def test_warning_heading_does_not_hide_later_free_standing_claim(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Avoid inflated language:\n"
                "Review launch copy carefully.\n"
                "Maintainer Deck is trusted by thousands.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].kind, "Adoption claim")

    def test_without_implying_certification_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Map checks to standards without implying certification.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(findings, [])

    def test_wrapped_without_implying_certification_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Map checks to existing standards as a reference, without implying\n"
                "certification.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(findings, [])

    def test_common_mistakes_warning_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Common mistakes: Claiming security guarantees or adoption without evidence.\n",
                encoding="utf-8",
            )

            findings = scan_for_claims(root)

            self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
