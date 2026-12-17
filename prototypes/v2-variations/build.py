"""Builds the V2 design variations from the live V1 pages (idempotent).

REVIEW ONLY: writes to prototypes/v2-variations/out/, never to public/ (the owner reviews in the
artifact first; nothing goes to main/Vercel until the owner says so).

public/full-site/<page>.html (V1)  ->  out/<page>-v2.html  (+ out/<page>.html = V1 with the pill)
- shell (head, header, menus, footer, shared scripts) is copied from V1 unchanged
- <main> is replaced with prototypes/v2-variations/<key>_main.html
- v2.css + v2.js are added once, plus the bottom-right "Version" pill
- the same pill is added to V1 (nothing else in V1 changes)
"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
FS = ROOT / 'public' / 'full-site'
OUT = HERE / 'out'
OUT.mkdir(exist_ok=True)
ARROW = ('<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" '
         'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHK = ('<span role="cell" class="v2_chk"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="10.5" stroke="#1a6f96" stroke-width="1.3"/>'
       '<path d="M7.5 12.3l3 3 6-6.3" stroke="#1a6f96" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="v2_sr">Yes</span></span>')
PAGES = [('pb', 'precision-breeding'), ('coe', 'centres-of-excellence'), ('ts', 'technology-services')]
# Owner picked V2 as the only version (2026-12-16): out/<page>.html = V2, no pill, no "(V2)" in the title, no -v2 file.
FINAL = {'pb', 'coe', 'ts'}

def fab(page, cur):
    a = lambda href, label, on: f'<a href="/full-site/{href}"{" aria-current=\"true\"" if on else ""}>{label}</a>'
    return (f'<nav class="cs_vfab" id="v2fab" aria-label="Page version"><span>Version</span>'
            f'{a(page, "V1", cur == 1)}{a(page + "-v2", "V2", cur == 2)}</nav>')

FABCSS = (HERE / 'pill.css').read_text().strip()

def strip(html):
    html = re.sub(r'<nav class="cs_vfab" id="v2fab".*?</nav>', '', html, flags=re.S)
    html = re.sub(r'<style id="v2fabCss">.*?</style>', '', html, flags=re.S)
    return html

for key, page in [p for p in PAGES if (HERE / f'{p[0]}_main.html').exists()]:
    v1p = FS / f'{page}.html'
    v1 = strip(v1p.read_text(encoding='utf-8'))
    final = key in FINAL
    tag = '' if final else ' (V2)'
    # V1: add only the pill
    if not final:
      v1new = v1.replace('</body>', f'<style id="v2fabCss">{FABCSS}</style>{fab(page, 1)}</body>', 1)
      (OUT / f'{page}.html').write_text(v1new, encoding='utf-8')
    # V2
    main = (HERE / f'{key}_main.html').read_text(encoding='utf-8').replace('{ARROW}', ARROW).replace('{CHK}', CHK)
    view = re.search(r'<main>.*?data-view="([^"]+)"', v1, re.S).group(1)
    title = re.search(r'<title>([^<]*?) · Innovation Oasis', v1).group(1).replace('&amp;', '&')
    main = main.replace('<div class="c_page v2p">', f'<div class="c_page v2p" data-v2title="{title}{tag} · Innovation Oasis"><div data-view="{view}">', 1)
    main = main.rstrip()[:-len('</div>')] + '</div></div>'
    v2 = re.sub(r'<main>.*</main>', lambda m: f'<main>{main}</main>', v1, count=1, flags=re.S)
    v2 = v2.replace('</body>', f'<style id="v2css">{(HERE / "v2.css").read_text()}{"" if final else FABCSS}</style><script id="v2js">{(HERE / "v2.js").read_text()}</script>{"" if final else fab(page, 2)}</body>', 1)
    if final:
        (OUT / f'{page}-v2.html').unlink(missing_ok=True)
        (OUT / f'{page}.html').write_text(v2, encoding='utf-8')
        print('built', page + '.html (V2 is the only version)')
        continue
    v2 = re.sub(r'(<title>[^<]*?)( · Innovation Oasis)', r'\1 (V2)\2', v2, count=1)
    (OUT / f'{page}-v2.html').write_text(v2, encoding='utf-8')
    print('built', page + '-v2.html')
