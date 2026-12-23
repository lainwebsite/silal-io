# Handoff: Silal Innovation Oasis (iO) website

Updated 2026-12-23 for a new Claude chat or account that starts with no history.
Read in this order: this file, `CLAUDE.md` (rules, every decision, change log), `docs/handover.md` (technical note for the client's developers).

## 1. The goal

Website for Innovation Oasis (iO), part of Silal. Built in Webflow so the user and client can preview it on staging; later it is exported, hosted elsewhere and connected to Strapi. So every page must be:

- **Webflow-native first.** If the Style panel can hold a value, it goes there (classes, breakpoints, Variables). Custom code only for what Webflow cannot hold (pseudo-elements, `is-*` state rules, hover-gated rules, keyframes, small scripts). The user has asked this many times.
- **Built section by section**, with a clear class hierarchy (see section 5).
- **BEM**, tokens as Webflow Variables, own motion JS (`motion.js`, GSAP), no Webflow Interactions, no Webflow forms. Webflow CMS only for Team Members (user's choice).
- Static-export safe, with `data-cms` hooks for Strapi and `data-anim` hooks for motion.

## 2. Where things are

| What | Where |
|---|---|
| Repo | `lainwebsite/silal-io` (public). Work branches `build/*`. **Latest work = `build/team`** (it contains `build/home-about` + Team). `main` and all other non-`build/*` branches are the client's Next.js prototype: never touch, never merge either way. Keep `vercel.json`. |
| Webflow site | `Internal silal-io`, ID `6b28ece490b1ad214da5015c`. Never touch any other site (old client site `6af6abc2f949633d954e70a8`, Koi Studios, Impex, ELLEN-LAIN…). |
| Staging | https://silal-innovation-oasis.webflow.io (no custom domain; publish only there) |
| Pages | Home `6b28ece490b1ad214da5014e`, About `6b28ece490b1ad214da50153`, Our Ecosystem `6b2a0fd7cfd10b404d8ba3e4`, 404 `6b2a1ccae6a9c3eea27b87b4`, Team `6b2a27bf32ef23b33f1782fe`, Team detail template `6b2a27ba63f714c80167554c` (`/team/[slug]`) |
| CMS | collection "Team Members" `6b2a27ba63f714c801675546` (10 people + "Sample Profile") |
| Design sources | Figma file `tLwjBWOwhQ9S7FP7kYavDL` (Silal iO - Internal New; node ids per page in `CLAUDE.md`), live prototype https://silal-io.vercel.app/full-site/…, artifact zip `design-source/silal-io-home-about-team-ecosystem.zip` (copy and assets) |
| Assets (3D, map data, motion.js) | public repo `lainwebsite/silal-io-assets`, served by jsDelivr. Tag pushes are refused by the cloud proxy (403), so commits go to its branch `build/hero-motion` and jsDelivr is pinned to a **commit**. Live: site footer motion.js = commit `31f2ee0` (teamTabs); site head `assetBase` still `@9a1cf0a` (3D/data files identical). |

## 3. State on 2026-12-23

Built and published to webflow.io, each checked against the local build at 1920/1440/768/390 (equal heights, 0 console errors):

- **Home, About**: full build, 3D helix, map, site tour, hero reveal = artifact.
- **Our Ecosystem**: scroll stage scene, partners grid 4/3/1 columns.
- **404**: Figma "404 - Var 3".
- **Global**: header, mobile menu (open menu = closed header, 46px logo), desktop + mobile footer (Figma 133:23497).
- **Team** (Figma 1:6570, two sections) + **Team detail** (CMS template, Rich Text credentials, example data).

Most recent work (2026-12-22/23, branch `build/team`):
1. Designer looked broken: every single-column grid now has `grid-template-columns: 1fr` in the Style panel (Designer draws a grid without columns as 2 columns).
2. `go-link` underline at the bottom like Vercel (longhand `background-position: 0px 100%`).
3. Mobile header logo 46px; open menu top bar = closed header.
4. Team leader on ≤991: photo above the blue quote line.
5. Team department tabs: tablet = 4 tiles in a row; phone = one row that swipes (44% tiles, scroll-snap); active tile = blue 2px top line + light blue wash. Tab links `href="#"` (Webflow's anchor scroll made the page jump). A small tap script in the Team page head slides a cut-off tab into view.

## 4. What is left

Waiting for the user:
- Delete the CMS item "Sample Profile" now or keep it for client review.
- Team card links → "Current Team Member": the API cannot set it (Designer only, 6 links), or use a URL-field workaround.
- Conditional Visibility on the 5 credential placeholders (user does it in the Designer).
- Merge `build/team` into `build/home-about` (ask first).
- Sign-off on staging; Lighthouse decisions in `CLAUDE.md` (Home H1 reveal, About dimmed milestones).

Technical debt, do at the next full site-code save (`tools/webflow-site-code.py`):
- Move the page-head `<style>` blocks of Ecosystem, Team and Team detail into the site head, then delete them from the page heads.
- Move the Team tab tap script into `motion.js` (teamTabs) and deploy motion.js; `assetBase` → newest assets commit.

Before launch (handover list): replace or clear all EXAMPLE credentials on the 10 members, delete "Sample Profile", CMS card role typo "Inovation Manager" (Ali; client copy, ask), favicon/webclip and timezone Asia/Dubai (manual in Webflow), `docs/cleanup-list.md` (old classes/collections, after sign-off), pending client data (domain, Organization details, 3D tour URL, newsletter endpoint, copy questions).

Not built yet (wait for the user): every other page. Links to them use their future URLs.

## 5. How to build: section by section

One page = a stack of sections. Build and finish one section before the next:

1. **Read the design** for that section only (Figma node → `get_design_context` + screenshot; Vercel/artifact for copy and motion). Ask when the design is unclear. Never guess, never edit client copy.
2. **Name the block.** The section root is `section.<block>` (plus utility `section`), inside it `div.container`, then `<block>__<element>` children. Modifiers are combo classes (`button button--ghost`), states are `is-*`, hooks are `data-anim` / `data-cms`. One level of BEM only (`block__element`, never `block__element__sub`); a nested component gets its own block name (`team-dep`, `team-card`). Reuse global utilities (`section`, `container`, `grid`, `stack`, `visually-hidden`, `eyebrow`, `button`, `go-link`) before making a new class.
3. **Write it in `src/`** (page body file + `src/css/site.css`), tokens only (`var(--space-…)`, `var(--color-…)`).
4. **Put it in Webflow** with the Style panel:
   - styles via the connector (`update_style` with `breakpoint_id` main/medium/small/tiny), values linked to Variables;
   - `0px` never `0`; explicit `grid-template-columns` on every grid; longhand background properties;
   - check the style afterwards: nothing may land in "Custom properties".
   - Only what `tools/split-css.py` sends to `dist/css/global.css` may become custom code (page head now, site head later).
5. **Verify** on staging against local (`compare.js`), with screenshots at 390/768/1440, then move on.
6. **Record** a dated line under Decisions / Change log in `CLAUDE.md`, commit, push.

## 6. Webflow connector: traps found so far

- whtml: send each style's CSS only once (else `name-1` duplicates); a custom property in whtml CSS creates a Variable; `border: 0` is dropped; `50% 0` becomes `50%0`; `var()` inside `calc()` is inlined.
- `background` shorthand loses its position → use longhand.
- A grid without columns looks like 2 columns in the Designer.
- `href` is reserved: change a link with `set_link`; `query_elements` may show the old href until publish, so check the published HTML.
- Webflow turns `<button>` into a Link and drops empty `<svg>`.
- `<span>` from whtml cannot bind CMS text (use a DOM span); Rich Text binds with key `richText`.
- Not possible through the API (Designer only): Conditional Visibility, Collection List link "Current item", favicon, timezone, deleting CMS collections.
- Deleting a Collection List's empty state deletes the whole list.
- A page with slug `404` is served for every unknown URL.
- Publish: `publish_site {site_id, customDomains: [], publishToWebflowSubdomain: true}`, at most once a minute.
- Custom code (site or page, head or footer) is replaced as a whole: **re-read it right before saving, only add to it.**
- Back up the site (`data_site_backups_tool`) before big changes. Newest backups: Team `6b2a25e573b34a0825280a07`, 404 `6b2a1ca29944b3d134c17ed6`, footer `6b2a17ed9944b3d134c15103`, Ecosystem `6b2a00a674bb5896ae5c84e0`.

## 7. Tools and checks

```bash
python3 tools/build.py && python3 tools/webflow-payload.py && python3 tools/split-css.py
```

- `dist/` = local build (not committed). `build/webflow/*.json` = whtml payloads, `build/webflow/page-head-*.html` = page head code (kept in sync by hand with what is live).
- `tools/team_render.py` writes the Team markup.
- `tools/webflow-site-code.py` writes the site head/footer. Before running it: `src/js/motion.js` must equal the deployed assets commit, or its byte check fails.

Checks (Chrome at `/usr/bin/google-chrome` in the cloud; Playwright from `npm --prefix tools/qa install`):

```bash
python3 -I tools/qa/serve.py dist
```

```bash
PAGES=home,about,ecosystem,team,member CHROME_PATH=/usr/bin/google-chrome node tools/qa/compare.js out.json
```

Known compare diffs (fine): hidden newsletter label; Team/member `ul/li` vs CMS divs; `team-card__link#8` (Ali's role filled in the CMS); member pages taller on staging (example credentials only in the CMS).

Also `tools/qa/runtime.js` (3D, map, tour, menu, errors), `tools/qa/heroload.js` (hero first load), `tools/qa/lighthouse-median.py`.

Cloud network: jsDelivr `/gh/` may answer 429; then check bytes against raw.githubusercontent.com.

## 8. Rules

- Publish to `*.webflow.io` only; never a custom domain.
- Only site `6b28ece490b1ad214da5015c`; only `build/*` branches of `lainwebsite/silal-io`.
- No new third-party scripts, no design change to gain a Lighthouse score, no client copy change without the user's yes.
- Public repo: no secrets, tokens or private emails.
- Never say "done" without real test output.
- The user writes Indonesian and wants short, direct answers.
