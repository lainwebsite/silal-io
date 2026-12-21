"""Incubation review polish (artifact only): hero hierarchy + 'Our model' variations.
Usage: python3 incpolish.py <in.html> <out.html>   (in = ivpgrid.py output of the Incubation base)
Hero (Photo variant): content sits low like FIF / Accelerator. Left: eyebrow, 2-line title, CTAs.
Right: lead + two facts. The top of the photo stays clear.
Model: A = original 10-principle list, B = 3-gate timeline (default), C = gate tabs (iO Sense tab pattern).
Principles keep their full original text (expand / secondary line); short lines + gate names are new copy."""
import re
import sys

SRC, OUT = sys.argv[1:3]
s = open(SRC, encoding='utf-8').read()
ARROW = ('<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" '
         'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
DOWN = ('<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 2v11M3.5 9 8 13.5 12.5 9" '
        'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- hero (variant a)
a = s.index('<div class="f_heroMain">', s.index('id="inc-hero"'))
b = s.index('</div>\n    </div>\n  </div></div>', a)
HERO = ('<div class="f_heroMain i_hMain">'
        '<span class="c_eyebrow f_heroEy" data-reveal>Research translation and technology incubation</span>'
        '<h1 class="i_hH1" data-reveal>Turning promising research into user&#8209;ready products</h1>'
        f'<div class="x_row"><a href="ivp-enquire.html?platform=inc" class="s_btn s_btnPrimary s_btnSm">Discuss an incubation opportunity {ARROW}</a>'
        f'<a href="#how-it-works" class="s_textLink">Explore how incubation works {DOWN}</a></div></div>'
        '<div class="i_hSide">'
        '<p class="i_hLead" data-reveal><span class="x_iO">iO</span>&nbsp;Incubation helps researchers, universities and technology teams translate promising research, '
        'intellectual property and early-stage technologies into solutions with practical and commercial potential.</p>'
        '<dl class="i_hFacts"><div><dt>Typical readiness</dt><dd><strong>TRL 4–6</strong>technologies we support</dd></div>'
        '<div><dt>Our model</dt><dd><strong>Evidence first</strong>investment follows</dd></div></dl>')
s = s[:a] + HERO + s[b:]

# ---------------------------------------------------------------- model principles
m0 = s.index('<div class="i_principlesWrap">', s.index('id="model"'))
m1 = s.index('</dl></div>', m0) + len('</dl></div>')
orig = s[m0:m1]
P = {}
for n, t, full in re.findall(r'<dt class="x_label">(\d\d)</dt><dd>(.*?)</dd><dd class="i_factText">(.*?)</dd>', orig):
    P[n] = (t, full)
assert len(P) == 10, len(P)
SHORT = {
    '01': 'Evidenced problems first, never technology looking for a use.',
    '02': 'Only where <span class="x_iO">iO</span> brings a real, differentiated advantage.',
    '10': 'Fills a gap procurement or partnership cannot.',
    '03': 'A clear route to market from day one.',
    '04': 'At least 5x success-case value against <span class="x_iO">iO</span> exposure.',
    '09': 'The right team, available and accountable.',
    '05': 'Resolve the unknowns before big engineering spend.',
    '06': 'Funding must unlock a defined next step.',
    '07': 'Small first funding, more as confidence grows.',
    '08': 'Proven across adoption, operations and economics, not only technology.',
}
GATES = [
    ('Before we commit', 'Is it worth solving?', ['01', '02', '10']),
    ('Before we approve', 'Can it create value?', ['03', '04', '09']),
    ('While we incubate', 'How we fund and judge it', ['05', '06', '07', '08']),
]
PLUS = '<span class="ip_plus" aria-hidden="true"></span>'

# B: gate timeline
gb = ''
for i, (ph, q, ns) in enumerate(GATES, 1):
    rows = ''.join(f'<li><details class="ip_p"><summary><span class="ip_pN">{n}</span><span class="ip_pT"><b>{P[n][0]}</b>'
                   f'<span>{SHORT[n]}</span></span>{PLUS}</summary><p class="ip_pFull">{P[n][1]}</p></details></li>' for n in ns)
    gb += (f'<li class="ip_gate" style="--i:{i - 1}"><div class="ip_gHead"><span class="ip_gNo">Gate {i:02d}<i>{ph}</i></span>'
           f'<span class="ip_rail" aria-hidden="true"><span class="ip_dot"></span></span><h3 class="ip_gQ">{q}</h3><span class="ip_gCnt">{len(ns)} principles</span></div>'
           f'<ul class="ip_pList">{rows}</ul></li>')
MODEL_B = (f'<div class="ip_var ip_gt" data-mv="b"><span class="x_label i_factsLabel">Ten core principles, three decision gates</span>'
           f'<ol class="ip_gates">{gb}</ol>'
           '<div class="ip_end"><span class="ip_endDot" aria-hidden="true"></span><span class="ip_endK">Outcome</span>'
           '<p>The fastest credible pathway from research or prototype to first user.</p></div>'
           '<p class="ip_hint">Open a principle to read it in full.</p></div>')

# C: gate tabs
tabs = pans = ''
for i, (ph, q, ns) in enumerate(GATES, 1):
    sel = 'true' if i == 1 else 'false'
    tabs += (f'<button type="button" class="ip_tbT" role="tab" id="ipt-{i}" aria-controls="ipp-{i}" aria-selected="{sel}" tabindex="{0 if i == 1 else -1}">'
             f'<span class="ip_tbN">{i:02d}</span><span class="ip_tbTx"><span class="ip_tbPh">{ph}</span><span class="ip_tbQ">{q}</span>'
             f'<span class="ip_tbS">{len(ns)} principles</span></span><span class="ip_tbAr" aria-hidden="true">→</span></button>')
    rows = ''.join(f'<li><span class="ip_pN">{n}</span><div><h4>{P[n][0]}</h4><p class="ip_short">{SHORT[n]}</p>'
                   f'<details class="ip_more"><summary>Read the principle{PLUS}</summary><p class="ip_full">{P[n][1]}</p></details></div></li>' for n in ns)
    pans += (f'<div class="ip_tbP" role="tabpanel" id="ipp-{i}" aria-labelledby="ipt-{i}"{"" if i == 1 else " hidden"}>'
             f'<div class="ip_tbHead"><span class="ip_big">{i:02d}</span><div><span class="ip_of">Gate {i:02d} of 03 · {ph}</span><h3>{q}</h3></div></div>'
             f'<ol class="ip_tbRows">{rows}</ol></div>')
MODEL_C = ('<div class="ip_var ip_tb" data-mv="c" hidden><span class="x_label i_factsLabel">Ten core principles, three decision gates</span>'
           f'<div class="ip_tbWrap"><div class="ip_tbSide"><div class="ip_tbList" role="tablist" aria-orientation="vertical">{tabs}</div>'
           '<div class="ip_end ip_tbOut"><span class="ip_endK">Outcome</span><p>The fastest credible pathway from research or prototype to first user.</p></div></div>'
           f'<div class="ip_tbStage">{pans}<div class="ip_tbFoot"><span class="ip_prog"><i style="--w:33.333%"></i></span>'
           '<span class="ip_cnt">01 / 03</span><span class="ip_nav"><button type="button" class="ip_pv" aria-label="Previous gate">←</button>'
           '<button type="button" class="ip_nx" aria-label="Next gate">→</button></span></div></div></div></div>')

MODEL_A = orig.replace('<div class="i_principlesWrap">', '<div class="i_principlesWrap ip_var" data-mv="a" hidden>', 1)
s = s[:m0] + MODEL_A + MODEL_B + MODEL_C + s[m1:]

L = 'var(--line,rgba(89,84,83,.18))'
CSS = f'''
/* hero: content low, title + CTAs left, lead + facts right (FIF / Accelerator family) */
#inc-hero [data-v="a"] .f_heroIn{{align-content:end}}
#inc-hero [data-v="a"] .f_heroMain{{gap:var(--stack,20px)}}
#inc-hero [data-v="a"] .f_heroEy{{color:rgba(255,255,255,.85)!important}}
#inc-hero .i_hH1{{font-size:clamp(2.25rem,3.9vw,3.75rem)!important;line-height:1.06;max-width:12.5em;text-wrap:balance}}
#inc-hero .i_hSide{{display:flex;flex-direction:column;gap:24px;color:#fff}}
#inc-hero .i_hLead{{margin:0;font-size:var(--fs-body,15px);line-height:1.65;color:rgba(255,255,255,.88);text-wrap:pretty}}
#inc-hero .i_hFacts{{margin:0;display:grid;grid-template-columns:auto auto;justify-content:start;column-gap:clamp(24px,2.6vw,48px);border-top:1px solid rgba(255,255,255,.3)}}
#inc-hero .i_hFacts div{{padding:16px 12px 0 0;display:flex;flex-direction:column;gap:6px}}
#inc-hero .i_hFacts dt{{white-space:nowrap;font-size:var(--t-label,.6875rem);font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.65)}}
#inc-hero .i_hFacts dd{{margin:0;white-space:nowrap;font-size:var(--fs-body,14px);color:rgba(255,255,255,.8)}}
#inc-hero .i_hFacts strong{{display:block;margin-bottom:6px;font-size:clamp(1.75rem,2.4vw,2.5rem);font-weight:300;letter-spacing:-.03em;line-height:1;color:#fff;white-space:nowrap}}
#inc-hero [data-v="a"] .x_img img{{object-position:50% 30%}}
#inc-hero [data-v="a"] .f_hero::after{{content:"";position:absolute;inset:auto 0 0 0;height:62%;z-index:1;pointer-events:none;background:linear-gradient(to top,rgba(16,18,20,.82),rgba(16,18,20,0))}}
@media (min-width:1101px){{
#inc-hero [data-v="a"] .f_heroMain{{grid-column:1/span 7!important;grid-row:3!important;align-self:end}}
#inc-hero .i_hSide{{grid-column:9/-1;grid-row:3;align-self:end}}
}}
@media (max-width:1100px){{
#inc-hero .i_hSide{{grid-column:1/-1;grid-row:4;margin-top:8px}}
#inc-hero .i_hH1{{max-width:none}}
}}
@media (max-width:600px){{#inc-hero .i_hH1{{font-size:2rem!important}}#inc-hero .i_hFacts{{column-gap:20px;grid-template-columns:1fr 1fr}}#inc-hero .i_hFacts dd{{white-space:normal}}#inc-hero .i_hFacts strong{{white-space:normal}}#inc-hero .i_hFacts strong{{font-size:1.75rem}}}}

/* model variations */
#model [data-mv][hidden]{{display:none!important}}
#model .ip_var{{margin-top:clamp(48px,5vw,80px)}}
#model .ip_var>.i_factsLabel{{display:block;margin-bottom:clamp(24px,3vw,40px)}}
#model .ip_pN{{font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink,#1a6f96);font-variant-numeric:tabular-nums}}
#model .ip_plus{{position:relative;flex:none;width:14px;height:14px;margin-left:auto}}
#model .ip_plus::before,#model .ip_plus::after{{content:"";position:absolute;left:0;top:6px;width:14px;height:1.5px;background:var(--io-ink,#1a6f96);transition:transform .3s}}
#model .ip_plus::after{{transform:rotate(90deg)}}
#model details[open]>summary .ip_plus::after{{transform:rotate(0)}}
#model summary{{list-style:none;cursor:pointer}}#model summary::-webkit-details-marker{{display:none}}

/* B: gate timeline */
#model .ip_gates{{list-style:none;margin:0;padding:0;display:grid;gap:var(--G,32px);position:relative}}
#model .ip_gHead{{position:relative;display:flex;flex-direction:column;gap:10px;padding-bottom:22px}}
#model .ip_gNo{{display:flex;gap:10px;align-items:baseline;font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#model .ip_gNo i{{font-style:normal;letter-spacing:.1em;color:var(--grey-ink)}}
#model .ip_dot{{display:block;width:13px;height:13px;border-radius:50%;background:#fff;border:2px solid var(--io,#3ca7d2);position:relative;z-index:1}}
#model .ip_gQ{{margin:4px 0 0;font-size:clamp(1.375rem,1.9vw,1.75rem);font-weight:300;line-height:1.15;letter-spacing:-.02em;color:var(--charcoal)}}
#model .ip_gCnt{{font-size:.8125rem;color:var(--grey-ink)}}
#model .ip_pList{{list-style:none;margin:0;padding:0;border-top:2px solid var(--io-ink,#1a6f96)}}
#model .ip_pList li{{border-bottom:1px solid {L}}}
#model .ip_p summary{{display:flex;gap:14px;align-items:flex-start;padding:18px 0}}
#model .ip_p summary .ip_pN{{padding-top:4px;min-width:20px}}
#model .ip_pT{{display:flex;flex-direction:column;gap:4px;min-width:0}}
#model .ip_pT b{{font-size:1.0625rem;font-weight:400;line-height:1.3;color:var(--charcoal)}}
#model .ip_pT span{{font-size:.875rem;line-height:1.5;color:var(--grey-ink)}}
#model .ip_p summary .ip_plus{{margin-top:6px}}
#model .ip_p summary:hover b{{color:var(--io-ink,#1a6f96)}}
#model .ip_pFull{{margin:-4px 0 0;padding:0 28px 20px 34px;font-size:.875rem;line-height:1.65;color:var(--grey-ink)}}
#model .ip_pFull b{{font-weight:500;color:var(--charcoal)}}
#model .ip_end{{display:flex;align-items:center;gap:16px;margin-top:clamp(28px,3vw,40px);padding:20px 24px;background:var(--io-ink,#1a6f96);color:#fff}}
#model .ip_endDot{{flex:none;width:13px;height:13px;border-radius:50%;background:#fff}}
#model .ip_endK{{font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.75)}}
#model .ip_end p{{margin:0;font-size:clamp(1.0625rem,1.4vw,1.25rem);font-weight:300;color:#fff}}
#model .ip_hint{{margin:14px 0 0;font-size:.8125rem;color:var(--grey-ink)}}
@media (min-width:1101px){{
#model .ip_gates{{grid-template-columns:repeat(3,minmax(0,1fr))}}
#model .ip_rail{{position:relative;display:block;height:13px}}
#model .ip_rail::before{{content:"";position:absolute;left:0;top:6px;height:1px;width:calc(100% + var(--G,32px));background:var(--io,#3ca7d2)}}
#model .ip_gate:last-child .ip_rail::before{{width:100%}}
#model .ip_gate:last-child .ip_rail::after{{content:"";position:absolute;right:-2px;top:2px;border:4.5px solid transparent;border-left:8px solid var(--io,#3ca7d2);border-right:0}}
}}
@media (max-width:1100px){{
#model .ip_gate{{position:relative;padding-left:32px}}
#model .ip_gate::before{{content:"";position:absolute;left:6px;top:4px;bottom:-32px;width:1px;background:var(--io,#3ca7d2)}}
#model .ip_rail{{position:absolute;left:0;top:0}}#model .ip_dot{{position:absolute;left:0;top:0;display:block}}
#model .ip_end{{margin-left:0}}
}}
@media (max-width:600px){{#model .ip_pFull{{padding:0 0 18px 34px}}#model .ip_end{{flex-wrap:wrap;gap:10px 14px}}#model .ip_end p{{flex-basis:100%}}}}

/* C: gate tabs */
#model .ip_tbSide{{display:flex;flex-direction:column;gap:var(--G,32px)}}
#model .ip_tbOut{{margin-top:auto;flex-direction:column;align-items:flex-start;gap:10px;padding:24px}}
#model .ip_tbWrap{{display:grid;gap:var(--G,32px);align-items:stretch}}
#model .ip_tbList{{display:flex;flex-direction:column;border-top:1px solid {L}}}
#model .ip_tbT{{display:flex;gap:16px;align-items:flex-start;text-align:left;padding:22px 20px 22px 22px;background:#fff;border:0;border-bottom:1px solid {L};border-left:3px solid transparent;cursor:pointer;font:inherit;color:var(--charcoal);transition:background .3s,color .3s}}
#model .ip_tbT:hover{{background:rgba(60,167,210,.06)}}
#model .ip_tbT[aria-selected="true"]{{background:var(--io-ink,#1a6f96);color:#fff;border-left-color:var(--io,#3ca7d2)}}
#model .ip_tbN{{font-size:.75rem;font-weight:500;letter-spacing:.12em;padding-top:4px;color:inherit;opacity:.8}}
#model .ip_tbTx{{display:flex;flex-direction:column;gap:4px;flex:1}}
#model .ip_tbPh{{font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
#model .ip_tbQ{{font-size:1.125rem;line-height:1.3}}
#model .ip_tbS{{font-size:.8125rem;opacity:.7}}
#model .ip_tbAr{{opacity:0;transition:opacity .3s,transform .3s;transform:translateX(-6px);padding-top:18px}}
#model .ip_tbT[aria-selected="true"] .ip_tbAr{{opacity:1;transform:none}}
#model .ip_tbStage{{background:#f4f5f5;padding:clamp(24px,3.2vw,48px);display:flex;flex-direction:column}}
#model .ip_tbP{{flex:1;animation:ipIn .45s cubic-bezier(.32,.72,0,1)}}
@keyframes ipIn{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
#model .ip_tbHead{{display:flex;gap:24px;align-items:flex-end;margin-bottom:28px}}
#model .ip_big{{font-size:clamp(3rem,5vw,4.5rem);font-weight:300;line-height:.85;letter-spacing:-.04em;color:var(--io,#3ca7d2)}}
#model .ip_of{{display:block;margin-bottom:8px;font-size:.6875rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink,#1a6f96)}}
#model .ip_tbHead h3{{margin:0;font-size:clamp(1.5rem,2.2vw,2rem);font-weight:300;line-height:1.1;letter-spacing:-.02em;color:var(--charcoal)}}
#model .ip_tbRows{{list-style:none;margin:0;padding:0;display:grid;gap:0;border-top:2px solid var(--io-ink,#1a6f96)}}
#model .ip_tbRows li{{display:flex;gap:18px;padding:20px 0;border-bottom:1px solid {L}}}
#model .ip_tbRows .ip_pN{{padding-top:4px;min-width:20px}}
#model .ip_tbRows li>div{{flex:1;min-width:0}}
#model .ip_tbRows h4{{margin:0 0 4px;font-size:1.0625rem;font-weight:400;color:var(--charcoal)}}
#model .ip_short{{margin:0;font-size:.9375rem;line-height:1.5;color:var(--charcoal)}}
#model .ip_more{{margin-top:8px}}
#model .ip_more summary{{display:inline-flex;gap:10px;align-items:center;font-size:.8125rem;color:var(--io-ink,#1a6f96)}}
#model .ip_more .ip_plus{{width:10px;height:10px}}#model .ip_more .ip_plus::before,#model .ip_more .ip_plus::after{{width:10px;top:4px}}
#model .ip_full{{margin:10px 0 0;font-size:.875rem;line-height:1.65;color:var(--grey-ink)}}
#model .ip_full b{{font-weight:500;color:var(--charcoal)}}
#model .ip_tbFoot{{display:flex;align-items:center;gap:20px;margin-top:28px}}
#model .ip_prog{{flex:1;height:2px;background:rgba(60,167,210,.25);position:relative}}
#model .ip_prog i{{position:absolute;left:0;top:0;bottom:0;width:var(--w);background:var(--io-ink,#1a6f96);transition:width .4s}}
#model .ip_cnt{{font-size:.75rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink,#1a6f96)}}
#model .ip_nav{{display:flex;gap:8px}}
#model .ip_nav button{{width:44px;height:44px;border-radius:50%;border:1px solid var(--io-ink,#1a6f96);background:transparent;color:var(--io-ink,#1a6f96);cursor:pointer;font:inherit}}
#model .ip_nav button:hover{{background:var(--io-ink,#1a6f96);color:#fff}}
@media (min-width:901px){{#model .ip_tbWrap{{grid-template-columns:minmax(0,4fr) minmax(0,8fr)}}}}
@media (max-width:900px){{
#model .ip_tbList{{flex-direction:row;overflow-x:auto;scrollbar-width:none;border-top:0;margin:0 calc(-1 * var(--gutter,20px));padding:0 var(--gutter,20px)}}
#model .ip_tbT{{flex:none;width:min(260px,72vw);border:1px solid {L};border-left-width:1px}}
#model .ip_tbAr{{display:none}}#model .ip_tbOut{{display:none}}
#model .ip_tbHead{{gap:16px}}
}}

/* review pill */
.ip_fab{{position:fixed;right:16px;bottom:76px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}}
.ip_fab[data-show]{{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}}
.ip_fab span{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}}
.ip_fab button{{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}}
.ip_fab button[aria-pressed="true"]{{background:#3ca7d2;border-color:#3ca7d2;color:#fff}}
'''
FAB = ('<nav class="ip_fab" data-for="model" data-attr="data-mv" aria-label="Our model layout (review)"><span>Model</span>'
       '<button type="button" data-v="a" aria-pressed="false">A</button><button type="button" data-v="b" aria-pressed="true">B</button>'
       '<button type="button" data-v="c" aria-pressed="false">C</button></nav>')
JS = '''<script id="incPolishJs">(function(){
[].forEach.call(document.querySelectorAll('.ip_fab'),function(f){var sec=document.getElementById(f.getAttribute('data-for')),at=f.getAttribute('data-attr');if(!sec)return;document.body.appendChild(f);
var vs=[].slice.call(sec.querySelectorAll('['+at+']'));
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');vs.forEach(function(x){x.hidden=x.getAttribute(at)!==v});[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec);else f.setAttribute('data-show','')});
var r=document.querySelector('#model .ip_tb');if(!r)return;var ts=[].slice.call(r.querySelectorAll('.ip_tbT')),ps=[].slice.call(r.querySelectorAll('.ip_tbP')),cnt=r.querySelector('.ip_cnt'),bar=r.querySelector('.ip_prog i'),cur=0;
function go(i,focus){i=(i+ts.length)%ts.length;cur=i;ts.forEach(function(t,k){t.setAttribute('aria-selected',k===i?'true':'false');t.tabIndex=k===i?0:-1});ps.forEach(function(p,k){p.hidden=k!==i});cnt.textContent=('0'+(i+1)).slice(-2)+' / '+('0'+ts.length).slice(-2);bar.style.setProperty('--w',((i+1)/ts.length*100)+'%');if(focus)ts[i].focus();
var l=r.querySelector('.ip_tbList');if(l.scrollWidth>l.clientWidth)l.scrollTo({left:ts[i].offsetLeft-l.offsetLeft-20,behavior:'smooth'});if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)}
ts.forEach(function(t,k){t.addEventListener('click',function(){go(k)});t.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key==='ArrowRight'){e.preventDefault();go(cur+1,1)}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){e.preventDefault();go(cur-1,1)}})});
r.querySelector('.ip_pv').addEventListener('click',function(){go(cur-1)});r.querySelector('.ip_nx').addEventListener('click',function(){go(cur+1)});
[].forEach.call(document.querySelectorAll('#model details'),function(d){d.addEventListener('toggle',function(){if(window.ScrollTrigger)setTimeout(function(){ScrollTrigger.refresh()},60)})})})();</script>'''
k = s.rfind('</body>')
s = s[:k] + f'<style id="incPolishCss">{CSS}</style>' + FAB + JS + s[k:]
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', OUT)
