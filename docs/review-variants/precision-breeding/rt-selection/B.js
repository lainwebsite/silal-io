var root=document.querySelector('#rt-selection .pbv[data-opt="B"] .dbb');
if(!root)return;
var tabs=[].slice.call(root.querySelectorAll('.dbb_tab')),pills=[].slice.call(root.querySelectorAll('.dbb_pill')),
imgs=[].slice.call(root.querySelectorAll('.dbb_img')),panels=[].slice.call(root.querySelectorAll('.dbb_panel')),
arrows=[].slice.call(root.querySelectorAll('.dbb_arrow')),cur=0,n=tabs.length;
function go(i,focus){i=Math.max(0,Math.min(n-1,i));cur=i;
tabs.forEach(function(t,k){t.setAttribute('aria-selected',k===i?'true':'false');t.tabIndex=k===i?0:-1});
pills.forEach(function(p,k){p.setAttribute('aria-pressed',k===i?'true':'false')});
imgs.forEach(function(m,k){m.classList.toggle('is-on',k===i);if(k===i)m.loading='eager'});
panels.forEach(function(p,k){p.classList.toggle('is-on',k===i)});
arrows[0].disabled=i===0;arrows[1].disabled=i===n-1;
if(focus)tabs[i].focus({preventScroll:true})}
root.addEventListener('click',function(e){var b=e.target.closest('.dbb_tab,.dbb_pill,.dbb_arrow');if(!b)return;
if(b.classList.contains('dbb_arrow'))go(cur+ +b.getAttribute('data-d'));else go(+b.getAttribute('data-i'))});
root.querySelector('.dbb_tabs').addEventListener('keydown',function(e){var k=e.key,d=k==='ArrowDown'||k==='ArrowRight'?1:k==='ArrowUp'||k==='ArrowLeft'?-1:0;
if(k==='Home'){e.preventDefault();go(0,true)}else if(k==='End'){e.preventDefault();go(n-1,true)}else if(d){e.preventDefault();go(cur+d,true)}});
document.addEventListener('pbv:show',function(e){if(e.detail.id==='rt-selection'&&e.detail.opt==='B')imgs.forEach(function(m){m.loading='eager'})});
go(0);
