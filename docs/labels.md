# Label Taxonomy

Use labels to make issue triage and pull request review easier to scan. Labels
should describe the work, not judge the person who opened the issue.

This project does not create labels automatically. Maintainers can add these
labels manually in GitHub after the repository is public.

## Core Labels

| Label | Use When |
| --- | --- |
| `bug` | A reproducible problem or broken expected behavior. |
| `documentation` | README, guide, example, setup, wording, or onboarding work. |
| `enhancement` | A practical improvement to an existing workflow. |
| `maintainer-workflow` | A checklist, template, report, or process improvement for maintainers. |
| `good first issue` | A small, safe, clearly scoped task for a new contributor. |
| `needs info` | The issue needs more context before maintainers can act. |
| `security` | Security policy, intake, threat-model, or safety-workflow work that does not expose vulnerability details publicly. |
| `design` | A proposal that needs review before implementation. |
| `accessibility` | Accessibility, readability, or assistive-technology improvements. |
| `community` | Feedback, outreach, governance, or contributor experience. |
| `feedback` | Concrete maintainer feedback after someone tries the project or reviews a workflow. |
| `checks` | Scanner, scoring, preflight, or validation behavior. |
| `reporting` | Markdown, JSON, HTML, terminal, or report-output improvements. |

## Safety Rules

- Do not use labels to publish vulnerability details.
- Do not mark an issue `good first issue` if it involves secrets, credentials,
  GitHub Actions permissions, dependency risk, or unclear scope.
- Use `needs info` when maintainers need reproduction details, expected
  behavior, affected version, or project context.
- Use `security` for safe workflow discussion; move sensitive details to the
  process described in `SECURITY.md`.

## Suggested First Labels To Create

For a new public repository, start with:

- `bug`
- `documentation`
- `enhancement`
- `maintainer-workflow`
- `good first issue`
- `needs info`
- `security`
- `feedback`

Add the rest when the project has enough activity to need them.
