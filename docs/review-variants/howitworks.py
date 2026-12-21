"""'How it works' / 'A simple process' (#sv-process) on the service pages: the steps use the Crop Diversification
'Our research model' sideways scroller (rt_hscroll; same markup, CSS and rtjs2 script, already on these pages), one photo
per step, and the section head sits inside the pinned part so heading, bar and cards stay on screen together.
- Analytical Services (owner 2026-12-18): 7 steps.
- Program Management "Our delivery model" (owner 2026-12-21: "terapkan hal yang sama"): 6 steps, copy unchanged.
- Facility Management (owner 2026-12-21: "tiru persis seperti analytical services ... how it works, tambahkan image dan
  slider"): 5 steps, copy unchanged; photos not used elsewhere on that page.
Idempotent.

Usage: python3 howitworks.py <pubroot> [page.html ...]   (default page: svc-analytical-services.html)
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
PAGES = sys.argv[2:] or ['svc-analytical-services.html']

STEPS = {
    'svc-analytical-services.html': [
        ('Define the requirement', 'Tell IO what is being sampled, the crop, the question, the number of samples and the timing.', 'ivp/img/fif_soil.webp', 'A team discussing a soil and water analysis'),
        ('Confirm the analysis', 'IO confirms the tests, sample requirements, price, turnaround and reporting format.', 'ivp/img/hd/s_cond.webp', 'Two scientists working in the laboratory'),
        ('Collect and submit', 'Samples are collected, labelled, stored and transported following the guidance.', 'img/svc/pm_rows.webp', 'Crop rows in a field ready for sampling'),
        ('Receive and prepare', 'The laboratory logs, identifies, checks and prepares each sample.', 'ivp/img/hd/s_chem.webp', 'A laboratory bench where samples are prepared'),
        ('Analyse and review', 'Samples are tested using the agreed methods and quality-control procedures.', 'img/coe/arc_seq.webp', 'An analytical instrument in the laboratory'),
        ('Report', 'You receive the agreed reporting outputs.', 'ivp/img/hd/screen_hd.webp', 'Researchers reviewing plants and results'),
        ('Interpret and progress', 'Where included, IO explains findings and recommends next steps.', 'img/svc/pm_field.webp', 'A team discussing next steps in the field'),
    ],
    'svc-facility-management.html': [
        ('Tell us what you need', 'Share the activity, facility requirements, timing, expected users and support required.', 'ivp/img/fif_talk.webp', 'Two people discussing a facility request at a meeting table'),
        ('Assess suitability', 'iO reviews availability, technical fit, safety, biosecurity, utilities and operations.', 'ivp/img/fif_tour.webp', 'A group visiting the site next to the greenhouses'),
        ('Design the package', 'Confirm the space, services, responsibilities, pricing and schedule.', 'ivp/img/fif_table.webp', 'A team planning around a meeting table'),
        ('Agree and prepare', 'Complete contracting, induction, site preparation and access arrangements.', 'img/coe/cea_office.webp', 'A prepared office and meeting space on campus'),
        ('Use the facility', 'Your team starts work with iO support on hand.', 'ivp/img/inc_lab.webp', 'Researchers working in a laboratory'),
    ],
    'svc-program-management.html': [
        ('Discovery &amp; focus area', 'We identify priority challenges aligned to strategic goals.', 'ivp/img/fif_idea.webp', 'A team discussing priorities around a tablet'),
        ('Calls for proposals', 'We design and launch targeted, high-quality calls.', 'ivp/img/fif_listen.webp', 'A participant reviewing a brief at a meeting table'),
        ('Idea sourcing &amp; selection', 'We attract, assess and select the most promising solutions.', 'ivp/img/inc_people.webp', 'Two people assessing a robotics solution in a lab'),
        ('Validation &amp; testing', 'We enable detailed testing and prove real-world viability.', 'ivp/img/hd/demo_hd.webp', 'Researchers testing plants in a controlled growing room'),
        ('Commercialisation', 'We build pathways to market, investment and partnerships.', 'ivp/img/hd/comm_hd.webp', 'Partners visiting a tomato greenhouse'),
        ('Scale &amp; impact', 'We drive adoption and scale solutions for lasting impact.', 'ivp/img/hd/pilot_hd.webp', 'Aerial view of the Innovation Oasis site and farmland'),
    ],
}

CSS = ('<style id="hiwCss">#sv-process .rt_hsStick{display:flex;flex-direction:column}'
       '#sv-process .hiw_head{margin:0 0 clamp(24px,2.6vw,40px)}'
       '@media (min-width:901px){#sv-process .rt_hsStick{padding-top:clamp(8px,1.5vw,24px)}'
       '#sv-process .rt_scImg{aspect-ratio:16/9;height:auto}}</style>')

for page in PAGES:
    P = f'{ROOT}/{page}'
    s = open(P, encoding='utf-8').read()
    assert 'id="rtjs2"' in s and re.search(r'\.rt_hscroll[^{]*\{', s), f'{page}: scroller CSS/JS missing'
    steps = STEPS[page]
    n = len(steps)
    cards = ''.join(
        '<li class="rt_sc" style="--p:%d%%"><div class="rt_scImg x_img x_corners"><img src="%s" alt="%s" loading="lazy"></div>'
        '<div class="rt_scBody"><span class="rt_bar"></span><span class="rt_st">Step %d of %d</span><h3>%s</h3><p>%s</p></div></li>'
        % (round((k + 1) * 100 / n), src, alt, k + 1, n, t, d) for k, (t, d, src, alt) in enumerate(steps))
    NEW = ('<div class="rt_var" data-v="a" data-vk="hs"><div class="rt_hscroll"><div class="rt_hsStick">'
           '<div class="rt_hsBar"><span>Keep scrolling to move through the steps</span>'
           '<span class="rt_hsCount" data-word="Steps">Steps 1–3 of %d</span></div>'
           '<div class="rt_hsView"><ol class="rt_hsTrack">%s</ol></div></div></div></div>' % (n, cards))

    i = s.index('id="sv-process"')
    e = s.index('</section>', i)
    # section head (eyebrow + heading [+ body]); on a re-run it already sits inside the pinned part
    hm = re.search(r'<div class="cx_hrow(?: hiw_head)?">.*?</h2></div>(?:<p[^>]*>.*?</p>)?</div>', s[i:e], re.S)
    HEAD = hm.group(0).replace('class="cx_hrow hiw_head"', 'class="cx_hrow"')
    s = s[:i + hm.start()] + s[i + hm.end():]
    e = s.index('</section>', i)
    m = re.search(r'<div class="rt_var" data-v="a" data-vk="(?:cards|hs)">', s[i:e])
    st = i + m.start()
    depth = 0
    for mm in re.compile(r'<(/?)div\b[^>]*>').finditer(s, st):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            end = mm.end()
            break
    s = s[:st] + NEW + s[end:]
    s = s.replace('<div class="rt_hscroll"><div class="rt_hsStick">',
                  '<div class="rt_hscroll"><div class="rt_hsStick">' + HEAD.replace('class="cx_hrow"', 'class="cx_hrow hiw_head"'), 1)
    s = re.sub(r'<style id="hiwCss">.*?</style>', '', s, flags=re.S).replace('</head>', CSS + '</head>', 1)
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', P, 'cards', s.count('class="rt_sc"'))
