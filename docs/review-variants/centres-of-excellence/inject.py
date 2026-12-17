#!/usr/bin/env python3
"""Inject review-only section variations into a page.
usage: inject.py SRC.html DST.html
vars/<section-id>/<OPT>.html = markup that replaces everything in the section's .s_wrap AFTER its .x_head
(OPT = A, B, C ...). If A.html is missing, the page's own body is option A.
<OPT>.css / <OPT>.js optional. CSS must be scoped: #<id> .pbv[data-opt="X"] ...
JS runs once at load; when an option is shown, document gets event 'pbv:show' {detail:{id,opt,el}}.
The switch sits inside its own section (owner rule: variations only appear in their section)."""
import os,re,sys,glob
VD=os.path.dirname(os.path.abspath(__file__))
src,dst=sys.argv[1],sys.argv[2]
h=open(src,encoding='utf-8').read()
def close_div(s,start):
    # index just after the </div> matching the <div at start
    d=0;i=start
    for m in re.finditer(r'<(/?)div\b',s[start:]):
        d+= -1 if m.group(1) else 1
        if d==0: return start+m.end()+s[start+m.end():].index('>')+1
    raise ValueError
css_all='';js_all=''
for sd in sorted(glob.glob(os.path.join(VD,'*/'))):
    sid=os.path.basename(sd.rstrip('/'))
    opts=sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(sd+'*.html'))
    if not opts: continue
    m=re.search(r'<section[^>]*id="%s"[^>]*>'%re.escape(sid),h)
    if not m: print('skip',sid);continue
    sw=h.index('<div class="s_wrap',m.end()); swe=close_div(h,sw)
    cont_end=swe
    cands=[x for x in (h.find('<div class="x_head',sw),h.find('<div class="cx_hrow',sw),h.find('<div class="ch_numsHead',sw)) if 0<=x<swe]
    if not cands:  # section without its own head: options replace the whole .s_wrap body
        hd=hde=h.index('>',sw)+1
    else:
        hd=min(cands); hde=close_div(h,hd)
        ci=h.rfind('<div class="cx_in',sw,hd)  # CoE pages: head + body live inside .cx_in
        if ci!=-1: cont_end=close_div(h,ci)
    own=h[hde:cont_end-len('</div>')]
    bodies={'A':own}
    for o in opts: bodies[o]=open(sd+o+'.html',encoding='utf-8').read()
    keys=sorted(bodies)
    swh=('<div class="pbv_sw" role="tablist" aria-label="Section option"><span>Opsi</span>'+
         ''.join(f'<button type="button" role="tab" aria-selected="{"true" if k=="A" else "false"}" data-opt="{k}">{k}</button>' for k in keys)+'</div>')
    inner=''.join(f'<div class="pbv" data-opt="{k}"{"" if k=="A" else " hidden"}>{bodies[k]}</div>' for k in keys)
    open_tag=h[sw:h.index('>',sw)+1]
    ot=open_tag.replace('class="s_wrap','class="s_wrap pbv_wrap',1) if 'pbv_wrap' not in open_tag else open_tag
    h=h[:sw]+ot+swh+h[h.index('>',sw)+1:hd]+h[hd:hde]+inner+'</div>'+h[cont_end:]
    for k in keys:
        for ext in ('css','js'):
            f=sd+k+'.'+ext
            if os.path.exists(f):
                t=open(f,encoding='utf-8').read()
                if ext=='css': css_all+=f'/* {sid} {k} */\n'+t+'\n'
                else: js_all+=f'/* {sid} {k} */\n;(function(){{\n'+t+'\n})();\n'
    print('variants',sid,keys)
base='''.pbv_wrap{position:relative}
.pbv_sw{position:absolute;right:max(var(--gutter,24px), env(safe-area-inset-right, 0px));top:calc(-1 * clamp(44px,4.5vw,64px));z-index:5;display:flex;gap:4px;align-items:center;padding:4px 4px 4px 12px;border-radius:999px;background:#fff;box-shadow:0 2px 14px rgba(0,0,0,.12);font-family:"Readex Pro",Arial,sans-serif}
.pbv_sw span{font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#7f8284;margin-right:4px}
.pbv_sw button{border:0;background:none;cursor:pointer;padding:5px 12px;border-radius:999px;font:inherit;font-size:12px;color:#595453}
.pbv_sw button[aria-selected="true"]{background:#1a6f96;color:#fff}
.pbv[hidden]{display:none!important}
'''
swjs='''document.querySelectorAll('.pbv_sw').forEach(function(sw){var sec=sw.closest('section');sw.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;e.preventDefault();var o=b.getAttribute('data-opt'),el=null;sw.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected',x===b?'true':'false')});sec.querySelectorAll(':scope .pbv').forEach(function(v){var on=v.getAttribute('data-opt')===o;v.hidden=!on;if(on){el=v;v.querySelectorAll('img[loading="lazy"]').forEach(function(i){i.loading='eager';var u=i.getAttribute('src');i.removeAttribute('src');i.setAttribute('src',u)})}});document.dispatchEvent(new CustomEvent('pbv:show',{detail:{id:sec.id,opt:o,el:el}}));if(window.ScrollTrigger)ScrollTrigger.refresh();});});'''
h=re.sub(r'<style id="pbvCss">.*?</style>','',h,flags=re.S)
h=re.sub(r'<script id="pbvJs">.*?</script>','',h,flags=re.S)
h=re.sub(r'<style id="pbSelB">.*?</style>','',h,flags=re.S)
k=h.index('</head>');h=h[:k]+'<style id="pbvCss">/* review only: section variations */\n'+base+css_all+'</style>'+h[k:]
k=h.rindex('</body>');h=h[:k]+'<script id="pbvJs">'+swjs+'\n'+js_all+'</script>'+h[k:]
open(dst,'w',encoding='utf-8').write(h)
