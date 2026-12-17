# Team links (internal, never send to the client)

Design routes live under random folder names so they cannot be guessed. There is no index page on the site: `/`, `/4fe86354b2` and `/390b3d94a5` show nothing useful on purpose. This file replaces the old index pages; designers add their new pages here.

- Designer 1 folder: `app/4fe86354b2` (assets `public/4fe86354b2`)
- Designer 2 folder: `app/390b3d94a5` (assets `public/390b3d94a5`)

## Client links, "Silal Links Tidy Up" (2026-10-23) — the ones to send
- https://silal-io.vercel.app/Homepage-concept-1 (= `/homepage-concept-1`, the V3 static page)
- https://silal-io.vercel.app/Homepage-concept-3
- https://silal-io.vercel.app/New-Homepage/V1 (new homepage, `public/new-homepage/`; team alias `/new-homepage`)
- https://silal-io.vercel.app/new-homepage-v2 (new homepage, newer version: 3D helix, text reveal; `public/new-homepage-v2/`, sources in `prototypes/new-homepage/`)
- https://silal-io.vercel.app/About/V1 (= `/V3/about`)
- https://silal-io.vercel.app/News/V1 (= `/V3/resources/news`)
- https://silal-io.vercel.app/News-Detail (= the V3 press release; any article: `/News-Detail/<slug>`)
- https://silal-io.vercel.app/io-academy (IO Academy: library in the Content/Media Centre layout + Delphy-style course detail; static page `public/io-academy/index.html`, rewrite in `next.config.ts`, noindex)
- https://silal-io.vercel.app/Training-Detail (IO Academy training detail, static page `public/training-detail/index.html`, copy of `New Update 23 Oct/Training-Detail/index.html`; re-copy it after regenerating)
- Innovation & Venture Platforms (sitemap v2 category 3; static files `public/innovation-venture-platforms/*.html`, source + build in `prototypes/innovation-venture-platforms/`, noindex; live on `main` since 2026-10-28). The old `/Innovation-Venture-Platforms/...` links redirect here:
  - https://silal-io.vercel.app/innovation&venture (primary category page / Section Hub)
  - https://silal-io.vercel.app/innovation&venture/farm-innovation-fund
  - https://silal-io.vercel.app/innovation&venture/incubation
  - https://silal-io.vercel.app/innovation&venture/accelerator
  - https://silal-io.vercel.app/innovation&venture/agricultural-challenges (cross-link to Program Management as a Service, not built yet)
  - https://silal-io.vercel.app/innovation&venture/enquire (form preview, `?platform=fif|inc|acc|chal` preselects)
- Innovation & Venture Platforms **v2** (2026-10-29, review rounds 3–10; static files `public/innovation-venture-platforms-v2/*.html`, same source and build, shares `img/` and `brand/` with the v1 folder; the v1 links above stay as they were):
  - https://silal-io.vercel.app/innovation&venture-v2
  - https://silal-io.vercel.app/innovation&venture-v2/farm-innovation-fund
  - https://silal-io.vercel.app/innovation&venture-v2/incubation
  - https://silal-io.vercel.app/innovation&venture-v2/accelerator
  - https://silal-io.vercel.app/innovation&venture-v2/agricultural-challenges
  - https://silal-io.vercel.app/innovation&venture-v2/enquire
- https://silal-io.vercel.app/full-site (2026-10-30): the whole review site as one website: homepage (Method helix boxes), About IO, Team + profile pages, News + releases, IVP, IO Academy, Training Detail. Since 2026-11-11 also `/full-site/ecosystem` and `/full-site/team-shameer`. Clean addresses: `/full-site/about`, `/full-site/team`, `/full-site/news`, … (old `.html` addresses redirect). Static files `public/full-site/` (noindex), built by `prototypes/about-team-news/` (`build.py`, `homepage.py`, `site.py`, then `publish.py`).
- https://silal-io.vercel.app/full-site/ivp-local-talent (Local Talent Development, renamed 2026-11-13 from "Developing Local Talent") and https://silal-io.vercel.app/full-site/ivp-local-talent-cms (Local Talent (CMS): the same content in the order of the Farm Innovation Fund page; both in the Innovation & Venture Platforms menu and dock)
- https://silal-io.vercel.app/full-site/ivp-case-study-cms (Project / Case Study Detail, var 2: built from CMS entries in one JSON block, no 3D; `?entry=al-miyah|creta|sample` picks the entry; listed under "Pages without a direct link" on the design-system page)
- https://silal-io.vercel.app/full-site/precision-breeding (#7 Precision Breeding & Plant Health, Research Area Detail template)
- https://silal-io.vercel.app/full-site/centres-of-excellence (#17 Centres of Excellence hub)
- https://silal-io.vercel.app/full-site/technology-services (#21 Technology & Services hub)
- V2 design variations of #7, #17, #21 (2026-12-16): own artifact `claude.ai/artifact/UHMVtWcRMmmZD8wWUwMBQ1` (duplicate, edit V2 here; originally added to the shared review artifact `claude.ai/artifact/NBsT2E9q7vea1up7eKp98n`) pages `<page>-v2.html` (#7 and #17: V2 only, as `precision-breeding.html` and `centres-of-excellence.html`); since 2026-12-17 (v291) the review artifact also has V1/V2 of #7, #17, #21 side by side: `precision-breeding.html` / `-v2.html`, `centres-of-excellence.html` / `-v2.html`, `technology-services.html` / `-v2.html`, switched with the bottom-right Version FAB; not on the live site until the owner approves (sources `prototypes/v2-variations/`)
- PB / CoE / T&S V1 + V2 live (2026-12-17): https://silal-io.vercel.app/full-site/precision-breeding · https://silal-io.vercel.app/full-site/precision-breeding-v2 · https://silal-io.vercel.app/full-site/centres-of-excellence · https://silal-io.vercel.app/full-site/centres-of-excellence-v2 · https://silal-io.vercel.app/full-site/technology-services · https://silal-io.vercel.app/full-site/technology-services-v2 (Version V1 | V2 switch bottom right)
- `/Team/V1`: not built yet, not published.

