"""Farm Innovation Fund polish, owner review 2026-12-21 (artifact only).

1. Grid: the iO Sense 12-column grid on this page (>=1101px): gutter 32px, section heads = eyebrow, heading cols 1-6,
   intro cols 8-12 bottom-aligned; 901-1100px heads stack.
2. Why the fund: clearer hierarchy. Heading cols 1-6; photo cols 1-6 | the argument in cols 8-12 as three beats
   (The opportunity / The gap / the Fund's answer as the key line); Origin as its own band below
   (January 2026 large on cols 1-6, the origin text on cols 8-12).
3. Who can participate: bug fix - the heading was squeezed into a 10-20px column at >=1024px (old head rules fought),
   now the shared grid head.
4. Key focus areas: variation B "focus area -> what we look for -> example ideas", all four areas visible at once as
   rows (photo cols 1-2, area cols 3-6, examples cols 8-12). A = the current scroll story. Pill "Focus A B", B default.
5. The participant journey: variation B, goal-led: two phases, each with its goal and what you leave with
   (cols 1-4, sticky) next to its steps (cols 6-12); the selection gate between them; the end result as a closing band.
   A = current. Pill "Journey A B", B default.
Pills are review-only: strip before Vercel. New copy (labels, goals, outcomes) is flagged in BRIEF for review.
Not idempotent on its output: always run from the saved base. Usage: python3 fifpolish.py <base.html> <out.html>
"""
import re
import sys

