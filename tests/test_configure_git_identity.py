from __future__ import annotations

import importlib.util
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "configure_git_identity.py"
SPEC = importlib.util.spec_from_file_location("configure_git_identity", SCRIPT)
assert SPEC is not None
configure_git_identity = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(configure_git_identity)


class ConfigureGitIdentityTests(unittest.TestCase):
    def test_accepts_github_noreply_email(self) -> None:
        configure_git_identity.validate_identity(
            "maintainer",
            "12345678+maintainer@users.noreply.github.com",
        )

    def test_rejects_multiple_at_signs(self) -> None:
        with self.assertRaises(ValueError):
            configure_git_identity.validate_identity(
                "maintainer",
                "person@example.com@users.noreply.github.com",
            )

    def test_rejects_non_noreply_email_by_default(self) -> None:
        with self.assertRaises(ValueError):
            configure_git_identity.validate_identity(
                "thekeveldikev",
                "person@example.com",
            )

    def test_allows_public_email_with_explicit_override(self) -> None:
        configure_git_identity.validate_identity(
            "Maintainer",
            "public@example.com",
            allow_public_email=True,
        )

    def test_preview_does_not_change_git_config(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            exit_code = configure_git_identity.configure_identity(
                "maintainer",
                "12345678+maintainer@users.noreply.github.com",
                apply=False,
            )

        self.assertEqual(exit_code, 0)
        self.assertIn("Preview only", output.getvalue())


if __name__ == "__main__":
    unittest.main()
