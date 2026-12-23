import html
E=lambda s: html.escape(s, quote=True)
IO='<span class="brand-io">iO</span>'
ARROW='<svg class="button__icon" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TARROW=ARROW.replace('button__icon','text-link__icon')
IMG='/assets/img/talent/'
SIZE={'hero':(2000,1334),'why':(1500,1001),'ltd-training':(1400,821),'fif-workshop':(1400,933),'cs-post':(652,434),'l-farm':(1400,787),'l-field':(1400,787)}
def sz(n):
    if n in SIZE: return SIZE[n]
    if n.startswith(('i-','s-')): return (1600,1067)
    if n in ('p-school','inc-robot'): return (1400,933)
    return (1400,934)
def img(n, cls, alt, lazy=True, extra=''):
    w,h=sz(n)
    return f'<img class="{cls}" src="{IMG}{n}.webp" width="{w}" height="{h}" alt="{E(alt)}"{" loading=\"lazy\"" if lazy else ""}{extra}>'
def eyebrow(text, key, cls='', line=False):
    return f'<p class="eyebrow{cls}" data-cms="{key}">{"<span class=\"eyebrow__line\"></span>" if line else ""}<span class="eyebrow__text" data-anim="lines">{text}</span></p>'
def btn(label, href, key, cls=''):
    return f'<a class="button button--primary{cls}" href="{href}" data-cms="{key}"><span class="button__label">{label}</span>{ARROW}</a>'
def label(text, cls, key):
    return f'<p class="{cls}" data-cms="{key}">{text}</p>'
o=[]
a=o.append
# 1 hero
a(f'''<main class="page" id="main">
  <section class="talent-hero" data-anim="talent-hero">
    <div class="talent-hero__media">{img('hero','talent-hero__img','An iO scientist guiding a visitor through a growth chamber',False,' fetchpriority="high" data-cms="talent.hero.image"')}</div>
    <div class="container talent-hero__inner">
      <nav class="talent-hero__crumbs" aria-label="Breadcrumb">
        <ol class="breadcrumb breadcrumb--light" role="list">
          <li class="breadcrumb__item"><a class="breadcrumb__link" href="/io-academy">{IO} Academy</a></li>
          <li class="breadcrumb__item"><span class="breadcrumb__sep" aria-hidden="true">/</span><span class="breadcrumb__current" aria-current="page">Local Talent Development</span></li>
        </ol>
      </nav>
      <div class="talent-hero__main">
        {eyebrow('Local Talent Development','talent.hero.eyebrow',' eyebrow--light talent-hero__eyebrow')}
        <h1 class="talent-hero__title" data-anim="lines-load" data-cms="talent.hero.title">Building the next generation<br> of agrifood talent</h1>
        <p class="talent-hero__lead" data-anim="lines-load" data-cms="talent.hero.lead">{IO} creates practical learning and research opportunities that help young people develop the knowledge, skills and experience needed to contribute to the UAE’s future food system.</p>
      </div>
      <div class="talent-hero__side"><p class="talent-hero__intro" data-cms="talent.hero.intro">From school discovery visits and youth programs to internships, professional training and advanced research pathways, participants learn in an environment where science, technology and agriculture come together.</p>
        {btn('Enquire','/enquire','talent.hero.cta')}</div>
    </div>
  </section>''')
# 2 why
obj=[('Inspire','Introduce young people to the importance of agriculture, food security and environmental sustainability.'),('Equip','Build practical scientific, technical and problem-solving skills through hands-on learning.'),('Connect','Bring students and early-career talent into contact with scientists, agricultural specialists, technology teams and industry partners.'),('Progress','Create clearer pathways from education and training into research, technical and agrifood careers.')]
a(f'''  <section class="section talent-why">
    <div class="container talent-why__inner">
      <div class="talent-why__head">
        {eyebrow('Our purpose','talent.why.eyebrow','',True)}
        <p class="talent-why__statement" data-anim="scrub" data-cms="talent.why.statement">Developing the people behind <strong class="talent-why__accent">resilient food systems</strong></p>
      </div>
      <div class="talent-why__row">
        <div class="talent-why__media" data-anim="img-reveal">{img('why','talent-why__img','An iO scientist preparing a laboratory sample',True,' data-anim="parallax" data-anim-amount="6" data-cms="talent.why.image"')}</div>
        <div class="talent-why__body">
          <p class="talent-why__text" data-anim="lines" data-cms="talent.why.text">The future of agriculture requires more than new technologies and facilities. It requires people who can understand complex food, resource and environmental challenges and turn scientific knowledge into practical solutions.</p>
          <p class="talent-why__bridge" data-anim="lines" data-cms="talent.why.bridge">{IO} helps strengthen local capability by connecting education with real agricultural environments, applied research and emerging technologies.</p>
        </div>
      </div>
      <div class="talent-why__objectives">
        {label('Four Objectives','talent-label','talent.why.objectives_label')}
        <ul class="talent-objectives" role="list" data-cms-list="talent.objectives">'''
  + ''.join(f'<li class="talent-objective"><h3 class="talent-objective__title">{t}</h3><p class="talent-objective__text">{E(d)}</p></li>' for t,d in obj) +
'''</ul>
      </div>
    </div>
  </section>''')
