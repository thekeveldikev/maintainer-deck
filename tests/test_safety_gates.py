from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class SafetyGateTests(unittest.TestCase):
    def test_preflight_runs_publication_safety_gates(self) -> None:
        text = (ROOT / "scripts" / "preflight.py").read_text(encoding="utf-8")

        self.assertIn('"evidence", ".", "--fail-on-gaps"', text)
        self.assertIn('"claims", ".", "--fail-on-findings"', text)
        self.assertIn('"publish-check", "."', text)
        self.assertIn('"secrets", ".", "--fail-on-findings"', text)

    def test_github_actions_runs_publication_safety_gates(self) -> None:
        text = (ROOT / ".github" / "workflows" / "test.yml").read_text(
            encoding="utf-8"
        )

        self.assertIn("python -m maintainer_deck evidence . --fail-on-gaps", text)
        self.assertIn("python -m maintainer_deck claims . --fail-on-findings", text)
        self.assertIn("python -m maintainer_deck publish-check .", text)
        self.assertIn("python -m maintainer_deck secrets . --fail-on-findings", text)

    def test_github_actions_covers_local_python_version(self) -> None:
        text = (ROOT / ".github" / "workflows" / "test.yml").read_text(
            encoding="utf-8"
        )

        self.assertIn('"3.14"', text)


if __name__ == "__main__":
    unittest.main()
