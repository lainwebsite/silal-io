"""News list (/news) and release pages (/news/<slug>), rendered from src/data/news.json.
Webflow: page /news with a Collection List of the CMS collection "News", template /news/[slug].
Layout: Figma 316:19011 (list) and 316:19127 (detail); motion and behaviour: prototype silal-io.vercel.app/full-site/news.
"""
import json
import os
import re
from academy_render import E, svg, select, _ARROW, _SEARCH
from team_render import label_rule, media_enquiry, GO_ARROW

# Share icons: the Figma assets (316:19162 LinkedIn 19x20, 316:19165 X 20x21, 316:19168 email 22x16), filled with currentColor
ICONS = {
    'linkedin': ('Share on LinkedIn', 19, 20, 'M7.05755 7.53461H10.5858V9.29211C11.0941 8.28131 12.3975 7.37311 14.3554 7.37311C18.1089 7.37311 19 9.38521 19 13.0769V19.9141H15.2V13.9177C15.2 11.8153 14.6918 10.6297 13.3979 10.6297C11.6033 10.6297 10.8575 11.9075 10.8575 13.9167V19.9141H7.05755V7.53461ZM0.5415 19.7526H4.3415V7.37311H0.5415V19.7526ZM4.88585 3.33656C4.88599 3.65507 4.82282 3.97044 4.70002 4.26432C4.57721 4.5582 4.39722 4.82475 4.1705 5.04846C3.94311 5.27467 3.67337 5.45386 3.3767 5.57579C3.08003 5.69772 2.76225 5.75999 2.4415 5.75906C1.79512 5.75761 1.17507 5.50283 0.7144 5.04941C0.488585 4.82488 0.309256 4.55802 0.186671 4.26411C0.0640873 3.9702 0.000653807 3.65501 0 3.33656C0 2.69341 0.2565 2.07781 0.71535 1.62371C1.17487 1.16855 1.79567 0.913469 2.44245 0.914062C3.09035 0.914062 3.71165 1.16961 4.1705 1.62371C4.62935 2.07781 4.88585 2.69341 4.88585 3.33656Z', True),
    'x': ('Share on X', 20, 21, 'M11.4184 9.0916L18.4532 0.914062H16.786L10.6779 8.01434L5.79911 0.914062H0.172L7.54958 11.6511L0.172 20.2263H1.83919L8.28978 12.7282L13.4419 20.2263H19.069L11.4179 9.0916H11.4184ZM9.135 11.7455L8.3874 10.6764L2.43983 2.16906H5.00052L9.80006 9.03487L10.5475 10.104L16.7867 19.0284H14.2263L9.135 11.746V11.7455Z', False),
    'email': ('Share by email', 22, 16, 'M3.27571 0.914062H19.4247C20.9482 0.914062 21.716 1.63315 21.716 3.0957V13.3579C21.716 14.8083 20.9482 15.5396 19.4247 15.5396H3.27571C1.75221 15.5396 0.984375 14.8083 0.984375 13.3579V3.0957C0.984375 1.63315 1.75221 0.914062 3.27571 0.914062ZM11.3441 11.3957L19.5588 4.65576C19.8513 4.412 20.0829 3.85136 19.7172 3.35165C19.3638 2.85194 18.7178 2.83976 18.2912 3.14445L11.3441 7.849L4.40918 3.14445C3.98261 2.83976 3.33665 2.85194 2.9832 3.35165C2.61756 3.85136 2.84913 4.412 3.14164 4.65576L11.3441 11.3957Z', False),
}
SHARE_BASE = {'linkedin': 'https://www.linkedin.com/sharing/share-offsite/', 'x': 'https://x.com/intent/post', 'email': 'mailto:'}
BOILER = [
    'Innovation Oasis was created on a simple belief: the conditions challenging agriculture in the UAE today will define agriculture for much of the world tomorrow.',
    'In one of the planet’s most demanding growing environments, we bring together researchers, farmers, startups, industry leaders, investors, and policymakers to develop, validate, and scale the technologies needed for a more resilient food system.',
    'Today, Innovation Oasis serves as Silal’s R&D and venture engine, helping bridge the gap between breakthrough ideas and meaningful impact across agriculture and food systems.',
]


def load(src):
    d = json.load(open(os.path.join(src, 'data', 'news.json'), encoding='utf-8'))
    d['releases'].sort(key=lambda r: r['date'], reverse=True)
    return d


def lst(cls, name, items):
    return '<ul class="%s" role="list" data-cms-list="%s">%s</ul>' % (cls, name, ''.join(items))


