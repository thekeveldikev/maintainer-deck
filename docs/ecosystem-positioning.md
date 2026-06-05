# Ecosystem Positioning

Maintainer Deck exists in a crowded and important ecosystem of open source
health standards, platform checks, and security tools. It should complement
those efforts, not compete with them or claim to replace them.

## What Maintainer Deck Is

- A local-first readiness scanner and maintainer workflow kit.
- A plain-language helper for non-technical or early maintainers.
- A way to catch missing maintainer basics before a project becomes more public.
- A starting point for human review, not an automated authority.

## What Maintainer Deck Is Not

- Not a certification program.
- Not a replacement for existing open source standards or badges.
- Not a vulnerability scanner or professional security audit.
- Not a GitHub app, bot, analytics SaaS, or hosted service.
- Not a reason to skip human review.

## Where It Fits

Maintainer Deck is most useful before a maintainer wants to add heavier tools
that require tokens, webhooks, GitHub apps, cloud services, or broad automation.

It focuses on the moment when a maintainer asks:

- Is the repository understandable enough for contributors?
- Are security reports routed away from public issues?
- Are releases, issue triage, and pull request review documented?
- Are `.env` files, placeholder URLs, generated reports, and private paths under
  control before publishing?
- Can a non-technical maintainer explain the next safe step?

## Differentiation

Maintainer Deck should stay differentiated by:

- Running without API keys, GitHub tokens, telemetry, or network access.
- Using no runtime dependencies for the core CLI.
- Producing readable reports and checklists that explain what to do next.
- Producing evidence-based maintainer briefs that warn against inflated public
  claims.
- Scanning public-facing text for risky inflated claims before sharing.
- Keeping automation, dependency, release, and security behavior conservative.
- Being honest about project maturity and not claiming adoption or ecosystem
  criticality without evidence.

## How To Talk About It

Use careful language:

- "Readiness scanner"
- "Maintainer workflow starter kit"
- "Local-first"
- "Human-reviewed"
- "Complements existing standards"

Avoid inflated language:

- "Certified"
- "Comprehensive security audit"
- "Critical infrastructure"
- "Industry standard"
- "Fully automated maintainer"

## Follow-Up Work

- Map checks to existing standards as a reference, without implying
  certification.
- Add examples from real maintainers after public feedback exists.
- Keep the core tool useful even when a repository has no stars, no CI history,
  and no GitHub token.
