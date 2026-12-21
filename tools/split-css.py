#!/usr/bin/env python3
"""Split src/css/site.css into what Webflow can hold as class styles and what must stay global CSS.

    python3 tools/split-css.py            -> dist/css/webflow-classes.css, dist/css/global.css, docs/css-split.md

webflow-classes.css  rules Webflow can store as class styles (fed to data_whtml_builder):
                     one class or a combo chain, optional :hover/:focus/:active, no media or the
                     Webflow breakpoints 991/767/479. Every selector is rewritten to the class chain the
                     element really has in the markup (Webflow stores a modifier as a combo:
                     `.button--primary` becomes `.button.button--primary`).
global.css           everything else, in source order: base/tag rules, descendant and pseudo-element
                     selectors, JS states (is-*), runtime-only classes, (hover: hover) gates, other
                     breakpoints. Class compounds are lifted to the same chains so the cascade between
                     the two files stays as it was in site.css. Goes in the site head code.

The split is proved by tools/check-split.mjs (computed styles, site.css vs the two files).
"""
import os, re, sys, glob, html.parser, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_CSS = os.path.join(ROOT, 'src', 'css', 'site.css')
DIST = os.path.join(ROOT, 'dist')
WF_MEDIA = {'991': '@media screen and (max-width: 991px)', '767': '@media screen and (max-width: 767px)', '479': '@media screen and (max-width: 479px)'}
WF_PSEUDO = (':hover', ':focus', ':active')
# Probed on the Webflow site 2026-12-18 (zz-probe-* styles): a class style drops `-webkit-backdrop-filter` and custom
# properties (`--x`), drops `border: 0`, and saves `50% 0` as `50%0`. Rules with dropped properties stay global;
# the two value forms are rewritten to equivalents Webflow keeps (see normalize()).
NOT_IN_WEBFLOW = {'-webkit-backdrop-filter'}


def normalize(body):
    out = []
    for d in [d.strip() for d in body.split(';') if d.strip()]:
        k, v = [x.strip() for x in d.split(':', 1)]
        if k == 'border' and v in ('0', 'none'):
            out += ['border-width: 0', 'border-style: none']; continue
        if k in ('transform-origin', 'object-position', 'background-position'):
            v = re.sub(r'(?<![\w.%-])0(?![\w.%])', '0%', v)
        out.append(k + ': ' + v)
    return '; '.join(out)


# ---------- parse ----------
def strip_comments(s):
    return re.sub(r'/\*.*?\*/', '', s, flags=re.S)


def parse(css):
    """-> list of (media or None, selector, body); other at-rules kept whole as (at, None, text)."""
    css = strip_comments(css)
    out, i, n = [], 0, len(css)

    def block(j):  # j at '{' -> index after matching '}'
        d = 0
        for k in range(j, n):
            if css[k] == '{': d += 1
            elif css[k] == '}':
                d -= 1
                if d == 0: return k + 1
        raise ValueError('unbalanced')

    while i < n:
        j = css.find('{', i)
        if j < 0: break
        head = css[i:j].strip()
        end = block(j)
        inner = css[j + 1:end - 1]
        if head.startswith('@media'):
            for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', inner):
                out.append((re.sub(r'\s+', ' ', head), sel.strip(), body.strip()))
        elif head.startswith('@'):
            out.append((head, None, css[i:end].strip()))
        else:
            out.append((None, head, inner.strip()))
        i = end
    return out


def media_key(m):
    if m is None: return 'main'
    mm = re.fullmatch(r'@media (?:screen and )?\(max-width: (991|767|479)px\)', m)
    return mm.group(1) if mm else None


