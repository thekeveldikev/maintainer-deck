from pathlib import Path
import tempfile
import unittest

from maintainer_deck.scanner import scan_repository
from maintainer_deck.secret_scan import scan_for_secrets
from maintainer_deck.templates import initialize_project


class ScannerTests(unittest.TestCase):
    def test_minimal_repo_reports_missing_maintenance_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")

            audit = scan_repository(root)

            self.assertLess(audit.score, 80)
            failing_names = {check.name for check in audit.checks if check.status == "fail"}
            self.assertIn("License", failing_names)
            self.assertIn("Security policy", failing_names)

    def test_report_path_uses_repo_folder_name_only(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "example-repo"
            root.mkdir()
            (root / "README.md").write_text("# Example\n", encoding="utf-8")

            audit = scan_repository(root)

            self.assertEqual(audit.path, "example-repo")
            self.assertNotIn(str(root.parent), audit.path)

    def test_initialized_repo_scores_high_without_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "LICENSE").write_text("MIT\n", encoding="utf-8")
            initialize_project(root, profile="full")
            (root / "PRIVACY.md").write_text("# Privacy\n", encoding="utf-8")
            (root / "docs" / "threat-model.md").write_text(
                "# Threat Model\n",
                encoding="utf-8",
            )
            (root / "tests").mkdir()
            (root / "tests" / "test_example.py").write_text(
                "def test_example():\n    assert True\n",
                encoding="utf-8",
            )
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / ".github" / "workflows" / "test.yml").write_text(
                "name: tests\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            self.assertGreaterEqual(audit.score, 90)
            self.assertEqual(audit.secret_findings, [])

    def test_secret_scan_redacts_real_values_and_ignores_examples(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            value = "abcdefgh" + "ijklmnop"
            (root / ".env").write_text(
                "sec" + f"ret={value}\n",
                encoding="utf-8",
            )
            (root / ".env.example").write_text(
                "secret=replace-with-your-local-value-only\n",
                encoding="utf-8",
            )

            findings = scan_for_secrets(root)

            self.assertEqual(len(findings), 1)
            self.assertNotIn(value, findings[0].excerpt)
            self.assertIn("[REDACTED]", findings[0].excerpt)

    def test_init_does_not_overwrite_existing_files_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            existing = root / "CONTRIBUTING.md"
            existing.write_text("keep me\n", encoding="utf-8")

            initialize_project(root)

            self.assertEqual(existing.read_text(encoding="utf-8"), "keep me\n")

    def test_init_dry_run_does_not_write_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "new-repo"

            results = initialize_project(root, dry_run=True)

            self.assertFalse(root.exists())
            self.assertTrue(results)
            self.assertTrue(all(result.status.startswith("would ") for result in results))

    def test_init_lean_profile_avoids_optional_policy_docs(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            initialize_project(root)

            self.assertTrue((root / "SECURITY.md").exists())
            self.assertTrue((root / "docs" / "checklists" / "release.md").exists())
            self.assertFalse(
                (root / ".github" / "ISSUE_TEMPLATE" / "maintainer_feedback.yml").exists()
            )
            self.assertFalse((root / "docs" / "dependency-policy.md").exists())
            self.assertFalse((root / "docs" / "automation-policy.md").exists())
            self.assertFalse((root / "docs" / "adversarial-review.md").exists())

    def test_init_full_profile_keeps_optional_policy_docs_available(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            initialize_project(root, profile="full")

            self.assertTrue((root / "docs" / "dependency-policy.md").exists())
            self.assertTrue((root / "docs" / "automation-policy.md").exists())
            self.assertTrue((root / "docs" / "adversarial-review.md").exists())
            self.assertTrue(
                (root / ".github" / "ISSUE_TEMPLATE" / "maintainer_feedback.yml").exists()
            )

    def test_publication_placeholders_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "git clone https://github.com/YOUR-GITHUB-USERNAME/example.git\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            placeholder_checks = [
                check
                for check in audit.checks
                if check.name == "Repository metadata placeholders"
            ]
            self.assertEqual(len(placeholder_checks), 1)
            self.assertEqual(placeholder_checks[0].status, "warn")

    def test_public_claim_hygiene_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "This project is used by thousands.\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            claim_checks = [
                check
                for check in audit.checks
                if check.name == "Public claim hygiene"
            ]
            self.assertEqual(len(claim_checks), 1)
            self.assertEqual(claim_checks[0].status, "warn")
            self.assertEqual(len(audit.claim_findings), 1)

    def test_thin_security_policy_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "SECURITY.md").write_text("lol\n", encoding="utf-8")

            audit = scan_repository(root)

            quality_checks = [
                check
                for check in audit.checks
                if check.name == "Security policy actionable content"
            ]
            self.assertEqual(len(quality_checks), 1)
            self.assertEqual(quality_checks[0].status, "warn")

    def test_thin_readme_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")

            audit = scan_repository(root)

            readme_checks = [
                check
                for check in audit.checks
                if check.name == "README practical content"
            ]
            self.assertEqual(len(readme_checks), 1)
            self.assertEqual(readme_checks[0].status, "warn")

    def test_thin_release_checklist_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs" / "checklists").mkdir(parents=True)
            (root / "docs" / "checklists" / "release.md").write_text(
                "ship it\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            release_checks = [
                check
                for check in audit.checks
                if check.name == "Release checklist practical content"
            ]
            self.assertEqual(len(release_checks), 1)
            self.assertEqual(release_checks[0].status, "warn")

    def test_thin_contributing_guide_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "CONTRIBUTING.md").write_text("# Contributing\n", encoding="utf-8")

            audit = scan_repository(root)

            contributing_checks = [
                check
                for check in audit.checks
                if check.name == "Contributing guide practical content"
            ]
            self.assertEqual(len(contributing_checks), 1)
            self.assertEqual(contributing_checks[0].status, "warn")

    def test_thin_pull_request_template_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / ".github").mkdir()
            (root / ".github" / "pull_request_template.md").write_text(
                "## Summary\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            template_checks = [
                check
                for check in audit.checks
                if check.name == "Pull request template practical content"
            ]
            self.assertEqual(len(template_checks), 1)
            self.assertEqual(template_checks[0].status, "warn")

    def test_pr_review_checklist_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs" / "checklists").mkdir(parents=True)
            (root / "docs" / "checklists" / "pr-review.md").write_text(
                "# Pull Request Review\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            checklist_checks = [
                check
                for check in audit.checks
                if check.name == "Pull request review checklist"
            ]
            self.assertEqual(len(checklist_checks), 1)
            self.assertEqual(checklist_checks[0].status, "pass")

    def test_issue_triage_checklist_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs" / "checklists").mkdir(parents=True)
            (root / "docs" / "checklists" / "issue-triage.md").write_text(
                "# Issue Triage\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            checklist_checks = [
                check
                for check in audit.checks
                if check.name == "Issue triage checklist"
            ]
            self.assertEqual(len(checklist_checks), 1)
            self.assertEqual(checklist_checks[0].status, "pass")

    def test_security_intake_checklist_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs" / "checklists").mkdir(parents=True)
            (root / "docs" / "checklists" / "security-intake.md").write_text(
                "# Security Intake\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            checklist_checks = [
                check
                for check in audit.checks
                if check.name == "Security intake checklist"
            ]
            self.assertEqual(len(checklist_checks), 1)
            self.assertEqual(checklist_checks[0].status, "pass")

    def test_dependency_policy_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "dependency-policy.md").write_text(
                "# Dependency Policy\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            policy_checks = [
                check
                for check in audit.checks
                if check.name == "Dependency policy"
            ]
            self.assertEqual(len(policy_checks), 1)
            self.assertEqual(policy_checks[0].status, "pass")

    def test_automation_policy_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "automation-policy.md").write_text(
                "# Automation Policy\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            policy_checks = [
                check
                for check in audit.checks
                if check.name == "Automation policy"
            ]
            self.assertEqual(len(policy_checks), 1)
            self.assertEqual(policy_checks[0].status, "pass")

    def test_maintainer_roles_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "MAINTAINERS.md").write_text(
                "# Maintainers\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            role_checks = [
                check
                for check in audit.checks
                if check.name == "Maintainer roles"
            ]
            self.assertEqual(len(role_checks), 1)
            self.assertEqual(role_checks[0].status, "pass")

    def test_ecosystem_positioning_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "ecosystem-positioning.md").write_text(
                "# Ecosystem Positioning\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            positioning_checks = [
                check
                for check in audit.checks
                if check.name == "Ecosystem positioning"
            ]
            self.assertEqual(len(positioning_checks), 1)
            self.assertEqual(positioning_checks[0].status, "pass")

    def test_adversarial_review_notes_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "adversarial-review.md").write_text(
                "# Adversarial Review\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            review_checks = [
                check
                for check in audit.checks
                if check.name == "Adversarial review notes"
            ]
            self.assertEqual(len(review_checks), 1)
            self.assertEqual(review_checks[0].status, "pass")

    def test_label_taxonomy_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "labels.md").write_text(
                "# Label Taxonomy\n",
                encoding="utf-8",
            )

            audit = scan_repository(root)

            label_checks = [
                check
                for check in audit.checks
                if check.name == "Label taxonomy"
            ]
            self.assertEqual(len(label_checks), 1)
            self.assertEqual(label_checks[0].status, "pass")

    def test_label_consistency_passes_when_template_labels_are_documented(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "labels.md").write_text(
                "# Labels\n\n- `bug`\n- `feedback`\n",
                encoding="utf-8",
            )
            (root / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
            (root / ".github" / "ISSUE_TEMPLATE" / "feedback.yml").write_text(
                'name: Feedback\nlabels: ["feedback", "bug"]\n',
                encoding="utf-8",
            )

            audit = scan_repository(root)

            consistency_checks = [
                check for check in audit.checks if check.name == "Label consistency"
            ]
            self.assertEqual(len(consistency_checks), 1)
            self.assertEqual(consistency_checks[0].status, "pass")

    def test_label_consistency_warns_when_template_label_is_not_documented(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "labels.md").write_text(
                "# Labels\n\n- `bug`\n",
                encoding="utf-8",
            )
            (root / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
            (root / ".github" / "ISSUE_TEMPLATE" / "feedback.yml").write_text(
                'name: Feedback\nlabels: ["feedback", "bug"]\n',
                encoding="utf-8",
            )

            audit = scan_repository(root)

            consistency_checks = [
                check for check in audit.checks if check.name == "Label consistency"
            ]
            self.assertEqual(len(consistency_checks), 1)
            self.assertEqual(consistency_checks[0].status, "warn")
            self.assertIn("feedback", consistency_checks[0].message)


if __name__ == "__main__":
    unittest.main()