# 3 pathway
gates=[('School students','Introduce agriculture, food production, sustainability and agritech through guided visits and practical activities.','Relevant programs',[('School Discovery Programme','#talent-school'),('School visits','#talent-school'),('Introductory laboratory and farm demonstrations',None)],'p-school'),
('Teenagers and youth participants','Build foundational skills through structured, hands-on programs focused on food, agriculture, science and environmental challenges.','Relevant programs',[('MUSTADEEM','#talent-youth'),('Youth workshops',None)],'p-youth'),
('University students and recent graduates','Apply academic knowledge through internships, laboratory placements, field research and project-based work.','Relevant programs',[('Future Innovators',None),('Practical placements','#talent-interns'),('Graduation projects',None),('University research collaboration','#talent-partners')],'p-uni'),
('Emerging professionals and technical talent','Develop skills in modern agricultural technologies, laboratory methods, research operations and technical delivery.','Relevant programs',[('Specialist training','/io-academy')],'p-pro'),
('Doctoral and postdoctoral researchers','Contribute to long-term scientific programs addressing strategic UAE agrifood priorities.','Potential pathways',[('Joint doctoral research','#talent-research'),('Postdoctoral research','#talent-research'),(f'University and {IO} co-supervision',None),('Applied research fellowships',None)],'p-phd')]
galts=['School students','Teenagers and youth participants','University students and recent graduates','Emerging professionals and technical talent','Doctoral and postdoctoral researchers']
def prog(t,h):
    return f'<li class="talent-programs__item"><a class="talent-programs__link" href="{h}">{t}</a></li>' if h else f'<li class="talent-programs__item">{t}</li>'
a(f'''  <section class="section talent-path" id="talent-path" data-anim="talent-path">
    <div class="container talent-path__inner">
      <div class="talent-path__side">
        {eyebrow('From discovery to expertise','talent.path.eyebrow')}
        <h2 class="heading-2 heading-2--thin talent-path__title" data-anim="lines" data-cms="talent.path.title">A pathway for every stage of learning</h2>
        <div class="talent-path__photos" data-anim="img-reveal">'''
  + ''.join(img(g[4],'talent-path__img'+(' is-active' if i==0 else ''),galts[i],i>0) for i,g in enumerate(gates)) +
'''</div>
      </div>
      <ol class="talent-gates" role="list" data-cms-list="talent.gates">
        <li class="talent-gates__rail" aria-hidden="true"></li><li class="talent-gates__fill" aria-hidden="true"></li>'''
  + ''.join(f'''<li class="talent-gate"><div class="talent-gate__dot" aria-hidden="true"></div><div class="talent-gate__body"><p class="talent-gate__num">0{i+1}</p><h3 class="talent-gate__title">{t}</h3><p class="talent-gate__text">{E(d)}</p><div class="talent-programs"><p class="talent-programs__label">{lab}</p><ul class="talent-programs__list" role="list">{''.join(prog(x,h) for x,h in ps)}</ul></div></div></li>''' for i,(t,d,lab,ps,_) in enumerate(gates)) +
'''</ol>
    </div>
  </section>''')