def card(r):
    w, h = r['photo_size']
    return (f'<li class="news-card" data-cms="news.releases[]"><a class="news-card__link" href="/news/{r["slug"]}" data-slug="{r["slug"]}" data-base="/news/">'
            f'<div class="news-card__media"><img class="news-card__img" src="{r["photo"]}" width="{w}" height="{h}" alt="{E(r["alt"])}" loading="lazy" data-cms="release.photo"></div>'
            f'<div class="news-card__body"><div class="news-meta"><div class="news-meta__index" aria-hidden="true"></div>'
            f'<div class="news-meta__date" data-cms="release.date">{r["date_text"]}</div><div class="news-meta__dot" aria-hidden="true"></div>'
            f'<div class="news-meta__category" data-cms="release.category">{E(r["category"])}</div></div>'
            f'<h3 class="news-card__title" data-cms="release.name">{E(r["title"])}</h3>'
            f'<p class="news-card__excerpt" data-cms="release.excerpt">{E(r["excerpt"])}</p></div>'
            f'<div class="news-card__more"><div class="news-card__more-label">Read more</div>{svg("news-card__icon", _ARROW)}</div></a></li>')


def tile(r):
    w, h = r['photo_size']
    return (f'<li class="news-tile" data-cms="release.related[]"><a class="news-tile__link" href="/news/{r["slug"]}" data-slug="{r["slug"]}" data-base="/news/">'
            f'<div class="news-tile__media"><img class="news-tile__img" src="{r["photo"]}" width="{w}" height="{h}" alt="{E(r["alt"])}" loading="lazy" data-cms="release.photo">'
            f'<div class="news-tile__tag" data-cms="release.category">{E(r["category"])}</div></div>'
            f'<div class="news-tile__date" data-cms="release.date">{r["date_text"]}</div>'
            f'<h3 class="news-tile__title" data-cms="release.name">{E(r["title"])}</h3></a></li>')


def chip(label, count, cat, on=False):
    return (f'<a class="news-chip{" is-active" if on else ""}" href="#" role="button" aria-pressed="{"true" if on else "false"}" data-category="{E(cat)}">'
            f'<span class="news-chip__label">{E(label)}</span><span class="news-chip__count">{count}</span></a>')


def list_body(data):
    rs = data['releases']
    years = sorted({r['date'][:4] for r in rs}, reverse=True)
    chips = chip('All', len(rs), '', True) + ''.join(chip(c, sum(r['category'] == c for r in rs), c) for c in data['categories'])
    return f'''<main class="page" id="main" data-anim="news">

  <section class="section news" aria-labelledby="news-title">
    <div class="container news__inner">
      <h1 class="visually-hidden" id="news-title">Press releases</h1>
      {label_rule('All releases').replace('class="label-rule"', 'class="label-rule news__label"', 1)}
      <div class="news-filters">
        <div class="news-chips" role="group" aria-label="Category">{chips}</div>
        <div class="news-tools">
          {select('year', 'Year', 'All years', years).replace('class="filter-select"', 'class="filter-select filter-select--outline"', 1)}
          <div class="filter-search filter-search--outline">{svg('filter-search__icon', _SEARCH)}<input class="filter-search__input" type="search" placeholder="Search releases" aria-label="Search releases" autocomplete="off"></div>
        </div>
      </div>
      <p class="news__count" aria-live="polite">Showing {min(6, len(rs))} of {len(rs)} releases</p>
      {lst('news-list', 'news', [card(r) for r in rs])}
      <div class="news__empty"><p class="news__empty-text">No releases match these filters.</p><a class="button button--outline news__clear" href="#" role="button"><span class="button__label">Clear filters</span></a></div>
      <div class="news__more">
        <a class="button button--outline news__load" href="#" role="button"><span class="button__label">Load more releases</span></a>
        <p class="news__note" data-cms="news.note">Sample entries shown for layout. Final releases to be supplied by Innovation Oasis.</p>
      </div>
    </div>
  </section>

{media_enquiry()}

</main>'''


def share(key):
    label, w, h, d, evenodd = ICONS[key]
    rule = ' fill-rule="evenodd" clip-rule="evenodd"' if evenodd else ''
    icon = f'<svg class="news-share__icon news-share__icon--{key}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" aria-hidden="true"><path d="{d}"{rule} fill="currentColor"/></svg>'
    return f'<a class="news-share__link" href="{SHARE_BASE[key]}" target="_blank" rel="noopener" aria-label="{label}" data-share="{key}">{icon}</a>'


