from __future__ import annotations

import json
from html import escape
from collections import defaultdict

from .scanner import Audit, Check


def render_json(audit: Audit) -> str:
    return json.dumps(audit.to_dict(), indent=2, sort_keys=True) + "\n"


def render_html(audit: Audit) -> str:
    top_actions = audit.top_actions()
    action_items = "\n".join(
        f"<li><strong>{escape(check.name)}</strong>: {escape(check.recommendation)}</li>"
        for check in top_actions
    )
    sections = []
    for category, checks in _checks_by_category(audit.checks).items():
        rows = []
        for check in checks:
            status = escape(_status_label(check))
            rows.append(
                "<tr>"
                f"<td class=\"status {escape(check.status)}\">{status}</td>"
                f"<td>{escape(check.name)}</td>"
                f"<td>{escape(check.message)}</td>"
                f"<td>{escape(check.recommendation)}</td>"
                "</tr>"
            )
        sections.append(
            f"<section><h2>{escape(category)}</h2>"
            "<table><thead><tr><th>Status</th><th>Check</th><th>Result</th>"
            "<th>Recommendation</th></tr></thead><tbody>"
            + "\n".join(rows)
            + "</tbody></table></section>"
        )

    secret_section = ""
    if audit.secret_findings:
        findings = "\n".join(
            "<li>"
            f"<code>{escape(finding.path)}:{finding.line}</code> "
            f"{escape(finding.kind)}: <code>{escape(finding.excerpt)}</code>"
            "</li>"
            for finding in audit.secret_findings
        )
        secret_section = (
            "<section><h2>Redacted Secret Findings</h2><ul>"
            + findings
            + "</ul></section>"
        )

    claim_section = ""
    if audit.claim_findings:
        findings = "\n".join(
            "<li>"
            f"<code>{escape(finding.path)}:{finding.line}</code> "
            f"{escape(finding.kind)}: <code>{escape(finding.excerpt)}</code>"
            "</li>"
            for finding in audit.claim_findings
        )
        claim_section = (
            "<section><h2>Risky Public Claim Findings</h2><ul>"
            + findings
            + "</ul></section>"
        )

    actions_section = ""
    if action_items:
        actions_section = f"<section><h2>Top Actions</h2><ol>{action_items}</ol></section>"

    return f"""<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
  <title>Maintainer Deck Report</title>
  <style>
    body {{ font-family: system-ui, sans-serif; line-height: 1.5; margin: 2rem; color: #17202a; }}
    main {{ max-width: 980px; margin: 0 auto; }}
    .signal {{ font-size: 1.35rem; font-weight: 700; }}
    .summary {{ display: flex; gap: 1rem; flex-wrap: wrap; }}
    .summary div {{ border: 1px solid #d8dee4; padding: .75rem 1rem; border-radius: .5rem; }}
    table {{ border-collapse: collapse; width: 100%; margin: 1rem 0 2rem; }}
    th, td {{ border: 1px solid #d8dee4; padding: .6rem; text-align: left; vertical-align: top; }}
    th {{ background: #f6f8fa; }}
    .status {{ font-weight: 700; width: 7rem; }}
    .pass {{ color: #116329; }}
    .warn {{ color: #9a6700; }}
    .fail {{ color: #a40e26; }}
    code {{ background: #f6f8fa; padding: .1rem .25rem; border-radius: .25rem; }}
  </style>
</head>
<body>
<main>
  <h1>Maintainer Deck Report</h1>
  <p>Repository: <code>{escape(audit.path)}</code></p>
  <p class=\"signal\">{escape(_checklist_result(audit))}</p>
  <section class=\"summary\" aria-label=\"Summary\">
    <div>Passed: {audit.summary['pass']}</div>
    <div>Needs attention: {audit.summary['warn']}</div>
    <div>Missing or failing: {audit.summary['fail']}</div>
  </section>
  {actions_section}
  {"".join(sections)}
  {secret_section}
  {claim_section}
  <section>
    <h2>Notes</h2>
    <p>Maintainer Deck is a practical readiness check, not a security guarantee.</p>
    <p>The checklist result does not prove adoption, criticality, audit status, or ecosystem importance.</p>
    <p>Review every recommendation before publishing changes.</p>
  </section>
</main>
</body>
</html>
"""


