"""Incubation review variations for 4 sections (artifact only). Run after incpolish.py:
python3 incsections.py <in.html> <out.html>
Each section: A = original (hidden), B = new (default), review pill per section.
- trl (Measuring readiness): B = TRL scale explained: 3 zones (Research / iO Incubation / Acceleration) over TRL 1-9,
  then a FIF-style table aligned to the zones (where it stands, what it still needs, pathway).
- pathway (Validation pathway): B = readiness map chart: TRL x ARL, 6 next steps as points, arrows, incubation vs acceleration zone.
- recGain (Incubation support): B = the 6 support groups as photo cards.
- how-it-works (The incubation journey): B = overview diagram (01-02 once, 03-06 a test-and-learn loop, Stop exit),
  click a step for its detail panel.
- trl also has C (default): quick check (3 plain sentences) + 1-9 scale + one answer panel per stage.
- outcomes: B = the 4 outcome groups as photo cards."""
import re
import sys

SRC, OUT = sys.argv[1:3]
s = open(SRC, encoding='utf-8').read()
ARROW = ('<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" '
         'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHECK = ('<svg class="ir_ck" viewBox="0 0 18 18" aria-hidden="true"><circle cx="9" cy="9" r="9"/>'
         '<path d="M5.2 9.3l2.4 2.4 5-5.2" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
IO = '<span class="x_iO">iO</span>'


def body(sid, first):
    """(start, end) of a section's content after its head, up to the closing of its s_wrap."""
    a = s.index(f'id="{sid}"')
    st = s.index(first, a)
    sec_end = s.index('</section>', a)
    en = s.rindex('</div>', st, sec_end)
    return st, en


def wrap(sid, first, attr, new):
    global s
    st, en = body(sid, first)
    s = s[:st] + f'<div class="ir_a" {attr}="a" hidden>' + s[st:en] + '</div>' + new + s[en:]


# ---------------------------------------------------------------- 1. Measuring readiness
STEPS = re.findall(r'<div class="i_step"[^>]*><b>(\d)</b><span>(.*?)</span></div>', s)
assert len(STEPS) == 9
ZONES = [
    ('Research', 'TRL 1–3', 'r', 'Idea and early science, not yet proven to work.',
     'Further research or laboratory testing.', '<a href="science-research.html" class="c_blue">Research &amp; Science</a>'),
    (f'{IO}&nbsp;Incubation', 'TRL 4–6', 'i', 'Works in the lab, not yet proven in real conditions.',
     'Focused technical, user or commercial validation.', f'{IO}&nbsp;Incubation, this page'),
    ('Acceleration', 'TRL 7–9', 'a', 'Proven in operation and close to market.',
     'Operational validation, localization and commercial engagement.', '<a href="ivp-accelerator.html" class="c_blue">Unbreakable Harvest</a>'),
]
ROWS = ['Where it stands', 'What it still needs', 'Pathway']
cells = ''.join(f'<div class="ir_tL" style="--r:{r + 3}">{t}</div>' for r, t in enumerate(ROWS))
for g, (name, rng, k, stands, needs, path) in enumerate(ZONES):
    steps = ''.join(f'<li><span class="ir_sN">{n}</span><span class="ir_sD" aria-hidden="true"></span><span class="ir_sT">{t}</span></li>'
                    for n, t in STEPS[g * 3:g * 3 + 3])
    here = '<span class="ir_here">Our focus</span>' if k == 'i' else ''
    cells += (f'<div class="ir_tC ir_tB ir_z{k}" style="--c:{g + 2};--r:1"><b>{name}</b><span>{rng}</span>{here}</div>'
              f'<ol class="ir_tC ir_tS ir_z{k}" style="--c:{g + 2};--r:2">{steps}</ol>'
              + ''.join(f'<div class="ir_tC ir_tV ir_z{k}" style="--c:{g + 2};--r:{r + 3}" data-l="{ROWS[r]}">{v}</div>'
                        for r, v in enumerate([stands, needs, path])))
TRL_B = ('<div class="ir_v ir_trl" data-tv="b">'
         '<p class="ir_def"><b>TRL</b><span>Technology Readiness Level: a 1–9 scale for how proven a technology is, '
         'from early research to operational use.</span></p>'
         f'<div class="ir_tab">{cells}</div>'
         '<p class="x_cap ir_note">These ranges are indicative. The right pathway also depends on the evidence available and the questions that still need to be answered.</p></div>')
TRL_B = TRL_B.replace('data-tv="b">', 'data-tv="b" hidden>', 1)
# C: one question, a clean 1-9 scale, one answer panel per stage (self-check)
QS = {'r': 'It is still an idea or an early lab result.',
      'i': 'It works in the lab, but not yet in real conditions.',
      'a': 'It already works in real operations.'}
LOOK = {'r': 'Early science. The idea has not yet been proven to work.',
        'i': 'The technology works in the lab, but has not been proven where it will actually be used.',
        'a': 'The technology works in real operations and is close to market.'}
qbtn = ''.join(f'<button type="button" class="ir_cQ ir_c{k}" data-z="{k}" aria-pressed="{"true" if k == "i" else "false"}">'
               f'<span class="ir_cQd" aria-hidden="true"></span><span>{QS[k]}</span></button>' for k in 'ria')
scale = ''
for g, (name, rng, k, *_r) in enumerate(ZONES):
    segs = ''.join(f'<li><b>{n}</b><span>{t}</span></li>' for n, t in STEPS[g * 3:g * 3 + 3])
    scale += (f'<div class="ir_cZ ir_c{k}" data-z="{k}"><p class="ir_cZh"><b>{name}</b><span>{rng}</span></p>'
              f'<ol class="ir_cSeg">{segs}</ol></div>')
pans = ''
for g, (name, rng, k, stands, needs, path) in enumerate(ZONES):
    stl = ''.join(f'<li><b>TRL {n}</b> {t}</li>' for n, t in STEPS[g * 3:g * 3 + 3])
    pans += (f'<div class="ir_cP ir_c{k}" data-z="{k}"{"" if k == "i" else " hidden"}>'
             f'<div class="ir_cPh"><span class="ir_cYou">You are here</span><h3>{name}</h3><span class="ir_cRng">{rng}</span>'
             f'<ul class="ir_cStl">{stl}</ul></div>'
             f'<dl class="ir_cDl"><div><dt>What it looks like</dt><dd>{LOOK[k]}</dd></div>'
             f'<div><dt>What it still needs</dt><dd>{needs}</dd></div>'
             f'<div><dt>Where to go</dt><dd>{"You are in the right place: " + path.replace(", this page", "") + "." if k == "i" else path}</dd></div></dl></div>')
TRL_C = ('<div class="ir_v ir_trc" data-tv="c">'
         '<div class="ir_cTop"><div><span class="x_label">Quick check</span><p class="ir_cAsk">Which sentence best describes your technology today?</p></div>'
         f'<div class="ir_cQs">{qbtn}</div></div>'
         f'<div class="ir_cScale"><p class="ir_cKey"><b>TRL</b> Technology Readiness Level: how proven a technology is, from 1 (an idea) to 9 (in daily use).</p>'
         f'<div class="ir_cZs">{scale}</div></div>'
         f'<div class="ir_cPs">{pans}</div>'
         '<p class="x_cap ir_note">These ranges are indicative. The right pathway also depends on the evidence available and the questions that still need to be answered.</p></div>')
wrap('trl', '<div class="i_marker"', 'data-tv', TRL_B + TRL_C)

# ---------------------------------------------------------------- 2. Validation pathway
TABS = re.findall(r'<button class="f_areaTab"[^>]*><strong>(.*?)<small>(.*?)</small></strong>', s)
assert len(TABS) == 6, len(TABS)
PTS = [  # short label, x (TRL, %), y (from top: high ARL = 0), zone
    ('Further research', 13, 84, 'i'),
    ('Customer proof of concept', 60, 84, 'i'),
    ('Technical proof of concept', 20, 30, 'i'),
    ('Pilot', 45, 55, 'i'),
    ('Operational demonstration', 80, 40, 'a'),
    ('Commercial deployment', 88, 12, 'a'),
]
LINKS = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
lines = ''.join(f'<line x1="{PTS[a][1]}" y1="{PTS[a][2]}" x2="{PTS[b][1]}" y2="{PTS[b][2]}"/>' for a, b in LINKS)
pts = ''.join(f'<button type="button" class="ir_pt ir_p{z}" style="--x:{x}%;--y:{y}%" data-k="{i}" aria-label="{i + 1}. {TABS[i][0]}">'
              f'<b>{i + 1}</b><span>{lab}</span></button>' for i, (lab, x, y, z) in enumerate(PTS))
side = ''.join(f'<li><button type="button" class="ir_mI ir_p{PTS[i][3]}" data-k="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
               f'<b>{i + 1}</b><span class="ir_mT"><strong>{t}</strong><small>{c}</small></span>'
               f'<em>{"Incubation" if PTS[i][3] == "i" else "Acceleration"}</em></button></li>' for i, (t, c) in enumerate(TABS))
PATH_B = ('<div class="ir_v ir_map" data-pv="b"><div class="ir_mWrap">'
          '<div class="ir_chart"><span class="ir_ax ir_axY">Adoption readiness · ARL</span>'
          '<div class="ir_plot"><span class="ir_zone ir_zoneA"><i>Acceleration territory</i></span><i class="ir_zoneI">Incubation territory</i>'
          '<span class="ir_gl ir_gx1"></span><span class="ir_gl ir_gx2"></span><span class="ir_gl ir_gy1"></span><span class="ir_gl ir_gy2"></span>'
          '<span class="ir_tk ir_tkY" style="--p:16.7%">High</span><span class="ir_tk ir_tkY" style="--p:50%">Moderate</span><span class="ir_tk ir_tkY" style="--p:83.3%">Low</span>'
          '<span class="ir_tk ir_tkX" style="--p:16.7%">Low</span><span class="ir_tk ir_tkX" style="--p:50%">Moderate</span><span class="ir_tk ir_tkX" style="--p:83.3%">High</span>'
          f'<svg class="ir_lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>{pts}</div>'
          '<span class="ir_ax ir_axX">Technology readiness · TRL →</span></div>'
          '<div class="ir_mSide"><span class="x_label">Likely next step</span>'
          '<p class="ir_mHow">Find where a project sits today. The arrows show where the next experiment takes it.</p>'
          f'<ol class="ir_mList">{side}</ol>'
          '<div class="ir_mKey"><span class="ir_kI">Incubation territory</span><span class="ir_kA">Acceleration territory</span></div></div></div></div>')
wrap('pathway', '<div class="i_mx">', 'data-pv', PATH_B)

# ---------------------------------------------------------------- 3. Incubation support
st, en = body('recGain', '<div class="i_grps')
grps = re.findall(r'<div class="i_grp"[^>]*>(.*?</details>)</div>', s[st:en], flags=re.S)
assert len(grps) == 6, len(grps)
IMGS = [('fif_table.webp', 'A working session around a meeting table at Innovation Oasis'),
        ('lt_i_data.webp', 'A researcher at a microscope in an Innovation Oasis laboratory'),
        ('lt_l_farm.webp', 'Aerial view of farm plots and production fields'),
        ('fif_talk.webp', 'Partners in discussion during a working session'),
        ('lt_l_post.webp', 'Laboratory benches prepared for analysis and documentation'),
        ('lt_s_farm.webp', 'Inside a large research greenhouse at Innovation Oasis')]
cards = ''.join(f'<article class="ir_card"><figure class="ir_cImg"><img src="ivp/img/{f}" alt="{alt}" loading="lazy"></figure>'
                f'<div class="ir_cBody i_grp"><span class="ir_cN">{k + 1:02d}</span>{g}</div></article>'
                for k, (g, (f, alt)) in enumerate(zip(grps, IMGS)))
SUP_B = f'<div class="ir_v ir_sup" data-sv="b">{cards}</div>'
wrap('recGain', '<div class="i_grps', 'data-sv', SUP_B)

# ---------------------------------------------------------------- 4. Incubation journey
st, en = body('how-it-works', '<div class="i_js"')
seg = s[st:en]
pans = re.findall(r'<div class="i_jsPanel"[^>]*>(.*?)<div class="i_jsNav"', seg, flags=re.S)
assert len(pans) == 6, len(pans)
J = []
for p in pans:
    t = re.search(r'<h3[^>]*>(.*?)</h3>', p).group(1)
    lead = re.search(r'<p class="i_jsLead"[^>]*>(.*?)</p>', p).group(1)
    items = [re.sub(r'<svg.*?</svg>', '', x) for x in re.findall(r'<li[^>]*>(.*?)</li>', p)]
    note = re.search(r'<p class="i_jsNote"[^>]*>(.*?)</p>', p)
    dec = re.findall(r'<dt[^>]*>(.*?)</dt><dd[^>]*>(.*?)</dd>', p)
    out = re.search(r'<p class="i_jsOut"[^>]*><small>Output</small><span>(.*?)</span></p>', p).group(1)
    J.append((t, lead, items, note.group(1).split(' · ') if note else [], dec, out))
# B: overview diagram first (01-02 once, 03-06 a loop), click a step for its detail
ONE = ['What problem, for whom, and why it matters.',
       'What we already know, and what we are only assuming.',
       'Pick the one question that decides everything.',
       'Plan the smallest test that can answer it.',
       'Test it with real users, facilities and data.',
       'Continue, pivot or stop, based on the results.']
# desktop: (col,row) on a 7-col grid (cards on 1,3,5,7, arrows on 2,4,6); mobile: row on a 1-col grid
POS = [(1, 2, 2), (3, 2, 3), (5, 2, 5), (7, 2, 6), (7, 4, 7), (5, 4, 8)]
nodes = ''.join(f'<button type="button" class="ir_jT{" ir_jTl" if i >= 2 else ""}" role="tab" id="irjt-{i}" aria-controls="irjp-{i}" '
                f'aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" style="--dc:{c};--dr:{r};--mr:{m}">'
                f'<span class="ir_jN">{i + 1:02d}</span><span class="ir_jTt">{J[i][0]}</span><span class="ir_jOne">{ONE[i]}</span></button>'
                for i, (c, r, m) in enumerate(POS))
ARR = [('→', 2, 2), ('→', 4, 2), ('→', 6, 2), ('↓', 7, 3), ('←', 6, 4), ('↑', 5, 3)]
arrows = ''.join(f'<span class="ir_jA" aria-hidden="true" style="--dc:{c};--dr:{r}">{a}</span>' for a, c, r in ARR)
tabs = ('<span class="ir_jLab ir_jLabS" style="--dc:1/4;--dr:1;--mr:1">Getting started<i>Once, at the start</i></span>'
        '<span class="ir_jBg" aria-hidden="true"></span>'
        '<span class="ir_jLab ir_jLabL" style="--dc:5/8;--dr:1;--mr:4">Test-and-learn loop<i>Repeats until the evidence decides</i></span>'
        f'{nodes}{arrows}'
        '<span class="ir_jMid" aria-hidden="true" style="--dc:6;--dr:3">↻</span>'
        '<span class="ir_jBack" style="--mr:9">↻ Continue or pivot: back to 03 for the next cycle</span>'
        '<span class="ir_jA ir_jAx" aria-hidden="true" style="--dc:4;--dr:4">⇠</span>'
        '<p class="ir_jStop" style="--dc:1/4;--dr:4;--mr:10"><b>Stop</b><span>Stopping early is a result too. The learning is documented and preserved.</span></p>')
panels = ''
for i, (t, lead, items, note, dec, out) in enumerate(J):
    lst = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in items)
    chips = ''.join(f'<li>{x}</li>' for x in note)
    decs = ''.join(f'<div class="ir_dec ir_dec{k}"><dt>{a}</dt><dd>{b}</dd></div>' for k, (a, b) in enumerate(dec))
    cyc = '<span class="ir_jIn">Validation cycle</span>' if i >= 2 else ''
    panels += (f'<div class="ir_jP" role="tabpanel" id="irjp-{i}" aria-labelledby="irjt-{i}"{"" if i == 0 else " hidden"}>'
               f'<div class="ir_jHead"><span class="ir_big">{i + 1:02d}</span><div><span class="ir_of">Step {i + 1:02d} of 06{cyc}</span><h3>{t}</h3></div></div>'
               f'<p class="ir_jLead">{lead}</p>'
               f'<p class="ir_jOut"><small>Output</small><span>{out}</span></p><div class="ir_jR">'
               + (f'<ul class="ir_jList">{lst}</ul>' if lst else '')
               + (f'<ul class="ir_jChips">{chips}</ul>' if chips else '')
               + (f'<dl class="ir_jDec">{decs}</dl>' if decs else '')
               + ('<p class="ir_jLoop">Continue or pivot starts a new cycle from step 03.</p>' if i == 5 else '')
               + '</div></div>')
