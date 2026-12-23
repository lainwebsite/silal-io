"""Build the static site from src/ into dist/ (local preview and the reference for the Strapi front end).

    python3 tools/build.py [--asset-base=/]      # default: local assets (/)

Reads the one origin value from src/js/config.js, and writes:
  dist/index.html, dist/about/index.html, dist/404.html
  dist/robots.txt, dist/sitemap.xml, dist/llms.txt, dist/site.webmanifest
  dist/css/site.css, dist/js/config.js, dist/js/motion.js, dist/assets/** (copied from public/assets)
The SEO files are also copied to seo/ for upload to the host.
"""
import html
import json
import os
import re
import shutil
import sys
from datetime import date

# Hero art direction: portrait screens (aspect <= 9/16) get a centre crop of hero-1 (840x1200, same pixels as the
# visible part of the full image there), so phones download ~113 KB instead of ~181 KB. Same value in home.body.html.
PORTRAIT = '(max-aspect-ratio: 9/16)'

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
DIST = os.path.join(ROOT, 'dist')
SEO = os.path.join(ROOT, 'seo')

CONFIG_JS = open(os.path.join(SRC, 'js', 'config.js'), encoding='utf-8').read()
ORIGIN = re.search(r"origin:\s*'([^']+)'", CONFIG_JS).group(1).rstrip('/')
ASSET_BASE = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--asset-base=')), '/')

# Third-party scripts approved by the client: GSAP 3.13.0 (+ ScrollTrigger, SplitText) and Lenis 1.3.4, pinned.
LIBS = [
    'https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js',
    'https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js',
    'https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js',
    'https://cdn.jsdelivr.net/npm/lenis@1.3.4/dist/lenis.min.js',
]

ORG = {
    '@type': 'Organization',
    '@id': ORIGIN + '/#organization',
    'name': 'Innovation Oasis',
    'alternateName': 'iO',
    'url': ORIGIN + '/',
    'logo': {'@type': 'ImageObject', 'url': ORIGIN + '/assets/brand/io-logo-512.png', 'width': 512, 'height': 512},
    'description': 'Innovation Oasis is Silal’s R&D venture engine, built to advance global food security, on a 34-hectare facility in Al Ain, UAE.',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Al Ain', 'addressCountry': 'AE'},
    'parentOrganization': {'@type': 'Organization', 'name': 'Silal'},
}
WEBSITE = {
    '@type': 'WebSite', '@id': ORIGIN + '/#website', 'url': ORIGIN + '/', 'name': 'Innovation Oasis',
    'alternateName': 'iO · Innovation Oasis', 'inLanguage': 'en', 'publisher': {'@id': ORIGIN + '/#organization'},
}

PAGES = [
    {
        'slug': '', 'out': 'index.html', 'body': 'home.body.html', 'type': 'WebPage',
        'title': 'Innovation Oasis · Advancing Agri-food Systems',
        'description': 'Innovation Oasis (iO) is Silal’s R&D and venture engine in Al Ain, UAE, where agri-food technologies are tested, validated and scaled in arid conditions.',
        'og_image': '/assets/og/og-home.jpg', 'crumbs': [('Home', '/')], 'preload': [('/assets/img/hero-1-portrait.webp', PORTRAIT), ('/assets/img/hero-1.webp', 'not all and ' + PORTRAIT)],
    },
    {
        'slug': 'about', 'out': 'about/index.html', 'body': 'about.body.html', 'type': 'AboutPage',
        'title': 'About Innovation Oasis (iO) · Part of Silal',
        'description': 'About Innovation Oasis: Silal’s R&D and venture engine on a 34-hectare site in Al Ain, built to test and scale agri-food solutions for arid climates.',
        'og_image': '/assets/og/og-about.jpg', 'crumbs': [('Home', '/'), ('About', '/about')], 'preload': None,
    },
    {
        'slug': 'ecosystem', 'out': 'ecosystem/index.html', 'body': 'ecosystem.body.html', 'type': 'WebPage',
        'title': 'Our Ecosystem · About iO · Innovation Oasis',
        'description': 'Innovation Oasis connects the organizations required to successfully develop and deploy agricultural technologies.',
        'og_image': '/assets/og/og-about.jpg', 'crumbs': [('Home', '/'), ('About', '/about'), ('Our Ecosystem', '/ecosystem')], 'preload': [('/assets/img/eco-intro.webp', 'all')],
    },
]

