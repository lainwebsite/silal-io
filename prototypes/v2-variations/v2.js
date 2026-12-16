/* V2 variations: page components. Every state button keeps the scroll position (holdTop script on the page). */
(function(){
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function arrows(list,ev,cur,go){var k=ev.key,n=list.length,i=cur;if(k==='ArrowRight'||k==='ArrowDown')i=(cur+1)%n;else if(k==='ArrowLeft'||k==='ArrowUp')i=(cur-1+n)%n;else if(k==='Home')i=0;else if(k==='End')i=n-1;else return;ev.preventDefault();go(i);list[i].focus({preventScroll:true})}

/* dot sieve */
$$('.v2_dots').forEach(function(d){var n=+getComputedStyle(d).getPropertyValue('--n')||+(d.getAttribute('style')||'').replace(/\D/g,'');for(var i=0;i<n;i++)d.appendChild(document.createElement('i'))});

/* accordion: one open at a time */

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

/* review layout switcher: pill shows while its section is on screen; switching never moves the page */
$$('.v2_vfab').forEach(function(f){var sec=document.getElementById(f.getAttribute('data-for'));if(!sec)return;document.body.appendChild(f);
if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)f.setAttribute('data-on','');else f.removeAttribute('data-on')})},{rootMargin:'-30% 0px -30% 0px'}).observe(sec)}else f.setAttribute('data-on','');
$$('button',f).forEach(function(b){b.addEventListener('click',function(ev){ev.preventDefault();var y=window.scrollY,v=b.getAttribute('data-v');$$('button',f).forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});$$('.v2_var',sec).forEach(function(x){if(x.getAttribute('data-v')===v)x.removeAttribute('hidden');else x.setAttribute('hidden','')});if(window.scrollY!==y)window.scrollTo(0,y);if(window.ScrollTrigger)ScrollTrigger.refresh()})})});
/* #7 research-area index: hover/focus/tap sets the active row (no scroll) */
$$('.v2_ix').forEach(function(l){var rs=$$('.v2_ixR',l);function on(r){rs.forEach(function(x){x.setAttribute('aria-pressed',x===r?'true':'false')})}
rs.forEach(function(r){r.addEventListener('mouseenter',function(){on(r)});r.addEventListener('focus',function(){on(r)});r.addEventListener('click',function(){on(r)})})});
})();
