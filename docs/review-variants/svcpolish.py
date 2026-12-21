"""Service template polish, owner review 2026-12-21 (run after svctemplate.py; iO Sense only gets the tablet head fix).

Analytical Services
1. Why test (#sv-challenge): new variation B "possible cause -> which test tells you": each of the 6 causes is paired
   with the iO tests that identify it (taken from the page's own Our services panels); each test chip opens that test
   in Our services. Result band: "Without testing" pills + one line and a link to all tests. A = the current photo +
   list layout. Pill "Why test A B" (shown while the section is on screen, B default). Review-only: strip before Vercel.
2. Prepare your sample (#sv-prep): a photo per sample type in the active panel (cols right, 4:3).
3. Our services (#sv-capabilities): a photo per test in the active panel, beside the title (3 columns, 4:3).
Program Management
4. The framework (#sv-capabilities): a photo per step, same placement as 3.
Facility Management
5. Find the right space (#sv-finder): clearer hierarchy, one 12-column row per need: big step number + "I need to" +
   goal (cols 1-4) -> arrow (col 5) -> what fits (cols 6-9) -> photo (cols 10-12).
6. Research and testing facilities (#sv-capabilities): the full-width photo above the text is replaced by the same
   placement as 3 (text beside a 4-column photo, text no longer squeezed under it); panel 05 gets a photo.
Photo audit (no photo, or the same scene, twice on one page): FM finder 02/03, FM facilities 01/03, FM process
steps 3/4, AS case 2 and PM case 3 (same greenhouse as the PM offer photo) swapped. See PHOTOS below.
Tablets (901-1100px): section heads stack (heading was squeezed to 4-6 lines), all 4 pages.
Idempotent. Usage: python3 svcpolish.py <pubroot>
"""
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
AS, PM, FM = 'svc-analytical-services', 'svc-program-management', 'svc-facility-management'
ARROW = ('<svg class="x_arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" '
         'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

CT_IMG = {
    AS: [('ivp/img/hd/s_opp.webp', 'A soil probe being used in the field'),
         ('ivp/img/area_water.webp', 'Hydroponic channels fed by irrigation water'),
         ('ivp/img/hd/s_biochar.webp', 'A researcher with plant trials on inputs'),
         ('ivp/img/hd/s_index.webp', 'A scientist at a microscope in the crop health laboratory'),
         ('ivp/img/hd/s_waste.webp', 'Seedlings in pots in the laboratory'),
         ('ivp/img/lt_i_mol.webp', 'Pipetting samples in the molecular laboratory'),
         ('ivp/img/lt_why.webp', 'A scientist examining a sample in the laboratory'),
         ('ivp/img/hd/s_bioprod.webp', 'Plants on racks in a growth chamber'),
         ('ivp/img/hd/s_compost.webp', 'Researchers reviewing a plant trial')],
    PM: [('ivp/img/fif_workshop.webp', 'Participants at an iO workshop'),
         ('ivp/img/fif_talk.webp', 'Partners discussing a programme design'),
         ('ivp/img/fif_group.webp', 'Innovators and partners gathered at Innovation Oasis'),
         ('ivp/img/chal_jury.webp', 'An audience following innovator pitches'),
         ('ivp/img/fif_tour.webp', 'A field visit to trial sites'),
         ('ivp/img/fif_launch.webp', 'Partners at a programme launch')],
    FM: [('ivp/img/hd/s_hero.webp', 'Aerial view of open fields and test beds'),
         ('img/svc/fm_green.webp', 'Research greenhouse'),
         ('ivp/img/acc_green.webp', 'Crops under protective netting'),
         ('img/svc/an_chamber.webp', 'Growth chamber room'),
         ('ivp/img/lt_s_farm.webp', 'Trial crops being established and maintained')],
}
PREP_IMG = [('ivp/img/lt_i_soil.webp', 'Preparing a soil sample in the laboratory'),
            ('ivp/img/inc_pots.webp', 'Hydroponic containers with water samples'),
            ('img/coe/arc_leaf.webp', 'Close-up of a crop plant and its leaves'),
            ('img/coe/arc_cucumber.webp', 'A cucumber plant checked for disease'),
            ('ivp/img/chal_seed.webp', 'A seedling emerging from the soil')]
# (page, section, old src, new src, new alt): photos that repeated a scene already on the page
SWAPS = [
    (FM, 'sv-finder', 'img/svc/fm_lobbyev.webp', 'ivp/img/fif_audience.webp', 'An audience at an event at Innovation Oasis'),
    (FM, 'sv-finder', 'img/svc/fm_board.webp', 'img/coe/cea_office2.webp', 'A shared project workspace at Innovation Oasis'),
    (FM, 'sv-process', 'ivp/img/fif_table.webp', 'ivp/img/fif_listen.webp', None),
    (FM, 'sv-process', 'img/coe/cea_office.webp', 'ivp/img/fif_idea.webp', None),
    (AS, 'sv-cases', 'img/svc/an_equip.webp', 'img/coe/arc_lab.webp', None),
    (PM, 'sv-cases', 'ivp/img/hd/rd_lt_i_trial.webp', 'ivp/img/inc_pots.webp', 'A hydroponic crop trial at Innovation Oasis'),
]

# Why test B: cause -> tests (indexes into Our services: 0 soil, 1 water, 3 plant & disease, 5 molecular, 7 chambers)
TESTS = ['Soil analysis', 'Water analysis', 'Compost, fertiliser &amp; biochar', 'Plant &amp; disease diagnostics',
         'Seed health &amp; quality', 'Molecular &amp; genetic', 'Food technology', 'Growth chambers', 'Research support']
CAUSE_TESTS = [[0, 3], [0, 1], [0, 1], [3, 7], [3, 5], [0, 3]]
WT_HEAD = ('Possible cause', 'Which test tells you')
WT_RES_LAB = 'Without testing'
WT_RES_LINE = 'Test first, then treat the cause, not the symptom.'
WT_ALL = 'See all tests'

L = 'var(--line,rgba(89,84,83,.18))'

CSS_CT = f'''
/* photo beside the panel title (AS services, PM framework, FM facilities) */
section h3{{text-wrap:balance}}
#sv-capabilities .ct_top{{display:grid;grid-template-columns:minmax(0,1fr);align-items:start}}
#sv-capabilities .ct_top>.ct_img{{margin:0;overflow:hidden;background:#e9e9e9;aspect-ratio:16/9;order:-1}}
#sv-capabilities .ct_top>.ct_img img{{width:100%;height:100%;object-fit:cover;display:block}}
@media (min-width:901px) and (max-width:1100px){{#sv-capabilities .ct_top>.ct_img{{aspect-ratio:21/9}}}}
/* phones/tablets: the panel is as tall as the open tab, not the longest one */
@media (max-width:900px){{
#sv-capabilities .ct_panels{{position:relative}}
#sv-capabilities .ct_pan:not([data-on]){{position:absolute;left:0;right:0;top:0}}
}}
@media (min-width:1101px){{
#sv-capabilities .ct_top{{grid-template-columns:minmax(0,1fr) calc(3 * var(--c) + 2 * var(--G));column-gap:var(--G);padding:clamp(28px,3.2vw,48px) var(--G) 0 0}}
#sv-capabilities .ct_top>.ct_img{{order:0;aspect-ratio:4/3}}
#sv-capabilities .ct_top>.ct_pHead{{padding-top:0!important;padding-right:0!important;grid-template-columns:1fr;row-gap:18px}}
#sv-capabilities .ct_top .ct_big{{font-size:clamp(3rem,4.2vw,4rem)}}
#sv-capabilities .ct_top+.ct_pBody{{padding-top:clamp(24px,2.6vw,36px)}}
/* a panel with only a title (FM facilities): bigger photo, text centred beside it */
#sv-capabilities .ct_pan:not(:has(.ct_pBody)) .ct_top{{grid-template-columns:minmax(0,1fr) calc(4 * var(--c) + 3 * var(--G));align-items:center;padding-bottom:clamp(28px,3.2vw,48px)}}
#sv-capabilities .ct_pan:not(:has(.ct_pBody)) .ct_top>.ct_pHead{{padding-bottom:0!important}}
}}'''

CSS_PREP = f'''
/* photo per sample type */
#sv-prep .pt_img{{margin:0 0 clamp(20px,2.4vw,32px);overflow:hidden;background:#e9e9e9;aspect-ratio:16/9}}
#sv-prep .pt_img img{{width:100%;height:100%;object-fit:cover;display:block}}
@media (min-width:1101px){{
#sv-prep .pt_pan:not([hidden]){{display:grid;grid-template-columns:minmax(0,1fr) 34%;column-gap:clamp(32px,3.4vw,56px);grid-template-areas:"ph img" "list img" "foot foot";align-items:start}}
#sv-prep .pt_ph{{grid-area:ph}}
#sv-prep .pt_list{{grid-area:list;columns:2!important}}
#sv-prep .pt_img{{grid-area:img;margin:0;aspect-ratio:4/3}}
#sv-prep .pt_foot{{grid-area:foot}}
}}'''

CSS_WT = f'''
/* Why test B: cause -> test */
#sv-challenge [data-wt][hidden],#sv-challenge .wt_var[hidden]{{display:none!important}}
#sv-challenge .wt_var{{margin-top:clamp(32px,3.4vw,52px)}}
#sv-challenge .wt_hd{{display:none}}
#sv-challenge .wt_rows{{list-style:none;margin:0;padding:0;border-top:2px solid var(--io-ink)}}
#sv-challenge .wt_rows>li{{display:grid;grid-template-columns:40px minmax(0,1fr);gap:8px 12px;padding:22px 0;border-bottom:1px solid {L}}}
#sv-challenge .wt_n{{font-size:.8125rem;font-weight:500;letter-spacing:.12em;color:var(--io);padding-top:6px;font-variant-numeric:tabular-nums}}
#sv-challenge .wt_c h3{{margin:0 0 6px!important;font-size:clamp(1.25rem,1.6vw,1.5rem);font-weight:300;line-height:1.2;letter-spacing:-.015em;color:var(--charcoal)}}
#sv-challenge .wt_c p{{margin:0!important;font-size:.9375rem;line-height:1.6;color:var(--grey-ink);text-wrap:pretty}}
#sv-challenge .wt_t{{grid-column:2;display:flex;flex-wrap:wrap;gap:8px;align-content:center}}
#sv-challenge .wt_chip{{display:inline-flex;align-items:center;gap:8px;padding:9px 14px;border:1px solid rgba(26,111,150,.4);border-radius:999px;background:#fff;font:inherit;font-size:.875rem;line-height:1.2;color:var(--io-ink);cursor:pointer;transition:background .2s,color .2s,border-color .2s}}
#sv-challenge .wt_chip svg{{width:14px;height:14px}}
#sv-challenge .wt_chip:hover,#sv-challenge .wt_chip:focus-visible{{background:var(--io-ink);border-color:var(--io-ink);color:#fff}}
#sv-challenge .wt_res{{margin-top:clamp(28px,3vw,40px);display:grid;gap:24px;padding:clamp(24px,2.6vw,36px);background:var(--io-ink);color:#fff}}
#sv-challenge .wt_lab{{display:block;margin:0 0 12px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:#fff}}
#sv-challenge .wt_res .fw_pills li{{background:transparent;border-color:rgba(255,255,255,.5);color:#fff}}
#sv-challenge .wt_resR p{{margin:0 0 14px!important;font-size:clamp(1.125rem,1.5vw,1.375rem);font-weight:300;line-height:1.3;color:#fff}}
#sv-challenge .wt_all{{display:inline-flex;align-items:center;gap:8px;font-size:.9375rem;font-weight:500;color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.6);padding-bottom:2px}}
@media (min-width:1101px){{
#sv-challenge .wt_hd{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);padding-bottom:12px;font-size:.6875rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--io-ink)}}
#sv-challenge .wt_hd span:first-child{{grid-column:1/span 6}}
#sv-challenge .wt_hd span:last-child{{grid-column:8/span 5}}
#sv-challenge .wt_rows>li{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:center}}
#sv-challenge .wt_n{{grid-column:1;align-self:start}}
#sv-challenge .wt_c{{grid-column:2/span 5}}
#sv-challenge .wt_t{{grid-column:8/span 5}}
#sv-challenge .wt_res{{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--G);align-items:center}}
#sv-challenge .wt_resL{{grid-column:1/span 6}}
#sv-challenge .wt_resR{{grid-column:8/span 5}}
}}
.wt_fab{{position:fixed;right:16px;bottom:76px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .3s,visibility 0s .3s}}
.wt_fab[data-show]{{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}}
.wt_fab span{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}}
.wt_fab button{{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}}
.wt_fab button[aria-pressed="true"]{{background:#3ca7d2;border-color:#3ca7d2;color:#fff}}'''

CSS_FD = f'''
/* Find the right space: need -> what fits -> photo */
#sv-finder .fd_arrow{{display:none}}
#sv-finder .fd_n{{font-size:clamp(2rem,2.6vw,2.5rem)!important;font-weight:300!important;line-height:1!important;letter-spacing:-.04em!important;color:var(--io)!important}}
#sv-finder .fd_k{{align-self:end;padding-bottom:4px}}
@media (min-width:1101px){{
#sv-finder .fd_r{{grid-template-columns:repeat(12,minmax(0,1fr))!important;column-gap:var(--G)!important;align-items:center!important;transition:background .3s}}
#sv-finder .fd_need{{grid-column:1/span 4!important}}
#sv-finder .fd_arrow{{grid-column:5;justify-self:center;display:grid;place-items:center;width:48px;height:48px;border-radius:50%;border:1px solid rgba(26,111,150,.4);color:var(--io-ink);transition:background .3s,color .3s,border-color .3s}}
#sv-finder .fd_arrow svg{{width:18px;height:18px}}
#sv-finder .fd_r:hover .fd_arrow{{background:var(--io-ink);border-color:var(--io-ink);color:#fff}}
#sv-finder .fd_mid{{grid-column:6/span 4}}
#sv-finder .fd_img{{grid-column:10/span 3;aspect-ratio:4/3!important}}
}}'''

# tablets (901-1100px): the two-column section head squeezed the heading to 4-6 lines; stack it instead
CSS_TAB = '''
@media (min-width:901px) and (max-width:1100px){
section .cx_hrow:has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2)),section .cl_head:has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2)){grid-template-columns:minmax(0,1fr)!important;row-gap:20px!important}
section .cx_hrow:has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2))>div:first-child>:is(h2,h3,.x_h2),section .cl_head:has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2))>.cl_hL>:is(h2,h3,.x_h2){grid-column:1/-1!important;grid-row:auto!important;max-width:720px!important}
section .cx_hrow:has(>div:first-child>.c_eyebrow+:is(h2,h3,.x_h2))>.cx_hrowP,section .cl_head:has(>.cl_hL>.c_eyebrow+:is(h2,h3,.x_h2))>.cl_hR{grid-column:1/-1!important;grid-row:auto!important;justify-self:start!important;max-width:640px!important;width:auto!important;text-align:left!important}
}'''

JS_WT = '''<script id="svcPolishJs">(function(){var sec=document.getElementById('sv-challenge'),f=document.querySelector('.wt_fab');if(!sec||!f)return;document.body.appendChild(f);
var vars=[].slice.call(sec.querySelectorAll('[data-wt]'));
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');vars.forEach(function(x){x.hidden=x.getAttribute('data-wt')!==v});[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec);else f.setAttribute('data-show','');
function open(i){var cap=document.getElementById('sv-capabilities');if(!cap)return;var t=cap.querySelector('.ct_tab[data-i="'+i+'"]');var done=false;function pick(){if(!done&&t){done=true;t.click()}}var y=cap.getBoundingClientRect().top+scrollY-20;if(window.__lenis&&window.__lenis.scrollTo){window.__lenis.scrollTo(y,{force:true,onComplete:pick});setTimeout(pick,1600)}else{scrollTo({top:y,behavior:'smooth'});setTimeout(pick,900)}}
[].forEach.call(sec.querySelectorAll('.wt_chip'),function(c){c.addEventListener('click',function(){open(c.getAttribute('data-ct'))})});
var all=sec.querySelector('.wt_all');if(all)all.addEventListener('click',function(e){e.preventDefault();open(0)})})();</script>'''

FAB_WT = ('<nav class="wt_fab" aria-label="Why test layout (review)"><span>Why test</span>'
          '<button type="button" data-v="a" aria-pressed="false">A</button>'
          '<button type="button" data-v="b" aria-pressed="true">B</button></nav>')


# AS Our services: image placement variations (owner: "aku masih ganjel penempatan disitu")
# A = photo beside the title (v328), B = tall photo column on the left of the panel, C = no photo (default, recommended)
CSS_SVV = f'''
#sv-capabilities[data-svv="c"] .ct_top>.ct_img{{display:none}}
#sv-capabilities[data-svv="c"] .ct_top{{grid-template-columns:minmax(0,1fr)!important}}
@media (min-width:1101px){{
#sv-capabilities[data-svv="c"] .ct_top{{padding-right:0!important}}
#sv-capabilities[data-svv="b"] .ct_pan{{display:grid!important;grid-template-columns:calc(3 * var(--c) + 2 * var(--G)) minmax(0,1fr);grid-auto-rows:auto;align-content:start}}
#sv-capabilities[data-svv="b"] .ct_top{{display:contents}}
#sv-capabilities[data-svv="b"] .ct_top>.ct_img{{grid-column:1;grid-row:1/span 3;align-self:start;aspect-ratio:4/5;margin:clamp(28px,3.2vw,48px) 0 clamp(28px,3.2vw,48px) clamp(28px,3.4vw,52px);position:sticky;top:24px}}
#sv-capabilities[data-svv="b"] .ct_pHead,#sv-capabilities[data-svv="b"] .ct_pBody{{grid-column:2;padding-left:clamp(32px,3.2vw,52px)!important;padding-right:var(--G)!important}}
#sv-capabilities[data-svv="b"] .ct_pHead{{padding-top:clamp(28px,3.2vw,48px)!important}}
}}
.svv_fab{{bottom:76px}}'''
FAB_SVV = ('<nav class="wt_fab svv_fab" aria-label="Our services layout (review)"><span>Services</span>'
           '<button type="button" data-v="a" aria-pressed="false">A</button>'
           '<button type="button" data-v="b" aria-pressed="false">B</button>'
           '<button type="button" data-v="c" aria-pressed="true">C</button></nav>')
JS_SVV = '''<script id="svcSvvJs">(function(){var sec=document.getElementById('sv-capabilities'),f=document.querySelector('.svv_fab');if(!sec||!f)return;document.body.appendChild(f);
[].forEach.call(f.querySelectorAll('button'),function(b){b.addEventListener('click',function(){sec.setAttribute('data-svv',b.getAttribute('data-v'));[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-show','');else f.removeAttribute('data-show')})},{rootMargin:'-20% 0px -20% 0px'}).observe(sec);else f.setAttribute('data-show','')})();</script>'''


def section(s, sid):
    i = s.index(f'id="{sid}"')
    return i, s.index('</section>', i)


def ct_images(s, imgs):
    i, j = section(s, 'sv-capabilities')
    sec = s[i:j]
    sec = re.sub(r'<figure class="ct_img">.*?</figure>', '', sec, flags=re.S)       # this script's own, on re-run
    sec = re.sub(r'<div class="ct_img"><img[^>]*></div>', '', sec)                    # FM's full-width photo
    sec = re.sub(r'<div class="ct_top">(<div class="ct_pHead">.*?<div class="ct_pT">.*?</div></div>)</div>', r'\1', sec, flags=re.S)
    k = 0

    def rep(m):
        nonlocal k
        src, alt = imgs[k]
        k += 1
        return f'<div class="ct_top">{m.group(0)}<figure class="ct_img"><img src="{src}" alt="{alt}" loading="lazy"></figure></div>'
    sec = re.sub(r'<div class="ct_pHead">.*?<div class="ct_pT">.*?</div></div>', rep, sec, flags=re.S)
    assert k == len(imgs), (k, len(imgs))
    return s[:i] + sec + s[j:]


def prep_images(s):
    i, j = section(s, 'sv-prep')
    sec = re.sub(r'<figure class="pt_img">.*?</figure>', '', s[i:j], flags=re.S)
    k = 0

    def rep(m):
        nonlocal k
        src, alt = PREP_IMG[k]
        k += 1
        return m.group(0) + f'<figure class="pt_img"><img src="{src}" alt="{alt}" loading="lazy"></figure>'
    sec = re.sub(r'<div class="pt_ph">.*?</div>', rep, sec, flags=re.S)
    assert k == len(PREP_IMG), k
    return s[:i] + sec + s[j:]


def why_test(s):
    i, j = section(s, 'sv-challenge')
    sec = s[i:j]
    sec = re.sub(r'<div class="wt_var" data-wt="b">.*?<!--/wt-->', '', sec, flags=re.S)
    sec = sec.replace('<div class="chv_b" data-wt="a" hidden>', '<div class="chv_b">')
    causes = re.findall(r'<li><span class="chv_n">(\d+)</span><div><h3>(.*?)</h3>(?:<p>(.*?)</p>)?</div></li>', sec)
    assert len(causes) == 6, causes
    pills = re.search(r'<ul class="fw_pills">.*?</ul>', sec, re.S).group(0)
    rows = ''
    for (n, h, p), tests in zip(causes, CAUSE_TESTS):
        chips = ''.join(f'<button type="button" class="wt_chip" data-nohold data-ct="{t}">{TESTS[t]} {ARROW}</button>' for t in tests)
        rows += (f'<li><span class="wt_n">{n}</span><div class="wt_c"><h3>{h}</h3><p>{p}</p></div>'
                 f'<div class="wt_t" aria-label="{WT_HEAD[1]}">{chips}</div></li>')
    var_b = (f'<div class="wt_var" data-wt="b"><div class="wt_hd" aria-hidden="true"><span>{WT_HEAD[0]}</span><span>{WT_HEAD[1]}</span></div>'
             f'<ol class="wt_rows">{rows}</ol><div class="wt_res"><div class="wt_resL"><span class="wt_lab">{WT_RES_LAB}</span>{pills}</div>'
             f'<div class="wt_resR"><p>{WT_RES_LINE}</p><a href="#sv-capabilities" class="wt_all" data-nohold>{WT_ALL} {ARROW}</a></div></div></div><!--/wt-->')
    sec = sec.replace('<div class="chv_b">', '<div class="chv_b" data-wt="a" hidden>', 1)
    m = re.search(r'<div class="chv_b" data-wt="a" hidden>', sec)
    depth = 0
    for mm in re.compile(r'<(/?)div\b[^>]*>').finditer(sec, m.start()):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            end = mm.end()
            break
    sec = sec[:end] + var_b + sec[end:]
    return s[:i] + sec + s[j:]


def finder(s):
    i, j = section(s, 'sv-finder')
    sec = re.sub(r'<span class="fd_arrow"[^>]*>.*?</span>', '', s[i:j], flags=re.S)
    sec = sec.replace('</div><div class="fd_mid">', f'</div><span class="fd_arrow" aria-hidden="true">{ARROW}</span><div class="fd_mid">')
    return s[:i] + sec + s[j:]


def swaps(s, page):
    for pg, sid, old, new, alt in SWAPS:
        if pg != page:
            continue
        i, j = section(s, sid)
        sec = s[i:j]
        if old in sec:
            m = re.search(r'<img src="' + re.escape(old) + r'"( alt="[^"]*")?', sec)
            rep = f'<img src="{new}"' + (f' alt="{alt}"' if alt else (m.group(1) or ''))
            sec = sec[:m.start()] + rep + sec[m.end():]
        s = s[:i] + sec + s[j:]
    return s


def run(page):
    p = f'{ROOT}/{page}.html'
    s = open(p, encoding='utf-8').read()
    for tag in ('style id="svcPolishCss"', 'script id="svcPolishJs"'):
        name = tag.split()[0]
        s = re.sub(rf'<{tag}>.*?</{name}>', '', s, flags=re.S)
    s = re.sub(r'<script id="svcSvvJs">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<nav class="wt_fab.*?</nav>', '', s, flags=re.S)
    s = swaps(s, page)
    s = ct_images(s, CT_IMG[page])
    css = CSS_CT + CSS_TAB
    extra = ''
    if page == AS:
        s = prep_images(s)
        s = why_test(s)
        css += CSS_PREP + CSS_WT + CSS_SVV
        extra = FAB_WT + JS_WT + FAB_SVV + JS_SVV
        s = re.sub(r'<section([^>]*?) data-svv="[abc]"', r'<section\1', s)
        s = s.replace('id="sv-capabilities"', 'id="sv-capabilities" data-svv="c"', 1)
    if page == FM:
        s = finder(s)
        css += CSS_FD
    k = s.rfind('</body>')
    k = k if k >= 0 else len(s)
    s = s[:k] + f'<style id="svcPolishCss">{css}\n</style>' + extra + s[k:]
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', p)


def run_ios():
    p = f'{ROOT}/svc-io-sense.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<style id="svcPolishCss">.*?</style>', '', s, flags=re.S)
    k = s.rfind('</body>')
    s = s[:k] + f'<style id="svcPolishCss">{CSS_TAB}\n</style>' + s[k:]
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', p)


if __name__ == '__main__':
    for pg in (AS, PM, FM):
        run(pg)
    run_ios()
