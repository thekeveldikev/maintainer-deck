# Checklist Result

Maintainer Deck's human-facing reports lead with check counts:

```text
Checklist result: 14 passed, 3 needs attention, 2 missing or failing
```

This is intentionally plain. It avoids making the report look like a security
grade, adoption score, quality rating, or ecosystem-importance metric.

## Status Meanings

- `PASS`: The expected file or behavior was found.
- `WARN`: Something needs attention, but the repository may still be usable for
  local work.
- `FAIL`: A readiness or safety item is missing or unsafe.

## Machine-Readable Score

The JSON output still includes a weighted `score` field for automation and
sorting. A passing check receives full weight. A warning receives half weight. A
failing check receives no weight.

The machine-readable score is:

```text
earned weighted points / total weighted points * 100
```

## Why Some Checks Have More Weight In JSON

Higher weights are used for items that strongly affect public maintenance
readiness:

- README and license.
- Security policy.
- `.env` handling.
- Secret hygiene scan.
- Tests.

Lower weights are used for supporting governance and workflow documents. They
still matter, but they should not outweigh core safety basics.

## Why Content Checks Matter

Some checks look beyond file existence. For example, a `SECURITY.md` that only
contains a title should not count as actionable security guidance. Maintainer
Deck checks a few core documents for practical cues, while still treating human
review as the final authority.

## Why Publication Warnings Matter

Repository metadata placeholders are warnings during local preparation because a
maintainer may not know the final public GitHub username yet. They become
release blockers through:

```powershell
maintainer-deck publish-check .
```

That command fails when any warning, failure, or possible secret remains.

Public claim hygiene findings are also publication warnings. They do not prove
bad intent; they are review prompts for wording that could imply unsupported
adoption, certification, security review, ecosystem criticality, or metrics.

## Limits

A clean checklist result or high JSON score does not prove:

- The code is secure.
- Dependencies are safe.
- Releases are correct.
- Maintainers have reviewed every risk.
- The project is important to the software ecosystem.
- The project has users, stars, downloads, or outside adoption.

Use the checklist result as a review compass, then apply human judgment.
