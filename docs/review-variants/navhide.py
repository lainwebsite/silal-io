"""Header hides on scroll down, comes back on scroll up (owner 2026-12-21: "navbar ... jika di scrolling kebawah menghilang,
jika di scrolling atas baru muncul lagi"). Every page (header `#hdr`, both `.s_header` and the iO Academy `.header`).
- Hides only after the first ~120px and after at least 8px of downward travel; any upward travel of 8px shows it again.
- Stays visible while the mouse is over it, while it holds keyboard focus, and while a menu or dropdown is open
  (aria-expanded="true" inside the header, or the page scroll is locked by the mobile menu).
- Slides up/down in 0.35s with the site ease; no transition under reduced motion.
- Layout is not touched: pinned sections keep their own top offsets (they do not move up when the header hides).
Added at the end of <body>. Idempotent.

Usage: python3 navhide.py <folder> [page.html ...]   (default: every *.html in the folder)
"""
import glob
import os
import re
import sys

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
PAGES = sys.argv[2:] or sorted(os.path.basename(p) for p in glob.glob(ROOT + '/*.html'))

CSS = ('<style id="navHideCss">'
       '#hdr{transition:transform .35s cubic-bezier(.22,.8,.2,1);will-change:transform}'
       '#hdr[data-hide="true"]{transform:translateY(-100%)}'
       '@media (prefers-reduced-motion:reduce){#hdr{transition:none}}'
       '</style>')
JS = r'''<script id="navHideJs">(function(){
var h=document.getElementById('hdr');if(!h)return;
var last=window.scrollY||0,acc=0,ticking=false,TOP=120,STEP=8;
function locked(){var d=document.documentElement,b=document.body;
  return h.matches(':hover')||h.contains(document.activeElement)&&document.activeElement!==document.body||
    !!h.querySelector('[aria-expanded="true"]')||
    getComputedStyle(d).overflow==='hidden'||(b&&getComputedStyle(b).overflow==='hidden')||
    d.classList.contains('menu-open')||(b&&b.classList.contains('menu-open'));}
function set(v){if(h.getAttribute('data-hide')!==v)h.setAttribute('data-hide',v);}
function run(){ticking=false;var y=window.scrollY||0,d=y-last;last=y;
  if(y<TOP||locked()){acc=0;set('false');return;}
  if((d>0&&acc<0)||(d<0&&acc>0))acc=0;acc+=d;
  if(acc>STEP)set('true');else if(acc<-STEP)set('false');}
window.addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(run);}},{passive:true});
h.addEventListener('focusin',function(){set('false');});
set('false');})();</script>'''

for page in PAGES:
    P = f'{ROOT}/{page}'
    s = open(P, encoding='utf-8').read()
    if 'id="hdr"' not in s:
        print('skip (no #hdr)', page)
        continue
    s = re.sub(r'<style id="navHideCss">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="navHideJs">.*?</script>', '', s, flags=re.S)
    k = s.rfind('</body>')
    if k < 0:
        k = s.rfind('</html>')
    if k < 0:
        k = len(s)
    s = s[:k] + CSS + JS + s[k:]
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', page)
