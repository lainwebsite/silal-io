"""Artifact pages -> public/full-site (all pages). Usage: python3 deploy_all.py <artifact_dir> <out_dir>
- strip_review.strip() (pbv / v2 switchers)
- removes every review pill (class *fab*) whose class is not already on the live page (live keeps its own pills)
- removes the review grid overlay script (gridOverlayJs, review only; the gridSysCss layer stays)
- from_artifact.rev() link conversion
- ecosystem / ivp-case-al-miyah / ivp-case-study-cms: keep the live page, only add the navHide block (HANDOFF §5.5)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from strip_review import strip, span
from from_artifact import rev
SRC, OUT = sys.argv[1:3]
LIVE = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'full-site')
KEEP_LIVE = {'ecosystem.html', 'ivp-case-al-miyah.html', 'ivp-case-study-cms.html'}
FAB = re.compile(r'<(\w+)[^>]*class="([^"]*\bfab\b[^"]*|[^"]*_fab[^"]*|[^"]*_vfab[^"]*)"')


def fabs(s):
    return {m.group(2) for m in FAB.finditer(s, s.find('<body'))}


for f in sorted(os.listdir(SRC)):
    if not f.endswith('.html') or f == 'index.html' and not os.path.exists(os.path.join(LIVE, f)):
        continue
    a = open(os.path.join(SRC, f), encoding='utf-8').read()
    lp = os.path.join(LIVE, f)
    live = open(lp, encoding='utf-8').read() if os.path.exists(lp) else ''
    if f in KEEP_LIVE:
        m = re.search(r'<style id="navHideCss">.*?</script>', a, re.S)
        out = live
        if m and 'navHideCss' not in live:
            k = out.rfind('</body>'); out = out[:k] + m.group(0) + out[k:]
        open(os.path.join(OUT, f), 'w', encoding='utf-8').write(out); print(f, 'live kept')
        continue
    s, o = strip(a)
    s = re.sub(r'<script id="gridOverlayJs"[^>]*></script>', '', s)
    keep = fabs(live)
    gone = []
    while True:
        m = next((m for m in FAB.finditer(s, s.find('<body')) if m.group(2) not in keep), None)
        if not m:
            break
        gone.append(m.group(2)); s = s[:m.start()] + s[span(s, m.start()):]
    open(os.path.join(OUT, f), 'w', encoding='utf-8').write(rev(s))
    print(f, {k: v for k, v in o.items() if v}, 'removed', gone)