JOUR_B = ('<div class="ir_v ir_jt" data-jv="b"><p class="ir_jHow">Select a step to see what happens in it.</p>'
          f'<div class="ir_jd" role="tablist" aria-label="Incubation journey steps">{tabs}</div>'
          f'<div class="ir_jStage">{panels}<div class="ir_jFoot"><span class="ir_prog"><i style="--w:16.667%"></i></span>'
          '<span class="ir_cnt">01 / 06</span><span class="ir_nav"><button type="button" class="ir_pv" aria-label="Previous step">←</button>'
          '<button type="button" class="ir_nx" aria-label="Next step">→</button></span></div></div></div>')
wrap('how-it-works', '<div class="i_js"', 'data-jv', JOUR_B)

# ---------------------------------------------------------------- 5. Incubation outcomes
st, en = body('outcomes', '<div class="i_grps')
ogs = re.findall(r'<div class="i_grp"[^>]*>(.*?</ul>)</div>', s[st:en], flags=re.S)
assert len(ogs) == 4, len(ogs)
OIMG = [('lt_i_soil.webp', 'A researcher examining a sample in an Innovation Oasis laboratory',
         'What the team now knows that it did not know before.'),
        ('lt_i_trial.webp', 'Crop trial rows inside a large greenhouse',
         'What has been proven, and against what.'),
        ('lt_i_mol.webp', 'A scientist pipetting a sample at a laboratory bench',
         'What the work leaves behind, whatever the decision.'),
        ('cs_open.webp', 'A grower inspecting a crop in an open field',
         'Where the technology can go next.')]