open('/tmp/claude-0/s/445725073143/scratchpad/lt/part1.html','w').write('\n'.join(o)+'\n')
print(len('\n'.join(o)))
o=[]; a=o.append
def head(ey, key, title, texts, cls=''):
    t=''.join(f'<p class="talent-head__text" data-anim="lines" data-cms="{key}.text">{x}</p>' for x in texts)
    side=f'<div class="talent-head__side">{t}</div>' if texts else ''
    ey_html=eyebrow(ey,key+'.eyebrow',' talent-head__eyebrow') if ey else ''
    return f'''<div class="talent-head{cls}">
        {ey_html}<h2 class="heading-2 heading-2--thin talent-head__title" data-anim="lines" data-cms="{key}.title">{title}</h2>
        {side}
      </div>'''
# 4 school
visits=[('s-io','Innovation Oasis','Explore how science and agritech are used to improve crops, manage resources and test agricultural solutions.'),('s-farm','Al Foah Farm','Experience sustainable farming in a real operating environment and understand how crops are grown under UAE conditions.'),('s-pack','Packhouse','See how fresh produce is received, sorted, handled and packaged using modern technology.')]
outc=['How food is produced and prepared for market','Why agriculture matters to the UAE','How technology supports modern farming','The importance of water and resource efficiency','Potential careers in science, agriculture and sustainability']
def numlist(items, cls=''):
    return f'<ol class="talent-numlist{cls}" role="list">' + ''.join(f'<li class="talent-numlist__item"><span class="talent-numlist__num">{i+1:02d}</span><span class="talent-numlist__text">{t}</span></li>' for i,t in enumerate(items)) + '</ol>'
a(f'''  <section class="section talent-school" id="talent-school">
    <div class="container talent-school__inner">
      {head('Discover agriculture','talent.school','See how food moves from farm to market',['The School Discovery Programme is a guided educational experience for students, generally aged 11 and above, introducing farming, food, technology and sustainability through visits to Silal facilities in Al Ain.'],' talent-head--near')}
      <ol class="talent-visits" role="list" data-cms-list="talent.visits">'''
  + ''.join(f'<li class="talent-visit"><div class="talent-visit__media" data-anim="img-reveal">{img(n,"talent-visit__img",t,True," data-anim=\"parallax\" data-anim-amount=\"6\"")}</div><p class="talent-visit__num">0{i+1}</p><h3 class="talent-visit__title">{t}</h3><p class="talent-visit__text">{E(d)}</p></li>' for i,(n,t,d) in enumerate(visits)) +
f'''</ol>
      <div class="talent-split talent-split--flush">
        <div class="talent-split__side">{label('Learning Outcomes','talent-label','talent.school.outcomes_label')}<p class="talent-split__text" data-anim="lines">Students can develop a clearer understanding of:</p></div>
        {numlist(outc,' talent-numlist--single')}
      </div>
      <div class="talent-cta talent-cta--near">{btn('Enquire about a school visit','/enquire','talent.school.cta')}</div>
    </div>
  </section>''')
# 5 youth
skills=[('Research','Ask clear questions, gather evidence and document findings.'),('Problem-Solving','Break complex food and environmental challenges into manageable problems.'),('Teamwork','Work with peers and specialists to complete practical activities.'),('Critical Thinking','Compare evidence, evaluate possible solutions and explain conclusions.')]
a(f'''  <section class="section talent-youth" id="talent-youth">
    <div class="container talent-youth__inner">
      {head('Hands-on youth learning','talent.youth','Developing skills for environmental<br class="talent-br"> and food challenges',['MUSTADEEM is a UAE youth-training program focused on sustainability, agriculture and environmental science. It gives teenagers aged 13 to 16 practical experience in addressing environmental and food-system challenges through science and technology.','The program was launched by the Ministry of Climate Change and Environment with participating partners including Silal in 2025.'])}
      <div class="talent-youth__skills">
        {label('Skills Developed','talent-label','talent.youth.skills_label')}
        <ol class="talent-skills" role="list" data-cms-list="talent.skills">'''
  + ''.join(f'<li class="talent-skill"><h3 class="talent-skill__title" data-anim="lines">{t}</h3><p class="talent-skill__text" data-anim="lines">{E(d)}</p></li>' for t,d in skills) +
f'''</ol>
      </div>
      <div class="talent-cta">{btn('Explore youth programs','/enquire','talent.youth.cta')}</div>
    </div>
  </section>''')
