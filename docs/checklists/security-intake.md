# Security Intake Checklist

Use this checklist when a maintainer receives a security-sensitive report.

Maintainer Deck is not a vulnerability scanner or professional security audit.
This checklist helps maintainers handle reports carefully without exposing
secrets or exploit details in public.

## First Response

- Thank the reporter.
- Do not ask the reporter to post exploit details, private data, secrets, or
  screenshots in a public issue.
- If the report arrived publicly, move the conversation to a private channel as
  soon as possible.
- If no private channel exists yet, ask for a minimal public issue such as
  "security report requested" and arrange private follow-up.

## Triage

- Identify the affected version or commit if possible.
- Identify whether the issue involves secrets, authentication, file disclosure,
  command execution, dependency compromise, CI permissions, or unsafe network
  behavior.
- Check whether the report is reproducible without exposing real credentials or
  private repository contents.
- Record only the minimum public information needed for coordination.
- Do not claim severity, exploitability, or impact until a maintainer has
  reviewed the evidence.

## Local Review

Run:

```powershell
python scripts/preflight.py
python -m maintainer_deck secrets .. --fail-on-findings
```

Then review:

- `SECURITY.md`
- `PRIVACY.md`
- `docs/threat-model.md`
- recent changes to GitHub Actions, dependencies, release scripts, and
  credential handling

## Fix Preparation

- Keep the fix focused.
- Add or update tests when safe to do so.
- Avoid publishing proof-of-concept details before a fix is available.
- Avoid adding new secrets, tokens, services, or broad permissions as part of
  the fix.
- Prepare a short advisory or release note only after human review.

## After Resolution

- Credit the reporter if they want public credit.
- Update `SECURITY.md`, `PRIVACY.md`, or `docs/threat-model.md` if the report
  revealed a documentation gap.
- Add a follow-up issue for hardening work that can be discussed publicly.
- Avoid overstating security guarantees after the fix.
