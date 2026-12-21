"""iO Sense review round 1 (owner 2026-12-21), on top of iosgrid.py:
1. Section-head bodies: the body block is only as wide as its text needs for 2 even lines, justified edge to edge,
   and its right edge sits on the content edge (column 12 end). Widths are fixed per section (the text reveal splits
   lines, so they cannot be measured at runtime); the body may use columns 7-12.
   The Challenge body gets a second sentence so it can fill 2 lines (new copy, pending review).
2. Hero: the photo starts on the column 7 line, so there is a full gutter (32px) between the text and the photo.
3. What it does (#sv-offer): photo columns 1-5, text columns 7-12 (one empty column between them).
4. The Challenge (#sv-challenge): review variations A (current) / B (photo + list) / C (cause and effect), switched by
   a floating "Challenge A B C" pill that shows only while the section is on screen. Review-only: strip before Vercel.
Idempotent.

Usage: python3 iosreview.py <pubroot>
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
P = ROOT + '/svc-io-sense.html'

# body widths for 2 even lines at 14px (measured in Chromium with the page fonts; see BRIEF 2026-12-21)
WIDTHS = {'sv-challenge': 552, 'sv-capabilities': 440, 'sv-process': 460, 'sv-models': 512}

CHAL_OLD = 'Limited visibility leads to reactive irrigation, higher costs and inefficient resource use.'
CHAL_NEW = ('Limited visibility leads to reactive irrigation, higher costs and inefficient resource use. '
            'Most of what drives these losses happens below the surface, out of sight.')

CHALLENGES = [
    ('Extreme climate conditions', 'High temperatures and prolonged heat accelerate water loss from soil and crops.'),
    ('Rapid evapotranspiration', 'Evaporation increases irrigation demand and reduces water-use efficiency.'),
    ('Limited freshwater resources', 'Water scarcity places increasing pressure on sustainable irrigation practices.'),
    ('Fixed irrigation schedules', 'Irrigation is often based on time rather than actual crop requirements.'),
    ('Over- or under-irrigation', 'Applying too much or too little water reduces efficiency and affects crop health.'),
    ('Nutrient loss through leaching', 'Excess irrigation can wash valuable fertilisers beyond the root zone.'),
]
RESULTS = ['Limited root zone visibility', 'Reactive irrigation', 'Rising operating cost']
ARROW = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11m-4-4 4 4-4 4" fill="none" stroke="currentColor" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def head():
    return ('<div class="cl_head"><div class="cl_hL"><span class="c_eyebrow">The challenge</span>'
            '<h2 class="x_h2">The challenge beneath the surface</h2></div><div class="cl_hR"><p>' + CHAL_NEW + '</p></div></div>')


def rows(items, start=1):
    return ''.join(f'<li><span class="chv_n">{k:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>'
                   for k, (t, d) in enumerate(items, start))


VAR_B = ('<div class="chv_var" data-v="b" hidden>' + head() +
         '<div class="chv_b"><figure class="chv_bImg"><img src="ivp/img/hd/s_irrig.webp" alt="A grower checking an irrigated field" loading="lazy">'
         '</figure><div class="chv_bList"><ol class="chv_rows">' + rows(CHALLENGES) + '</ol>'
         '<div class="fw_band chv_band"><span class="fw_lab">The result</span><ul class="fw_pills">'
         + ''.join(f'<li>{r}</li>' for r in RESULTS) + '</ul></div></div></div></div>')

VAR_C = ('<div class="chv_var" data-v="c" hidden>' + head() +
         '<div class="chv_c">'
         '<div class="chv_grp"><span class="chv_lab">Conditions in the field</span><ol class="chv_rows">' + rows(CHALLENGES[:3]) + '</ol></div>'
         '<div class="chv_grp"><span class="chv_lab">How irrigation is managed</span><ol class="chv_rows">' + rows(CHALLENGES[3:], 4) + '</ol></div>'
         '<div class="chv_res"><span class="chv_lab">The result</span><ul>'
         + ''.join(f'<li>{ARROW}<span>{r}</span></li>' for r in RESULTS) + '</ul>'
         '<p>iO Sense brings the root zone into view, so irrigation follows what the crop needs.</p></div>'
         '</div></div>')

FAB = ('<nav class="chv_fab" aria-label="The challenge layout (review)"><span>Challenge</span>'
       '<button type="button" data-v="a" aria-pressed="true">A</button>'
       '<button type="button" data-v="b" aria-pressed="false">B</button>'
       '<button type="button" data-v="c" aria-pressed="false">C</button></nav>')

L = 'var(--line,rgba(89,84,83,.18))'


def css():
    w = ''.join(
        f'#{sid} :is(.cx_hrow,.cl_head)>:is(.cx_hrowP,.cl_hR){{width:min({px}px,100%)!important}}'
        for sid, px in WIDTHS.items() if px)
    return f'''<style id="iosReviewCss">
@media (min-width:1101px){{
/* 1. head bodies: as wide as 2 even lines need, justified, flush with the content edge */
.cx_hrow:has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2))>.cx_hrowP,.cl_head:has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2))>.cl_hR{{grid-column:7/-1!important;justify-self:end!important;text-align:justify;text-align-last:justify;hyphens:none}}
.cl_head>.cl_hR p{{text-align:inherit;text-align-last:inherit}}
{w}
/* 2. hero: photo from the column 7 line (full gutter to the text) */
.sv_heroMedia{{width:calc(50% - var(--G) / 2)!important}}
/* 3. what it does: photo cols 1-5, text cols 7-12 */
#sv-offer .sw_oMedia{{grid-column:1/span 5!important}}
#sv-offer .sw_oBody{{grid-column:7/span 6!important}}
/* 4b. photo + list */
#sv-challenge .chv_b{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:start}}
#sv-challenge .chv_bImg{{grid-column:1/span 5;margin:0;aspect-ratio:4/5;overflow:hidden;border-top:3px solid var(--io);position:sticky;top:calc(var(--hh,78px) + 24px)}}
#sv-challenge .chv_bList{{grid-column:7/span 6}}
/* 4c. cause and effect */
#sv-challenge .chv_c{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:stretch}}
#sv-challenge .chv_c>.chv_grp:nth-child(1){{grid-column:1/span 4}}
#sv-challenge .chv_c>.chv_grp:nth-child(2){{grid-column:5/span 4}}
#sv-challenge .chv_res{{grid-column:9/span 4}}
}}
#sv-challenge .chv_var[hidden],#sv-challenge [data-chv][hidden]{{display:none!important}}
#sv-challenge .chv_rows{{list-style:none;margin:0;padding:0;border-top:1px solid {L}}}
#sv-challenge .chv_rows li{{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;padding:22px 0;border-bottom:1px solid {L}}}
#sv-challenge .chv_n{{font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io);padding-top:6px;font-variant-numeric:tabular-nums}}
#sv-challenge .chv_rows h3{{margin:0 0 6px;font-size:clamp(1.25rem,1.6vw,1.5rem);font-weight:300;line-height:1.2;letter-spacing:-.015em;color:var(--charcoal)}}
#sv-challenge .chv_rows p{{margin:0;font-size:.9375rem;line-height:1.6;color:var(--grey-ink);text-wrap:pretty}}
#sv-challenge .chv_bImg img{{width:100%;height:100%;object-fit:cover;object-position:12% 50%;display:block}}
#sv-challenge .chv_band{{margin-top:clamp(28px,3vw,40px)}}
#sv-challenge .chv_lab{{display:block;margin:0 0 16px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink)}}
#sv-challenge .chv_grp .chv_rows li{{grid-template-columns:36px minmax(0,1fr)}}
#sv-challenge .chv_res{{background:var(--io-ink);color:#fff;padding:clamp(28px,3vw,40px);display:flex;flex-direction:column;border-top:3px solid var(--io)}}
#sv-challenge .chv_res .chv_lab{{color:#fff}}
#sv-challenge .chv_res ul{{list-style:none;margin:0;padding:0}}
#sv-challenge .chv_res li{{display:flex;gap:14px;align-items:center;padding:18px 0;border-bottom:1px solid rgba(255,255,255,.22);font-size:clamp(1.125rem,1.5vw,1.375rem);font-weight:300;line-height:1.25}}
#sv-challenge .chv_res li:first-child{{border-top:1px solid rgba(255,255,255,.22)}}
#sv-challenge .chv_res svg{{flex:0 0 20px;width:20px;height:20px;color:var(--io)}}
#sv-challenge .chv_res p{{margin:auto 0 0;padding-top:28px;font-size:.9375rem;line-height:1.6;color:rgba(255,255,255,.86);text-wrap:pretty}}
@media (max-width:1100px){{
#sv-challenge .chv_b,#sv-challenge .chv_c{{display:grid;grid-template-columns:1fr;gap:28px}}
#sv-challenge .chv_bImg{{aspect-ratio:16/9}}
}}
.chv_fab{{position:fixed;right:16px;bottom:76px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}}
.chv_fab[data-show]{{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}}
.chv_fab span{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}}
.chv_fab button{{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}}
.chv_fab button[aria-pressed="true"]{{background:#3ca7d2;border-color:#3ca7d2;color:#fff}}
</style>'''


JS = '''<script id="iosReviewJs">(function(){var sec=document.getElementById('sv-challenge'),f=document.querySelector('.chv_fab');if(!sec||!f)return;document.body.appendChild(f);
var vars=[].slice.call(sec.querySelectorAll('[data-chv],.chv_var'));
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');vars.forEach(function(x){x.hidden=(x.getAttribute('data-chv')||x.getAttribute('data-v'))!==v});[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec)}else f.setAttribute('data-show','')})();</script>'''


def run(widths=None):
    if widths:
        WIDTHS.update(widths)
    s = open(P, encoding='utf-8').read()
    # clean previous run
    s = re.sub(r'<style id="iosReviewCss">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="iosReviewJs">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<nav class="chv_fab".*?</nav>', '', s, flags=re.S)
    s = re.sub(r'<div class="chv_var" data-v="[bc]" hidden>.*?<!--/chv-->', '', s, flags=re.S)
    # 1. challenge body: second sentence
    i = s.index('id="sv-challenge"')
    j = s.index('</section>', i)
    sec = s[i:j]
    if CHAL_NEW not in sec:
        assert CHAL_OLD in sec
        sec = sec.replace(CHAL_OLD, CHAL_NEW, 1)
    # 4. variations: tag A, add B and C after it
    if 'data-chv="a"' not in sec:
        sec = sec.replace('<div class="rt_var" data-v="a" data-vk="fw">', '<div class="rt_var" data-v="a" data-vk="fw" data-chv="a">', 1)
    a0 = sec.index('data-chv="a"')
    a0 = sec.rindex('<div', 0, a0)
    depth = 0
    for mm in re.compile(r'<(/?)div\b[^>]*>').finditer(sec, a0):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            a1 = mm.end()
            break
    sec = sec[:a1] + VAR_B + '<!--/chv-->' + VAR_C + '<!--/chv-->' + sec[a1:]
    s = s[:i] + sec + s[j:]
    # head bodies: drop forced breaks so the fitted width decides the 2 lines
    for sid in ('sv-capabilities', 'sv-process', 'sv-models'):
        a = s.index('id="%s"' % sid); b = s.index('</p>', a)
        s = s[:a] + s[a:b].replace('<br class="bd">', ' ') + s[b:]
    k = s.rfind('</body>')
    k = k if k >= 0 else len(s)
    s = s[:k] + css() + FAB + JS + s[k:]
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', P, WIDTHS)


if __name__ == '__main__':
    run()