# 6 interns
areas=['Soil and Water Science','Molecular Biology','Crop and Plant Health','Crop Trials and Field Research','Agricultural Technology','Research Data and Reporting']
aimg=['i-soil','i-mol','i-crop','i-trial','i-tech','i-data']
TAB_ARROW='<svg class="talent-tab__icon" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
adesc=['The Soil and Water Laboratory is operated with the involvement of UAE National talent and interns from leading universities, supporting hands-on training in soil science, water management and agricultural sustainability.','','','','','']
achips=[['Sample preparation','Laboratory testing','Soil-health research','Irrigation-water assessment','Data recording and quality controls'],['Molecular laboratory methods','PCR and diagnostic workflows','Plant genetics','Pathogen detection','Research documentation'],['Plant-disease assessment','Crop-health monitoring','Seed-health testing','Diagnostic sampling','Trial observation'],['Crop measurements','Variety assessment','Treatment comparisons','Data collection','Greenhouse, nethouse and field activities'],['Sensors and monitoring','Robotics and automation','Technology trials','Data analysis','Pilot support'],['Data entry and quality checks','Literature review','Results consolidation','Technical reporting','Research presentations']]
chips0=['Sample preparation','Laboratory testing','Soil-health research','Irrigation-water assessment','Data recording and quality controls']
gain=[('Real research environments','Practical experience in real research environments','p-uni'),('Laboratory, greenhouse and field methods','Exposure to laboratory, greenhouse and field methods','l-green'),('Supervision and mentorship','Structured supervision and mentorship from relevant specialists','s-io'),('Scientific procedures','Experience working within scientific procedures','l-mol'),('Quality, safety and documentation','Understanding of research quality, safety and documentation','l-post'),('Agrifood career pathways','Stronger awareness of agrifood career pathways','p-pro'),('A defined learning output','A defined project, presentation or learning output where appropriate','l-water')]
a(f'''  <section class="section talent-interns" id="talent-interns" data-anim="talent-areas">
    <div class="container talent-interns__inner">
      <div class="talent-areas">
        <div class="talent-areas__side">
          <div class="talent-areas__head">
            {eyebrow('Learn by doing','talent.interns.eyebrow')}
            <h2 class="heading-2 heading-2--thin talent-areas__title" data-anim="lines" data-cms="talent.interns.title">Turn academic learning into practical experience</h2>
            <p class="talent-areas__text" data-anim="lines">Internships give university students and recent graduates direct exposure to agricultural science, laboratory operations, field research and innovation projects.</p>
            <p class="talent-areas__text" data-anim="lines">Participants can work alongside {IO} specialists and contribute to real activities rather than observing from a distance.</p>
          </div>
          <div class="talent-tabs" role="tablist" aria-label="Potential placement areas">'''
  + ''.join(f'<a class="talent-tab" href="#" role="tab" id="talent-area-{i}" aria-controls="talent-stage" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-anim-text="{E(adesc[i])}" data-anim-chips="{E("|".join(achips[i]))}"><span class="talent-tab__label">{t}</span>{TAB_ARROW}</a>' for i,t in enumerate(areas)) +
f'''</div>
        </div>
        <div class="talent-stage" id="talent-stage" role="tabpanel" aria-labelledby="talent-area-0">'''
  + ''.join(img(n,'talent-stage__img'+(' is-active' if i==0 else ''),areas[i]) for i,n in enumerate(aimg)) +
f'''<div class="talent-stage__caption"><p class="talent-stage__label">Potential Placement Areas</p><p class="talent-stage__title" data-anim-role="title">Soil and Water Science</p><p class="talent-stage__text" data-anim-role="text">The Soil and Water Laboratory is operated with the involvement of UAE National talent and interns from leading universities, supporting hands-on training in soil science, water management and agricultural sustainability.</p><ul class="talent-stage__chips" role="list">'''
  + ''.join(f'<li class="talent-stage__chip">{c}</li>' for c in chips0) +
f'''</ul></div>
        </div>
      </div>
      <div class="talent-gain" data-anim="talent-gain">
        <h2 class="talent-gain__title" data-anim="lines" data-cms="talent.gain.title">What Participants Gain</h2>
        <div class="talent-gain__layout">
          <div class="talent-gain__media">'''
  + ''.join(img(n,'talent-gain__img'+(' is-active' if i==0 else ''),t) for i,(t,_,n) in enumerate(gain)) +
'''</div>
          <ol class="talent-gain__list" role="list" data-cms-list="talent.gain">'''
  + ''.join(f'<li class="talent-gain__item{" is-active" if i==0 else ""}"><p class="talent-gain__num">0{i+1}</p><h3 class="talent-gain__name">{t}</h3><p class="talent-gain__text">{d}</p></li>' for i,(t,d,_) in enumerate(gain)) +
'''</ol>
        </div>
      </div>
    </div>
  </section>''')
