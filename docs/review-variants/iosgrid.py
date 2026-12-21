"""iO Sense (master service template): one explicit 12-column grid for every section (owner 2026-12-21: "perjelas grid
system, tiap copywriting refers to grid systems; hero image dan text 50:50; body text seperti the challenge, 2 line;
jangan ada copywriting yang cuma 1, carikan dia teman").

Grid (desktop >= 1101px; tablet/mobile unchanged): 12 columns, gutter --G = 32px, inside the page content box.
- Hero: text in columns 1-6, photo = the right 50% of the screen.
- Section heads (.cx_hrow / .cl_head with an eyebrow): eyebrow full row; heading columns 1-6; body columns 8-12,
  bottom-aligned to the heading, 2 lines.
- What it does (#sv-offer): photo columns 1-6, text columns 7-12 (feature grid 2 x 3 columns).
- Proof (#sv-proof, photo layout): photo columns 1-5, blue panel columns 6-12; panel text columns 7-11 (heading on 2 lines).
- Process (#sv-process): 4 cards x 3 columns, grid gutter.
- Engagement table (#sv-models): label / managed / direct = 4 / 4 / 4 columns.
- CTA (#sv-cta): blue box columns 1-7 (text columns 2-6, heading on 2 lines), related services columns 8-12 (text from column 9, one gutter inside the box edge).
- Platform features table (#sv-capabilities): tab list = columns 1-4 (+ half gutter), content panel columns 5-12, its text from column 6 to one gutter inside the panel edge.
- Hero numbers: 3 x 2 columns.
- Text: headings balanced, body text "pretty" (no single orphan word on a last line).
- Copy: heads that had a single line or no body get a second sentence (new copy, pending review).
Idempotent.

Usage: python3 iosgrid.py <pubroot>
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
P = ROOT + '/svc-io-sense.html'

C = 'calc((100% - 11 * var(--G)) / 12)'          # one column, inside a 12-column box
C_HALF = 'calc((200% - 11 * var(--G)) / 12)'     # one column, inside a half-width (6-column) box
HEAD = ':has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2))'
CL = ':has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2))'

CSS = f'''<style id="iosGridCss">
@media (min-width:1101px){{
.s_root{{--G:32px}}
/* text: no orphan words, balanced headings */
.s_root main p,.s_root main li,.s_root main .sv_lead{{text-wrap:pretty}}
.s_root main :is(h1,h2,h3){{text-wrap:balance}}

/* hero 50:50 */
.sv_heroMedia{{width:50%!important}}
.sv_heroTxt{{width:calc(50% - var(--G) / 2)!important;max-width:none!important}}
.sv_heroTxt .sv_lead{{max-width:none!important}}

/* section heads: heading cols 1-6, body cols 8-12, bottom-aligned */
.cx_hrow{HEAD},.cl_head{CL}{{display:grid!important;grid-template-columns:repeat(12,minmax(0,1fr))!important;column-gap:var(--G)!important;align-items:end!important}}
.cx_hrow{HEAD}>div:first-child>.c_eyebrow,.cl_head{CL}>.cl_hL>.c_eyebrow{{grid-column:1/-1!important}}
.cx_hrow{HEAD}>div:first-child>:is(h2,h3,.x_h2),.cl_head{CL}>.cl_hL>:is(h2,h3,.x_h2){{grid-column:1/span 6!important;max-width:none!important}}
.cx_hrow{HEAD}>.cx_hrowP,.cl_head{CL}>.cl_hR{{grid-column:8/span 5!important;max-width:none!important;padding-left:0!important;margin:0!important;align-self:end!important;flex:none!important}}
.cl_head{CL}>.cl_hR p{{max-width:none!important}}

/* what it does: photo cols 1-6, text cols 7-12 */
#sv-offer .sw_offer{{grid-template-columns:repeat(12,minmax(0,1fr))!important;column-gap:var(--G)!important}}
#sv-offer .sw_oMedia{{grid-column:1/span 6}}
#sv-offer .sw_oBody{{grid-column:7/span 6}}
#sv-offer .sw_oGrid{{column-gap:var(--G)!important}}

/* column unit inside the content box (container query units) */
#sv-proof .cx_in,#sv-cta .cx_in,#sv-capabilities .cx_in,.sv_heroIn{{container-type:inline-size}}
#sv-proof,#sv-cta,#sv-capabilities,.sv_hero{{--c:calc((100cqw - 11 * var(--G)) / 12)}}

/* hero numbers: 3 x 2 columns */
.sv_heroTxt .sv_chips{{display:grid!important;grid-template-columns:repeat(3,calc(2 * var(--c) + var(--G)))!important;column-gap:var(--G)!important}}

/* proof: photo cols 1-5 | blue panel cols 6-12, panel text cols 7-11 (heading on 2 lines) */
#sv-proof .sw_pf{{display:grid!important;grid-template-columns:calc(5 * var(--c) + 4.5 * var(--G)) minmax(0,1fr)!important;gap:0!important}}
#sv-proof .sw_pfImg,#sv-proof .sw_pfBody{{width:auto!important;max-width:none!important}}
#sv-proof .sw_pfBody{{padding-left:calc(var(--c) + 1.5 * var(--G))!important;padding-right:calc(var(--c) + var(--G))!important}}
#sv-proof .sw_pfImg .sw_pfKey{{left:calc(var(--c) + var(--G))!important}}

/* process: 4 cards x 3 columns */
#sv-process .pc_grid{{column-gap:var(--G)!important}}

/* engagement table: 4 / 4 / 4 columns */
#sv-models .sw_tr{{grid-template-columns:repeat(3,minmax(0,1fr))!important}}

/* platform features: list cols 1-4 (+ half gutter), content panel cols 5-12, its text cols 6-11 */
#sv-capabilities .ct{{grid-template-columns:calc(4 * var(--c) + 3.5 * var(--G)) minmax(0,1fr)!important}}
#sv-capabilities .ct_pHead,#sv-capabilities .ct_pBody,#sv-capabilities .ct_foot{{padding-left:calc(var(--c) + 1.5 * var(--G))!important;padding-right:var(--G)!important}}
#sv-capabilities .ct_pBody .sv_cks{{column-gap:var(--G)!important}}

/* CTA: blue cols 1-7 (text cols 2-6, heading on 2 lines), related cols 8-12 (text cols 9-11) */
#sv-cta .sv_cta{{display:grid!important;grid-template-columns:calc(7 * var(--c) + 6.5 * var(--G)) minmax(0,1fr)!important;gap:0!important}}
#sv-cta .sv_ctaL{{padding-left:calc(var(--c) + var(--G))!important;padding-right:calc(var(--c) + 1.5 * var(--G))!important}}
#sv-cta .sv_ctaR{{padding-left:calc(var(--c) + 1.5 * var(--G))!important;padding-right:var(--G)!important}}
}}
</style>'''

COPY = [
    # (section id, old text, new text): heads that had one line or no body get a second sentence
    ('sv-models', 'Start with a single product or combine the full portfolio.',
     'Start with a single product or combine the full portfolio. Every engagement includes the sensor hardware, the platform and customer support.'),
    ('sv-cta', 'Talk to the iO team about a managed deployment or a direct purchase.',
     'Talk to the iO team about a managed deployment or a direct purchase. We will help you choose the right setup for your farm.'),
]
PROCESS_BODY = ('<p class="cx_hrowP" data-reveal>We scout, test and deploy proven agricultural technologies with our partners, '
                'so every solution is validated before it reaches your farm.</p>')

s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="iosGridCss">.*?</style>', '', s, flags=re.S)
k = s.rfind('</body>')
k = k if k >= 0 else len(s)
s = s[:k] + CSS + s[k:]

for sid, old, new in COPY:
    i = s.index(f'id="{sid}"')
    j = s.index('</section>', i)
    sec = s[i:j]
    if new not in sec:
        assert old in sec, (sid, old)
        sec = sec.replace(old, new, 1)
    s = s[:i] + sec + s[j:]

i = s.index('id="sv-process"')
j = s.index('</section>', i)
sec = s[i:j]
if 'cx_hrowP' not in sec:
    m = re.search(r'(<div class="cx_hrow"><div>.*?</h2></div>)(</div>)', sec, re.S)
    sec = sec[:m.start()] + m.group(1) + PROCESS_BODY + m.group(2) + sec[m.end():]
s = s[:i] + sec + s[j:]

open(P, 'w', encoding='utf-8').write(s)
print('ok', P)
