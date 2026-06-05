# Dependency Policy

Maintainer Deck keeps dependencies minimal on purpose. The current MVP has no
runtime dependencies.

This policy helps maintainers review future dependency changes without adding
hidden costs, token requirements, network behavior, or supply-chain risk by
accident.

## Current Principle

- Prefer the Python standard library for core behavior.
- Keep the CLI usable without API keys, GitHub tokens, network access, telemetry,
  or cloud services.
- Add a dependency only when it removes meaningful risk or complexity.
- Document why a dependency is needed before merging it.

## Before Adding A Dependency

Open or update an issue that explains:

- What maintainer problem the dependency solves.
- Why the standard library or a small local implementation is not enough.
- Whether the dependency adds network access, telemetry, native binaries,
  install complexity, license concerns, or security-sensitive behavior.
- Whether it affects GitHub Actions, packaging, or release steps.
- How the dependency will be tested.

## Review Checklist

Before approving a dependency change:

- Confirm the package name and source are expected.
- Review the license.
- Review the dependency's maintenance status.
- Check whether transitive dependencies are introduced.
- Confirm no API keys, tokens, or cloud accounts become required for core use.
- Confirm local-only mode still works.
- Update README, `pyproject.toml`, tests, release notes, and threat-model docs
  when needed.

## Not A Vulnerability Audit

Maintainer Deck does not currently perform dependency vulnerability analysis.
Maintainers should still use appropriate ecosystem-specific tools and human
review for dependency security.

## Stop Rules

Do not merge a dependency change if:

- The purpose is unclear.
- It introduces required network behavior for core commands.
- It requires long-lived credentials.
- It broadens GitHub Actions permissions without review.
- The maintainer cannot explain the install or release impact.
