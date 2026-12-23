#!/usr/bin/env python3
"""Turn the local build (src/partials, src/pages, dist/css/webflow-classes.css) into
Webflow whtml insert payloads, one chunk per top-level element.

Output: build/webflow/<page>.json, a list of chunks:
  {label, html, css, images:[{asset, alt, eager}], buttons:int, new_tab:[href], embeds:{name: html}}
plus build/webflow/embed.css (class rules only used inside HTML Embeds, for the site head).

Rules (Webflow whtml quirks, see CLAUDE.md Decisions):
- each style's CSS is sent once, in the first chunk that uses it (resending makes name-1 copies)
- <img>: whtml keeps only alt; src -> data-wf-asset (asset id), set with set_image_asset after insert
- target is dropped: hrefs recorded, set open_in_new_tab after insert
- <button> becomes a Link: counted, rebuilt as DOM buttons after insert
- <form> becomes an HTML Embed placeholder
Run: python3 tools/webflow-payload.py
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSET_MAP = {}
for line in (ROOT / 'docs/webflow-asset-map.txt').read_text().splitlines():
    p, i = line.split()
    ASSET_MAP[p] = i

# ---------- CSS ----------
def parse_css(text):
    """[(media or None, selector, body)] in file order."""
    out, i, media = [], 0, None
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    depth_media = None
    pos = 0
    while pos < len(text):
        m = re.compile(r'\s*([^{}]+)\{|\s*\}').match(text, pos)
        if not m:
            break
        if m.group(0).strip() == '}':
            media = None
            pos = m.end()
            continue
        head = m.group(1).strip()
        if head.startswith('@media'):
            media = head
            pos = m.end()
            continue
        end = text.index('}', m.end())
        out.append((media, head, text[m.end():end].strip()))
        pos = end + 1
    return out

RULES = parse_css((ROOT / 'dist/css/webflow-classes.css').read_text())

def chain_of(selector):
    """'.a.b:hover' -> ('a','b')"""
    base = re.split(r':', selector, maxsplit=1)[0]
    return tuple(c for c in base.split('.') if c)

# ---------- HTML ----------
ATTR = re.compile(r'([\w:-]+)(?:\s*=\s*"([^"]*)")?')

def attrs(tag):
    inner = re.match(r'<\w+\s*(.*?)/?>$', tag, re.S).group(1)
    return [(k, v) for k, v in ATTR.findall(inner)]

def rebuild(name, a):
    parts = [name] + [f'{k}="{v}"' if v != '' or k in ('alt', 'data-endpoint') else k for k, v in a]
    return '<' + ' '.join(parts) + '>'

def transform(html, chunk):
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    def form(m):
        name = 'newsletter'
        chunk['embeds'][name] = m.group(0)
        return f'<div class="wf-embed-slot" data-wf-embed="{name}"></div>'
    html = re.sub(r'<form\b.*?</form>', form, html, flags=re.S)
    def img(m):
        a = dict(attrs(m.group(0)))
        src = a.pop('src').lstrip('/')
        src = src[len('assets/'):] if src.startswith('assets/') else src
        if src not in ASSET_MAP:
            sys.exit(f'no asset for {src}')
        keep = [(k, v) for k, v in attrs(m.group(0)) if k in ('class', 'alt', 'data-cms', 'data-anim')]
        if 'alt' not in dict(keep):
            sys.exit(f'img without alt: {src}')
        chunk['images'].append({'asset': ASSET_MAP[src], 'src': src, 'alt': a.get('alt', ''),
                                'width': a.get('width'), 'height': a.get('height'),
                                'eager': a.get('loading') != 'lazy', 'fetchpriority': a.get('fetchpriority'),
                                'attrs': {k: v for k, v in a.items() if k.startswith('data-')}})
        return rebuild('img', keep + [('data-wf-asset', ASSET_MAP[src])])
    html = re.sub(r'<img\b[^>]*>', img, html)
    def link(m):
        a = attrs(m.group(0))
        if dict(a).get('target') == '_blank':
            chunk['new_tab'].append(dict(a).get('href'))
            a = [(k, v) for k, v in a if k != 'target']
            return rebuild('a', a)
        return m.group(0)
    html = re.sub(r'<a\b[^>]*>', link, html)
    chunk['buttons'] = len(re.findall(r'<button\b', html))
    return re.sub(r'\n\s*', '\n', html).strip()

def classes_used(html):
    chains = set()
    for cl in re.findall(r'class="([^"]*)"', html):
        names = cl.split()
        for n in range(1, len(names) + 1):
            chains.add(tuple(names[:n]))
    return chains

def top_level(html):
    """split into top-level elements (indent 0 or the children of <main>)."""
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S).strip()
    parts, depth, start = [], 0, 0
    for m in re.finditer(r'<(/?)(\w+)\b[^>]*?(/?)>', html):
        tag = m.group(2).lower()
        if tag in ('img', 'input', 'br', 'hr', 'meta', 'link', 'source', 'path', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'stop', 'use') or m.group(3):
            continue
        if m.group(1):
            depth -= 1
            if depth == 0:
                parts.append(html[start:m.end()])
                start = m.end()
        else:
            if depth == 0:
                start = m.start()
            depth += 1
    return parts

sent = set()

LENGTH_PROP = re.compile(r'^(margin|padding|inset|top|right|bottom|left|gap|row-gap|column-gap|border(-\w+)*-width|border(-\w+)*-radius|width|height|min-\w+|max-\w+)$')

def native(body):
    """Write values the way the Webflow Style panel stores them, so they land in its own fields,
    not in "Custom properties" (user rule: if Webflow can do it, no code):
    a unitless 0 on a length becomes 0px; repeat(N, 1fr / minmax(0, 1fr)) becomes N x 1fr."""
    out, parts, buf, depth, q = [], [], '', 0, ''
    for ch in body:  # split on ; outside quotes and brackets (data URIs hold ;)
        if q:
            q = '' if ch == q else q
        elif ch in '"\'':
            q = ch
        elif ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif ch == ';' and depth == 0:
            parts.append(buf); buf = ''; continue
        buf += ch
    parts.append(buf)
    for decl in [d for d in parts if d.strip()]:
        prop, _, val = decl.partition(':')
        prop, val = prop.strip(), val.strip()
        if LENGTH_PROP.match(prop):
            val = re.sub(r'(?<![\w.%-])0(?![\w.%])', '0px', val)
        if prop == 'grid-template-columns':
            val = re.sub(r'repeat\(\s*(\d+)\s*,\s*(?:minmax\(\s*0\s*,\s*1fr\s*\)|1fr)\s*\)', lambda m: ' '.join(['1fr'] * int(m.group(1))), val)
            val = re.sub(r'minmax\(\s*0\s*,\s*1fr\s*\)', '1fr', val)
        out.append(f'{prop}: {val}')
    return '; '.join(out) + ';'

def css_for(chains, panel=True):
    out, media_open = [], None
    blocks = {}
    for media, sel, body in RULES:
        ch = chain_of(sel)
        if ch in chains and (media, sel) not in sent:
            sent.add((media, sel))
            # whtml drops `border: 0` / `border-left: 0`: write width + style instead
            body = re.sub(r'\bborder(-(?:top|right|bottom|left))?\s*:\s*0\s*(;|$)',
                          lambda m: f'border{m.group(1) or ""}-width: 0; border{m.group(1) or ""}-style: none{m.group(2)}', body)
            if panel: body = native(body)  # Style panel only; embed CSS goes to the site head as written
            blocks.setdefault(media, []).append(f'{sel} {{ {body} }}')
    for media, rules in blocks.items():
        if media is None:
            out += rules
        else:
            out.append(media + ' {\n' + '\n'.join(rules) + '\n}')
    return '\n'.join(out)

def make_chunk(label, html):
    chunk = {'label': label, 'images': [], 'new_tab': [], 'embeds': {}}
    chunk['html'] = transform(html, chunk)
    chunk['css'] = css_for(classes_used(chunk['html']))
    return chunk

def page_chunks(name, body):
    chunks = []
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S).strip()
    m = re.match(r'(<main\b[^>]*>)(.*)</main>\s*$', body, re.S)
    chunks.append(make_chunk(f'{name}:main', m.group(1) + '</main>'))
    for part in top_level(m.group(2)):
        label = re.search(r'class="([^"]*)"', part).group(1).split()[-1]
        chunks.append(make_chunk(f'{name}:{label}', part))
    return chunks

out_dir = ROOT / 'build/webflow'
out_dir.mkdir(parents=True, exist_ok=True)
shared = []
for part in top_level((ROOT / 'src/partials/header.html').read_text()):
    label = re.search(r'class="([^"]*)"', part).group(1).split()[0]
    shared.append(make_chunk(f'header:{label}', part))
shared.append(make_chunk('footer', (ROOT / 'src/partials/footer.html').read_text()))
home = page_chunks('home', (ROOT / 'src/pages/home.body.html').read_text())
about = page_chunks('about', (ROOT / 'src/pages/about.body.html').read_text())
nf = ROOT / 'src/pages/404.body.html'
notfound = page_chunks('404', nf.read_text()) if nf.exists() else []
# pages built later: their chunks only carry styles the pages above did not already send
eco_body = ROOT / 'src/pages/ecosystem.body.html'
ecosystem = page_chunks('ecosystem', eco_body.read_text()) if eco_body.exists() else []

# Team (page /team with Collection Lists) and the Team Members collection template, from src/data/team.json
sys.path.insert(0, str(ROOT / 'tools'))
import team_render  # noqa: E402
TEAM = team_render.load(str(ROOT / 'src'))
team = page_chunks('team', team_render.webflow_team_body(TEAM))
_lead = next(x for x in TEAM['members'] if x['vertical_lead'])
team.append(make_chunk('team:card', team_render.card(_lead)))  # one card: goes into each Collection Item
member = page_chunks('member', team_render.webflow_member_template(TEAM))
_more = re.search(r'<li class="member-card">.*?</li>', team_render.member_body(TEAM, _lead), re.S).group(0)
member.append(make_chunk('member:card', _more))

# iO Academy (page /io-academy, Collection Lists of Courses and Course Tracks), from src/data/courses.json
import academy_render  # noqa: E402
ACA = academy_render.load(str(ROOT / 'src'))
academy = page_chunks('io-academy', academy_render.webflow_body(ACA))
for _n, _h in academy_render.webflow_items(ACA).items():
    academy.append(make_chunk('io-academy:item-' + _n, _h))

# Course detail (CMS template /courses/<slug>); the form tags are written as divs here and rebuilt as DOM elements
import training_render  # noqa: E402
training = page_chunks('training', training_render.webflow_body(ACA))
for _n, _h in training_render.webflow_items(ACA).items():
    training.append(make_chunk('training:item-' + _n, _h))

# News (page /news + template /news/<slug>), from src/data/news.json; form controls are rebuilt as DOM elements
import news_render  # noqa: E402
NEWS = news_render.load(ROOT / 'src')
news = page_chunks('news', news_render.webflow_list(NEWS))
release = page_chunks('release', news_render.webflow_detail(NEWS))
for _n, _h in news_render.webflow_items(NEWS).items():
    release.append(make_chunk('release:item-' + _n, _h))

# class rules only used inside embeds -> global css
embed_html = ''.join(e for c in shared + home + about + notfound + ecosystem + team + member + academy + training for e in c['embeds'].values())
embed_css = css_for(classes_used(embed_html), panel=False)
(out_dir / 'embed.css').write_text(embed_css + '\n')

for name, chunks in (('shared', shared), ('home', home), ('about', about), ('404', notfound), ('ecosystem', ecosystem), ('team', team), ('member', member), ('io-academy', academy), ('training', training), ('news', news), ('release', release)):
    (out_dir / f'{name}.json').write_text(json.dumps(chunks, indent=1, ensure_ascii=False))
    for c in chunks:
        print(f"{c['label']:28} html {len(c['html']):6}  css {len(c['css']):6}  img {len(c['images']):2}  btn {c['buttons']}  newtab {len(c['new_tab'])}  embeds {list(c['embeds'])}")

unused = [(m, s) for m, s, b in RULES if (m, s) not in sent]
print('embed.css', len(embed_css), 'rules not sent:', len(unused))
for u in unused[:40]:
    print('  unused', u)
