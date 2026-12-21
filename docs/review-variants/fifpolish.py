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
end = j.rindex('</section>')
end = j.rindex('</div>', 0, end)  # closes .j_jour
j = j[:end] + FOCUS_B + j[end:]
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
p = p.replace('<div class="s_wrap f_gates">', f'<div class="s_wrap fp_jWrap" data-jv="b">{JOUR_HEAD}{JOUR_B}</div><div class="s_wrap f_gates" data-jv="a" hidden>', 1)
s = s[:a] + p + s[b:]

# ---------------------------------------------------------------- CSS + pills + JS
L = 'var(--line,rgba(89,84,83,.18))'
CSS = f'''
/* 1. iO Sense grid */
@media (min-width:1101px){{
.s_root{{--G:32px}}
.s_root main p,.s_root main li{{text-wrap:pretty}}
.s_root main :is(h2,h3){{text-wrap:balance}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2)){{display:grid!important;grid-template-columns:repeat(12,minmax(0,1fr))!important;column-gap:var(--G)!important;row-gap:var(--stack,20px)!important;align-items:end!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>div:first-child{{display:contents!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>div:first-child>.c_eyebrow{{grid-column:1/-1!important;grid-row:1!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>div:first-child>:is(h2,.x_h2){{grid-column:1/span 6!important;grid-row:2!important;max-width:none!important;width:auto!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>:nth-child(2){{grid-column:8/span 5!important;grid-row:2!important;align-self:end!important;justify-self:stretch!important;width:auto!important;max-width:none!important;margin:0!important;flex:none!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>:nth-child(2) .x_body{{max-width:none!important}}
#journey .fk_head>div{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);row-gap:var(--stack,20px)}}
#journey .fk_head>div>.c_eyebrow{{grid-column:1/-1}}
#journey .fk_head>div>.x_h2{{grid-column:1/span 6;max-width:none}}
#fif-who .f_whoCards{{column-gap:var(--G)!important}}
}}
@media (min-width:901px) and (max-width:1100px){{
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2)){{display:grid!important;grid-template-columns:minmax(0,1fr)!important;row-gap:20px!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>div:first-child{{display:contents!important}}
section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>div:first-child>*,section .s_wrap>.x_head:has(>div:first-child>.c_eyebrow+:is(h2,.x_h2))>:nth-child(2){{grid-column:1/-1!important;grid-row:auto!important;max-width:720px!important;width:auto!important;margin:0!important;justify-self:start!important}}
}}
@media (max-width:600px){{#fif-why .x_h2{{font-size:1.625rem!important}}#fif-partners > div > div:nth-of-type(1) > div > h2.x_h2{{font-size:1.625rem!important}}}}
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

/* review pills */
.fp_fab{{position:fixed;right:16px;bottom:76px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}}
.fp_fab[data-show]{{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}}
.fp_fab span{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}}
.fp_fab button{{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}}
.fp_fab button[aria-pressed="true"]{{background:#3ca7d2;border-color:#3ca7d2;color:#fff}}
'''
FABS = ('<nav class="fp_fab" data-for="journey" data-attr="data-fv" aria-label="Key focus areas layout (review)"><span>Focus</span>'
        '<button type="button" data-v="a" aria-pressed="false">A</button><button type="button" data-v="b" aria-pressed="true">B</button></nav>'
        '<nav class="fp_fab" data-for="fif-process" data-attr="data-jv" aria-label="Participant journey layout (review)"><span>Journey</span>'
        '<button type="button" data-v="a" aria-pressed="false">A</button><button type="button" data-v="b" aria-pressed="true">B</button></nav>')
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
s = s[:k] + f'<style id="fifPolishCss">{CSS}\n</style>' + FABS + JS + s[k:]
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', OUT)
