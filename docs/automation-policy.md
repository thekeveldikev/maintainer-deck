# Automation Policy

Maintainer Deck uses automation only for reviewable safety checks.

## Allowed Automation

- Run tests.
- Run local repository readiness scans.
- Run evidence-map checks for cautious public claims.
- Run public claim hygiene checks.
- Run publish-readiness checks.
- Run redacted secret hygiene checks.
- Generate local reports for human review.

## Not Allowed By Default

Automation must not:

- Commit changes.
- Push branches or tags.
- Publish packages or releases.
- Open, close, or edit issues and pull requests automatically.
- Require API keys, GitHub tokens, cloud accounts, or paid services for core
  checks.
- Store credentials in repository files, logs, examples, screenshots, or
  generated reports.

## GitHub Actions Defaults

GitHub Actions workflows should:

- Use read-only repository permissions unless a maintainer documents why more
  access is needed.
- Avoid persisted checkout credentials when no push is required.
- Have reasonable timeouts.
- Avoid third-party actions unless their purpose, maintenance status, and
  permissions are reviewed.

## Before Adding New Automation

Before adding or changing automation, confirm:

- The workflow can be explained to a non-technical maintainer.
- The workflow does not create public changes without human review.
- The workflow does not expose secrets in logs.
- The workflow does not make the project dependent on paid services for basic
  checks.
- `docs/threat-model.md`, `docs/dependency-policy.md`, and release notes are
  updated if the automation changes risk or publication behavior.
