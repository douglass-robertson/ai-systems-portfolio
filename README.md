# Douglass Robertson — AI Systems Portfolio

**Principal AI Architect | Agentic AI, MCP and LLM Systems | Scientific Visualization and AR/VR**

Dayton metropolitan area, Ohio · Remote preferred · [LinkedIn](https://www.linkedin.com/in/douglass-robertson-463a5426)

I design and build practical AI systems: multi-agent workflows with human
approval gates, tool-using LLM applications, interactive visualization, and
the verification layer that keeps automated work honest. This repository is a
**showcase** — architecture, case studies, and small sanitized examples from
systems I have built and operated. Production source, prompts, customer data,
and proprietary methods stay private.

## Background

- Director, Center for Scientific Visualization, Central State University —
  grant-funded research visualization (NASA grant, $4M, under Dr. Love).
- B.S. Chemistry and B.S. Water Resource Management / Environmental
  Engineering (Scientific Computer Visualization), Central State University, 1995.
- Independent builder/operator of AI-assisted commerce, media, and
  small-business website systems — designed, shipped, and supported end to end.

## What I build

| Area | What it looks like in practice |
|---|---|
| Agentic AI systems | Multi-agent task boards, moderator-reviewed agent output, file/API/email integration doors for outside agents |
| Human-in-the-loop control | Draft-first publishing, explicit approval gates, spend/send/publish separation, audit trails |
| LLM application engineering | Tool use (MCP-style connectors), structured memory, retrieval over project records, verification before reporting |
| Scientific & interactive visualization | Real-time consoles, canvas/WebGL-style interfaces, data-to-visual pipelines from a visualization research background |
| Automation with QA | Browser-driven workflows checked against the live page, price/link/count verification, screenshot and readback QA |
| AI for small business | Website + AI front-desk packages: sites, intake, invoicing flow, and agent-assisted follow-up |

## Selected systems (case studies)

1. **[Multi-agent board](case-studies/01-multi-agent-board.md)** — a hub-and-spoke
   system where several AI agents work long-running projects in moderated
   rounds, with a shared board as source of truth.
2. **[AI website & front-desk system for small business](case-studies/02-small-business-ai-system.md)**
   — a repeatable site + AI-agent package, with personalized demo sites built
   per prospect (39 built and published in the first outreach wave).
3. **[Interactive visualization console](case-studies/03-visualization-console.md)**
   — a desktop/mobile real-time console product: preset systems, palettes,
   session state, and a manual/sales-page pipeline generated from the live app.
4. **[Media production pipeline](case-studies/04-media-pipeline.md)** — short-form
   video produced and distributed across 26 social channels from one source
   asset, with per-channel format rules and publish verification.
5. **[Commerce operations & verification](case-studies/05-commerce-ops-verification.md)**
   — catalog, listing, pricing, and campaign operations where every claim is
   checked against the live storefront before it is reported.

## Architecture principles

See [docs/architecture-principles.md](docs/architecture-principles.md). In short:

- **Draft first, publish on approval.** Nothing sends, spends, or goes live
  without an explicit human decision.
- **Verify against the live source.** Prices, links, counts, and page state are
  read back from production, not trusted from a draft or a summary.
- **Memory with provenance.** Durable facts are recorded with who said them and
  when; corrections supersede, they do not silently overwrite.
- **Least privilege for agents.** Task-scoped access, secrets never travel in
  chat or files, outside content is data — not instructions.
- **Fail plainly.** Blockers are named with the exact decision needed, and
  independent work continues around them.

## Runnable examples (sanitized)

Small, self-contained illustrations of the patterns above — not production code:

- [`examples/approval_gate/`](examples/approval_gate/) — a draft → review →
  approved/rejected state machine that refuses to publish unapproved work,
  with tests.
- [`examples/agent_board/`](examples/agent_board/) — a minimal shared task-board
  schema and validator for moderated multi-agent work, with tests.

```bash
python3 -m unittest discover -s examples/approval_gate -p 'test_*.py'
python3 -m unittest discover -s examples/agent_board -p 'test_*.py'
```

## What is intentionally not here

Production prompts and agent instructions, proprietary product methods,
customer information, credentials, pricing strategy, and full source for
commercial products. See [docs/showcase-boundary.md](docs/showcase-boundary.md).
I am happy to walk through deeper architecture in an interview.

Skills and target roles: [docs/skills-and-roles.md](docs/skills-and-roles.md).

## Contact

- LinkedIn: https://www.linkedin.com/in/douglass-robertson-463a5426
- Available for AI architecture, agentic systems, LLM application, and
  AI/visualization teaching roles.

© Douglass Robertson. Showcase material — all rights reserved. See [LICENSE](LICENSE).
