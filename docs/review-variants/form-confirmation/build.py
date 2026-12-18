"""Form Confirmation = Contact page concept (owner 2026-12-18): same 3 layouts (Var 1 blue box, Var 2 grey box, Var 3 photo + glass box);
the confirmation message sits inside the form box instead of the form. Built from pubroot/contact.html. Idempotent."""
import re,sys
sys.path.insert(0,'/tmp/claude-0/s/990018478509/scratchpad/deploy'); from strip import span
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/'
s=open(P+'contact.html').read()
ARROW='<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK='<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12.5 10 17.5 19 7" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HEAD_T='Thank you. Your message is with the team.'
LEAD='A confirmation will be sent to the email address you provided. Here is what happens next.'
STEPS=[('01','We read your message','The team reviews what you sent and who it is for.'),('02','The right person picks it up','Your message goes to the platform, service or team that fits.'),('03','You hear back from us','We reply with an answer or the next step.')]
BTNS='<div class="ms_btns fc_btns"><a href="index.html" class="s_btn s_btnPrimary">Back to homepage '+ARROW+'</a><a href="ivp-hub.html" class="sv_ghost fc_ghost">Explore the platforms</a></div>'
HEAD='<div class="fc_head"><span class="c_eyebrow">Message received</span><h2 class="x_h2 fc_h">'+HEAD_T+'</h2><p class="x_body fc_lead">'+LEAD+'</p></div>'
# Var 1: check icon + ruled rows
M1=('<div class="fc_m fc_m1"><span class="ms_ok fc_ok">'+CHECK+'</span>'+HEAD+'<ol class="fc_steps">'+''.join('<li><b>%s</b><span>%s</span><small>%s</small></li>'%t for t in STEPS)+'</ol>'+BTNS+'</div>')
# Var 2: progress tracker (vertical line, step 01 ticked)
HEAD2='<div class="fc_head"><span class="c_eyebrow">Message sent</span><h2 class="x_h2 fc_h">Your message is on its way.</h2><p class="x_body fc_lead">We will reply to the email address you provided.</p></div>'
LINKS2=[('ivp-hub.html','Innovation &amp; Venture Platforms'),('science-research.html','Research &amp; Science'),('news.html','Latest news'),('faq.html','FAQs')]
M2=('<div class="fc_m fc_m2">'+HEAD2+'<nav class="fc_more" aria-label="In the meantime"><span class="fc_moreT">In the meantime</span><ul>'+''.join('<li><a href="%s"><span>%s</span>%s</a></li>'%(h,t,ARROW) for h,t in LINKS2)+'</ul></nav><div class="ms_btns fc_btns"><a href="index.html" class="s_btn s_btnPrimary">Back to homepage '+ARROW+'</a></div></div>')
# Var 3: centred, steps as columns under a progress bar
M3=('<div class="fc_m fc_m3"><span class="ms_ok fc_ok">'+CHECK+'</span><div class="fc_head"><span class="c_eyebrow">Message received</span><h2 class="x_h2 fc_h">Thanks for reaching out.</h2><p class="x_body fc_lead">While the team reviews your message, take a look at what is happening at Innovation Oasis.</p></div>'
 '<div class="ms_btns fc_btns"><a href="index.html" class="s_btn s_btnPrimary">Back to homepage '+ARROW+'</a><a href="news.html" class="sv_ghost fc_ghost">Read the latest news</a></div></div>')
i=s.find('<section class="ms_wrap" id="ms-contact"'); j=span(s,i); sec=s[i:j]
# forms -> message boxes
def repl(m): return '<div class="'+m.group(1)+' fc_box" role="status">'+((M3) if 'mv3x_form' in m.group(1) else (M1+M2))+'</div>'
n=0
while True:
    m=re.search(r'<form class="(e_form ms_ct[^"]*?)\s*" novalidate>',sec)
    if not m: break
    e=span(sec,m.start()); sec=sec[:m.start()]+repl(m)+sec[e:]; n+=1
