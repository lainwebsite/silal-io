"""'Our services' / 'Platform features' tab table (#sv-capabilities .ct): list and content joined into one block with a
hairline divider, no gap (owner 2026-12-18 on Analytical Services: "sambungkan saja tapi kasih lining untuk pembatasnya";
2026-12-21 the same on iO Sense: "tiru persis seperti Analytical Services ... tanpa ada gap"). The block's height follows
the active tab (inactive panels are taken out of the flow). Desktop only; mobile stacks as before. Idempotent.

Usage: python3 ctlink.py <pubroot> [page.html ...]   (default page: svc-analytical-services.html)
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
PAGES = sys.argv[2:] or ['svc-analytical-services.html']

CSS = '''<style id="ctLinkCss">
@media (min-width:901px){
#sv-capabilities .ct{column-gap:0!important;background:#fff}
#sv-capabilities .ct_stage{border-top:0!important;border-left:1px solid var(--line,rgba(89,84,83,.18))}
#sv-capabilities .ct_list{border-right:0}
#sv-capabilities .ct_panels{position:relative}
#sv-capabilities .ct_pan:not([data-on]){position:absolute;left:0;right:0;top:0}
}
</style>'''

for page in PAGES:
    P = f'{ROOT}/{page}'
    s = open(P, encoding='utf-8').read()
    assert 'data-ct' in s and 'id="sv-capabilities"' in s, page
    s = re.sub(r'<style id="ctLinkCss">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="ctLinkJs">.*?</script>', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', P)
