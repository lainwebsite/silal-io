"""Apply the approved iO Sense master template (iosgrid.py + iosreview.py, v322-v324) to the child service pages:
Analytical Services, Program Management, Facility Management (owner 2026-12-21: "terapkan juga ke child pagenya").
Layout only, no copy changes. Sections a page does not have are simply not matched.

1. 12-column grid (the iosgrid.py CSS, unchanged): hero 50:50, section heads, offer, proof, capabilities table,
   engagement table, CTA, hero numbers, text wrapping.
2. Section-head bodies: as wide as two even lines need (measured per page, WIDTHS below), justified edge to edge,
   right edge on the content edge (columns 7-12). A body too long for 2 lines in 6 columns fills columns 7-12 and keeps
   a normal last line. Forced <br class="bd"> inside those bodies removed.
3. Hero photo from the column 7 line (full gutter), hero lead paragraph ends on the column 5 line.
4. What it does (#sv-offer): photo cols 1-5, text cols 7-12. Proof (#sv-proof): photo and blue panel 50:50, panel text
   from the column 8 line.
5. The Challenge (#sv-challenge): the chosen layout B (photo cols 1-5, hairline rows cols 7-12, result band if the page
   has one). Photos: AS ivp/img/hd/optimize_hd, PM ivp/img/fif_table (not used elsewhere on those pages).
"How it works" scrollers (#sv-process on these pages) are kept as they are.
Idempotent. Usage: python3 svctemplate.py <pubroot> [page ...]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
PAGES = sys.argv[2:] or ['svc-analytical-services', 'svc-program-management', 'svc-facility-management']

# the grid CSS, taken from iosgrid.py so both stay identical
_src = open(os.path.join(HERE, 'iosgrid.py'), encoding='utf-8').read()
_ns = {}
_argv = sys.argv
sys.argv = ['iosgrid.py', ROOT]
exec(_src.split('\nCOPY = [')[0], _ns)
sys.argv = _argv
GRID = _ns['CSS'].replace('id="iosGridCss"', 'id="svcGridCss"')

# 2-line widths at 14px (px): narrowest plain-text width that still fits 2 lines (+6px), measured in Chromium with the
# page fonts on a clone of the text (the reveal animation splits lines, so the live element cannot be measured);
# 0 = too long for 2 lines in 6 columns
WIDTHS = {
    'svc-analytical-services': {'sv-challenge': 254, 'sv-instr': 458, 'sv-prep': 372},
    'svc-program-management': {'sv-challenge': 515, 'sv-network': 567, 'sv-models': 207},
    'svc-facility-management': {'sv-finder': 197, 'sv-capabilities': 340, 'sv-cases': 368},
}
CHAL_IMG = {
    'svc-analytical-services': ('ivp/img/hd/optimize_hd.webp', 'A grower inspecting crop rows in the field'),
    'svc-program-management': ('ivp/img/fif_table.webp', 'Partners around a table at an iO workshop'),
}
HEAD_BODY = ':is(.cx_hrow:has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2))>.cx_hrowP,.cl_head:has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2))>.cl_hR)'
L = 'var(--line,rgba(89,84,83,.18))'


def css(page):
    w = ''
    for sid, px in WIDTHS.get(page, {}).items():
        if px:
            w += f'#{sid} {HEAD_BODY}{{width:min({px}px,100%)!important}}'
        else:
            w += f'#{sid} {HEAD_BODY},#{sid} {HEAD_BODY} p{{text-align-last:auto!important}}'
    return f'''<style id="svcTplCss">
@media (min-width:1101px){{
{HEAD_BODY}{{grid-column:7/-1!important;justify-self:end!important;text-align:justify;text-align-last:justify;hyphens:none}}
.cl_head>.cl_hR p{{text-align:inherit;text-align-last:inherit}}
{w}
.sv_heroMedia{{width:calc(50% - var(--G) / 2)!important}}
.sv_heroTxt .sv_lead{{max-width:calc(5 * var(--c) + 4 * var(--G))!important}}
#sv-offer .sw_oMedia{{grid-column:1/span 5!important}}
#sv-offer .sw_oBody{{grid-column:7/span 6!important}}
#sv-proof .sw_pf{{grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important}}
#sv-proof .sw_pfBody{{padding-left:calc(var(--c) + 1.5 * var(--G))!important;padding-right:var(--G)!important}}
#sv-challenge .chv_b{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:start}}
#sv-challenge .chv_bImg{{grid-column:1/span 5;margin:0;aspect-ratio:4/5;overflow:hidden;border-top:3px solid var(--io);position:sticky;top:calc(var(--hh,78px) + 24px)}}
#sv-challenge .chv_bList{{grid-column:7/span 6}}
}}
#sv-challenge .chv_b{{margin-top:clamp(32px,3.4vw,52px)}}
#sv-challenge .chv_rows{{list-style:none;margin:0;padding:0;border-top:1px solid {L}}}
#sv-challenge .chv_rows li{{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;padding:22px 0;border-bottom:1px solid {L}}}
#sv-challenge .chv_n{{font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io);padding-top:6px;font-variant-numeric:tabular-nums}}
#sv-challenge .chv_rows h3{{margin:0 0 6px;font-size:clamp(1.25rem,1.6vw,1.5rem);font-weight:300;line-height:1.2;letter-spacing:-.015em;color:var(--charcoal)}}
#sv-challenge .chv_rows h3:last-child{{margin:0}}
#sv-challenge .chv_rows p{{margin:0;font-size:.9375rem;line-height:1.6;color:var(--grey-ink);text-wrap:pretty}}
#sv-challenge .chv_bImg img{{width:100%;height:100%;object-fit:cover;object-position:20% 50%;display:block}}
#sv-challenge .chv_band{{margin-top:clamp(28px,3vw,40px)}}
@media (max-width:1100px){{
#sv-challenge .chv_b{{display:grid;grid-template-columns:1fr;gap:28px}}
#sv-challenge .chv_bImg{{margin:0;aspect-ratio:16/9;overflow:hidden;border-top:3px solid var(--io)}}
}}
</style>'''


def challenge_b(s, page):
    if page not in CHAL_IMG or 'id="sv-challenge"' not in s:
        return s
    i = s.index('id="sv-challenge"')
    j = s.index('</section>', i)
    sec = s[i:j]
    if 'class="chv_b"' in sec:
        return s
    m = re.search(r'<ol class="fw_cols"[^>]*>(.*?)</ol>(<div class="fw_band">.*?</ul></div>)?', sec, re.S)
    rows = ''
    for li in re.findall(r'<li class="fw_c">(.*?)</li>', m.group(1), re.S):
        n = re.search(r'<span class="fw_n">(.*?)</span>', li).group(1)
        rest = re.sub(r'<span class="fw_n">.*?</span>', '', li, count=1)
        rows += f'<li><span class="chv_n">{n}</span><div>{rest}</div></li>'
    band = (m.group(2) or '').replace('<div class="fw_band">', '<div class="fw_band chv_band">', 1)
    src, alt = CHAL_IMG[page]
    new = (f'<div class="chv_b"><figure class="chv_bImg"><img src="{src}" alt="{alt}" loading="lazy"></figure>'
           f'<div class="chv_bList"><ol class="chv_rows">{rows}</ol>{band}</div></div>')
    sec = sec[:m.start()] + new + sec[m.end():]
    return s[:i] + sec + s[j:]


def drop_breaks(s):
    for m in list(re.finditer(r'<p class="cx_hrowP"[^>]*>.*?</p>|<div class="cl_hR">.*?</div>', s, re.S))[::-1]:
        s = s[:m.start()] + m.group(0).replace('<br class="bd">', ' ') + s[m.end():]
    return s


def run(page):
    p = f'{ROOT}/{page}.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<style id="svcGridCss">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<style id="svcTplCss">.*?</style>', '', s, flags=re.S)
    s = drop_breaks(s)
    s = challenge_b(s, page)
    k = s.rfind('</body>')
    k = k if k >= 0 else len(s)
    s = s[:k] + GRID + css(page) + s[k:]
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', p)


if __name__ == '__main__':
    for pg in PAGES:
        run(pg)
