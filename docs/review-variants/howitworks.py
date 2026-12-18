"""Analytical Services 'How it works' (#sv-process): the 7 steps use the Crop Diversification 'Our research model' sideways scroller (rt_hscroll, same markup, CSS and rtjs2 already on the page), one photo per step (owner 2026-12-18). Copy unchanged. Idempotent."""
import re,html
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
STEPS=[('Define the requirement','Tell IO what is being sampled, the crop, the question, the number of samples and the timing.','ivp/img/fif_soil.webp','A team discussing a soil and water analysis'),
('Confirm the analysis','IO confirms the tests, sample requirements, price, turnaround and reporting format.','ivp/img/hd/s_cond.webp','Two scientists working in the laboratory'),
('Collect and submit','Samples are collected, labelled, stored and transported following the guidance.','img/svc/pm_rows.webp','Crop rows in a field ready for sampling'),
('Receive and prepare','The laboratory logs, identifies, checks and prepares each sample.','ivp/img/hd/s_chem.webp','A laboratory bench where samples are prepared'),
('Analyse and review','Samples are tested using the agreed methods and quality-control procedures.','img/coe/arc_seq.webp','An analytical instrument in the laboratory'),
('Report','You receive the agreed reporting outputs.','ivp/img/hd/screen_hd.webp','Researchers reviewing plants and results'),
('Interpret and progress','Where included, IO explains findings and recommends next steps.','img/svc/pm_field.webp','A team discussing next steps in the field')]
n=len(STEPS)
cards=''.join('<li class="rt_sc" style="--p:%d%%"><div class="rt_scImg x_img x_corners"><img src="%s" alt="%s" loading="lazy"></div><div class="rt_scBody"><span class="rt_bar"></span><span class="rt_st">Step %d of %d</span><h3>%s</h3><p>%s</p></div></li>'%(round((k+1)*100/n),src,alt,k+1,n,t,d) for k,(t,d,src,alt) in enumerate(STEPS))
NEW='<div class="rt_var" data-v="a" data-vk="hs"><div class="rt_hscroll"><div class="rt_hsStick"><div class="rt_hsBar"><span>Keep scrolling to move through the steps</span><span class="rt_hsCount" data-word="Steps">Steps 1–3 of %d</span></div><div class="rt_hsView"><ol class="rt_hsTrack">%s</ol></div></div></div></div>'%(n,cards)
i=s.find('id="sv-process"');e=s.find('</section>',i)
hm=re.search(r'<div class="cx_hrow(?: hiw_head)?">.*?</h2></div>(?:<p[^>]*>.*?</p>)?</div>',s[i:e],re.S)
HEAD=hm.group(0).replace('class="cx_hrow hiw_head"','class="cx_hrow"');s=s[:i+hm.start()]+s[i+hm.end():];e=s.find('</section>',i)
m=re.search(r'<div class="rt_var" data-v="a" data-vk="(?:cards|hs)">',s[i:e])
st=i+m.start()
# find matching end of that div
depth=0
for mm in re.compile(r'<(/?)div\b[^>]*>').finditer(s,st):
    depth+= -1 if mm.group(1) else 1
    if depth==0: end=mm.end();break
s=s[:st]+NEW+s[end:]
# move the section head into the pinned part so it stays visible while the cards scroll sideways
if True:
    head=HEAD
    s=s.replace('<div class="rt_hscroll"><div class="rt_hsStick">','<div class="rt_hscroll"><div class="rt_hsStick">'+head.replace('class="cx_hrow"','class="cx_hrow hiw_head"'),1)
CSS='<style id="hiwCss">#sv-process .rt_hsStick{display:flex;flex-direction:column}#sv-process .hiw_head{margin:0 0 clamp(24px,2.6vw,40px)}@media (min-width:901px){#sv-process .rt_hsStick{padding-top:clamp(8px,1.5vw,24px)}#sv-process .rt_scImg{aspect-ratio:16/9;height:auto}}</style>'
s=re.sub(r'<style id="hiwCss">.*?</style>','',s,flags=re.S).replace('</head>',CSS+'</head>',1)
open(P,'w').write(s);print('cards',s.count('class="rt_sc"'))
