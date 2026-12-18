"""Analytical Services 'Our services' (#sv-capabilities): connector between the active tab and the content panel (owner 2026-12-18: list and content should feel connected). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
CSS='''<style id="ctLinkCss">
#sv-capabilities .ct{position:relative}
#sv-capabilities .ct_link{position:absolute;left:0;top:0;width:0;height:2px;background:var(--io-ink);pointer-events:none;z-index:2;opacity:0;transition:top .45s cubic-bezier(.2,.7,.2,1),opacity .3s}
#sv-capabilities .ct_link[data-on]{opacity:1}
#sv-capabilities .ct_link::before{content:"";position:absolute;left:-1px;top:50%;width:0;height:0;border-top:9px solid transparent;border-bottom:9px solid transparent;border-left:9px solid var(--io-ink);transform:translateY(-50%)}
#sv-capabilities .ct_link::after{content:"";position:absolute;right:-6px;top:50%;width:10px;height:10px;border-radius:50%;background:var(--io-ink);box-shadow:0 0 0 4px rgba(26,111,150,.18);transform:translateY(-50%)}
@media (min-width:901px){
#sv-capabilities .ct_stage{border-top:0!important;border-left:3px solid var(--io-ink)}
#sv-capabilities .ct_tab[aria-selected="true"]{border-left-color:var(--io-ink)!important}
}
</style>'''
JS='''<script id="ctLinkJs">(function(){var ct=document.querySelector('#sv-capabilities .ct');if(!ct)return;var list=ct.querySelector('.ct_list'),stage=ct.querySelector('.ct_stage');if(!list||!stage)return;
var l=document.createElement('span');l.className='ct_link';l.setAttribute('aria-hidden','true');ct.appendChild(l);
function place(){var t=ct.querySelector('.ct_tab[aria-selected="true"]');var c=ct.getBoundingClientRect(),lr=list.getBoundingClientRect(),sr=stage.getBoundingClientRect();if(!t||sr.left<=lr.right+4){l.removeAttribute('data-on');return}var tr=t.getBoundingClientRect();
l.style.left=(lr.right-c.left)+'px';l.style.width=(sr.left-lr.right-3)+'px';l.style.top=(tr.top-c.top+tr.height/2-1)+'px';l.setAttribute('data-on','')}
new MutationObserver(place).observe(list,{subtree:true,attributes:true,attributeFilter:['aria-selected']});
addEventListener('resize',place);addEventListener('load',place);if(document.fonts)document.fonts.ready.then(place);setTimeout(place,300);place();})();</script>'''
s=re.sub(r'<style id="ctLinkCss">.*?</style>','',s,flags=re.S);s=re.sub(r'<script id="ctLinkJs">.*?</script>','',s,flags=re.S)
s=s.replace('</head>',CSS+'</head>',1)
k=s.rfind('</body>');s=(s[:k]+JS+s[k:]) if k>=0 else s+JS
open(P,'w').write(s);print('ok')
