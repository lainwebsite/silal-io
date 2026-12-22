# Handoff: Silal Innovation Oasis (iO) website

Written 2026-12-21 for a new Claude account that starts with no history. Read this, then `CLAUDE.md` (rules, decisions, change log), then `docs/handover.md` (technical note).

## 1. The job

Home and About pages for Innovation Oasis (iO), part of Silal. They are built in Webflow, will be exported later, hosted elsewhere and connected to Strapi. Team, Ecosystem and all other pages wait for client approval: do not build them.

| What | Where |
|---|---|
| Project files | branch `build/home-about` of the GitHub repo in section 1a. Local copy on the user's Mac: `/Users/lain/Documents/Clients/silal-io` |
| Webflow site | `Internal silal-io` (short name `silal-innovation-oasis`), ID `6b28ece490b1ad214da5015c`. The old site `6af6abc2f949633d954e70a8` belongs to the client: never touch it. |
| Pages | Home `6b28ece490b1ad214da5014e`, About `6b28ece490b1ad214da50153`, Our Ecosystem `6b2a0fd7cfd10b404d8ba3e4`, 404 `6b2a1ccae6a9c3eea27b87b4` |
| Staging | https://silal-innovation-oasis.webflow.io and `/about` |
| Design (source of truth for the look) | `design-source/silal-io-home-about-team-ecosystem.zip` |
| 3D, map data, motion.js | public repo `lainwebsite/silal-io-assets`, tag `v1.0.4`, served by jsDelivr |

## 1a. Working from GitHub in Claude cloud