def render_doctor(audit: Audit) -> str:
    lines = [
        "Maintainer Deck Doctor",
        f"Repository: {audit.path}",
        _checklist_result(audit),
        "",
    ]
    if audit.secret_findings:
        lines.extend(
            [
                "Status: Stop and review possible secrets before committing or publishing.",
                "",
                "Why this matters:",
                "Secret-like values can expose accounts, services, or private data.",
                "",
                "Next steps:",
            ]
        )
        lines.extend(
            [
                "- Review the redacted findings from `maintainer-deck secrets .`.",
                "- Remove real secrets and rotate any credential that may have been exposed.",
                "- Keep `.env` out of Git and publish only placeholder `.env.example` values.",
            ]
        )
        return "\n".join(lines) + "\n"

    if audit.claim_findings:
        lines.extend(
            [
                "Status: Needs wording review before publishing, outreach, applications, or release announcements.",
                "",
                "Why this matters:",
                "Unsupported public claims can overstate adoption, security, audit status, or ecosystem importance.",
                "",
                "Next steps:",
                "- Run `maintainer-deck claims .` and review the cited lines.",
                "- Replace unsupported claims with evidence-based wording.",
                "- Re-run `maintainer-deck publish-check .` before public sharing.",
            ]
        )
        return "\n".join(lines) + "\n"

    top_actions = audit.top_actions(limit=5)
    if not top_actions:
        lines.extend(
            [
                "Status: No immediate maintainer-readiness gaps were found.",
                "",
                "Next steps:",
                "- Review `git status` before committing.",
                "- Run `maintainer-deck secrets . --fail-on-findings` before publishing.",
                "- Keep release notes, roadmap, and issue triage current.",
            ]
        )
        return "\n".join(lines) + "\n"

    lines.extend(
        [
            "Status: Some maintainer-readiness gaps need attention.",
            "",
            "Recommended next steps:",
        ]
    )
    for index, check in enumerate(top_actions, start=1):
        lines.append(
            f"{index}. {check.name} ({check.category}): {check.recommendation}"
        )
    lines.extend(
        [
            "",
            "After fixing these, run:",
            "maintainer-deck scan .",
            "maintainer-deck secrets . --fail-on-findings",
        ]
    )
    return "\n".join(lines) + "\n"


