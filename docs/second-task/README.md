# Second Task (branch `sec-task`)

Separate workspace so changes do not affect the main task or the live full site. Nothing here is served by the site: it only lives under `docs/`. Merge into `main` later only when the owner says so.

## What this is
- `soil-water-research.html` is the working copy of the Soil & Water Research page from the review artifact "Second Task" (https://claude.ai/artifact/QYQLzpvEPN7bCpYDuCEHW9, version 1797587533-30ae). It is a copy of `public/full-site/soil-water-research.html` with the changes below.
- Image paths are relative to `public/` (`ivp/img/...`). To preview, copy the file next to those assets (for example into `public/full-site/` locally, without committing it) or serve `public/innovation-venture-platforms` as the base.

## Rules for working on this branch
- Work only on `sec-task`. Do not commit to `main` or to the main-task branch. Do not touch `public/` until the owner says deploy.
- Read `CLAUDE.md`, `docs/BRIEF.md`, `docs/brand.md` first. Copy stays verbatim (UK spelling, nothing added or removed). Only real repo photos, no repeated photo on a page, no charcoal backgrounds.
- Reply to the owner in Indonesian.

## Changes made so far (copy unchanged, photos and layout only)
CSS blocks `rtsel0..6` and `rtfig1..3` sit before `<style id="rtcss10">`.
- `#rt-selection`: 5 lens cards in a 3-column grid, photo in the 6th cell (`ivp/img/hd/rd_lt_i_crop.webp`); key-questions panel with photo (`rd_lt_l_post.webp`).
- `#rt-seed`: matches Figma 1:4180 (text + 3 stat cards left, tall photo `chal_seed.webp` right, divider, chips + note).
- `#rt-farmers`: matches Figma 1:4211 (heading left, two small paragraphs right, photo `inc_pots.webp` as tall as the capabilities list with a 32-64px gap).
- `#rt-future`: heading in 2 balanced lines; photo (`inc_lab2.webp`) beside the 5th card.
- `#rt-model`: key questions as a numbered list; water pathway as a vertical numbered flow.
- Not yet verified in a browser after the last edits; mobile not checked.

Figma file: `tLwjBWOwhQ9S7FP7kYavDL` (Silal iO - Internal New).

## Next
Polish or redo several sections of earlier designs. The owner will name the sections and send Figma links.
