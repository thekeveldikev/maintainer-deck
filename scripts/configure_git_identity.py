from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import List, Optional


ROOT = Path(__file__).resolve().parents[1]
NOREPLY_DOMAIN = "@users.noreply.github.com"


def is_github_noreply(email: str) -> bool:
    value = email.strip().lower()
    return bool(value) and value.count("@") == 1 and value.endswith(NOREPLY_DOMAIN)


def validate_identity(name: str, email: str, *, allow_public_email: bool = False) -> None:
    if not name.strip():
        raise ValueError("Git author name is required.")
    cleaned_email = email.strip()
    if (
        not cleaned_email
        or cleaned_email.count("@") != 1
        or any(character.isspace() for character in cleaned_email)
    ):
        raise ValueError("Git author email must look like a single email address.")
    if not is_github_noreply(email) and not allow_public_email:
        raise ValueError(
            "This does not look like a GitHub noreply email address. "
            "Use --allow-public-email only if you intentionally want this email "
            "attached to public commits."
        )


def configure_identity(
    name: str,
    email: str,
    *,
    apply: bool = False,
    allow_public_email: bool = False,
) -> int:
    validate_identity(name, email, allow_public_email=allow_public_email)

    if not apply:
        print("Preview only. No Git settings were changed.")
        print("This would set the Git author name and email for this repository only.")
        print("Run again with --apply after reviewing the name and email.")
        return 0

    commands = [
        ["git", "config", "user.name", name.strip()],
        ["git", "config", "user.email", email.strip()],
    ]
    for command in commands:
        result = subprocess.run(command, cwd=ROOT, check=False)
        if result.returncode != 0:
            print("Git identity configuration failed.", file=sys.stderr)
            return result.returncode

    if is_github_noreply(email):
        print("Git author identity configured locally with a GitHub noreply email.")
    else:
        print("Git author identity configured locally. Verify this email is safe to publish.")
    print("Run `python scripts/preflight.py` before committing.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Configure a publish-safe Git author identity for this repository."
    )
    parser.add_argument("--name", required=True, help="Public Git author name to use.")
    parser.add_argument("--email", required=True, help="Publish-safe Git author email to use.")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually update repository-local Git config.",
    )
    parser.add_argument(
        "--allow-public-email",
        action="store_true",
        help=(
            "Allow a non-noreply email. Use only if you intentionally want that "
            "email attached to public commits."
        ),
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return configure_identity(
            args.name,
            args.email,
            apply=args.apply,
            allow_public_email=args.allow_public_email,
        )
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
