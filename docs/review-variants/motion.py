"""Site-wide motion polish for the review artifact (owner 2026-12-18: no abrupt changes — page to page, state changes, form submit -> message, tabs).
1) cross-document View Transitions between pages (header held still), fade-in fallback;
2) same-document state changes (tabs, pills, filters, toggles, accordion buttons) and form submits run inside a View Transition;
3) <details> open/close animate their height. All off under prefers-reduced-motion. Idempotent."""
import re,glob,os
R='/tmp/claude-0/s/990018478509/scratchpad/pubroot/'
SKIP={'precision-breeding-b.html','technology-services-v3.html'}
CSS='''<style id="ioMotionCss">
@view-transition{navigation:auto}
@media (prefers-reduced-motion:no-preference){
#hdr{view-transition-name:io-hdr}
#v2fab{view-transition-name:io-vfab}
::view-transition-group(io-hdr),::view-transition-group(io-vfab){animation-duration:0s}
::view-transition-old(root){animation:io-vt-out .22s cubic-bezier(.4,0,1,1) both}
::view-transition-new(root){animation:io-vt-in .5s cubic-bezier(.2,.7,.2,1) both}
html.io-state::view-transition-old(root){animation:io-fade-out .26s ease both}
html.io-state::view-transition-new(root){animation:io-fade-in .34s ease both}
@keyframes io-vt-out{to{opacity:0}}
@keyframes io-vt-in{from{opacity:0;transform:translateY(14px)}}
@keyframes io-fade-out{to{opacity:0}}
@keyframes io-fade-in{from{opacity:0}}
html:not(.io-vt) body{animation:io-fade-in .45s ease both}
:root{interpolate-size:allow-keywords}
details:not(.ms_a):not(.s_mobileGroup)::details-content{height:0;overflow:clip;transition:height .38s cubic-bezier(.2,.7,.2,1),content-visibility .38s allow-discrete}
details:not(.ms_a):not(.s_mobileGroup)[open]::details-content{height:auto}
}
</style>'''
IMG=r'''<script id="ioImgRevealJs">(function(){
if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||!Element.prototype.animate)return;
var D=document,seen=new WeakMap(),SKIP='#hdr,.s_mobile,.io_sel,[data-no-reveal]';
function vis(i){return i.isConnected&&i.getClientRects().length>0}
function key(i){return i.currentSrc||i.src||''}
function snap(root){[].forEach.call((root.tagName==='IMG'?[root]:root.querySelectorAll('img')),function(i){seen.set(i,{v:vis(i),s:key(i)})})}
function reveal(i){if(i.closest(SKIP))return;if(!i.complete||!i.naturalWidth){i.addEventListener('load',function(){reveal(i)},{once:true});return}var r=i.getBoundingClientRect();if(r.width<40||r.height<40)return;if(r.bottom<0||r.top>innerHeight){if(window.IntersectionObserver){i.style.clipPath='inset(100% 0 0 0)';var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();i.style.clipPath='';play(i)}},{rootMargin:'0px 0px -8% 0px'});io.observe(i);setTimeout(function(){if(i.style.clipPath&&!i.getClientRects().length){io.disconnect();i.style.clipPath=''}},15000)}return}play(i)}
function play(i){
 i.animate([{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0 0 0 0)'}],{duration:800,easing:'cubic-bezier(.65,0,.35,1)'});
 i.animate([{transform:'scale(1.08)',offset:0},{transform:'scale(1)'}],{duration:1100,easing:'cubic-bezier(.2,.7,.2,1)',composite:'add'});}
var q=new Set(),raf=0;
function flush(){raf=0;q.forEach(function(root){if(!root.isConnected)return;[].forEach.call((root.tagName==='IMG'?[root]:root.querySelectorAll('img')),function(i){var o=seen.get(i),v=vis(i),k=key(i);if(o&&v&&(!o.v||(o.s&&k&&o.s!==k)))reveal(i);seen.set(i,{v:v,s:k})})});q.clear()}
function queue(n){if(n.nodeType!==1)return;q.add(n.tagName==='IMG'?n:(n.parentElement||n));if(!raf)raf=requestAnimationFrame(function(){requestAnimationFrame(flush)})}
function start(){snap(D.body);new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==='childList'){m.addedNodes.forEach(function(n){if(n.nodeType===1){[].forEach.call(n.tagName==='IMG'?[n]:n.querySelectorAll('img'),function(i){seen.set(i,{v:false,s:''})});queue(n)}})}else queue(m.target)})}).observe(D.body,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden','class','open','data-on','data-active','data-v','data-opt','aria-hidden','aria-selected','aria-expanded','src','srcset']});
 addEventListener('scroll',function(){/* images scrolled into view are the site's own scroll reveals, not ours */},{passive:true})}
if(D.readyState==='complete')setTimeout(start,300);else addEventListener('load',function(){setTimeout(start,300)});
})();</script>'''
JS=r'''<script id="ioMotionJs">(function(){
if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||!document.startViewTransition)return;
var D=document,H=D.documentElement;if('onpagereveal' in window)H.classList.add('io-vt');
var busy=false,pass=false;
var SEL='[role="tab"],button[aria-pressed],button[aria-selected],button[aria-expanded],.pbv_sw button,.rt_fab button,.cx_fab button,.v2_vfab button,.chip_fab button,[data-pick],[data-v]:is(button),[data-opt]:is(button)';
var NO='#hdr,.s_mobile,.io_sel,.k_dots,.k_slides,.cy_th,.cy_prev,.cy_next,[data-no-vt],.s_menu,.n3_menu';
function vt(fn){if(busy){fn();return}busy=true;H.classList.add('io-state');var t;try{t=D.startViewTransition(fn)}catch(e){busy=false;H.classList.remove('io-state');fn();return}t.finished.finally(function(){busy=false;H.classList.remove('io-state')})}
D.addEventListener('click',function(e){if(pass||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey)return;var b=e.target.closest&&e.target.closest(SEL);if(!b||b.closest(NO)||b.disabled)return;if(b.tagName==='A'||(b.tagName==='BUTTON'&&(b.type==='submit'||b.type==='reset')))return;
e.preventDefault();e.stopImmediatePropagation();vt(function(){pass=true;try{b.click()}finally{pass=false}})},true);
D.addEventListener('submit',function(e){var f=e.target;if(pass||!f||f.method==='get'&&f.action&&!f.hasAttribute('novalidate')&&!f.id)return;
e.preventDefault();e.stopImmediatePropagation();vt(function(){pass=true;var ev;try{ev=new SubmitEvent('submit',{bubbles:true,cancelable:true,submitter:e.submitter||null})}catch(x){ev=new Event('submit',{bubbles:true,cancelable:true})}var ok=f.dispatchEvent(ev);pass=false;if(ok)HTMLFormElement.prototype.submit.call(f)})},true);
})();</script>'''
n=0
for f in sorted(glob.glob(R+'*.html')):
    if os.path.basename(f) in SKIP: continue
    s=open(f).read()
    s=re.sub(r'<style id="ioMotionCss">.*?</style>','',s,flags=re.S);s=re.sub(r'<script id="ioMotionJs">.*?</script>','',s,flags=re.S);s=re.sub(r'<script id="ioImgRevealJs">.*?</script>','',s,flags=re.S)
    if '</head>' in s: s=s.replace('</head>',CSS+'</head>',1)
    else: s=s+CSS
    k=s.rfind('</body>');s=(s[:k]+JS+IMG+s[k:]) if k>=0 else s+JS+IMG
    open(f,'w').write(s);n+=1
print(n,'pages')