Repo: `lainwebsite/silal-io`, branch **`build/home-about`** (user's choice, 2026-12-21). The same repo also holds the client's Next.js prototype on `main` and other branches. The two share no history:

- Work only on `build/home-about`, or on a branch started from it. **Never merge it into `main`, never merge `main` into it, and never change the other branches.**
- If the session shows `next.config.ts` or an `app/` folder, it is on the wrong branch. Switch to `build/home-about` before doing anything.
- The repo is **public**. Never commit tokens, passwords, private emails or client data that is not already on the site.
- `vercel.json` on this branch turns off Vercel deployments for it. Keep that file.

Set up once in the new Claude account:

1. Open https://claude.ai/code and connect GitHub with an account that can open the repo. If the repo is not in the list, install the Claude GitHub App on the `lainwebsite` account and select it. To change `motion.js`, also give access to `lainwebsite/silal-io-assets`.
2. Open https://claude.ai/customize/connectors and connect **Webflow**. Pick the workspace that holds `silal-io`. Connectors work in cloud sessions, and the Webflow pages can only be changed through this one.
3. In the cloud environment settings, keep network access on Limited and add these allowed domains, one per line. Without them the checks cannot open staging:
   ```
   silal-innovation-oasis.webflow.io
   cdn.prod.website-files.com
   cdn.jsdelivr.net
   ```
4. Start a session on this repo and choose the branch `build/home-about`.

What is different in the cloud:

- Only committed and pushed files are there. The user's own `~/.claude/CLAUDE.md`, skills and plugins are not. The rules for this project are in the repo's `CLAUDE.md` and in section 5.
- `dist/` is not in the repo. Build it first (section 6).
- Chrome is installed and `CHROME_PATH` is set; the check scripts use it. Playwright itself comes from `npm --prefix tools/qa install`. This setup was tested on the Mac, not yet in a cloud session.
- Claude pushes to its own branch. Merge it into `build/home-about` before the next session, or the next session will not see the work.
- The Webflow CLI is optional. Its browser login cannot run in the cloud; it would need a site token stored as a network secret. Never put a token in the repo, in chat or in a plain environment variable.

Cloud details: [Claude Code on the web](https://code.claude.com/docs/en/claude-code-on-the-web.md), [cloud environments](https://code.claude.com/docs/en/cloud-environments.md).

## 2. State on 2026-12-21

- Home and About are built and published to webflow.io. No custom domain is connected.
- Checked today: staging matches the local build at 1920/1440/768/390 px on both pages (0 missing, 0 extra; the only difference is one visually hidden newsletter label). 3D, map, site tour and mobile menu work. 0 console errors, 0 failed requests.
- The site head and footer code on staging is identical to `build/webflow/site-head.html` and `site-footer.html`.
- The site has 0 Interactions.

**Hero first load (2026-12-21, motion.js v1.0.4).** The first photo now starts zoomed in from its first paint, so it no longer jumps when the script starts. The title shows no white specks before it animates, and no text line skips its animation. Checked with `tools/qa/heroload.js`. Published to webflow.io.

Everything in Webflow is published; there is no known unpublished change.

Lighthouse on staging, 2026-12-18:

| Page | Perf | A11y | BP | LCP | CLS | Target missed |
|---|---|---|---|---|---|---|
| Home mobile (median of 10) | 90 | 100 | 100 | 3.27 s | 0 | LCP < 2.5 s |
| Home desktop (median of 3) | 93 | 100 | 100 | 1.67 s | 0.008 | Perf 95 |
| About mobile (median of 3, before the last changes) | 95 | 100 | 100 | 2.44 s | 0 | none |
| About desktop (median of 3, before the last changes) | 98 | 96 | 100 | 0.87 s | 0.020 | A11y 100 |

Not re-measured on staging after the hero fix: on 2026-12-21 the Mac's connection was slow (270–860 ms round trips), and even pages the fix barely touches dropped from 98 to 60. Old and new versions served side by side from the Mac, alternating, median of 3: desktop Perf 95 / 95, LCP 1.53 / 1.55 s; mobile Perf 83 / 84, LCP 4.46 / 4.45 s. So the fix does not change the speed. Measure staging again on a normal connection.

SEO shows 69 on staging only because webflow.io blocks crawlers. That is correct for staging.

## 3. What is left

Waiting for the user:
1. Staging sign-off for Home and About.
2. Home desktop: keep the line-by-line H1 reveal (Perf 93) or change it to reach 95. It is a design change.
3. About: the inactive journey milestones are dimmed to 30% as designed, which fails contrast (A11y 96). Keep or change.
4. Keep staging hidden from search engines (recommended).

Manual steps in Webflow (no API): favicon and webclip, timezone Asia/Dubai (still America/Chicago), and deleting the 3 old CMS collections (Method Steps, Site Places, News; all still there).

After sign-off: the rest of `docs/cleanup-list.md`. The user approved the list, to be run only after Home and About pass. Only step 3 (Interactions) is done. The old Home content is still on the page, hidden (`main.page-wrapper` and `footer.io-footer`).

Pending from the client: final domain, Organization details, 3D tour URL, newsletter provider and endpoint, two copy questions. See `docs/handover.md` section 10.

## 4. Webflow CLI: what it can and cannot do here

Checked on 2026-12-21 against the official [command reference](https://developers.webflow.com/cli/command-reference). Latest stable version is 2.19.2. It is not installed on the user's Mac yet.

| Task | CLI | Use instead |
|---|---|---|
| Publish to webflow.io | Yes: `sites publish` | |
| Upload images, set alt text | Yes: `assets upload`, `assets update` | |
| CMS collections and items, form submissions | Yes (this project uses neither) | |
| Export Webflow components as React | Yes: `devlink export` | |
| Create or edit pages, elements, classes, variables | **No command** | Webflow connector (MCP) or the Designer |
| Site and page custom code | **No command** | Webflow connector or site settings |
| Export the site as static HTML/CSS | **No command** | `dist/` from `tools/build.py`, or the export in the Designer |
| Site backups | **No command** | Webflow connector or site settings |

So the CLI can publish and upload, but it cannot build these pages. **Connect the Webflow connector in the new account as well.**

Setup (needs Node 22.13 or newer; the user's Mac has 25.2.1):

```bash
npm install -g @webflow/webflow-cli
```

```bash
webflow auth login
```

The login opens the browser. The user does this step and picks the workspace that holds `silal-io`. Then check the site and preview a publish; neither command changes anything:

```bash
webflow sites get 6b28ece490b1ad214da5015c
```

```bash
webflow sites publish --site 6b28ece490b1ad214da5015c --dry-run
```

CLI safety:
- The login covers **every site in the workspace**, not only Silal. Always pass `--site 6b28ece490b1ad214da5015c`, or set `siteId` in a `webflow.json` in this folder.
- Never use `--domains`. Without it, `sites publish` goes to the webflow.io address only.
- `sites publish` publishes every pending change on the site, including any draft change someone else made.
- `webflow apps` exists only in the `@next` pre-release and is for Webflow Cloud apps. This project does not need it.

## 5. Rules that must hold

- Work only on the Silal site. Never touch other sites in the workspace, such as Koi Studios (`6881d942fc1e068fca750fe8`).
- Publish to `*.webflow.io` only. If a custom domain would be included, stop and ask.
- Site and page custom code is replaced as a whole on save. Read the live code again right before every save. Never save an older copy.
- In the GitHub repo `lainwebsite/silal-io`, touch only the branch `build/home-about` and branches started from it. `main` and the other branches are the client's prototype.
- No new third-party scripts, no design change to gain a score and no change to the client's copy without the user's yes.
- Commit only when the user asks.
- Never say "done" or "passes" without real test output.

## 6. How to make a change

Always change `src/` first. Webflow follows it.

1. Edit `src/`.
2. Build:
   ```bash
   python3 tools/build.py && python3 tools/split-css.py && python3 tools/webflow-site-code.py
   ```
3. Put the change in Webflow:
   - Elements and class styles: Webflow connector.
   - Global CSS or config: replace the site head code with `build/webflow/site-head.html`, after reading the live code.
   - `src/js/motion.js`: push it to the assets repo as a new tag, update `assetBase` in `src/js/config.js`, rebuild, then replace the site head and footer code. This needs a GitHub login with access to `lainwebsite/silal-io-assets`; clone that repo again.
4. Confirm that the site has no custom domains, then publish to webflow.io.
5. Run the checks below and add a dated line to the change log in `CLAUDE.md`.

Webflow connector traps are listed in `CLAUDE.md` under Decisions ("Webflow quirks found by probe").

## 7. Checks

Install Playwright once (on the user's Mac, `PLAYWRIGHT=/Users/lain/claude-builder/node_modules/playwright` in front of each `node` command works too):

```bash
npm --prefix tools/qa install
```

Start the local build in one terminal:

```bash
python3 -I tools/qa/serve.py dist
```

Layout, staging against the local build. Run it on its own: next to another check it can catch the header mid-animation and report false differences.

```bash
node tools/qa/compare.js
```

3D, map, tour, menu, console errors and failed requests on staging (writes screenshots and `runtime.json` to the folder you name):

```bash
mkdir -p /tmp/silal-qa && node tools/qa/runtime.js /tmp/silal-qa
```

Hero first load, frame by frame, on a fast and a slow connection. Exit code 1 means a jump was found:

```bash
node tools/qa/heroload.js
```

For Lighthouse, save JSON reports as `<page>-<device>-<run>.json` in one folder and run `python3 tools/qa/lighthouse-median.py <folder>`. Use at least 5 mobile runs: single runs ranged from 76 to 93.

## 8. Restore points in Webflow

| Backup ID | Date (UTC) | What it holds |
|---|---|---|
| `6b288ada59450189b5bf0250` | 2026-12-21 02:11 | Newest automatic backup, taken when Home was saved without a publish |
| `6b24fd4a24b037cbfdf72a1f` | 2026-12-18 09:30 | New Home and About, taken during the mobile hero crop work, before the Interactions were deleted |
| `6b24ac79f121439559641942` | 2026-12-18 03:46 | The old site, before the rebuild |

Restoring replaces the whole site: ask the user first.

## 9. If the user wants to rebuild from zero

Do not delete or overwrite the current pages. Confirm first whether to use a new empty Webflow site or this one. The markup, CSS, motion, images and SEO files in `src/`, `public/` and `seo/` are finished and tested, so reuse them instead of starting from the design again. `tools/webflow-payload.py` turns them into insert chunks for the Webflow connector.