def render_brief(audit: Audit) -> str:
    problems = [check for check in audit.checks if check.status != "pass"]
    lines = [
        "Maintainer Deck Brief",
        f"Repository: {audit.path}",
        _checklist_result(audit),
        "",
        "## Publication Posture",
        "",
    ]
    if audit.secret_findings:
        lines.extend(
            [
                "Stop: possible secrets were found. Do not commit, push, publish,",
                "or share reports until the findings are reviewed.",
            ]
        )
    elif audit.claim_findings:
        lines.extend(
            [
                "Needs wording review: risky public claim patterns were found. Review wording before",
                "publishing, outreach, applications, or release announcements.",
            ]
        )
    elif problems:
        lines.append(
            "Needs review: readiness gaps remain. Fix or consciously accept them before publishing."
        )
    else:
        lines.append(
            "Ready for human review: no scanner warnings, failures, or possible secrets were found."
        )

    lines.extend(["", "## Evidence You Can Mention", ""])
    lines.extend(_brief_evidence(audit))

    lines.extend(
        [
            "",
            "## Claim Guard",
            "",
            "- Do not claim users, stars, downloads, adoption, or critical infrastructure unless public evidence exists.",
            "- Do not call this a certification, vulnerability scan, professional audit, or guarantee.",
            "- Do not publish private email addresses, local paths, credentials, `.env` values, or secret screenshots.",
        ]
    )
    if audit.secret_findings:
        lines.append(
            "- Do not continue public release work until possible secrets are removed and rotated if needed."
        )
    if audit.claim_findings:
        lines.append(
            "- Do not continue public outreach until risky public claim patterns are rewritten."
        )

    lines.extend(
        [
            "",
            "## Non-Technical Maintainer Lane",
            "",
            "- Review public wording for accurate, evidence-based claims.",
            "- Turn readiness gaps into issues, checklist items, or release blockers.",
            "- Keep roadmap, labels, contributor guidance, and feedback requests current.",
            "- Ask for technical review before dependency, automation, security, or release changes.",
            "",
            "## Technical Reviewer Lane",
            "",
            "- Review code changes, tests, packaging, and command output.",
            "- Inspect dependency, GitHub Actions, release, and metadata behavior.",
            "- Confirm secret handling and generated reports before public sharing.",
            "",
            "## Next Human Actions",
            "",
        ]
    )
    top_actions = audit.top_actions(limit=5)
    if audit.secret_findings:
        lines.extend(
            [
                "1. Run `maintainer-deck secrets .` and review redacted findings.",
                "2. Remove real secrets and rotate any credential that may have been exposed.",
                "3. Re-run `maintainer-deck publish-check .` after cleanup.",
            ]
        )
    elif audit.claim_findings:
        lines.extend(
            [
                "1. Run `maintainer-deck claims .` and review risky public claim patterns.",
                "2. Replace unsupported claims with evidence-based wording.",
                "3. Re-run `maintainer-deck publish-check .` before public sharing.",
            ]
        )
    elif top_actions:
        for index, check in enumerate(top_actions, start=1):
            lines.append(f"{index}. {check.name}: {check.recommendation}")
    else:
        lines.extend(
            [
                "1. Run `git status --short` and review every file before committing.",
                "2. Run `maintainer-deck publish-check .` before any public push.",
                "3. Ask for maintainer feedback using evidence-based, non-inflated wording.",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def render_markdown(audit: Audit) -> str:
    lines = [
        "# Maintainer Deck Report",
        "",
        f"Repository: `{audit.path}`",
        f"Checklist result: **{audit.summary['pass']} passed**, "
        f"{audit.summary['warn']} needs attention, "
        f"{audit.summary['fail']} missing or failing",
        "",
        "## Summary",
        "",
        f"- Passed: {audit.summary['pass']}",
        f"- Needs attention: {audit.summary['warn']}",
        f"- Missing or failing: {audit.summary['fail']}",
        "",
    ]
    top_actions = audit.top_actions()
    if top_actions:
        lines.extend(["## Top Actions", ""])
        for index, check in enumerate(top_actions, start=1):
            lines.append(f"{index}. **{check.name}**: {check.recommendation}")
        lines.append("")

    lines.extend(["## Checks", ""])
    for category, checks in _checks_by_category(audit.checks).items():
        lines.extend([f"### {category}", ""])
        for check in checks:
            lines.append(
                f"- **{_status_label(check)} {check.name}**: {check.message} "
                f"Recommendation: {check.recommendation}"
            )
        lines.append("")

    if audit.secret_findings:
        lines.extend(["## Redacted Secret Findings", ""])
        for finding in audit.secret_findings:
            lines.append(
                f"- `{finding.path}:{finding.line}` {finding.kind}: `{finding.excerpt}`"
            )
        lines.append("")

    if audit.claim_findings:
        lines.extend(["## Risky Public Claim Findings", ""])
        for finding in audit.claim_findings:
            lines.append(
                f"- `{finding.path}:{finding.line}` {finding.kind}: `{finding.excerpt}`"
            )
        lines.append("")

    lines.extend(
        [
            "## Notes",
            "",
            "Maintainer Deck is a practical readiness check, not a security guarantee.",
            "The checklist result does not prove adoption, criticality, audit status, or ecosystem importance.",
            "Review every recommendation before publishing changes.",
            "",
        ]
    )
    return "\n".join(lines)


def _checks_by_category(checks: list[Check]) -> dict[str, list[Check]]:
    grouped: dict[str, list[Check]] = defaultdict(list)
    for check in checks:
        grouped[check.category].append(check)
    return dict(grouped)


def _checklist_result(audit: Audit) -> str:
    return (
        f"Checklist result: {audit.summary['pass']} passed, "
        f"{audit.summary['warn']} needs attention, "
        f"{audit.summary['fail']} missing or failing"
    )


def _brief_evidence(audit: Audit) -> list[str]:
    checks_by_name = {check.name: check.status for check in audit.checks}
    evidence = []

    if not audit.secret_findings:
        evidence.append(
            "- The lightweight secret hygiene scan found no obvious secret-like values."
        )
    if _all_pass(
        checks_by_name,
        "Security policy",
        "Privacy statement",
        "Threat model",
        "Security intake checklist",
    ):
        evidence.append(
            "- Security reporting, privacy, threat-model, and security-intake guidance are present."
        )
    if _all_pass(checks_by_name, "Dependency policy", "Automation policy"):
        evidence.append(
            "- Dependency and automation policies are present for higher-risk changes."
        )
    if _all_pass(
        checks_by_name,
        "Contributing guide",
        "Issue templates",
        "Pull request template",
        "Label taxonomy",
    ):
        evidence.append(
            "- Contributor intake, issue templates, pull request context, and labels are documented."
        )
    if _all_pass(checks_by_name, "Changelog", "Release checklist"):
        evidence.append(
            "- Changelog and release checklist materials are present for release preparation."
        )
    if _all_pass(
        checks_by_name,
        "Ecosystem positioning",
        "Adversarial review notes",
        "Maintainer roles",
    ):
        evidence.append(
            "- Ecosystem positioning, skeptical review notes, and maintainer responsibilities are documented."
        )
    if _all_pass(checks_by_name, "Public claim hygiene"):
        evidence.append(
            "- No risky inflated public claim patterns were found in scanned public text."
        )
    if not evidence:
        evidence.append(
            "- A local scan ran, but more public evidence is needed before making strong claims."
        )
    return evidence


def _all_pass(checks_by_name: dict[str, str], *names: str) -> bool:
    return all(checks_by_name.get(name) == "pass" for name in names)


def _status_label(check: Check) -> str:
    labels = {
        "pass": "PASS",
        "warn": "WARN",
        "fail": "FAIL",
    }
    return labels.get(check.status, check.status.upper())
