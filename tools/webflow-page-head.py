"""Page head code for the iO Academy page and the course detail template: SEO tags from dist + the global-only CSS (states, hover, pseudo-elements, keyframes).
Run after build.py and split-css.py. Output: build/webflow/page-head-io-academy.html, page-head-course.html
The <style> moves into the site head at the next full site-code save (then delete it from the page head)."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

PAGES = {
    # name: (page in dist, title, which global rules, rules already in the Style panel)
    'io-academy': ('io-academy', 'iO Academy', re.compile(r'academy|course|track-nav|filter-'), ('academy-slide__link::after', 'academy-library__cohort::after', 'training', '--outline')),
    # CMS template: the slug comes from the item; reveal states live here until the next site-code save
    'course': ('courses/controlled-environment-agriculture-hightech-greenhouse', 'Course detail', re.compile(r'training|faq-|trainer-card|course-card|course-meta(?!--light)|word-mask|"words|"rise|data-track'), ('training-related__all::after',)),
    'news': ('news', 'News list', re.compile(r'news-(chip|card|meta|list)|news__|filter-|go-link'), ()),
    'release': ('news/foodtech-challenge-winners', 'News release', re.compile(r'news-(article|facts|share|boiler|tile|related|more)|training-pager|go-link|word-mask|"words|"rise'), ()),
}
SLUG = '{{wf {&quot;path&quot;:&quot;slug&quot;,&quot;type&quot;:&quot;PlainText&quot;\\} }}'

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


for name, (path, label, key, native) in PAGES.items():
    head = (ROOT / 'dist' / path / 'index.html').read_text().split('</head>')[0]
    keep = [l for l in head.split('\n') if re.match(r'<link rel="(canonical|alternate)"|<meta name="(robots|theme-color)"|<meta property="og:(site_name|locale|url|image:)|<script type="application/ld\+json"', l)]
    keep = [l for l in keep if 'property="og:image"' not in l]
    if name == 'course':
        keep = [l.replace('/courses/' + path.split('/')[1], '/courses/' + SLUG) for l in keep if 'ld+json' not in l]
    if name == 'release':
        keep = [l.replace('/news/' + path.split('/')[1], '/news/' + SLUG) for l in keep if 'ld+json' not in l]
    out = []
    for b in blocks:
        if not key.search(b) or any(n in b for n in native): continue
        if b.startswith('@media'):
            cond, body = b.split('{', 1)
            out += [cond.strip() + ' { ' + r.strip() + ' }' for r in re.findall(r'[^{}]+\{[^{}]*\}', body.rsplit('}', 1)[0]) if key.search(r)]
        else: out.append(b if b.startswith('@') else rule(b))
    html = ('<!-- iO page SEO: canonical, hreflang, robots, OG extras, JSON-LD. Origin placeholder https://io-silal.ae (pending client). -->\n' + '\n'.join(keep)
            + '\n<!-- %s global CSS (states, hover, pseudo-elements): move to the site head at the next full site-code save. -->\n<style>\n' % label + '\n'.join(out) + '\n</style>\n')
    p = ROOT / ('build/webflow/page-head-%s.html' % name); p.write_text(html); print(p.name, len(html), 'chars,', len(out), 'rules')
