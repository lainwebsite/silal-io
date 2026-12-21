"""IVP child pages (Incubation, Accelerator, Agricultural Challenges): the iO Sense / Farm Innovation Fund head grid.
Usage: python3 ivpgrid.py <base.html> <out.html> <page>   (page = incubation | accelerator | agricultural-challenges)
Heads: eyebrow row 1; heading cols 1-6 next to a body (cols 1-8 alone) so long headings sit on 2 lines;
body = the iO Sense head body: cols 7-12, flush right, justified, 14px/1.6, as wide as its even lines need (--bw)."""
import sys

src, out, page = sys.argv[1:4]
PAGES = {
    'incubation': ('.s_wrap>.x_head', ['model', 'who', 'trl', 'arl', 'pathway', 'how-it-works', 'recGain', 'portfolio', 'outcomes'],
                   {'model': 425, 'trl': 385, 'pathway': 510, 'portfolio': 482}),
    'accelerator': ('.s_wrap>.x_head', ['acc-why', 'acc-focus', 'acc-model', 'acc-cohort'], {'acc-why': 532, 'acc-model': 288, 'acc-cohort': 423}),
    'agricultural-challenges': ('.s_wrap>.q_head1', ['ways', 'method', 'tech-teams'], {'tech-teams': 526}),
}
HS, IDS, BW = PAGES[page]  # BW = body widths measured at 1440 (bw3.js): narrowest width that keeps the line count, +1px
s = open(src, encoding='utf-8').read()
H = ':is(%s) %s' % (','.join('#' + i for i in IDS), HS)
# body = 2nd child of the head, or a <p> that sits in the first div after the heading (Incubation 'Our model')
B = f'{H}>:nth-child(2),{H}>div:first-child>:is(h2,.x_h2)~p'
HB = f'{H}>:nth-child(2) :is(p,.x_body,.x_lead),{H}>p:nth-child(2),{H}>div:first-child>:is(h2,.x_h2)~p'
HAS_B = f'{H}:is(:has(>:nth-child(2)),:has(>div:first-child>:is(h2,.x_h2)~p))'
EXTRA = {'agricultural-challenges': '@media (min-width:1101px){#tech-teams .q_head1 p:last-child{text-align-last:auto!important}}@media (max-width:600px){#al-miyah#al-miyah .q_ftGrp h2,#foodtech#foodtech .q_ftGrp h2{font-size:1.625rem!important}}'}.get(page, '')
BWCSS = ''.join('#%s{--bw:%dpx}' % kv for kv in BW.items())
CSS = f'''
section{{--G:32px}}
section p,section li{{text-wrap:pretty}}
section :is(h2,h3){{text-wrap:balance}}
@media (min-width:1101px){{
{H}{{display:grid!important;grid-template-columns:repeat(12,minmax(0,1fr))!important;column-gap:var(--G)!important;row-gap:var(--stack,20px)!important;align-items:end!important;width:auto!important;max-width:none!important}}
{H}>div:first-child{{display:contents!important}}
{H}>div:first-child>.c_eyebrow{{grid-column:1/-1!important;grid-row:1!important;margin:0!important;width:auto!important}}
{H}>div:first-child>:is(h2,.x_h2){{grid-column:1/span 8!important;grid-row:2!important;max-width:none!important;width:auto!important;margin:0!important}}
{H}:not(:has(.c_eyebrow))>div:first-child>:is(h2,.x_h2){{grid-row:1!important}}
{HAS_B}>div:first-child>:is(h2,.x_h2){{grid-column:1/span 6!important}}
{B}{{grid-column:7/-1!important;grid-row:1/span 2!important;justify-self:end!important;align-self:end!important;width:min(var(--bw,552px),100%)!important;max-width:none!important;margin:0!important;padding:0!important;flex:none!important}}
{HB}{{margin:0!important;max-width:none!important;font-size:var(--fs-body,14px)!important;line-height:1.6!important;color:var(--grey-ink)!important;text-align:justify;text-align-last:justify;hyphens:none}}
}}
@media (min-width:901px) and (max-width:1100px){{
{H}{{display:grid!important;grid-template-columns:minmax(0,1fr)!important;row-gap:20px!important}}
{H}>div:first-child{{display:contents!important}}
{H}>div:first-child>*,{H}>:nth-child(2){{grid-column:1/-1!important;grid-row:auto!important;max-width:760px!important;width:auto!important;margin:0!important;justify-self:start!important}}
{B}{{max-width:640px!important}}
{HB}{{max-width:640px!important;text-align:left!important;line-height:1.6!important;font-size:var(--fs-body,14px)!important}}
}}
@media (max-width:900px){{
{H}{{display:grid!important;grid-template-columns:minmax(0,1fr)!important;row-gap:16px!important;column-gap:0!important}}
{H}>div:first-child{{display:contents!important}}
{H}>div:first-child>*,{H}>:nth-child(2){{grid-column:1/-1!important;grid-row:auto!important;max-width:none!important;width:auto!important;margin:0!important;justify-self:stretch!important}}
{HB}{{text-align:left!important}}
}}
{BWCSS}
{EXTRA}
'''
assert '</head>' in s
s = s.replace('</head>', f'<style id="ivpGridCss">{CSS}</style>\n</head>', 1)
open(out, 'w', encoding='utf-8').write(s)