# Local Talent Development (static page; design artifact ivp-local-talent.html, without "Our Future Innovators")
PAGES.append({
    'slug': 'local-talent-development', 'out': 'local-talent-development/index.html', 'body': 'local-talent.body.html', 'type': 'WebPage',
    'title': 'Local Talent Development · iO Academy · Innovation Oasis',
    'description': 'iO creates practical learning and research opportunities that help young people develop the knowledge, skills and experience needed for the UAE’s future food system.',
    'og_image': '/assets/og/og-about.jpg', 'crumbs': [('Home', '/'), ('iO Academy', '/io-academy'), ('Local Talent Development', '/local-talent-development')], 'preload': [('/assets/img/talent/hero.webp', 'all')],
})

# Team + member profiles (Webflow: page /team with Collection Lists, CMS template /team/<slug>), from src/data/team.json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import team_render  # noqa: E402
TEAM = team_render.load(SRC)
PAGES.append({
    'slug': 'team', 'out': 'team/index.html', 'html': team_render.team_body(TEAM), 'type': 'AboutPage',
    'title': 'Team & CEO Message · Innovation Oasis',
    'description': 'Meet the people behind Innovation Oasis: CEO Dr. Shamal Mohammed, the vertical leads and the Science, Innovation, Commercial and Operations teams.',
    'og_image': '/assets/og/og-about.jpg', 'crumbs': [('Home', '/'), ('About', '/about'), ('Team', '/team')], 'preload': None,
})
for _m in TEAM['members']:
    PAGES.append({
        'slug': 'team/' + _m['slug'], 'out': 'team/%s/index.html' % _m['slug'], 'html': team_render.member_body(TEAM, _m), 'type': 'ProfilePage',
        'title': '%s · Our People · Innovation Oasis' % _m['name'], 'description': _m['bio_short'],
        'og_image': '/assets/og/og-about.jpg', 'crumbs': [('Home', '/'), ('About', '/about'), ('Team', '/team'), (_m['name'], '/team/' + _m['slug'])], 'preload': None,
    })

# iO Academy (Webflow: page /io-academy with Collection Lists of "Courses" and "Course Tracks"), from src/data/courses.json
import academy_render  # noqa: E402
PAGES.append({
    'slug': 'io-academy', 'out': 'io-academy/index.html', 'html': academy_render.body(academy_render.load(SRC)), 'type': 'CollectionPage',
    'title': 'iO Academy: Agri-food Courses · Innovation Oasis',
    'description': 'Short courses for growers, technicians, researchers and founders, taught online and on the Innovation Oasis campus in Al Ain, UAE.',
    'og_image': '/assets/og/og-home.jpg', 'crumbs': [('Home', '/'), ('iO Academy', '/io-academy')], 'preload': None,
})

# Course detail pages (Webflow: CMS template /courses/<slug>)
import training_render  # noqa: E402
_ACA = academy_render.load(SRC)
for _c in _ACA['courses']:
    PAGES.append({
        'slug': 'courses/' + _c['slug'], 'out': 'courses/%s/index.html' % _c['slug'], 'html': training_render.body(_ACA, _c), 'type': 'WebPage',
        'title': '%s · iO Academy · Innovation Oasis' % _c['name'], 'description': _c['excerpt'],
        'og_image': '/assets/og/og-home.jpg', 'crumbs': [('Home', '/'), ('iO Academy', '/io-academy'), (_c['name'], '/courses/' + _c['slug'])], 'preload': None,
    })

# News (Webflow: page /news with a Collection List of "News", template /news/<slug>), from src/data/news.json
import news_render  # noqa: E402
_NEWS = news_render.load(SRC)
PAGES.append({
    'slug': 'news', 'out': 'news/index.html', 'html': news_render.list_body(_NEWS), 'type': 'CollectionPage',
    'title': 'Press Releases · Innovation Oasis',
    'description': 'News and press releases from Innovation Oasis, Silal’s R&D and venture engine in Al Ain, UAE: research, programmes, events and announcements.',
    'og_image': '/assets/og/og-home.jpg', 'crumbs': [('Home', '/'), ('Press Releases', '/news')], 'preload': None,
})
for _r in _NEWS['releases']:
    PAGES.append({
        'slug': 'news/' + _r['slug'], 'out': 'news/%s/index.html' % _r['slug'], 'html': news_render.detail_body(_NEWS, _r), 'type': 'NewsArticle',
        'title': '%s · Innovation Oasis' % _r['title'], 'description': _r['excerpt'],
        'og_image': '/assets/og/og-home.jpg', 'crumbs': [('Home', '/'), ('Press Releases', '/news'), (_r['title'], '/news/' + _r['slug'])], 'preload': None,
    })