Rewrites live in `next.config.ts`. The older `/V1`, `/V2`, `/V3` links below keep working.

## Client links, earlier (still live)
- https://silal-io.vercel.app/V1
- https://silal-io.vercel.app/V2 (new homepage + unified shell) · About: https://silal-io.vercel.app/V2/about · news: https://silal-io.vercel.app/V2/resources/news
- https://silal-io.vercel.app/V3 (same homepage, V1-style directory menu) · About: https://silal-io.vercel.app/V3/about (the former /V3, designer 2 v6) · news: https://silal-io.vercel.app/V3/resources/news
- https://silal-io.vercel.app/V3 · news: https://silal-io.vercel.app/V3/resources/news · feed: https://silal-io.vercel.app/V3/resources/newsroom

## Designer 1

### v1 — Clear Field
- Home: https://silal-io.vercel.app/4fe86354b2/v1
- About (A — immersive): https://silal-io.vercel.app/4fe86354b2/v1/about
- About (B — branded): https://silal-io.vercel.app/4fe86354b2/v1/about-b
- About (C — corporate premium, 3D site model): https://silal-io.vercel.app/4fe86354b2/v1/about-c
- About (D — C + 3D model matched to the aerial photos) ★ latest: https://silal-io.vercel.app/4fe86354b2/v1/about-d
- Design system: https://silal-io.vercel.app/4fe86354b2/v1/system

## Designer 2

### v9 — v2 About, polished (current)
- About IO: https://silal-io.vercel.app/390b3d94a5/v9/about

### v8 — About IO, one continuous page
- About IO: https://silal-io.vercel.app/390b3d94a5/v8/about

### v7 — About IO, simple and professional
- About IO: https://silal-io.vercel.app/390b3d94a5/v7/about

### v6 — About IO, compact and clean
- About IO: https://silal-io.vercel.app/390b3d94a5/v6/about
- News & Media · Feed (after Hut 8): https://silal-io.vercel.app/390b3d94a5/v6/resources/newsroom
- News & Media · Press releases: https://silal-io.vercel.app/390b3d94a5/v6/resources/news
- Press release (detail): https://silal-io.vercel.app/390b3d94a5/v6/resources/news/innovation-oasis-officially-opens

### v5 — About IO in the Silal / IO guideline language
- About IO: https://silal-io.vercel.app/390b3d94a5/v5/about

### v4 — About IO, Hut 8 × Anthem
- About IO: https://silal-io.vercel.app/390b3d94a5/v4/about

### v3 — About IO, one living world (current)
- About IO: https://silal-io.vercel.app/390b3d94a5/v3/about

### v1 — Proving Ground
- Home: https://silal-io.vercel.app/390b3d94a5/v1
- Design system: https://silal-io.vercel.app/390b3d94a5/v1/system

### v2 — About IO (storytelling)
- About IO: https://silal-io.vercel.app/390b3d94a5/v2/about
- News & Media · Press releases: https://silal-io.vercel.app/390b3d94a5/v2/resources/news
- Press release (detail): https://silal-io.vercel.app/390b3d94a5/v2/resources/news/innovation-oasis-officially-opens

## Homepage prototype (LAIN, static)

### Concept 1 — Built by the Desert
- Home: https://silal-io.vercel.app/homepage-concept-1  (= the V3 page, since 2026-10-13; static page in `public/homepage-concept-1/v3/`; the older version stays at /homepage-concept-1/v2 and /V2; notes in `prototypes/silal-homepage/README.md`)

### Concept 3 — From Desert to Discovery
- Home: https://silal-io.vercel.app/homepage-concept-3  (static page in `public/homepage-concept-3/`, notes in `prototypes/silal-homepage/README.md`, spec in `DESIGN-SPEC-CONCEPT-3.md`)

### Concept 3 — V1 (client footer design)
- Home: https://silal-io.vercel.app/homepage-concept-3/V1  (copy of Concept 3 with the footer replaced by the client's footer design; `public/homepage-concept-3/v1/`, rewrite in `next.config.ts`; `/homepage-concept-3` is unchanged)

### Concept 3 — main link = client submission (2026-10-13)
- Home: https://silal-io.vercel.app/homepage-concept-3  (now the latest version: journey panel, smoother numbers, curved masks, new footer; `public/homepage-concept-3/index.html`). The temporary `/homepage-concept-3/V3` link was removed. `/homepage-concept-3/V1` (client footer variant) is unchanged. Previous revision 5 of the main page is in git history (commit before this change).
