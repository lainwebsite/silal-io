"""Program Management "Use cases" (#sv-cases): a photo on top of every case card, the same `sv_caseImg` block (16:9)
as the Facility Management "Events" cards (owner 2026-12-21: "pastikan ada imagenya, lihat dari page facility management
section events"). Photos are repo photos, not used elsewhere on the page, no baked-in text. Idempotent.

Usage: python3 caseimg.py <pubroot>
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
P = ROOT + '/svc-program-management.html'

IMGS = {
    'Sector innovation programme': ('img/svc/an_people.webp', 'Scientists evaluating samples in the laboratory'),
    'Farmer-led innovation challenge': ('img/svc/pm_rows.webp', 'Crop rows on a farm field'),
    'Multi-stakeholder agricultural challenge': ('ivp/img/hd/rd_lt_i_trial.webp', 'Crop trial in an Innovation Oasis greenhouse'),
    'Regional startup scouting challenge': ('ivp/img/fif_audience.webp', 'Audience at an innovation pitch day'),
}

s = open(P, encoding='utf-8').read()
i = s.index('id="sv-cases"')
j = s.index('</section>', i)
sec = s[i:j]
sec = re.sub(r'<div class="sv_caseImg">.*?</div>', '', sec, flags=re.S)  # idempotent


def add(m):
    art = m.group(0)
    title = re.search(r'<h3>(.*?)</h3>', art).group(1)
    src, alt = IMGS[title]
    return art.replace('<article class="sv_case">',
                       f'<article class="sv_case"><div class="sv_caseImg"><img src="{src}" alt="{alt}" loading="lazy"></div>', 1)


sec, n = re.subn(r'<article class="sv_case">.*?</article>', add, sec, flags=re.S)
assert n == len(IMGS), n
s = s[:i] + sec + s[j:]
open(P, 'w', encoding='utf-8').write(s)
print('ok', P, 'cards', n)
