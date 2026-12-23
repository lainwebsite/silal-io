# Innovation Oasis (iO) — Home + About handover

Status 2026-12-18. Webflow site `Internal silal-io` (`6b28ece490b1ad214da5015c`), staging only. (Built first on the old site `6af6abc2f949633d954e70a8`, now the client's: never touch it.)

- Home: https://silal-innovation-oasis.webflow.io/
- About: https://silal-innovation-oasis.webflow.io/about
- Assets (3D, map data, motion.js): https://github.com/lainwebsite/silal-io-assets, served by jsDelivr, pinned to tag `v1.0.4`
- Project memory and decision log: `CLAUDE.md` (read it first)

Nothing is published to a custom domain. No custom domain is connected.

---

## 1. Where things live

| Path | What |
|---|---|
| `src/pages/home.body.html`, `src/pages/about.body.html` | Page markup (source of truth for Webflow and for the export) |
| `src/partials/header.html`, `src/partials/footer.html` | Skip link, site header, mobile nav, footer |
| `src/css/site.css` | All CSS. Tokens in `:root` |
| `src/js/config.js` | `window.SILAL_CONFIG`: origin, assetBase, SRI, newsletter endpoint, 3D memory limit. The only place to change hosts |
| `src/js/motion.js` | All motion and small UI behaviour, driven by `data-anim` |
| `seo/` | `robots.txt`, `sitemap.xml`, `llms.txt`, `site.webmanifest` |
| `public/` | Favicon set, images, fonts for the final host |
| `tools/build.py` | Builds `dist/` (local static site = the export target) |
| `tools/split-css.py` | Splits `site.css` into Webflow class styles + `global.css` (see `docs/css-split.md`) |
| `tools/webflow-site-code.py` | Generates the Webflow site head/footer code (`build/webflow/`) |
| `tools/set-origin.py` | Changes the domain everywhere: `python3 tools/set-origin.py https://final-domain` |
| `docs/cleanup-list.md` | Old Webflow items to delete (approved; run after staging sign-off) |

Webflow site custom code is generated. Never hand-edit it in Webflow: change the source, run `tools/build.py`, `tools/split-css.py`, `tools/webflow-site-code.py`, then re-read the live code and replace only this block.

## 2. Design system

**Tokens** — 109 Webflow Variables in the **Base** collection, same names as the CSS (`--color-primary`, not prefixed):

| Group | Count | Examples |
|---|---|---|
| `color-*` | 47 | `primary` #3CA7D2 (fills only), `primary-ink` #1A6F96 (blue text), `text`, `text-muted` #6E7173, `surface`, `line`, map heat/water/salinity/soil scales |
| `text-*` | 25 | `display`, `h2`, `h3`, `lead`, `body`, `ui`, `sm`, `xs`, `label`, `stat`, `odo` (fluid `clamp()` sizes) |
| `space-*` | 23 | `4xs`…`6xl`, `gutter`, `section`, `section-md/sm/xs`, `panel` |
| `size-*` | 10 | `container`, `header`, `button`, `tap` (44px), `screen` |
| `radius-*` | 3 | `xs`, `md`, `full` |
| `font-body` | 1 | Readex Pro 300/400/500/600, WOFF2, Latin + Arabic |

**Classes** — BEM, lowercase kebab. Modifiers are combo classes (`.button.button--primary`). Utilities: `section`, `container`, `grid`, `stack`, `visually-hidden`. States are `is-*` (`is-active`, `is-open`, `is-scrolled`, `is-current`, `is-live`, `is-pinned`, `is-pin-ready`…), set only by JS.

Blocks: `site-header`, `main-nav`, `mobile-nav`, `site-footer`, `newsletter`, `skip-link`, `button`, `text-link`, `arrow-link`, `link-underline`, `chip`, `eyebrow`, `section-head`, `heading-2`, `heading-3`, `hero`, `intro`, `stats`, `method`, `method-card`, `pressure-map`, `why`, `pull-quote`, `site-tour`, `site-place`, `site-model`, `partners`, `logo-strip`, `press`, `press-card`, `cta-band`, `group-intro`, `group-card`, `story`, `mission`, `principles`, `principle`, `journey`, `milestone`, `photo`, `photo-pair`, `not-found`.

**Webflow components** (group "Global"): Skip Link, Site Header, Mobile Nav, Site Footer.

**States** — every `:hover` is inside `@media (hover: hover)`; touch gets `:active` feedback; focus rings use `:focus-visible` only; `.button:disabled` / `[aria-disabled="true"]` styled. In Webflow the hover-gated rules live in the site head CSS, not the class panel.

**Breakpoints** — Webflow: >991, ≤991, ≤767, ≤478. A few design-specific ones (1399, 1280, 1180, short-viewport heights) are in the global CSS.

## 3. Motion

Load order (all `defer`, pinned, with SRI): GSAP 3.13.0 → ScrollTrigger → SplitText → Lenis 1.3.4 → `motion.js` (assets repo). `config.js` is inline in the head, before them.

Rules:
- Content is visible without JS. The inline head script adds `html.js` (and `is-pin-ready` when motion is allowed); if `motion.js` hasn't run after 3 s both are removed.
- `prefers-reduced-motion: reduce`: no smooth scroll, no reveals, no pins, no autoplay, no 3D.
- Transform and opacity only (plus the design's clip-path image reveals).
- 3D is progressive enhancement: the poster image is the LCP; the 3D bundle loads after the page is interactive and near the viewport. Mobile uses a lower pixel ratio. Reduced motion, Save-Data and devices with ≤4 GB memory get the poster only. `?3d=0` / `?3d=1` forces it off/on for testing.

`data-anim` values:

| Value | Where | What it does |
|---|---|---|
| `header` | header | `is-scrolled` after scroll; transparent over the hero |
| `menu`, `menu-open`, `menu-close` | mobile nav | Full-screen menu, focus trap, Esc closes and returns focus, `aria-expanded`; accordion groups (420 ms open / 340 ms close) |
| `newsletter` | footer | Provider-agnostic submit to `SILAL_CONFIG.newsletterEndpoint` (empty = "not available yet" message) |
| `hero`, `hero-slides` | Home hero | Slide crossfade with slow zoom; pauses when hidden. Slides 2+ stay `display:none` (not downloaded) until the page has loaded; a slide only fades in once its image has loaded |
| `lines-load` | hero titles | SplitText line reveal on load |
| `lines` | headings/statements | SplitText line reveal on scroll |
| `counter` | Home stats | Number count-up |
| `method`, `method-step`, `helix` | Home method | Pinned section, each step opens as a circle over the last (scroll-driven, no timed fades); the step layers sit in their own stacking context under the 3D helix (poster fallback), so the helix stays visible during every change |
| `pressure-map`, `-canvas`, `-legend`, `-layer` | Home map | SVG dot map from `assets/data/pressure-map.json`, layer chips |
| `site-tour`, `site-place`, `site-model` | Home site tour | Pinned on desktop, 7 places, 3D site model with labels. Place change = 0.9 s photo crossfade: the previous place stays underneath (`is-under`, photo only) and the new photo (`is-entering`) fades in only once it is decoded, so no empty frame. Photos of the current and neighbouring places preload once the page has loaded and the section is within one screen |
| `drift`, `parallax` | photos | Small scroll-linked translate (`data-anim-amount`) |
| `rule`, `story`, `story-progress` | About story | Line draw and progress bar |
| `img-reveal` | About photos | Clip-path reveal |
| `stagger` | About principles | Staggered fade-up |
| `journey`, `journey-line`, `milestone` | About journey | Pinned horizontal timeline on desktop (≥992), year nav, odometer, frames |

Extra hooks: `data-anim-amount`, `data-anim-src`, `data-anim-layer`, `data-anim-label`, `data-anim-key`, `data-anim-year`, `data-anim-tag`.

## 4. Content map (`data-cms` → Strapi)

Keys are `page.section.field`. A repeatable is a wrapper key (`home.intro.stats`) plus an item template (`home.intro.stats[]`) whose children are `home.intro.stats[].field`. 113 unique keys.

Recommended Strapi 5 model: three **single types** (`global`, `home-page`, `about-page`) built from **components**, plus a shared `seo` component on each page.

**Single type `global`**
| Field | Type | Keys |
|---|---|---|
| header | component: tagline (text), lang_switch (text) | `global.header.*` |
| nav | repeatable component `nav-item`: label, url, children (repeatable `link`) | `global.nav.items[]` |
| footer | explore / resources / connect (repeatable `link`), newsletter title + text, copyright | `global.footer.*` |
| org | address (text), domain_label, linkedin (url), virtual_tour_url (url) | `global.org.*` |

**Single type `home-page`**
| Section | Fields | Keys |
|---|---|---|
| hero | eyebrow, title, subtitle_1, subtitle_2, slides (media, multiple, alt required; optional `image_portrait` = centre crop for phones, rendered as `<picture><source media="(max-aspect-ratio: 9/16)">`) | `home.hero.*` |
| intro | statement, body (rich text), lead, cta (`link`), stats (repeatable: value number, suffix, label) | `home.intro.*` |
| method | title, steps (repeatable: title, question, text, text_2, outcome, cta `link`, image, background) | `home.method.*` |
| map | statement, layers (repeatable: label). Map data stays a JSON asset | `home.map.*` |
| why | image, eyebrow, title, statement, statement_highlight, body_1, body_2, lead, quote | `home.why.*` |
| site | title, places (repeatable: title, text, facts (list of text), photos (media multiple), related (repeatable `link`)) | `home.site.*` |
| partners | eyebrow, link (`link`), logos (repeatable: logo media, name, url) | `home.partners.*` |
| press | item: relation to collection `article` (title, url, image, category, date, date_label, excerpt, caption) | `home.press.item.*` |

**Single type `about-page`**
| Section | Fields | Keys |
|---|---|---|
| group | eyebrow, title, link, entities (repeatable: name, relation, logo, figure, figure_label, text_1, text_2) | `about.group.*` |
| story | eyebrow, title, body (rich text) | `about.story.*` |
| mission | image, vision_label, vision, mission_label, mission | `about.mission.*` |
| principles | eyebrow, items (repeatable: title, text) | `about.principles.*` |
| journey | eyebrow, milestones (repeatable: when, title, text, image) | `about.journey.*` |
| ecosystem | eyebrow, title, text, cta (`link`) | `about.ecosystem.*` |

Shared components: `link` (label, url, is_external → `target="_blank" rel="noopener"`), `seo` (meta_title ≤60, meta_description ≤155, og_image 1200×630, canonical).

Images: always send width, height and alt from Strapi; render `srcset` from Strapi's formats.

## 5. Lighthouse (staging, 2026-12-18, Lighthouse 12.8.2, median of 3 runs)

| Page | Form factor | Perf | A11y | BP | SEO | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|---|
| Home | mobile | 87 | 100 | 100 | 69* | 3.57 s | 0 | 0 ms |
| Home | mobile, 3D blocked | 87 | 100 | 100 | 69* | 3.59 s | 0 | 0 ms |
| Home | desktop | 87 | 100 | 100 | 69* | 2.37 s | 0.008 | 0 ms |
| Home | desktop, 3D blocked | 87 | 100 | 100 | 69* | 2.32 s | 0.008 | 0 ms |
| About | mobile | 95 | 100 | 100 | 69* | 2.44 s | 0 | 0 ms |
| About | desktop | 98 | 96 | 100 | 69* | 0.87 s | 0.020 | 0 ms |

Latest Home runs (after motion.js v1.0.3 and the portrait hero crop):
- Home desktop, median of 3 (v1.0.3): Perf 91, LCP 1.87 s, CLS 0.010.
- Home mobile, median of 5 (portrait crop): Perf 92, A11y 100, BP 100, LCP 2.87 s, CLS 0, TBT 0 ms. Runs 66 / 94 / 94 / 92 / 92. The 66 run was the CDN's first request for the new image (server response 921 ms vs 63–94 ms in the others).
- After deleting the 2 old Interactions (page JS 220 KB -> 109 KB): Home mobile median of 10 Perf 90, LCP 3.27 s, CLS 0 (runs 76–93); Home desktop median of 3 Perf 93, LCP 1.67 s, CLS 0.008. The mobile lab LCP varies by about ±0.4 s between batches with the same waterfall.

Before the CLS fix (1 run each): Home desktop Perf 79, CLS 0.207; Home mobile Perf 58–86.

\* SEO 69 = only `is-crawlable`: webflow.io serves `Disallow: /` for staging. On the final domain the same pages score 100 (local build: SEO 100).

3D makes no difference in Lighthouse: the bundle loads only after interaction and near the viewport, and Lighthouse does not scroll.

Below target, and why:
- Home desktop Perf 87 (target 95): LCP element is the hero H1. It is hidden until the scripts and fonts load, then revealed line by line (design animation). Render delay ≈1.5 s.
- Home mobile LCP 2.87 s (target 2.5 s; Perf 92 meets the 90 target): LCP element is the hero image. Portrait phones now get `hero-1-portrait.webp` (840×1200 centre crop, 113 KB instead of 181 KB, same visible pixels) via `<picture>`. The rest of the delay is bandwidth shared with the 4 font files, the CSS and Webflow's own jQuery and webflow.js.
- About desktop A11y 96: `color-contrast` on the dimmed (opacity .3) inactive journey milestones, as designed.

## 6. After export (Webflow → final host)

1. Set `origin` in `src/js/config.js` to the confirmed domain, run `tools/set-origin.py` (canonical, hreflang, OG, JSON-LD, sitemap, robots, llms.txt).
2. Move assets to the final host with the same folders (`assets/3d`, `assets/data`, `assets/js`) and set `assetBase` to `/`. Keep or regenerate the SRI values.
3. Upload `seo/robots.txt`, `seo/sitemap.xml`, `seo/llms.txt`, `seo/site.webmanifest` and the favicon set from `public/` to the site root.
4. Re-add to every `<img>`: `width`, `height`, `srcset`/`sizes` (Webflow drops them; `dist/` has them).
5. Restore real `<button>` elements and `id`s where Webflow turned them into links/attributes (`dist/` is correct).
6. Drop `webflow.js` and `webflow.css`; keep only the pinned scripts. (The old Interactions are deleted, so Webflow no longer injects its own GSAP.)
7. The 404 page is `dist/404.html` (`src/pages/404.body.html`); have the host serve it, with status 404, for every unknown URL.
8. Wire `data-cms` keys to Strapi; set `newsletterEndpoint`.
9. Add `/ar` + hreflang when the Arabic version is approved (the language toggle is built but hidden).

Simplest path: deploy `dist/` (built by `tools/build.py`) instead of the Webflow export. It already has everything in steps 4–6.

## 7. Issues caused by Webflow (not by the build)

- The API does not write `img` width/height or `srcset`. The first hero image works around it with a `<picture>` (DOM elements `picture` + `source`, media `(max-aspect-ratio: 9/16)`) that serves the portrait crop to phones.
- `<button>` saved as a Link block; `id` saved as a custom attribute; `data-wf-asset` dropped.
- Old tag styles (`p` 14px/300, `blockquote` border, `body` letter-spacing) overrode the design → reset to tokens.
- `webflow.css` base styles (`blockquote`, `label{font-weight:bold}`) → neutralised; the bold label is visually hidden only.
- The 2 old Interactions made Webflow inject GSAP 3.15 + ScrollTrigger. Deleted on 2026-12-18; the site has no Interactions now.
- `*.webflow.io` serves `robots.txt` `Disallow: /` → Lighthouse SEO shows 69 on staging. Correct for staging; not an issue on the final domain.
- The API lists no 404 utility page, but a page created with slug `404` is served for every unknown URL (done 2026-12-22, page `6b2a1ccae6a9c3eea27b87b4`).
- Probe findings: sending a style's CSS twice creates `name-1` duplicates; a custom property in CSS creates a Variable; `border: 0` dropped; `50% 0` saved as `50%0`; `var()` inside `calc()` inlined.

## 8. Bugs in the design that the build fixes

- Burger bars sat on a half pixel (one bar looked thinner) → whole-pixel positions.
- Method card CTA clipped at 769–1230px → card grows outwards (approved), 2 balanced lines at 768–991px.
- Mobile menu clipped to 77px after scroll (header transform) → `.mobile-nav` is a sibling of the header.
- Method pin caused a 0.2 layout shift on load → pinned layout from first paint (`is-pin-ready`).
- Site tour photo change (our first port, not the design): places swapped with `display`, so each change showed an empty dark frame before the new photo → stacked crossfade, as the design does.
- Method: the helix disappeared under the new step while its circle opened (step layers not isolated) → step layers in their own stacking context, as in the design.

## 9. Manual steps for the account owner

- [ ] Upload favicon and webclip (Site settings → General) from `public/`.
- [ ] Set timezone to Asia/Dubai (Site settings → General).
- [ ] Before launch: replace the 7 sample courses (CMS "Courses") and the example credentials of all Team Members; delete the "Sample Profile" member.
- [ ] Delete the CMS collections listed in `docs/cleanup-list.md` (no API for it).

## 10. Pending client data

- Final domain (with or without www).
- Organization details not in the design: LinkedIn, email, phone, logo URL on the final host.
- 3D virtual tour URL (now `#`).
- Newsletter provider and endpoint.
- Copy question: "What it lacked was implementation." (Home intro).
- Copy question (optional): a shorter Method CTA than "Explore Talent & Capability Development" would fit one line on tablets.

## 11. Links to pages not built yet

They use their future URLs and 404 on staging until those pages are approved and built (28 paths, from the header, footer and page links):

`/accelerator`, `/agri-robotics-ai`, `/agricultural-challenges`, `/analytical-services`, `/ar`, `/arc-gen`, `/centres-of-excellence`, `/contact`, `/controlled-environment-agriculture`, `/crop-diversification`, `/enquire`, `/facility-management`, `/faq`, `/farm-innovation-fund`, `/incubation`, `/innovation-venture-platforms`, `/io-sense`, `/local-talent-development`, `/news`, `/news/foodtech-challenge-winners`, `/precision-breeding`, `/privacy`, `/program-management`, `/rd-trials`, `/research-science`, `/soil-water-research`, `/technology-services`, `/terms`. Plus the 7 course pages `/courses/<slug>` linked from iO Academy.
