var root=document.querySelector('#rt-value .pbv[data-opt="C"] .acc2');if(!root)return;
var cards=[].slice.call(root.querySelectorAll('.acc2_card')),bars=[].slice.call(root.querySelectorAll('.acc2_bar')),N=cards.length,cur=0;
var btns=root.querySelectorAll('.acc2_btn'),num=root.querySelector('.acc2_cur'),nt=root.querySelector('.acc2_nt'),nx=root.querySelector('.acc2_next');
function pad(n){return (n<10?'0':'')+n}
function go(i,f){i=Math.max(0,Math.min(N-1,i));cur=i;cards.forEach(function(c,k){var p=k-i;c.setAttribute('data-pos',p<0?-1:Math.min(p,3));if(p===0)c.removeAttribute('aria-hidden');else c.setAttribute('aria-hidden','true')});
bars.forEach(function(b,k){var on=k===i;b.setAttribute('aria-selected',on?'true':'false');b.tabIndex=on?0:-1});
btns[0].disabled=i===0;btns[1].disabled=i===N-1;num.textContent=pad(i+1);
if(i<N-1){nx.style.visibility='';nt.textContent=cards[i+1].querySelector('h3').textContent}else{nx.style.visibility='hidden'}
if(f)bars[i].focus({preventScroll:true})}
root.addEventListener('click',function(e){var b=e.target.closest('.acc2_bar');if(b){go(+b.dataset.i);return}var t=e.target.closest('.acc2_btn');if(t&&!t.disabled)go(cur+(+t.dataset.go))});
root.querySelector('.acc2_bars').addEventListener('keydown',function(e){var k=e.key,n=null;if(k==='ArrowRight'||k==='ArrowDown')n=cur+1;else if(k==='ArrowLeft'||k==='ArrowUp')n=cur-1;else if(k==='Home')n=0;else if(k==='End')n=N-1;if(n===null)return;e.preventDefault();go(n,true)});
var sx=null;root.querySelector('.acc2_deck').addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
root.querySelector('.acc2_deck').addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;sx=null;if(Math.abs(dx)>40)go(cur+(dx<0?1:-1))},{passive:true});
document.addEventListener('pbv:show',function(e){if(e.detail&&e.detail.id==='rt-value'&&e.detail.opt==='C'){root.querySelectorAll('img').forEach(function(im){im.loading='eager'})}});
go(0);