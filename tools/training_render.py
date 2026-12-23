"""Course detail page (/courses/<slug>), rendered from src/data/courses.json. Mirrors the Webflow CMS template of the
collection "Courses": text blocks are Rich Text fields, trainers a multi-reference to "Trainers", the cards at the end a
Collection List of all courses (motion.js keeps three and fills previous / next). Layout: Figma 316:17713; motion: prototype.
"""
import re
from academy_render import E, svg, card, _ARROW

PLUS = '<path d="M8 2.5v11M2.5 8h11" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'


def ps(items):
    return ''.join('<p>%s</p>' % E(p) for p in items)


def ls(tag, items):
    return '<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % E(x) for x in items), tag)


def rich(cls, key, inner, rise=True):
    return '<div class="training-text%s"%s data-cms="course.%s">%s</div>' % (' ' + cls if cls else '', ' data-anim="rise"' if rise else '', key, inner)


def fact(name, key, value):
    return '<div class="training-facts__item"><dt class="training-label">%s</dt><dd class="training-facts__value" data-cms="course.%s">%s</dd></div>' % (name, key, E(value))


def section(title, body, first=False):
    head = '<h2 class="training-section__title" data-anim="words">%s</h2>' % title if title else ''
    return '<section class="training-section%s">%s%s</section>' % (' training-section--first' if first else '', head, body)


def trainer(t):
    photo = '<img class="trainer-card__photo" src="%s" width="1080" height="1620" alt="" loading="lazy" data-cms="trainer.photo">' % t['photo'] if t['photo'] else ''
    name = '<p class="trainer-card__name" data-cms="trainer.name">%s</p>' % E(t['name']) if t['name'] else ''
    return ('<li class="trainer-card"><div class="trainer-card__media"><img class="trainer-card__mark" src="/assets/brand/io-mark.svg" width="28" height="21" alt="" loading="lazy">%s</div>'
            '<div class="trainer-card__text">%s<p class="trainer-card__role" data-cms="trainer.role">%s</p><p class="trainer-card__focus" data-cms="trainer.focus">%s</p></div></li>') % (photo, name, E(t['role']), E(t['focus']))


def field(name, label, extra='', tag='input'):
    box = ('<textarea class="training-form__input training-form__input--area" id="request-%s" name="%s"%s></textarea>' if tag == 'textarea'
           else '<input class="training-form__input" id="request-%s" name="%s"%s>') % (name, name, extra)
    return '<div class="training-form__field"><label class="training-label" for="request-%s">%s</label>%s</div>' % (name, label, box)


FORM = ('<form class="training-form" data-anim="request-form" data-endpoint="" novalidate>'
        + field('first-name', 'First name', ' type="text" autocomplete="given-name" required')
        + field('last-name', 'Last name', ' type="text" autocomplete="family-name" required')
        + field('email', 'Email', ' type="email" autocomplete="email" required')
        + field('organisation', 'Organisation', ' type="text" autocomplete="organization"')
        + field('message', 'How can we help?', '', 'textarea')
        + '<label class="training-form__consent"><input class="training-form__check" type="checkbox" name="consent" required><span class="training-form__consent-text">I agree that Innovation Oasis may contact me about this course.</span></label>'
        + '<button class="button button--primary training-form__submit" type="submit"><span class="button__label">Request information</span>' + svg('button__icon', _ARROW) + '</button>'
        + '<p class="training-form__status" role="status" aria-live="polite"></p></form>')