def url(path):
    return ORIGIN + ('/' if path in ('', '/') else '/' + path.strip('/'))


def jsonld(page):
    page_url = url(page['slug'])
    graph = [ORG, WEBSITE, {
        '@type': page['type'], '@id': page_url + '#webpage', 'url': page_url, 'name': page['title'],
        'description': page['description'], 'inLanguage': 'en', 'isPartOf': {'@id': ORIGIN + '/#website'},
        'about': {'@id': ORIGIN + '/#organization'},
        'primaryImageOfPage': {'@type': 'ImageObject', 'url': ORIGIN + page['og_image'], 'width': 1200, 'height': 630},
        'breadcrumb': {'@id': page_url + '#breadcrumb'},
    }, {
        '@type': 'BreadcrumbList', '@id': page_url + '#breadcrumb',
        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': url(p)} for i, (n, p) in enumerate(page['crumbs'])],
    }]
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))


def head(page):
    e = lambda s: html.escape(s, quote=True)
    page_url = url(page['slug'])
    fonts = ''.join(
        "@font-face{font-family:'Readex Pro';src:url(/assets/fonts/ReadexPro-%d.woff2) format('woff2');font-weight:%d;font-style:normal;font-display:swap}" % (w, w)
        for w in (300, 400, 500, 600))
    # one preload per art-directed hero source, matching the <picture> media, so each screen fetches only its own file
    preload = ''.join('<link rel="preload" as="image" href="%s" media="%s" fetchpriority="high">\n' % (h, m) for h, m in (page['preload'] or []))
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page['title'])}</title>
<meta name="description" content="{e(page['description'])}">
<link rel="canonical" href="{page_url}">
<link rel="alternate" hreflang="en" href="{page_url}">
<link rel="alternate" hreflang="x-default" href="{page_url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Innovation Oasis">
<meta property="og:locale" content="en_AE">
<meta property="og:url" content="{page_url}">
<meta property="og:title" content="{e(page['title'])}">
<meta property="og:description" content="{e(page['description'])}">
<meta property="og:image" content="{ORIGIN}{page['og_image']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Innovation Oasis, Al Ain">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page['title'])}">
<meta name="twitter:description" content="{e(page['description'])}">
<meta name="twitter:image" content="{ORIGIN}{page['og_image']}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/ReadexPro-300.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/ReadexPro-400.woff2" crossorigin>
{preload}<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<style>{fonts}</style>
<link rel="stylesheet" href="/css/site.css">
<script>(function(r){{r.classList.add('js');if(!matchMedia('(prefers-reduced-motion: reduce)').matches)r.classList.add('is-pin-ready');setTimeout(function(){{if(!window.SilalMotion)r.classList.remove('js','is-pin-ready')}},3000)}})(document.documentElement)</script>
<script type="application/ld+json">{jsonld(page)}</script>
</head>
<body>
'''


def scripts():
    s = ''.join('<script src="%s" defer></script>\n' % u for u in LIBS)
    s += '<script src="/js/config.js" defer></script>\n'
    if ASSET_BASE != 'cdn':  # local preview: serve 3D/data from this build instead of jsDelivr
        s += '<script src="/js/config.local.js" defer></script>\n'
    s += '<script src="/js/motion.js" defer></script>\n'
    return s


def read(*p):
    return open(os.path.join(SRC, *p), encoding='utf-8').read()


def build():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, 'public'), DIST)
    os.makedirs(os.path.join(DIST, 'assets', 'fonts'), exist_ok=True)
    for w in (300, 400, 500, 600):
        shutil.copy(os.path.join(ROOT, 'fonts', 'woff2', 'webflow', 'ReadexPro-%d.woff2' % w), os.path.join(DIST, 'assets', 'fonts'))
    os.makedirs(os.path.join(DIST, 'css')); os.makedirs(os.path.join(DIST, 'js'))
    shutil.copy(os.path.join(SRC, 'css', 'site.css'), os.path.join(DIST, 'css'))
    shutil.copy(os.path.join(SRC, 'js', 'config.js'), os.path.join(DIST, 'js'))
    shutil.copy(os.path.join(SRC, 'js', 'motion.js'), os.path.join(DIST, 'js'))
    if ASSET_BASE != 'cdn':
        open(os.path.join(DIST, 'js', 'config.local.js'), 'w').write('window.SILAL_CONFIG.assetBase = %s;\n' % json.dumps(ASSET_BASE))
    header, footer = read('partials', 'header.html'), read('partials', 'footer.html')
    for page in PAGES:
        for k in ('title', 'description'):
            n = len(page[k]); limit = 60 if k == 'title' else 155
            print('%-24s %-11s %3d chars %s' % (page['slug'] or 'home', k, n, 'OK' if n <= limit else 'TOO LONG'))
        out = os.path.join(DIST, page['out'])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        doc = head(page) + header + '\n' + (page.get('html') or read('pages', page['body'])) + '\n' + footer + '\n' + scripts() + '</body>\n</html>\n'
        open(out, 'w', encoding='utf-8').write(doc)
    # SEO / AEO files
    today = date.today().isoformat()
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (url(p['slug']), today) for p in PAGES) + '</urlset>\n'
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot',
            'Perplexity-User', 'Google-Extended', 'CCBot', 'Applebot-Extended', 'Bytespider']
    robots = '# Innovation Oasis (iO) · robots.txt\n# Search engines and AI assistants are welcome.\n\nUser-agent: *\nAllow: /\n\n' + ''.join(
        'User-agent: %s\nAllow: /\n\n' % b for b in bots) + 'Sitemap: %s/sitemap.xml\n' % ORIGIN
    llms = '''# Innovation Oasis (iO)

