# Silal iO — Home + About: pre-build analysis (Step 1–2)

Date: 18 Dec 2026. Status: **waiting for approval. Nothing has been changed in Webflow.**

## 1. Connection

| | |
|---|---|
| Webflow site | **silal-io** (short name `silal-innovation-oasis`) |
| Site ID | **6af6abc2f949633d954e70a8** |
| Workspace | 623203a110e7d1615fac991d |
| Staging | https://silal-innovation-oasis.webflow.io |
| Custom domains | none (so a publish can only reach staging) |
| Sites visible to this token | 1 (Silal only; Koi Studios is not reachable from this connection) |

## 2. Sources and comparison

- Artifact `NBsT2E9q7vea1up7eKp98n` (live version `1797562471-bed7`): 366 files.
- Zip `silal-io-home-about-team-ecosystem.zip`: 112 files (unzipped to its own scratch folder).
- **Result: no differences.** Every one of the 111 files in both is byte-identical (sha256), including `index.html` and `about.html`. The zip has one extra file, `README.txt`. The artifact has 255 more files (other pages, out of scope).
- Extra reference used (artifact only, not in the zip): `design-system.html`, the client's own token/component sheet. It is the source of the tokens below.

## 3. Section inventory

Brand on the page is **Innovation Oasis (iO), part of Silal**, not "Silal" alone.

### Shared: header (both pages)
- Utility bar: tagline "Advancing Agri-food Systems", links News, Contact, language toggle "عربي".
- Main bar: logo lockup (iO wordmark endorsed, "Part of Silal"), 6 nav items, each with a mega-dropdown (overview + sub-pages with one-line descriptions), "Enquire" primary button with arrow.
- States: transparent over the Home hero, solid white (94%) after scroll; nav hover; active page (`aria-current`, About underlined on About); dropdown open; dropdown edge-fitting script; mobile menu with grouped accordions ("Overview" entries), focus states.
- Height 102 px at 1440 (114 px variable), 77 px under 640.

### Shared: footer (both pages)
- Newsletter block "Stay close to the work" + email field + round submit button.
- 3 link columns: Explore (6), Resources (Content Library, FAQs), Connect (Contact, Enquire, LinkedIn ↗).
- Brand block: large iO mark + bilingual wordmark, "Part of Silal"; vertical hairline.
- Bottom: io-silal.ae, bilingual address, © 2026 Silal, Terms of Use, Privacy, **Design system (internal link: drop)**.

### Home (`index.html`), top to bottom
1. **Hero** (100vh, dark): 4-photo crossfade slideshow (Entrance, Greenhouses, Laboratories, Controlled environment; 6 s), eyebrow "Innovation Oasis", **H1** "Accelerating the Future of Food Security", 2 lines of lead text. Header overlays it.
2. **Intro** (white): large statement (2 lines), body paragraph, a stray line "What it lacked was implementation." (looks orphaned, see questions), "About iO" button, 4 stats with count-up (2020 Silal was established / 2025 iO Official Inauguration / 34 hectare parcel… / 37+ strategic partners).
3. **The Innovation Oasis Method** (pinned "curtain", ~6× screen height): 3D helix (three.js + 2.2 MB GLB) turning with scroll, circle reveal on a blurred photo per step, 5 step cards alternating left/right (image, H3, body, bold tagline, button): Research & Science · Innovation & Venture Platforms · Technology & Services · Centres of Excellence · Talent & Future Capability.
4. **World map** (white): H2 "Conditions once considered unique to the UAE…", dot-grid world map whose arid dots light up outward from the UAE on scroll, legend, 4 filter chips (Heat / Water scarcity / Salinity / Soil quality) with selected state and per-pressure colour ramp.
5. **Why here? / The Arid Advantage** (split: photo left, deep green panel right): eyebrow, H2, 2-line statement, 3 paragraphs, closing line, quote "If it works here, it can work anywhere." Line reveals as it scrolls.
6. **The Site** (pinned, ~6 screens): left: photo slideshow (prev/next arrows, thumbnails), "01 / 07", H3 place title, text, "At a glance" facts list, "Open the 3D virtual tour" button, 7 numbered tabs with progress line; right: 3D site model (three.js) whose camera flies to each place as you scroll; clicking a place opens a full-screen photo gallery (`#siteGal`, dialog with prev/next/close). Small screens: no pin, tabs fly the camera.
7. **Our partners**: eyebrow, "See our ecosystem" link, logo strip (7 logos in a bordered row; 18 logo files exist). Review toggle offers Strip / Cards / Grouped.
8. **Latest release**: eyebrow + date, framed photo with corner marks and "FIG. 01" caption, date + category, H2 title, excerpt, "Read the release" link.
- Hidden leftovers in the markup (not shown): old Site variations A/B, a Home journey, a hidden partners block. Not built.
- Review-only UI (not built): the partners "Layout" switcher.