BASE, OUT = sys.argv[1], sys.argv[2]
s = open(BASE, encoding='utf-8').read()
ARROW = ('<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" '
         'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CK = ('<svg class="fp_ck" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9"/>'
      '<path d="m6 10.3 2.7 2.7L14 7.6" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def section(sid):
    i = s.index(f'id="{sid}"')
    a = s.rfind('<section', 0, i)
    b = s.index('</section>', a) + len('</section>')
    return a, b


def txt(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()


# ---------------------------------------------------------------- 2. Why the fund
a, b = section('fif-why')
w = s[a:b]
h2 = re.search(r'<h2 class="x_h2"[^>]*>(.*?)</h2>', w, re.S).group(1)
img = re.search(r'<img [^>]*>', w).group(0)
ps = re.findall(r'<p class="x_body[^"]*"[^>]*>(.*?)</p>', w, re.S)
opp, gap, bridge, origin = ps[0], ps[1], ps[2], ps[3]
WHY = f'''<section class="x_sec" id="fif-why"><div class="s_wrap">
<div class="x_head fp_head"><div><span class="c_eyebrow" data-reveal>Why the fund</span><h2 class="x_h2" data-reveal>{h2}</h2></div></div>
<div class="fp_why">
<div class="x_img x_corners fp_whyImg" data-img>{img}</div>
<ol class="fp_beats">
<li><span class="fp_k">The opportunity</span><p>{opp}</p></li>
<li><span class="fp_k">The gap</span><p>{gap}</p></li>
<li class="fp_answer"><span class="fp_k">Our answer</span><p>{bridge}</p></li>
</ol>
</div>
<div class="fp_origin"><div class="fp_oL"><span class="fp_k">Origin of the Fund</span><p class="fp_oBig">January 2026</p><p class="fp_oSub">Fund launched</p></div><p class="fp_oTxt">{origin}</p></div>
</div></section>'''
s = s[:a] + WHY + s[b:]

# ---------------------------------------------------------------- 4. Key focus areas B
a, b = section('journey')
j = s[a:b]
areas = []
for m in re.finditer(r'<li class="j_jourStep"[^>]*>(.*?)<div class="j_jourMobileImg"[^>]*><img src="([^"]+)"', j, re.S):
    body, src = m.group(1), m.group(2)
    n = txt(re.search(r'<p class="j_jourWhen">(.*?)</p>', body).group(1))
    t = re.search(r'<h3 class="j_jourTitle">(.*?)</h3>', body).group(1)
    d = re.search(r'<p class="j_jourText">(.*?)</p>', body).group(1)
    ex = re.findall(r'<li>(.*?)</li>', re.search(r'<ul>(.*?)</ul>', body, re.S).group(1))
    alt = re.search(r'<img src="' + re.escape(src) + r'" alt="([^"]*)"', j)
    areas.append((n, t, d, ex, src, alt.group(1) if alt and alt.group(1) else t))
assert len(areas) == 4, len(areas)
rows = ''
for k, (n, t, d, ex, src, alt) in enumerate(areas, 1):
    chips = ''.join(f'<li>{e}</li>' for e in ex)
    rows += (f'<li><figure class="fp_fImg"><img src="{src}" alt="{alt}" loading="lazy"></figure>'
             f'<div class="fp_fArea"><span class="fp_n">{k:02d}</span><h3>{t}</h3><p>{d}</p></div>'
             f'<div class="fp_fEx"><span class="fp_k">Example ideas</span><ul class="fp_chips">{chips}</ul></div></li>')
FOCUS_B = (f'<div class="fp_var fp_focus" data-fv="b"><div class="fp_fHd" aria-hidden="true"><span>Focus area</span><span>What we look for</span>'
           f'<span>Example ideas</span></div><ol class="fp_fRows">{rows}</ol>'
           f'<p class="fp_fNote">Your idea does not have to fit one area exactly. Many strong ideas combine two or more.</p></div>')
# A = everything after the head; wrap nav + grid as variation A
j = j.replace('<div class="j_jourGrid">', '<div class="j_jourGrid" data-fv="a" hidden>', 1)
j = j.replace('<span class="x_jNav"', '<span class="x_jNav" data-fv="a" hidden', 1)
# insert B right after the A grid (end of .j_jour)
# ---- Key focus areas C: start from the farm challenge (tabs: 4 challenge tiles -> one open area)
ASK = ['Using too much water, or fighting salinity?', 'Struggling with heat inside a greenhouse?',
       'Want healthier soil and fewer chemical inputs?', 'Need better data to run the farm?']
tiles, panels = '', ''
for k, (n, t, d, ex, src, alt) in enumerate(areas):
    on = k == 0
    tiles += (f'<button type="button" class="fp_fcTab" role="tab" id="fc-t{k}" aria-controls="fc-p{k}" aria-selected="{"true" if on else "false"}" '
              f'tabindex="{0 if on else -1}" data-i="{k}"><span class="fp_fcImg"><img src="{src}" alt="" loading="lazy"></span>'
              f'<span class="fp_fcN">{k + 1:02d}</span><span class="fp_fcQ">{ASK[k]}</span><span class="fp_fcA">{t}</span></button>')
    lis = ''.join(f'<li>{CK}<span>{e}</span></li>' for e in ex)
    panels += (f'<div class="fp_fcP" role="tabpanel" id="fc-p{k}" aria-labelledby="fc-t{k}"{" data-on" if on else ""}>'
               f'<div class="fp_fcL"><span class="fp_k">Focus area {k + 1:02d}</span><h3>{t}</h3><p>{d}</p>'
               f'<a class="s_textLink fp_fcCta" href="#fif-register">Apply with your idea {ARROW}</a></div>'
               f'<div class="fp_fcR"><span class="fp_k">Ideas we look for</span><ul class="fp_fcList">{lis}</ul></div></div>')
FOCUS_C = (f'<div class="fp_var fp_fc" data-fv="c" style="--i:0"><span class="fp_k fp_fcAsk">Start with the challenge on your farm</span>'
           f'<div class="fp_fcTabs" role="tablist" aria-label="Key focus areas">{tiles}</div>'
           f'<div class="fp_fcPanels">{panels}</div>'
           f'<p class="fp_fNote">Your idea does not have to fit one area exactly. Many strong ideas combine two or more.</p></div>')
FOCUS_B = FOCUS_B.replace('data-fv="b"', 'data-fv="b" hidden', 1)
end = j.rindex('</section>')
end = j.rindex('</div>', 0, end)  # closes .j_jour
j = j[:end] + FOCUS_B + FOCUS_C + j[end:]
# head body into the head, so it sits like the iO Sense head bodies
m = re.search(r'<span class="fk_body">(.*?)</span>', j, re.S)
j = j.replace(m.group(0), '', 1)
j = j.replace('</h2></div></div>', f'</h2><p class="x_body fp_hBody">{m.group(1)}</p></div></div>', 1)
s = s[:a] + j + s[b:]

# ---------------------------------------------------------------- 5. Participant journey B
a, b = section('fif-process')
p = s[a:b]
gates = re.findall(r'<li class="f_gate[^"]*"><span class="f_gateN"[^>]*></span><div><span class="x_label">(.*?)</span><h3>(.*?)</h3><p>(.*?)</p>(?:<small>(.*?)</small>)?</div></li>', p)
assert len(gates) == 9, len(gates)
intro = re.search(r'<p class="x_body"[^>]*>(.*?)</p>', p, re.S).group(1)
h2p = re.search(r'<h2 class="x_h2"[^>]*>(.*?)</h2>', p, re.S).group(1)
PH = [
    ('Journey 1', 'From application to selection', 'Turn your idea into a strong, fundable proposal.',
     'A complete proposal, reviewed by experts and pitched to the selection panel.', gates[:5]),
    ('Journey 2', 'From selection to project implementation', 'Deliver the funded project and prove what works on a real farm.',
     'Measured results and a clear next step, from adoption to scale.', gates[5:]),
]


def steps(gs):
    out = ''
    for lab, h3, para, small in gs:
        num, _, verb = txt(lab).partition(' · ')
        tag = f'<span class="fp_jTag">{small}</span>' if small else ''
        out += (f'<li><span class="fp_jDot" aria-hidden="true">{num}</span><div><span class="fp_jVerb">{verb}</span>'
                f'<h3>{h3}</h3><p>{para}</p>{tag}</div></li>')
    return out


phases = ''
for i, (jn, jt, goal, leave, gs) in enumerate(PH):
    phases += (f'<div class="fp_jPh{" fp_jPh2" if i else ""}"><aside class="fp_jSide"><div class="fp_jStick">'
               f'<span class="fp_jPill">{jn} · {len(gs)} steps</span><h3 class="fp_jTitle">{jt}</h3>'
               f'<span class="fp_k">Goal</span><p class="fp_jGoal">{goal}</p>'
               f'<div class="fp_jLeave"><span class="fp_k">You leave with</span><p>{leave}</p></div></div></aside>'
               f'<ol class="fp_jSteps">{steps(gs)}</ol></div>')
    if i == 0:
        phases += ('<div class="fp_jGate"><span class="fp_jGateIc" aria-hidden="true">' + CK + '</span><div><b>Selected for funding</b>'
                   '<span>Finalists chosen at the pitch move into funded implementation.</span></div></div>')
JOUR_B = (f'<div class="fp_var fp_jour" data-jv="b">'
          f'<ol class="fp_jMap" aria-label="The journey at a glance"><li><b>Your idea</b><span>Apply</span></li>'
          f'<li><b>A fundable proposal</b><span>Journey 1</span></li><li><b>Selected</b><span>Pitch</span></li>'
          f'<li><b>A proven solution</b><span>Journey 2</span></li></ol>{phases}'
          f'<div class="fp_jEnd"><span class="fp_k">Where it leads</span><p>From a practical idea to evidence that can change how UAE farms work.</p></div></div>')
JOUR_HEAD = (f'<div class="x_head fp_head"><div><span class="c_eyebrow" data-reveal>The participant journey</span>'
             f'<h2 class="x_h2" data-reveal>{h2p}</h2></div><div><p class="x_body">{intro}</p></div></div>')
# ---- Participant journey C: one path, step by step (rail of 9 steps in 2 journeys + the open step)
JC_IMG = [('fif_audience', 'Farmers at a Farm Innovation Fund information session'),
          ('fif_workshop', 'Participants at an Innovation Day workshop'),
          ('fif_table', 'Applicants working on their proposals with the team'),
          ('fif_talk', 'Experts reviewing a proposal'),
          ('chal_pitch', 'A finalist presenting on stage'),
          ('fif_tour', 'The project team on a site visit at a farm'),
          ('lt_s_farm', 'Crops growing in a trial greenhouse'),
          ('fif_soil', 'The team reviewing soil and water results'),
          ('fif_greenh', 'Greenhouses at a farm in the UAE')]
JC_OUT = ['Your idea is registered and checked for eligibility.',
          'A clearer problem, solution and project approach.',
          'A complete proposal, ready for expert review.',
          'Expert feedback and a place on the finalist shortlist.',
          'A funding decision from the selection panel.',
          'An agreed scope, budget and milestones.',
          'Measured results from real farm conditions.',
          'A clear record of what worked and what comes next.',
          'A route to adoption, a larger pilot or scale.']
JC_GRP = [('Journey 1', 'Build a fundable proposal'), ('Journey 2', 'Deliver and prove it on a farm')]


def jc_node(i):
    num, _, verb = txt(gates[i][0]).partition(' · ')
    on = i == 0
    return (f'<button type="button" class="fp_jcNode" role="tab" id="jc-t{i}" aria-controls="jc-p{i}" aria-selected="{"true" if on else "false"}" '
            f'tabindex="{0 if on else -1}" data-i="{i}"><span class="fp_jcDot">{num}</span><span class="fp_jcLbl">{verb}</span></button>')


rail = ''
for g, (rng, (jn, goal)) in enumerate(zip((range(0, 5), range(5, 9)), JC_GRP)):
    rail += (f'<div class="fp_jcGrp{" fp_jcG2" if g else ""}" style="--n:{len(rng)}"><div class="fp_jcGh"><span class="fp_k">{jn} · {len(rng)} steps</span>'
             f'<b>{goal}</b></div><div class="fp_jcNodes">{"".join(jc_node(i) for i in rng)}</div></div>')
    if g == 0:
        rail += '<div class="fp_jcGate" aria-hidden="true"><span class="fp_jcGateIc">' + CK + '</span><span class="fp_jcGateL">Selected</span></div>'
jp = ''
for i, (lab, h3, para, small) in enumerate(gates):
    num = txt(lab).partition(' · ')[0]
    jn = 'Journey 1' if i < 5 else 'Journey 2'
    tag = f'<span class="fp_jTag">{small}</span>' if small else ''
    prev = (f'<button type="button" class="fp_jcBtn fp_jcPrev" data-go="{i - 1}" aria-label="Previous step: {txt(gates[i - 1][1])}">'
            f'<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M14 8H3M7 3.5 2.5 8 7 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>') if i else ''
    nxt = (f'<button type="button" class="fp_jcBtn fp_jcNext" data-go="{i + 1}"><span>Next</span>{txt(gates[i + 1][1])} {ARROW}</button>'
           if i < 8 else f'<a class="fp_jcBtn fp_jcNext" href="#fif-pathways"><span>Next</span>Where projects go after the Fund {ARROW}</a>')
    src, alt = JC_IMG[i]
    jp += (f'<div class="fp_jcP{" fp_jcP2" if i > 4 else ""}" role="tabpanel" id="jc-p{i}" aria-labelledby="jc-t{i}"{" data-on" if i == 0 else ""}>'
           f'<div class="fp_jcTxt"><div class="fp_jcMeta"><span class="fp_jcCount">Step <b>{num}</b> of 09</span><span class="fp_jcPill">{jn}</span></div>'
           f'<h3>{h3}</h3><p>{para}</p>{tag}<div class="fp_jcOut"><span class="fp_k">What you get</span><p>{JC_OUT[i]}</p></div>'
           f'<div class="fp_jcNav">{prev}{nxt}</div></div>'
           f'<figure class="fp_jcImg"><img src="ivp/img/{src}.webp" alt="{alt}" loading="lazy"></figure></div>')
JOUR_C = (f'<div class="fp_var fp_jc" style="--i:0"><div class="fp_jcRail" role="tablist" aria-label="Participant journey steps">{rail}</div>'
          f'<div class="fp_jcPanels">{jp}</div></div>')
p = p.replace('<div class="s_wrap f_gates">', f'<div class="s_wrap fp_jWrap" data-jv="b" hidden>{JOUR_HEAD}{JOUR_B}</div>'
              f'<div class="s_wrap fp_jWrap" data-jv="c">{JOUR_HEAD}{JOUR_C}</div><div class="s_wrap f_gates" data-jv="a" hidden>', 1)
s = s[:a] + p + s[b:]

# ---------------------------------------------------------------- CSS + pills + JS
L = 'var(--line,rgba(89,84,83,.18))'
H = ':is(#fif-why,#fif-who,#fif-process,#fif-partners,#fif-projects) .s_wrap>.x_head'
HB = H + '>:nth-child(2) :is(p,.x_body),' + H + '>p:nth-child(2)'
BW = {'fif-who': 392, 'fif-process': 520, 'journey': 281}  # as wide as their even lines need (measured at 1440)
BWCSS = ''.join('#%s{--bw:%dpx}' % kv for kv in BW.items())
CSS = f'''
/* 1. iO Sense grid. Heads: eyebrow, heading (cols 1-6 next to a body, cols 1-8 alone, so long headings sit on 2 lines),
   body = the iO Sense head body: cols 7-12, flush right, justified, as wide as its even lines need (--bw) */
section{{--G:32px}}
section p,section li{{text-wrap:pretty}}
section :is(h2,h3){{text-wrap:balance}}
@media (min-width:1101px){{
{H}{{display:grid!important;grid-template-columns:repeat(12,minmax(0,1fr))!important;column-gap:var(--G)!important;row-gap:var(--stack,20px)!important;align-items:end!important;width:auto!important;max-width:none!important}}
{H}>div:first-child{{display:contents!important}}
{H}>div:first-child>.c_eyebrow{{grid-column:1/-1!important;grid-row:1!important;margin:0!important}}
{H}>div:first-child>:is(h2,.x_h2){{grid-column:1/span 8!important;grid-row:2!important;max-width:none!important;width:auto!important;margin:0!important}}
{H}:not(:has(.c_eyebrow))>div:first-child>:is(h2,.x_h2){{grid-row:1!important}}
{H}:has(>:nth-child(2))>div:first-child>:is(h2,.x_h2){{grid-column:1/span 6!important}}
{H}>:nth-child(2){{grid-column:7/-1!important;grid-row:1/span 2!important;justify-self:end!important;align-self:end!important;width:min(var(--bw,552px),100%)!important;max-width:none!important;margin:0!important;padding:0!important;flex:none!important}}
{HB}{{margin:0!important;max-width:none!important;font-size:var(--fs-body,14px)!important;line-height:1.6!important;color:var(--grey-ink)!important;text-align:justify;text-align-last:justify;hyphens:none}}
#journey .fk_head>div{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);row-gap:var(--stack,20px);align-items:end}}
#journey .fk_head>div>.c_eyebrow{{grid-column:1/-1;grid-row:1;margin:0}}
#journey .fk_head>div>.x_h2{{grid-column:1/span 6;grid-row:2;max-width:none}}
#journey .fk_head .fp_hBody{{grid-column:7/-1;grid-row:1/span 2;align-self:end;justify-self:end;width:min(var(--bw,552px),100%)}}
#fif-who .f_whoCards{{column-gap:var(--G)!important}}
}}
#journey .fk_head .x_h2{{font-size:var(--fs-h2)!important}}
:is(#fif-cycle,#fif-faq) .s_wrap>.x_head>div{{max-width:none!important;flex:1 1 auto!important}}:is(#fif-cycle,#fif-faq) .s_wrap>.x_head>div>.x_h2{{max-width:none!important;width:auto!important}}
#journey .fp_hBody{{margin:20px 0 0;max-width:640px;font-size:var(--fs-body,14px);line-height:1.6;color:var(--grey-ink)}}
@media (min-width:1101px){{#journey .fk_head .fp_hBody{{margin:0;max-width:none;text-align:justify;text-align-last:justify;hyphens:none}}}}
#journey .j_head:not(:has(.x_jNav:not([hidden]))){{display:none!important}}
@media (min-width:901px) and (max-width:1100px){{
{H}{{display:grid!important;grid-template-columns:minmax(0,1fr)!important;row-gap:20px!important}}
{H}>div:first-child{{display:contents!important}}
{H}>div:first-child>*,{H}>:nth-child(2){{grid-column:1/-1!important;grid-row:auto!important;max-width:760px!important;width:auto!important;margin:0!important;justify-self:start!important}}
{H}>:nth-child(2){{max-width:640px!important}}
{HB}{{max-width:640px!important;text-align:left!important;line-height:1.6!important;font-size:var(--fs-body,14px)!important}}
}}
{BWCSS}
@media (max-width:900px){{#fif-why .x_head .x_h2{{max-width:none!important}}}}
@media (max-width:600px){{#journey .fk_head .x_h2{{font-size:1.625rem!important}}#fif-why .x_h2{{font-size:1.625rem!important}}#fif-partners > div > div:nth-of-type(1) > div > h2.x_h2{{font-size:1.625rem!important}}}}
.fp_k{{display:block;margin:0 0 10px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink)}}
#journey [data-fv][hidden],#fif-process [data-jv][hidden],#fif-process .s_wrap[data-jv][hidden]{{display:none!important}}

/* 2. Why the fund */
#fif-why .fp_why{{display:grid;gap:32px}}
#fif-why .fp_whyImg{{margin:0;aspect-ratio:4/3;overflow:hidden}}
#fif-why .fp_whyImg img{{width:100%;height:100%;object-fit:cover;display:block}}
#fif-why .fp_beats{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}}
#fif-why .fp_beats li{{padding:22px 0;border-top:1px solid {L}}}
#fif-why .fp_beats li:first-child{{padding-top:0;border-top:0}}
#fif-why .fp_beats p{{margin:0;font-size:1rem;line-height:1.65;color:var(--grey-ink)}}
#fif-why .fp_answer{{border-top:2px solid var(--io-ink)!important;margin-top:auto}}
#fif-why .fp_answer p{{font-size:clamp(1.375rem,2vw,1.75rem);font-weight:300;line-height:1.25;letter-spacing:-.01em;color:var(--charcoal)}}
#fif-why .fp_origin{{display:grid;gap:16px;margin-top:clamp(40px,5vw,72px);padding-top:28px;border-top:1px solid {L}}}
#fif-why .fp_oBig{{margin:0;font-size:clamp(2.25rem,4vw,3.5rem);font-weight:300;line-height:1;letter-spacing:-.03em;color:var(--io,#3ca7d2)}}
#fif-why .fp_oSub{{margin:10px 0 0;font-size:.9375rem;color:var(--grey-ink)}}
#fif-why .fp_oTxt{{margin:0;font-size:.9375rem;line-height:1.65;color:var(--grey-ink)}}
@media (min-width:1101px){{
#fif-why .fp_why,#fif-why .fp_origin{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G)}}
#fif-why .fp_whyImg{{grid-column:1/span 6}}
#fif-why .fp_beats{{grid-column:8/span 5}}
#fif-why .fp_oL{{grid-column:1/span 6}}
#fif-why .fp_oTxt{{grid-column:8/span 5}}
}}

/* 4. Key focus areas B */
#journey .fp_focus{{margin-top:clamp(32px,3.4vw,52px)}}
#journey .fp_fHd{{display:none}}
#journey .fp_fRows{{list-style:none;margin:0;padding:0;border-top:2px solid var(--io-ink)}}
#journey .fp_fRows>li{{display:grid;gap:18px;padding:28px 0;border-bottom:1px solid {L}}}
#journey .fp_fImg{{margin:0;aspect-ratio:16/9;overflow:hidden;background:#e9e9e9}}
#journey .fp_fImg img{{width:100%;height:100%;object-fit:cover;display:block}}
#journey .fp_n{{display:block;font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io,#3ca7d2);margin-bottom:10px}}
#journey .fp_fArea h3{{margin:0 0 10px;font-size:clamp(1.375rem,1.8vw,1.75rem);font-weight:300;line-height:1.2;letter-spacing:-.015em;color:var(--charcoal)}}
#journey .fp_fArea p{{margin:0;font-size:.9375rem;line-height:1.6;color:var(--grey-ink)}}
#journey .fp_chips{{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}}
#journey .fp_chips li{{padding:8px 14px;border:1px solid rgba(26,111,150,.35);border-radius:999px;background:#fff;font-size:.875rem;line-height:1.25;color:var(--charcoal)}}
#journey .fp_fNote{{margin:24px 0 0;font-size:.9375rem;color:var(--grey-ink)}}
@media (min-width:1101px){{
#journey .fp_fHd{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);padding-bottom:12px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink)}}
#journey .fp_fHd span:nth-child(1){{grid-column:1/span 2}}
#journey .fp_fHd span:nth-child(2){{grid-column:3/span 4}}
#journey .fp_fHd span:nth-child(3){{grid-column:7/span 6}}
#journey .fp_fRows>li{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:start}}
#journey .fp_fImg{{grid-column:1/span 2;aspect-ratio:4/5}}
#journey .fp_fArea{{grid-column:3/span 4}}
#journey .fp_fEx{{grid-column:7/span 6}}
#journey .fp_fEx .fp_k{{display:none}}
}}

/* 5. Participant journey B */
#fif-process .fp_jWrap{{display:block}}
#fif-process .fp_jMap{{list-style:none;margin:0 0 clamp(40px,4.4vw,64px);padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px}}
#fif-process .fp_jMap li{{position:relative;padding:18px 20px;background:var(--light,#f1f1f1)}}
#fif-process .fp_jMap li:nth-child(3){{background:#1a6f96}}
#fif-process .fp_jMap li:nth-child(4){{background:#3ca7d2}}
#fif-process .fp_jMap li:nth-child(n+3) b,#fif-process .fp_jMap li:nth-child(n+3) span{{color:#fff!important}}
#fif-process .fp_jMap b{{display:block;font-size:clamp(1.0625rem,1.3vw,1.25rem);font-weight:400;line-height:1.25;color:var(--charcoal)}}
#fif-process .fp_jMap span{{display:block;margin-top:6px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink)}}
#fif-process .fp_jPh{{display:grid;gap:24px;padding:clamp(28px,3vw,44px) 0;border-top:2px solid #3ca7d2}}
#fif-process .fp_jPh2{{border-top-color:#1a6f96}}
#fif-process .fp_jPill{{display:inline-block;padding:7px 14px;background:#3ca7d2;color:#fff;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase}}
#fif-process .fp_jPh2 .fp_jPill{{background:#1a6f96}}
#fif-process .fp_jTitle{{margin:16px 0 22px;font-size:clamp(1.5rem,2.2vw,2rem);font-weight:300;line-height:1.15;letter-spacing:-.02em;color:var(--charcoal)}}
#fif-process .fp_jGoal{{margin:0 0 22px;font-size:clamp(1.0625rem,1.3vw,1.25rem);line-height:1.4;color:var(--charcoal)}}
#fif-process .fp_jLeave{{padding:16px 18px;border-left:3px solid #3ca7d2;background:var(--light,#f1f1f1)}}
#fif-process .fp_jPh2 .fp_jLeave{{border-left-color:#1a6f96}}
#fif-process .fp_jLeave p{{margin:0;font-size:.9375rem;line-height:1.55;color:var(--grey-ink)}}
#fif-process .fp_jSteps{{list-style:none;margin:0;padding:0;position:relative}}
#fif-process .fp_jSteps li{{position:relative;display:grid;grid-template-columns:44px minmax(0,1fr);gap:18px;padding:0 0 28px}}
#fif-process .fp_jSteps li:last-child{{padding-bottom:0}}
#fif-process .fp_jSteps li:not(:last-child)::before{{content:"";position:absolute;left:21px;top:44px;bottom:0;width:1px;background:{L}}}
#fif-process .fp_jDot{{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;border:1px solid #3ca7d2;color:#1a6f96;font-size:.875rem;font-weight:500;font-variant-numeric:tabular-nums;background:#fff}}
#fif-process .fp_jPh2 .fp_jDot{{border-color:#1a6f96;background:#1a6f96;color:#fff}}
#fif-process .fp_jVerb{{display:block;margin:2px 0 6px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink)}}
#fif-process .fp_jSteps h3{{margin:0 0 6px;font-size:clamp(1.125rem,1.4vw,1.375rem);font-weight:400;line-height:1.25;color:var(--charcoal)}}
#fif-process .fp_jSteps p{{margin:0;font-size:.9375rem;line-height:1.55;color:var(--grey-ink)}}
#fif-process .fp_jTag{{display:inline-block;margin-top:10px;padding:5px 10px;border:1px solid rgba(26,111,150,.35);border-radius:999px;font-size:.75rem;color:#1a6f96}}
#fif-process .fp_jGate{{display:flex;gap:16px;align-items:center;margin:0 0 4px;padding:18px 22px;background:#1a6f96;color:#fff}}
#fif-process .fp_jGateIc .fp_ck{{width:32px;height:32px;display:block}}
#fif-process .fp_jGateIc .fp_ck circle{{fill:#fff}}
#fif-process .fp_jGateIc .fp_ck path{{stroke:#1a6f96}}
#fif-process .fp_jGate b{{display:block;font-size:1.0625rem;font-weight:500}}
#fif-process .fp_jGate span{{display:block;font-size:.9375rem;opacity:.9}}
#fif-process .fp_jEnd{{margin-top:8px;padding:clamp(24px,2.6vw,36px);background:#3ca7d2;color:#fff}}
#fif-process .fp_jEnd .fp_k{{color:#fff}}
#fif-process .fp_jEnd p{{margin:0;font-size:clamp(1.25rem,1.8vw,1.625rem);font-weight:300;line-height:1.3;color:#fff}}
@media (min-width:1101px){{
#fif-process .fp_jMap{{grid-template-columns:repeat(4,minmax(0,1fr))}}
#fif-process .fp_jMap li:not(:last-child)::after{{content:"";position:absolute;right:-9px;top:50%;width:16px;height:16px;margin-top:-8px;background:#fff;border-radius:50%;z-index:1;box-shadow:0 0 0 1px {L}}}
#fif-process .fp_jPh{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:start}}
#fif-process .fp_jSide{{grid-column:1/span 4;align-self:stretch}}
#fif-process .fp_jStick{{position:sticky;top:110px}}
#fif-process .fp_jSteps{{grid-column:6/span 7}}
#fif-process .fp_jGate{{margin-left:calc((100% - 11 * var(--G)) / 12 * 5 + 5 * var(--G))}}
#fif-process .fp_jEnd{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:center}}
#fif-process .fp_jEnd .fp_k{{grid-column:1/span 3;margin:0}}
#fif-process .fp_jEnd p{{grid-column:4/span 9}}
}}

/* 4. Key focus areas C: start from the farm challenge */
#journey .fp_fc{{margin-top:clamp(32px,3.4vw,52px)}}
#journey .fp_fcAsk{{margin-bottom:16px}}
#journey .fp_fcTabs{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
#journey .fp_fcTab{{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:0;padding:0 0 18px;margin:0;border:0;background:none;text-align:left;font:inherit;color:inherit;cursor:pointer}}
#journey .fp_fcImg{{position:relative;display:block;width:100%;aspect-ratio:16/10;overflow:hidden;background:#e9e9e9;margin-bottom:14px}}
#journey .fp_fcImg::after{{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:#3ca7d2;transform:scaleX(0);transform-origin:left;transition:transform .35s ease}}
#journey .fp_fcImg img{{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(.55);opacity:.72;transition:filter .35s,opacity .35s,transform .6s ease}}
#journey .fp_fcTab:hover .fp_fcImg img{{opacity:.9;filter:grayscale(.2);transform:scale(1.03)}}
#journey .fp_fcTab[aria-selected="true"] .fp_fcImg img{{filter:none;opacity:1}}
#journey .fp_fcTab[aria-selected="true"] .fp_fcImg::after{{transform:none}}
#journey .fp_fcN{{display:block;font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io,#3ca7d2);margin-bottom:6px}}
#journey .fp_fcQ{{display:block;font-size:clamp(1rem,1.35vw,1.25rem);font-weight:400;line-height:1.3;letter-spacing:-.01em;color:var(--grey-ink);transition:color .3s;text-wrap:balance}}
#journey .fp_fcTab[aria-selected="true"] .fp_fcQ,#journey .fp_fcTab:hover .fp_fcQ{{color:var(--charcoal)}}
#journey .fp_fcA{{display:block;margin-top:8px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink)}}
#journey .fp_fcTab:focus-visible{{outline:2px solid #3ca7d2;outline-offset:4px}}
#journey .fp_fcPanels{{position:relative;display:grid;margin-top:8px;padding-top:clamp(28px,3vw,44px);border-top:1px solid {L}}}
#journey .fp_fcP{{grid-area:1/1;display:grid;gap:28px;visibility:hidden;opacity:0;transform:translateY(8px);transition:opacity .35s ease,transform .35s ease,visibility 0s .35s}}
#journey .fp_fcP[data-on]{{visibility:visible;opacity:1;transform:none;transition:opacity .35s ease,transform .35s ease}}
#journey .fp_fcL h3{{margin:0 0 14px;font-size:clamp(1.625rem,2.4vw,2.25rem);font-weight:300;line-height:1.15;letter-spacing:-.02em;color:var(--charcoal)}}
#journey .fp_fcL p{{margin:0 0 22px;font-size:1rem;line-height:1.65;color:var(--grey-ink)}}
#journey .fp_fcCta{{display:inline-flex;align-items:center;gap:10px}}
#journey .fp_fcList{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:minmax(0,1fr);column-gap:var(--G,24px)}}
#journey .fp_fcList li{{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid {L};font-size:.9375rem;line-height:1.4;color:var(--charcoal)}}
#journey .fp_fcList .fp_ck{{flex:none;width:18px;height:18px;margin-top:1px}}
#journey .fp_fcList .fp_ck circle{{fill:#3ca7d2}}
#journey .fp_fc .fp_fNote{{margin:28px 0 0;font-size:.9375rem;color:var(--grey-ink)}}
@media (min-width:1101px){{
#journey .fp_fcTabs{{grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--G)}}
#journey .fp_fcPanels::before{{content:"";position:absolute;top:-2px;height:3px;width:calc((100% - 3 * var(--G)) / 4);left:calc(var(--i) * ((100% - 3 * var(--G)) / 4 + var(--G)));background:#3ca7d2;transition:left .45s cubic-bezier(.2,.7,.2,1)}}
#journey .fp_fcP{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:start}}
#journey .fp_fcL{{grid-column:1/span 5}}
#journey .fp_fcR{{grid-column:7/span 6}}
#journey .fp_fcList{{grid-template-columns:repeat(2,minmax(0,1fr))}}
}}
@media (min-width:769px) and (max-width:1100px){{#journey .fp_fcTabs{{grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}}#journey .fp_fcList{{grid-template-columns:repeat(2,minmax(0,1fr))}}#journey .fp_fcA{{display:none}}}}
@media (max-width:600px){{#journey .fp_fcImg{{aspect-ratio:4/3}}#journey .fp_fcA{{display:none}}}}

/* 5. Participant journey C: one path, step by step */
#fif-process .fp_jc{{--a:#3ca7d2;--b:#1a6f96}}
#fif-process .fp_jcRail{{display:flex;align-items:flex-start;gap:0;margin:0 0 clamp(28px,3vw,44px)}}
#fif-process .fp_jcGrp{{flex:var(--n) 1 0;min-width:0}}
#fif-process .fp_jcGh{{padding:0 0 18px;margin-bottom:22px;border-bottom:2px solid var(--a)}}
#fif-process .fp_jcG2 .fp_jcGh{{border-bottom-color:var(--b)}}
#fif-process .fp_jcGh .fp_k{{margin-bottom:6px}}
#fif-process .fp_jcGh b{{display:block;font-size:clamp(1.125rem,1.5vw,1.375rem);font-weight:400;line-height:1.25;color:var(--charcoal)}}
#fif-process .fp_jcNodes{{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr))}}
#fif-process .fp_jcNode{{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:10px;padding:0 8px 0 0;margin:0;border:0;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--grey-ink)}}
#fif-process .fp_jcNode::before{{content:"";position:absolute;left:40px;right:0;top:19px;height:1px;background:{L}}}
#fif-process .fp_jcNode::after{{content:"";position:absolute;left:40px;right:0;top:19px;height:2px;margin-top:-.5px;background:var(--a);transform:scaleX(0);transform-origin:left;transition:transform .4s ease}}
#fif-process .fp_jcG2 .fp_jcNode::after{{background:var(--b)}}
#fif-process .fp_jcNode[data-done]::after{{transform:none}}
#fif-process .fp_jcNodes .fp_jcNode:last-child::before,#fif-process .fp_jcNodes .fp_jcNode:last-child::after{{display:none}}
#fif-process .fp_jcDot{{position:relative;z-index:1;display:grid;place-items:center;width:38px;height:38px;border-radius:50%;border:1px solid var(--a);background:#fff;color:var(--b);font-size:.8125rem;font-weight:500;font-variant-numeric:tabular-nums;transition:background .3s,color .3s,box-shadow .3s}}
#fif-process .fp_jcG2 .fp_jcDot{{border-color:var(--b)}}
#fif-process .fp_jcNode[data-done] .fp_jcDot{{background:var(--a);border-color:var(--a);color:#fff}}
#fif-process .fp_jcG2 .fp_jcNode[data-done] .fp_jcDot{{background:var(--b);border-color:var(--b)}}
#fif-process .fp_jcNode[aria-selected="true"] .fp_jcDot{{background:var(--a);border-color:var(--a);color:#fff;box-shadow:0 0 0 6px rgba(60,167,210,.18)}}
#fif-process .fp_jcG2 .fp_jcNode[aria-selected="true"] .fp_jcDot{{background:var(--b);border-color:var(--b);box-shadow:0 0 0 6px rgba(26,111,150,.18)}}
#fif-process .fp_jcLbl{{font-size:.8125rem;line-height:1.3;transition:color .3s}}
#fif-process .fp_jcNode:hover .fp_jcLbl,#fif-process .fp_jcNode[aria-selected="true"] .fp_jcLbl{{color:var(--charcoal)}}
#fif-process .fp_jcNode[aria-selected="true"] .fp_jcLbl{{font-weight:500}}
#fif-process .fp_jcNode:focus-visible{{outline:none}}
#fif-process .fp_jcNode:focus-visible .fp_jcDot{{outline:2px solid var(--b);outline-offset:3px}}
#fif-process .fp_jcGate{{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;gap:8px;padding:0 clamp(14px,2vw,28px);align-self:flex-end;margin-bottom:auto}}
#fif-process .fp_jcGateIc .fp_ck{{display:block;width:38px;height:38px}}
#fif-process .fp_jcGateIc .fp_ck circle{{fill:var(--charcoal,#3a3a3a)}}
#fif-process .fp_jcGateL{{font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--charcoal)}}
#fif-process .fp_jcPanels{{display:grid;background:var(--light,#f1f1f1)}}
#fif-process .fp_jcP{{grid-area:1/1;display:grid;visibility:hidden;opacity:0;transition:opacity .35s ease,visibility 0s .35s}}
#fif-process .fp_jcP[data-on]{{visibility:visible;opacity:1;transition:opacity .35s ease}}
#fif-process .fp_jcTxt{{display:flex;flex-direction:column;align-items:flex-start;padding:clamp(24px,3vw,44px)}}
#fif-process .fp_jcMeta{{display:flex;align-items:center;gap:14px;margin-bottom:18px}}
#fif-process .fp_jcCount{{font-size:.8125rem;color:var(--grey-ink)}}
#fif-process .fp_jcCount b{{font-size:1.5rem;font-weight:300;color:var(--charcoal);margin:0 2px}}
#fif-process .fp_jcPill{{padding:5px 11px;background:var(--a);color:#fff;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase}}
#fif-process .fp_jcP2 .fp_jcPill{{background:var(--b)}}
#fif-process .fp_jcTxt h3{{align-self:stretch;margin:0 0 12px;font-size:clamp(1.625rem,2.4vw,2.25rem);font-weight:300;line-height:1.15;letter-spacing:-.02em;color:var(--charcoal)}}
#fif-process .fp_jcTxt>p{{margin:0;font-size:1rem;line-height:1.6;color:var(--grey-ink)}}
#fif-process .fp_jcTxt .fp_jTag{{display:inline-block;margin-top:12px;padding:5px 10px;border:1px solid rgba(26,111,150,.35);border-radius:999px;font-size:.75rem;color:#1a6f96}}
#fif-process .fp_jcOut{{align-self:stretch;margin-top:24px;padding:16px 18px;background:#fff;border-left:3px solid var(--a)}}
#fif-process .fp_jcP2 .fp_jcOut{{border-left-color:var(--b)}}
#fif-process .fp_jcOut .fp_k{{margin-bottom:6px}}
#fif-process .fp_jcOut p{{margin:0;font-size:1.0625rem;line-height:1.45;color:var(--charcoal)}}
#fif-process .fp_jcNav{{display:flex;gap:10px;align-items:stretch;margin-top:auto;padding-top:28px}}
#fif-process .fp_jcBtn{{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 18px;border:1px solid #1a6f96;background:#fff;color:#1a6f96;font:inherit;font-size:.9375rem;text-decoration:none;cursor:pointer;transition:background .25s,color .25s}}
#fif-process .fp_jcBtn span{{font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;opacity:.75}}
#fif-process .fp_jcBtn svg{{width:16px;height:16px;flex:none}}
#fif-process .fp_jcNext{{background:#1a6f96;color:#fff;text-align:left}}
#fif-process .fp_jcNext:hover{{background:#145a7a}}
#fif-process .fp_jcPrev{{width:48px;justify-content:center;padding:0}}
#fif-process .fp_jcPrev:hover{{background:#e8f4fa}}
#fif-process .fp_jcBtn:focus-visible{{outline:2px solid #3ca7d2;outline-offset:3px}}
#fif-process .fp_jcImg{{margin:0;min-height:240px;overflow:hidden;background:#e1e1e1}}
#fif-process .fp_jcImg img{{width:100%;height:100%;object-fit:cover;display:block}}
@media (min-width:1101px){{
#fif-process .fp_jcP{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G)}}
#fif-process .fp_jcTxt{{grid-column:1/span 6;padding-right:0}}
#fif-process .fp_jcImg{{grid-column:7/-1;min-height:100%}}
}}
@media (max-width:1100px){{#fif-process .fp_jcImg{{order:-1;aspect-ratio:16/9;min-height:0}}}}
@media (min-width:601px) and (max-width:1100px){{#fif-process .fp_jcImg{{aspect-ratio:21/9}}}}
@media (max-width:900px){{
#fif-process .fp_jcGh b{{display:none}}
#fif-process .fp_jcGh{{padding-bottom:10px;margin-bottom:16px}}
#fif-process .fp_jcLbl{{display:none}}
#fif-process .fp_jcDot{{width:32px;height:32px;font-size:.75rem}}
#fif-process .fp_jcNode{{padding:0}}
#fif-process .fp_jcNode::before,#fif-process .fp_jcNode::after{{left:32px;top:16px}}
#fif-process .fp_jcGate{{padding:0 8px;align-self:flex-start;margin-top:38px}}
#fif-process .fp_jcGateIc .fp_ck{{width:32px;height:32px}}
#fif-process .fp_jcGateL{{display:none}}
#fif-process .fp_jcNav{{flex-wrap:nowrap;width:100%}}
#fif-process .fp_jcNext{{flex:1 1 auto;padding:10px 14px;font-size:.875rem}}
}}
@media (max-width:600px){{#fif-process .fp_jcGh .fp_k{{font-size:.625rem;letter-spacing:.1em}}#fif-process .fp_jcNode::before,#fif-process .fp_jcNode::after{{left:30px}}#fif-process .fp_jcDot{{width:30px;height:30px}}}}

/* review pills */
.fp_fab{{position:fixed;right:16px;bottom:76px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}}
.fp_fab[data-show]{{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}}
.fp_fab span{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}}
.fp_fab button{{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}}
.fp_fab button[aria-pressed="true"]{{background:#3ca7d2;border-color:#3ca7d2;color:#fff}}
'''
FABS = ('<nav class="fp_fab" data-for="journey" data-attr="data-fv" aria-label="Key focus areas layout (review)"><span>Focus</span>'
        '<button type="button" data-v="a" aria-pressed="false">A</button><button type="button" data-v="b" aria-pressed="false">B</button><button type="button" data-v="c" aria-pressed="true">C</button></nav>'
        '<nav class="fp_fab" data-for="fif-process" data-attr="data-jv" aria-label="Participant journey layout (review)"><span>Journey</span>'
        '<button type="button" data-v="a" aria-pressed="false">A</button><button type="button" data-v="b" aria-pressed="false">B</button><button type="button" data-v="c" aria-pressed="true">C</button></nav>')
TJS = '''<script id="fifTabsJs">(function(){function tabs(root,tabSel,panSel,done){var ts=[].slice.call(root.querySelectorAll(tabSel)),ps=[].slice.call(root.querySelectorAll(panSel));if(!ts.length)return;
function set(i,f){i=Math.max(0,Math.min(ts.length-1,i));ts.forEach(function(t,k){var on=k===i;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;if(done){if(k<i)t.setAttribute('data-done','');else t.removeAttribute('data-done')}});ps.forEach(function(p,k){if(k===i)p.setAttribute('data-on','');else p.removeAttribute('data-on')});root.style.setProperty('--i',i);if(f==='tab')ts[i].focus();return i}
ts.forEach(function(t,k){t.addEventListener('click',function(){set(k)});t.addEventListener('keydown',function(e){var m={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(m){e.preventDefault();set(k+m,'tab')}else if(e.key==='Home'){e.preventDefault();set(0,'tab')}else if(e.key==='End'){e.preventDefault();set(ts.length-1,'tab')}})});
ps.forEach(function(p){[].forEach.call(p.querySelectorAll('[data-go]'),function(b){b.addEventListener('click',function(){var i=set(+b.getAttribute('data-go'));var nb=ps[i].querySelector(b.classList.contains('fp_jcPrev')?'.fp_jcPrev':'.fp_jcNext')||ps[i].querySelector('.fp_jcBtn');if(nb)nb.focus({preventScroll:true})})})})}
var fc=document.querySelector('#journey .fp_fc');if(fc)tabs(fc,'.fp_fcTab','.fp_fcP',false);
var jc=document.querySelector('#fif-process .fp_jc');if(jc)tabs(jc,'.fp_jcNode','.fp_jcP',true)})();</script>'''
JS = '''<script id="fifPolishJs">(function(){[].forEach.call(document.querySelectorAll('.fp_fab'),function(f){var sec=document.getElementById(f.getAttribute('data-for')),at=f.getAttribute('data-attr');if(!sec)return;document.body.appendChild(f);
var vs=[].slice.call(sec.querySelectorAll('['+at+']'));
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');vs.forEach(function(x){x.hidden=x.getAttribute(at)!==v});[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec);else f.setAttribute('data-show','')})})();</script>'''
# unique photos for project cards (Focus B rows already use the area photos)
for a,b,alt in [('area_water.webp','hd/s_irrig.webp','A farmer checking irrigated rows at a participating farm'),
                ('area_protected.webp','creta_greenhouse.webp','Misting inside a protected greenhouse'),
                ('area_organic.webp','hd/rd_lt_i_soil.webp','Preparing a soil sample for nutrient analysis')]:
    s = re.sub(r'(f_projImg"><img src="ivp/img/)'+re.escape(a)+r'" alt="[^"]*"', r'\g<1>'+b+'" alt="'+alt+'"', s, count=1)
k = s.rfind('</body>')
s = s[:k] + f'<style id="fifPolishCss">{CSS}\n</style>' + FABS + JS + TJS + s[k:]
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', OUT)
