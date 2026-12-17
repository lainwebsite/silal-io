D='/tmp/claude-0/s/990018478509/scratchpad/vars_coe/numbers/'
eb='<span class="c_eyebrow cnX_eb" data-reveal>By the numbers</span>'
h2='Built on partnership, measured in&nbsp;progress'
body='Three Centres of Excellence and three global partners share the facilities, trial zones and expertise of Innovation&nbsp;Oasis.'
def st(lab,n,suf,cap): return f'<li><span class="cnB_lab">{lab}</span><b><span data-cn="{n}">{n}</span>{suf}</b><span class="cnB_cap">{cap}</span></li>'
cards=[('ivp/img/inc_people.webp','Two researchers discussing a robotic platform in an iO lab','Centres and partners','Each centre is anchored by a global partner and runs a defined multi-year programme on the&nbsp;<span class="x_iO">iO</span>&nbsp;campus.',[('Centres',3,'','active'),('Partners',3,'','global'),('Commitment',12,'+','years combined')]),
       ('ivp/img/hd/rd_lt_i_trial.webp','Rows of pepper plants in a research greenhouse at Innovation Oasis','Research and trials','Fields, greenhouses and laboratories at Innovation&nbsp;Oasis, where new technologies are tested under UAE growing conditions.',[('Zones',20,'','research and trial'),('Technologies',40,'+','evaluated to date')])]
B=('<div class="cnX cnB">'+eb+f'<div class="cnX_head"><h2 class="x_h2" data-reveal>{h2}</h2><p class="x_body cnX_body" data-reveal>{body}</p></div><div class="cnB_cards">'+
   ''.join(f'<article class="cnB_card"><figure class="cnB_img"><img src="{src}" alt="{alt}" loading="lazy" decoding="async"></figure><h3>{t}</h3><p class="x_body">{d}</p><ul class="cnB_stats" style="--n:{len(s)}">'+''.join(st(*x) for x in s)+'</ul></article>' for src,alt,t,d,s in cards)+'</div></div>')
stats=[(3,'','Active centres'),(3,'','Global partners'),(12,'+','Years of combined commitment'),(20,'','Research and trial zones'),(40,'+','Technologies evaluated to date')]
C=('<div class="cnX cnC">'+eb+f'<h2 class="cnC_st" data-reveal>{h2}</h2><p class="x_body cnC_body" data-reveal>{body}</p><ul class="cnC_stats">'+
   ''.join(f'<li><b><span data-cn="{n}">{n}</span>{s}</b><span>{l}</span></li>' for n,s,l in stats)+'</ul></div>')
def common(o): return f'''#numbers:has(.pbv[data-opt="{o[-3]}"]:not([hidden])) .ch_numsHead{{display:none}}
{o} .cnX_eb{{display:block;margin:0 0 18px}}
'''
b='#numbers .pbv[data-opt="B"]'
Bcss=common(b)+f'''{b} .cnX_head{{display:flex;justify-content:space-between;align-items:flex-start;gap:clamp(32px,4vw,64px)}}
{b} .cnX_head .x_h2{{margin:0;max-width:13em}}
{b} .cnX_body{{margin:0;flex:0 1 440px;max-width:none;text-wrap:pretty}}
{b} .cnB_cards{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(32px,4.4vw,64px);margin-top:clamp(40px,4.4vw,64px)}}
{b} .cnB_img{{margin:0;aspect-ratio:16 / 9;overflow:hidden}}
{b} .cnB_img img{{display:block;width:100%;height:100%;object-fit:cover}}
{b} .cnB_card h3{{margin:28px 0 14px;font-family:"Readex Pro",Arial,sans-serif;font-weight:300;font-size:clamp(1.75rem,2.4vw,2.25rem);line-height:1.1;letter-spacing:-.02em;color:var(--charcoal,#595453)}}
{b} .cnB_card>.x_body{{margin:0;max-width:none;text-wrap:pretty}}
{b} .cnB_stats{{list-style:none;margin:24px 0 0;padding:24px 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:24px;border-top:1px solid var(--line,rgba(89,84,83,.16));border-bottom:1px solid var(--line,rgba(89,84,83,.16))}}
{b} .cnB_lab{{display:block;font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
{b} .cnB_stats b{{display:block;margin-top:6px;font-family:"Readex Pro",Arial,sans-serif;font-weight:300;font-size:clamp(2.25rem,3vw,2.75rem);line-height:1.05;letter-spacing:-.03em;color:var(--io-ink,#1a6f96);font-variant-numeric:tabular-nums}}
{b} .cnB_cap{{display:block;margin-top:4px;font-size:.8125rem;color:var(--grey-ink,#7f8284)}}
@media(max-width:900px){{{b} .cnX_head{{flex-direction:column;gap:18px}}{b} .cnX_body{{flex:none}}{b} .cnB_cards{{grid-template-columns:1fr;row-gap:48px}}}}
@media(min-width:1200px){{{b} .cnX_body{{flex:none;width:400px}}{b} .cnB_card:nth-child(1)>.x_body{{width:352px}}{b} .cnB_card:nth-child(2)>.x_body{{width:428px}}{b} .cnX_body,{b} .cnX_body *,{b} .cnB_card>.x_body,{b} .cnB_card>.x_body *{{text-align:justify!important;text-align-last:justify!important;hyphens:none;text-wrap:wrap!important}}}}
@media(max-width:480px){{{b} .cnB_stats{{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:20px}}}}
'''
c='#numbers .pbv[data-opt="C"]'
Ccss=common(c)+f'''{c} .cnC_st{{margin:0;max-width:22em;font-family:"Readex Pro",Arial,sans-serif;font-weight:300;font-size:clamp(2rem,3.4vw,3.25rem);line-height:1.15;letter-spacing:-.025em;color:var(--charcoal,#595453);text-wrap:balance}}
{c} .cnC_body{{margin:clamp(28px,3vw,44px) 0 0;max-width:none;text-wrap:pretty}}
{c} .cnC_stats{{list-style:none;margin:clamp(48px,5.6vw,80px) 0 0;padding:28px 0 0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));column-gap:var(--col-gap,24px);border-top:1px solid var(--line,rgba(89,84,83,.16))}}
{c} .cnC_stats b{{display:block;font-family:"Readex Pro",Arial,sans-serif;font-weight:300;font-size:clamp(2.5rem,3.6vw,3.25rem);line-height:1;letter-spacing:-.03em;color:var(--io-ink,#1a6f96);font-variant-numeric:tabular-nums}}
{c} .cnC_stats li>span{{display:block;margin-top:10px;font-size:.875rem;line-height:1.45;color:var(--charcoal,#595453);max-width:12em;text-wrap:balance}}
@media(min-width:1200px){{{c} .cnC_body{{width:400px}}{c} .cnC_body,{c} .cnC_body *{{text-align:justify!important;text-align-last:justify!important;hyphens:none;text-wrap:wrap!important}}}}
@media(max-width:900px){{{c} .cnC_stats{{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:32px}}}}
@media(max-width:560px){{{c} .cnC_stats{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
'''
for k,v in {'B.html':B,'B.css':Bcss,'C.html':C,'C.css':Ccss}.items(): open(D+k,'w').write(v)
print('ok')