### About (`about.html`), top to bottom
1. **Part of Silal Group** (white, no photo hero): eyebrow, H2 "iO is part of **Silal.**" (Silal in IO Blue), 2 cards side by side: iO card (logo, "34 hectares of state-of-the-art facility", H3 "Innovation Oasis (iO)", 2 paragraphs) and Silal card (logo, "2020 established", H3 "Silal", 2 paragraphs); link "Meet Silal's sister companies in our ecosystem". Review toggle "With L'IMAD / Silal only" (Silal only is on).
2. **Our Story** (white, ~2.6 screens): sticky left column (eyebrow, H2 "An Oasis Built for What's Next", reading-progress line), right column long-form story with images (large photo, 2 offset photos), closing lines.
3. **Vision & Mission** (full-bleed greenhouse photo, dark overlay): two columns, eyebrow + large statement each. Photo drifts (parallax).
4. **The Principles That Guide Us**: 5 numbered columns (01–05) with top rule, H3, short text.
5. **Our Journey** (light grey, pinned ~4 screens): eyebrow, year tabs (2021, Late 2021, 2022, 2022, 2023, 2024, 2025, 2030 Vision), prev/next buttons, left photo + "Milestone 01 / 08" + big odometer year, right a horizontal track of 8 milestones (year, H3, text) with a progress line and dots; scroll drives the active milestone; tabs and arrows jump.
6. **Our Ecosystem teaser**: eyebrow, H2 "Food security cannot be solved in silos.", text, "Explore our ecosystem" button.
- **No H1 on About** (see questions).

## 4. Design tokens (proposed Webflow Variables)

Source: `design-system.html` + the CSS custom properties in the artifact. Proposed names follow the token style you gave.

**Colour**
| Variable | Value | Use |
|---|---|---|
| color-brand (IO Blue) | #3CA7D2 | accents, rules, icons, fills |
| color-brand-ink (IO Ink) | #1A6F96 | links, small blue text, solid blue backgrounds |
| color-brand-ink-hover | #0F3F57 | primary button hover |
| color-text (Charcoal) | #595453 | headings, body |
| color-text-muted (Grey) | #7F8284 | secondary text (contrast issue, see questions) |
| color-text-muted-strong | #6E7173 | grey ink used in some blocks |
| color-surface | #FFFFFF | page, cards |
| color-surface-alt (Light) | #F1F1F1 | section backgrounds, form panels |
| color-surface-dark | #1F1F1E | hero underlay |
| color-surface-green | #0D3B26 | "Why here" panel |
| color-line | rgba(89,84,83,.16) | hairlines, borders |
| color-line-inverse | rgba(255,255,255,.2) | hairlines on dark |
| color-accent-green / -green-dark / -lime / -orange / -pink | #00A16B / #015825 / #70B62B / #F08104 / #E94492 | accents only, never text |
| color-map-heat / -water / -salinity / -soil / -uae / -no-data | #A85500 / #156A96 / #0E6F73 / #0B6B4D / #E0582F / #DCDCDC | map only |
| color-site-ground | #EFE7DC | 3D site ground |

