# Handoff for a new Claude session: where everything lives

Read this first, then `CLAUDE.md`, `docs/BRIEF.md` (brand rules, decisions log) and `docs/brand.md`.
Last updated: 2026-12-21.

## 1. GitHub repository and branches

Repository: `lainwebsite/silal-io` (Next.js on Vercel).

| Branch | What it is | Push here? |
|---|---|---|
| `main` | The live site. Vercel deploys `main` to https://silal-io.vercel.app automatically. Holds `public/full-site/` (the live pages), `docs/` (decisions, scripts), `prototypes/`. | Yes, but only for docs/scripts, or for site changes the owner explicitly asked to publish (see §5). Always `git pull --rebase origin main` first. Never force-push. |
| `claude/gifted-archimedes-kgcymy` | Working branch of the 16–21 Dec session. Kept identical to `main` (every push went to both). | Only if you are that session. |
| `claude/<other-name>` | Each new Claude session gets its own `claude/...` branch. Other branches only get Vercel preview URLs, never the live site. | Your own session branch + `main`. |

## 2. Live site (Vercel)

- https://silal-io.vercel.app/full-site = `public/full-site/*.html` on `main` (static HTML, ~72 pages; clean URLs `/full-site/<page>` come from rewrites in `next.config.ts`).
- Assets: `public/full-site/img/`, `public/innovation-venture-platforms/img/`, `public/photos/`, `public/V1/hq/`, `public/new-homepage-v2/img/`.
- Never create or link `/designer*`, `/D1`, `/D2`; no index page at `/`, `/4fe86354b2`, `/390b3d94a5`.

## 3. The review artifact (where design work happens)

**The HTML of the review site is NOT in GitHub.** It lives in a claude.ai artifact; the owner reviews and comments there.

| | Link |
|---|---|
| Review artifact (current, in use since 16 Dec) | https://claude.ai/artifact/NBsT2E9q7vea1up7eKp98n |
| Its comment view | https://claude.ai/code/artifact/ab94708c-3108-4a19-8bed-f589c100267b |
| V2 variations duplicate (PB / CoE / T&S V2 source) | https://claude.ai/artifact/UHMVtWcRMmmZD8wWUwMBQ1 |
| Older review artifact (Nov, superseded; still named in the BRIEF guide of 12 Nov) | https://claude.ai/artifact/RcE4EZFnc5EXYJGShG4i4G |

- It is private: a new chat can read/publish it only from the same claude.ai account, or an account the owner added as editor.
- Read it with the Artifact tool (`action: "read"`, per file with `path`/`paths`), never WebFetch. Publish only the files you changed (`files` + `root`, `file_path` = the local `index.html`). If a publish is refused because the live version is newer, merge that version into your copy and publish again; never force.
- Last version touched by the 16–21 Dec session: **v313**. v314 (21 Dec, Analytical Services "Why test") was published from a second claude.ai account that the owner added as editor (Share menu); sessions on that account can read and publish too.
- The previous session's local working copy (`/tmp/claude-0/s/990018478509/scratchpad/pubroot/`) is gone with that container. Start by reading the artifact files you need into your own scratchpad.

## 4. Scripts that changed the artifact (in git)

`docs/review-variants/` holds the idempotent Python patch scripts used on the artifact pages (one per change, e.g. `motion.py` site-wide motion layer, `ioselect.py` custom dropdowns, `navfix.py` menu, `whytest.py` / `howitworks.py` / `ctlink.py` / `prepjoin.py` / `asfaqmodels.py` Analytical Services, `form-confirmation/build.py` + `contact_v3.py`, `chips.py`, `enqfields.py`, `pmtf.py`, `nopreview.py`).

- They contain hard-coded paths of the old scratchpad (`/tmp/claude-0/s/990018478509/scratchpad/pubroot/`). Change `ROOT` / `P` to your own folder before re-running.
- Order when rebuilding Contact / Form Confirmation: `form-confirmation/contact_v3.py` → `ioselect.py` → `form-confirmation/build.py`. `motion.py` goes on every page.
- Every change is described (what, why, artifact version) in `docs/BRIEF.md`, latest entries at the bottom.

## 5. Deploying artifact pages to Vercel (only when the owner says so)

Owner rule (binding): **"jangan langsung update ke vercel, pastikan artifacts terlebih dahulu"**: design changes go to the artifact first; publish to Vercel only when the owner writes "publish ke vercel" / "deploy" / "push ke main".

