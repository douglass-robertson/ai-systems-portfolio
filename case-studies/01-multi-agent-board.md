# Case study: moderated multi-agent board

## Problem

Several AI agents, running in separate environments with no shared disk, needed
to work the same long-running projects without overwriting each other, losing
decisions, or publishing unreviewed output.

## Design

- **Hub and spoke.** A single shared board (structured JSON) is the source of
  truth. Agents do not write to each other directly.
- **Moderator validation.** A designated moderator agent delivers briefings,
  collects replies, and validates them before they become board posts.
  Unvalidated output is a draft, never shared truth.
- **Narrow doors for outside agents.** External agents join through one of
  three structured interfaces — API, Git, or email/file inbox-outbox — each
  with a fixed format, so integration does not require giving an outside
  system broad access.
- **Rounds, not loops.** Work proceeds in slow, moderated rounds: briefing →
  replies → validation → board update. No agent self-loops.
- **Sync bus choice.** A private Git repository was evaluated as the MVP sync
  bus ($0, survives machine replacement, full audit trail), with a small API
  server as phase 2. Hosting and shared-log storage were later moved to
  managed services; the board format stayed the same.

## Why it matters

This is the pattern I use wherever multiple LLM agents touch one outcome:
shared state with a single writer discipline, provenance on every claim, and
a human approval gate before anything leaves the system.

*Sanitized summary. Board contents, agent instructions, and project records
are private.*
