"""Page head code for the iO Academy page: SEO tags from dist + the global-only CSS (states, hover, pseudo-elements, keyframes).
Run after build.py and split-css.py. Output: build/webflow/page-head-io-academy.html
The <style> moves into the site head at the next full site-code save (then delete it from the page head)."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
KEY = re.compile(r'academy|course|track-nav|filter-')
NATIVE = ('academy-slide__link::after', 'academy-library__cohort::after')  # already in the Style panel (::after state)

head = (ROOT / 'dist/io-academy/index.html').read_text().split('</head>')[0]
keep = [l for l in head.split('\n') if re.match(r'<link rel="(canonical|alternate)"|<meta name="(robots|theme-color)"|<meta property="og:(site_name|locale|url|image:)|<script type="application/ld\+json"', l)]
keep = [l for l in keep if 'property="og:image"' not in l]

css = re.sub(r'/\*.*?\*/', '', (ROOT / 'dist/css/global.css').read_text(), flags=re.S)
blocks, buf, depth = [], '', 0
for ch in css:
    buf += ch
    if ch == '{': depth += 1
    elif ch == '}':
        depth -= 1
        if not depth: blocks.append(buf.strip()); buf = ''

def rule(r):
    sel, body = r.split('{', 1)
    parts = [s.strip() for s in re.split(r',(?![^(]*\))', sel)]
    if any('academy-hero' in p and 'site-header' in p for p in parts): parts = [p for p in parts if 'academy-hero' in p]
    return ', '.join(parts) + ' {' + body

out = []
for b in blocks:
    if not KEY.search(b) or any(n in b for n in NATIVE): continue
    if b.startswith('@media'):
        cond, body = b.split('{', 1)
        out += [cond.strip() + ' { ' + r.strip() + ' }' for r in re.findall(r'[^{}]+\{[^{}]*\}', body.rsplit('}', 1)[0]) if KEY.search(r)]
    else: out.append(b if b.startswith('@') else rule(b))
html = ('<!-- iO page SEO: canonical, hreflang, robots, OG extras, JSON-LD. Origin placeholder https://io-silal.ae (pending client). -->\n' + '\n'.join(keep)
        + '\n<!-- iO Academy global CSS (states, hover, pseudo-elements): move to the site head at the next full site-code save. -->\n<style>\n' + '\n'.join(out) + '\n</style>\n')
p = ROOT / 'build/webflow/page-head-io-academy.html'; p.write_text(html); print(p.name, len(html), 'chars,', len(out), 'rules')
