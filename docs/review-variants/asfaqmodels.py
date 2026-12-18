"""Analytical Services: FAQ photo under the heading (#sv-faq) + 'Choose a standard package' table variations Var 1/2/3 with a FAB (#sv-models). Owner comments 2026-12-18. Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
ARW='<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CK='<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="currentColor"/><path d="M6 10.4l2.6 2.6L14 7.6" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# ---- FAQ photo
s=re.sub(r'<div class="faq_ph[^"]*">.*?</div>','',s,flags=re.S)
i=s.find('id="sv-faq"')
a=s.find('<h2 class="x_h2" data-reveal>Questions about testing</h2>',i)
a=s.find('</h2>',a)+5
s=s[:a]+'<div class="faq_ph"><img src="ivp/img/hd/rd_lt_l_water.webp" alt="The Innovation Oasis laboratory" loading="lazy"></div>'+s[a:]
# ---- Models variations
SUITES=['Soil','Water','Plant and crop','Compost','Leaf','Biochar']
PLAN=['Baseline definition','Test and parameter selection','Sampling-plan development','Repeat or scheduled sampling','Technical interpretation and reporting']
i=s.find('id="sv-models"');e=s.find('</section>',i)
seg=s[i:e]
# unwrap previous run
seg=re.sub(r'<div class="mdl_var" data-v="b"[^>]*>.*?<!--/mdl b-->','',seg,flags=re.S)
seg=re.sub(r'<div class="mdl_var" data-v="c"[^>]*>.*?<!--/mdl c-->','',seg,flags=re.S)
seg=seg.replace('<div class="mdl_var" data-v="a">','').replace('</div><!--/mdl a-->','').replace('<!--/mdl a-->','')
t0=seg.find('<div class="sw_table"')
# end of sw_table: count divs
d=0
for m in re.compile(r'<(/?)div\b[^>]*>').finditer(seg,t0):
    d+= -1 if m.group(1) else 1
    if d==0: t1=m.end();break
table=seg[t0:t1]
B=('<div class="mdl_var" data-v="b" hidden><div class="mdl_cards">'
 '<article class="mdl_card"><span class="sv_lab">Standard packages</span><h3>Six principal suites</h3><p>Request a defined package for a single sample type.</p><ul class="mdl_ul">'+''.join('<li>%s<span>%s</span></li>'%(CK,x) for x in SUITES)+'</ul><a href="ivp-enquire.html" class="s_btn s_btnPrimary s_btnSm">Request a package '+ARW+'</a></article>'
 '<article class="mdl_card mdl_feat"><span class="sv_lab">Tailored test plan</span><h3>Designed around your project</h3><p>For trials, validation and research programmes that need more than a standard test.</p><ul class="mdl_ul">'+''.join('<li>%s<span>%s</span></li>'%(CK,x) for x in PLAN)+'</ul><a href="ivp-enquire.html" class="s_btn s_btnPrimary s_btnSm">Discuss a test plan '+ARW+'</a></article>'
 '</div></div><!--/mdl b-->')
C=('<div class="mdl_var" data-v="c" hidden><div class="mdl_split">'
 '<div class="mdl_sL"><span class="sv_lab">Standard packages</span><h3>Six principal suites</h3><p>Request a defined package for a single sample type.</p><ol class="mdl_tiles">'+''.join('<li><b>%02d</b><span>%s</span></li>'%(k+1,x) for k,x in enumerate(SUITES))+'</ol><a href="ivp-enquire.html" class="s_btn s_btnPrimary s_btnSm">Request a package '+ARW+'</a></div>'
 '<div class="mdl_sR"><span class="sv_lab">Tailored test plan</span><h3>Designed around your project</h3><p>For trials, validation and research programmes that need more than a standard test.</p><ol class="mdl_steps">'+''.join('<li><b>%d</b><span>%s</span></li>'%(k+1,x) for k,x in enumerate(PLAN))+'</ol><a href="ivp-enquire.html" class="s_btn mdl_btnW s_btnSm">Discuss a test plan '+ARW+'</a></div>'
 '</div></div><!--/mdl c-->')
seg=seg[:t0]+'<div class="mdl_var" data-v="a">'+table+'</div><!--/mdl a-->'+B+C+seg[t1:]
s=s[:i]+seg+s[e:]
FAB='<nav class="mdl_fab" aria-label="Table layout (review)"><span>Table</span><button type="button" data-v="a" aria-pressed="true">Var 1</button><button type="button" data-v="b" aria-pressed="false">Var 2</button><button type="button" data-v="c" aria-pressed="false">Var 3</button></nav>'
s=re.sub(r'<nav class="mdl_fab".*?</nav>','',s,flags=re.S)
s=s.replace('<!--/mdl c-->','<!--/mdl c-->'+FAB,1)
L='var(--line,rgba(89,84,83,.18))'
CSS='''<style id="asFaqMdlCss">
#sv-faq .faq_ph{margin-top:clamp(24px,2.6vw,36px);aspect-ratio:4/3;overflow:hidden;border-top:3px solid var(--io)}
#sv-faq .faq_ph img{width:100%;height:100%;object-fit:cover;display:block}
@media (max-width:900px){#sv-faq .faq_ph{aspect-ratio:16/9}}
#sv-models .mdl_var[hidden]{display:none!important}
#sv-models .mdl_cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2vw,24px);margin-top:clamp(32px,3.6vw,52px)}
#sv-models .mdl_card{background:#fff;padding:clamp(28px,3vw,44px);display:flex;flex-direction:column;gap:12px;border-top:3px solid var(--io)}
#sv-models .mdl_card h3,#sv-models .mdl_split h3{margin:0;font-size:clamp(1.5rem,2.2vw,2rem);font-weight:300;letter-spacing:-.025em;line-height:1.15;color:var(--charcoal)}
#sv-models .mdl_card p,#sv-models .mdl_split p{margin:0;font-size:.9375rem;line-height:1.6;color:var(--grey-ink)}
#sv-models .mdl_ul{list-style:none;margin:14px 0 24px;padding:0;flex:1}
#sv-models .mdl_ul li{display:flex;gap:12px;align-items:center;padding:13px 0;border-top:1px solid LINE;font-size:1rem;color:var(--charcoal)}
#sv-models .mdl_ul li:last-child{border-bottom:1px solid LINE}
#sv-models .mdl_ul svg{flex:0 0 20px;width:20px;height:20px;color:var(--io)}
#sv-models .mdl_card .s_btn{align-self:flex-start}
#sv-models .mdl_feat{background:var(--io-ink);border-top-color:var(--io)}
#sv-models .mdl_feat :is(h3,p,li,span){color:#fff!important}
#sv-models .mdl_feat .mdl_ul li{border-color:rgba(255,255,255,.22)}
#sv-models .mdl_feat .mdl_ul svg{color:#fff}
#sv-models .mdl_feat .mdl_ul svg path{stroke:var(--io-ink)}
#sv-models .mdl_feat .s_btn{--b-bg:#fff!important;--b-fg:#1a6f96!important;--b-bgh:#eef6fa!important;--b-fgh:#1a6f96!important;background:#fff!important;color:var(--io-ink)!important}
#sv-models .mdl_split{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);margin-top:clamp(32px,3.6vw,52px);background:#fff}
#sv-models .mdl_sL,#sv-models .mdl_sR{padding:clamp(28px,3vw,48px);display:flex;flex-direction:column;gap:12px}
#sv-models .mdl_sR{background:var(--io-ink)}
#sv-models .mdl_sR :is(h3,p,span,b){color:#fff!important}
#sv-models .mdl_tiles{list-style:none;margin:16px 0 24px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid LINE;border-left:1px solid LINE}
#sv-models .mdl_tiles li{display:flex;flex-direction:column;gap:18px;padding:20px;border-right:1px solid LINE;border-bottom:1px solid LINE;min-height:120px;justify-content:space-between}
#sv-models .mdl_tiles b{font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io)}
#sv-models .mdl_tiles span{font-size:clamp(1.125rem,1.5vw,1.375rem);font-weight:300;letter-spacing:-.01em;color:var(--charcoal)}
#sv-models .mdl_steps{list-style:none;margin:16px 0 24px;padding:0;flex:1}
#sv-models .mdl_steps li{display:grid;grid-template-columns:36px minmax(0,1fr);align-items:center;gap:12px;padding:12px 0;border-top:1px solid rgba(255,255,255,.22)}
#sv-models .mdl_steps li:last-child{border-bottom:1px solid rgba(255,255,255,.22)}
#sv-models .mdl_steps b{width:30px;height:30px;border-radius:50%;border:1px solid rgba(255,255,255,.6);display:grid;place-items:center;font-size:.8125rem;font-weight:500}
#sv-models .mdl_steps span{font-size:1rem}
#sv-models .mdl_sL .s_btn,#sv-models .mdl_sR .s_btn{align-self:flex-start}
#sv-models .mdl_btnW{--b-bg:#fff!important;--b-fg:#1a6f96!important;--b-bgh:#eef6fa!important;--b-fgh:#1a6f96!important;background:#fff!important;color:var(--io-ink)!important}
@media (max-width:900px){#sv-models .mdl_cards,#sv-models .mdl_split{grid-template-columns:minmax(0,1fr)}#sv-models .mdl_tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
.mdl_fab{position:fixed;right:16px;bottom:24px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}
.mdl_fab[data-show]{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}
.mdl_fab span{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}
.mdl_fab button{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}
.mdl_fab button[aria-pressed="true"]{background:#3ca7d2;border-color:#3ca7d2;color:#fff}
</style>'''.replace('LINE',L)
JS='''<script id="asMdlJs">(function(){var sec=document.getElementById('sv-models'),f=document.querySelector('.mdl_fab');if(!sec||!f)return;document.body.appendChild(f);
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');[].forEach.call(sec.querySelectorAll('.mdl_var'),function(x){x.hidden=x.getAttribute('data-v')!==v});[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec)}else f.setAttribute('data-show','')})();</script>'''
s=re.sub(r'<style id="asFaqMdlCss">.*?</style>','',s,flags=re.S);s=re.sub(r'<script id="asMdlJs">.*?</script>','',s,flags=re.S)
s=s.replace('</head>',CSS+'</head>',1)
k=s.rfind('</body>');s=(s[:k]+JS+s[k:]) if k>=0 else s+JS
open(P,'w').write(s);print('ok',s.count('class="mdl_var"'),s.count('faq_ph'))
