"""Converts out/*.html (from build.py) to the review artifact's relative-link form: out/artifact/*.html."""
import re, urllib.parse, pathlib
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / 'out' / 'artifact'; OUT.mkdir(parents=True, exist_ok=True)
def conv(h):
    h = h.replace('/innovation-venture-platforms/img/', 'ivp/img/').replace('/innovation-venture-platforms/brand/', 'ivp/brand/')
    h = re.sub(r'/full-site/(brand|img|logos)/', r'\1/', h)
    h = re.sub(r'(["\'(])/photos/([^"\')\s]+)', lambda m: m.group(1) + 'photos/' + urllib.parse.unquote(m.group(2)).replace(' ', '_'), h)
    h = re.sub(r'(["\'(])/V1/hq/([^"\')\s]+)', lambda m: m.group(1) + 'v1/hq/' + urllib.parse.unquote(m.group(2)).replace(' ', '_'), h)
    h = h.replace('/new-homepage-v2/img/', 'nh2/img/')
    h = re.sub(r'/full-site/([a-z0-9-]+)(?=["#?\'])', r'\1.html', h)
    h = re.sub(r'(["\'])/full-site(?=["\'#])', r'\1index.html', h)
    return h
FINAL = ['precision-breeding', 'centres-of-excellence', 'technology-services']  # V2 published as the page itself (no V1)
for f in [*(HERE / 'out').glob('*-v2.html'), *[HERE / 'out' / f'{p}.html' for p in FINAL]]:
    (OUT / f.name).write_text(conv(f.read_text()), encoding='utf-8'); print('artifact', f.name)
