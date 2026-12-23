"""iO Academy page, rendered from src/data/courses.json (same data as the Webflow CMS collections "Courses" and
"Course Tracks"). Markup mirrors the Webflow build: every <ul data-cms-list> is a Collection List.
Bound text sits in <div>/<h2>/<h3> (a Webflow span cannot bind CMS text).
"""
import html
import json
import os
import re

E = lambda s: html.escape(s, quote=True)
_ARROW = '<path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
_BACK = '<path d="M14 8H3M7 3.5 2.5 8 7 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
_CHEVRON = '<path d="M3.5 6 8 10.5 12.5 6" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
_SEARCH = '<circle cx="7" cy="7" r="4.5" stroke="currentColor" stroke-width="1.3"/><path d="M10.5 10.5 14 14" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'


def svg(cls, path):
    return '<svg class="%s" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">%s</svg>' % (cls, path)


def load(src):
    return json.load(open(os.path.join(src, 'data', 'courses.json'), encoding='utf-8'))


def frame(c, first):
    return ('<li class="academy-hero__frame"><img class="academy-hero__img" src="%s" width="%d" height="%d" alt=""%s data-cms="course.hero_photo"></li>'
            % (c['hero_photo'], *c['hero_size'], ' fetchpriority="high"' if first else ' loading="lazy"'))


def meta(c, tail='', light=False):
    return ('<div class="course-meta%s"><div class="course-meta__format" data-cms="course.format">%s</div>'
            '<div class="course-meta__level" data-cms="course.level">%s</div>%s</div>') % (' course-meta--light' if light else '', E(c['format']), E(c['level']), tail)


def hero_meta(c):
    tail = '<div class="course-meta__dot">·</div><div class="course-meta__level" data-cms="course.length">%s</div>' % E(c['length'])
    return '<li class="academy-hero__meta">%s</li>' % meta(c, tail, True)


def slide(c):
    return ('<li class="academy-slide"><p class="academy-slide__eyebrow" aria-hidden="true">iO Academy</p>'
            '<div class="academy-slide__mask"><h2 class="academy-slide__title" data-cms="course.name">%s</h2></div>'
            '<div class="academy-slide__mask academy-slide__mask--link"><a class="text-link text-link--light academy-slide__link" href="/courses/%s" data-slug="%s"><span class="text-link__label">View course</span>%s</a></div></li>'
            % (E(c['name']), c['slug'], c['slug'], svg('text-link__icon', _ARROW)))


def track(t):
    logo = '<img class="track-nav__logo" src="%s" width="63" height="30" alt="%s" data-cms="track.logo">' % (t['logo'], E(t['name'])) if t['logo'] else ''
    return ('<li class="track-nav__item"><a class="track-nav__link" href="#" role="button">%s%s'
            '<div class="track-nav__count"></div></a></li>') % ('' if t['logo'] else '<div class="track-nav__name" data-cms="track.name">%s</div>' % E(t['name']), logo)


def card(c):
    partner = '<img class="course-card__partner" src="%s" width="55" height="24" alt="Delphy" data-cms="course.partner_logo">' % c['partner_logo'] if c['partner_logo'] else ''
    return f'''<li class="course-card" data-cms="academy.courses[]"><a class="course-card__link" href="/courses/{c['slug']}" data-slug="{c['slug']}">
<div class="course-card__media"><img class="course-card__img" src="{c['photo']}" width="{c['photo_size'][0]}" height="{c['photo_size'][1]}" alt="{E(c['alt'])}" loading="lazy" data-cms="course.photo"><div class="course-card__badge"><img class="course-card__mark" src="/assets/brand/io-mark.svg" width="30" height="22" alt="iO" loading="lazy">{partner}</div></div>
<div class="course-card__body" data-track="{E(c['track'])}" data-provider="{E(c['provider'])}">
{meta(c)}
<div class="course-card__head"><h3 class="course-card__title" data-cms="course.name">{E(c['name'])}</h3><div class="course-card__arrow">{svg('course-card__icon', _ARROW)}</div></div>
<div class="course-card__sub"><div class="course-card__topic" data-cms="course.topic">{E(c['topic'])}</div><div class="course-card__dot">·</div><div class="course-card__length" data-cms="course.length">{E(c['length'])}</div></div>
<p class="course-card__excerpt" data-cms="course.excerpt">{E(c['excerpt'])}</p>
<div class="course-card__more"><div class="course-card__more-label">Register</div><div class="course-card__arrow">{svg('course-card__icon', _ARROW)}</div></div>
</div></a></li>'''


def select(key, label, first, options):
    opts = ''.join('<li class="filter-select__option" role="option" aria-selected="%s">%s</li>' % ('true' if i == 0 else 'false', E(o)) for i, o in enumerate([first] + options))
    return (f'<div class="filter-select" data-filter="{key}"><button class="filter-select__button" type="button" aria-haspopup="listbox" aria-expanded="false" aria-label="{label}: {first}">'
            f'<span class="filter-select__value">{first}</span>{svg("filter-select__icon", _CHEVRON)}</button><ul class="filter-select__list" role="listbox" aria-label="{label}">{opts}</ul></div>')


def lst(cls, name, items):
    return '<ul class="%s" role="list" data-cms-list="%s">%s</ul>' % (cls, name, ''.join(items))


