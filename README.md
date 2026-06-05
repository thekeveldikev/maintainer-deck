# Maintainer Deck

Maintainer Deck is a local-first evidence and claim-safety kit for open source
maintainers. It helps maintainers answer a practical question before publishing,
asking for contributors, or applying for support: what can this repository prove
today, what is still missing, and what would be unsafe to claim?

It includes a readiness scanner, but the scanner is not the point by itself. The
more important job is turning local evidence into safer maintainer decisions:
security reporting, contributor intake, release preparation, secret hygiene, and
public wording that does not inflate adoption, audits, or ecosystem importance.

The project is intentionally simple. It does not require a GitHub token, an API
key, a cloud account, or a background service. You can run it against a local
folder and keep all repository contents on your own machine.

## Why It Exists

Maintainers carry recurring responsibilities that are easy to underestimate:
triaging issues, preparing releases, welcoming contributors, documenting
security expectations, and reviewing changes safely. Many projects do not fail
because the code is bad. They slow down because the maintenance workflow is
unclear.

Maintainer Deck turns those hidden expectations into a clear report, an
evidence brief, and a small starter set that maintainers can expand only when
the project actually needs more process.

## Who It Helps

Maintainer Deck is for maintainers who want a safer, clearer repository before
they ask for contributors, publish a release, or connect automation. It is also
for documentation leads, product-minded project owners, and contributors who
want to improve an open source project's maintenance workflow without needing
write access or secret credentials.

## What It Does

- Reads a local repository and reports maintainer-readiness gaps.
- Checks a few core files for practical content, not only existence.
- Scans public-facing text for unsupported adoption, audit, certification,
  criticality, or metric claims.
- Maps cautious public claims to the files and checks that currently support
  them.
- Runs a lightweight secret-hygiene scan with redacted output.
- Creates a lean starter set for security, contribution, release, and issue
  intake basics without overwriting existing files by default.

## What It Does Not Prove

Maintainer Deck does not prove that a project is adopted, important, secure,
audited, production-ready, or critical infrastructure. Its checklist result is
only a local review aid. Human review and public evidence still matter.

## Install From Source

```powershell
git clone https://github.com/thekeveldikev/maintainer-deck.git
cd maintainer-deck
python -m pip install -e .
```

For local development without installing:

```powershell
python -m maintainer_deck scan .
```

## Usage

Scan the current repository:

```powershell
maintainer-deck scan .
```

Get a plain-language next-step summary:

```powershell
maintainer-deck doctor .
```

Create an evidence-based maintainer brief before public communication:

```powershell
maintainer-deck brief .
```

Map cautious public claims to the files or checks that currently support them:

```powershell
maintainer-deck evidence .
```

Run a strict check before making the repository public:

```powershell
maintainer-deck publish-check .
```

Run only the public claim hygiene scan:

```powershell
maintainer-deck claims . --fail-on-findings
```

Preview GitHub metadata placeholder updates:

```powershell
maintainer-deck metadata . --owner thekeveldikev --repo maintainer-deck
```

Apply those updates only after review:

```powershell
maintainer-deck metadata . --owner thekeveldikev --repo maintainer-deck --apply
```

The `--owner` value should be your public GitHub username or organization. The
`--repo` value should be the public repository name.

Write a Markdown report:

```powershell
maintainer-deck scan . --output maintainer-report.md
```

Write JSON for automation:

```powershell
maintainer-deck scan . --format json --output maintainer-report.json
```

Write HTML for browser review:

```powershell
maintainer-deck scan . --format html --output maintainer-report.html
```

Create a lean starter set in another repository:

```powershell
maintainer-deck init C:\path\to\your\repo
```

Create the larger optional policy/doc set only when the project needs it:

```powershell
maintainer-deck init C:\path\to\your\repo --profile full
```

Preview starter files without writing anything:

```powershell
maintainer-deck init C:\path\to\your\repo --dry-run
```

Run only the secret hygiene scan:

```powershell
maintainer-deck secrets .
```

Run the local preflight before a commit or release:

```powershell
python scripts/preflight.py
```

Configure a publish-safe Git author identity for this repository only:

```powershell
python scripts/configure_git_identity.py --name "YOUR-PUBLIC-NAME" --email "YOUR-NOREPLY-EMAIL@users.noreply.github.com"
```

Add `--apply` only after reviewing the name and email.

Before a public release, also run:

```powershell
maintainer-deck claims . --fail-on-findings
maintainer-deck publish-check .
```

## Safety Model

Maintainer Deck is designed for cautious maintainers.

- No network requests.
- No telemetry.
- No API keys needed.
- No GitHub token needed.
- No automatic commits.
- No automatic pushes.
- No overwrites during `init` unless `--force` is explicitly used.
- `init` uses a lean starter set by default to avoid dumping unnecessary
  process documents into small projects.
- Risky public claim findings are reported before publication.
- Secret findings are redacted before they are printed.
- The preflight script prints `git status` for human review; it does not commit
  or push anything.

This tool is not a replacement for professional security review. It is a
practical first pass that helps maintainers catch obvious gaps before they
publish, release, or invite contributors.

Privacy and threat-model notes are documented in [PRIVACY.md](PRIVACY.md) and
[docs/threat-model.md](docs/threat-model.md). Security intake guidance is in
[docs/checklists/security-intake.md](docs/checklists/security-intake.md).

## Maintainer Philosophy

Maintainer Deck does not try to replace maintainers. It gives maintainers a
repeatable checklist, a readable report, and safe starter files so human review
gets easier. Project governance is documented in [GOVERNANCE.md](GOVERNANCE.md),
and public maintainer responsibilities are documented in
[MAINTAINERS.md](MAINTAINERS.md).

Maintainer Deck also does not try to replace mature ecosystem standards,
platform security features, or professional audits. Its niche is a local-first,
token-free, plain-language evidence pass for maintainers who need to make the
basics reviewable before adding heavier automation.

## Example Report

```text
Maintainer Deck Report
Repository: example-project
Checklist result: 14 passed, 3 needs attention, 2 missing or failing

Top actions:
- Add SECURITY.md so people know how to report vulnerabilities.
- Add a pull request template to make reviews easier.
- Add a release checklist before publishing v0.1.0.
```

See [docs/examples/report.md](docs/examples/report.md) for a fuller example and
[docs/examples/terminal-transcript.md](docs/examples/terminal-transcript.md)
for sample command output. Use cases are listed in
[docs/use-cases.md](docs/use-cases.md), and scoring is explained in
[docs/scoring.md](docs/scoring.md). Evidence-based public-claim guidance is in
[docs/evidence-brief.md](docs/evidence-brief.md).

## Roadmap

The first public version focuses on local repository readiness. Planned work
includes better language detection, optional GitHub metadata import, richer
release guidance, and more maintainer-specific report recommendations.

See [ROADMAP.md](ROADMAP.md).

## Contributing

This project welcomes documentation improvements, new checks, better examples,
and small focused bug fixes. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

Non-technical maintainers can start with
[docs/non-technical-maintainer-guide.md](docs/non-technical-maintainer-guide.md).
Common use cases are in [docs/use-cases.md](docs/use-cases.md), scoring limits
are in [docs/scoring.md](docs/scoring.md), and evidence-brief guidance is in
[docs/evidence-brief.md](docs/evidence-brief.md). AI-assisted maintenance rules
are in [AGENTS.md](AGENTS.md).

## License

MIT. See [LICENSE](LICENSE).
