---
name: silal-artifact-to-figma
description: Move a Silal iO review-artifact page (static HTML) into the Silal iO Figma file, built only from the file's existing design system (text styles, colours, spacing, components). Use when the owner sends a figma.com frame link plus the name of an artifact page, or says "pindah <page> ke figma" / "masukkan ke figma".
---

# Silal iO: artifact page → Figma

## How the owner uses it
The owner sends only two things:
1. a **Figma frame link** (the target), and
2. the **name of the artifact page** to move (e.g. "Technology & Services", "CoE", "Precision Breeding").

Everything else comes from this skill. Ask a question only when a page name could mean more than one page.

## Run it in the background
Unless the owner says otherwise:
- Spawn a background general-purpose agent (`run_in_background: true`).
- Tell it to read this file (`.claude/skills/silal-artifact-to-figma/SKILL.md`) and follow it.
- Give it the fileKey, the target node id and the page.
- Tell the owner in one Indonesian line that it is running.
- Report when there's a problem and when it's done.

## Inputs
- **Target:** the figma.com link.
  - fileKey = the part after `/design/`.
  - `node-id=170-14678` → nodeId `170:14678`.
- **Source page:** the review artifact https://claude.ai/artifact/NBsT2E9q7vea1up7eKp98n (multi-file, one `.html` per page).
  - Read it with the Artifact tool: `action: read`, `path: "<page>.html"`. Never WebFetch.
  - Page name → file. Common ones: Technology & Services = `technology-services.html`; Centres of Excellence / CoE = `centres-of-excellence.html`; Precision Breeding = `precision-breeding.html`; CoE pages = `coe-*.html`. If unsure, list the files: `action: list`, `scope: files`.
  - A local copy may exist in the session scratchpad `pubroot/`. Prefer the live artifact if they differ.
- **Assets:** they are also in the repo:
  - `img/` → `public/full-site/img/`
  - `ivp/` → `public/innovation-venture-platforms/`
  - `photos/` → `public/photos/`
  - or fetch them from the artifact with `read` + `path`.
- **Example frames** (how the design system is applied), file "Silal iO - Internal New" `tLwjBWOwhQ9S7FP7kYavDL`:
  - `1:24663` (Agri Robotics & AI)
  - `1:20760`
  - The owner may name other examples. Those win.
- Old file `LzMPMHjE8ACvMMazS8Qofp` (page "SILAL IO") is history only. Hub `6133:11902` was the structure reference there.

## Step 1: Setup (in this order)
1. `create_session` with the fileKey. Reuse the sessionId on every Figma call.
2. Load the figma-use skill before any `use_figma`: `/figma-use`, or `get_figma_skill`, or `skill://figma/figma-use/SKILL.md`.
3. Study the example frames with `get_metadata`, `get_screenshot`, and a read-only `use_figma` script. Write down:
   - text styles, colour styles/variables, spacing variables (`space/*`), radius;
   - components (Header, Footer, Button, Icon, cards, tags);
   - section padding, container width, column grid, gaps;
   - frame width (the examples are 1728).
4. Inspect the target node. **Do not create backup frames** (owner, 17 Dec 2026: no `BACKUP` copies on the canvas). Instead, save one checkpoint in Figma's version history before the first write (`save_file_version`, e.g. "Before <page> build"). It does not show on the canvas.

