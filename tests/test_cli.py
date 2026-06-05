from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import tempfile
import unittest

from maintainer_deck.cli import main


class CliTests(unittest.TestCase):
    def test_scan_returns_success_for_existing_repo(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "# Example\n\nInstall it, run usage examples, and review security notes.\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["scan", str(root), "--format", "json"])

            self.assertEqual(exit_code, 0, output.getvalue())

    def test_scan_returns_error_for_missing_repo(self) -> None:
        with redirect_stderr(StringIO()):
            exit_code = main(["scan", "does-not-exist"])

        self.assertEqual(exit_code, 2)

    def test_scan_supports_html_output(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["scan", str(root), "--format", "html"])

            self.assertEqual(exit_code, 0, output.getvalue())
            self.assertIn("<!doctype html>", output.getvalue())
            self.assertIn("Maintainer Deck Report", output.getvalue())

    def test_init_dry_run_does_not_create_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "preview-only"

            with redirect_stdout(StringIO()):
                exit_code = main(["init", str(target), "--dry-run"])

            self.assertEqual(exit_code, 0)
            self.assertFalse(target.exists())

    def test_init_full_profile_preview_includes_optional_policy_docs(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "preview-only"
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["init", str(target), "--dry-run", "--profile", "full"])

            self.assertEqual(exit_code, 0)
            self.assertIn("docs/dependency-policy.md", output.getvalue())
            self.assertIn("docs/automation-policy.md", output.getvalue())

    def test_doctor_returns_plain_language_summary(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["doctor", str(root)])

            self.assertEqual(exit_code, 0)
            self.assertIn("Maintainer Deck Doctor", output.getvalue())
            self.assertIn("Recommended next steps", output.getvalue())

    def test_doctor_output_uses_repo_folder_name_only(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "example-repo"
            root.mkdir()
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["doctor", str(root)])

            text = output.getvalue()
            self.assertEqual(exit_code, 0)
            self.assertIn("Repository: example-repo", text)
            self.assertNotIn(str(root.parent), text)

    def test_brief_returns_claim_guard_without_full_local_path(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "example-repo"
            root.mkdir()
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["brief", str(root)])

            text = output.getvalue()
            self.assertEqual(exit_code, 0)
            self.assertIn("Maintainer Deck Brief", text)
            self.assertIn("Claim Guard", text)
            self.assertIn("Do not claim users, stars, downloads", text)
            self.assertIn("Repository: example-repo", text)
            self.assertNotIn(str(root.parent), text)

    def test_evidence_outputs_cautious_claim_map(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "example-repo"
            root.mkdir()
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["evidence", str(root)])

            text = output.getvalue()
            self.assertEqual(exit_code, 0)
            self.assertIn("Maintainer Deck Evidence Map", text)
            self.assertIn("Status:", text)
            self.assertIn("Limit:", text)
            self.assertNotIn(str(root.parent), text)

    def test_evidence_can_fail_on_gaps(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")

            with redirect_stdout(StringIO()):
                exit_code = main(["evidence", str(root), "--fail-on-gaps"])

            self.assertEqual(exit_code, 1)

    def test_brief_returns_error_when_possible_secrets_exist(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / ".env").write_text(
                "sec" + "ret=abcdefghijklmnop\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["brief", str(root)])

            self.assertEqual(exit_code, 1)
            self.assertIn("Stop: possible secrets were found", output.getvalue())

    def test_doctor_returns_error_when_possible_secrets_exist(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / ".env").write_text(
                "sec" + "ret=abcdefghijklmnop\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["doctor", str(root)])

            self.assertEqual(exit_code, 1)
            self.assertIn("Stop and review possible secrets", output.getvalue())

    def test_brief_returns_error_when_risky_claims_exist(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "This project is trusted by maintainers everywhere.\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["brief", str(root)])

            self.assertEqual(exit_code, 1)
            self.assertIn("Needs wording review", output.getvalue())

    def test_doctor_returns_error_when_risky_claims_exist(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "This project is trusted by maintainers everywhere.\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["doctor", str(root)])

            self.assertEqual(exit_code, 1)
            self.assertIn("Needs wording review", output.getvalue())
            self.assertIn("maintainer-deck claims", output.getvalue())

    def test_publish_check_fails_on_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "https://github.com/YOUR-GITHUB-USERNAME/example\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["publish-check", str(root)])

            self.assertEqual(exit_code, 1)
            self.assertIn("Publish check failed", output.getvalue())

    def test_claims_command_fails_on_risky_claims_when_requested(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "This project is trusted by maintainers everywhere.\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["claims", str(root), "--fail-on-findings"])

            self.assertEqual(exit_code, 1)
            self.assertIn("risky public claim pattern", output.getvalue())
            self.assertIn("README.md", output.getvalue())

    def test_publish_check_passes_for_complete_initialized_repo(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "# Example\n\n"
                "## Installation\n\nInstall it locally.\n\n"
                "## Usage\n\nRun the documented command.\n\n"
                "## Security\n\nReview security notes before publishing.\n",
                encoding="utf-8",
            )
            (root / "LICENSE").write_text("MIT\n", encoding="utf-8")
            (root / "GOVERNANCE.md").write_text("# Governance\n", encoding="utf-8")
            (root / "MAINTAINERS.md").write_text("# Maintainers\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "ecosystem-positioning.md").write_text(
                "# Ecosystem Positioning\n",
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
            (root / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
            (root / ".github" / "ISSUE_TEMPLATE" / "bug.yml").write_text(
                "name: Bug\n",
                encoding="utf-8",
            )
            (root / ".github" / "pull_request_template.md").write_text(
                "## Summary\n\nWhat changed?\n\n## Checks\n\n"
                "- [ ] Tests were run.\n"
                "- [ ] No secrets or private data are included.\n",
                encoding="utf-8",
            )
            (root / "CONTRIBUTING.md").write_text(
                "# Contributing\n\n"
                "Run tests before opening a pull request. Do not include secrets.\n",
                encoding="utf-8",
            )
            (root / "CODE_OF_CONDUCT.md").write_text("# Code\n", encoding="utf-8")
            (root / "ROADMAP.md").write_text("# Roadmap\n", encoding="utf-8")
            (root / "SECURITY.md").write_text(
                "# Security\n\nDo not post vulnerabilities in a public issue. "
                "Use private follow-up for sensitive reports.\n",
                encoding="utf-8",
            )
            (root / "PRIVACY.md").write_text("# Privacy\n", encoding="utf-8")
            (root / ".gitignore").write_text(".env\n", encoding="utf-8")
            (root / ".env.example").write_text("API_KEY=replace-me\n", encoding="utf-8")
            (root / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
            (root / "docs" / "checklists").mkdir(parents=True, exist_ok=True)
            (root / "docs" / "threat-model.md").write_text(
                "# Threat Model\n",
                encoding="utf-8",
            )
            (root / "docs" / "dependency-policy.md").write_text(
                "# Dependency Policy\n",
                encoding="utf-8",
            )
            (root / "docs" / "automation-policy.md").write_text(
                "# Automation Policy\n",
                encoding="utf-8",
            )
            (root / "docs" / "adversarial-review.md").write_text(
                "# Adversarial Review\n",
                encoding="utf-8",
            )
            (root / "docs" / "checklists" / "release.md").write_text(
                "# Release\n\nRun tests, update changelog, review secrets, and write release notes.\n",
                encoding="utf-8",
            )
            (root / "docs" / "checklists" / "security-intake.md").write_text(
                "# Security Intake\n",
                encoding="utf-8",
            )
            (root / "docs" / "checklists" / "maintainer.md").write_text(
                "# Maintainer\n",
                encoding="utf-8",
            )
            (root / "docs" / "checklists" / "issue-triage.md").write_text(
                "# Issue Triage\n",
                encoding="utf-8",
            )
            (root / "docs" / "checklists" / "pr-review.md").write_text(
                "# Pull Request Review\n",
                encoding="utf-8",
            )
            (root / "docs" / "good-first-issues.md").write_text(
                "# Good first issues\n",
                encoding="utf-8",
            )
            (root / "docs" / "labels.md").write_text(
                "# Label Taxonomy\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["publish-check", str(root)])

            self.assertEqual(exit_code, 0, output.getvalue())
            self.assertIn("Publish check passed", output.getvalue())

    def test_metadata_dry_run_does_not_write_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            readme = root / "README.md"
            readme.write_text(
                "https://github.com/YOUR-GITHUB-USERNAME/maintainer-deck\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(["metadata", str(root), "--owner", "alice"])

            self.assertEqual(exit_code, 0)
            self.assertIn("would update", output.getvalue())
            self.assertIn("YOUR-GITHUB-USERNAME", readme.read_text(encoding="utf-8"))

    def test_metadata_apply_writes_public_repo_values(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            readme = root / "README.md"
            readme.write_text(
                "https://github.com/YOUR-GITHUB-USERNAME/maintainer-deck\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(
                    ["metadata", str(root), "--owner", "alice", "--repo", "oss-kit", "--apply"]
                )

            self.assertEqual(exit_code, 0)
            self.assertIn("updated", output.getvalue())
            self.assertIn(
                "https://github.com/alice/maintainer-deck",
                readme.read_text(encoding="utf-8"),
            )

    def test_metadata_allows_repo_dots_underscores_and_hyphens(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            readme = Path(temp) / "README.md"
            readme.write_text(
                "https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPO\n",
                encoding="utf-8",
            )
            output = StringIO()

            with redirect_stdout(output):
                exit_code = main(
                    [
                        "metadata",
                        temp,
                        "--owner",
                        "thekeveldikev",
                        "--repo",
                        "maintainer_deck.docs",
                        "--apply",
                    ]
                )

            self.assertEqual(exit_code, 0)
            self.assertIn(
                "https://github.com/thekeveldikev/maintainer_deck.docs",
                readme.read_text(encoding="utf-8"),
            )

    def test_metadata_rejects_invalid_owner(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            with redirect_stderr(StringIO()):
                exit_code = main(["metadata", temp, "--owner", "bad owner"])

            self.assertEqual(exit_code, 2)

    def test_metadata_rejects_owner_with_underscore(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            with redirect_stderr(StringIO()):
                exit_code = main(["metadata", temp, "--owner", "bad_owner"])

            self.assertEqual(exit_code, 2)

    def test_metadata_rejects_repo_git_suffix(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            with redirect_stderr(StringIO()):
                exit_code = main(
                    ["metadata", temp, "--owner", "alice", "--repo", "example.git"]
                )

            self.assertEqual(exit_code, 2)


if __name__ == "__main__":
    unittest.main()