**Type** (Readex Pro; weights used: 300, 400, 500, 600). Fluid sizes as in the artifact:
| Variable | Value | Design-system px (at 1728) |
|---|---|---|
| font-family-base | "Readex Pro", Arial, sans-serif | |
| text-display | clamp(2.5rem, 3.9vw, 4.5rem) | 68–84 / 300 |
| text-h2 | clamp(2rem, 2.45vw, 2.875rem) | 42 / 300 |
| text-h3 | clamp(1.375rem, 1.55vw, 1.75rem) | 28–38 / 300–400 |
| text-statement | clamp(1.5rem, 1.9vw, 2.125rem) | 300 |
| text-lead | clamp(1.125rem, 1.2vw, 1.3125rem) | 20 / 300 |
| text-body | clamp(1rem, .95vw, 1.0625rem) | 16 / 400 |
| text-sm | 0.875rem | 14 / 400 |
| text-label | 0.75rem, weight 500, uppercase, letter-spacing .1em | 12 / 500 |
| line-height-tight / -heading / -body | 1.05 / 1.12 / 1.65 | |

**Spacing** (design system steps): space-5 … space-160 = 5, 10, 20, 30, 40, 50, 60, 80, 100, 120, 160 px (as rem). Plus fluid:
- space-section: clamp(96px, 9vw, 176px) (top/bottom of sections)
- space-gutter: clamp(20px, 4vw, 64px) (page side margin)
- space-col-gap: clamp(16px, 1.8vw, 32px)
- space-stack: 20px (eyebrow → heading)

**Radius**: radius-xs 4px, radius-md 12px, radius-full 999px (rule: square corners by default).
**Shadows** (few, only floating UI): shadow-float 0 24px 48px -16px rgba(40,36,35,.22), shadow-card 0 6px 16px -12px rgba(40,36,35,.25).
**Layout**: container-max 1560px (content), container-wide 1920px, header-height 114px / 77px mobile.
**Motion**: ease-out cubic-bezier(.22,.8,.2,1), ease-slow cubic-bezier(.16,1,.3,1), ease-curtain cubic-bezier(.87,0,.13,1).
**Breakpoints**: the artifact uses 1024 / 900 / 720 / 640 (+ several one-offs). Webflow uses 991 / 767 / 479. Plan: map to Webflow's, check just below each.

## 5. Repeated patterns → Components / shared classes

| Pattern | Plan |
|---|---|
| Header + mega-dropdowns + mobile menu | Component `nav` |
| Footer + newsletter | Component `footer` |
| Button: primary, ghost, secondary (white on blue), ghost-light, tertiary (text + arrow), tertiary-light; desktop 40 px / mobile 36 px; states default, hover, focus, active, disabled (40%), loading | `button` + `button--*` combos (Component with variant prop) |
| Eyebrow (label + short blue line) + heading + optional side text/CTA | Component `section-header` |
| Stat (number + label, count-up) | `stat` |
| Card (image, title, text, link) — method step, iO/Silal cards | `card`, `card--*` |
| Numbered column (principles) / numbered row | `card--numbered` |
| Framed figure (corner marks + caption) | `figure` |
| Logo strip | `logo-strip` |
| Tabs/steps with progress line (site places, journey years) | `stepper` |
| Section wrapper: `section` > `container` > content | utilities `section`, `container`, `grid`, `stack`, `visually-hidden` |

## 6. Animations

The artifact uses **GSAP 3.13 + ScrollTrigger + SplitText**, **Lenis 1.3.4** smooth scroll, a **custom three.js bundle** (~705 KB) and a **2.2 MB helix model**, all from jsDelivr / inline. No Webflow Interactions.

