D='/tmp/claude-0/s/990018478509/scratchpad/vars/rt-seed/'
import os
arr='<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I={'Plant-Disease Diagnosis':'Identify fungal, bacterial, viral and nematode-related causes of crop-health problems.',
'Pathogen Isolation and Microscopy':'Isolate, culture and examine pathogens from affected plant tissues.',
'Molecular Pathogen Detection':'Use PCR, qPCR and ELISA methods for sensitive detection and quantification of relevant pathogens.',
'Seed-Health Testing':'Screen seed lots for viral, bacterial, fungal and nematode contamination, helping prevent disease introduction and transmission.',
'Resistance Screening':'Evaluate crop material for susceptibility or resistance under controlled and relevant conditions.',
'Plant-Pathogen Interactions':'Study how infection develops and how plant defence mechanisms respond.',
'Disease Monitoring':'Track pathogens and crop-health risks over time to support better management and biosecurity.',
'Soil Microbial and Soil-Borne Pathogen Analysis':'Investigate microorganisms and disease risks associated with the root environment.'}
order=list(I)
head=('<span class="c_eyebrow sd_eb" data-reveal>Protecting crop performance</span>'
 '<div class="sd_head"><h2 class="x_h2" data-reveal>Detect earlier. Understand better. Build resilience.</h2>'
 '<div class="sd_body"><p class="x_body" data-reveal>Plant health is integral to breeding and crop development.</p>'
 '<p class="x_body" data-reveal>A high-performing variety must not only tolerate environmental stresses. The variety must also maintain health, quality and productivity when exposed to pathogens and production risks.</p>'
 '<p class="x_body" data-reveal><span class="x_iO">iO</span>’s crop-health and molecular laboratories support disease diagnosis, pathogen detection, resistance screening, seed-health testing and the study of plant-pathogen interactions.</p></div></div>')
steps=['Parent and germplasm selection','Resistance-trait discovery','Candidate-line screening','Healthy seed production','Varietal advancement','Commercial-variety recommendations','Biosecurity and production planning']
path=('<div class="sd_path"><div class="sd_pathTop"><span class="rt_lab">Plant health within the breeding pathway: plant-health evidence supports</span>'
 '<a href="svc-analytical-services.html" class="s_textLink">Explore Analytical Services '+arr+'</a></div>'
 '<ol class="sd_rail">'+''.join(f'<li>{t}</li>' for t in steps)+'</ol></div>')
def li(t,n=None): return f'<li>{f"<span class=sd_n>{n:02d}</span>" if n else ""}<strong>{t}</strong><span class="sd_d">{I[t]}</span></li>'.replace('class=sd_n','class="sd_n"')
def fig(src,alt,cls): return f'<figure class="{cls}"><img src="{src}" alt="{alt}" loading="lazy" decoding="async"></figure>'
A=('<div class="sd sdA">'+head+'<div class="sdA_row">'+fig('ivp/img/hd/s_index.webp','A researcher examining a sample under a microscope in an iO laboratory','sdA_img')+
   '<ul class="sdA_list">'+''.join(li(t) for t in order)+'</ul></div>'+path+'</div>')
groups=[('Detect earlier.',['Plant-Disease Diagnosis','Molecular Pathogen Detection','Disease Monitoring'],'ivp/img/lt_i_mol.webp','A researcher pipetting samples for molecular testing in an iO laboratory'),
 ('Understand better.',['Pathogen Isolation and Microscopy','Plant-Pathogen Interactions','Soil Microbial and Soil-Borne Pathogen Analysis'],'ivp/img/hd/rd_lt_l_mol.webp','Researchers at work in an iO molecular laboratory'),
 ('Build resilience.',['Resistance Screening','Seed-Health Testing'],'ivp/img/inc_chamber.webp','A researcher checking young plants inside a controlled growth chamber')]
B=('<div class="sd sdB">'+head+'<div class="sdB_cols">'+''.join(
   f'<div class="sdB_col">{fig(src,alt,"sdB_img")}<h3><span>{k+1:02d}</span>{g}</h3><ul class="sdB_list">'+''.join(li(t) for t in its)+'</ul></div>'
   for k,(g,its,src,alt) in enumerate(groups))+'</div>'+path+'</div>')
C=('<div class="sd sdC">'+head+fig('ivp/img/hd/s_quality.webp','The seed development laboratory at Innovation Oasis','sdC_img')+
   '<ol class="sdC_list">'+''.join(li(t,k+1) for k,t in enumerate(order))+'</ol>'+path+'</div>')