ocards = ''.join(f'<article class="ir_oc"><figure class="ir_oImg"><img src="ivp/img/{f}" alt="{alt}" loading="lazy">'
                 f'<span class="ir_oN">{k + 1:02d}</span></figure>'
                 f'<div class="ir_oB i_grp">{g.replace("</h3>", f"</h3><p class=ir_oL>{one}</p>", 1)}</div></article>'
                 for k, (g, (f, alt, one)) in enumerate(zip(ogs, OIMG)))
wrap('outcomes', '<div class="i_grps', 'data-ov', f'<div class="ir_v ir_out" data-ov="b">{ocards}</div>')

L = 'var(--line,rgba(89,84,83,.18))'
CSS = f'''
[data-tv][hidden],[data-pv][hidden],[data-sv][hidden],[data-jv][hidden],[data-ov][hidden]{{display:none!important}}
.ir_v{{margin-top:clamp(40px,4.5vw,72px)}}
.ir_ck{{flex:none;width:18px;height:18px;margin-top:1px}}.ir_ck circle{{fill:var(--io,#3ca7d2)}}

/* 1. TRL scale + table */
#trl .ir_def{{display:flex;gap:18px;align-items:baseline;margin:0 0 clamp(28px,3vw,40px);padding:18px 22px;background:#fff;border-left:3px solid var(--io,#3ca7d2)}}
#trl .ir_def b{{font-size:clamp(1.5rem,2vw,1.75rem);font-weight:300;letter-spacing:-.02em;color:var(--io-ink,#1a6f96)}}
#trl .ir_def span{{font-size:.9375rem;line-height:1.55;color:var(--charcoal)}}
#trl .ir_tab{{display:grid;grid-template-columns:minmax(120px,1.1fr) repeat(3,minmax(0,3fr))}}
#trl .ir_tL{{grid-column:1;grid-row:var(--r);padding:18px 16px 18px 0;border-top:1px solid {L};font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#trl .ir_tC{{grid-column:var(--c);grid-row:var(--r);padding:18px 20px;margin:0}}
#trl .ir_tB{{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;border-top:3px solid rgba(89,84,83,.35);background:#fff}}
#trl .ir_tB b{{font-size:1.25rem;font-weight:400;color:var(--charcoal)}}
#trl .ir_tB span{{font-size:.8125rem;letter-spacing:.06em;color:var(--grey-ink)}}
#trl .ir_here{{margin-left:auto;padding:3px 10px;border-radius:999px;background:#fff;color:var(--io-ink,#1a6f96)!important;font-size:.6875rem!important;font-weight:500;letter-spacing:.12em!important;text-transform:uppercase}}
#trl .ir_tS{{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;position:relative;background:#fff;padding-top:22px;padding-bottom:22px}}
#trl .ir_tS::before{{content:"";position:absolute;left:0;right:0;top:calc(22px + 2.1rem + 15.5px);height:1px;background:rgba(89,84,83,.25)}}
#trl .ir_tS li{{display:flex;flex-direction:column;gap:8px;position:relative}}
#trl .ir_sN{{font-size:2.1rem;font-weight:300;line-height:1;letter-spacing:-.03em;color:rgba(89,84,83,.55)}}
#trl .ir_sD{{width:11px;height:11px;border-radius:50%;background:#fff;border:2px solid rgba(89,84,83,.45);position:relative;z-index:1;margin-top:2px}}
#trl .ir_sT{{font-size:.8125rem;line-height:1.4;color:var(--grey-ink)}}
#trl .ir_tV{{border-top:1px solid {L};font-size:.9375rem;line-height:1.5;color:var(--charcoal);background:#fff}}
#trl .ir_zi{{background:var(--io-ink,#1a6f96)!important;color:#fff}}
#trl .ir_tB.ir_zi{{border-top-color:var(--io,#3ca7d2)}}
#trl .ir_zi b,#trl .ir_zi .ir_sN,#trl .ir_tV.ir_zi{{color:#fff}}
#trl .ir_zi span,#trl .ir_zi .ir_sT{{color:rgba(255,255,255,.8)}}
#trl .ir_zi .ir_sD{{background:var(--io,#3ca7d2);border-color:#fff}}
#trl .ir_tS.ir_zi::before{{background:rgba(255,255,255,.4)}}
#trl .ir_tV.ir_zi{{border-top-color:rgba(255,255,255,.2)}}
#trl .ir_tV.ir_za a,#trl .ir_tV.ir_zr a{{text-decoration:underline;text-underline-offset:3px}}
#trl .ir_tB.ir_za{{border-top-color:#3aa57a}}
#trl .ir_note{{margin-top:20px}}
@media (min-width:1101px){{#trl .ir_tC.ir_zi{{box-shadow:0 0 0 1px var(--io-ink,#1a6f96)}}}}
@media (max-width:1100px){{
#trl .ir_tab{{grid-template-columns:minmax(0,1fr);row-gap:0}}
#trl .ir_tL{{display:none}}
#trl .ir_tC{{grid-column:1;grid-row:auto}}
#trl .ir_tB{{margin-top:20px}}
#trl .ir_tV::before{{content:attr(data-l);display:block;margin-bottom:6px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#trl .ir_tV.ir_zi::before{{color:rgba(255,255,255,.7)}}
}}
@media (max-width:600px){{#trl .ir_def{{flex-direction:column;gap:6px}}#trl .ir_sN{{font-size:1.75rem}}#trl .ir_tS::before{{top:calc(22px + 1.75rem + 15.5px)}}}}

/* 2. readiness map */
#pathway .ir_mWrap{{display:grid;gap:clamp(28px,3vw,48px)}}
#pathway .ir_chart{{position:relative;padding:0 0 0 0}}
#pathway .ir_ax{{display:block;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#pathway .ir_axY{{margin-bottom:14px}}#pathway .ir_axX{{margin-top:34px;text-align:right}}
#pathway .ir_plot{{position:relative;aspect-ratio:4/3;margin-left:72px;background:rgba(60,167,210,.07);border-left:1px solid rgba(89,84,83,.35);border-bottom:1px solid rgba(89,84,83,.35)}}
#pathway .ir_zone{{position:absolute;left:66.67%;right:0;top:0;bottom:33.33%;background:rgba(58,165,122,.12);border-left:1px dashed rgba(58,165,122,.6);border-bottom:1px dashed rgba(58,165,122,.6)}}
#pathway .ir_zone i,#pathway .ir_zoneI{{position:absolute;font-style:normal;font-size:.6875rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase}}
#pathway .ir_zone i{{right:10px;top:10px;color:#2f8763}}
#pathway .ir_zoneI{{left:10px;top:10px;color:var(--io-ink,#1a6f96)}}
#pathway .ir_gl{{position:absolute;background:rgba(89,84,83,.1)}}
#pathway .ir_gx1,#pathway .ir_gx2{{top:0;bottom:0;width:1px}}#pathway .ir_gx1{{left:33.33%}}#pathway .ir_gx2{{left:66.67%}}
#pathway .ir_gy1,#pathway .ir_gy2{{left:0;right:0;height:1px}}#pathway .ir_gy1{{top:33.33%}}#pathway .ir_gy2{{top:66.67%}}
#pathway .ir_tk{{position:absolute;font-size:.75rem;color:var(--grey-ink)}}
#pathway .ir_tkY{{right:calc(100% + 12px);top:var(--p);transform:translateY(-50%);white-space:nowrap}}
#pathway .ir_tkX{{top:calc(100% + 10px);left:var(--p);transform:translateX(-50%)}}
#pathway .ir_lines{{position:absolute;inset:0;width:100%;height:100%;overflow:visible}}
#pathway .ir_lines line{{stroke:var(--io-ink,#1a6f96);stroke-width:1.5;stroke-dasharray:5 5;vector-effect:non-scaling-stroke;opacity:.55}}
#pathway .ir_pt{{position:absolute;left:var(--x);top:var(--y);transform:translate(-50%,-50%);display:flex;align-items:center;gap:8px;padding:0;border:0;background:none;cursor:pointer;font:inherit;z-index:2}}
#pathway .ir_pt b{{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#fff;border:2px solid var(--io-ink,#1a6f96);color:var(--io-ink,#1a6f96);font-size:.875rem;font-weight:500;transition:background .25s,color .25s,transform .25s}}
#pathway .ir_pa b{{border-color:#2f8763;color:#2f8763}}
#pathway .ir_pt span{{position:absolute;left:calc(100% - 0px);top:50%;transform:translateY(-50%);margin-left:8px;white-space:nowrap;font-size:.8125rem;color:var(--charcoal);background:rgba(255,255,255,.9);padding:2px 8px}}
#pathway .ir_pt[data-k="1"] span,#pathway .ir_pt[data-k="4"] span,#pathway .ir_pt[data-k="5"] span{{left:auto;right:100%;margin:0 8px 0 0}}
#pathway .ir_pt[data-k="0"] span{{left:50%;top:calc(100% + 8px);transform:translateX(-50%);margin:0}}
#pathway .ir_pt.is-on b{{background:var(--io-ink,#1a6f96);color:#fff;transform:scale(1.15)}}
#pathway .ir_pa.is-on b{{background:#2f8763}}
#pathway .ir_pt.is-on span{{background:var(--charcoal);color:#fff}}
#pathway .ir_mSide{{display:flex;flex-direction:column;gap:14px}}
#pathway .ir_mHow{{margin:0;font-size:.9375rem;line-height:1.55;color:var(--grey-ink)}}
#pathway .ir_mList{{list-style:none;margin:0;padding:0;border-top:1px solid {L}}}
#pathway .ir_mI{{width:100%;display:flex;gap:14px;align-items:flex-start;text-align:left;padding:14px 12px;border:0;border-bottom:1px solid {L};border-left:3px solid transparent;background:transparent;cursor:pointer;font:inherit;transition:background .25s}}
#pathway .ir_mI:hover{{background:rgba(255,255,255,.7)}}
#pathway .ir_mI[aria-pressed="true"]{{background:#fff;border-left-color:var(--io-ink,#1a6f96)}}
#pathway .ir_mI.ir_pa[aria-pressed="true"]{{border-left-color:#2f8763}}
#pathway .ir_mI>b{{flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;border:1.5px solid var(--io-ink,#1a6f96);color:var(--io-ink,#1a6f96);font-size:.75rem;font-weight:500}}
#pathway .ir_mI.ir_pa>b{{border-color:#2f8763;color:#2f8763}}
#pathway .ir_mT{{display:flex;flex-direction:column;gap:3px;flex:1;min-width:0}}
#pathway .ir_mT strong{{font-size:.9375rem;font-weight:400;line-height:1.35;color:var(--charcoal)}}
#pathway .ir_mT small{{font-size:.75rem;color:var(--grey-ink)}}
#pathway .ir_mI em{{font-style:normal;font-size:.625rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--io-ink,#1a6f96);padding-top:5px}}
#pathway .ir_mI.ir_pa em{{color:#2f8763}}
#pathway .ir_mKey{{display:flex;gap:20px;flex-wrap:wrap;font-size:.75rem;color:var(--grey-ink)}}
#pathway .ir_mKey span{{display:inline-flex;gap:8px;align-items:center}}
#pathway .ir_mKey span::before{{content:"";width:14px;height:10px;background:rgba(60,167,210,.2);border:1px solid var(--io,#3ca7d2)}}
#pathway .ir_mKey .ir_kA::before{{background:rgba(58,165,122,.2);border:1px dashed #3aa57a}}
@media (min-width:1101px){{#pathway .ir_mWrap{{grid-template-columns:minmax(0,7fr) minmax(0,5fr);align-items:start}}}}
@media (max-width:600px){{
#pathway .ir_plot{{margin-left:56px;aspect-ratio:1/1}}
#pathway .ir_pt span{{display:none}}
#pathway .ir_pt b{{width:28px;height:28px}}
#pathway .ir_zone i,#pathway .ir_zoneI{{font-size:.5625rem}}
}}

/* 3. support cards */
#recGain .ir_sup{{display:grid;gap:var(--G,32px)}}
#recGain .ir_card{{display:flex;flex-direction:column;background:#fff}}
#recGain .ir_cImg{{margin:0;aspect-ratio:16/10;overflow:hidden}}
#recGain .ir_cImg img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s cubic-bezier(.32,.72,0,1)}}
#recGain .ir_card:hover .ir_cImg img{{transform:scale(1.04)}}
#recGain .ir_cBody{{padding:22px 24px 8px;border-top:3px solid var(--io,#3ca7d2);flex:1}}
#recGain .ir_cN{{display:block;margin-bottom:8px;font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink,#1a6f96)}}
#recGain .ir_cBody h3{{margin-top:0}}
@media (min-width:1101px){{#recGain .ir_sup{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media (min-width:601px) and (max-width:1100px){{#recGain .ir_sup{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}

/* 4. journey tabs */
#how-it-works .ir_jHow{{margin:0 0 18px;font-size:.875rem;color:var(--grey-ink)}}
#how-it-works .ir_jd{{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 44px minmax(0,1fr) 44px minmax(0,1fr) 44px minmax(0,1fr);grid-template-rows:auto auto 44px auto;margin-bottom:clamp(28px,3vw,44px)}}
#how-it-works .ir_jd>*{{grid-column:var(--dc);grid-row:var(--dr)}}
#how-it-works .ir_jLab{{display:flex;flex-direction:column;gap:2px;padding:0 0 14px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jLab i{{font-style:normal;font-weight:400;letter-spacing:0;text-transform:none;font-size:.8125rem;color:var(--grey-ink)}}
#how-it-works .ir_jLabL{{padding-left:0}}
#how-it-works .ir_jBg{{grid-area:1/5/5/8;margin:-18px -18px -18px -18px;background:rgba(60,167,210,.08);border:1px dashed rgba(26,111,150,.45);z-index:0}}
#how-it-works .ir_jT{{position:relative;z-index:1;display:flex;flex-direction:column;gap:6px;text-align:left;padding:18px 18px 20px;background:#fff;border:1px solid {L};border-top:3px solid rgba(89,84,83,.35);cursor:pointer;font:inherit;color:var(--charcoal);transition:background .3s,color .3s,box-shadow .3s}}
#how-it-works .ir_jTl{{border-top-color:var(--io,#3ca7d2)}}
#how-it-works .ir_jT:hover{{box-shadow:0 8px 24px rgba(26,111,150,.12)}}
#how-it-works .ir_jT[aria-selected="true"]{{background:var(--io-ink,#1a6f96);border-color:var(--io-ink,#1a6f96);border-top-color:var(--io,#3ca7d2);color:#fff}}
#how-it-works .ir_jN{{font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jTt{{font-size:1.0625rem;line-height:1.3}}
#how-it-works .ir_jOne{{font-size:.8125rem;line-height:1.45;color:var(--grey-ink)}}
#how-it-works .ir_jT[aria-selected="true"] .ir_jN,#how-it-works .ir_jT[aria-selected="true"] .ir_jOne{{color:rgba(255,255,255,.85)}}
#how-it-works .ir_jA{{position:relative;z-index:1;display:grid;place-items:center;font-size:1.25rem;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jAx{{color:rgba(89,84,83,.6)}}
#how-it-works .ir_jMid{{position:relative;z-index:1;display:grid;place-items:center;font-size:1.5rem;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jBack{{display:none}}
#how-it-works .ir_jStop{{position:relative;z-index:1;align-self:center;margin:0;display:flex;flex-direction:column;gap:4px;padding:16px 18px;border:1px dashed rgba(89,84,83,.45);background:#fff}}
#how-it-works .ir_jStop b{{font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--grey-ink)}}
#how-it-works .ir_jStop span{{font-size:.875rem;line-height:1.5;color:var(--charcoal)}}
#how-it-works .ir_jR{{display:flex;flex-direction:column;gap:16px}}
#how-it-works .ir_jStage{{background:#f4f5f5;padding:clamp(24px,3.2vw,48px);display:flex;flex-direction:column}}
#how-it-works .ir_jP{{flex:1;animation:irIn .45s cubic-bezier(.32,.72,0,1)}}
@keyframes irIn{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
#how-it-works .ir_jHead{{display:flex;gap:24px;align-items:flex-end;margin-bottom:24px}}
#how-it-works .ir_big{{font-size:clamp(3rem,5vw,4.5rem);font-weight:300;line-height:.85;letter-spacing:-.04em;color:var(--io,#3ca7d2)}}
#how-it-works .ir_of{{display:flex;gap:10px;align-items:center;margin-bottom:8px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jIn{{padding:2px 8px;border-radius:999px;background:rgba(60,167,210,.15);letter-spacing:.1em}}
#how-it-works .ir_jHead h3{{margin:0;font-size:clamp(1.5rem,2.2vw,2rem);font-weight:300;line-height:1.1;letter-spacing:-.02em;color:var(--charcoal)}}
#how-it-works .ir_jLead{{margin:0 0 20px;max-width:46em;font-size:1rem;line-height:1.6;color:var(--charcoal)}}
#how-it-works .ir_jList{{list-style:none;margin:0;padding:0;display:grid;gap:0 28px;border-top:1px solid {L}}}
#how-it-works .ir_jList li{{display:flex;gap:12px;align-items:flex-start;padding:13px 0;border-bottom:1px solid {L};font-size:.9375rem;line-height:1.4;color:var(--charcoal)}}
#how-it-works .ir_jChips{{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px}}
#how-it-works .ir_jChips li{{padding:8px 16px;border-radius:999px;background:#fff;border:1px solid rgba(60,167,210,.5);font-size:.875rem;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jDec{{margin:0;display:grid;gap:12px}}
#how-it-works .ir_dec{{padding:16px 18px;background:#fff;border-top:3px solid var(--io,#3ca7d2)}}
#how-it-works .ir_dec1{{border-top-color:#e2a33a}}#how-it-works .ir_dec2{{border-top-color:rgba(89,84,83,.6)}}
#how-it-works .ir_dec dt{{margin-bottom:6px;font-size:1.0625rem;color:var(--charcoal)}}
#how-it-works .ir_dec dd{{margin:0;font-size:.875rem;line-height:1.55;color:var(--grey-ink)}}
#how-it-works .ir_jOut{{display:flex;flex-direction:column;gap:4px;margin:22px 0 0;padding:14px 18px;background:#fff;border-left:3px solid var(--io-ink,#1a6f96)}}
#how-it-works .ir_jOut small{{font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jOut span{{font-size:.9375rem;color:var(--charcoal)}}
#how-it-works .ir_jLoop{{margin:12px 0 0;font-size:.8125rem;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jFoot{{display:flex;align-items:center;gap:20px;margin-top:28px}}
#how-it-works .ir_prog{{flex:1;height:2px;background:rgba(60,167,210,.25);position:relative}}
#how-it-works .ir_prog i{{position:absolute;left:0;top:0;bottom:0;width:var(--w);background:var(--io-ink,#1a6f96);transition:width .4s}}
#how-it-works .ir_cnt{{font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_nav{{display:flex;gap:8px}}
#how-it-works .ir_nav button{{width:44px;height:44px;border-radius:50%;border:1px solid var(--io-ink,#1a6f96);background:transparent;color:var(--io-ink,#1a6f96);cursor:pointer;font:inherit}}
#how-it-works .ir_nav button:hover{{background:var(--io-ink,#1a6f96);color:#fff}}
@media (min-width:901px){{
#how-it-works .ir_jP{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);column-gap:clamp(32px,4vw,64px);align-content:start}}
#how-it-works .ir_jP>*{{grid-column:1;align-self:start}}#how-it-works .ir_jP>.ir_jR{{grid-column:2;grid-row:1/span 3}}
#how-it-works .ir_jList{{grid-template-columns:1fr}}#how-it-works .ir_jDec{{grid-template-columns:repeat(3,1fr)}}
}}
@media (max-width:900px){{
#how-it-works .ir_jd{{grid-template-columns:minmax(0,1fr);grid-template-rows:none;row-gap:30px}}
#how-it-works .ir_jd>*{{grid-column:1;grid-row:var(--mr)}}
#how-it-works .ir_jA,#how-it-works .ir_jMid{{display:none}}
#how-it-works .ir_jLab{{padding:0}}#how-it-works .ir_jLabL{{padding-top:10px}}
#how-it-works .ir_jBg{{grid-area:4/1/10/2;margin:-4px -14px -14px}}
#how-it-works .ir_jT:not([style*="--mr:2"]):not([style*="--mr:5"])::before{{content:"↓";position:absolute;left:22px;top:-27px;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jBack{{display:block;position:relative;z-index:1;font-size:.8125rem;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jT{{padding:14px 16px 16px}}
#how-it-works .ir_jP>.ir_jR{{margin-top:20px}}
}}
@media (max-width:1100px){{#how-it-works .ir_jHead{{flex-direction:column;align-items:flex-start;gap:12px}}#how-it-works .ir_jHead>div{{align-self:stretch}}}}
/* 1C. readiness quick check */
#trl .ir_trc{{--cr:rgba(89,84,83,.55);--ci:var(--io-ink,#1a6f96);--ca:#2f8763}}
#trl .ir_cTop{{display:grid;gap:18px 48px;margin-bottom:clamp(28px,3vw,40px)}}
#trl .ir_cAsk{{margin:8px 0 0;font-size:clamp(1.25rem,1.7vw,1.5rem);font-weight:300;line-height:1.3;color:var(--charcoal);max-width:20em}}
#trl .ir_cQs{{display:grid;gap:10px}}
#trl .ir_cQ{{display:flex;gap:14px;align-items:center;width:100%;text-align:left;padding:14px 18px;background:#fff;border:1px solid {L};cursor:pointer;font:inherit;font-size:.9375rem;line-height:1.4;color:var(--charcoal);transition:border-color .25s,box-shadow .25s}}
#trl .ir_cQ:hover{{border-color:var(--io,#3ca7d2)}}
#trl .ir_cQd{{flex:none;width:18px;height:18px;border-radius:50%;border:1.5px solid rgba(89,84,83,.45);display:grid;place-items:center}}
#trl .ir_cQ[aria-pressed="true"]{{border-color:var(--ci);box-shadow:inset 3px 0 0 var(--ci)}}
#trl .ir_cQ[aria-pressed="true"] .ir_cQd{{border-color:var(--ci)}}
#trl .ir_cQ[aria-pressed="true"] .ir_cQd::after{{content:"";width:8px;height:8px;border-radius:50%;background:var(--ci)}}
#trl .ir_cKey{{margin:0 0 16px;font-size:.875rem;line-height:1.5;color:var(--grey-ink)}}
#trl .ir_cKey b{{margin-right:8px;font-weight:500;color:var(--ci)}}
#trl .ir_cZs{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}}
#trl .ir_cZ{{--z:var(--cr);opacity:.45;transition:opacity .35s}}
#trl .ir_cZ.ir_ci{{--z:var(--ci)}}#trl .ir_cZ.ir_ca{{--z:var(--ca)}}
#trl .ir_cZ.is-on{{opacity:1}}
#trl .ir_cZh{{display:flex;gap:10px;align-items:baseline;margin:0 0 10px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--z)}}
#trl .ir_cZh b{{font-weight:500}}#trl .ir_cZh span{{color:var(--grey-ink);letter-spacing:.08em}}
#trl .ir_cSeg{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}}
#trl .ir_cSeg li{{display:flex;flex-direction:column;gap:8px;padding:12px 12px 14px;background:#fff;border-top:6px solid var(--z)}}
#trl .ir_cZ.is-on .ir_cSeg li{{background:color-mix(in srgb,var(--z) 8%,#fff)}}
#trl .ir_cSeg b{{font-size:1.75rem;font-weight:300;line-height:1;letter-spacing:-.03em;color:var(--z)}}
#trl .ir_cSeg span{{font-size:.75rem;line-height:1.4;color:var(--grey-ink)}}
#trl .ir_cPs{{margin-top:clamp(20px,2.4vw,32px)}}
#trl .ir_cP{{display:grid;gap:0;background:#fff;border-top:3px solid var(--cr);animation:irIn .45s cubic-bezier(.32,.72,0,1)}}
#trl .ir_cP.ir_ca{{border-top-color:var(--ca)}}
#trl .ir_cP.ir_ci{{background:var(--ci);border-top-color:var(--io,#3ca7d2);color:#fff}}
#trl .ir_cPh{{padding:clamp(20px,2.4vw,32px)}}
#trl .ir_cYou{{display:inline-block;margin-bottom:12px;padding:3px 10px;border-radius:999px;background:rgba(89,84,83,.1);font-size:.6875rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--charcoal)}}
#trl .ir_cP.ir_ci .ir_cYou{{background:#fff;color:var(--ci)}}
#trl .ir_cPh h3{{margin:0;font-size:clamp(1.5rem,2.2vw,2rem);font-weight:300;line-height:1.1;letter-spacing:-.02em;color:inherit}}
#trl .ir_cRng{{display:block;margin-top:6px;font-size:.875rem;letter-spacing:.06em;opacity:.8}}
#trl .ir_cStl{{display:none;list-style:none;margin:14px 0 0;padding:0;font-size:.8125rem;line-height:1.5;opacity:.85}}
#trl .ir_cStl b{{font-weight:500}}
#trl .ir_cDl{{margin:0;display:grid}}
#trl .ir_cDl>div{{padding:clamp(20px,2.4vw,32px);border-top:1px solid {L}}}
#trl .ir_cP.ir_ci .ir_cDl>div{{border-color:rgba(255,255,255,.2)}}
#trl .ir_cDl dt{{margin-bottom:8px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#trl .ir_cP.ir_ci dt{{color:rgba(255,255,255,.75)}}
#trl .ir_cDl dd{{margin:0;font-size:1rem;line-height:1.55}}
#trl .ir_cP:not(.ir_ci) dd a{{text-decoration:underline;text-underline-offset:3px}}
@media (min-width:1101px){{
#trl .ir_cTop{{grid-template-columns:minmax(0,5fr) minmax(0,7fr);align-items:end}}
#trl .ir_cP{{grid-template-columns:minmax(0,3fr) minmax(0,9fr)}}
#trl .ir_cDl{{grid-template-columns:repeat(3,minmax(0,1fr))}}
#trl .ir_cDl>div{{border-top:0;border-left:1px solid {L}}}
}}
@media (max-width:1100px){{#trl .ir_cSeg span{{display:none}}#trl .ir_cStl{{display:block}}}}
@media (max-width:600px){{
#trl .ir_cZs{{gap:4px}}#trl .ir_cSeg{{gap:2px}}#trl .ir_cSeg li{{padding:8px 4px 10px;align-items:center}}
#trl .ir_cSeg b{{font-size:1.25rem}}
#trl .ir_cZh{{flex-direction:column;gap:2px;font-size:.5625rem;letter-spacing:.1em}}
}}

/* 5. outcomes with photos */
#outcomes .ir_out{{display:grid;gap:var(--G,32px)}}
#outcomes .ir_oc{{display:flex;flex-direction:column;background:#fff}}
#outcomes .ir_oImg{{position:relative;margin:0;aspect-ratio:4/3;overflow:hidden}}
#outcomes .ir_oImg img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s cubic-bezier(.32,.72,0,1)}}
#outcomes .ir_oc:hover .ir_oImg img{{transform:scale(1.04)}}
#outcomes .ir_oN{{position:absolute;left:0;bottom:0;padding:10px 14px;background:var(--io-ink,#1a6f96);color:#fff;font-size:.75rem;font-weight:500;letter-spacing:.12em}}
#outcomes .ir_oB{{flex:1;padding:22px 22px 8px;border-top:3px solid var(--io,#3ca7d2)}}
#outcomes .ir_oB h3{{margin-top:0}}
#outcomes .ir_oL{{margin:-4px 0 12px;font-size:.875rem;line-height:1.5;color:var(--grey-ink)}}
@media (min-width:1101px){{#outcomes .ir_out{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}
@media (min-width:601px) and (max-width:1100px){{#outcomes .ir_out{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
/* review pills reuse .ip_fab from incpolish */
'''
def fab(sid, at, lab, vs, on):
    return (f'<nav class="ip_fab" data-for="{sid}" data-attr="{at}" aria-label="{lab} layout (review)"><span>{lab}</span>'
            + ''.join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if v == on else "false"}">{v.upper()}</button>' for v in vs) + '</nav>')


