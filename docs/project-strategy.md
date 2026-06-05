# Project Strategy

Maintainer Deck is built around a simple observation: a lot of open source
maintenance pain is operational, not glamorous. Maintainers need repeatable
ways to answer questions like:

- Can contributors understand how to help?
- Is there a clear security reporting path?
- Are releases prepared consistently?
- Are pull requests easier to review because the project asks for the right
  information up front?
- Are obvious secret hygiene mistakes caught before a repository becomes public?

## Audience

- Small and medium open source maintainers.
- Non-technical founders who own product, documentation, community, and release
  quality for an OSS project.
- Contributors who want to help a repository become easier to maintain.
- Maintainers preparing a repository for more public collaboration.

## Positioning

Maintainer Deck is not an AI coding agent and not a repository analytics SaaS.
It is a local-first maintainer readiness deck: scanner, report, starter
templates, and practical checklists.

This makes it useful before a project has the budget, trust, or maturity for
automation that requires tokens, webhooks, bots, or cloud services.

The open source ecosystem already has valuable standards, scanners, badges, and
platform checks. Maintainer Deck should not pretend to replace them. Its
defensible niche is narrower and more practical:

- Local-first checks that work before a project is ready to connect GitHub apps,
  tokens, webhooks, or cloud services.
- Plain-language output for non-technical maintainers who own documentation,
  product direction, governance, and release discipline.
- Evidence-based maintainer briefs that separate safe public claims from claims
  that still need public proof.
- Public claim hygiene checks that flag inflated wording before releases,
  outreach, applications, or public README updates.
- Copy-paste maintainer workflows that help people act on readiness gaps instead
  of only scoring them.
- Conservative safety defaults: no telemetry, no network calls, no external
  runtime dependencies, no automatic public changes.

That positioning matters because "repository health scanner" is a crowded
space. Maintainer Deck earns its place by being small, reviewable, cautious, and
usable at the moment before a project becomes more public. It should not be
positioned as important because it has good documents. It becomes more credible
only through practical use, specific maintainer feedback, and evidence that its
recommendations improve real workflows.

## Ideas Considered

| Idea | Benefit | Risk | Decision |
| --- | --- | --- | --- |
| AI PR review bot | High appeal for maintainers | Requires tokens, permissions, and security review | Not for MVP |
| Issue triage bot | Direct maintainer value | Needs GitHub auth and careful moderation | Later, optional |
| Release automation | Clear workflow value | Can accidentally publish or tag incorrectly | Checklist first |
| Docs readiness scanner | Useful and low risk | Narrow scope | Included |
| Maintainer readiness scanner | Useful, safe, broad enough for growth | Needs clear differentiation | Chosen |

## Maintainer Role Split

Non-technical maintainers can own:

- Product direction.
- Documentation quality.
- Governance and decision principles.
- Template wording.
- Roadmap and issue prioritization.
- Community tone.
- Manual QA and usability review.
- Release notes and project communication.

Codex or technical contributors can own:

- Implementation.
- Tests.
- Packaging.
- Security review of code changes.
- GitHub Actions maintenance.
- Future integrations.

## Why A Non-Technical Maintainer Fits

Maintainer Deck treats maintenance as a product and governance problem as much
as a code problem. A non-technical maintainer can credibly lead the project by
owning the checks, wording, workflows, release discipline, and community
feedback loop while asking Codex or technical contributors to implement bounded,
reviewable changes.