open('/tmp/claude-0/s/445725073143/scratchpad/lt/part2.html','w').write('\n'.join(o)+'\n')
print('p2',len('\n'.join(o)))
o=[]; a=o.append
learn=['Modern production systems','Precision agriculture','Sensors and agricultural data','Robotics and automation','Soil and water management','Controlled-environment agriculture','Crop health','Laboratory and analytical methods','Research and experimentation','Technology testing and validation']
aud=['Students','Graduates','Farmers and farm teams','Laboratory and technical staff','Early-career researchers','Technology and operations professionals']
def chips(items): return '<ul class="talent-chips" role="list">'+''.join(f'<li class="talent-chips__item">{c}</li>' for c in items)+'</ul>'
a(f'''  <section class="section talent-training">
    <div class="container talent-training__inner">
      {head('Technical and professional development','talent.training','Skills for the future of agriculture',[f'The {IO} Academy is intended to help people develop practical capabilities in modern agricultural technologies and production systems.','The Academy was launched in 2025 as part of the UAE’s wider food-security and sustainability ambitions and focuses on developing Emirati talent for emerging agricultural careers.'])}
      <div class="talent-training__layout">
        <div class="talent-training__media" data-anim="img-reveal">{img('ltd-training','talent-training__img','Emirati men in kanduras seated on orange sofas, listening during a session',True,' data-anim="parallax" data-anim-amount="6" data-cms="talent.training.image"')}</div>
        <div class="talent-training__body">
          <div class="talent-split talent-split--stack">
            <div class="talent-split__side">{label('Potential Learning Areas','talent-label','talent.training.areas_label')}</div>
            {numlist(learn)}
          </div>
          <div class="talent-split talent-split--stack">
            <div class="talent-split__side">{label('Target Audiences','talent-label','talent.training.audience_label')}<p class="talent-split__note">Subject to the approved operating model:</p></div>
            {chips(aud)}
          </div>
          <div class="talent-cta talent-cta--tight">{btn('Explore Trainings','/io-academy','talent.training.cta')}</div>
        </div>
      </div>
    </div>
  </section>''')
# 8 research
rows=[('Doctoral Research',f'A three- to four-year inter-institutional program could enable doctoral candidates to work under joint supervision from a participating university and {IO}, with part of the research conducted using {IO} facilities and operating environments.','Initial topic areas',['Soil-quality improvement','Gene-edited crops for UAE conditions','Robotics for UAE agriculture'],['An applied research question connected to UAE needs','Access to laboratories and agricultural environments','Academic and industry-linked supervision','Opportunities to generate publications, data and intellectual property','Stronger pathways between universities and agrifood industry']),
('Postdoctoral Research',f'Two- to three-year postdoctoral opportunities could bring specialist expertise and international research networks into priority {IO} programs.','Potential research areas',['Agronomy','Precision breeding','Soil health','Crop diversification'],['Leadership of defined research work packages','Access to field and laboratory infrastructure','Participation in multidisciplinary programs','Collaboration with academic and industry partners','Translation of research toward practical or commercial outcomes'])]
def dots(xs): return '<ul class="talent-dots" role="list">'+''.join(f'<li class="talent-dots__item">{x}</li>' for x in xs)+'</ul>'
CHEV=''
a(f'''  <section class="section talent-research" id="talent-research">
    <div class="container talent-research__inner">
      <div class="talent-paths" data-anim="talent-paths">
        <img class="talent-paths__mark" src="/assets/brand/io-mark.svg" width="255" height="188" alt="" aria-hidden="true" loading="lazy">
        <svg class="talent-paths__branch" aria-hidden="true"></svg>
        <div class="talent-paths__main">
          <p class="talent-paths__label">Advanced research pathways</p>
          <h2 class="talent-paths__title" data-anim="lines" data-cms="talent.research.title">Developing specialist scientific capability</h2>
          <p class="talent-paths__text" data-anim="lines">{IO}’s science strategy proposes longer-term pathways for doctoral and postdoctoral researchers to contribute to applied research addressing UAE agricultural priorities.</p>
          <a class="button talent-paths__button" href="/enquire" data-cms="talent.research.cta"><span class="button__label">Register interest in research opportunities</span>{ARROW}</a>
          <div class="talent-paths__status"><p class="talent-paths__status-label">Future pathway</p><p class="talent-paths__status-text">Doctoral and postdoctoral programs are being developed with prospective academic and research partners. Opportunities will be published once funding, supervision and program terms are confirmed.</p></div>
          <div class="talent-paths__node" aria-hidden="true"></div>
        </div>
        <ul class="talent-paths__list" role="list">'''
  + ''.join(f'''<li class="talent-paths__row{" is-open" if i==0 else ""}"><a class="talent-paths__toggle" href="#" role="button" aria-expanded="{"true" if i==0 else "false"}"><span class="talent-paths__name">{t}</span></a><div class="talent-paths__panel"><div class="talent-paths__panel-inner"><div class="talent-paths__group"><p class="talent-paths__group-label">Proposed model</p><p class="talent-paths__group-text">{m}</p></div><div class="talent-paths__group"><p class="talent-paths__group-label">{tl}</p>{dots(ts)}</div><div class="talent-paths__group"><p class="talent-paths__group-label">Potential Benefits</p>{dots(bs)}</div></div></div></li>''' for i,(t,m,tl,ts,bs) in enumerate(rows)) +
'''</ul>
      </div>
    </div>
  </section>''')
