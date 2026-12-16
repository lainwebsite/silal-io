var root=document.querySelector('#model .pbv[data-opt="B"] .cmb');if(!root)return;
var tabs=[].slice.call(root.querySelectorAll('.cmb_t')),panels=[].slice.call(root.querySelectorAll('.cmb_p'));
function show(i,focus){tabs.forEach(function(t,k){var on=k===i;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;if(on&&focus)t.focus({preventScroll:true})});
panels.forEach(function(p,k){var on=k===i;p.classList.toggle('is-on',on);if(on)p.removeAttribute('aria-hidden');else p.setAttribute('aria-hidden','true')})}
tabs.forEach(function(t,k){t.addEventListener('click',function(){show(k)});t.addEventListener('keydown',function(e){var n=null;if(e.key==='ArrowDown'||e.key==='ArrowRight')n=(k+1)%tabs.length;else if(e.key==='ArrowUp'||e.key==='ArrowLeft')n=(k-1+tabs.length)%tabs.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();show(n,true)}})});
document.addEventListener('pbv:show',function(e){if(e.detail&&e.detail.id==='model'&&e.detail.opt==='B'){root.querySelectorAll('img').forEach(function(im){im.loading='eager'})}});