FABS = (fab('trl', 'data-tv', 'Readiness', 'abc', 'c') + fab('pathway', 'data-pv', 'Pathway', 'ab', 'b')
        + fab('recGain', 'data-sv', 'Support', 'ab', 'b') + fab('how-it-works', 'data-jv', 'Journey', 'ab', 'b')
        + fab('outcomes', 'data-ov', 'Outcomes', 'ab', 'b'))
JS = '''<script id="incSectionsJs">(function(){
var m=document.querySelector('#pathway .ir_map');if(m){var pts=[].slice.call(m.querySelectorAll('.ir_pt')),its=[].slice.call(m.querySelectorAll('.ir_mI'));
function on(k){pts.forEach(function(p){p.classList.toggle('is-on',+p.dataset.k===k)});its.forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.k===k?'true':'false')})}
pts.concat(its).forEach(function(e){e.addEventListener('click',function(){on(+e.dataset.k)});e.addEventListener('mouseenter',function(){if(matchMedia('(hover:hover)').matches)on(+e.dataset.k)})});on(0)}
var c=document.querySelector('#trl .ir_trc');if(c){var qs=[].slice.call(c.querySelectorAll('.ir_cQ')),zs=[].slice.call(c.querySelectorAll('.ir_cZ')),cp=[].slice.call(c.querySelectorAll('.ir_cP'));
function z(k){qs.forEach(function(q){q.setAttribute('aria-pressed',q.dataset.z===k?'true':'false')});zs.forEach(function(e){e.classList.toggle('is-on',e.dataset.z===k)});cp.forEach(function(e){e.hidden=e.dataset.z!==k});if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)}
qs.forEach(function(q){q.addEventListener('click',function(){z(q.dataset.z)})});zs.forEach(function(e){e.style.cursor='pointer';e.addEventListener('click',function(){z(e.dataset.z)})});z('i')}
var r=document.querySelector('#how-it-works .ir_jt');if(!r)return;var ts=[].slice.call(r.querySelectorAll('.ir_jT')),ps=[].slice.call(r.querySelectorAll('.ir_jP')),cnt=r.querySelector('.ir_cnt'),bar=r.querySelector('.ir_prog i'),cur=0;
function go(i,focus){i=(i+ts.length)%ts.length;cur=i;ts.forEach(function(t,k){t.setAttribute('aria-selected',k===i?'true':'false');t.tabIndex=k===i?0:-1});ps.forEach(function(p,k){p.hidden=k!==i});cnt.textContent=('0'+(i+1)).slice(-2)+' / 06';bar.style.setProperty('--w',((i+1)/ts.length*100)+'%');if(focus)ts[i].focus();
if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)}
ts.forEach(function(t,k){t.addEventListener('click',function(){go(k);if(innerWidth<=900){var y=r.querySelector('.ir_jStage').getBoundingClientRect().top+scrollY-90;if(window.__lenis)__lenis.scrollTo(y);else scrollTo({top:y,behavior:'smooth'})}});t.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key==='ArrowRight'){e.preventDefault();go(cur+1,1)}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){e.preventDefault();go(cur-1,1)}})});
r.querySelector('.ir_pv').addEventListener('click',function(){go(cur-1)});r.querySelector('.ir_nx').addEventListener('click',function(){go(cur+1)})})();</script>'''
# pills must exist before incPolishJs binds them: insert right before that script
k = s.index('<script id="incPolishJs">')
s = s[:k] + f'<style id="incSectionsCss">{CSS}</style>' + FABS + s[k:]
k = s.rfind('</body>')
s = s[:k] + JS + s[k:]
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', OUT)
