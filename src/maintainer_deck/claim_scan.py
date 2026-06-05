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

TEXT_SUFFIXES = {
    ".md",
    ".rst",
    ".txt",
    ".toml",
    ".yml",
    ".yaml",
}

SECTION_GUARD_HINTS = (
    "avoid:",
    "avoid these",
    "bad wording",
    "common mistakes",
    "do not say",
    "examples to avoid",
    "avoid inflated language",
    "inflated claims",
    "public wording to avoid",
    "unsafe wording",
    "weak or misleading",
)

LINE_GUARD_HINTS = (
    "claim guard",
    "claim hygiene",
    "common mistakes",
    "avoid overstating",
    "confirm no public text claims",
    "do not call",
    "do not claim",
    "do not say",
    "don't call",
    "don't claim",
    "don't say",
    "flag risky",
    "public claim pattern",
    "public wording to avoid",
    "risky inflated",
    "risky public claim",
    "safe language",
    "unsupported adoption",
    "unsupported claim",
    "unsupported claims",
    "you feel tempted to claim",
)

NEGATION_PREFIXES = (
    "cannot claim",
    "can't claim",
    "does not claim",
    "do not claim",
    "don't claim",
    "not ",
    "not a ",
    "not an ",
    "not as ",
    "never claim",
    "without claiming",
    "without implying",
)

CLAIM_PATTERNS = [
    (
        "Ecosystem criticality claim",
        re.compile(
            r"\b(critical infrastructure|critical to (?:the )?(?:software )?ecosystem|ecosystem critical|systemically important)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "Certification claim",
        re.compile(
            r"\b(certified|certification|officially approved)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "Security audit claim",
        re.compile(
            r"\b(security audited|audited by|professional security audit|comprehensive security audit|fully audited)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "Security guarantee claim",
        re.compile(
            r"\b(fully secure|guaranteed secure|security guarantee|security guarantees|100% secure|no vulnerabilities)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "Adoption claim",
        re.compile(
            r"\b(used by many|used by thousands|trusted by|widely adopted|industry standard|battle-tested)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "Metric claim",
        re.compile(
            r"\b\d[\d,._]*(?:\+)?\s+(?:stars|downloads|users|maintainers|repositories|repos)\b",
            re.IGNORECASE,
        ),
    ),
]


@dataclass(frozen=True)
class ClaimFinding:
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


def scan_for_claims(root: Path) -> List[ClaimFinding]:
    root = root.resolve()
    findings: List[ClaimFinding] = []
    for path in _iter_candidate_files(root):
        rel_path = _relative(path, root)
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for index, line in enumerate(lines):
            findings.extend(_scan_line(rel_path, index + 1, line, lines, index))
    return findings


def _scan_line(
    path: str, line_number: int, line: str, lines: List[str], index: int
) -> List[ClaimFinding]:
    findings: List[ClaimFinding] = []
    for kind, pattern in CLAIM_PATTERNS:
        for match in pattern.finditer(line):
            if _is_guarded_match(line, lines, index, match):
                continue
            findings.append(
                ClaimFinding(
                    path=path,
                    line=line_number,
                    kind=kind,
                    excerpt=_trim(line),
                )
            )
    return findings


def _iter_candidate_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        if _looks_textual(root):
            yield root
        return

    for path in root.rglob("*"):
        if path.is_dir():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not _looks_textual(path):
            continue
        try:
            if path.stat().st_size > 1_000_000:
                continue
        except OSError:
            continue
        yield path


def _looks_textual(path: Path) -> bool:
    return path.name in {"README", "LICENSE", "NOTICE"} or path.suffix.lower() in TEXT_SUFFIXES


def _is_guarded_match(line: str, lines: List[str], index: int, match: re.Match[str]) -> bool:
    lowered = line.lower()
    if any(hint in lowered for hint in LINE_GUARD_HINTS):
        return True
    prefix = _same_sentence_prefix(lowered, match.start())
    if any(hint in prefix for hint in NEGATION_PREFIXES):
        return True
    if _is_continuation_of_guarded_sentence(lines, index):
        return True
    return _is_guarded_example_section(lines, index)


def _same_sentence_prefix(line: str, match_start: int) -> str:
    prefix = line[max(0, match_start - 140) : match_start]
    parts = re.split(r"[.;!?]\s*", prefix)
    return parts[-1] if parts else prefix


def _is_continuation_of_guarded_sentence(lines: List[str], index: int) -> bool:
    previous = []
    for candidate in reversed(lines[max(0, index - 4) : index]):
        stripped = candidate.strip().lower()
        if not stripped or stripped.startswith("```"):
            break
        previous.append(stripped)
        if stripped.endswith((".", "!", "?", ":")):
            break
    if not previous:
        return False
    nearest_previous = previous[0]
    if nearest_previous.endswith((".", "!", "?")):
        return False
    context = " ".join(reversed(previous))
    continuation_hints = LINE_GUARD_HINTS + (
        "does not prove",
        "is not",
        "not a",
        "not an",
        "should avoid claiming",
        "unsupported",
        "without implying",
    )
    return any(hint in context for hint in continuation_hints)


def _is_guarded_example_section(lines: List[str], index: int) -> bool:
    line = lines[index].strip().lower()
    nearest_previous = _nearest_previous_non_empty(lines, index)
    if nearest_previous and any(hint in nearest_previous for hint in SECTION_GUARD_HINTS):
        return True

    guard_context = _has_recent_section_guard(lines, index)
    if not guard_context:
        return False

    if _is_inside_fenced_block(lines, index):
        return True
    return bool(re.match(r"^([-*]|\d+\.|>)\s+", line))


def _has_recent_section_guard(lines: List[str], index: int) -> bool:
    recent = []
    for candidate in reversed(lines[max(0, index - 12) : index]):
        stripped = candidate.strip().lower()
        if not stripped or stripped.startswith("```"):
            continue
        recent.append(stripped)
        if len(recent) >= 8:
            break
    return any(any(hint in line for hint in SECTION_GUARD_HINTS) for line in recent)


def _nearest_previous_non_empty(lines: List[str], index: int) -> str:
    for candidate in reversed(lines[max(0, index - 6) : index]):
        stripped = candidate.strip().lower()
        if stripped and not stripped.startswith("```"):
            return stripped
    return ""


def _is_inside_fenced_block(lines: List[str], index: int) -> bool:
    fence_count = 0
    for candidate in lines[:index]:
        if candidate.strip().startswith("```"):
            fence_count += 1
    return fence_count % 2 == 1


def _relative(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(path)


def _trim(value: str, limit: int = 160) -> str:
    value = value.strip()
    if len(value) <= limit:
        return value
    return value[: limit - 3] + "..."
