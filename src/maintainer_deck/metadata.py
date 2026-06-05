from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
from typing import List


GITHUB_OWNER_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}$")
GITHUB_REPO_RE = re.compile(r"^[A-Za-z0-9._-]{1,100}$")


@dataclass(frozen=True)
class MetadataUpdate:
    path: str
    status: str


TARGET_FILES = [
    "README.md",
    "pyproject.toml",
    ".github/ISSUE_TEMPLATE/config.yml",
]


def configure_repository_metadata(
    root: Path, owner: str, repo: str, apply: bool = False
) -> List[MetadataUpdate]:
    _validate_github_owner(owner)
    _validate_github_repo(repo)
    root = root.resolve()
    if not root.exists():
        raise FileNotFoundError(f"Repository path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")

    updates: List[MetadataUpdate] = []
    replacements = {
        "YOUR-GITHUB-USERNAME": owner,
        "YOUR-REPO": repo,
    }
    for relative_path in TARGET_FILES:
        path = root / relative_path
        if not path.exists():
            updates.append(MetadataUpdate(relative_path, "missing"))
            continue
        text = path.read_text(encoding="utf-8")
        updated = text
        for old, new in replacements.items():
            updated = updated.replace(old, new)
        if updated == text:
            updates.append(MetadataUpdate(relative_path, "unchanged"))
            continue
        if apply:
            path.write_text(updated, encoding="utf-8")
            updates.append(MetadataUpdate(relative_path, "updated"))
        else:
            updates.append(MetadataUpdate(relative_path, "would update"))
    return updates


def _validate_github_owner(value: str) -> None:
    if not GITHUB_OWNER_RE.match(value):
        raise ValueError(
            "Invalid GitHub owner: use 1-39 letters, numbers, or single hyphens; "
            "do not start or end with a hyphen."
        )


def _validate_github_repo(value: str) -> None:
    if not GITHUB_REPO_RE.match(value) or value.lower().endswith(".git"):
        raise ValueError(
            "Invalid GitHub repo: use 1-100 letters, numbers, dots, underscores, "
            "or hyphens, without a .git suffix."
        )
