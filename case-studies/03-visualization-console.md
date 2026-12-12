# Case study: interactive visualization console (desktop + mobile)

## Problem

Ship a real-time interactive console as a commercial product — desktop and
mobile editions — with documentation and a sales page that accurately describe
what the live app actually does.

## System

- **Console application:** preset systems, visual palettes, session controls,
  and stateful interaction, delivered as separate desktop and mobile builds.
- **Documentation generated from the live app:** manuals and listings are
  written from an inventory of the running console, then verified label by
  label. An early automated inventory invented control names that were not on
  screen; the fix — a second, letter-by-letter verification pass before any
  label enters a manual or listing — is now a standing rule.
- **Full sales-page standard:** headline, what it is, feature systems, full
  preset/palette lists, how-it-works steps, what the buyer receives, FAQ, and
  real screenshots. A one-paragraph listing is treated as a defect.
- **Screenshot pipeline:** canvas-based apps do not print to PDF reliably, so
  panel captures are produced with a headless-browser capture harness and
  checked visually before use.

## Background it draws on

Scientific visualization research leadership (Center for Scientific
Visualization, Central State University) applied to product-grade interactive
interfaces: the visual system is the product, and its documentation must match
the pixels.

*Sanitized summary. Product internals, presets, and commercial source are
private.*
