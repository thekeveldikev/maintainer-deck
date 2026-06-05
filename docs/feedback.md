# Feedback

Maintainer Deck is useful only if it reflects real maintainer work. Early
feedback is welcome from maintainers, contributors, documentation leads, release
managers, and non-technical project owners.

## Useful Feedback Questions

- Which recommendation felt most useful?
- Which recommendation felt too generic?
- Did the report miss an important maintenance risk?
- Did the evidence map help separate supported claims from unsupported claims?
- Did any public wording feel too confident for the available evidence?
- Did the secret hygiene scan stay understandable and non-alarming?
- Would you share the report with another maintainer?
- What should be easier for a non-technical maintainer?
- Did any check pass even though the underlying document still felt too thin?
- Would you be comfortable being quoted publicly, and if so under which name or
  handle?

## Short Feedback Request

You can use this text when asking for feedback:

```text
I am building Maintainer Deck, an early local-first OSS maintainer evidence and
claim-safety tool. It checks basics like SECURITY.md, CONTRIBUTING.md, issue/PR
templates, release checklists, tests, secret hygiene, and unsupported public
claims without requiring tokens or API keys.

If you maintain an open source repository, I would value feedback on whether the
report and evidence map point to practical next steps or miss an important
maintainer workflow.
```

You can also point reviewers to
[examples/terminal-transcript.md](examples/terminal-transcript.md) if they want
to understand the CLI output before running the tool.

After the repository is public, ask maintainers to use the `Maintainer feedback`
issue template when they are comfortable sharing feedback publicly. That keeps
feedback tied to a concrete workflow instead of vague praise.

## What Not To Share

Please do not share real API keys, tokens, private repository contents,
passwords, security exploit details, or private user data in public feedback.

For outreach guidance, see [community-outreach.md](community-outreach.md).
