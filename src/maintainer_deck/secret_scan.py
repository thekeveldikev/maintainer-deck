from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
from typing import Iterable, List


SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "env",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    "dist",
    "build",
}

SKIP_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".pdf",
    ".zip",
    ".tar",
    ".gz",
    ".7z",
    ".exe",
    ".dll",
    ".so",
    ".dylib",
    ".pyc",
}

PLACEHOLDER_HINTS = (
    "placeholder",
    "replace",
    "example",
    "sample",
    "dummy",
    "your_",
    "your-",
    "changeme",
    "change_me",
    "not-a-real",
    "not_a_real",
)


@dataclass(frozen=True)
class SecretFinding:
    path: str
    line: int
    kind: str
    excerpt: str

    def to_dict(self) -> dict:
        return {
            "path": self.path,
            "line": self.line,
            "kind": self.kind,
            "excerpt": self.excerpt,
        }


SECRET_PATTERNS = [
    (
        "OpenAI API key",
        re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b"),
    ),
    (
        "GitHub token",
        re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}\b"),
    ),
    (
        "AWS access key",
        re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    ),
    (
        "Slack token",
        re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    ),
    (
        "Private key header",
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    ),
    (
        "Credential assignment",
        re.compile(
            r"(?i)\b(api[_-]?key|secret|token|password)\b\s*[:=]\s*[\"']?([A-Za-z0-9_./+=:-]{12,})"
        ),
    ),
]


def scan_for_secrets(root: Path) -> List[SecretFinding]:
    root = root.resolve()
    findings: List[SecretFinding] = []
    for path in _iter_candidate_files(root):
        rel_path = _relative(path, root)
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if "\x00" in text:
            continue
        for line_number, line in enumerate(text.splitlines(), start=1):
            findings.extend(_scan_line(rel_path, line_number, line))
    return findings


def _scan_line(path: str, line_number: int, line: str) -> List[SecretFinding]:
    findings: List[SecretFinding] = []
    for kind, pattern in SECRET_PATTERNS:
        for match in pattern.finditer(line):
            matched_text = match.group(0)
            if _looks_like_placeholder(matched_text, line):
                continue
            redacted_line = line.replace(matched_text, _redact(matched_text))
            findings.append(
                SecretFinding(
                    path=path,
                    line=line_number,
                    kind=kind,
                    excerpt=_trim(redacted_line),
                )
            )
    return findings


def _iter_candidate_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        yield root
        return
    for path in root.rglob("*"):
        if path.is_dir():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        try:
            if path.stat().st_size > 1_000_000:
                continue
        except OSError:
            continue
        yield path


def _relative(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(path)


def _looks_like_placeholder(value: str, full_line: str) -> bool:
    lowered = f"{value} {full_line}".lower()
    return any(hint in lowered for hint in PLACEHOLDER_HINTS)


def _redact(value: str) -> str:
    if len(value) <= 8:
        return "[REDACTED]"
    return f"{value[:4]}...[REDACTED]...{value[-4:]}"


def _trim(value: str, limit: int = 160) -> str:
    value = value.strip()
    if len(value) <= limit:
        return value
    return value[: limit - 3] + "..."