# ---------- markup ----------
class Classes(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.lists = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == 'class' and v and v.strip(): self.lists.append(tuple(v.split()))


def markup_lists():
    p = Classes()
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        p.feed(open(f, encoding='utf-8').read())
    return sorted(set(p.lists))


LISTS = markup_lists()
PSEUDO_RE = re.compile(r'(:hover|:focus|:active)$')
SIMPLE = re.compile(r'(?:\.[a-z][a-z0-9_-]*)+')


def chains_for(classes):
    """class lists that contain every class -> the Webflow chain (prefix up to the last of them)."""
    out = set()
    for L in LISTS:
        if all(c in L for c in classes):
            out.add(L[:max(L.index(c) for c in classes) + 1])
    return out


def webflow_selector(sel):
    """-> list of chain selectors, or None when the selector cannot be a Webflow class style."""
    m = PSEUDO_RE.search(sel)
    pseudo = m.group(1) if m else ''
    base = sel[:-len(pseudo)] if pseudo else sel
    if not SIMPLE.fullmatch(base): return None
    classes = base[1:].split('.')
    if any(c.startswith('is-') for c in classes): return None
    ch = chains_for(classes)
    if not ch: return None
    return ['.' + '.'.join(c) + pseudo for c in sorted(ch)]


def lift(sel):
    """global selector -> same selector with each class compound lifted to its markup chain(s)."""
    def one(compound):
        # only lift the classes before the first pseudo: classes inside :has()/:not()/:is()
        # belong to other elements (body:has(.hero) must not become body.hero:has())
        colon = compound.find(':')
        if colon == 0:
            return [compound]
        if colon > 0:
            return [h + compound[colon:] for h in one(compound[:colon])]
        cls = re.findall(r'\.([a-zA-Z][\w-]*)', compound)
        static = [c for c in cls if not c.startswith('is-')]
        if not static: return [compound]
        ch = chains_for(static)
        if not ch: return [compound]
        rest = re.sub(r'\.(' + '|'.join(map(re.escape, static)) + r')(?![\w-])', '', compound)
        tag = re.match(r'^[a-z][a-z0-9]*', rest)
        tag = tag.group(0) if tag else ''
        rest = rest[len(tag):]
        return [tag + '.' + '.'.join(c) + rest for c in sorted(ch)]
    out = []
    for part in [p.strip() for p in sel.split(',')]:
        toks = re.split(r'(\s*[>+~]\s*|\s+)', part)
        variants = ['']
        for t in toks:
            if not t: continue
            if re.fullmatch(r'\s*[>+~]\s*|\s+', t):
                variants = [v + t for v in variants]
            else:
                variants = [v + x for v in variants for x in one(t)]
        out += variants
    return out


def props(body):
    return [d.split(':', 1)[0].strip() for d in body.split(';') if ':' in d]


# ---------- split ----------
MK_ORDER = {'main': 0, '991': 1, '767': 2, '479': 3}


def longhands(ps):
    """shorthand -> the longhands it sets, so overlap checks see `margin` vs `margin-top`."""
    out = set()
    for q in ps:
        out.add(q)
        for side in ('top', 'right', 'bottom', 'left'):
            if q in ('margin', 'padding', 'inset'): out.add((q + '-' if q != 'inset' else '') + side)
            if q == 'border': out.update({'border-' + side, 'border-color', 'border-width', 'border-style'})
        if q in ('margin-block', 'padding-block'): out.update({q.split('-')[0] + '-top', q.split('-')[0] + '-bottom'})
        if q == 'flex': out.update({'flex-grow', 'flex-shrink', 'flex-basis'})
        if q == 'gap': out.update({'row-gap', 'column-gap'})
        if q == 'background': out.update({'background-color', 'background-image'})
    return out


def main():
    rules = parse(open(SRC_CSS, encoding='utf-8').read())
    items, reasons, tokens = [], collections.Counter(), []
    for idx, (media, sel, body) in enumerate(rules):
        it = {'idx': idx, 'media': media, 'sel': sel, 'body': body, 'wf': None}
        items.append(it)
        if sel is None:
            reasons['at-rule'] += 1; continue
        if sel == ':root':  # Webflow Variables; tokens.css stands in for them in tools/check-split
            reasons['tokens -> Variables'] += 1; tokens.append((media, body)); it['skip'] = True; continue
        mk = media_key(media)
        parts = [p.strip() for p in sel.split(',')]
        mapped = [webflow_selector(p) for p in parts] if mk else [None]
        denied = {q for q in props(body) if q in NOT_IN_WEBFLOW or q.startswith('--')}
        it['props'] = longhands(props(body))
        if mk and all(mapped) and not denied:
            it['wf'] = [c for chs in mapped for c in chs]; it['mk'] = mk; it['body'] = normalize(body)
        else:
            reasons['media (not a Webflow breakpoint)' if not mk else ('property ' + ','.join(sorted(denied)) if denied else 'selector')] += 1
            it['lifted'] = list(dict.fromkeys(x for p in parts for x in lift(p)))

    # keep the cascade: Webflow class styles load first (main, 991, 767, 479), global.css after.
    # A Webflow rule that beat an earlier rule on the same element in site.css could lose after the split:
    #  - an earlier global rule with the same simple selector (equal specificity, now loaded later), or
    #  - an earlier Webflow rule in a later-emitted breakpoint block.
    # Such a rule moves to global.css with everything it depends on, in source order. Repeat until stable.
    moved = 0
    while True:
        changed = False
        for w in items:
            if not w.get('wf'): continue
            wsel = set(w['wf'])
            for g in items:
                if g['idx'] >= w['idx'] or g['sel'] is None or g.get('skip'): continue
                if not (w['props'] & g.get('props', set())): continue
                if g.get('wf'):
                    clash = (wsel & set(g['wf'])) and MK_ORDER[g['mk']] > MK_ORDER[w['mk']]
                else:
                    clash = wsel & set(g['lifted'])
                if clash:
                    w['lifted'] = list(dict.fromkeys(x for p in w['sel'].split(',') for x in lift(p.strip())))
                    w['wf'] = None; changed = True; moved += 1; reasons['moved to keep cascade order'] += 1
                    break
        if not changed: break

    wf = collections.OrderedDict()   # (mediakey, selector) -> body
    glob_out = []
    for it in items:
        if it.get('skip'): continue
        if it['sel'] is None: glob_out.append(it['body']); continue
        if it.get('wf'):
            for c in it['wf']:
                key = (it['mk'], c)
                wf[key] = (wf[key] + '; ' if key in wf else '') + it['body'].rstrip(';')
            continue
        text = ', '.join(it['lifted']) + ' { ' + it['body'].rstrip(';') + '; }'
        glob_out.append(it['media'] + ' { ' + text + ' }' if it['media'] else text)

    os.makedirs(os.path.join(DIST, 'css'), exist_ok=True)
    w = []
    for mk in ('main', '991', '767', '479'):
        block = [f'{s} {{ {b}; }}' for (k, s), b in wf.items() if k == mk]
        if not block: continue
        w.append('\n'.join(block) if mk == 'main' else WF_MEDIA[mk] + ' {\n' + '\n'.join('  ' + x for x in block) + '\n}')
    open(os.path.join(DIST, 'css', 'webflow-classes.css'), 'w').write('\n'.join(w) + '\n')
    open(os.path.join(DIST, 'css', 'global.css'), 'w').write('\n'.join(glob_out) + '\n')
    open(os.path.join(DIST, 'css', 'tokens.css'), 'w').write('\n'.join((m + ' { :root { ' + b + ' } }') if m else (':root { ' + b + ' }') for m, b in tokens) + '\n')

    styles = sorted({s.split(':')[0] for (_, s) in wf})
    all_props = sorted({p for b in wf.values() for p in props(b)})
    rep = [f'# CSS split (generated by tools/split-css.py, do not edit)\n',
           f'- Webflow class rules: {len(wf)} (styles: {len(styles)})',
           f'- Global rules: {len(glob_out)}',
           f'- global.css size: {os.path.getsize(os.path.join(DIST, "css", "global.css"))} bytes',
           f'- webflow-classes.css size: {os.path.getsize(os.path.join(DIST, "css", "webflow-classes.css"))} bytes', '',
           '## Why rules stay global', *[f'- {k}: {v}' for k, v in reasons.most_common()], '',
           '## Properties used in Webflow class rules', ', '.join(all_props), '',
           '## Webflow styles (chains)', *[f'- `{s}`' for s in styles]]
    os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
    open(os.path.join(ROOT, 'docs', 'css-split.md'), 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep[:6]))


if __name__ == '__main__':
    main()
