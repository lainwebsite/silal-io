# Local Talent Development page: working notes

User request (2026-12-23): build "Local Talent Development" from the design artifact
(slug ab94708c-3108-4a19-8bed-f589c100267b, file `ivp-local-talent.html`), every section
**except "Our Future Innovators"** (`#lt-cohort`). Branch `build/local-talent` (from `build/news`).

## Sources
- Design = artifact file `ivp-local-talent.html` (NOT `ivp-local-talent-cms.html`, which has another section order).
  Vercel `/full-site/ivp-local-talent` is an older render: Training has no photo there, placement stage sits left.
  Follow the artifact. Motion code is in the artifact's big inline script, `INIT['local-talent']`.
- Render the artifact locally: download the html + images with read_file (paths), serve that folder,
  probe boxes with Playwright (`getBoundingClientRect` + computed styles).
- URL: `/local-talent-development` (header nav already links it). Breadcrumb: iO Academy > Local Talent Development.

## Done
- 27 photos in `public/assets/img/talent/` (names without the `lt_` prefix, `_` -> `-`).

## Sections (artifact ids) and behaviour to port into motion.js
1. hero (`.lt_hero`): full photo, crumb, eyebrow, H1 (nowrap >1100), body, Enquire; right intro text.
2. `#lt-why`: statement with word colour scrub, photo 3:2 (cols 1-6), body + blue-line bridge (cols 8-12), "Four Objectives" 4 pillars.
3. `#lt-pathway`: sticky side (eyebrow, h2, 5 stacked photos) + 5 gates with rail/fill scrubbed by scroll; photo follows lit gate.
   Link "Future Innovators" points to the removed section: make it plain text.
4. `#lt-school` (grey): head, 3 cards (4:3 photo, 2px blue top line), Learning Outcomes split list, CTA.
5. `#lt-mustadeem`: head, Skills Developed 4 items (dot + blue line), CTA.
6. `#lt-interns` (grey): side (head + 6 tabs) left, photo stage right (clip wipe, caption, description, chips from data);
   tabs auto-advance every 5 s while visible. Then "What Participants Gain": sticky photo + 7 items lit at 62% of the screen.
7. `#lt-training` (grey): head; photo (4 cols) + body (Potential Learning Areas 2-col numbered list, Target Audiences chips, CTA).
8. `#lt-research`: blue box, branch SVG from node to 2 accordion rows (Doctoral / Postdoctoral), one open at a time.
9. `#lt-learning` (grey): pinned horizontal gallery of 10 photos (≤900: native sideways scroll).
10. `#lt-partners`: head, ecosystem diagram (4 roles + centre circle), 4 groups of chips, CTA.
11. `#lt-stories` (grey): 9 story cards, "What every story covers" toggles a 6-field list.
12. `#lt-register` (io blue): status pill, statement, body, Enquire + Explore trainings, photo.

## Open questions for the user (copy, not changed)
- Story cards say "Story to be published" / "To be added with the approved story" (design copy, reads like placeholders).
- Training "Subject to the approved operating model:"; research "Future pathway" note.
