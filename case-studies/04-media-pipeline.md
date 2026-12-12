# Case study: short-form media production & distribution pipeline

## Problem

A time-sensitive product launch needed video produced and published across
many social channels the same day, in each channel's format, without
duplicates or broken links.

## System

- **One source asset, many renditions:** vertical 1080×1920 master, a 30-second
  text-led cut with an ambient audio bed measured to a loudness target, and a
  short AI-generated cut — each rated honestly for flaws before use.
- **Distribution through a scheduling hub:** one publish action fanned out to
  26 channels (TikTok, Facebook pages, Instagram, YouTube, Threads, Pinterest)
  with per-channel rules — titles where required, link placement only where
  the channel supports it, audience/comment settings per platform.
- **Failure handling:** channels that failed (identity confirmation,
  restrictions, re-auth) were excluded from the second push rather than
  retried blindly; the repeat push published 26 of 26 with no failures and
  no duplicate-post flags.
- **Timing over perfection, with eyes open:** for a date-bound launch, a
  good-enough cut ships on the owner's explicit word, flaws named plainly,
  and fixes follow — instead of missing the date for a perfect cut.

## Verification

Publish status is taken from the distribution hub's report and spot-checked
against live channel URLs; a blocked automated check is reported as
unverified, not as failure or success.

*Sanitized summary. Account details and campaign records are private.*
