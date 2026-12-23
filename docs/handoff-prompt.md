You are continuing a client website in Webflow: Silal Innovation Oasis (iO). Earlier chats already built most of it. Before doing anything, read `CLAUDE.md` and `docs/claude-handoff.md` in this repo and follow them in every session. If anything is unclear, ask me first; don't guess. Answer me in Indonesian, short and direct.

## Project facts (already known: confirm them, don't ask again)
- Client / project: Innovation Oasis (iO), part of Silal.
- Repo: `lainwebsite/silal-io` (public). Latest work is on branch `build/team`; work only on `build/*` branches. `main` and every other branch are the client's Next.js prototype: never change or merge them. Keep `vercel.json`.
- Webflow site: `Internal silal-io`, ID `6b28ece490b1ad214da5015c`. Staging: https://silal-innovation-oasis.webflow.io
- Design source: Figma file `tLwjBWOwhQ9S7FP7kYavDL` (Silal iO - Internal New). Reference build: https://silal-io.vercel.app/full-site/… . Copy and assets: artifact zip in `design-source/`.
- Final domain: not confirmed. Placeholder `https://io-silal.ae` lives in one config value. Not connected until I say so.
- Built so far: Home, About, Our Ecosystem, 404, Team, and Team detail (Webflow CMS "Team Members"), plus the global header, mobile menu and footer. All are on staging.
- First task: the audit in "First job" below, then the page or section I name at the end of this prompt.

The Webflow workspace is shared with other projects:
- Work only on site `6b28ece490b1ad214da5015c`, and confirm it at the start of every session.
- Never touch, publish or share libraries from other sites (old client site `6af6abc2f949633d954e70a8`, Koi Studios, Impex, ELLEN-LAIN…).

## What the site already has (build on it, don't duplicate it)
- **Naming: BEM, not Client First.** The whole site uses BEM, and new work keeps it so the system stays one:
  - Blocks are `team`, `team-dep`, `go-link`; elements are `team-dep__button`; modifiers are combo classes (`button button--ghost`).
  - States are `is-*`. Hooks are `data-anim` / `data-cms`.
  - Utilities: `section`, `container`, `grid`, `stack`, `visually-hidden`, `eyebrow`, `button`, `go-link`, `text-body`, `text-lead`, `text-small`.
  - Decided (2026-12-23): Silal stays BEM, no Client First migration. The site is exported to Strapi later, and the next developers are not Webflow-only.
- **Tokens:** 109+ Webflow Variables in the Base collection, with plain CSS names (`--color-primary`, `--space-md`, `--text-h2`). Source list: the `:root` block of `src/css/site.css`.
- **Breakpoints:** main >991, medium ≤991, small ≤767, tiny ≤478.
- **Motion:**
  - Our own `motion.js` (repo `lainwebsite/silal-io-assets`, jsDelivr pinned to a commit) with GSAP 3.13.0, ScrollTrigger, SplitText and Lenis 1.3.4, loaded in the site footer with SRI.
  - There is one Lenis instance, driven by the GSAP ticker, with `lenis.on('scroll', ScrollTrigger.update)`.
  - `scrollTo` goes through Lenis. Menus call `lenis.stop()` / `start()`.
  - On touch devices scrolling is native. With reduced motion there is no Lenis.
  - Never add a second instance or another smooth-scroll library.
- **No Webflow Interactions.** No Webflow forms (newsletter is markup + JS handler, endpoint pending).

## Safety
- Publish to the webflow.io staging subdomain only (`customDomains: []`). Custom domain, plan, transfer, Search Console and anything client-facing wait for my explicit go-ahead.
- Never submit live forms. Never print tokens or secrets. Never commit them: the repo is public.
- Before bulk changes (CMS, styles, redirects, SEO), back up the site with the connector and log the backup id in `CLAUDE.md`.
- Site and page custom code is replaced as a whole on save. Re-read the live code right before every save and only add to it. If it differs from the last build in `build/webflow/`, stop and ask me.

## Build principles
1. **Webflow utilities first, custom code last.** Every value the Style panel can hold goes there, linked to a Variable:
   - Never leave a value in "Custom properties": write `0px`, not `0`, and use longhand background.
   - Give every grid an explicit `grid-template-columns`.
   - Custom code only for what Webflow can't hold: pseudo-elements, `is-*` state rules, hover inside `@media (hover: hover)`, keyframes and small scripts. It goes in the page head for now, and in the site head at the next full site-code save.
   - Text, images and links never live inside custom code.
2. **Work section by section.** Finish one section completely before starting the next: design → `src/` → Webflow → verify → log.
   - Structure of a section, like the reference project https://with-jamie.webflow.io:
     ```
     section.section.<block>        Navigator: "<Page> · <Section>"
       div.container                gutter + max width (utility)
         div.<block>__layout        the section's own flex/grid, gap = space Variable
           <block>__header / __list / __card / __media …
     ```
   - Each section owns one block name. Children are `<block>__<element>`, one level only. A repeated thing inside gets its own block (`team-card`, `team-dep`).
   - No `wrapper`, `text`, `div-block-2` or other generic names.
3. **Rename layers.** Give every section, layout wrapper, CMS list and unnamed DOM node a readable Navigator name with `set_display_name`, for example "Team · Leadership", "Team · Leadership · Photo". Elements whose class already says what they are can keep their automatic name.
4. **Gap, not margins.**
   - Space between siblings comes from `gap` (row-gap / column-gap) on the parent flex/grid, using a `--space-*` Variable.
   - No `margin-top` on children for rhythm. Section padding uses the section spacing Variables.
   - If no token fits, use the nearest one and tell me; don't invent a raw value.
