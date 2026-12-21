"""Change the public site origin in one step.

    python3 tools/set-origin.py https://www.example.ae

1. Writes the new origin into src/js/config.js (the one config value).
2. Updates the footer domain label (src/partials/footer.html, data-cms="global.org.domain_label").
3. Runs tools/build.py: canonical, hreflang, OG/Twitter, JSON-LD, robots.txt, sitemap.xml, llms.txt
   in dist/ and seo/ all come from that value.
4. Runs tools/webflow-site-code.py --offline so build/webflow/ matches (re-read Webflow before saving it).
"""
import os
import re
import subprocess
import sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    origin = sys.argv[1].rstrip('/')
    u = urlparse(origin)
    if u.scheme != 'https' or not u.netloc or u.path or u.query:
        sys.exit('origin must look like https://host (no path): %r' % origin)

    cfg = os.path.join(ROOT, 'src', 'js', 'config.js')
    text = open(cfg, encoding='utf-8').read()
    new, n = re.subn(r"(origin:\s*')[^']*(')", lambda m: m.group(1) + origin + m.group(2), text, count=1)
    if n != 1:
        sys.exit('origin value not found in src/js/config.js')
    open(cfg, 'w', encoding='utf-8').write(new)

    foot = os.path.join(ROOT, 'src', 'partials', 'footer.html')
    text = open(foot, encoding='utf-8').read()
    new, n = re.subn(r'(data-cms="global\.org\.domain_label">)[^<]*(<)', lambda m: m.group(1) + u.netloc + m.group(2), text, count=1)
    if n != 1:
        sys.exit('domain label not found in src/partials/footer.html')
    open(foot, 'w', encoding='utf-8').write(new)

    py = sys.executable
    subprocess.run([py, os.path.join(ROOT, 'tools', 'build.py')], check=True)
    subprocess.run([py, os.path.join(ROOT, 'tools', 'webflow-site-code.py'), '--offline'], check=True)
    print('origin set to', origin)


if __name__ == '__main__':
    main()
