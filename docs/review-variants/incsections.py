"""Incubation review variations for 4 sections (artifact only). Run after incpolish.py:
python3 incsections.py <in.html> <out.html>
Each section: A = original (hidden), B = new (default), review pill per section.
- trl (Measuring readiness): B = TRL scale explained: 3 zones (Research / iO Incubation / Acceleration) over TRL 1-9,
  then a FIF-style table aligned to the zones (where it stands, what it still needs, pathway).
- pathway (Validation pathway): B = readiness map chart: TRL x ARL, 6 next steps as points, arrows, incubation vs acceleration zone.
- recGain (Incubation support): B = the 6 support groups as photo cards.
- how-it-works (The incubation journey): B = iO Sense style tabs, steps 03-06 marked as the repeating validation cycle."""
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
wrap('trl', '<div class="i_marker"', 'data-tv', TRL_B)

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
tabs = ''
for i, (t, lead, items, note, dec, out) in enumerate(J):
    btn = (f'<button type="button" class="ir_jT" role="tab" id="irjt-{i}" aria-controls="irjp-{i}" aria-selected="{"true" if i == 0 else "false"}" '
           f'tabindex="{0 if i == 0 else -1}"><span class="ir_jN">{i + 1:02d}</span><span class="ir_jTt">{t}</span><span class="ir_jAr" aria-hidden="true">→</span></button>')
    if i == 2:
        tabs += '<div class="ir_jCyc"><span class="ir_jCycL">Validation cycle<i>Repeats until the evidence decides</i></span>'
    tabs += btn
    if i == 5:
        tabs += '</div>'
panels = ''
for i, (t, lead, items, note, dec, out) in enumerate(J):
    lst = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in items)
    chips = ''.join(f'<li>{x}</li>' for x in note)
    decs = ''.join(f'<div class="ir_dec ir_dec{k}"><dt>{a}</dt><dd>{b}</dd></div>' for k, (a, b) in enumerate(dec))
    cyc = '<span class="ir_jIn">Validation cycle</span>' if i >= 2 else ''
    panels += (f'<div class="ir_jP" role="tabpanel" id="irjp-{i}" aria-labelledby="irjt-{i}"{"" if i == 0 else " hidden"}>'
               f'<div class="ir_jHead"><span class="ir_big">{i + 1:02d}</span><div><span class="ir_of">Step {i + 1:02d} of 06{cyc}</span><h3>{t}</h3></div></div>'
               f'<p class="ir_jLead">{lead}</p>'
               + (f'<ul class="ir_jList">{lst}</ul>' if lst else '')
               + (f'<ul class="ir_jChips">{chips}</ul>' if chips else '')
               + (f'<dl class="ir_jDec">{decs}</dl>' if decs else '')
               + f'<p class="ir_jOut"><small>Output</small><span>{out}</span></p>'
               + ('<p class="ir_jLoop">Continue or pivot starts a new cycle from step 03.</p>' if i == 5 else '')
               + '</div>')
JOUR_B = ('<div class="ir_v ir_jt" data-jv="b"><div class="ir_jWrap">'
          f'<div class="ir_jList0" role="tablist" aria-orientation="vertical">{tabs}</div>'
          f'<div class="ir_jStage">{panels}<div class="ir_jFoot"><span class="ir_prog"><i style="--w:16.667%"></i></span>'
          '<span class="ir_cnt">01 / 06</span><span class="ir_nav"><button type="button" class="ir_pv" aria-label="Previous step">←</button>'
          '<button type="button" class="ir_nx" aria-label="Next step">→</button></span></div></div></div></div>')
wrap('how-it-works', '<div class="i_js"', 'data-jv', JOUR_B)