def body_html(r):
    """Release body as rich text: first paragraph starts with the dateline; "## " h3, "- " list, "> " quote + "— " source."""
    out, items, quote = [], [], []
    def flush():
        if items: out.append('<ul>' + ''.join('<li>%s</li>' % E(i) for i in items) + '</ul>'); items.clear()
        if quote: out.append('<blockquote>%s</blockquote>' % ''.join(quote)); quote.clear()
    for i, line in enumerate(r['body']):
        if line.startswith('- '): items.append(line[2:]); continue
        if line.startswith('> '): flush(); quote.append('<p>%s</p>' % E(line[2:])); continue
        if line.startswith('— ') and quote: quote.append('<p><em>%s</em></p>' % E(line)); flush(); continue
        flush()
        if line.startswith('## '): out.append('<h3>%s</h3>' % E(line[3:]))
        else: out.append('<p>%s%s</p>' % ('<strong>%s</strong>' % E(r['dateline']) if i == 0 else '', E(line)))
    flush()
    return ''.join(out)


def detail_body(data, r):
    rs = data['releases']
    w, h = r['photo_size']
    paras = body_html(r)
    fact = lambda t, k, v: f'<div class="news-facts__row"><dt class="news-facts__term">{t}</dt><dd class="news-facts__value" data-cms="release.{k}"{' data-news-date="date"' if k == "date" else ""}>{E(v)}</dd></div>'
    return f'''<main class="page" id="main" data-anim="news-article">

  <article class="section news-article" data-cms="release">
    <div class="container news-article__inner">
      <header class="news-article__head">
        <div class="label-rule news-article__label"><p class="label-rule__text"><span class="news-article__kicker">PR</span> Press release</p><span class="label-rule__line" data-anim="rule"></span></div>
        <ol class="breadcrumb" role="list" aria-label="Breadcrumb">
          <li class="breadcrumb__item"><a class="breadcrumb__link" href="/news">Resources</a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><a class="breadcrumb__link" href="/news">Press Releases</a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><div class="breadcrumb__current" aria-current="page" data-cms="release.category">{E(r['category'])}</div></li>
        </ol>
        <div class="news-article__intro">
          <h1 class="news-article__title" data-anim="words-load" data-cms="release.name">{E(r['title'])}</h1>
          <p class="news-article__lead" data-anim="rise" data-cms="release.excerpt">{E(r['excerpt'])}</p>
        </div>
      </header>
      <figure class="news-article__photo" data-anim="img-reveal"><img class="news-article__img" src="{r['photo']}" width="{w}" height="{h}" alt="{E(r['alt'])}" fetchpriority="high" data-cms="release.photo"></figure>
      <div class="news-article__layout">
        <aside class="news-article__side">
          <dl class="news-facts">{fact('Date', 'date', r['date_text'])}{fact('Category', 'category', r['category'])}{fact('Location', 'location', r['location'])}</dl>
          <div class="news-share"><p class="news-share__label">Share</p><div class="news-share__list">{share('linkedin')}{share('x')}{share('email')}</div></div>
        </aside>
        <div class="news-article__main">
          <div class="news-article__body" data-anim="rise" data-cms="release.body">{paras}</div>
          <div class="news-boiler" data-anim="rise"><p class="news-boiler__label">About Innovation Oasis</p>{''.join('<p class="news-boiler__text" data-cms="news.boilerplate">%s</p>' % E(t) for t in BOILER)}</div>
        </div>
      </div>
    </div>
  </article>

  <section class="section news-more" aria-labelledby="news-more-title">
    <div class="container news-more__inner">
      <nav class="training-pager" aria-label="More releases">
        <a class="training-pager__link" href="/news"><div class="training-label">Previous release</div><div class="training-pager__title">Previous release title</div></a>
        <a class="training-pager__link training-pager__link--next" href="/news"><div class="training-label">Next release</div><div class="training-pager__title">Next release title</div></a>
      </nav>
      <div class="news-more__related">
        <div class="label-rule news-more__label"><p class="label-rule__text"><span class="news-article__kicker">+</span> Related releases</p><span class="label-rule__line" data-anim="rule"></span></div>
        <div class="news-more__head">
          <h2 class="heading-2-light news-more__title" id="news-more-title" data-anim="words">More from Innovation Oasis</h2>
          <a class="go-link" href="/news"><span class="go-link__text">All press releases</span><span class="go-link__circle">{GO_ARROW}</span></a>
        </div>
        {lst('news-related', 'related', [tile(x) for x in rs])}
      </div>
    </div>
  </section>

{media_enquiry()}

</main>'''


# ---------- Webflow variants: empty lists (one item each goes into its Collection List) ----------
def _empty(b):
    return re.sub(r'(<ul class="[^"]*" role="list" data-cms-list="[^"]*">).*?</ul>', r'\1</ul>', b, flags=re.S)


def webflow_list(data):
    return _empty(list_body(data))


def webflow_detail(data):
    return _empty(detail_body(data, data['releases'][0]))


def webflow_items(data):
    r = data['releases'][0]
    return {'card': card(r), 'tile': tile(r)}
