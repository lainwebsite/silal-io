# Second Task (branch `sec-task`)

Separate workspace so changes do not affect the main task or the live full site. Nothing here is served by the site: it only lives under `docs/`. Merge into `main` later only when the owner says so.

## What this is
- `soil-water-research.html` is the working copy of the Soil & Water Research page from the review artifact "Second Task" (https://claude.ai/artifact/QYQLzpvEPN7bCpYDuCEHW9, version 1797587533-30ae). It is a copy of `public/full-site/soil-water-research.html` with the changes below.
- Image paths are relative to `public/` (`ivp/img/...`). To preview, copy the file next to those assets (for example into `public/full-site/` locally, without committing it) or serve `public/innovation-venture-platforms` as the base.

- Review artifact for this branch (updated 21 Dec; private to its owner until shared): https://claude.ai/artifact/9V2q3cihQJ3S85SxNEsPrm (slug `44b30fc5-9dd4-4888-b8d6-bfcc7fb1345e`). It is the whole site (72 pages, 345 files), built from `public/full-site/` on `main` (commit `cff17ab`) with links and asset paths made relative so it works inside an artifact (`/full-site/<page>` -> `<page>.html`, `/photos/`, `/innovation-venture-platforms/` etc. -> same folder names). Only `soil-water-research.html` is replaced by the `sec-task` version in this folder. It may differ from the co-worker's artifact if that was edited after `cff17ab`. The older artifacts are not used any more.

- Grid overlay (review tool, artifact only): `grid-overlay.js` in this folder is added to every page of the artifact with `<script src="grid-overlay.js"></script>` before `</body>`. A round button bottom left (or key G) shows 12 columns that follow the page's own grid (`.s_wrap`: 1325px wide at 1440, gap = the page token `--col-gap`, 26px at 1440; phones use gap 8). It is not in `soil-water-research.html` here and must never go to `public/`.

- Photo variants (owner 21 Dec, two artifact comments), in `soil-water-research.html`: "Understanding the soil" (`#rt-selection`) has a new variant b "Photos" (one photo per point) and "Testing solutions for arid agriculture" (`#rt-future`) has a new variant c "Photos". Both switch with the floating layout button (`.rt_fab`, shown while the section is mid-screen). Copy unchanged; photos: field plots, pipetting lab, growth chamber, grow-light plant, farm aerial (selection) and soil-sample bench, misted greenhouse, hydroponic leaves, microscope/data screen, trial greenhouse (future). Photos are proposals, not final.
- Artifact-only edits (these pages are not in this folder; the artifact is where they live): `gridfit.css` in this folder is injected as `<style id="gridfit">` (before the overlay script) into `precision-breeding.html`, `crop-diversification.html`, `soil-water-research.html` and `rd-trials.html` (owner 21 Dec, "Terapkan aturan"). Rules, from 1200px only (below that the old layout stays): section-head body (`.x_stack`) on columns 9-12 (about 425px at 1440, under the 440px brand minimum), heading from column 1; photos and cards on whole column spans (6+6, 5+7, 4+4+4); one column-gap token everywhere (`clamp(16px,1.8vw,32px)`). Not touched: heading widths (follow the text), hero text block, decorative items. There is no Food Technology page in the repo or the artifact. The overlay script now measures the section in the middle of the screen and uses the same gap token.
- Tabs like Analytical Services (owner 21 Dec): `tabs-as.css` is the `<style id="tabsAS">` block now inside `soil-water-research.html` and injected into the artifact copies of `precision-breeding.html`, `crop-diversification.html` and `rd-trials.html` (section `#rt-portfolio`). Grey frame, one joined tab strip (light grey tabs with thin dividers), selected tab white with blue top line and open into the white stage below; phones scroll the tabs sideways. Copy unchanged. Layout base (owner 21 Dec): Soil & Water "Research in action" (`#rt-seed`) is the base layout for the seed/evidence section; the Crop Diversification seed section (artifact only, `<style id="seedBase">`) now follows it, with the carrot seedling photo `chal_seed.webp` (same photo as on Soil). Precision Breeding and R&D Trialing have no equivalent section.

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
- Verified 21 Dec in Chromium (Playwright) at 1440, 1024 and 390: no horizontal overflow, no console errors, all five sections render, photos load, no repeated photo.
  - Minor, left as is until the owner asks: stat card "AED 3,000" label ends with the single word "month" on line 2 (all widths); at 1024 the Capabilities line "root-zone" breaks at the hyphen; mobile Capabilities 06 title wraps to 2 lines.

Figma file: `tLwjBWOwhQ9S7FP7kYavDL` (Silal iO - Internal New).

## Next
Polish or redo several sections of earlier designs. The owner will name the sections and send Figma links.
