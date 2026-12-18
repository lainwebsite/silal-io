"""Analytical Services 'Why test' (#sv-challenge): one photo per cause, 6 photo cards (owner 2026-12-18: "tiap point ada imagenya"). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
ITEMS=[('01','Nutrient deficiency','ivp/img/hd/rd_lt_i_soil.webp','A researcher filtering a soil sample in the laboratory'),
 ('02','Salinity','ivp/img/hd/s_salt.webp','Greenhouses on dry desert land'),
 ('03','Water stress','img/svc/ios_probe.webp','A soil-moisture probe placed at the base of a plant'),
 ('04','Physiological disorder','img/coe/arc_leaf.webp','Close-up of crop leaves in a greenhouse'),
 ('05','Fungal, bacterial or viral infection','ivp/img/hd/scout_hd.webp','A scientist examining samples under a microscope'),
 ('06','Nematode pressure','ivp/img/chal_seed.webp','A young seedling in the soil, close to the root zone')]
NEW='<ol class="wt_grid">'+''.join('<li class="wt_card" data-reveal><div class="wt_ph"><img src="%s" alt="%s" loading="lazy"></div><div class="wt_t"><b>%s</b><h3>%s</h3></div></li>'%(src,alt,n,t) for n,t,src,alt in ITEMS)+'</ol>'
i=s.find('id="sv-challenge"');e=s.find('</section>',i)
for pat in [r'<ol class="fw_cols".*?</ol>',r'<div class="wt_grid">.*?</article></div>',r'<ol class="wt_grid">.*?</li></ol>']:
    m=re.search(pat,s[i:e],re.S)
    if m: s=s[:i+m.start()]+NEW+s[i+m.end():];break
CSS='''<style id="whyTestCss">
#sv-challenge .wt_grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:clamp(20px,2.4vw,32px);row-gap:clamp(40px,4.4vw,64px)}
#sv-challenge .wt_card{display:flex;flex-direction:column;min-width:0}
#sv-challenge .wt_ph{position:relative;aspect-ratio:4/3;overflow:hidden;background:#e9eaea;border-top:3px solid var(--io)}
#sv-challenge .wt_ph img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
#sv-challenge .wt_card:hover .wt_ph img{transform:scale(1.04)}
#sv-challenge .wt_t{display:flex;flex-direction:column;gap:10px;padding-top:22px}
#sv-challenge .wt_t b{font-family:var(--f-brand,"Readex Pro",sans-serif);font-size:clamp(2.5rem,3.4vw,3.25rem);font-weight:300;line-height:.9;letter-spacing:-.04em;color:var(--io);font-variant-numeric:tabular-nums}
#sv-challenge .wt_t h3{margin:0!important;padding-top:12px;border-top:1px solid var(--line,rgba(89,84,83,.18));font-size:clamp(1.25rem,1.7vw,1.5rem);font-weight:300;line-height:1.2;letter-spacing:-.015em;color:var(--charcoal)}
@media (max-width:1023px){#sv-challenge .wt_grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:600px){#sv-challenge .wt_grid{grid-template-columns:minmax(0,1fr);row-gap:36px}#sv-challenge .wt_ph{aspect-ratio:16/10}}
</style>'''
s=re.sub(r'<style id="whyTestCss">.*?</style>','',s,flags=re.S).replace('</head>',CSS+'</head>',1)
open(P,'w').write(s);print('cards',s.count('class="wt_card"'))
