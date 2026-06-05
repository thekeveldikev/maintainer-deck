# Glossary For Non-Technical Maintainers

This glossary explains common maintenance words in plain language. It is not a
complete Git or programming reference. It is meant to help maintainers review
repository work with more confidence.

## API Key

A secret value that lets software use an online service. Treat it like a
password. Do not put real API keys in GitHub, README files, screenshots, issues,
tests, or prompts.

## Changelog

A file that records what changed between versions. It helps users and
maintainers understand releases without reading every code change.

## Commit

A saved snapshot of changes in Git. Before committing, review `git diff` and
make sure no secrets, `.env` files, private paths, or false claims are included.

## Contributor

Someone who improves the project. Contributions can include code, documentation,
tests, examples, issue reports, review comments, or design feedback.

## Core Maintainer

A trusted maintainer who helps run a project. Core maintainers may review pull
requests, triage issues, prepare releases, or make project decisions.

## `.env`

A local configuration file that often contains secrets such as API keys or
tokens. Do not commit `.env`. Use `.env.example` with placeholder values only.

## Fork

A personal copy of a repository on GitHub. Contributors often work in a fork
before proposing changes back to the original project.

## Git

A tool for tracking file changes. Git can show what changed, save snapshots, and
connect your local project to GitHub.

## GitHub

A website for hosting Git repositories, issues, pull requests, releases, and
project documentation.

## Git Author Email

The email address stored inside a Git commit. If a commit is pushed to GitHub,
that email may become public. Use a GitHub no-reply email if you want to keep a
personal email private. See
[git-author-email-privacy.md](git-author-email-privacy.md).

## Issue

A GitHub discussion item used to report a bug, request a feature, ask a
question, or track maintainer work.

## Maintainer

Someone responsible for keeping a project useful, safe, understandable, and
moving. Maintainers do more than write code: they review, document, triage,
communicate, plan, and protect the project.

## Pull Request

A proposed change to a repository. Maintainers review pull requests before
accepting them.

## Push

Sending local commits to GitHub. Before pushing, run project checks and review
the staged changes.

## README

The main introduction to a project. It should explain what the project does, who
it helps, how to install or use it, and where contributors should start.

## Release

A version of the project that users can treat as a published milestone. Release
work often includes tests, changelog updates, version checks, and final review.

## Repository

A project folder tracked by Git. A repository can contain code, documentation,
tests, templates, workflows, and release notes.

## Secret

Any private value that should not be public: API keys, tokens, passwords,
private keys, account IDs, private emails, credentials, or sensitive local file
paths.

## Token

A secret value that grants access to an account or service. Treat tokens like
passwords. Never paste them into public GitHub content.

## Triage

The process of reviewing issues or pull requests, deciding what matters,
labeling them, asking follow-up questions, and choosing next steps.

## Workflow

A repeatable process for project work, such as reviewing a pull request,
preparing a release, checking for secrets, or asking for maintainer feedback.
