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
# ---- Key focus areas C: the iO Sense capability tabs (tab list left, open area right), markup, CSS and JS copied
#      from svc-io-sense / svc-analytical-services (#sv-capabilities .ct, ct_top photo layout), re-scoped to #journey .fp_ctw
CKS = ('<svg class="fp_svck" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10"/><path d="m6 10.3 2.7 2.7L14 7.6" '
       'fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ct_tabs, ct_pans = '', ''
for k, (n, t, d, ex, src, alt) in enumerate(areas):
    on = k == 0
    ct_tabs += (f'<button type="button" class="ct_tab" role="tab" id="fct-t{k}" data-i="{k}" aria-selected="{"true" if on else "false"}" '
                f'aria-controls="fct-p{k}"{"" if on else " tabindex=-1"}><span class="ct_n">{k + 1:02d}</span><span class="ct_t">{t}</span>'
                f'<span class="ct_ar" aria-hidden="true">&rarr;</span></button>')
    lis = ''.join(f'<li>{CKS}<span>{e}</span></li>' for e in ex)
    ct_pans += (f'<div class="ct_pan" role="tabpanel" id="fct-p{k}" aria-labelledby="fct-t{k}" data-i="{k}"{" data-on" if on else ""}>'
                f'<div class="ct_top"><div class="ct_pHead"><span class="ct_big">{k + 1:02d}</span><div class="ct_pT"><span class="ct_of">Focus area {k + 1:02d} of 04</span>'
                f'<h3>{t.replace('Irrigation Management','<span class="fp_nw">Irrigation Management</span>')}</h3><p>{d}</p></div></div><figure class="ct_img"><img src="{src}" alt="{alt}" loading="lazy"></figure></div>'
                f'<div class="ct_pBody"><span class="fp_svlab">Example ideas</span><ul class="fp_svcks">{lis}</ul></div></div>')
FOCUS_C = (f'<div class="fp_var fp_ctw" data-fv="c"><div class="ct" data-ct><div class="ct_list" role="tablist" aria-orientation="vertical" '
           f'aria-label="Key focus areas">{ct_tabs}</div><div class="ct_stage"><div class="ct_panels">{ct_pans}</div>'
           f'<div class="ct_foot"><div class="ct_prog" aria-hidden="true"><i style="--w:25%"></i></div><span class="ct_cnt" aria-live="polite">01 / 04</span>'
           f'<div class="ct_nav"><button type="button" class="ct_pv" aria-label="Previous">&larr;</button><button type="button" class="ct_nx" aria-label="Next">&rarr;</button></div></div>'
           f'</div><div class="fp_ctNote"><span class="fp_k">Not sure where your idea fits?</span><p>Your idea does not have to fit one area exactly. Many strong ideas combine two or more.</p>'
           f'<a class="s_textLink" href="#fif-register">Apply with your idea {ARROW}</a></div></div></div>')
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
# ---- Participant journey C: the research-pathway timeline (precision breeding v2) applied to the journey:
#      9 step columns under the two journeys, then lanes = who supports you at each step (bars across the steps)
TL_VERB = ['Apply', 'Develop', 'Submit', 'Evaluate', 'Pitch', 'Mobilize', 'Deliver', 'Review', 'Progress']
TL_LANES = [('Farmer and sector engagement', 1, 2), ('Workshops and mentoring', 2, 3), ('Expert evaluation', 4, 5),
            ('Technical and project support', 6, 8), ('On-farm testing', 7, 8), ('Adoption and progression', 9, 9)]
tl_steps = ''
for i, (lab, h3, para, small) in enumerate(gates):
    c = i + 2
    num = txt(lab).partition(' · ')[0]
    lanes = [n for n, x, y in TL_LANES if x <= i + 1 <= y]
    tag = f'<span class="fp_tlTag">{small}</span>' if small else ''
    jh = ''
    if i in (0, 5):
        jh = (f'<li class="fp_tlJh{" fp_tlJh2" if i else ""}"><span>{"Journey 1" if i == 0 else "Journey 2"}</span>'
              f'{"From application to selection" if i == 0 else "From selection to project implementation"}</li>')
    tl_steps += (f'{jh}<li style="--c:{c}"><div class="fp_tlH"><span class="fp_tlN">{num}</span><h3>{TL_VERB[i]}</h3></div>'
                 f'<i class="fp_tlDot" aria-hidden="true"></i><div class="fp_tlP"><b>{h3}</b><p>{para}</p>{tag}</div>'
                 f'<ul class="fp_tlD">{"".join(f"<li>{n}</li>" for n in lanes)}</ul></li>')
tl_lanes = ''
for r, (n, x, y) in enumerate(TL_LANES, 5):
    steps_in = ', '.join(TL_VERB[k - 1] for k in range(x, y + 1))
    tl_lanes += (f'<i class="fp_tlRow" style="--r:{r}" aria-hidden="true"></i><span class="fp_tlL" style="--r:{r}">{n}'
                 f'<span class="fp_sr">: {steps_in}</span></span><b class="fp_tlB{" fp_tlB2" if x > 5 else ""}" style="--r:{r};--a:{x + 1};--b:{y + 2}" aria-hidden="true"></b>')
tl_v = ''.join(f'<i class="fp_tlV{" fp_tlGate" if c == 7 else ""}" style="--c:{c}" aria-hidden="true"></i>' for c in range(2, 11))
JOUR_C = (f'<div class="fp_var fp_tl"><div class="fp_tlG"><i class="fp_tlLine" aria-hidden="true"></i>{tl_v}'
          f'<span class="fp_tlJ" style="--a:2;--b:7" aria-hidden="true"><b>Journey 1</b> From application to selection</span>'
          f'<span class="fp_tlJ fp_tlJ2" style="--a:7;--b:11" aria-hidden="true"><b>Journey 2</b> From selection to project implementation</span>'
          f'<span class="fp_tlLh" aria-hidden="true">Who supports you</span>'
          f'<ol class="fp_tlS">{tl_steps}</ol>{tl_lanes}</div></div>')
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

/* 4. Key focus areas C: iO Sense capability tabs (copied CSS in CT_CSS) */
#journey .fp_ctw{{container-type:inline-size;margin-top:clamp(32px,3.4vw,52px)}}
#journey .fp_ctw .ct{{--c:calc((100cqw - 11 * var(--G,32px)) / 12)}}
#journey .fp_ctw .ct{{margin-top:0!important}}
#journey .fp_ctw .fp_nw{{white-space:nowrap}}
#journey .fp_ctw .fp_ctNote{{padding:24px 0 0}}
#journey .fp_ctw .fp_ctNote p{{margin:0 0 16px;font-size:.9375rem;line-height:1.6;color:var(--grey-ink)}}
#journey .fp_ctw .fp_ctNote .s_textLink{{display:inline-flex;align-items:center;gap:10px}}
@media (min-width:901px){{#journey .fp_ctw .ct{{grid-template-rows:auto 1fr}}#journey .fp_ctw .ct_list{{grid-column:1;grid-row:1}}#journey .fp_ctw .ct_stage{{grid-column:2;grid-row:1/span 2}}#journey .fp_ctw .fp_ctNote{{grid-column:1;grid-row:2;align-self:end;padding:28px 22px 30px 28px;border-top:1px solid {L}}}}}

/* 5. Participant journey C: the research-pathway timeline */
#fif-process .fp_tl{{--bl:#3ca7d2;--dk:#1a6f96;margin-top:clamp(8px,1vw,16px)}}
#fif-process .fp_sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
#fif-process .fp_tlG{{--lc:minmax(150px,1.1fr);display:grid;grid-template-columns:var(--lc) repeat(9,minmax(0,1fr));grid-template-rows:auto auto 22px auto repeat(6,auto);position:relative}}
#fif-process .fp_tlS{{display:contents;list-style:none;margin:0;padding:0}}
#fif-process .fp_tlS>li{{display:contents}}
#fif-process .fp_tlS>li.fp_tlJh{{display:none}}
#fif-process .fp_tlV{{grid-row:2/-1;grid-column:var(--c);justify-self:start;width:0;border-left:1px dashed rgba(127,130,132,.45);pointer-events:none}}
#fif-process .fp_tlGate{{grid-row:1/-1;border-left:2px solid var(--dk);transform:translateX(-.5px)}}
#fif-process .fp_tlJ{{grid-row:1;grid-column:var(--a)/var(--b);padding:0 14px 14px;margin-bottom:18px;border-bottom:2px solid var(--bl);font-size:15px;line-height:1.35;color:var(--charcoal)}}
#fif-process .fp_tlJ b{{display:block;margin-bottom:4px;font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink)}}
#fif-process .fp_tlJ2{{border-bottom-color:var(--dk)}}
#fif-process .fp_tlLine{{grid-row:3;grid-column:2/-1;align-self:center;height:2px;background:linear-gradient(90deg,var(--bl) 0 55.5%,var(--dk) 55.5%);margin-left:-4px}}
#fif-process .fp_tlDot{{grid-row:3;grid-column:var(--c);align-self:center;justify-self:start;width:9px;height:9px;border-radius:50%;background:var(--bl);box-shadow:0 0 0 3px #fff;transform:translateX(-4px);position:relative;z-index:1}}
#fif-process .fp_tlS>li:nth-child(n+7) .fp_tlDot{{background:var(--dk)}}
#fif-process .fp_tlH{{grid-row:2;grid-column:var(--c);padding:0 10px 10px 14px;display:flex;flex-direction:column;gap:4px}}
#fif-process .fp_tlN{{font-size:12px;font-weight:600;letter-spacing:.1em;color:var(--io-ink)}}
#fif-process .fp_tlH h3{{margin:0;font-size:13px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--charcoal);line-height:1.3}}
#fif-process .fp_tlP{{grid-row:4;grid-column:var(--c);padding:14px 10px 24px 14px}}
#fif-process .fp_tlP b{{display:block;margin-bottom:6px;font-size:14px;font-weight:500;line-height:1.35;color:var(--charcoal)}}
#fif-process .fp_tlP p{{margin:0;font-size:13px;line-height:1.55;color:var(--grey-ink)}}
#fif-process .fp_tlTag{{display:block;margin-top:10px;padding-left:10px;border-left:2px solid var(--bl);font-size:12px;line-height:1.4;color:var(--dk)}}
#fif-process .fp_tlD{{display:none}}
#fif-process .fp_tlLh{{grid-row:4;grid-column:1;align-self:end;padding:0 12px 12px 0;font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink)}}
#fif-process .fp_tlRow{{grid-row:var(--r);grid-column:1/-1;border-top:1px solid {L}}}
#fif-process .fp_tlRow:last-of-type{{border-bottom:1px solid {L}}}
#fif-process .fp_tlL{{grid-row:var(--r);grid-column:1;padding:16px 16px 16px 0;font-size:15px;line-height:1.35;color:var(--charcoal);align-self:center}}
#fif-process .fp_tlB{{grid-row:var(--r);grid-column:var(--a)/var(--b);align-self:center;height:34px;margin:9px 0;background:rgba(60,167,210,.16);border-top:3px solid var(--bl);position:relative;z-index:1}}
#fif-process .fp_tlB2{{background:rgba(26,111,150,.13);border-top-color:var(--dk)}}
@media (min-width:1101px) and (prefers-reduced-motion:no-preference){{
#fif-process .fp_tla .fp_tlLine{{transform:scaleX(0);transform-origin:left;transition:transform 1.4s cubic-bezier(.65,0,.35,1)}}
#fif-process .fp_tla :is(.fp_tlH,.fp_tlP){{opacity:0;transform:translateY(12px);transition:opacity .6s,transform .6s;transition-delay:calc(var(--c) * .1s)}}
#fif-process .fp_tla .fp_tlDot{{opacity:0;transform:translateX(-4px) scale(0);transition:opacity .5s,transform .5s;transition-delay:calc(var(--c) * .1s)}}
#fif-process .fp_tla .fp_tlB{{transform:scaleX(0);transform-origin:left;transition:transform .9s cubic-bezier(.22,1,.36,1);transition-delay:calc(.6s + var(--a) * .08s)}}
#fif-process .fp_tla :is(.fp_tlL,.fp_tlRow,.fp_tlJ,.fp_tlLh){{opacity:0;transition:opacity .6s .3s}}
#fif-process .fp_tla.is-in :is(.fp_tlLine,.fp_tlB){{transform:none}}
#fif-process .fp_tla.is-in :is(.fp_tlH,.fp_tlP,.fp_tlL,.fp_tlRow,.fp_tlJ,.fp_tlLh){{opacity:1;transform:none}}
#fif-process .fp_tla.is-in .fp_tlDot{{opacity:1;transform:translateX(-4px)}}
}}
@media (max-width:1100px){{
#fif-process .fp_tlG{{display:block}}
#fif-process :is(.fp_tlLine,.fp_tlV,.fp_tlRow,.fp_tlL,.fp_tlB,.fp_tlJ,.fp_tlLh){{display:none}}
#fif-process .fp_tlS{{display:block;position:relative;padding-left:26px}}
#fif-process .fp_tlS::before{{content:"";position:absolute;left:4px;top:8px;bottom:8px;border-left:2px solid var(--bl)}}
#fif-process .fp_tlS>li{{display:block;position:relative;padding:0 0 28px}}
#fif-process .fp_tlS>li:last-child{{padding-bottom:0}}
#fif-process .fp_tlS>li.fp_tlJh{{display:block;margin-left:-26px;padding:0 0 22px;font-size:17px;line-height:1.3;color:var(--charcoal);background:#fff;position:relative;z-index:1}}
#fif-process .fp_tlS>li.fp_tlJh2{{margin-top:8px;padding-top:22px;border-top:2px solid var(--dk)}}
#fif-process .fp_tlJh span{{display:block;margin-bottom:4px;font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink)}}
#fif-process .fp_tlDot{{position:absolute;left:-26px;top:3px;transform:none}}
#fif-process .fp_tlH{{padding:0 0 6px}}
#fif-process .fp_tlP{{padding:0 0 10px}}
#fif-process .fp_tlP b{{font-size:16px}}
#fif-process .fp_tlP p{{font-size:15px}}
#fif-process .fp_tlD{{display:flex;flex-wrap:wrap;gap:4px 14px;list-style:none;margin:0;padding:0}}
#fif-process .fp_tlD li{{font-size:13px;color:var(--charcoal);padding-left:12px;position:relative}}
#fif-process .fp_tlD li::before{{content:"";position:absolute;left:0;top:.55em;width:6px;height:6px;background:rgba(60,167,210,.25);border-top:2px solid var(--bl)}}
}}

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
CT_CSS = r'''.fp_svlab{display:block;font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink);margin-bottom:12px}
.fp_svcks{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.fp_svcks li{display:flex;gap:10px;align-items:flex-start;font-size:.9375rem;line-height:1.45;color:var(--charcoal)}
.fp_svck{flex:none;width:18px;height:18px;margin-top:1px}
.fp_svck circle{fill:var(--io)}
#journey .fp_ctw .ct{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(20px,2.4vw,32px);margin-top:clamp(36px,4vw,56px);align-items:stretch}
#journey .fp_ctw .ct_list{display:flex;flex-direction:column;background:#fff}
#journey .fp_ctw .ct_tab{all:unset;box-sizing:border-box;cursor:pointer;display:grid;grid-template-columns:34px minmax(0,1fr) 20px;align-items:center;gap:12px;padding:17px 22px;border-bottom:1px solid var(--line,rgba(89,84,83,.16));border-left:4px solid transparent;color:var(--charcoal);transition:background .3s,color .3s,border-color .3s,padding .3s}
#journey .fp_ctw .ct_tab:last-child{border-bottom:0}
#journey .fp_ctw .ct_n{font-size:.75rem;letter-spacing:.12em;color:var(--io-ink);font-variant-numeric:tabular-nums}
#journey .fp_ctw .ct_t{font-size:1.0625rem;line-height:1.25;font-weight:400;letter-spacing:-.01em}
#journey .fp_ctw .ct_ar{opacity:0;transform:translateX(-8px);transition:opacity .3s,transform .3s;font-size:1rem}
#journey .fp_ctw .ct_tab:hover{background:#f6f6f6}
#journey .fp_ctw .ct_tab:hover .ct_ar{opacity:.6;transform:none}
#journey .fp_ctw .ct_tab[aria-selected="true"]{background:var(--io-ink);border-left-color:var(--io);color:#fff;padding-left:28px}
#journey .fp_ctw .ct_tab[aria-selected="true"] .ct_n,#journey .fp_ctw .ct_tab[aria-selected="true"] .ct_t,#journey .fp_ctw .ct_tab[aria-selected="true"] .ct_ar{color:#fff;opacity:1;transform:none}
#journey .fp_ctw .ct_tab:focus-visible{outline:2px solid var(--io);outline-offset:-2px}
#journey .fp_ctw .ct_img{aspect-ratio:21 / 8;overflow:hidden}
#journey .fp_ctw .ct_img img{width:100%;height:100%;object-fit:cover;display:block}
@media(max-width:900px){#journey .fp_ctw .ct{grid-template-columns:1fr}#journey .fp_ctw .ct_list{flex-direction:row;overflow-x:auto;scrollbar-width:none;margin:0 -20px;padding:0 20px;background:transparent;gap:8px;scroll-snap-type:x proximity}#journey .fp_ctw .ct_list::-webkit-scrollbar{display:none}#journey .fp_ctw .ct_tab{flex:0 0 auto;grid-template-columns:auto auto;gap:10px;padding:13px 18px;border:1px solid var(--line,rgba(89,84,83,.2));border-left-width:1px;background:#fff;white-space:nowrap;scroll-snap-align:start}#journey .fp_ctw .ct_ar{display:none}#journey .fp_ctw .ct_tab[aria-selected="true"]{padding-left:18px}}
@media(prefers-reduced-motion:reduce){#journey .fp_ctw .ct_pan,#journey .fp_ctw .ct_tab,#journey .fp_ctw .ct_ar{transition:none}}
#journey .fp_ctw .ct_stage{display:flex;flex-direction:column;background:#fff;min-width:0;position:relative;border-top:3px solid var(--io)}
#journey .fp_ctw .ct_panels{display:grid;flex:1}
#journey .fp_ctw .ct_pan{grid-area:1 / 1;display:flex;flex-direction:column;opacity:0;visibility:hidden;transform:translateY(10px);transition:opacity .35s,transform .45s cubic-bezier(.2,.7,.2,1),visibility 0s .35s}
#journey .fp_ctw .ct_pan[data-on]{opacity:1;visibility:visible;transform:none;transition:opacity .35s,transform .45s cubic-bezier(.2,.7,.2,1),visibility 0s}
#journey .fp_ctw .ct_pHead{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:clamp(24px,3vw,48px);align-items:start;padding:clamp(28px,3.2vw,48px) clamp(28px,3.4vw,52px) clamp(24px,2.6vw,36px)}
#journey .fp_ctw .ct_big{font-size:clamp(4.25rem,6.4vw,6rem);line-height:.8;font-weight:300;letter-spacing:-.06em;color:var(--io);font-variant-numeric:tabular-nums;padding-top:.04em}
#journey .fp_ctw .ct_pT{display:flex;flex-direction:column;gap:12px;min-width:0}
#journey .fp_ctw .ct_of{font-size:.6875rem;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink);font-weight:500}
#journey .fp_ctw .ct_pT h3{margin:0;font-size:clamp(1.75rem,2.5vw,2.375rem);font-weight:300;line-height:1.1;letter-spacing:-.03em;color:var(--charcoal)}
#journey .fp_ctw .ct_pT p{margin:0;font-size:var(--fs-body);line-height:1.65;color:var(--grey-ink);max-width:36em}
#journey .fp_ctw .ct_pBody{padding:0 clamp(28px,3.4vw,52px) clamp(20px,2.4vw,32px)}
#journey .fp_ctw .ct_pBody .fp_svlab{display:block;margin:0 0 14px;font-size:.6875rem;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink);font-weight:500}
#journey .fp_ctw .ct_pBody .fp_svcks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(24px,3vw,48px);margin:0;padding:0;list-style:none;border-top:1px solid var(--line,rgba(89,84,83,.16))}
#journey .fp_ctw .ct_pBody .fp_svcks li{padding:14px 0;border-bottom:1px solid var(--line,rgba(89,84,83,.16));align-items:center}
#journey .fp_ctw .ct_img{aspect-ratio:21 / 8;overflow:hidden}
#journey .fp_ctw .ct_img img{width:100%;height:100%;object-fit:cover;display:block}
#journey .fp_ctw .ct_out{margin:18px 0 0;padding:16px 20px;border-left:3px solid var(--io);background:var(--light,#f1f1f1);font-size:.9375rem;line-height:1.55}
#journey .fp_ctw .ct_out b{display:block;font-size:.6875rem;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink);margin-bottom:4px;font-weight:500}
#journey .fp_ctw .ct_foot{display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:clamp(16px,2vw,28px);padding:18px clamp(28px,3.4vw,52px);border-top:1px solid var(--line,rgba(89,84,83,.16))}
#journey .fp_ctw .ct_prog{height:2px;background:rgba(60,167,210,.25);position:relative}
#journey .fp_ctw .ct_prog i{position:absolute;left:0;top:-1px;height:4px;width:var(--w,10%);background:var(--io-ink);transition:width .4s cubic-bezier(.2,.7,.2,1)}
#journey .fp_ctw .ct_cnt{font-size:.75rem;letter-spacing:.14em;color:var(--io-ink);font-variant-numeric:tabular-nums}
#journey .fp_ctw .ct_nav{position:static;display:flex;gap:8px}
#journey .fp_ctw .ct_nav button{all:unset;box-sizing:border-box;cursor:pointer;width:44px;height:44px;border-radius:50%;border:1px solid rgba(26,111,150,.5);display:grid;place-items:center;color:var(--io-ink);background:#fff;transition:background .3s,color .3s}
#journey .fp_ctw .ct_nav button:hover{background:var(--io-ink);color:#fff}
#journey .fp_ctw .ct_nav button:focus-visible{outline:2px solid var(--io);outline-offset:2px}
@media(max-width:1024px){#journey .fp_ctw .ct_pHead{grid-template-columns:1fr;row-gap:14px}#journey .fp_ctw .ct_big{font-size:3.5rem}}
@media(max-width:700px){#journey .fp_ctw .ct_pBody .fp_svcks{grid-template-columns:1fr}#journey .fp_ctw .ct_foot{grid-template-columns:minmax(0,1fr) auto}#journey .fp_ctw .ct_prog{grid-column:1/-1}}
@media (min-width:901px){#journey .fp_ctw .ct{column-gap:0!important;background:#fff}#journey .fp_ctw .ct_stage{border-top:0!important;border-left:1px solid var(--line,rgba(89,84,83,.18))}#journey .fp_ctw .ct_list{border-right:0}#journey .fp_ctw .ct_panels{position:relative}#journey .fp_ctw .ct_pan:not([data-on]){position:absolute;left:0;right:0;top:0}}
@media (min-width:1101px){#journey .fp_ctw .ct{grid-template-columns:calc(4 * var(--c) + 3.5 * var(--G)) minmax(0,1fr)!important}#journey .fp_ctw .ct_pHead,#journey .fp_ctw .ct_pBody,#journey .fp_ctw .ct_foot{padding-left:calc(var(--c) + 1.5 * var(--G))!important;padding-right:var(--G)!important}#journey .fp_ctw .ct_pBody .fp_svcks{column-gap:var(--G)!important}}
#journey .fp_ctw .ct_top{display:grid;grid-template-columns:minmax(0,1fr);align-items:start}
#journey .fp_ctw .ct_top>.ct_img{margin:0;overflow:hidden;background:#e9e9e9;aspect-ratio:16/9;order:-1}
#journey .fp_ctw .ct_top>.ct_img img{width:100%;height:100%;object-fit:cover;display:block}
@media (min-width:901px) and (max-width:1100px){#journey .fp_ctw .ct_top>.ct_img{aspect-ratio:21/9}}
@media (max-width:900px){#journey .fp_ctw .ct_panels{position:relative}#journey .fp_ctw .ct_pan:not([data-on]){position:absolute;left:0;right:0;top:0}}
@media (min-width:1101px){#journey .fp_ctw .ct_top{grid-template-columns:minmax(0,1fr) calc(3 * var(--c) + 2 * var(--G));column-gap:var(--G);padding:clamp(28px,3.2vw,48px) var(--G) 0 0}#journey .fp_ctw .ct_top>.ct_img{order:0;aspect-ratio:4/3}#journey .fp_ctw .ct_top>.ct_pHead{padding-top:0!important;padding-right:0!important;grid-template-columns:1fr;row-gap:18px}#journey .fp_ctw .ct_top .ct_big{font-size:clamp(3rem,4.2vw,4rem)}#journey .fp_ctw .ct_top+.ct_pBody{padding-top:clamp(24px,2.6vw,36px)}#journey .fp_ctw .ct_pan:not(:has(.ct_pBody)) .ct_top{grid-template-columns:minmax(0,1fr) calc(4 * var(--c) + 3 * var(--G));align-items:center;padding-bottom:clamp(28px,3.2vw,48px)}#journey .fp_ctw .ct_pan:not(:has(.ct_pBody)) .ct_top>.ct_pHead{padding-bottom:0!important}}'''
TJS = '''<script id="fifTabsJs">(function(){function tabs(root,tabSel,panSel,done){var ts=[].slice.call(root.querySelectorAll(tabSel)),ps=[].slice.call(root.querySelectorAll(panSel));if(!ts.length)return;
function set(i,f){i=Math.max(0,Math.min(ts.length-1,i));ts.forEach(function(t,k){var on=k===i;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;if(done){if(k<i)t.setAttribute('data-done','');else t.removeAttribute('data-done')}});ps.forEach(function(p,k){if(k===i)p.setAttribute('data-on','');else p.removeAttribute('data-on')});root.style.setProperty('--i',i);if(f==='tab')ts[i].focus();return i}
ts.forEach(function(t,k){t.addEventListener('click',function(){set(k)});t.addEventListener('keydown',function(e){var m={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(m){e.preventDefault();set(k+m,'tab')}else if(e.key==='Home'){e.preventDefault();set(0,'tab')}else if(e.key==='End'){e.preventDefault();set(ts.length-1,'tab')}})})}
(function(){[].forEach.call(document.querySelectorAll('[data-ct]'),function(r){var tabs=[].slice.call(r.querySelectorAll('.ct_tab')),pans=[].slice.call(r.querySelectorAll('.ct_pan')),cur=0;
var cnt=r.querySelector('.ct_cnt'),pg=r.querySelector('.ct_prog i');function go(i,f){cur=(i+tabs.length)%tabs.length;if(cnt)cnt.textContent=(cur<9?'0':'')+(cur+1)+' / '+(tabs.length<10?'0':'')+tabs.length;if(pg)pg.style.setProperty('--w',((cur+1)/tabs.length*100)+'%');tabs.forEach(function(t,k){var on=k===cur;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1});pans.forEach(function(p,k){if(k===cur)p.setAttribute('data-on','');else p.removeAttribute('data-on')});if(f)tabs[cur].focus()}
tabs.forEach(function(t,k){t.addEventListener('click',function(){go(k)});t.addEventListener('keydown',function(e){var j=null;var v=window.innerWidth>900;if(e.key==='ArrowDown'||e.key==='ArrowRight')j=k+1;else if(e.key==='ArrowUp'||e.key==='ArrowLeft')j=k-1;else if(e.key==='Home')j=0;else if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();go(j,true)}})});
var pv=r.querySelector('.ct_pv'),nx=r.querySelector('.ct_nx');if(pv)pv.addEventListener('click',function(){go(cur-1)});if(nx)nx.addEventListener('click',function(){go(cur+1)})})})();
var tg=document.querySelector('#fif-process .fp_tlG');if(tg&&'IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){tg.classList.add('fp_tla');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -15% 0px'});io.observe(tg)}})();</script>'''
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
s = s[:k] + f'<style id="fifPolishCss">{CSS}\n{CT_CSS}\n</style>' + FABS + JS + TJS + s[k:]
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', OUT)