# drop the Location blocks (contact-only)
while True:
    k=sec.find('Where to find us')
    if k<0: break
    st=sec.rfind('<div class="x_sec">',0,k); e=span(sec,st); sec=sec[:st]+sec[e:]
s=s[:i]+sec+s[j:]
s=re.sub(r'<title>[^<]*</title>','<title>Thank you · Innovation Oasis</title>',s,1)
JS='''<script id="fcJs">(function(){function lines(p){var r=document.createRange();r.selectNodeContents(p);var m={};[].forEach.call(r.getClientRects(),function(c){var k=Math.round(c.top);m[k]=Math.max(m[k]||0,c.right)});var L=p.getBoundingClientRect().left;return Object.keys(m).map(function(k){return m[k]-L})}
function fit(){[].forEach.call(document.querySelectorAll('#ms-contact .fc_lead'),function(p){p.removeAttribute('data-j');p.style.width='';p.style.maxWidth='';if(innerWidth<1024||!p.offsetParent)return;var full=(p.closest('.fc_m')||p.parentNode).clientWidth;p.style.maxWidth='none';p.style.width=full+'px';if(lines(p).length!==2){p.style.width='';p.style.maxWidth='';return}var best=full,bs=1e9;for(var w=full;w>=full*.5;w-=2){p.style.width=w+'px';var l=lines(p);if(l.length!==2)break;var sl=(w-l[0])+(w-l[1]);if(sl<bs){bs=sl;best=w}}p.style.width=best+'px';p.setAttribute('data-j','')})}
addEventListener('load',fit);addEventListener('resize',fit);[].forEach.call(document.querySelectorAll('.cx_fab button'),function(b){b.addEventListener('click',function(){setTimeout(fit,60);setTimeout(fit,450)})});if(document.fonts)document.fonts.ready.then(fit)})();</script>'''
CSS='''<style id="fcCss">
#ms-contact .fc_box{display:flex;flex-direction:column;align-items:flex-start;gap:clamp(24px,2.4vw,32px);align-self:stretch;justify-content:center}
#ms-contact .fc_head{display:flex;flex-direction:column;gap:20px}
#ms-contact .fc_head .c_eyebrow{margin:0}
#ms-contact .fc_h{margin:0;max-width:22ch;text-wrap:balance}
#ms-contact .fc_lead{margin:0;max-width:30rem;text-wrap:pretty}
#ms-contact .fc_lead[data-j]{max-width:none;text-align:justify;text-align-last:justify}
#ms-contact .fc_ok{width:64px;height:64px}
#ms-contact .fc_ok svg{width:30px;height:30px}
#ms-contact .fc_steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:minmax(0,1fr);width:100%}
#ms-contact .fc_steps li{display:grid;grid-template-columns:48px minmax(0,1fr);column-gap:12px;row-gap:4px;padding:16px 0;border-top:1px solid rgba(89,84,83,.2)}
#ms-contact .fc_steps li:last-child{border-bottom:1px solid rgba(89,84,83,.2)}
#ms-contact .fc_steps b{grid-row:1 / span 2;font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink);font-variant-numeric:tabular-nums;padding-top:4px}
#ms-contact .fc_steps span{font-size:clamp(1.0625rem,1.3vw,1.25rem);font-weight:300;letter-spacing:-.01em;color:var(--charcoal)}
#ms-contact .fc_steps small{font-size:.9375rem;line-height:1.55;color:var(--grey-ink)}
/* Var 1 (blue box) and Var 3 (glass on photo): all text white */
#ms-contact:not(.ms_v2) .fc_box :is(.c_eyebrow,.fc_h,.fc_lead,.fc_steps b,.fc_steps span,.fc_steps small),#ms-contact .mv3x_form.fc_box :is(.c_eyebrow,.fc_h,.fc_lead,.fc_steps b,.fc_steps span,.fc_steps small){color:#fff}
#ms-contact:not(.ms_v2) .fc_box .c_eyebrow::before,#ms-contact .mv3x_form.fc_box .c_eyebrow::before{background:#fff}
#ms-contact:not(.ms_v2) .fc_box .fc_steps li,#ms-contact .mv3x_form.fc_box .fc_steps li{border-color:rgba(255,255,255,.4)}
#ms-contact:not(.ms_v2) .fc_box .fc_ok,#ms-contact .mv3x_form.fc_box .fc_ok{background:#fff;color:var(--io-ink)}
#ms-contact:not(.ms_v2) .fc_box .fc_ghost,#ms-contact .mv3x_form.fc_box .fc_ghost{border-color:rgba(255,255,255,.7);color:#fff}
#ms-contact:not(.ms_v2) .fc_box .fc_ghost:hover,#ms-contact .mv3x_form.fc_box .fc_ghost:hover{border-color:#fff;background:rgba(255,255,255,.12)}
#ms-contact .fc_m{display:flex;flex-direction:column;align-items:flex-start;gap:clamp(24px,2.4vw,32px);width:100%}
#ms-contact:not(.ms_v2) .fc_m2,#ms-contact.ms_v2 .fc_m1{display:none}
/* Var 2: no status, "In the meantime" link list */
#ms-contact .fc_more{width:100%;display:flex;flex-direction:column;gap:12px}
#ms-contact .fc_moreT{font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--grey-ink)}
#ms-contact .fc_more ul{list-style:none;margin:0;padding:0;border-top:1px solid rgba(89,84,83,.2)}
#ms-contact .fc_more li{border-bottom:1px solid rgba(89,84,83,.2)}
#ms-contact .fc_more a{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 0;color:var(--charcoal);text-decoration:none;font-size:clamp(1.0625rem,1.3vw,1.25rem);font-weight:300;letter-spacing:-.01em;transition:color .25s,padding .25s}
#ms-contact .fc_more a svg{flex:none;width:18px;height:18px;color:var(--io-ink);transition:transform .25s}
#ms-contact .fc_more a:hover{color:var(--io-ink);padding-left:8px}
#ms-contact .fc_more a:hover svg{transform:translateX(4px)}
#ms-contact .mv3x_form.fc_box{align-self:center}
/* Var 3 centred + columns */
#ms-contact .fc_m3{align-items:center;text-align:center}
#ms-contact .fc_m3 .fc_head{align-items:center}
#ms-contact .fc_m3 .c_eyebrow{justify-content:center}
#ms-contact .fc_m3 .fc_lead{margin-inline:auto}
#ms-contact .fc_m3 .fc_btns{justify-content:center}
#ms-contact .fc_cols{width:100%;display:flex;flex-direction:column;gap:20px}
#ms-contact .fc_bar{height:2px;background:rgba(255,255,255,.35);position:relative}
#ms-contact .fc_bar i{position:absolute;left:0;top:0;bottom:0;width:33.333%;background:#fff}
#ms-contact .fc_cols ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;text-align:left}
#ms-contact .fc_cols li{display:flex;flex-direction:column;gap:6px}
#ms-contact .fc_cols b{font-size:clamp(1.75rem,2.4vw,2.25rem);font-weight:300;letter-spacing:-.02em;color:#fff;line-height:1}
#ms-contact .fc_cols span{font-size:1.0625rem;font-weight:400;color:#fff;line-height:1.35}
#ms-contact .fc_cols small{font-size:.875rem;line-height:1.5;color:rgba(255,255,255,.85)}
@media (max-width:700px){#ms-contact .fc_cols ol{grid-template-columns:minmax(0,1fr)}#ms-contact .fc_m3{align-items:flex-start;text-align:left}#ms-contact .fc_m3 .fc_head{align-items:flex-start}#ms-contact .fc_m3 .fc_btns{justify-content:flex-start}}
</style>'''
s=re.sub(r'<style id="fcCss">.*?</style>','',s,flags=re.S).replace('</head>',CSS+'</head>',1)
s=re.sub(r'<script id="fcJs">.*?</script>','',s,flags=re.S); s=s.replace('</body>',JS+'</body>',1) if '</body>' in s else s
open(P+'form-confirmation.html','w').write(s); print('boxes',n)
