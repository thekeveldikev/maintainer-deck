# Contributing

Thank you for considering a contribution to Maintainer Deck.

This project is intentionally beginner-friendly and maintainer-friendly. Small
improvements are welcome: clearer wording, better checks, safer defaults, test
coverage, examples, and documentation fixes.

## Ground Rules

- Keep changes focused.
- Do not add network calls without opening an issue first.
- Do not require API keys for core features.
- Do not commit secrets, tokens, private paths, or personal data.
- Add or update tests for behavior changes.
- Prefer clear code over clever code.

## Local Setup

```powershell
python -m pip install -e .
python -m unittest discover -s tests
```

## Before Opening A Pull Request

Run:

```powershell
python scripts/preflight.py
```

Then check:

- The change has a clear reason.
- Documentation is updated if behavior changed.
- No generated reports are committed unless they are examples.
- No `.env` file or secret-like value is included.

## Good First Contributions

See [docs/good-first-issues.md](docs/good-first-issues.md).
