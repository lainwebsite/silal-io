"""Team page and member profile pages, rendered from src/data/team.json (same data as the Webflow CMS collection
"Team Members"). Markup mirrors the Webflow build: the Team page lists are Collection Lists, /team/<slug> is the
collection template. Copy = design artifact, unchanged; empty credential/profile fields show the design placeholders.
"""
import html
import json
import os

E = lambda s: html.escape(s, quote=True)
ARROW = ('<svg class="button__icon" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
         '<path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
GO_ARROW = ('<svg class="go-link__icon" width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
            '<path d="M4 8h8M8.5 4.5L12 8l-3.5 3.5" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
EXT = ('<svg class="profile-links__icon" width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
       '<path d="M4 12 12 4M5.5 4H12v6.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
DEPS = ['Science', 'Innovation', 'Commercial', 'Operations']
CREDS = [('education', 'Education', 'Degree, institution, year'), ('certifications', 'Certifications', 'Certification, issuing body, year'),
         ('awards', 'Awards', 'Award, organisation, year'), ('publications', 'Publications', 'Title, journal or publisher, year')]


def load(src):
    return json.load(open(os.path.join(src, 'data', 'team.json'), encoding='utf-8'))


def label_rule(text):
    return ('<div class="label-rule"><p class="label-rule__text">%s</p><span class="label-rule__line" data-anim="rule"></span></div>' % text)


def media_enquiry():
    return '''  <section class="section media-enquiry" aria-labelledby="media-title">
    <div class="container">
      %s
      <div class="media-enquiry__grid">
        <h2 class="heading-2-light media-enquiry__title" id="media-title" data-anim="lines" data-cms="global.media.title">For interviews, images and information about Innovation Oasis.</h2>
        <div class="media-enquiry__side">
          <p class="text-small" data-cms="global.media.text">Reach the communications team through our contact page and we will route your request.</p>
          <a class="go-link go-link--arrow" href="/contact" data-cms="global.media.cta"><span class="go-link__text">Contact us</span></a>
        </div>
      </div>
    </div>
  </section>''' % label_rule('Media enquiries')


def card(m, lazy=True):
    role = '<span class="team-card__role" data-cms="member.card_role">%s</span>' % E(m['card_role']) if m['card_role'] else ''
    return ('<li class="team-card" data-cms="team.members[]"><a class="team-card__link" href="/team/%s">'
            '<span class="team-card__photo"><img class="team-card__img" src="%s" width="1080" height="1620" alt=""%s data-cms="member.photo"></span>'
            '<span class="team-card__name" data-cms="member.name">%s</span>%s</a></li>') % (
        m['slug'], m['photo'], ' loading="lazy"' if lazy else '', E(m['name']), role)


def team_body(data):
    ms = data['members']
    lead = next(m for m in ms if m['team'] == 'Leadership')
    leads = [m for m in ms if m['vertical_lead']]
    tabs, panes = [], []
    for i, d in enumerate(DEPS):
        on = i == 0
        k = d.lower()
        tabs.append('<li class="team-dep%s"><a class="team-dep__button" href="#team-%s" role="button" aria-expanded="%s" aria-controls="team-%s">'
                    '<span class="team-dep__number">%02d</span><span class="team-dep__name">%s</span>'
                    '<svg class="team-dep__icon" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                    '</a></li>' % (' is-open' if on else '', k, 'true' if on else 'false', k, i + 1, d))
        people = [m for m in ms if m['team'] == d and not m['vertical_lead']]
        panes.append('<div class="team-pane%s" id="team-%s" role="region" aria-label="%s team"><ul class="team-grid team-grid--pane" role="list" data-cms="team.departments.%s">%s</ul></div>'
                     % (' is-open' if on else '', k, d, k, ''.join(card(m) for m in people)))
    bio = lead['bio'][0]
    return f'''<main class="page" id="main">

  <section class="section team" aria-labelledby="team-title">
    <div class="container grid team__grid">
      <div class="section-head team__head">
        <p class="eyebrow"><span class="eyebrow__line"></span><span class="eyebrow__text">Our People</span></p>
        <span class="section-head__rule" data-anim="rule"></span>
      </div>
      <div class="team-leader" data-cms="team.leader">
        <h1 class="heading-2" id="team-title" data-anim="lines-load">Leadership</h1>
        <p class="text-body" data-anim="lines" data-cms="member.bio">{E(bio)}</p>
        <blockquote class="team-quote">
          <p class="team-quote__text" data-cms="member.quote">{E(lead['quote'])}</p>
          <cite class="team-quote__cite">{E(data['leader_cite'])}</cite>
        </blockquote>
        <a class="button button--primary team-leader__button" href="/team/{lead['slug']}"><span class="button__label">Read Dr. Shamal’s profile</span>{ARROW}</a>
      </div>
      <figure class="photo photo--portrait team-leader__photo" data-anim="img-reveal"><span class="photo__inner" data-anim="parallax" data-anim-amount="12"><img class="photo__img team-leader__img" src="{lead['photo']}" width="1080" height="1620" alt="Dr. Shamal Mohammed, CEO, Innovation Oasis" data-cms="member.photo"></span></figure>
    </div>
  </section>

  <section class="section team-people" aria-labelledby="team-leads-title">
    <div class="container team-people__inner">
      <div class="team__block">
        <h2 class="heading-2 team__subtitle" id="team-leads-title" data-anim="lines">Vertical Leads</h2>
        <ul class="team-grid" role="list" data-anim="stagger" data-cms="team.vertical_leads">{''.join(card(m) for m in leads)}</ul>
      </div>

      <div class="team__block team-deps" data-anim="team-tabs">
        <ul class="team-deps__list" role="list">{''.join(tabs)}</ul>
        <div class="team-deps__stage">{''.join(panes)}</div>
      </div>
    </div>
  </section>

{media_enquiry()}

</main>'''


def member_body(data, m):
    by = {x['slug']: x for x in data['members']}
    bio = (''.join('<p>%s</p>' % E(p) for p in m['bio'])) if m['bio'] else ''
    bio_html = ('<div class="profile__bio" data-cms="member.bio">%s</div>' % bio) if bio else ''
    ph = ('<p class="profile__placeholder" data-cms="member.bio_placeholder">%s</p>' % E(m['bio_placeholder'])) if m['bio_placeholder'] else ''
    quote = ('<p class="profile__quote" data-cms="member.quote">%s</p>' % E(m['quote'])) if m['quote'] else ''
    note = ('<p class="profile__note" data-cms="member.note">%s</p>' % E(m['note'])) if m['note'] else ''

    def row(key, title, placeholder):
        v = m.get(key) or ''
        body = ('<div class="profile-creds__value" data-cms="member.%s">%s</div>' % (key, v)) if v else ('<p class="profile-creds__value profile__placeholder">%s</p>' % placeholder)
        return '<div class="profile-creds__row"><h2 class="profile-creds__title">%s</h2>%s</div>' % (title, body)

    links = ''.join('<li class="profile-links__item"><a class="profile-links__link" href="%s" target="_blank" rel="noopener" aria-label="%s profile" data-cms="member.%s">%s%s</a></li>'
                    % (E(m.get(k) or '#'), n, k, n, EXT) for k, n in (('linkedin', 'LinkedIn'), ('researchgate', 'ResearchGate'), ('google_scholar', 'Google Scholar')))
    more = ''.join(
        '<li class="member-card"><a class="member-card__link" href="/team/%s"><span class="member-card__photo"><img class="member-card__img" src="%s" width="1080" height="1620" alt="%s" loading="lazy"></span>%s<h3 class="member-card__name">%s</h3></a></li>'
        % (o['slug'], o['photo'], E(o['name']), ('<p class="member-card__role">%s</p>' % E(o['card_role'])) if o['card_role'] else '', E(o['name']))
        for o in (by[s] for s in m['more']))
    return f'''<main class="page" id="main">

  <article class="profile" data-cms="member">
    <header class="section profile-head">
      <div class="container profile-head__inner">
        {label_rule('Our People')}
        <ol class="breadcrumb profile-head__crumbs" role="list">
          <li class="breadcrumb__item"><a class="breadcrumb__link" href="/about">About <span class="brand-io">iO</span></a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><a class="breadcrumb__link" href="/team">Team</a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><span class="breadcrumb__current" aria-current="page" data-cms="member.name">{E(m['name'])}</span></li>
        </ol>
        <h1 class="profile-head__title" data-anim="lines-load" data-cms="member.name">{E(m['name'])}</h1>
        <p class="profile-head__lead"><span data-cms="member.role">{E(m['role'])}</span>, Innovation Oasis</p>
      </div>
    </header>
    <div class="container profile__grid">
      <aside class="profile__aside">
        <figure class="profile__photo"><img class="profile__img" src="{m['photo']}" width="1080" height="1620" alt="{E(m['name'])}" data-cms="member.photo"></figure>
        <dl class="profile-meta">
          <div class="profile-meta__row"><dt class="profile-meta__term">Role</dt><dd class="profile-meta__value" data-cms="member.role">{E(m['role'])}</dd></div>
          <div class="profile-meta__row"><dt class="profile-meta__term">Team</dt><dd class="profile-meta__value" data-cms="member.team">{E(m['team'])}</dd></div>
        </dl>
      </aside>
      <div class="profile__body">
        <p class="profile__summary" data-cms="member.bio_short">{E(m['bio_short'])}</p>
        <div class="profile__text">{bio_html}{ph}{quote}</div>
        <section class="profile-creds profile-creds--first" aria-label="Expertise and professional profiles">
          {row('expertise', 'Areas of expertise', 'Crop, research topic or focus area')}
          <div class="profile-creds__row"><h2 class="profile-creds__title">Professional profiles</h2><ul class="profile-links" role="list">{links}</ul></div>
        </section>
        <section class="profile-creds" aria-label="Credentials">
          {''.join(row(*c) for c in CREDS)}
        </section>
        {note}
      </div>
    </div>
  </article>

  <section class="section profile-more" aria-labelledby="more-title">
    <div class="container">
      {label_rule('Our People')}
      <div class="profile-more__head">
        <h2 class="heading-2-light" id="more-title" data-anim="lines">More of the team</h2>
        <a class="go-link" href="/team"><span class="go-link__text">The whole team</span><span class="go-link__circle">{GO_ARROW}</span></a>
      </div>
      <ul class="profile-more__grid" role="list" data-cms="member.more">{more}</ul>
    </div>
  </section>

{media_enquiry()}

</main>'''


# ---------- Webflow variants (tools/webflow-payload.py) ----------
# Collection Lists are created in Webflow where a slot div stands; the card chunks carry the card markup + CSS.
def slot(name, cls):
    # empty list with the grid classes: whtml creates their styles; the Collection List goes in its place
    return '<ul class="%s" role="list" data-wf-list="%s"></ul>' % (cls, name)


def webflow_team_body(data):
    body = team_body(data)
    import re
    body = re.sub(r'<ul class="team-grid" role="list" data-anim="stagger" data-cms="team.vertical_leads">.*?</ul>', slot('leads', 'team-grid'), body, flags=re.S)
    for d in DEPS:
        body = re.sub(r'<ul class="team-grid team-grid--pane" role="list" data-cms="team.departments.%s">.*?</ul>' % d.lower(), slot(d.lower(), 'team-grid team-grid--pane'), body, flags=re.S)
    return body


def webflow_member_template(data):
    """Template page body: every optional element present (Webflow hides elements bound to empty fields);
    credential rows carry value + placeholder (global CSS shows the placeholder when the value is empty)."""
    import re
    m = dict(next(x for x in data['members'] if x['slug'] == 'dr-shamal-mohammed'))
    m.update(bio_placeholder='Bio placeholder', note=m['note'] or 'Note', quote=m['quote'] or 'Quote',
             expertise='Expertise', education='Education', certifications='Certifications', awards='Awards', publications='Publications',
             linkedin='#', researchgate='#', google_scholar='#')
    body = member_body(data, m)
    for key, title, ph in [('expertise', 'Areas of expertise', 'Crop, research topic or focus area')] + CREDS:
        body = body.replace('<div class="profile-creds__value" data-cms="member.%s">%s</div>' % (key, m[key]),
                            '<div class="profile-creds__value" data-cms="member.%s">%s</div><p class="profile-creds__value profile__placeholder">%s</p>' % (key, m[key], ph))
    body = re.sub(r'<ul class="profile-more__grid" role="list" data-cms="member.more">.*?</ul>', slot('more', 'profile-more__grid'), body, flags=re.S)
    return body
