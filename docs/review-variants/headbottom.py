"""Section heads on the iO Sense template pages (iO Sense, Analytical Services, Program Management, Facility Management):
the body text next to a heading sits on the heading's last line (bottom-aligned) instead of the top (owner 2026-12-21:
"buat body text menjadi rata bawah ... section semua template dari iO Sense"). Overrides the shared head rule
`align-self:start!important` for `.cx_hrow` / `.cl_head` heads; stacked (mobile) heads are unaffected because the body
then has its own row. Added at the end of <body> so it comes after every earlier head rule. Idempotent.

Usage: python3 headbottom.py <pubroot> [page.html ...]
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
PAGES = sys.argv[2:] or ['svc-io-sense.html', 'svc-analytical-services.html',
                         'svc-program-management.html', 'svc-facility-management.html']

HEAD = ':has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2))'
CL = ':has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2))'
CSS = ('<style id="headBottomCss">'
       f'.cx_hrow{HEAD}>.cx_hrowP,.cl_head{CL}>.cl_hR{{align-self:end!important}}'
       f'.cx_hrow{HEAD}>.cx_hrowP>p:last-child,.cl_head{CL}>.cl_hR>p:last-child{{margin-bottom:0!important}}'
       '</style>')

for page in PAGES:
    P = f'{ROOT}/{page}'
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<style id="headBottomCss">.*?</style>', '', s, flags=re.S)
    k = s.rindex('</body>')
    s = s[:k] + CSS + s[k:]
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', P)
