var w=document.querySelector('#pb-model .pbv[data-opt="B"] .pbb_wrap');if(!w)return;
var ps=[].slice.call(w.querySelectorAll('.pbb_p'));
function open(p){ps.forEach(function(x){var on=x===p;x.classList.toggle('is-on',on);x.querySelector('.pbb_t').setAttribute('aria-expanded',on?'true':'false')})}
w.addEventListener('click',function(e){var t=e.target.closest('.pbb_t');if(!t)return;e.preventDefault();open(t.closest('.pbb_p'))});
w.addEventListener('keydown',function(e){var t=e.target.closest('.pbb_t');if(!t)return;var i=ps.indexOf(t.closest('.pbb_p')),j=-1;
if(e.key==='ArrowRight'||e.key==='ArrowDown')j=Math.min(ps.length-1,i+1);else if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=Math.max(0,i-1);if(j<0)return;e.preventDefault();open(ps[j]);ps[j].querySelector('.pbb_t').focus({preventScroll:true})});