def body(data):
    cs = sorted(data['courses'], key=lambda c: c['order'])
    feat = sorted([c for c in cs if c['hero_order']], key=lambda c: c['hero_order'])
    n = len(cs)
    return f'''<main class="page" id="main">

  <section class="academy-hero" data-anim="academy-hero" aria-roledescription="carousel" aria-label="Featured courses">
    {lst('academy-hero__media', 'hero-photos', [frame(c, i == 0) for i, c in enumerate(feat)])}
    <div class="academy-hero__shade"></div>
    <div class="academy-hero__dim"></div>
    <div class="container academy-hero__inner">
      <h1 class="visually-hidden">iO Academy</h1>
      <div class="academy-hero__top">
        <div class="academy-hero__bar">
          {lst('academy-hero__metas', 'hero-metas', [hero_meta(c) for c in feat])}
          <div class="academy-hero__controls">
            <p class="academy-hero__count"><span class="academy-hero__current">1</span> <span class="academy-hero__total">/ {len(feat)}</span></p>
            <button class="academy-hero__button" type="button" aria-label="Previous featured course">{svg('academy-hero__icon', _BACK)}</button>
            <button class="academy-hero__button" type="button" aria-label="Next featured course">{svg('academy-hero__icon', _ARROW)}</button>
          </div>
        </div>
        <div class="academy-hero__line"><div class="academy-hero__progress"></div></div>
      </div>
      <div class="academy-hero__foot">
        {lst('academy-hero__slides', 'hero-slides', [slide(c) for c in feat])}
        <div class="academy-hero__scroll" aria-hidden="true"><div class="academy-hero__scroll-label">Scroll for the library</div><div class="academy-hero__scroll-line"></div></div>
      </div>
    </div>
  </section>

  <section class="section academy-library" data-anim="academy-library" aria-label="Course library">
    <div class="container">
      <div class="academy-library__layout">
        <aside class="academy-library__side">
          <nav class="track-nav" aria-label="Browse by track">
            <p class="track-nav__title">Browse by track</p>
            <div class="track-nav__list">
              <a class="track-nav__link" href="#" role="button"><div class="track-nav__name">All courses</div><div class="track-nav__count"></div></a>
              {lst('track-nav__items', 'tracks', [track(t) for t in data['tracks']])}
              <div class="track-nav__indicator"></div>
            </div>
          </nav>
        </aside>
        <div class="academy-library__main">
          <div class="course-filters">
            {select('track', 'Track', 'All tracks', [])}
            {select('format', 'Format', 'All formats', ['Online', 'In Person', 'Hybrid'])}
            {select('provider', 'Provider', 'All providers', ['iO Academy', 'iO × Delphy'])}
            <div class="filter-search">{svg('filter-search__icon', _SEARCH)}<input class="filter-search__input" type="search" placeholder="Search…" aria-label="Search courses" autocomplete="off"></div>
          </div>
          <div class="academy-library__results">
            <p class="academy-library__count" aria-live="polite">{n} courses</p>
            {lst('course-list', 'courses', [card(c) for c in cs])}
            <div class="academy-library__empty"><p class="academy-library__empty-text">Nothing matches these filters.</p><button class="button button--outline" type="button"><span class="button__label">Clear filters</span></button></div>
          </div>
          <div class="academy-library__end">
            <div class="academy-library__end-text"><p class="academy-library__end-title">End of the library</p><p class="academy-library__note" data-cms="academy.note">Sample courses shown for layout. Final catalogue to be supplied by the iO Academy.</p></div>
            <a class="text-link academy-library__cohort" href="/enquire" data-cms="academy.cohort"><span class="text-link__label">Request a private cohort</span>{svg('text-link__icon', _ARROW)}</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section academy-teams" aria-labelledby="teams-title">
    <div class="container academy-teams__layout">
      <div class="academy-teams__text">
        <p class="academy-teams__label" data-cms="academy.teams.label">Training for teams</p>
        <h2 class="academy-teams__title" id="teams-title" data-cms="academy.teams.title">Need training for your whole team?</h2>
        <p class="academy-teams__body" data-cms="academy.teams.text">We tailor courses for companies, farms and government entities: in person, at your site or online, in English or Arabic.</p>
      </div>
      <a class="button button--primary" href="/enquire" data-cms="academy.teams.cta"><span class="button__label">Talk to the Academy</span>{svg('button__icon', _ARROW)}</a>
    </div>
  </section>

</main>'''


# ---------- Webflow variant (tools/webflow-payload.py): empty lists; one item of each goes into its Collection List ----------
def webflow_body(data):
    return re.sub(r'(<ul class="[^"]*" role="list" data-cms-list="[^"]*">).*?</ul>(?=\s*(?:<div|</div>))', r'\1</ul>', body(data), flags=re.S)


def webflow_items(data):
    """name -> markup of one Collection Item with every optional element present"""
    c = next(x for x in data['courses'] if x['partner_logo'] and x['hero_order'])
    t = next(x for x in data['tracks'] if x['logo'])
    return {'hero-photos': frame(c, False), 'hero-metas': hero_meta(c), 'hero-slides': slide(c), 'tracks': track(t), 'courses': card(c)}
