/* V2 variations: page components. Every state button keeps the scroll position (holdTop script on the page). */
(function(){
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function arrows(list,ev,cur,go){var k=ev.key,n=list.length,i=cur;if(k==='ArrowRight'||k==='ArrowDown')i=(cur+1)%n;else if(k==='ArrowLeft'||k==='ArrowUp')i=(cur-1+n)%n;else if(k==='Home')i=0;else if(k==='End')i=n-1;else return;ev.preventDefault();go(i);list[i].focus({preventScroll:true})}

/* dot sieve */
$$('.v2_dots').forEach(function(d){var n=+getComputedStyle(d).getPropertyValue('--n')||+(d.getAttribute('style')||'').replace(/\D/g,'');for(var i=0;i<n;i++)d.appendChild(document.createElement('i'))});

/* discipline filter */
var fl=$('.v2_chips'),st=$('.v2_stages');
if(fl&&st){$$('.v2_chip',fl).forEach(function(b){b.addEventListener('click',function(){var d=b.dataset.d;$$('.v2_chip',fl).forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
if(d==='all'){st.removeAttribute('data-f');$$('.is-on',st).forEach(function(x){x.classList.remove('is-on')});return}
st.setAttribute('data-f',d);$$(':scope>li',st).forEach(function(li){li.classList.toggle('is-on',(' '+li.dataset.d+' ').indexOf(' '+d+' ')>-1);$$('ul li',li).forEach(function(t){t.classList.toggle('is-on',t.dataset.d===d)})})})})}

/* accordion: one open at a time */
$$('.v2_acc').forEach(function(a){var items=$$('.v2_accI',a);items.forEach(function(it){$('button',it).addEventListener('click',function(){var open=it.dataset.on==='true';items.forEach(function(x){x.dataset.on='false';$('button',x).setAttribute('aria-expanded','false')});if(!open){it.dataset.on='true';$('button',it).setAttribute('aria-expanded','true')}})})});

/* generic tab set: [data-v2tabs] holds buttons[data-i]; panels [data-v2panel] siblings by index */
function tabset(bar,panels,imgs,extra){var bs=$$('button[data-i]',bar),cur=0;
function go(i){cur=i;bs.forEach(function(b,j){var on=j===i;b.setAttribute('aria-selected',on?'true':'false');b.setAttribute('aria-checked',on?'true':'false');b.tabIndex=on?0:-1});panels.forEach(function(p,j){p.dataset.on=j===i?'true':'false'});if(imgs)imgs.forEach(function(m,j){m.dataset.on=j===i?'true':'false'});bar.style.setProperty('--i',i);if(extra)extra(i,bs.length)}
bs.forEach(function(b,j){b.addEventListener('click',function(){go(j)});b.addEventListener('keydown',function(e){arrows(bs,e,cur,go)})});return go}

/* pathway stepper */
var sb=$('.v2_stepBar');
if(sb){var nav=$$('.v2_navB');var go=tabset(sb,$$('.v2_stepP'),$$('.v2_stepImgs img'),function(i,n){nav[0].disabled=i===0;nav[1].disabled=i===n-1});
var cur=0;sb.addEventListener('click',function(){cur=+sb.style.getPropertyValue('--i')||0});
nav.forEach(function(b){b.addEventListener('click',function(){cur=Math.max(0,Math.min(7,(+sb.style.getPropertyValue('--i')||0)+(+b.dataset.dir)));go(cur)})})}

/* service / need finder (#21) and centre picker (#17) use the same pattern */
$$('[data-v2pick]').forEach(function(box){var bar=$('[data-v2bar]',box);if(!bar)return;tabset(bar,$$('[data-v2panel]',box),$$('[data-v2img]',box))});
var tp=$('[data-v2title]');if(tp){var T=tp.getAttribute('data-v2title');document.title=T;addEventListener('load',function(){setTimeout(function(){document.title=T},50)})}
})();
