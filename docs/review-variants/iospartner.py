"""iO Sense "Your innovation partner" (#sv-process) review variations (owner 2026-12-21: "kurang menarik dan biasa aja,
pastikan lebih menjelaskan, audiens paham dan tertarik").
A = current 4 cards.
B = journey track: one line runs through the 4 steps (it fills when the section comes into view), each step says what
    happens and what the client gets from it ("You get"), ending on the farm.
C = scroll story: a sticky photo on the left (cols 1-6) changes with the step being read on the right (cols 8-12);
    the active step is highlighted, with a step counter. On mobile each step shows its own photo.
Switched by a floating "Partner A B C" pill shown only while the section is on screen. Review-only: strip before Vercel.
New copy (pending review): the "You get" lines and the closing line of B.
Photos (real repo photos, not used elsewhere on this page): ivp/img/hd/scout_hd, rd_lt_i_trial, comm_hd, pilot_hd.
Idempotent. Usage: python3 iospartner.py <pubroot>
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
P = ROOT + '/svc-io-sense.html'

STEPS = [
    ('Global innovation network',
     'We identify and evaluate leading agricultural technologies with the greatest potential for the UAE.',
     'A shortlist of technologies matched to UAE conditions.',
     'ivp/img/hd/scout_hd.webp', 'A researcher evaluating a technology in the lab'),
    ('Validation &amp; testing',
     'Every technology is tested under real local and global conditions to validate performance and suitability.',
     'Performance data from real growing conditions, before you invest.',
     'ivp/img/hd/rd_lt_i_trial.webp', 'Crop trial rows in a greenhouse'),
    ('Strategic partnerships',
     'We bring together technology providers, researchers, government and industry to accelerate innovation.',
     'One team around your project, from provider to regulator.',
     'ivp/img/hd/comm_hd.webp', 'Partners meeting in a greenhouse'),
    ('Scaling &amp; deployment',
     'We manage the deployment with technical expertise and implementation support.',
     'A working solution on your farm, with support after go-live.',
     'ivp/img/hd/pilot_hd.webp', 'Aerial view of farm plots in the desert'),
]
B_END = 'From a global idea to a proven result on your farm.'

VAR_B = ('<div class="ptv_var" data-v="b"><ol class="ptb">' + ''.join(
    f'<li><span class="ptb_dot" aria-hidden="true"></span><span class="ptb_n">Step {k:02d}</span><h3>{t}</h3><p>{d}</p>'
    f'<div class="ptb_get"><span>You get</span><p>{g}</p></div></li>'
    for k, (t, d, g, _, _) in enumerate(STEPS, 1)) +
    f'</ol><div class="ptb_end"><span class="ptb_endDot" aria-hidden="true"></span><p>{B_END}</p></div></div>')

VAR_C = ('<div class="ptv_var" data-v="c" hidden><div class="ptc">'
         '<div class="ptc_media" aria-hidden="true">' + ''.join(
             f'<img src="{src}" alt="" loading="lazy"{" class=on" if k == 0 else ""}>' for k, (_, _, _, src, _) in enumerate(STEPS)) +
         '<div class="ptc_cap"><b class="ptc_cur">01</b><span>/ 04</span></div><div class="ptc_bar"><i></i></div></div>'
         '<ol class="ptc_list">' + ''.join(
             f'<li{" class=on" if k == 1 else ""} data-i="{k - 1}"><img class="ptc_mImg" src="{src}" alt="{alt}" loading="lazy">'
             f'<span class="ptc_n">{k:02d}</span><h3>{t}</h3><p>{d}</p>'
             f'<div class="ptc_get"><span>You get</span><p>{g}</p></div></li>'
             for k, (t, d, g, src, alt) in enumerate(STEPS, 1)) +
         '</ol></div></div>')

FAB = ('<nav class="ptv_fab" aria-label="Your innovation partner layout (review)"><span>Partner</span>'
       '<button type="button" data-v="a" aria-pressed="false">A</button>'
       '<button type="button" data-v="b" aria-pressed="true">B</button>'
       '<button type="button" data-v="c" aria-pressed="false">C</button></nav>')

L = 'rgba(89,84,83,.18)'
CSS = f'''<style id="iosPartnerCss">
#sv-process .ptv_var[hidden],#sv-process [data-ptv][hidden]{{display:none!important}}
/* B: journey track */
#sv-process .ptb{{list-style:none;margin:clamp(40px,4vw,64px) 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));column-gap:var(--G,32px);position:relative}}
#sv-process .ptb::before,#sv-process .ptb::after{{content:"";position:absolute;left:0;top:6px;height:2px;background:{L}}}
#sv-process .ptb::before{{right:0}}
#sv-process .ptb::after{{width:0;background:var(--io);transition:width 1.6s cubic-bezier(.2,.7,.2,1)}}
#sv-process .ptb[data-on]::after{{width:100%}}
#sv-process .ptb li{{position:relative;display:flex;flex-direction:column;padding-top:40px}}
#sv-process .ptb_dot{{position:absolute;left:0;top:0;width:14px;height:14px;border-radius:50%;background:#fff;border:2px solid var(--io);transition:background .3s}}
#sv-process .ptb[data-on] .ptb_dot{{background:var(--io)}}
#sv-process .ptb li:nth-child(2) .ptb_dot{{transition-delay:.4s}}
#sv-process .ptb li:nth-child(3) .ptb_dot{{transition-delay:.8s}}
#sv-process .ptb li:nth-child(4) .ptb_dot{{transition-delay:1.2s}}
#sv-process .ptb_n{{font-size:.75rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--io-ink);margin-bottom:14px}}
#sv-process .ptb h3{{margin:0 0 10px!important;font-size:clamp(1.25rem,1.7vw,1.625rem);font-weight:300;line-height:1.15;letter-spacing:-.02em;color:var(--charcoal)}}
#sv-process .ptb li>p{{margin:0!important;font-size:.9375rem;line-height:1.6;color:var(--grey-ink);text-wrap:pretty}}
#sv-process .ptb_get{{margin-top:auto;padding:16px 18px;background:#f1f1f1;border-left:2px solid var(--io)}}
#sv-process .ptb li{{gap:0}}
#sv-process .ptb li>p{{margin-bottom:24px!important}}
#sv-process .ptb_get span,#sv-process .ptc_get span{{display:block;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink);margin-bottom:6px}}
#sv-process .ptb_get p,#sv-process .ptc_get p{{margin:0!important;font-size:.9375rem;line-height:1.5;color:var(--charcoal);text-wrap:pretty}}
#sv-process .ptb_end{{margin-top:clamp(32px,3vw,48px);display:flex;align-items:center;gap:16px;padding:20px 24px;background:var(--io-ink);color:#fff}}
#sv-process .ptb_endDot{{flex:0 0 14px;width:14px;height:14px;border-radius:50%;background:var(--io);box-shadow:0 0 0 4px rgba(255,255,255,.18)}}
#sv-process .ptb_end p{{margin:0!important;font-size:clamp(1.125rem,1.5vw,1.375rem);font-weight:300;line-height:1.3;color:#fff}}
/* C: scroll story */
#sv-process .ptc{{margin-top:clamp(40px,4vw,64px);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G,32px);align-items:start}}
#sv-process .ptc_media{{grid-column:1/span 6;position:sticky;top:calc(50vh - min(34vw,560px)/2);aspect-ratio:6/5;max-height:560px;overflow:hidden;background:#e9e9e9}}
#sv-process .ptc_media img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.04);transition:opacity .6s,transform 1.2s}}
#sv-process .ptc_media img.on{{opacity:1;transform:none}}
#sv-process .ptc_cap{{position:absolute;left:0;bottom:0;display:flex;align-items:baseline;gap:6px;padding:14px 20px;background:var(--io-ink);color:#fff;font-variant-numeric:tabular-nums}}
#sv-process .ptc_cap b{{font-size:1.5rem;font-weight:300;letter-spacing:-.02em}}
#sv-process .ptc_cap span{{font-size:.875rem;opacity:.8}}
#sv-process .ptc_bar{{position:absolute;left:0;right:0;top:0;height:3px;background:rgba(255,255,255,.35)}}
#sv-process .ptc_bar i{{display:block;height:100%;width:25%;background:var(--io);transition:width .5s}}
#sv-process .ptc_list{{grid-column:8/span 5;list-style:none;margin:0;padding:0}}
#sv-process .ptc_list li{{min-height:min(52vh,460px);display:flex;flex-direction:column;justify-content:center;padding:28px 0 28px 28px;border-left:2px solid {L};opacity:.38;transition:opacity .4s,border-color .4s}}
#sv-process .ptc_list li.on{{opacity:1;border-left-color:var(--io)}}
#sv-process .ptc_mImg{{display:none}}
#sv-process .ptc_n{{font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io-ink);margin-bottom:12px;font-variant-numeric:tabular-nums}}
#sv-process .ptc_list h3{{margin:0 0 12px!important;font-size:clamp(1.5rem,2.2vw,2.25rem);font-weight:300;line-height:1.12;letter-spacing:-.025em;color:var(--charcoal)}}
#sv-process .ptc_list li>p{{margin:0 0 20px!important;font-size:1rem;line-height:1.6;color:var(--grey-ink);text-wrap:pretty}}
#sv-process .ptc_get{{padding-top:16px;border-top:1px solid {L}}}
@media (max-width:1100px){{
#sv-process .ptb{{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:40px}}
#sv-process .ptb::before,#sv-process .ptb::after{{display:none}}
#sv-process .ptb_dot{{background:var(--io)}}
#sv-process .ptc{{display:block}}
#sv-process .ptc_media{{display:none}}
#sv-process .ptc_list li{{min-height:0;opacity:1;border-left:0;padding:0 0 36px}}
#sv-process .ptc_mImg{{display:block;flex:none;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;margin-bottom:18px;border-top:3px solid var(--io)}}
}}
@media (max-width:640px){{#sv-process .ptb{{grid-template-columns:1fr}}}}
@media (prefers-reduced-motion:reduce){{#sv-process .ptb::after,#sv-process .ptc_media img{{transition:none}}}}
.ptv_fab{{position:fixed;right:16px;bottom:76px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}}
.ptv_fab[data-show]{{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}}
.ptv_fab span{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}}
.ptv_fab button{{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}}
.ptv_fab button[aria-pressed="true"]{{background:#3ca7d2;border-color:#3ca7d2;color:#fff}}
</style>'''

JS = '''<script id="iosPartnerJs">(function(){var sec=document.getElementById('sv-process'),f=document.querySelector('.ptv_fab');if(!sec||!f)return;document.body.appendChild(f);
var vars=[].slice.call(sec.querySelectorAll('[data-ptv],.ptv_var'));
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');vars.forEach(function(x){x.hidden=(x.getAttribute('data-ptv')||x.getAttribute('data-v'))!==v});[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
if(!('IntersectionObserver' in window)){f.setAttribute('data-show','');var t=sec.querySelector('.ptb');t&&t.setAttribute('data-on','');return}
new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec);
var tr=sec.querySelector('.ptb');if(tr)new IntersectionObserver(function(es,o){es.forEach(function(e){if(e.isIntersecting){tr.setAttribute('data-on','');o.disconnect()}})},{threshold:.35}).observe(tr);
var lis=[].slice.call(sec.querySelectorAll('.ptc_list li')),imgs=[].slice.call(sec.querySelectorAll('.ptc_media img')),cur=sec.querySelector('.ptc_cur'),bar=sec.querySelector('.ptc_bar i');
function act(i){lis.forEach(function(l,k){l.classList.toggle('on',k===i)});imgs.forEach(function(m,k){m.classList.toggle('on',k===i)});if(cur)cur.textContent=('0'+(i+1)).slice(-2);if(bar)bar.style.width=((i+1)/lis.length*100)+'%'}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)act(+e.target.getAttribute('data-i'))})},{rootMargin:'-45% 0px -45% 0px'});lis.forEach(function(l){io.observe(l)})})();</script>'''


def run():
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<style id="iosPartnerCss">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="iosPartnerJs">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<nav class="ptv_fab".*?</nav>', '', s, flags=re.S)
    s = re.sub(r'<div class="ptv_var" data-v="[bc]"( hidden)?>.*?<!--/ptv-->', '', s, flags=re.S)
    i = s.index('id="sv-process"')
    j = s.index('</section>', i)
    sec = s[i:j]
    old = '<div class="rt_var" data-v="a" data-vk="cards">'
    if 'data-ptv="a"' not in sec:
        assert old in sec
        sec = sec.replace(old, '<div class="rt_var" data-v="a" data-vk="cards" data-ptv="a" hidden>', 1)
    a0 = sec.rindex('<div', 0, sec.index('data-ptv="a"'))
    depth = 0
    for mm in re.compile(r'<(/?)div\b[^>]*>').finditer(sec, a0):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            a1 = mm.end()
            break
    sec = sec[:a1] + VAR_B + '<!--/ptv-->' + VAR_C + '<!--/ptv-->' + sec[a1:]
    s = s[:i] + sec + s[j:]
    k = s.rfind('</body>')
    k = k if k >= 0 else len(s)
    s = s[:k] + CSS + FAB + JS + s[k:]
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', P)


if __name__ == '__main__':
    run()
