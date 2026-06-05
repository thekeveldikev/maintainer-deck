from __future__ import annotations

import subprocess
import sys
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    env = os.environ.copy()
    src_path = str(ROOT / "src")
    env["PYTHONPATH"] = (
        src_path if not env.get("PYTHONPATH") else f"{src_path}{os.pathsep}{env['PYTHONPATH']}"
    )
    checks = [
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        [sys.executable, "-m", "maintainer_deck", "scan", "."],
        [sys.executable, "-m", "maintainer_deck", "evidence", ".", "--fail-on-gaps"],
        [sys.executable, "-m", "maintainer_deck", "claims", ".", "--fail-on-findings"],
        [sys.executable, "-m", "maintainer_deck", "publish-check", "."],
        [sys.executable, "-m", "maintainer_deck", "secrets", ".", "--fail-on-findings"],
        ["git", "status", "--short", "--branch"],
    ]
    for command in checks:
        print(f"\n$ {' '.join(command)}", flush=True)
        result = subprocess.run(command, cwd=ROOT, env=env, check=False)
        if result.returncode != 0:
            print(f"\nPreflight failed at: {' '.join(command)}", file=sys.stderr)
            return result.returncode
    _print_git_author_email_note()
    print("\nPreflight completed. Review git status before committing or pushing.")
    return 0


def _print_git_author_email_note() -> None:
    result = subprocess.run(
        ["git", "config", "--get", "user.email"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    email = result.stdout.strip()
    if not email:
        print(
            "\nGit author email: not configured. Set a publish-safe Git author "
            "email before committing. See docs/git-author-email-privacy.md. "
            "You can use scripts/configure_git_identity.py for repository-local setup."
        )
        return
    if email.lower().endswith("@users.noreply.github.com"):
        print("\nGit author email: GitHub no-reply address appears to be configured.")
        return
    print(
        "\nGit author email: configured. Verify it is safe to publish before "
        "committing; pushed commits can expose the author email. "
        "See docs/git-author-email-privacy.md."
    )


if __name__ == "__main__":
    raise SystemExit(main())
