var root=document.querySelector('#rt-value .pbv[data-opt="B"] .pvb');
if(!root)return;
var tabs=[].slice.call(root.querySelectorAll('.rt_vtab')),panels=[].slice.call(root.querySelectorAll('.rt_vpanel')),cur=0;
function go(i,focus){cur=(i+tabs.length)%tabs.length;
tabs.forEach(function(t,k){var on=k===cur;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;if(on)t.setAttribute('data-on','');else t.removeAttribute('data-on')});
panels.forEach(function(p,k){if(k===cur){p.removeAttribute('hidden');var im=p.querySelector('img');if(im)im.loading='eager'}else p.setAttribute('hidden','')});
if(focus)tabs[cur].focus({preventScroll:true})}
tabs.forEach(function(t){t.addEventListener('click',function(){go(+t.getAttribute('data-i'))})});
root.querySelector('.rt_vtabs').addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();go(cur+d,true)}});