base='''{o} .sd_eb{{display:block;margin:0 0 18px}}
{o} .sd_head{{display:flex;justify-content:space-between;align-items:flex-start;gap:clamp(32px,4vw,64px)}}
{o} .sd_head .x_h2{{margin:0;max-width:13em;text-wrap:balance}}
{o} .sd_body{{flex:0 1 640px;min-width:0;max-width:640px}}
{o} .sd_body .x_body{{margin:0;max-width:none;text-wrap:pretty}}
{o} .sd_body .x_body+.x_body{{margin-top:14px}}
{o} .sd_path{{margin-top:clamp(40px,4.4vw,64px);padding-top:28px;border-top:1px solid var(--line,rgba(89,84,83,.16))}}
{o} .sd_pathTop{{display:flex;justify-content:space-between;align-items:baseline;gap:24px;margin-bottom:28px}}
{o} .sd_pathTop .rt_lab{{margin:0}}
{o} .sd_rail{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border-top:1px solid rgba(60,167,210,.55)}}
{o} .sd_rail li{{position:relative;padding:20px 20px 0 0;font-size:.9375rem;line-height:1.45;color:var(--charcoal,#595453);text-wrap:balance}}
{o} .sd_rail li::before{{content:"";position:absolute;left:0;top:-5px;width:9px;height:9px;border-radius:50%;background:#fff;border:1px solid var(--io,#3ca7d2);box-sizing:border-box}}
{o} .sd_rail li:last-child::before{{background:var(--io-ink,#1a6f96);border-color:var(--io-ink,#1a6f96)}}
{o} figure{{margin:0}}
{o} figure img{{display:block;width:100%;height:100%;object-fit:cover}}
{o} strong{{display:block;font-family:"Readex Pro",Arial,sans-serif;font-weight:400;font-size:clamp(1.0625rem,1.2vw,1.1875rem);line-height:1.3;color:var(--charcoal,#595453)}}
{o} .sd_d{{display:block;margin-top:8px;font-size:var(--fs-body,1rem);line-height:1.55;color:var(--charcoal,#595453);text-wrap:pretty}}
{o} ul,{o} ol{{list-style:none;margin:0;padding:0}}
@media(min-width:1280px){{{o} .sd_body{{flex:none;width:640px}}{o} .sd_body .x_body:nth-child(n+2),{o} .sd_body .x_body:nth-child(n+2) *{{text-align:justify!important;text-align-last:justify!important;hyphens:none;text-wrap:wrap!important}}}}
@media(max-width:1199px){{{o} .sd_rail{{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:28px;border-top:0}}{o} .sd_rail li{{border-top:1px solid rgba(60,167,210,.55)}}}}
@media(max-width:900px){{{o} .sd_head{{flex-direction:column;gap:18px}}{o} .sd_body{{flex:none;max-width:none}}{o} .sd_pathTop{{flex-direction:column;gap:12px}}}}
@media(max-width:560px){{{o} .sd_rail{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
'''
def css(o,extra): return base.format(o=o)+extra.replace('{o}',o)
Acss=css('#rt-seed .pbv[data-opt="A"]','''{o} .sdA_row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);justify-content:space-between;column-gap:clamp(40px,5vw,80px);margin-top:clamp(40px,4.4vw,64px)}
{o} .sdA_img{position:relative;min-height:360px;overflow:hidden}
{o} .sdA_img img{position:absolute;inset:0;object-position:60% 50%}
{o} .sdA_list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(24px,2.4vw,36px)}
{o} .sdA_list li{padding:20px 0 24px;border-top:1px solid var(--line,rgba(89,84,83,.16))}
{o} .sdA_list li:nth-child(-n+2){border-top-color:var(--io,#3ca7d2)}
@media(max-width:900px){{o} .sdA_row{grid-template-columns:1fr;row-gap:28px}{o} .sdA_img{min-height:0;aspect-ratio:3 / 2}}
@media(max-width:560px){{o} .sdA_list{grid-template-columns:1fr}{o} .sdA_list li:nth-child(2){border-top-color:var(--line,rgba(89,84,83,.16))}}
''')
Bcss=css('#rt-seed .pbv[data-opt="B"]','''{o} .sdB_cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:clamp(24px,2.4vw,36px);margin-top:clamp(40px,4.4vw,64px)}
{o} .sdB_img{aspect-ratio:4 / 3;overflow:hidden}
{o} .sdB_col h3{display:flex;align-items:baseline;gap:12px;margin:24px 0 4px;font-family:"Readex Pro",Arial,sans-serif;font-weight:300;font-size:clamp(1.5rem,2vw,2rem);line-height:1.15;letter-spacing:-.02em;color:var(--io-ink,#1a6f96)}
{o} .sdB_col h3 span{font-size:.75rem;letter-spacing:.12em;color:var(--io,#3ca7d2);font-weight:500}
{o} .sdB_list li{padding:18px 0 20px;border-top:1px solid var(--line,rgba(89,84,83,.16))}
{o} .sdB_list li:first-child{border-top:0}
@media(max-width:900px){{o} .sdB_cols{grid-template-columns:1fr;row-gap:44px}{o} .sdB_img{aspect-ratio:3 / 2}}
''')
Ccss=css('#rt-seed .pbv[data-opt="C"]','''{o} .sdC_img{margin-top:clamp(40px,4.4vw,64px);aspect-ratio:21 / 8;overflow:hidden}
{o} .sdC_img img{object-position:50% 40%}
{o} .sdC_list{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));column-gap:clamp(24px,2.4vw,36px);margin-top:clamp(32px,3.2vw,48px)}
{o} .sdC_list li{padding:20px 0 28px;border-top:1px solid var(--line,rgba(89,84,83,.16))}
{o} .sdC_list li:nth-child(-n+4){border-top-color:var(--io,#3ca7d2)}
{o} .sd_n{display:block;margin-bottom:14px;font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io,#3ca7d2)}
@media(max-width:1199px){{o} .sdC_list{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){{o} .sdC_img{aspect-ratio:3 / 2}}
@media(max-width:560px){{o} .sdC_list{grid-template-columns:1fr}}
''')
for f in ['C.js','A.js','B.js']:
    if os.path.exists(D+f): os.remove(D+f)
for k,v in {'A.html':A,'A.css':Acss,'B.html':B,'B.css':Bcss,'C.html':C,'C.css':Ccss}.items(): open(D+k,'w').write(v)
print('ok')