| # | Animation | Trigger | Timing / easing | Lib |
|---|---|---|---|---|
| 1 | Smooth scroll | always (off for reduced motion) | duration 1.15, easeOutQuart, touch ×1.4 | Lenis, on the GSAP ticker |
| 2 | Header transparent → solid | scroll past hero | CSS transition | vanilla |
| 3 | Hero slideshow crossfade | load, every 6 s | CSS | vanilla |
| 4 | Line reveal ("Copy"): lines masked, y 100% → 0 | load (hero), scroll in (start top 75–90%), once | 1.0–1.1 s, stagger .1, power3.out | GSAP + SplitText |
| 5 | Stat count-up | in view, once | ~1.6 s | vanilla + IO |
| 6 | Helix: model turns with scroll, rung highlight, card swap, circle reveal on photo | pinned scroll (scrub) | per-step hold + transition | three.js + GSAP |
| 7 | World map dots light up outward from UAE; chip filter recolours | scroll in; click | ~0.9 s | vanilla |
| 8 | Site model camera flies between 7 places; card text replays; slideshow; gallery dialog | pinned scroll; tab/arrow click | ~1 s | three.js + GSAP |
| 9 | Photo mask reveal clip-path inset(100% 0 0 0) → 0 | scroll in, once | 1.2–1.4 s, expo.out | GSAP |
| 10 | Photo drift / parallax inside frame | scroll (scrub) | linear | GSAP |
| 11 | Stagger list (principles) yPercent 18 + clip | scroll in, once | 1.2 s, stagger .12, expo.out | GSAP |
| 12 | Section-label hairline draws in | scroll in | expo.inOut | GSAP |
| 13 | Simple fade-up 14 px | scroll in, once | 500 ms | vanilla + IO |
| 14 | Story reading-progress line (About) | scroll | scrub | vanilla |
| 15 | Journey: pinned track, active milestone, odometer year roll, progress line | pinned scroll; tabs; arrows | power3 / ease-curtain | GSAP |
| 16 | Hover states (buttons fill, arrow nudge, links underline) | hover/focus | ~200–420 ms | CSS |
| 17 | Mobile menu open/close, accordions | click | cubic-bezier(.32,.72,0,1) | vanilla |

Plan (after your OK): one `silal-motion.js` (deferred), `data-anim="…"` driven, one function per type, CSS-first visible state (content visible if JS fails), reduced-motion respected, transform/opacity only. The 3D parts are separate lazy modules loaded only when their section is near.

## 7. Content model (Strapi)

### Shared components
- `shared.seo`: metaTitle, metaDescription, canonicalURL, ogTitle, ogDescription, ogImage (media 1200×630), noIndex (bool), structuredData (JSON).
- `shared.link`: label, url, isExternal, variant (enum: primary, ghost, secondary, ghost-light, tertiary).
- `shared.media`: image (media), alt (text). Width/height come from the media.
- `shared.section-header`: eyebrow, heading, intro (text), cta (`shared.link`).
- `shared.stat`: value (number), prefix, suffix (e.g. "+"), label.
- `shared.card`: image, title, body (rich text), tagline, cta.

### Single types
- **global**: header (tagline, utilityLinks[], navGroups[] {label, url, description, items[] {label, url, description}}, enquireCta), footer (newsletter {title, text, placeholder, buttonLabel, formAction}, linkColumns[] {title, links[]}, domain, addressAr, addressEn, copyright, legalLinks[]), organisation (name, alternateName, logo, sameAs[], email, phone, address) for JSON-LD.
- **home-page**: seo; hero {eyebrow, title, lead, slides[] `shared.media`}; intro {statement, body, cta, stats[] `shared.stat`}; method {title, steps[] → method-step}; map {heading, legendNote, pressures[] {label, key, color}}; why {eyebrow, title, statement, body (rich text), closing, quote, image}; site {places[] → site-place, tourCta}; partners {eyebrow, cta, partners[] → partner}; latestRelease → news (relation, or "latest" auto).
- **about-page**: seo; group {eyebrow, title, highlight, cards[2] {logo, stat value, stat label, title, body}, link}; story {eyebrow, title, blocks[] (dynamic zone: paragraph, image, image-pair, pull line)}; visionMission {image, vision {eyebrow, text}, mission {eyebrow, text}}; principles {eyebrow, items[] {title, body}}; journey {eyebrow, milestones[] → milestone}; ecosystemTeaser `shared.section-header`.

