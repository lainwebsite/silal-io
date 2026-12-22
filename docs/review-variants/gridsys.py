"""Responsive grid system + review grid overlay for every artifact page (idempotent).
python3 gridsys.py <gcls.json> <in_dir> <out_dir>
- Tokens --cols/--col-gap/--gutter/--max per breakpoint (<600: 4/16/20; 600-1023: 8/20/clamp(24,4vw,40); >=1024: 12/clamp(16,1.8vw,32)/clamp(20,4vw,64)), max content 1920 (as live; side gutter outside it).
- Every .s_wrap: max-width var(--max), centred, padding-inline var(--gutter). Plain section wraps become the grid, children full span.
- Per page rules from gcls.json (built by gcls.js at 1440): head (heading 1-8 | body 9-12), splitm (photo 5 cols, text from col 7;
  photo on the right mirrors: text 1-6 | photo 8-12), splitt (6+6), cards (12/n each), cards5 (5-up keeps 5 tracks on desktop).
  Tablet: head full / body 1-6, splits 4+4, cards 2 per row (odd last full). Mobile: everything 1/-1 stacked.
- Adds <script id="gridOverlayJs" src="grid-overlay.js"> (review only; deploy_all.py strips it)."""
import json
import os
import re
import sys

G = ':not(#_g0):not(#_g1):not(#_g2)'          # +3 ids, beats the page's own id rules
P = f'html{G} '
D, T, M = '@media (min-width:1024px)', '@media (min-width:600px) and (max-width:1023px)', '@media (max-width:599px)'
VIS = ':not([hidden],script,style,template)'
GRID = 'display:grid!important;grid-template-columns:repeat(var(--cols),minmax(0,1fr))!important;column-gap:var(--col-gap)!important'
FREE = 'width:auto!important;max-width:none!important;justify-self:stretch!important;margin-left:0!important;margin-right:0!important'
HEADING = ':is(h1,h2,h3,.x_h2)'
EYEBROW = ':is(.c_eyebrow,.x_label,.sv_eb,[class*="eyebrow"],[class*="Eyebrow"])'
BODY = f':not(:has({HEADING})):not({HEADING}):not({EYEBROW})'

BASE = f'''
:root,.s_root,.s_root[data-wide],.s_wrap{{--cols:4!important;--max:1920px!important}}
:root,:root *{{--col-gap:16px!important;--gutter:20px!important}}
@media (min-width:600px){{:root,.s_root,.s_root[data-wide],.s_wrap{{--cols:8!important}}:root,:root *{{--col-gap:20px!important;--gutter:clamp(24px,4vw,40px)!important}}}}
{D}{{:root,.s_root,.s_root[data-wide],.s_wrap{{--cols:12!important}}:root,:root *{{--col-gap:clamp(16px,1.8vw,32px)!important;--gutter:clamp(20px,4vw,64px)!important}}}}
{P}.s_wrap{{max-width:calc(var(--max) + 2 * var(--gutter))!important;margin-inline:auto!important;padding-inline:var(--gutter)!important;box-sizing:border-box!important}}
{P}main .s_wrap[class="s_wrap"]{{{GRID}}}
:where(main .s_wrap[class="s_wrap"])>*{{grid-column:1/-1;min-width:0}}
{D}{{
{P}.hm_press .n_feature{{grid-template-columns:repeat(var(--cols),minmax(0,1fr))!important;column-gap:var(--col-gap)!important}}
{P}.hm_press .n_feature>.n_figure{{grid-column:1/span 6!important;width:auto!important;max-width:none!important}}
{P}.hm_press .n_feature>.n_featureText{{grid-column:8/-1!important;width:auto!important;max-width:none!important}}
{P}.hm_press .n_featureExcerpt{{max-width:none!important}}
{P}.s_footerGrid{{grid-template-columns:repeat(var(--cols),minmax(0,1fr))!important;column-gap:var(--col-gap)!important}}
{P}.s_footerGrid>.s_footerCols{{grid-column:1/span 7!important;display:grid!important;grid-template-columns:subgrid!important;column-gap:var(--col-gap)!important}}
{P}.s_footerCols>:nth-child(1){{grid-column:1/span 3!important}}
{P}.s_footerCols>:nth-child(2){{grid-column:4/span 2!important}}
{P}.s_footerCols>:nth-child(3){{grid-column:6/span 2!important}}
{P}.s_footerGrid>.s_footerBrand{{grid-column:8/-1!important;min-width:0}}
{P}.s_footerBrand>.s_footerId{{max-width:calc(100% - var(--fm) * 1.3564 * 0.984 - 24px)!important}}
{P}.s_footerId>img{{max-width:100%!important;height:auto!important}}
{P}.s_footerId address span{{white-space:normal!important}}
}}
{P}:is(.x_body,.cx_hrowP,.rt_pText,.cl_hR,.x_lead,.fmN_tk,.cnP_head>p,.hp_notSureTx>p),{P}:is(.x_body,.cx_hrowP,.rt_pText,.cl_hR,.x_lead,.fmN_tk,.cnP_head>p,.hp_notSureTx>p) *{{text-align:left!important;text-align-last:auto!important;hyphens:manual!important}}
'''


