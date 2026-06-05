# Community Outreach

Maintainer Deck should grow through useful feedback, not artificial activity.

This document gives maintainers a simple, ethical way to ask for feedback while
being honest about the project's early stage.

## Principles

- Be clear that the project is early.
- Ask for feedback, not praise.
- Do not trade stars.
- Do not imply adoption that does not exist.
- Do not ask people to share private repository contents.
- Do not pressure maintainers who are already overloaded.
- Credit useful feedback when contributors want public credit.

## Who To Ask

Good early feedback sources:

- Maintainers of small open source libraries.
- Documentation maintainers.
- Release managers.
- Security-minded contributors.
- Non-technical founders preparing public repositories.
- People who recently opened a first open source project.

Avoid cold-spamming large projects or maintainers in the middle of incidents,
security reports, or release crunch.

## Short Feedback Request

```text
I am building Maintainer Deck, an early local-first open source maintainer
evidence and claim-safety tool. It checks repository basics like SECURITY.md,
CONTRIBUTING.md, issue/PR templates, release checklists, privacy/threat-model
docs, tests, metadata placeholders, secret hygiene, and unsupported public
claims without requiring tokens or network access.

It is early, and I am not asking for a star. If you maintain an OSS repo, I
would value feedback on whether the report and evidence map point to practical
next steps or miss an important maintainer workflow.
```

## Where To Share

Appropriate places after the repository is public:

- Personal GitHub profile README.
- A short post on personal social media.
- Maintainer-focused communities that allow project feedback.
- Direct messages only when you already have a relevant relationship.
- Issues in Maintainer Deck itself for structured feedback.

For public feedback, point people to the `Maintainer feedback` issue template so
they can describe a concrete maintainer workflow without sharing private data.

## What To Measure

Useful signals:

- Specific feedback from maintainers.
- A maintainer running the tool on a real repository and naming one useful or
  confusing result.
- Issues opened with real workflow gaps.
- Feedback issues that identify a concrete workflow and one useful or confusing
  result.
- Pull requests improving docs or checks.
- Repeat use by a maintainer on more than one repository.
- Stars from people who found it useful.

Weak or misleading signals:

- Star swaps.
- Bot activity.
- Forks with no review or use.
- Inflated claims about "critical" status.
- Vague praise without workflow feedback.

## Feedback Triage

When feedback arrives:

- Thank the person.
- Ask clarifying questions when needed.
- Turn repeated pain points into issues.
- Label beginner-friendly documentation improvements.
- Keep security-sensitive details out of public issues.
- Update docs before adding automation.

## Early Feedback Target

Before presenting Maintainer Deck as more than an early project, aim for 5 to 10
specific maintainer feedback notes. Good notes describe a concrete repository
workflow, not just a compliment. Ask permission before quoting anyone publicly.

## Public Wording To Avoid

Avoid:

```text
Maintainer Deck is critical infrastructure.
```

Prefer:

```text
Maintainer Deck is an early local-first tool for improving open source
maintainer evidence and claim safety.
```

Avoid:

```text
Used by many maintainers.
```

Prefer:

```text
Seeking feedback from maintainers of small and medium open source projects.
```
