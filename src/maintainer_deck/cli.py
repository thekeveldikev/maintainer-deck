from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import List, Optional

from .report import (
    render_brief,
    render_doctor,
    render_html,
    render_json,
    render_markdown,
)
from .scanner import scan_repository
from .claim_scan import scan_for_claims
from .evidence import (
    build_evidence_map,
    has_evidence_gaps,
    render_evidence_json,
    render_evidence_markdown,
)
from .secret_scan import scan_for_secrets
from .templates import initialize_project
from .metadata import configure_repository_metadata


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "scan":
            return _scan(args)
        if args.command == "doctor":
            return _doctor(args)
        if args.command == "brief":
            return _brief(args)
        if args.command == "evidence":
            return _evidence(args)
        if args.command == "publish-check":
            return _publish_check(args)
        if args.command == "init":
            return _init(args)
        if args.command == "metadata":
            return _metadata(args)
        if args.command == "claims":
            return _claims(args)
        if args.command == "secrets":
            return _secrets(args)
    except (FileNotFoundError, NotADirectoryError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    parser.print_help()
    return 1


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="maintainer-deck",
        description="Local-first OSS maintainer evidence and claim-safety kit.",
    )
    subparsers = parser.add_subparsers(dest="command")

    scan = subparsers.add_parser("scan", help="Scan a repository for maintainer readiness.")
    scan.add_argument("path", nargs="?", default=".", help="Repository path to scan.")
    scan.add_argument(
        "--format",
        choices=["markdown", "json", "html"],
        default="markdown",
        help="Report output format.",
    )
    scan.add_argument("--output", help="Write the report to a file instead of stdout.")

    doctor = subparsers.add_parser(
        "doctor", help="Explain the next maintainer-readiness steps in plain language."
    )
    doctor.add_argument("path", nargs="?", default=".", help="Repository path to inspect.")

    brief = subparsers.add_parser(
        "brief",
        help="Create an evidence-based maintainer brief with claim guards.",
    )
    brief.add_argument("path", nargs="?", default=".", help="Repository path to inspect.")

    evidence = subparsers.add_parser(
        "evidence",
        help="Map cautious public claims to repository evidence.",
    )
    evidence.add_argument("path", nargs="?", default=".", help="Repository path to inspect.")
    evidence.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Evidence map output format.",
    )
    evidence.add_argument(
        "--fail-on-gaps",
        action="store_true",
        help="Return exit code 1 if any evidence item needs review.",
    )

    publish_check = subparsers.add_parser(
        "publish-check",
        help="Fail unless a repository is ready for public release.",
    )
    publish_check.add_argument(
        "path", nargs="?", default=".", help="Repository path to verify."
    )

    init = subparsers.add_parser("init", help="Create safe starter maintenance files.")
    init.add_argument("path", nargs="?", default=".", help="Repository path to initialize.")
    init.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing starter files. Use with care.",
    )
    init.add_argument(
        "--dry-run",
        action="store_true",
        help="Show which files would be created or overwritten without writing them.",
    )
    init.add_argument(
        "--profile",
        choices=["lean", "full"],
        default="lean",
        help="Starter set to create. Lean is the default; full adds optional policy docs.",
    )

    metadata = subparsers.add_parser(
        "metadata",
        help="Preview or apply public GitHub repository metadata placeholders.",
    )
    metadata.add_argument("path", nargs="?", default=".", help="Repository path to update.")
    metadata.add_argument("--owner", required=True, help="Public GitHub username or org.")
    metadata.add_argument("--repo", default="maintainer-deck", help="Public repository name.")
    metadata.add_argument(
        "--apply",
        action="store_true",
        help="Write metadata updates. Without this flag, only preview changes.",
    )

    claims = subparsers.add_parser(
        "claims",
        help="Run only the public claim hygiene scan.",
    )
    claims.add_argument("path", nargs="?", default=".", help="Repository path to scan.")
    claims.add_argument(
        "--fail-on-findings",
        action="store_true",
        help="Return exit code 1 if risky public claim patterns are found.",
    )

    secrets = subparsers.add_parser("secrets", help="Run only the secret hygiene scan.")
    secrets.add_argument("path", nargs="?", default=".", help="Repository path to scan.")
    secrets.add_argument(
        "--fail-on-findings",
        action="store_true",
        help="Return exit code 1 if possible secrets are found.",
    )

    return parser