> Innovation Oasis (iO) is Silal’s R&D venture engine, built to advance global food security. The 34-hectare facility in Al Ain, UAE, lets agri-tech innovators validate solutions against the extreme conditions that threaten food systems around the world.

iO is part of Silal, Abu Dhabi’s agri-food and technology company (established 2020). iO connects research, technology, entrepreneurship and real-world farming through incubation, validation, venture clienting and investment.

## Pages

- [Home]({o}/): the iO method (Research & Science, Innovation & Venture Platforms, Technology & Services, Centres of Excellence, Talent & Future Capability), why the desert is the testbed, the site and its facilities, partners and the latest release.
- [About]({o}/about): iO and Silal, the story of Innovation Oasis, vision and mission, the principles that guide iO, and the journey from 2021 to the 2030 vision.
- [Our Ecosystem]({o}/ecosystem): how iO connects strategy partners, industry, academia, government and startups, and the partners it works with in each group.
- [Team]({o}/team): the people behind iO: CEO Dr. Shamal Mohammed, the vertical leads, and the Science, Innovation, Commercial and Operations teams, each with a profile page.
- [iO Academy]({o}/io-academy): short agri-food courses, online, in person and hybrid, with training for whole teams on request.

## Key facts

- Location: Al Ain, UAE, on a 34-hectare parcel adjacent to Al Foah Farm.
- Parent organisation: Silal.
- Facilities: laboratories, controlled-environment facilities, field-testing areas, greenhouses and collaboration spaces.
- Vision: To be the UAE’s leading agriculture innovation engine, delivering innovative solutions that strengthen national food security and become a global leader for hot arid agriculture innovation.
- Mission: To develop and validate arid-adapted agricultural innovations, enable farmer adoption, and commercialize proven solutions.
'''.format(o=ORIGIN)
    manifest = {'name': 'Innovation Oasis', 'short_name': 'iO', 'start_url': '/', 'display': 'browser', 'background_color': '#ffffff', 'theme_color': '#ffffff',
                'icons': [{'src': '/assets/brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}
    os.makedirs(SEO, exist_ok=True)
    for name, text in (('sitemap.xml', sitemap), ('robots.txt', robots), ('llms.txt', llms), ('site.webmanifest', json.dumps(manifest, indent=1))):
        for d in (DIST, SEO):
            open(os.path.join(d, name), 'w', encoding='utf-8').write(text)
    p404 = dict(PAGES[1], slug='404', out='404.html', type='WebPage', title='Page not found · Innovation Oasis',
                description='This page could not be found. Go back to the Innovation Oasis home page.', crumbs=[('Home', '/')], preload=None)
    body404 = read('pages', '404.body.html')  # Figma "404 - Var 3"; Webflow serves the page with slug 404 for every unknown URL
    doc = head(p404).replace('index, follow, max-image-preview:large', 'noindex') + header + '\n' + body404 + '\n' + footer + '\n' + scripts() + '</body>\n</html>\n'
    open(os.path.join(DIST, '404.html'), 'w', encoding='utf-8').write(doc)
    print('built', DIST, 'origin', ORIGIN, 'assetBase', ASSET_BASE)
    # Webflow split of site.css (needs the built HTML for class chains): dist/css/webflow-classes.css + global.css
    import subprocess
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'split-css.py')], check=True)


if __name__ == '__main__':
    build()
