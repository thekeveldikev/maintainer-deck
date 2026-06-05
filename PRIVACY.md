# Privacy

Maintainer Deck is designed to be local-first.

## Default Behavior

By default, Maintainer Deck:

- Does not make network requests.
- Does not send repository contents to a server.
- Does not use telemetry.
- Does not require an API key.
- Does not require a GitHub token.
- Does not upload scan results.
- Does not commit, push, publish, or open pull requests.

All core commands inspect files on your local machine and print or write reports
only where you ask them to.

## Local Reports

Reports use the repository folder name by default instead of the full local
filesystem path. Reports can still include file names, check results, and
redacted secret findings. Treat generated reports as project artifacts and
review them before sharing publicly.

Generated local report names such as `maintainer-report.md`,
`maintainer-report.json`, and `maintainer-report.html` are ignored by this
repository's `.gitignore`.

## Secrets

Maintainer Deck tries to redact secret-like values before printing findings, but
it is still your responsibility to review output before sharing it.

Never publish:

- API keys.
- GitHub tokens.
- Passwords.
- `.env` files.
- Private keys.
- Private repository contents.
- Screenshots of account dashboards or credentials.

## Future Network Features

Any future feature that uses network access, model providers, GitHub APIs, or
cloud services should be optional, documented, and off by default. Local-only
mode should remain available.

See [docs/threat-model.md](docs/threat-model.md) for the current security model.