### Collections
- **method-step**: title, body (rich text), tagline, cta, image, backgroundImage, side (left/right), order.
- **site-place**: title, number, body, facts[], related[] (links), photos[] (media), modelKey (camera stop), order.
- **milestone**: yearLabel, title, body, image, order.
- **partner**: name, logo, url, group (category), order.
- **news**: title, slug, date, category, excerpt, image, caption, body (used by "Latest release").
- **principle** (or a repeatable component): title, body, order.

`data-cms` keys will mirror these paths, for example `home.hero.title`, `home.intro.stats[].value`, `about.journey.milestones[].title`. Repeatables get `data-cms-list="home.intro.stats"` on the wrapper and `data-cms-item` on the item template.

## 8. Current Webflow site (read only, nothing changed)

| Area | What exists | Reuse / conflict |
|---|---|---|
| Pages | Home (/), 401, 3 CMS templates (News, Site Places, Method Steps). **No About page.** No folders. | About must be created. |
| Home content | An **earlier build** of this design (last edit 16 Dec, published 11 Dec): hero, intro, helix curtain, map, why, site, press, footer. No header/nav, no H1 on staging, title "silal-io". | Conflicts with the BEM rule and the no-CMS rule. Needs a decision (Q1). |
| Classes | 434 classes (52 combos): Client-First utilities (`padding-*`, `margin-*`, `fs-styleguide_*`, `text-*`), `io-*` (110), `hp-*`, `nav_*`. | Naming conflicts with BEM. Not reusable as-is. |
| Variables | 1 collection "Base collection", 12 colours (Black #121212, Blue #1A6F96, White Smoke #EAEAEA, text-black-secondary #6E7173, White, Green Yellow #C6FB50, Map / No data, Low, Medium, High, UAE, Site / Ground). | Values partly reusable; names must change to token style; Black and Green Yellow are not in the design system. |
| Components | News Feature, Method Step, Site Place, Site Place Card, Method Step Card. All built to bind to Webflow CMS. | Conflict with the no-CMS rule. |
| CMS | Method Steps, Site Places, News collections. | Not to be used. |
| Interactions | 2 Webflow Interactions: "Button Hover" (site-wide), "Hero Text Scroll" (Home). | Must go (rule: no Webflow Interactions). |
| Custom code | Site head: Lenis CSS. Site footer: Lenis **1.0.23** loader from the old studio-freight GitHub path. No registered scripts. Home page code empty. | Conflicts with the artifact's Lenis 1.3.4; two Lenis copies would fight. Needs replacing (I will re-read before any save and only change my own marked block). |
| Fonts | Readex Pro uploaded as **TTF**, 6 weights (200, 300, 400, 500, 600, 700). | Only 300–600 are used. TTF is heavy; WOFF2 subset recommended. |
| Assets | 22 (hero PNG 2.2 MB, some helix/press WebPs, logo SVGs, Client-First leftovers). | Logo SVGs and a few WebPs reusable; leftovers to clean. |
| SEO | No titles, descriptions, OG, schema anywhere. Timezone America/Chicago. | All to be set. |

## 9. Risks to flag now
1. **Performance vs 3D**: Home loads ~705 KB of three.js plus a 2.2 MB model (base64 in the artifact). Lazy-loading keeps LCP safe, but on mobile Lighthouse (slow 4G, 4× CPU) Performance ≥ 90 is at risk because the helix sits right below the intro. Options in Q5.
2. **Contrast (WCAG AA)**: Grey #7F8284 on white is 3.87:1 and on #F1F1F1 3.42:1 (needs 4.5). IO Blue #3CA7D2 as text on white is 2.75:1 (used for "Silal." headline, numbers 01–05, odometer digits). White on IO Blue is 2.75:1. Fixing these changes colours (Q6).
3. **Webflow custom-code limits**: the three.js bundle and the model cannot live in a custom-code field (50k chars) and Webflow assets do not accept .js/.glb. They need an external host (Q4).
4. **Links to pages not built yet** (Research, IVP, Centres, Tech, Academy, News, Contact, Enquire, Content Library, FAQs, Terms, Privacy, Ecosystem) would 404 on staging (Q8).