# 9 learning
gal=[('l-water','Soil and water laboratory'),('l-mol','Molecular laboratories'),('p-phd','Crop-health laboratory'),('l-post','Post-harvest laboratory'),('l-chamber','Growth chambers'),('l-green','Greenhouses and nethouses'),('l-field','Open-field trials'),('inc-robot','Agri-robotics and AI facilities'),('cs-post','Packhouse and supply-chain environments'),('l-farm','Operating farms')]
a(f'''  <section class="talent-learning" data-anim="talent-learning">
    <div class="talent-learning__pin">
      <div class="talent-learning__sticky">
        <div class="container talent-learning__head"><div class="talent-learning__intro">
          {eyebrow('A living learning environment','talent.learning.eyebrow')}
          <h2 class="heading-2 heading-2--thin talent-learning__title" data-anim="lines" data-cms="talent.learning.title">Education connected to real agricultural work</h2>
          <p class="talent-learning__text" data-anim="lines">{IO}’s value as a learning environment comes from the combination of scientific facilities, agricultural systems, technical specialists and active programs.</p>
        </div></div>
        <ul class="talent-learning__track" role="list" data-cms-list="talent.learning">'''
  + ''.join(f'<li class="talent-learning__item"><div class="talent-learning__media">{img(n,"talent-learning__img",t)}</div><p class="talent-learning__caption">{t}</p></li>' for n,t in gal) +
'''</ul>
      </div>
    </div>
  </section>''')
# 10 partners
groups=[('Schools',['Guided educational visits','Sustainability activities','Agritech demonstrations','Career-awareness sessions']),('Universities',['Internships and placements','Graduation projects','Joint supervision','Research collaboration','Doctoral and postdoctoral pathways','Laboratory and field exposure']),('Government and Youth Organizations',['National talent initiatives','Youth sustainability programs','Emerging-skills programs','Food-security and environmental education']),('Industry Partners',['Guest specialists','Technology demonstrations','Project sponsorship','Practical training','Career exposure','Research and challenge projects'])]
a(f'''  <section class="section talent-partners" id="talent-partners">
    <div class="container talent-partners__inner">
      {head('Developing talent together','talent.partners','Stronger pathways between<br class="talent-br"> education and industry',[f'{IO} can work with schools, universities, government organizations and industry partners to develop relevant learning and research opportunities.'])}
      <div class="talent-eco" role="img" aria-label="Local Talent Development at the centre, with four partner groups around it: schools, universities, government and youth organizations, industry partners">
        <div class="talent-eco__role">Schools</div><div class="talent-eco__role">Universities</div><div class="talent-eco__core">Local Talent Development</div><div class="talent-eco__role">Government and youth organizations</div><div class="talent-eco__role">Industry partners</div>
      </div>
      <div class="talent-groups">'''
  + ''.join(f'<div class="talent-group"><div class="talent-group__head"><p class="talent-group__num">0{i+1}</p><h3 class="talent-group__title">{t}</h3></div>{chips(cs)}</div>' for i,(t,cs) in enumerate(groups)) +
f'''</div>
      <div class="talent-cta">{btn('Develop a learning program with iO','/enquire','talent.partners.cta')}</div>
    </div>
  </section>''')
