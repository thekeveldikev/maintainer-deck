# Windows First Publish Guide

This guide is for non-technical maintainers preparing to publish a local open
source repository from Windows for the first time.

It assumes you are using PowerShell and that the project already exists on your
computer. You do not need an API key, GitHub token, cloud service, or paid
account to run Maintainer Deck's core checks.

## What This Guide Does

- Helps you check a repository before making it public.
- Shows safe PowerShell commands.
- Explains what not to publish.
- Keeps GitHub publication separate from local checks.

It does not ask you to paste secrets, passwords, tokens, private emails, or
account dashboard screenshots anywhere.

## Before You Start

Confirm these basics:

- Python is installed and available in PowerShell.
- Git is installed.
- You have a GitHub account.
- You know which repository name you want to use publicly.
- You have not created or committed a `.env` file.
- You know which Git author name and email you are comfortable publishing.

Check Python:

```powershell
python --version
```

Check Git:

```powershell
git --version
```

If either command does not work, stop and fix the local setup before publishing.

Check your Git author email locally:

```powershell
git config --get user.email
```

Do not share screenshots of this command if it shows a private email address.
If you want to keep your personal email private on GitHub, configure a GitHub
no-reply email before committing. See
[git-author-email-privacy.md](git-author-email-privacy.md) for a safer
step-by-step guide.

You can preview a repository-local Git author identity change with:

```powershell
python scripts/configure_git_identity.py --name "YOUR-PUBLIC-NAME" --email "YOUR-NOREPLY-EMAIL@users.noreply.github.com"
```

Add `--apply` only after checking that the name and email are safe to publish.

## Safe Local Checks

From the project folder, run:

```powershell
python scripts/preflight.py
```

This runs tests, scans the repository, scans for obvious secret-like values, and
prints `git status`. It does not commit, push, publish, or contact GitHub.

For a shorter explanation, run:

```powershell
python -m maintainer_deck doctor .
```

Before a public release, run:

```powershell
python -m maintainer_deck publish-check .
```

If this fails, do not publish yet. Read the warning and fix it first.

## Replacing GitHub Placeholders

If `publish-check` reports repository metadata placeholders, preview the update:

```powershell
python -m maintainer_deck metadata . --owner YOUR-GITHUB-USERNAME --repo YOUR-REPO
```

The `--owner` value is your public GitHub username or organization. The
`--repo` value is the public repository name. Read the preview. If it looks
correct, apply it:

```powershell
python -m maintainer_deck metadata . --owner YOUR-GITHUB-USERNAME --repo YOUR-REPO --apply
```

Then run the checks again:

```powershell
python scripts/preflight.py
python -m maintainer_deck publish-check .
```

Only continue when the strict publish check passes.

## Manual Review Before Commit

Run:

```powershell
git status --short
git diff --stat
git diff
python -m maintainer_deck secrets .. --fail-on-findings
```

Stop if you see:

- `.env`
- API keys
- GitHub tokens
- Passwords
- Private keys
- Private emails you did not intend to publish
- Local private paths
- A Git author email you do not want attached to public commits
- Screenshots of account dashboards
- Claims about users, stars, downloads, adoption, or security that are not true

Ask for technical review if anything looks surprising.

## First Commit

Only after the checks and manual review are clean:

```powershell
git add .
git status --short
git diff --cached --stat
git diff --cached
```

Review the staged diff. If it is clean, commit:

```powershell
git commit -m "Initial public MVP"
```

Do not commit if the staged diff includes private data or unexpected files. Also
do not commit until your Git author email is safe to publish.

## Creating The GitHub Repository

On GitHub, create a new public repository with the chosen name.

Important:

- Do not let GitHub add a README.
- Do not let GitHub add a license.
- Do not let GitHub add a `.gitignore`.

Those files already exist locally. Adding them again on GitHub can create a
confusing first-push conflict.

After the empty repository exists, connect it:

```powershell
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPO.git
git branch -M main
```

Push only after confirming you are ready:

```powershell
git push -u origin main
```

## After The First Push

On GitHub:

- Add a short repository description.
- Add relevant topics.
- Open a few planned issues.
- Ask for feedback, not stars.
- Do not claim adoption that does not exist.

Use [checklists/github-publication.md](checklists/github-publication.md) to
review public repository settings before sharing the link widely.

Before sharing the project publicly, read:

- [community-outreach.md](community-outreach.md)
- [feedback.md](feedback.md)
- [codex-workflows.md](codex-workflows.md)

## Quick Stop Rules

Stop before committing or pushing if:

- You see a secret-like value.
- You see `.env`.
- You do not understand a file in `git diff`.
- `publish-check` fails.
- A command asks for an API key or GitHub token.
- You feel tempted to claim usage, stars, downloads, or security guarantees that
  are not backed by evidence.
