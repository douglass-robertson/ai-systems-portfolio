# Case study: commerce operations with a verification layer

## Problem

Running a digital-products storefront with agent assistance is easy to get
wrong: stale prices in copy, listings that render badly for buyers, campaigns
sent twice, discounts that end silently. The system has to catch these before
customers do.

## System

- **Live-check before reporting:** price, visibility, and listing state are
  read from the public storefront (and re-read after any change) before being
  stated as fact. Example caught by this rule: a product featured in a
  newsletter at a discount price had silently returned to full price before
  the featured date — flagged for a restore-or-rewrite decision instead of
  being promoted at the wrong price.
- **Buyer-view QA:** every listing is checked as a buyer sees it — spacing,
  headings, images, and layout, not just correct words. Correct text in a
  run-together layout is treated as unprofessional and fixed.
- **Draft-only campaigns:** marketing campaigns are staged as drafts and sent
  only on explicit approval; send history is checked so customers never
  receive the same campaign twice by accident.
- **Structured product builds:** each new product follows the same build
  system (assets, manual, sales page, cover) with a checklist, so quality
  does not depend on which day it was built.

## Principle

Automation proposes; verification disposes. The agent's job is not finished
when a tool call succeeds — it is finished when the live result matches the
request.

*Sanitized summary. Catalog, customer, and revenue records are private.*