## Step 2: What to copy
- **Reuse what the file already has.** Before building a block, search section 1:1809 for the same pattern on an older page and copy its styling: paints, effects, padding and text styles. For example, the stats strip with shadow and light-blue numerals is `1:4093`. Only report a token as "missing" after this search. (Owner, 17 Dec: the PB strip was approximated with a border and dark numerals, "harusnya seperti ini 1-4093".)
- Go section by section, top to bottom. Use the exact text (don't rewrite) and the real images.
- Sections with an "Opsi A/B/C" switch: use ONLY the option that is on the site. That is A, unless the owner picked another.
- When the owner picks another option ("rubah dengan variant B, di artifact B jadi variant utama"):
  1. Artifact: swap the files so the chosen option becomes A, and the old A becomes that letter. Swap `vars_coe/<section>/A.*` ↔ `B.*` and rewrite `data-opt` in the CSS. Rebuild, diff against the published file, publish, and update the `docs/review-variants/` mirror.
  2. Figma: rebuild that section from the new A.
- Never copy review UI: option pills/switches, version pills, FABs, review badges.
- Header and footer: instances of the file's components, not hand-built copies.
- Interactive parts (accordion, tabs, slider): default state (first item open).
- Keep the artifact's composition (image left/right, card grid, etc.).
- Size, gap, padding, typography and colour follow the Figma design system. If the artifact and Figma disagree, Figma wins (consistency).

## Step 3: Building rules (binding)
**Calls**
- Only via `use_figma`.
- One call = one section or one fix.
- Set the page first in every call.

**Structure**
- Flat: no groups, no empty wrappers without fill, stroke or clip.
- Auto layout for every section, column, card, list, button and tag.
- Free positioning only for image, icon, overlay, decoration and diagram. Overlays use `layoutPositioning: ABSOLUTE`.

**Gaps and padding**
- Gaps live in the parent (`itemSpacing`, bound to `space/*`).
- No spacer frames, and no padding on a child to make a gap.
- Padding is only inner space. Padding = design value minus stroke width.

**Text**
- No manual line breaks. One sentence or paragraph = one text node.
- Paragraphs use `textAutoResize: HEIGHT`. Short labels use `WIDTH_AND_HEIGHT` + HUG.
- EVERY text uses a named style from the file (IO/Heading, IO/Body, IO/Caption, IO/Button, IO/Label). Uppercase labels use the "Upper" variants.
- Load the font (Readex Pro) before editing text.

**Line breaks follow the artifact (owner, 17 Dec: "enter atau pemenggalan kalimat sesuaikan dengan artifact")**
- Every heading, body, lead, card text and caption breaks into lines at the same words as in the artifact at 1728px: same number of lines, same first and last word on each line.
- Get the artifact's lines with Playwright at viewport 1728. Use a Range over the text and group the word rects by their `top`. Force reveal animations visible first, and remember SplitText already wraps lines in divs.
- Make Figma break the same way with the text box WIDTH, not with Enter. No manual line breaks stay the rule.
  - For each artifact line, measure its single-line width in Figma: a temporary text with the same style, `WIDTH_AND_HEIGHT`, then delete it.
  - Pick a box width W with: max(line width) ≤ W < min(line_i + " " + first word of line_i+1) for every i.
  - If no W fits (the Figma style is wider or narrower than the web size), join the two words that must stay together with a non-breaking space (U+00A0). Report anything that still can't match.
  - If a line is wider than the column, widen the column (owner, 17 Dec: "Lebarkan kolomnya"). First copy the artifact's real grid widths and padding (read them with Playwright); then, if still short, use the next smaller `space/*` for card padding or column gap. Keep the section width.
- Inline lists (topic tags "A · B · C") are ONE text node, like the artifact's single `<p>`, with a non-breaking space before each "·". Never one text per item in a wrap frame: they can't break like the artifact.
- 2-line body paragraphs keep the equal-ends rule (justify) on top of the matched split.
- Check: list the lines per text node (artifact vs Figma) in the report. Mismatches = 0, or each one explained.

**Colour**
- Only colour styles/variables, bound. No hardcoded hex.

**Logos and the iO mark**
- Always use the file's `Logo/*` component instances (`Logo/io-mark`, `Logo/innovation-oasis-lockup`, partner logos). Never copy loose vectors from the example frames: the example's CTA mark is only 3 vectors and is missing the DNA helix (owner, 17 Dec: "logo belum lengkap").
- CTA band supergraphic (as on the site): `Logo/io-mark` instance, 406×300, opacity 0.14, `ABSOLUTE`, constraints right/bottom, at x = band width − 346, y = band height − 230 (cropped right and bottom). The band clips content.
- Small mark on a blue surface: `Logo/io-mark` scaled down, white-on-blue version. The i and the circle are white, and the helix takes the background colour.

**Blue icon circles (owner, 17 Dec: "icon yang biru harusnya ada outline biru tipis seperti artifact")**
- On the site, blue icon circles (`cy_cardIc`, `cy_nodeIc` and similar) have a thin pale-blue ring: `box-shadow: 0 0 0 5px rgba(60,167,210,.16)` (4px on the 44px ones). Always copy it.
- In Figma, add a stroke to the circle frame: bound to `bg/accent`, paint opacity 0.16, `strokeAlign: OUTSIDE`, weight = the artifact ring width (56px circle → 5, 44px → 4).
  - Set the opacity AFTER `setBoundVariableForPaint`: binding resets it to 1.
- Then read the paint back and check `opacity` really is 0.16. Spreading a paint (`{...paint, opacity}`) lost it on the PB build, so the ring merged into the circle. Safest: copy the paint from a known-good ring (CoE `191:11745`).
- A parent frame that clips content cuts the ring. Turn off `clipsContent` on fill-less parents of the circle.
- Generally: copy every artifact `box-shadow` ring, outline and border onto icons and badges. Check in a zoomed screenshot (scale 3) against the artifact.

**Images**
- Figma can't read WebP.
- Convert to JPG/PNG → `upload_assets` → image fill by `imageHash` (`scaleMode: FILL`).
- SVG logos import as vectors.
- Never images with baked-in text.

## Layer names (follow example frame 1:24663)
**Fixed structure**
- Page frame = page name (e.g. "Technology & Services").
- Inside it: `Body` → `Header` (instance) + `Main Content` + `Footer` (instance).

**Names inside**
- Frames that hold a photo: `Image`.
- All other frames: `Frame <9-digit>`.
  - +1 in layer order: parent first, depth-first.
  - One start number per page (e.g. 999858000).
  - This includes heading + body rows. No `Head row` or other custom names.
- Instances keep their component name (`Button`, `Icon`, `Header`, `Footer`).
- Text: auto-named from its content. Don't rename.
- Vector/ellipse: keep the original name (`Connector`, `Ring`, `Vector`).

**When**
- Name frames last, after the section is finished.
- Renumber the whole page after adding or deleting a frame.

## Brand rules (binding, see docs/brand.md)
**Headings**
- Max 3 lines, prefer 2 with even line ends.
- Eyebrow on its own row. Eyebrow → heading gap = 20 (`space/20`).

**Section head (owner, 17 Dec: "heading rata atas dengan body, baru di atasnya eyebrow")**
- The top of the heading lines up with the top of the body. The eyebrow sits ABOVE that row, on its own line. The body must never line up with the eyebrow.
- Figma structure (this applies to heroes too: breadcrumb + eyebrow go on top):
  ```
  Frame (VERTICAL, gap space/20)
  ├ [breadcrumb]            (hero only)
  ├ Eyebrow                 (text)
  └ Frame (HORIZONTAL, SPACE_BETWEEN, align top, width FILL)
     ├ Heading              (text)
     └ Body / lead column   (text, or a frame with lead + buttons)
  ```
- Wrong: a column [eyebrow + heading] next to the body. That puts the body level with the eyebrow.
- Body flush with the right content edge, about 440px or wider.
- Check: in the screenshot, the first line of the body sits level with the first line of the heading.

**2-line body paragraphs**
- Both lines must end at the same edge ("ujung ketemu ujung").
- Justify the paragraph, or size the box until the ends meet.
- DON'T FORGET: the owner gets angry when this is missed.

**Colour**
- Blue background → all text white.
- IO Blue #3CA7D2, IO Ink #1A6F96.

**Never use**
- arch shapes
- outlined numerals
- images with baked-in text
- extra decoration

Restraint: not "terlalu over", not "off brand".

**Never include**
- "AED 366,185 saving"
- "USD 0.9M … CGIAR"
- "Sherwood"
- "June workshop … 2026/27 targets"
- anything from the MAJRA report

## Step 4: Check every section
Compare a `get_screenshot` against the artifact rendered at the same width (1728, e.g. Playwright). Check:
- text is not broken or overflowing;
- images and icons are visible;
- no negative-scale nodes;
- no gap violations;
- 2-line paragraphs end evenly;
- layer names follow the rules above.

## Don't
- Don't edit frames other than the target. Don't create backup frames.
- Don't create new styles, variables or components unless truly needed. Use the closest token and note the gap in the report.
- Don't touch `public/full-site/` and don't deploy.
- Only docs (`docs/BRIEF.md`) go to `main`.

## Report to the owner (Indonesian, short)
- Sections built + node ids, the name of the version-history checkpoint.
- Unstyled text (target 0), hardcoded colours (target 0), unbound gaps.
- Images converted and uploaded.
- What isn't done yet or needs the owner's decision.
- Then record in `docs/BRIEF.md` (Figma section): page, file/node, date.