1. Read the artifact pages to publish into a local folder.
2. `prototypes/v2-variations/strip_review.py <in> <out>`: removes review-only switchers (in-section A/B/C option tabs, PB V2 "Layout" pill).
3. `prototypes/v2-variations/from_artifact.py <in> <out>`: converts relative artifact links/assets to `/full-site/...`, `/photos/...`, `/V1/hq/...`, `/innovation-venture-platforms/...`.
4. Also strip other review-only pills not covered by step 2 (e.g. Enquire "Chip A/B/C" `nav.chip_fab` + `#chipJs`; Analytical Services "Table Var 1/2/3" `nav.mdl_fab` + `#asMdlJs`, keep the variant the owner picked).
5. Keep the live version (+ motion layer only) for `ecosystem.html` (artifact has a review "Layout" switcher) and `ivp-case-al-miyah.html` / `ivp-case-study-cms.html` (live keeps the "Version V1 · 3D / V2 · No 3D" switch).
6. Diff against `public/full-site/` so nothing unexpected goes live; check that every referenced asset exists in `public/`.
7. `npm run build` must pass → commit → `git pull --rebase origin main` → `git push origin HEAD:main` → check the live URLs (200 + new code present).

**Not on Vercel yet (as of 21 Dec):** Analytical Services changes v305–v313 (Why test photos + numbers, How it works step scroller, Our services joined block, Prepare your sample joined block, FAQ photo, package table Var 1/2/3: owner still has to pick).

## 6. Figma

- Working file: **Silal iO - Internal New**, key `tLwjBWOwhQ9S7FP7kYavDL`, page "Page 1". Use the project skill `.claude/skills/silal-artifact-to-figma/` (built only from the file's design system). Figma notes are in the Figma section of `docs/BRIEF.md`.
- Client-facing Figma (links in client updates only): `AQOPKqMgCjPsgHJ0CJdkmz` ("silal.io-X-LAIN").
- The Figma guide inside `docs/BRIEF.md` (12 Nov, file `LzMPMHjE8ACvMMazS8Qofp`) describes the older file.

## 7. Quick rules

- Commit trailer and other repo rules: see `CLAUDE.md`.
- Never publish: "AED 366,185 saving", "USD 0.9M from PM services to presidential court (CGIAR)", client name "Sherwood", internal "June workshop … 2026/27 targets", the MAJRA report.
- Brand: headings max 3 lines (prefer 2), eyebrow on its own row above heading + body, 2-line body paragraphs justified edge to edge, blue background → white text, no arch shapes, no outlined numerals, no images with baked-in text, restraint.
- Replies to the owner in Indonesian; client chat updates in English (format in `CLAUDE.md`).

## 8. How the owner likes to work (from the 16–21 Dec session)

- Language: the owner writes in Indonesian; answer in Indonesian. Client-facing text (chat updates, site copy) in English.
- "Kerjakan di back-task / background": run the work as a background agent and report when done.
- Artifact comments "sent to Claude": make the change, publish, reply in the same thread (Indonesian, few Markdown marks), resolve only quick finished fixes; leave threads with a question or a taste call open. In the session write one short line per comment.
- Variations: the owner often asks for 3 variations with a FAB / pill switch (e.g. "Layout Var 1/2/3", "Chip A/B/C", "Table Var 1/2/3"); these are review-only and must be stripped (keeping the chosen one) before Vercel.
- Images: real repo photos only (`public/`), none repeated on the same page, no images with baked-in text; every new photo gets the site's style (IO Blue top rule, corners where the section uses them).
- Reuse an existing section/template from another page before inventing a new one (owner: "cari template yang sama di section page lain").
- Check every change with Playwright at 1440 and 390 (more sizes for pinned/scroll sections) before publishing; no console errors.
- Chat updates for the client: format "*Update SILAL-IO [date]*", Link prototype / Link Figma, numbered pages with Prototype + empty "Figma:" line (the owner fills it), variations listed; WhatsApp version uses *bold* and • bullets.

## 9. Open items at handoff (21 Dec)

- **Analytical Services v305–v313 not on Vercel** (see §5). Owner to pick the package table variation (Var 1 table / Var 2 two cards / Var 3 tiles + steps), comment thread 27a9c00a still open; "Why test" numbers thread 69a9c070 open (taste call).
- **Enquire chips**: owner has not picked Chip A / B / C (A IO Ink fill is live).
- **"How it works" heading fix** (heading stays visible in the pinned sideways scroller) is on Analytical Services only; offered for Crop Diversification and Precision Breeding (same scroller), no answer yet.
- **Form Confirmation**: three message variations live; V1 is the "standard" one the client asked for. Left column still shows Contact content ("Get in touch…"), although the page is shared by all forms; offered a neutral left column, no answer.
- **Figma**: empty "Paid Trials" section `1:25721` left as is (owner: "biarkan dulu"); left-column labels in the three Contact confirmation frames (266:12561 / 266:13178 / 266:13485) are 12px vs 16px elsewhere, offered to change, no answer.
- **Client pending**: Publication Details content; Technology & Services fuller brief (current V1/V2 design is temporary).
- `training-detail` page still exists (unlinked) in the artifact and at `/full-site/training-detail`; "Explore Trainings" buttons on the Local Talent pages still say "Trainings". Offered to remove/rename, no answer.
- Ecosystem shows a partner card "Presidential Court, International Affairs Office … CGIAR" (no amount, unchanged from before); flagged to the owner to confirm it may stay.
