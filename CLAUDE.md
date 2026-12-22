# Silal IO website

**New session? Read `docs/HANDOFF.md` first** (GitHub branches, where the review artifact lives (its HTML is not in git), scripts, deploy steps, Figma files).

**Read `docs/BRIEF.md` first (its "URL structure" section explains our 3 kinds of links), then `docs/brand.md` (brand rules, binding), `docs/sitemap.md` (nav + pages) and `content/` (final copy).** It is the shared brain: roles per chat (BRAIN, DESIGNER 1, DESIGNER 2), which folders each chat owns, pages, assets, open inputs, decisions log, cross-chat requests.

Next.js app. Designer routes: `/4fe86354b2/...`, `/390b3d94a5/...` (folders `app/4fe86354b2`, `app/390b3d94a5`, assets `public/4fe86354b2`, `public/390b3d94a5`). Only write in the folders your chat owns.

**Renamed 2026-10-05:** design routes moved twice: `designer1` → `D1` → `4fe86354b2` (Designer 1), `designer2` → `D2` → `390b3d94a5` (Designer 2), in `app/` and `public/`. Random names so the client can't guess them. The old `/designer*` and `/D1`, `/D2` URLs are gone on purpose and must never come back: never create those folders, never link to them, no redirects, no index/directory page at `/`, `/4fe86354b2` or `/390b3d94a5`. Team link list = `docs/links.md` (add new pages there, not on the site). `git pull --rebase origin main` before continuing.

Client presentation links `/V1`, `/V2`, `/V3` (`app/V1..V3`, `public/V1..V3`) are frozen, polished copies owned by BRAIN. Designers never edit them; see "Client presentation links" in `docs/BRIEF.md`.

Live: https://silal-io.vercel.app/ (Vercel, auto-deploys from GitHub).

## Workflow
- Push every change straight to `main`. Vercel deploys `main` to production automatically.
- `git pull --rebase origin main` before every push. Other chats push to `main` too.
- `npm run build` must pass before pushing.
- Other branches only get Vercel preview URLs, not the live site.
- Record decisions in `docs/BRIEF.md`, not only in chat.

## Assets
- `assets/photos/<original upload folder>/<original filename>`.
- Keep original filenames. Never rename, resize or recompress originals; they are the ultra-HD source.
- Web copies for the site: `public/photos/<original folder>/<original filename>` (already generated, shared by all designers).
- `assets/README.md` = manifest (content + suggested pages per photo).

## Chat updates for the client (owner preference)
**Format locked by the owner 2026-12-22. Do not change it unless the owner asks.** (Replaces the older "Hi, here's …" style.) When the owner asks for a "chat update" / "list chat": plain text in its own code block, then a **second, separate code block** with the Indonesian translation.

```
Update SILAL-IO [DD Mon YYYY]
Prototype: https://silal-io.vercel.app/full-site


STATUS

1. <Section name>
Prototype: <url>
Figma: <url from the owner>

Several sections polished for a better look on these pages:
- <Page name>
- <Page name>


2. <Section name>
...


<One friendly closing sentence, with any reminder in it> Thank you!
```

- Spacing: one blank line after the links; two blank lines before each next number, before `STATUS` and before the closing.
- Page lists: names only, no URLs. Names as in the owner's page sheet.
- Tone: warm and human. Reminders are one soft sentence in the closing ("whenever you have a moment, we'd love to hear …"), never a "REMINDER" heading, never repeating the pages with their links.
- Short simple English, no internal notes. Webflow progress goes in a separate chat.
