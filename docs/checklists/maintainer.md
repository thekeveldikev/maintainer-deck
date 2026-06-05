# Maintainer Checklist

Use this checklist weekly or before inviting new contributors.

## Issue Triage

- Label new issues.
- Use [issue-triage.md](issue-triage.md) for the full triage checklist.
- Ask for missing reproduction details.
- Close duplicates with a polite link to the original issue.
- Mark small safe tasks as `good first issue`.
- Move unclear ideas into discussion before accepting implementation.

## Pull Requests

- Check that the PR describes the problem and solution.
- Use [pr-review.md](pr-review.md) for the full review checklist.
- Confirm tests or docs were updated.
- Review security-sensitive changes carefully.
- Avoid merging changes that introduce hidden services, credentials, or
  surprising network behavior.

## Documentation

- Keep the README current.
- Keep install instructions tested.
- Update examples when behavior changes.
- Make release and security expectations easy to find.

## Safety

- Never publish real API keys, tokens, passwords, or private files.
- Use [security-intake.md](security-intake.md) for security-sensitive reports.
- Keep `.env` ignored.
- Use `.env.example` only for placeholders.
- Review generated content before committing it.