def _scan(args: argparse.Namespace) -> int:
    audit = scan_repository(Path(args.path))
    output = {
        "html": render_html,
        "json": render_json,
        "markdown": render_markdown,
    }[args.format](audit)
    _write_output(output, args.output)
    return 0


def _doctor(args: argparse.Namespace) -> int:
    audit = scan_repository(Path(args.path))
    print(render_doctor(audit), end="")
    return 1 if audit.secret_findings or audit.claim_findings else 0


def _brief(args: argparse.Namespace) -> int:
    audit = scan_repository(Path(args.path))
    print(render_brief(audit), end="")
    return 1 if audit.secret_findings or audit.claim_findings else 0


def _evidence(args: argparse.Namespace) -> int:
    audit = scan_repository(Path(args.path))
    items = build_evidence_map(audit)
    output = {
        "json": render_evidence_json,
        "markdown": render_evidence_markdown,
    }[args.format](items)
    print(output, end="")
    return 1 if args.fail_on_gaps and has_evidence_gaps(items) else 0


def _publish_check(args: argparse.Namespace) -> int:
    audit = scan_repository(Path(args.path))
    problems = [check for check in audit.checks if check.status != "pass"]
    if audit.secret_findings:
        print("Publish check failed: possible secrets were found.")
        print("Run `maintainer-deck secrets .` and review the redacted findings.")
        return 1
    if problems:
        print("Publish check failed: repository is not ready for public release.")
        for check in problems:
            print(f"- {check.status.upper()} {check.name}: {check.recommendation}")
        return 1
    print("Publish check passed: no warnings, failures, or possible secrets found.")
    return 0


def _init(args: argparse.Namespace) -> int:
    results = initialize_project(
        Path(args.path),
        force=args.force,
        dry_run=args.dry_run,
        profile=args.profile,
    )
    for result in results:
        print(f"{result.status}: {result.path}")
    return 0


def _metadata(args: argparse.Namespace) -> int:
    results = configure_repository_metadata(
        Path(args.path), owner=args.owner, repo=args.repo, apply=args.apply
    )
    mode = "Applied" if args.apply else "Preview"
    print(f"{mode} repository metadata for https://github.com/{args.owner}/{args.repo}")
    for result in results:
        print(f"{result.status}: {result.path}")
    if not args.apply:
        print("No files were changed. Re-run with --apply to write these updates.")
    return 0


def _claims(args: argparse.Namespace) -> int:
    findings = scan_for_claims(Path(args.path))
    if not findings:
        print("No risky inflated public claim patterns were found.")
        return 0
    print(f"{len(findings)} risky public claim pattern(s) detected:")
    for finding in findings:
        print(f"- {finding.path}:{finding.line} {finding.kind}: {finding.excerpt}")
    print("Replace unsupported claims with evidence-based wording before publishing.")
    return 1 if args.fail_on_findings else 0


def _secrets(args: argparse.Namespace) -> int:
    findings = scan_for_secrets(Path(args.path))
    if not findings:
        print("No obvious secret-like values were found.")
        return 0
    print(f"{len(findings)} possible secret finding(s) detected:")
    for finding in findings:
        print(f"- {finding.path}:{finding.line} {finding.kind}: {finding.excerpt}")
    return 1 if args.fail_on_findings else 0


def _write_output(output: str, path: Optional[str]) -> None:
    if not path:
        print(output, end="")
        return
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(output, encoding="utf-8")