5. **Font size from the type scale.**
   - **Main scale** (use these first). All are Webflow Variables; the sizes are fluid `clamp()` from phone to 1440+:

     | Token | Size | Use for |
     |---|---|---|
     | `--text-display` | 40–72px | hero / page H1 |
     | `--text-page-title` | 34–58px | inner page titles |
     | `--text-h2` | 32–46px | section titles |
     | `--text-h3` | 22–28px | card / block titles |
     | `--text-lead` | 18–21px | intro paragraphs |
     | `--text-body` | 16–17px | body text |
     | `--text-body-sm` | 15–17px | secondary text |
     | `--text-ui` | 15px | buttons, nav |
     | `--text-sm` | 14px | meta, captions |
     | `--text-xs` | 13px | small meta |
     | `--text-label` | 12px | eyebrow labels (uppercase) |

   - **One-off tokens** exist from the artifact: `feature`, `quote`, `quote-sm`, `cta`, `statement`, `statement-lg`, `map-statement*`, `mission`, `card-title`, `h2-light`, `dep`, `lead-lg`, `stat`, `milestone*`, `odo`, `2xs`, `3xs`. Keep them where they are used now. Don't use them for new work, and list them in the audit with the main-scale step each could become.
   - **Where it goes:**
     - Set the size on the heading tag or a type utility (`text-body`, `text-lead`, `text-small`, `eyebrow`) where one exists.
     - Otherwise set it in the element's class, in the Style panel's Typography field, **linked to the Variable** (never typed as px/rem).
     - Line height and letter spacing come from the same type style.
     - The element class otherwise handles layout and colour only.
   - **Breakpoints:**
     - The clamp tokens already scale, so don't add per-breakpoint px sizes.
     - On tablet or phone, switch to another scale step (for example h2 → h3) only if the design asks for it.
   - **From Figma:**
     - Map each Figma size to the nearest scale step at that width.
     - If the difference is more than 2px, or the design needs a new size, ask me before making a new `--text-*` token.
   - **Fix list:** there are 13 raw font sizes (px/rem without a Variable) in the class styles today. Put them in the audit table.
6. **Editor and CMS.** The client must be able to change copy, images, links and lists without code:
   - Repeating content goes in the CMS. Team Members is the only CMS collection so far; ask before adding one.
   - Shared pieces are components (Site Header, Mobile Nav, Site Footer, Skip Link).
7. **Source of truth is the repo.**
   - Change `src/` first, then run `python3 tools/build.py && python3 tools/webflow-payload.py && python3 tools/split-css.py`, and then apply to Webflow.
   - `split-css.py` decides what may be custom code: only what lands in `dist/css/global.css`.
   - motion.js changes go to the assets repo as a new commit, pinned on jsDelivr with SRI, then the site footer is re-read and saved byte-exact.
8. **Responsive:**
   - Desktop matches Figma or the Vercel reference.
   - Tablet and phone are judged on polish: consistent spacing, no overflow, readable type, tap targets ≥ 44px.
   - Never size layout from `window.innerHeight`; use `svh`/`dvh` carefully.
9. **Accessibility:**
   - headings in order, alt text on meaningful images
   - contrast ≥ 4.5:1 (grey text #6E7173, blue text #1A6F96; #3CA7D2 is for fills only)
   - visible `:focus-visible` rings, skip link
   - `prefers-reduced-motion` respected
   - screen-reader text in `visually-hidden`
10. **Performance:**
    - WebP/AVIF images at the size they are shown
    - lazy-load everything except the hero
    - animate only `transform` and `opacity`
    - no layout shift
    - no new third-party scripts without my yes
    - don't change the approved design to chase a Lighthouse score
11. **SEO / AEO:**
    - per page: title, meta description, OG image, canonical to the placeholder domain, JSON-LD (Organization, WebSite, page type, breadcrumb)
    - `noindex` on utility pages
    - robots.txt allows AI crawlers; sitemap and llms.txt come from the generator

## First job: audit what exists (read-only, then ask)
Check Home, About, Ecosystem, 404, Team, Team detail and the global components, section by section. Write a short table in `docs/audit-sections.md` with one row per section, covering:
- class hierarchy (does it follow the structure above?)
- Navigator names that are missing
- gaps that are raw values instead of Variables (about 46 now)
- sibling spacing done with margins instead of gap (about 26)
- one-off `--text-*` tokens that could map to the main scale
- values stuck in "Custom properties"
- page-head CSS that should move to the site head

Show me the table and a proposed order. Change nothing visual before I approve. Renaming Navigator layers is metadata only and can be done straight away.

## Open items from the last chat (ask me)
- Delete the CMS item "Sample Profile" now, or keep it for review?
- Team card links → "Current Team Member": I set it in the Designer, or use a URL-field workaround?
- Merge `build/team` into `build/home-about`?
- Technical debt for the next full site-code save:
  - move the Ecosystem, Team and Team detail page-head CSS into the site head
  - move the Team tab tap script into `motion.js`
  - point `assetBase` at the newest assets commit

## Testing before you say "done"
- `tools/qa/compare.js` (staging vs local at 1920/1440/768/390), screenshots at 390/768/1440, and 0 console errors.
- Re-run accessibility and performance checks after changes (`tools/qa/runtime.js`, Lighthouse median of ≥5 mobile runs).
- Ask me before any automation on my real phone.
- Report what you verified and what you could not, with real numbers.

## Handoff and memory
- Keep `CLAUDE.md` current: project facts, status, open items, and a dated Decisions / Change log line for every change that reaches staging or the CMS. Commit and push to the working branch.
- Only one chat works on this site at a time.
- At handover: a short visual client guide (edit copy and CMS, publish, before-launch steps) and a client message that refers to the guide's page numbers.

## Next task
<page or section to build + Figma node link>
