var root=document.querySelector('#rt-seed .pbv[data-opt="C"]');if(!root)return;
var ts=[].slice.call(root.querySelectorAll('.phc_t')),its=[].slice.call(root.querySelectorAll('.phc_item')),cur=0;
function go(i){cur=(i+ts.length)%ts.length;ts.forEach(function(t,k){t.setAttribute('aria-pressed',k===cur?'true':'false')});its.forEach(function(it,k){var on=k===cur;it.classList.toggle('is-on',on);if(on)it.removeAttribute('aria-hidden');else it.setAttribute('aria-hidden','true')})}
ts.forEach(function(t,k){t.addEventListener('click',function(e){e.preventDefault();go(k)})});
var p=root.querySelector('.phc_prev'),n=root.querySelector('.phc_next');
p&&p.addEventListener('click',function(e){e.preventDefault();go(cur-1)});n&&n.addEventListener('click',function(e){e.preventDefault();go(cur+1)});
