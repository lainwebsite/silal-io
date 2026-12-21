"""Analytical Services "Why test" (#sv-challenge) back to the iO Sense template (owner, 21 Dec 2026):
Analytical Services is a child of the iO Sense (Service Detail) template, so its second section uses the same
markup as iO Sense "The challenge beneath the surface": numbered rows (IO Blue top rule, number, title, one line)
in 3 columns + a grey "The result" band with pills. Replaces the v305-v313 photo cards (wt_grid) and removes
their CSS (#whyTestCss). Descriptions and result pills are new copy (the client brief has cause names only),
pending review. Idempotent.

Usage: python3 whytest_tpl.py <pubroot>   (folder holding svc-analytical-services.html)
"""
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
P = ROOT.rstrip('/') + '/svc-analytical-services.html'

CAUSES = [
    ('Nutrient deficiency', 'Yellowing or weak growth can point to nutrients missing from the soil or plant tissue.'),
    ('Salinity', 'Salt build-up in soil or water limits uptake and can look like a nutrient problem.'),
    ('Water stress', 'Too little or too much water causes wilting and leaf damage that mimic other causes.'),
    ('Physiological disorder', 'Heat, light or growing conditions can damage crops without any pest or disease.'),
    ('Fungal, bacterial or viral infection', 'Pathogens cause spots, wilting or rot that need the right diagnosis before treatment.'),
    ('Nematode pressure', 'Root-feeding nematodes weaken plants below ground, often unseen until yields fall.'),
]
RESULT = ['Misdiagnosed symptoms', 'Wasted treatments', 'Avoidable crop losses']

s = open(P, encoding='utf-8').read()
i = s.index('id="sv-challenge"')
j = s.index('</section>', i)
sec = s[i:j]

cols = '<ol class="fw_cols" style="--c:3">' + ''.join(
    f'<li class="fw_c"><span class="fw_n">{k:02d}</span><h3>{t}</h3><p>{d}</p></li>'
    for k, (t, d) in enumerate(CAUSES, 1)) + '</ol>'
band = ('<div class="fw_band"><span class="fw_lab">The result</span><ul class="fw_pills">'
        + ''.join(f'<li>{r}</li>' for r in RESULT) + '</ul></div>')

# body = everything after the section head (cl_head) up to the closing of the rt_var block
h = sec.index('<div class="cl_head">')
he = sec.index('<ol', h)  # the body starts with the first list after the head
tail = '</div></div></div>'  # rt_var, cx_in, s_wrap
assert sec.endswith(tail), sec[-80:]
new = sec[:he] + cols + band + tail
s = s[:i] + new + s[j:]

# drop the photo-card CSS of v305-v313
s = re.sub(r'<style id="whyTestCss">.*?</style>', '', s, flags=re.S)
# and the older AS-only override that turned the template rows into grey tiles and changed the head grid
s = re.sub(r'<style id="svcFixAn">.*?</style>', '', s, flags=re.S)

# one line per item only (owner 21 Dec: no double lining): keep the IO Blue top rule, drop the grey rule under the text
s = re.sub(r'<style id="asWhyLine">.*?</style>', '', s, flags=re.S)
LINE = ('<style id="asWhyLine">#sv-challenge .fw_c p{border-bottom:0!important;padding-bottom:0!important}'
        '#sv-challenge .fw_cols{row-gap:clamp(40px,4.4vw,56px)}</style>')
s = s.replace('</head>', LINE + '</head>', 1)
open(P, 'w', encoding='utf-8').write(s)
print('ok', P)