L = 'var(--line,rgba(89,84,83,.18))'
CSS = f'''
[data-tv][hidden],[data-pv][hidden],[data-sv][hidden],[data-jv][hidden]{{display:none!important}}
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
#how-it-works .ir_jWrap{{display:grid;gap:var(--G,32px);align-items:stretch}}
#how-it-works .ir_jList0{{display:flex;flex-direction:column;border-top:1px solid {L}}}
#how-it-works .ir_jT{{width:100%;display:flex;gap:16px;align-items:center;text-align:left;padding:18px 18px 18px 20px;background:#fff;border:0;border-bottom:1px solid {L};border-left:3px solid transparent;cursor:pointer;font:inherit;color:var(--charcoal);transition:background .3s,color .3s}}
#how-it-works .ir_jT:hover{{background:rgba(60,167,210,.06)}}
#how-it-works .ir_jT[aria-selected="true"]{{background:var(--io-ink,#1a6f96);color:#fff;border-left-color:var(--io,#3ca7d2)}}
#how-it-works .ir_jN{{font-size:.75rem;font-weight:500;letter-spacing:.12em;opacity:.8;min-width:20px}}
#how-it-works .ir_jTt{{flex:1;font-size:1.0625rem;line-height:1.3}}
#how-it-works .ir_jAr{{opacity:0;transform:translateX(-6px);transition:opacity .3s,transform .3s}}
#how-it-works .ir_jT[aria-selected="true"] .ir_jAr{{opacity:1;transform:none}}
#how-it-works .ir_jCyc{{position:relative;margin:14px 0 0;padding-left:0;border-left:0}}
#how-it-works .ir_jCycL{{display:flex;flex-direction:column;gap:2px;padding:10px 0 10px 20px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96);border-bottom:1px solid {L}}}
#how-it-works .ir_jCycL i{{font-style:normal;font-weight:400;letter-spacing:0;text-transform:none;font-size:.8125rem;color:var(--grey-ink)}}
#how-it-works .ir_jCyc::before{{content:"↻";position:absolute;right:16px;top:12px;font-size:1.125rem;color:var(--io-ink,#1a6f96)}}
#how-it-works .ir_jCyc .ir_jT{{background:rgba(60,167,210,.05)}}
#how-it-works .ir_jCyc .ir_jT[aria-selected="true"]{{background:var(--io-ink,#1a6f96)}}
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
@media (min-width:901px){{#how-it-works .ir_jWrap{{grid-template-columns:minmax(0,4fr) minmax(0,8fr)}}#how-it-works .ir_jList{{grid-template-columns:1fr 1fr}}#how-it-works .ir_jDec{{grid-template-columns:repeat(3,1fr)}}}}
@media (max-width:900px){{
#how-it-works .ir_jList0{{flex-direction:row;overflow-x:auto;scrollbar-width:none;border-top:0;margin:0 calc(-1 * var(--gutter,20px));padding:0 var(--gutter,20px) 4px;gap:8px}}
#how-it-works .ir_jCyc{{display:contents}}#how-it-works .ir_jCycL,#how-it-works .ir_jCyc::before{{display:none}}
#how-it-works .ir_jT{{flex:none;width:min(230px,64vw);border:1px solid {L};border-left-width:1px}}
#how-it-works .ir_jAr{{display:none}}
}}
@media (max-width:1100px){{#how-it-works .ir_jHead{{flex-direction:column;align-items:flex-start;gap:12px}}#how-it-works .ir_jHead>div{{align-self:stretch}}}}
/* review pills reuse .ip_fab from incpolish */
'''
FABS = ''.join(f'<nav class="ip_fab" data-for="{sid}" data-attr="{at}" aria-label="{lab} layout (review)"><span>{lab}</span>'
               '<button type="button" data-v="a" aria-pressed="false">A</button><button type="button" data-v="b" aria-pressed="true">B</button></nav>'
               for sid, at, lab in [('trl', 'data-tv', 'Readiness'), ('pathway', 'data-pv', 'Pathway'),
                                    ('recGain', 'data-sv', 'Support'), ('how-it-works', 'data-jv', 'Journey')])
JS = '''<script id="incSectionsJs">(function(){
var m=document.querySelector('#pathway .ir_map');if(m){var pts=[].slice.call(m.querySelectorAll('.ir_pt')),its=[].slice.call(m.querySelectorAll('.ir_mI'));
function on(k){pts.forEach(function(p){p.classList.toggle('is-on',+p.dataset.k===k)});its.forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.k===k?'true':'false')})}
pts.concat(its).forEach(function(e){e.addEventListener('click',function(){on(+e.dataset.k)});e.addEventListener('mouseenter',function(){if(matchMedia('(hover:hover)').matches)on(+e.dataset.k)})});on(0)}
var r=document.querySelector('#how-it-works .ir_jt');if(!r)return;var ts=[].slice.call(r.querySelectorAll('.ir_jT')),ps=[].slice.call(r.querySelectorAll('.ir_jP')),cnt=r.querySelector('.ir_cnt'),bar=r.querySelector('.ir_prog i'),cur=0,l=r.querySelector('.ir_jList0');
function go(i,focus){i=(i+ts.length)%ts.length;cur=i;ts.forEach(function(t,k){t.setAttribute('aria-selected',k===i?'true':'false');t.tabIndex=k===i?0:-1});ps.forEach(function(p,k){p.hidden=k!==i});cnt.textContent=('0'+(i+1)).slice(-2)+' / 06';bar.style.setProperty('--w',((i+1)/ts.length*100)+'%');if(focus)ts[i].focus();
if(l.scrollWidth>l.clientWidth)l.scrollTo({left:ts[i].offsetLeft-l.offsetLeft-20,behavior:'smooth'});if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)}
ts.forEach(function(t,k){t.addEventListener('click',function(){go(k)});t.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key==='ArrowRight'){e.preventDefault();go(cur+1,1)}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){e.preventDefault();go(cur-1,1)}})});
r.querySelector('.ir_pv').addEventListener('click',function(){go(cur-1)});r.querySelector('.ir_nx').addEventListener('click',function(){go(cur+1)})})();</script>'''
# pills must exist before incPolishJs binds them: insert right before that script
k = s.index('<script id="incPolishJs">')
s = s[:k] + f'<style id="incSectionsCss">{CSS}</style>' + FABS + s[k:]
k = s.rfind('</body>')
s = s[:k] + JS + s[k:]
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', OUT)
