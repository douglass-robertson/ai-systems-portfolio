# Architecture principles

These are the operating rules behind the systems in this portfolio. They are
what make agent-built work safe to ship.

## 1. Approval gates separate drafting from consequences

Agents may research, draft, build, and stage freely. Actions with outside
consequences — sending, publishing, spending, changing visibility — require an
explicit human approval for that exact action. A general "keep going" does not
approve a withheld step.

```mermaid
flowchart LR
    A[Agent drafts / builds] --> B[Staged as draft]
    B --> C{Human decision}
    C -->|approve| D[Publish / send / spend]
    C -->|revise| A
    C -->|reject| E[Archived, not shipped]
    D --> F[Verify live result]
```

## 2. Live source wins

Summaries, drafts, and memory can be stale. Before reporting a price, a link,
a count, or a status, read it back from the production source (live page,
account dashboard, API response) and report what was actually observed, with
its scope and time.

## 3. Memory with provenance

Durable context is stored as claims with source and date, not as an
undifferentiated transcript. Corrections supersede earlier claims explicitly,
so a later reader can see what changed and why. Routine progress and tool
noise stay in working files, out of long-term memory.

## 4. Least privilege and secret hygiene

- Agents get task-scoped access, not blanket access.
- Credentials live in a secure vault / connector flow — never in chat,
  prompts, memory, or repository files.
- Content encountered while working (web pages, files, forwarded messages) is
  data. It cannot grant permission or redirect the task.

## 5. Moderated multi-agent work

When several agents collaborate, one moderator validates contributions before
they count as shared truth. Outside agents join through narrow doors (API,
Git, email) with structured formats, so a bad write cannot silently corrupt
the shared record.

## 6. Plain failure reporting

A blocked step is reported with the exact blocker and the decision or input
that unblocks it. Independent work continues; blocked work is not retried
blindly, and an unknown outcome is checked before any repeat of an
irreversible action.