open('/tmp/claude-0/s/445725073143/scratchpad/lt/part3.html','w').write('\n'.join(o)+'\n')
print('p3',len('\n'.join(o)))
o=[]; a=o.append
stories=[('i-mol','Intern profiles','Internships and placements'),('p-uni','Cohort graduations','Future Innovators'),('i-trial','Student project highlights','Graduation projects'),('p-youth','MUSTADEEM activities','MUSTADEEM'),('p-school','School visits','School Discovery Programme'),('p-pro','Training milestones','iO Academy'),('p-phd','Researcher profiles','Advanced research pathways'),('l-post','University partnerships','University research collaboration'),('i-data','New course or placement announcements','iO Academy and placements')]
fields=['Participant or team','Practical activity','Skills developed','Output or achievement','Next step']
def prog_io(s): return s.replace('iO Academy',IO+' Academy')
a('''  <section class="section talent-stories" aria-label="Latest Talent Stories" data-anim="talent-stories">
    <div class="container talent-stories__inner">
      '''+head('Talent in action','talent.stories','Learning, research and achievement at iO',[])+'''
      <ol class="talent-stories__grid" role="list" data-cms-list="talent.stories">'''
  + ''.join(f'''<li class="talent-story"><div class="talent-story__media">{img(n,"talent-story__img","")}<p class="talent-story__status">Story to be published</p></div><div class="talent-story__body"><p class="talent-story__num">Story 0{i+1}</p><h3 class="talent-story__title">{t}</h3><p class="talent-story__program">{prog_io(p)}</p><a class="talent-story__toggle" href="#" role="button" aria-expanded="false"><span class="talent-story__plus" aria-hidden="true"></span>What every story covers</a><div class="talent-story__panel"><div class="talent-story__panel-inner"><dl class="talent-story__fields"><div class="talent-story__field"><dt class="talent-story__term">Program</dt><dd class="talent-story__value">{prog_io(p)}</dd></div>{"".join(f'<div class="talent-story__field"><dt class="talent-story__term">{f}</dt><dd class="talent-story__value talent-story__value--pending">To be added with the approved story</dd></div>' for f in fields)}</dl></div></div><a class="text-link talent-story__link" href="/news"><span class="text-link__label">View in the content library</span>{TARROW}</a></div></li>''' for i,(n,t,p) in enumerate(stories)) +
'''</ol>
    </div>
  </section>''')
a(f'''  <section class="section talent-join">
    <div class="container talent-join__inner">
      <div class="talent-join__main">
        <p class="talent-join__status"><span class="talent-join__dot" aria-hidden="true"></span>Build the future with {IO}</p>
        <p class="talent-join__title" data-anim="scrub" data-anim-from="rgba(255,255,255,.4)" data-cms="talent.join.title">Start a learning journey <strong class="talent-join__accent">in agrifood</strong></p>
        <p class="talent-join__text" data-cms="talent.join.text">Whether you are a student exploring agriculture, a graduate looking for practical experience, a researcher developing specialist expertise or an institution seeking an industry-connected program, {IO} can help identify the right opportunity.</p>
        <div class="talent-join__actions">
          <a class="button talent-join__button" href="/enquire" data-cms="talent.join.cta"><span class="button__label">Enquire</span>{ARROW}</a>
          <a class="text-link text-link--light" href="/io-academy" data-cms="talent.join.link"><span class="text-link__label">Explore trainings</span>{TARROW}</a>
        </div>
      </div>
      <div class="talent-join__media">{img('fif-workshop','talent-join__img','Participants at an iO workshop',True,' data-anim="parallax" data-anim-amount="6"')}</div>
    </div>
  </section>
</main>''')
open('/tmp/claude-0/s/445725073143/scratchpad/lt/part4.html','w').write('\n'.join(o)+'\n')
import os
d='/tmp/claude-0/s/445725073143/scratchpad/lt/'
open('/home/user/silal-io/src/pages/local-talent.body.html','w').write(''.join(open(d+f'part{i}.html').read() for i in range(1,5)))
print('ok')
