# Git Author Email Privacy

Git commits store an author name and author email. If you push commits to a
public GitHub repository, that commit email can become visible in public history.

This guide helps non-technical maintainers avoid publishing a private email
address by accident.

## Why This Matters

Repository files are not the only privacy risk. Even if no file contains private
data, a commit can still expose the email address configured in Git.

Maintainer Deck's preflight script checks whether a Git author email appears to
be configured. It does not print the email address, because the check itself
should not reveal private information.

## Safe Options

You have two common choices:

- Use a GitHub-provided `noreply` email address for public commits.
- Use another email address that you are comfortable making public.

If you want privacy, prefer the GitHub `noreply` option.

## Find Your GitHub Noreply Email

On GitHub:

1. Open GitHub Settings.
2. Open Emails.
3. Enable email privacy if you want GitHub to hide your personal email.
4. Copy the GitHub-provided `noreply` address from the email settings page.
5. Consider enabling the setting that blocks command-line pushes exposing a
   personal email address.

Do not share screenshots of this page publicly if they show private addresses
or account information.

GitHub's docs explain commit email settings, `noreply` addresses, and the option
to block command-line pushes that expose a personal email:

- https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address
- https://docs.github.com/account-and-profile/concepts/email-addresses
- https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address

## Check Your Local Git Email

From the project folder:

```powershell
git config --get user.email
```

If this prints a private email address, do not commit yet.

If it prints nothing, Git is not configured for this repository yet. Configure a
publish-safe email before the first commit.

## Configure This Repository Only

Use repository-local Git config when you are unsure. It affects only the current
repository.

Maintainer Deck includes a helper that previews the change first:

```powershell
python scripts/configure_git_identity.py --name "YOUR-PUBLIC-NAME" --email "YOUR-NOREPLY-EMAIL@users.noreply.github.com"
```

Add `--apply` only after reviewing the public name and email:

```powershell
python scripts/configure_git_identity.py --name "YOUR-PUBLIC-NAME" --email "YOUR-NOREPLY-EMAIL@users.noreply.github.com" --apply
```

You can also run the Git commands directly:

```powershell
git config user.name "YOUR-PUBLIC-NAME"
git config user.email "YOUR-NOREPLY-EMAIL@users.noreply.github.com"
```

Then check:

```powershell
git config --get user.name
git config --get user.email
```

Do not paste your private email into issues, pull requests, README files,
screenshots, or public support posts.

## Configure All Future Repositories

Only use global config if you want the same author identity for future
repositories too.

```powershell
git config --global user.name "YOUR-PUBLIC-NAME"
git config --global user.email "YOUR-NOREPLY-EMAIL@users.noreply.github.com"
```

## Before Committing

Run:

```powershell
python scripts/preflight.py
git status --short
git diff --stat
git diff
```

Only continue if:

- Preflight passes.
- The Git author email is publish-safe.
- The diff contains no `.env`, secrets, private paths, private screenshots, or
  false claims.

## If You Already Committed With A Private Email

Stop before pushing. Ask for technical review.

Changing commit history can be risky and confusing for beginners. It is safer to
catch the email issue before the first commit or before the first public push.