def nth(k):
    return f'>:nth-child({k} of {VIS})'


def rules(sel, kind, n, mf):
    S = P + sel
    out = {D: [], T: [], M: []}
    for q in out:
        out[q].append(f'{S}{{{GRID}}}')
    out[M].append(f'{S}>*{{grid-column:1/-1!important;grid-row:auto!important;{FREE}}}')
    if kind == 'head':
        hd = f'{S}>:has({HEADING})'
        out[D] += [f'{S}>*,{hd}>*{{grid-column:1/span 8!important;grid-row:auto!important}}',
                   f'{S}>{EYEBROW},{hd}>{EYEBROW}{{grid-column:1/-1!important}}',
                   f'{S}>{BODY}{{grid-column:9/-1!important;{FREE};padding-left:0!important;text-align-last:auto!important}}']
        out[T] += [f'{S}>*,{hd}>*{{grid-column:1/-1!important;grid-row:auto!important}}',
                   f'{S}>{BODY}{{grid-column:1/span 6!important;{FREE};padding-left:0!important;text-align-last:auto!important}}']
        out[M] += [f'{hd}>*{{grid-column:1/-1!important;grid-row:auto!important}}',
                   f'{S}>{BODY}{{text-align-last:auto!important}}']
    elif kind == 'splitm':
        a, b = (('1/span 5', '7/-1'), ('1/span 4', '5/-1')) if mf else (('8/-1', '1/span 6'), ('5/-1', '1/span 4'))
        for q, (x, y) in ((D, a), (T, b)):
            out[q] += [f'{S}{nth(1)}{{grid-column:{x}!important;grid-row:1!important;{FREE}}}',
                       f'{S}{nth(2)}{{grid-column:{y}!important;grid-row:1!important;{FREE}}}']
    elif kind == 'splitt':
        for q, (x, y) in ((D, ('1/span 6', '7/-1')), (T, ('1/span 4', '5/-1'))):
            out[q] += [f'{S}{nth(1)}{{grid-column:{x}!important;grid-row:auto!important;{FREE}}}',
                       f'{S}{nth(2)}{{grid-column:{y}!important;grid-row:auto!important;{FREE}}}']
    elif kind in ('cards', 'cards5'):
        if kind == 'cards':
            out[D].append(f'{S}>*{{grid-column:span {12 // n}!important;grid-row:auto!important;{FREE}}}')
        else:
            out[D] = [f'{S}{{column-gap:var(--col-gap)!important}}']
        out[T] += [f'{S}>*{{grid-column:span 4!important;grid-row:auto!important;{FREE}}}',
                   f'{S}>:last-child:nth-child(odd){{grid-column:1/-1!important}}']
    return out


def css_for(items):
    acc = {D: [], T: [], M: []}
    for it in items:
        for q, rs in rules(it['sel'], it['kind'], it['n'], it['mf']).items():
            acc[q] += rs
    return BASE + '\n'.join(f'{q}{{\n' + '\n'.join(rs) + '\n}' for q, rs in acc.items() if rs)


if __name__ == '__main__':
    cls, src, dst = sys.argv[1:4]
    data = json.load(open(cls))
    for f in sorted(os.listdir(src)):
        if not f.endswith('.html'):
            continue
        s = open(os.path.join(src, f), encoding='utf-8').read()
        s = re.sub(r'<style id="gridSysCss">.*?</style>', '', s, flags=re.S)
        s = re.sub(r'<script id="gridOverlayJs"[^>]*></script>', '', s)
        blk = f'<style id="gridSysCss">{css_for(data.get(f, []))}</style><script id="gridOverlayJs" src="grid-overlay.js" defer></script>'
        k = s.rfind('</body>')
        s = s[:k] + blk + s[k:] if k >= 0 else s + blk
        open(os.path.join(dst, f), 'w', encoding='utf-8').write(s)
        print(f, len(data.get(f, [])))