def body(data, c, form=FORM):
    d = c['detail']
    cs = sorted(data['courses'], key=lambda x: x['order'])
    partner = '<div class="training-brand__times" aria-hidden="true">×</div><img class="training-brand__partner" src="%s" width="110" height="46" alt="Delphy" data-cms="course.partner_logo">' % c['partner_logo'] if c['partner_logo'] else ''
    faq = ''.join('<h3>%s</h3><p>%s</p>' % (E(q['q']), E(q['a'])) for q in d['faq'])
    return f'''<main class="page" id="main" data-anim="training">

  <section class="section training" data-cms="course" data-track="{E(c['track'])}">
    <div class="container training__inner">
      <header class="training-head">
        <ol class="breadcrumb" role="list" aria-label="Breadcrumb">
          <li class="breadcrumb__item"><a class="breadcrumb__link" href="/io-academy">iO Academy</a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><a class="breadcrumb__link" href="/io-academy">Training</a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><div class="breadcrumb__current" aria-current="page" data-cms="course.topic">{E(c['topic'])}</div></li>
        </ol>
        <div class="training-brand{' training-brand--partner' if c['partner_logo'] else ''}"><img class="training-brand__mark" src="/assets/brand/io-mark.svg" width="62" height="46" alt="iO">{partner}<p class="training-brand__tagline{' training-brand__tagline--partner' if c['partner_logo'] else ''}" data-cms="course.tagline">{E(d['tagline'])}</p></div>
        <h1 class="training-head__title" data-anim="words-load" data-cms="course.name">{E(c['name'])}</h1>
        <p class="training-head__lead" data-anim="rise" data-cms="course.excerpt">{E(c['excerpt'])}</p>
      </header>
      <div class="training__overview">
        <dl class="training-facts" data-anim="rise">{fact('Training type', 'format', c['format'])}{fact('Duration', 'duration', d['duration'])}{fact('Target audience', 'audience', d['audience'])}{fact('Prior education', 'prior_education', d['prior'])}{fact('Language', 'language', d['language'])}{fact('Investment', 'investment', d['investment'])}</dl>
        <figure class="training__photo"><img class="training__img" src="{c['photo']}" width="{c['photo_size'][0]}" height="{c['photo_size'][1]}" alt="{E(c['alt'])}" fetchpriority="high" data-cms="course.photo"></figure>
      </div>
      <div class="training__layout">
        <div class="training__main">
          {section('', rich('training-text--wide', 'introduction', ps(d['intro'])) + '<blockquote class="training-quote" data-anim="rise"><p class="training-quote__text" data-cms="course.quote">%s</p><p class="training-quote__cite" data-cms="course.quote_by">%s</p></blockquote>' % (E(d['quote']), E(d['quote_by'])), True)}
          {section('What do you learn?', rich('', 'learn', ps(d['learn'])))}
          {section('Planning', '<p class="training-section__text" data-anim="rise" data-cms="course.intake">%s</p>' % E(d['intake']) + rich('training-text--chips', 'sessions', ls('ul', d['sessions'])) + '<dl class="training-when" data-anim="rise"><div class="training-when__item"><dt class="training-when__term">Time</dt><dd class="training-when__value" data-cms="course.time">%s</dd></div><div class="training-when__item"><dt class="training-when__term">Place</dt><dd class="training-when__value" data-cms="course.place">%s</dd></div></dl>' % (E(d['time']), E(d['place'])))}
          {section('Content', rich('training-text--steps', 'content', ls('ol', d['content'])))}
          {section('How does it work?', rich('', 'how', ps(d['how'])))}
          {section('The result', rich('training-text--steps', 'result', ls('ol', d['result'])) + '<p class="training-section__text" data-anim="rise">Key concepts you will master:</p>' + rich('training-text--chips training-text--outline', 'concepts', ls('ul', d['concepts'])))}
          {section('Your trainers', '<ul class="training-trainers" role="list" data-cms-list="trainers">%s</ul>' % ''.join(trainer(t) for t in d['trainers']))}
          {section('Questions', '<div class="training-text training-text--faq" data-anim="faq" data-cms="course.questions">%s</div>' % faq + '<p class="training-section__note" data-cms="course.note">Sample course shown for structure and tone. Dates, fees and session plans to be supplied by the iO Academy.</p>')}
        </div>
        <aside class="training__side" id="request">
          <div class="training-request">
            <h2 class="training-request__title">Request information</h2>
            <div class="training-request__summary"><p class="training-request__price" data-cms="course.price">{E(d['price'])}</p><div class="training-request__meta"><div data-cms="course.format">{E(c['format'])}</div><div>·</div><div data-cms="course.duration">{E(d['duration'])}</div></div></div>
            {form}
          </div>
        </aside>
      </div>
      <nav class="training-pager" aria-label="More courses">
        <a class="training-pager__link" href="/io-academy"><div class="training-label">Previous course</div><div class="training-pager__title">Previous course title</div></a>
        <a class="training-pager__link training-pager__link--next" href="/io-academy"><div class="training-label">Next course</div><div class="training-pager__title">Next course title</div></a>
      </nav>
    </div>
  </section>

  <section class="section training-ask" aria-labelledby="ask-title" data-track="{E(c['track'])}">
    <div class="container training-ask__layout">
      <h2 class="training-ask__title" id="ask-title" data-anim="words" data-cms="academy.ask.title">Do you have a question?</h2>
      <div class="training-ask__side" data-anim="rise">
        <p class="training-ask__text" data-cms="academy.ask.text">Write to the iO Academy team. We can plan a private cohort for your company, farm or entity, in English or Arabic.</p>
        <a class="button button--primary" href="#request" data-cms="academy.ask.cta"><span class="button__label">Request information</span>{svg('button__icon', _ARROW)}</a>
      </div>
    </div>
  </section>

  <section class="section training-related" aria-labelledby="related-title">
    <div class="container training-related__inner">
      <div class="training-related__head">
        <h2 class="training-ask__title" id="related-title" data-anim="words" data-cms="academy.related.title">More from the Academy</h2>
        <a class="text-link training-related__all" href="/io-academy" data-cms="academy.related.cta"><span class="text-link__label">All courses</span>{svg('text-link__icon', _ARROW)}</a>
      </div>
      <ul class="course-list" role="list" data-cms-list="related">{''.join(card(x) for x in cs)}</ul>
    </div>
  </section>

</main>'''


# ---------- Webflow variant: partner course with every optional element, empty lists, form built as DOM elements ----------
def webflow_body(data):
    c = next(x for x in data['courses'] if x['partner_logo'] and x['hero_order'])
    b = body(data, c, re.sub(r'<(/?)(form|input|textarea|button|label)\b', r'<\1div', re.sub(r'(<(?:input)[^>]*>)', r'\1</input>', FORM)))
    return re.sub(r'(<ul class="[^"]*" role="list" data-cms-list="[^"]*">).*?</ul>(?=\s*</(?:div|section)>)', r'\1</ul>', b, flags=re.S)


def webflow_items(data):
    t = next(x for c in data['courses'] for x in c['detail']['trainers'] if x['photo'])
    return {'trainer': trainer(t)}
