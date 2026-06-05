# Issue Triage Checklist

Use this checklist when reviewing new issues or refreshing the issue queue.

## First Look

- The issue describes a clear problem, request, or maintainer workflow.
- The issue does not include API keys, tokens, passwords, private paths,
  screenshots of account dashboards, or private user data.
- Security-sensitive reports are redirected to `SECURITY.md` instead of being
  discussed publicly.
- The title is specific enough to understand during a weekly review.

## Clarify

Ask for missing context when needed:

- What happened?
- What did the reporter expect?
- What is the smallest reproduction or example?
- Which operating system, language, package manager, or project type is
  involved?
- Is this a bug, documentation gap, feature request, release concern, security
  concern, or maintainer workflow idea?

## Label

Use labels to make the queue easier to scan. See
[../labels.md](../labels.md) for the full label taxonomy.

- `bug` for reproducible problems.
- `documentation` for wording, examples, setup, or onboarding.
- `enhancement` for improvements.
- `security` for security-policy or safety-workflow topics, not public
  vulnerability details.
- `good first issue` only when the task is small, scoped, and safe for a new
  contributor.
- `needs info` when the issue cannot move forward yet.

## Decide

- Close duplicates with a polite link to the original issue.
- Convert broad ideas into smaller follow-up issues.
- Move uncertain product discussions to a design issue before implementation.
- Avoid accepting changes that would require secrets, cloud accounts, or network
  behavior without design and threat-model review.
- Keep beginner-friendly issues clear about the expected files, tests, and
  definition of done.

## Follow Up

- Thank the reporter.
- Ask one or two specific questions instead of a long interrogation.
- Link relevant docs when possible.
- Keep private or security-sensitive details out of public threads.
- Turn repeated pain points into roadmap items or documentation improvements.
