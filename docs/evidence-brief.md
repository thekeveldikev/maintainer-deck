# Evidence Brief

The `brief` and `evidence` commands turn a local readiness scan into
maintainer-facing decision notes.

It is designed for maintainers who need to answer three questions before they
publish, ask for contributors, submit an application, or request outside review:

- What can this repository currently prove?
- What would be unsafe or inflated to claim?
- Which next steps belong to the maintainer, and which need technical review?

## Run It

```powershell
maintainer-deck brief .
maintainer-deck evidence .
maintainer-deck claims . --fail-on-findings
```

The output is plain Markdown-style text. It does not need an API key, GitHub
token, network access, telemetry, or a cloud account.

## What It Adds

The normal `scan` command shows checks and recommendations. Treat the checklist
result as a review compass, not as a proof of project quality, adoption,
security, or importance. The JSON output keeps a numeric score for automation,
but public human-facing reports should lead with concrete check outcomes.

The `brief` command adds a claim guard:

- Evidence you can mention.
- Claims you should not make without public proof.
- A non-technical maintainer lane.
- A technical reviewer lane.
- Next human actions.

The `evidence` command is stricter: it maps cautious public claims to the
files, checks, and limits that currently support them. If the supporting checks
are missing or thin, the item is marked `needs-review`.

The `claims` command scans public-facing text for risky inflated wording, such
as unsupported adoption, certification, audit, criticality, or metric claims.
It is intentionally conservative and should be reviewed by a human.

Maintainer Deck also checks a few core documents for practical content cues. A
file that only exists as a title should not create false confidence.

## Why This Matters

Many repository-health tools focus on scores. Scores are useful, but they can
also tempt maintainers to overstate what a project proves.

Maintainer Deck should help maintainers stay honest. A clean checklist result
does not prove adoption, importance, security, or ecosystem criticality. It only
shows which local checks passed at the time of the scan.

## Safe Language

Good wording:

- "The repository has local maintainer-readiness checks."
- "The project documents security intake, release, and review workflows."
- "The core tool is local-first and does not require tokens."
- "The project is early and seeking maintainer feedback."

Avoid:

- "Certified"
- "Audited"
- "Critical infrastructure"
- "Used by many maintainers"
- "Fully secure"
- "Industry standard"

## Limits

The brief is not an independent audit. It cannot verify stars, downloads,
adoption, funding, security posture, contributor trust, or production use.

Use it as a review aid before public communication, not as permission to skip
human judgment.
