"""Custom dropdown for every <select> in the review artifact (owner 2026-12-18: "semua form yang ada dropdown di design juga, jangan basic").
The native select stays in the form (hidden) for value + validation; a button + listbox replace its look. Idempotent."""
import re,sys,os
ROOT='/tmp/claude-0/s/990018478509/scratchpad/pubroot/'
PAGES=['contact.html','ivp-enquire.html','news.html']  # io-academy already has its own dropdown (select[data-dd])
CSS='''<style id="ioSelCss">
.io_sel{position:relative;display:block;width:100%}
.io_sel>select{position:absolute!important;inset:0;opacity:0!important;pointer-events:none!important;width:100%!important;height:100%!important}
.io_selBtn{all:unset;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;cursor:pointer;text-align:left;white-space:nowrap;overflow:hidden}
.io_selBtn>span{overflow:hidden;text-overflow:ellipsis}
.io_selBtn[data-empty]>span{opacity:.6}
.io_selBtn svg{flex:none;width:16px;height:16px;transition:transform .25s ease;color:#1a6f96}
.io_sel[data-open] .io_selBtn svg{transform:rotate(180deg)}
.io_selBtn:focus-visible{outline:2px solid #1a6f96;outline-offset:2px}
.io_selBtn[aria-invalid="true"]{box-shadow:inset 0 -2px 0 #c0392b}
.io_selList{position:absolute;left:0;min-width:max(100%,200px);top:calc(100% + 6px);z-index:80;margin:0;padding:6px;list-style:none;background:#fff;border:1px solid rgba(89,84,83,.12);box-shadow:0 12px 36px rgba(26,112,150,.14);max-height:320px;overflow:auto;opacity:0;transform:translateY(-4px);visibility:hidden;transition:opacity .18s ease,transform .18s ease,visibility 0s .18s;font-family:"Readex Pro",system-ui,sans-serif;text-align:left}
.io_sel[data-open] .io_selList{opacity:1;transform:none;visibility:visible;transition:opacity .18s ease,transform .18s ease}
.io_sel[data-up] .io_selList{top:auto;bottom:calc(100% + 6px)}
.io_selList li{white-space:nowrap!important;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:11px 14px;font-size:.9375rem;line-height:1.35;color:#595453;cursor:pointer}
.io_selList li[data-active]{background:#eef6fa;color:#1a6f96}
.io_selList li[aria-selected="true"]{color:#1a6f96;font-weight:500}
.io_selList li svg{flex:none;width:16px;height:16px;color:#1a6f96;visibility:hidden}
.io_selList li[aria-selected="true"] svg{visibility:visible}
</style>'''
JS=r'''<script id="ioSelJs">(function(){var CH='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 6l4 4 4-4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',OK='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',uid=0;
var COPY=['height','min-height','padding-top','padding-right','padding-bottom','padding-left','background-color','background-image','border-top','border-right','border-bottom','border-left','border-radius','font-family','font-size','font-weight','letter-spacing','color','box-shadow'];
function enh(s){if(s.__io||s.multiple||s.size>1||s.hasAttribute('data-dd'))return;s.__io=1;var c0=getComputedStyle(s),cs={};COPY.forEach(function(p){cs[p]=c0.getPropertyValue(p)});cs.h=s.offsetHeight;var w=document.createElement('div');w.className='io_sel';s.parentNode.insertBefore(w,s);w.appendChild(s);
var b=document.createElement('button');b.type='button';b.className='io_selBtn';b.setAttribute('aria-haspopup','listbox');b.setAttribute('aria-expanded','false');COPY.forEach(function(p){b.style.setProperty(p,cs[p])});if(cs.h)b.style.height=cs.h+'px';b.style.backgroundImage='none';if(parseFloat(cs['padding-right'])>30)b.style.paddingRight='16px';
var lab=s.closest('label');if(lab&&s.id){b.setAttribute('aria-labelledby',(lab.id||(lab.id='iosl'+(++uid))))}else if(s.getAttribute('aria-label'))b.setAttribute('aria-label',s.getAttribute('aria-label'));
var l=document.createElement('ul');l.className='io_selList';l.setAttribute('role','listbox');l.id='iosel'+(++uid);b.setAttribute('aria-controls',l.id);s.tabIndex=-1;s.setAttribute('aria-hidden','true');w.appendChild(b);w.appendChild(l);
var act=-1,items=[];function opts(){return [].filter.call(s.options,function(o){return !(o.value===''&&(s.required||o.disabled))})}
function build(){l.innerHTML='';items=opts().map(function(o){var li=document.createElement('li');li.setAttribute('role','option');li.innerHTML='<span></span>'+OK;li.firstChild.textContent=o.textContent;li.__o=o;li.addEventListener('mousedown',function(e){e.preventDefault()});li.addEventListener('click',function(){pick(o)});li.addEventListener('mousemove',function(){setAct(items.indexOf(li))});l.appendChild(li);return li});sync()}
function sync(){var o=s.options[s.selectedIndex];b.innerHTML='<span></span>'+CH;b.firstChild.textContent=o?o.textContent:'';if(!o||o.value==='')b.setAttribute('data-empty','');else b.removeAttribute('data-empty');items.forEach(function(li){li.setAttribute('aria-selected',li.__o.selected&&li.__o.value!==''?'true':'false')});b.setAttribute('aria-invalid',s.getAttribute('aria-invalid')||'false')}
function setAct(i){act=i;items.forEach(function(li,k){if(k===i){li.setAttribute('data-active','');b.setAttribute('aria-activedescendant',li.id=li.id||l.id+'o'+k);li.scrollIntoView({block:'nearest'})}else li.removeAttribute('data-active')})}
function open(){if(w.hasAttribute('data-open'))return;closeAll();var r=b.getBoundingClientRect();if(innerHeight-r.bottom<340&&r.top>340)w.setAttribute('data-up','');else w.removeAttribute('data-up');w.setAttribute('data-open','');b.setAttribute('aria-expanded','true');var k=items.findIndex(function(li){return li.__o.selected});setAct(k<0?0:k)}
function close(){w.removeAttribute('data-open');b.setAttribute('aria-expanded','false');b.removeAttribute('aria-activedescendant')}
function pick(o){s.value=o.value;s.dispatchEvent(new Event('input',{bubbles:true}));s.dispatchEvent(new Event('change',{bubbles:true}));sync();close();b.focus()}
b.addEventListener('click',function(){w.hasAttribute('data-open')?close():open()});
var q='',qt;b.addEventListener('keydown',function(e){var on=w.hasAttribute('data-open');if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!on){open();return}setAct(Math.max(0,Math.min(items.length-1,act+(e.key==='ArrowDown'?1:-1))))}else if(e.key==='Enter'||e.key===' '){if(on&&act>=0){e.preventDefault();pick(items[act].__o)}else if(!on){e.preventDefault();open()}}else if(e.key==='Escape'){if(on){e.preventDefault();close()}}else if(e.key==='Tab'){close()}else if(e.key.length===1){q+=e.key.toLowerCase();clearTimeout(qt);qt=setTimeout(function(){q=''},600);var k=items.findIndex(function(li){return li.textContent.toLowerCase().indexOf(q)===0});if(k>=0){if(!on)open();setAct(k)}}});
s.addEventListener('change',sync);s.addEventListener('focus',function(){b.focus()});new MutationObserver(sync).observe(s,{attributes:true,attributeFilter:['aria-invalid']});new MutationObserver(build).observe(s,{childList:true});var f=s.form;if(f)f.addEventListener('reset',function(){setTimeout(sync,0)});build()}
function closeAll(){[].forEach.call(document.querySelectorAll('.io_sel[data-open]'),function(w){w.removeAttribute('data-open');w.querySelector('.io_selBtn').setAttribute('aria-expanded','false')})}
document.addEventListener('click',function(e){if(!e.target.closest('.io_sel'))closeAll()});
function run(){[].forEach.call(document.querySelectorAll('select'),enh)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();if(document.fonts)document.fonts.ready.then(function(){});})();</script>'''
for p in PAGES:
    f=ROOT+p;s=open(f).read()
    s=re.sub(r'<style id="ioSelCss">.*?</style>','',s,flags=re.S);s=re.sub(r'<script id="ioSelJs">.*?</script>','',s,flags=re.S)
    s=s.replace('</head>',CSS+'</head>',1)
    k=s.rfind('</body>')
    s=(s[:k]+JS+s[k:]) if k>=0 else (s+JS)
    open(f,'w').write(s);print(p,'ok')
