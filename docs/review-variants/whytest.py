"""Analytical Services 'Why test' (#sv-challenge): six causes grouped by the three kinds the lead names (nutrient, water, biological), each group with a photo (owner 2026-12-18). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
G=[('ivp/img/hd/rd_lt_i_soil.webp','A researcher filtering a soil sample in the laboratory','Nutrients and salts',[('01','Nutrient deficiency'),('02','Salinity')]),
   ('ivp/img/hd/s_irrig.webp','Checking drip-irrigated crop rows in the field','Water and plant stress',[('03','Water stress'),('04','Physiological disorder')]),
   ('ivp/img/lt_i_mol.webp','A scientist pipetting samples for laboratory analysis','Biological',[('05','Fungal, bacterial or viral infection'),('06','Nematode pressure')])]
NEW='<div class="wt_grid">'+''.join('<article class="wt_card" data-reveal><div class="wt_ph"><img src="%s" alt="%s" loading="lazy"></div><span class="wt_lab">%s</span><ol class="wt_list">%s</ol></article>'%(src,alt,lab,''.join('<li><b>%s</b><h3>%s</h3></li>'%it for it in items)) for src,alt,lab,items in G)+'</div>'
i=s.find('id="sv-challenge"');a=s.find('<ol class="fw_cols"',i);b=s.find('</ol>',a)+5
if a>0 and a<s.find('</section>',i): s=s[:a]+NEW+s[b:]
CSS='''<style id="whyTestCss">
#sv-challenge .wt_grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,2.4vw,32px)}
#sv-challenge .wt_card{display:flex;flex-direction:column;min-width:0}
#sv-challenge .wt_ph{position:relative;aspect-ratio:4/3;overflow:hidden;background:#e9eaea;border-top:3px solid var(--io)}
#sv-challenge .wt_ph img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
#sv-challenge .wt_card:hover .wt_ph img{transform:scale(1.04)}
#sv-challenge .wt_lab{margin-top:22px!important;display:block;font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink)}
#sv-challenge .wt_list{list-style:none;margin:14px 0 0;padding:0;border-top:1px solid var(--line,rgba(89,84,83,.18))}
#sv-challenge .wt_list li{display:grid;grid-template-columns:36px minmax(0,1fr);align-items:baseline;padding:16px 0;border-bottom:1px solid var(--line,rgba(89,84,83,.18))}
#sv-challenge .wt_list b{font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io);font-variant-numeric:tabular-nums}
#sv-challenge .wt_list h3{margin:0!important;font-size:clamp(1.125rem,1.5vw,1.375rem);font-weight:300;line-height:1.25;letter-spacing:-.015em;color:var(--charcoal)}
@media (max-width:900px){#sv-challenge .wt_grid{grid-template-columns:minmax(0,1fr);gap:48px}#sv-challenge .wt_ph{aspect-ratio:16/9}}
</style>'''
s=re.sub(r'<style id="whyTestCss">.*?</style>','',s,flags=re.S).replace('</head>',CSS+'</head>',1)
open(P,'w').write(s);print('ok',s.count('wt_card'))
