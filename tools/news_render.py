"""News list (/news) and release pages (/news/<slug>), rendered from src/data/news.json.
Webflow: page /news with a Collection List of the CMS collection "News", template /news/[slug].
Layout: Figma 316:19011 (list) and 316:19127 (detail); motion and behaviour: prototype silal-io.vercel.app/full-site/news.
"""
import json
import os
import re
from academy_render import E, svg, select, _ARROW, _SEARCH
from team_render import label_rule, media_enquiry, GO_ARROW

ICONS = {
    'linkedin': ('Share on LinkedIn', '<path d="M4.5 8.5v7M4.5 5.5v.01M8.5 15.5v-4a2.5 2.5 0 0 1 5 0v4M8.5 8.5v7" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'),
    'x': ('Share on X', '<path d="M4 4l12 12M16 4 4 16" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>'),
    'email': ('Share by email', '<rect x="3" y="5" width="14" height="10" rx="1.5" stroke="currentColor" stroke-width="1.4"/><path d="m3.5 6 6.5 5 6.5-5" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/>'),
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
    label, path = ICONS[key]
    return f'<a class="news-share__link" href="{SHARE_BASE[key]}" target="_blank" rel="noopener" aria-label="{label}" data-share="{key}">{svg("news-share__icon", path).replace("viewBox=\"0 0 16 16\"", "viewBox=\"0 0 20 20\"").replace("width=\"16\" height=\"16\"", "width=\"20\" height=\"20\"")}</a>'


def detail_body(data, r):
    rs = data['releases']
    w, h = r['photo_size']
    paras = ''.join('<p>%s%s</p>' % ('<strong>%s</strong>' % E(r['dateline']) if i == 0 else '', E(p)) for i, p in enumerate(r['body']))
    fact = lambda t, k, v: f'<div class="news-facts__row"><dt class="news-facts__term">{t}</dt><dd class="news-facts__value" data-cms="release.{k}">{E(v)}</dd></div>'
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
          <p class="news-article__note" data-cms="news.release_note">Sample release shown for layout. Final copy to be supplied by Innovation Oasis.</p>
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
