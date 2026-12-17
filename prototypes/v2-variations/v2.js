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
/* CoE ecosystem: the IVP "What we evaluate" puzzle (copied verbatim from ivp-hub) */
(function(){
var sec=document.querySelector(".hp_ready"),D=sec&&sec.querySelector(".hp_dims");if(!D)return;
var NS="http://www.w3.org/2000/svg",svg=document.createElementNS(NS,"svg");svg.setAttribute("class","hp_puz");svg.setAttribute("aria-hidden","true");D.insertBefore(svg,D.firstChild);
/* knob shapes (u along the edge, v out of it) */
var KS_={s:[[-12,0],[-8,0,-7,6,-8,12],[-10,18,-18,20,-18,29],[-18,38,-10,42,0,42],[10,42,18,38,18,29],[18,20,10,18,8,12],[7,6,8,0,12,0]],
         r:[[-9,0],[-6,0,-5,5,-6,10],[-9,15,-17,17,-17,28],[-17,38,-9,42,0,42],[9,42,17,38,17,28],[17,17,9,15,6,10],[5,5,6,0,9,0]]};
/* top,right,bottom,left: 0 flat, 1 tab out, -1 socket */
var MODES={
 /* A: the Figma design (6716:9459): white pieces, hairline edges, small knobs */
 a:{E:[[0,1,-1,0],[0,0,1,-1],[1,1,0,0],[-1,0,0,-1]],K:"s",ks:.9,CR:[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],stroke:"#d9d9d9",w:1},
 /* B: blue outline, classic jigsaw pinwheel with round knobs */
 b:{E:[[0,-1,1,0],[0,0,-1,1],[-1,1,0,0],[1,0,0,-1]],K:"r",ks:1.5,CR:[[28,0,0,0],[0,28,0,0],[0,0,0,28].map(function(){return 0}),[0,0,28,0]],stroke:"#7cb0c8",w:1}
};
MODES.b.CR=[[28,0,0,0],[0,28,0,0],[0,0,0,28],[0,0,28,0]];
var hov=-1,HT=["#3ca7d2","#3ca7d2","#3ca7d2","#3ca7d2"];
function f(n){return Math.round(n*10)/10}
function piece(x,y,w,h,e,cr,K,ks){
  var C=[[x,y],[x+w,y],[x+w,y+h],[x,y+h]],Dv=[[1,0],[0,1],[-1,0],[0,-1]],N=[[0,-1],[1,0],[0,1],[-1,0]],d="";
  for(var i=0;i<4;i++){
    var a=C[i],b=C[(i+1)%4],dv=Dv[i],nv=N[i],nd=Dv[(i+1)%4],r0=cr[i],r1=cr[(i+1)%4];
    if(i===0)d+="M"+f(a[0]+dv[0]*r0)+" "+f(a[1]+dv[1]*r0);
    var mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,t=e[i];
    if(t){
      var bx=nv[0]*t,by=nv[1]*t,Q=function(u,v){return f(mx+dv[0]*u+bx*v)+" "+f(my+dv[1]*u+by*v)};
      d+=" L"+Q(K[0][0]*ks,0);
      for(var c=1;c<K.length;c++){var p=K[c];d+=" C"+Q(p[0]*ks,p[1]*ks)+" "+Q(p[2]*ks,p[3]*ks)+" "+Q(p[4]*ks,p[5]*ks)}
    }
    d+=" L"+f(b[0]-dv[0]*r1)+" "+f(b[1]-dv[1]*r1)+(r1?" Q"+f(b[0])+" "+f(b[1])+" "+f(b[0]+nd[0]*r1)+" "+f(b[1]+nd[1]*r1):"");
  }
  return d+"Z";
}
function draw(){
  var cells=D.querySelectorAll(".hp_cell"),m=MODES[sec.getAttribute("data-puz")||"a"];
  if(window.innerWidth<=900||cells.length!==4){D.classList.remove("hp_puzOn");svg.innerHTML="";return}
  var r0=D.getBoundingClientRect(),html="";
  svg.setAttribute("width",r0.width);svg.setAttribute("height",r0.height);svg.setAttribute("viewBox","0 0 "+r0.width+" "+r0.height);
  for(var i=0;i<4;i++){var r=cells[i].getBoundingClientRect();
    html+='<path d="'+piece(r.left-r0.left,r.top-r0.top,r.width,r.height,m.E[i],m.CR[i],KS_[m.K],m.ks)+'" fill="'+(i===hov?HT[i]:"none")+'" stroke="'+m.stroke+'" stroke-width="'+m.w+'" stroke-linejoin="round"/>';}
  svg.innerHTML=html;D.classList.add("hp_puzOn");
}
var tg=sec.querySelector(".pz_tg");
if(tg)tg.addEventListener("click",function(e){var b=e.target.closest("button[data-v]");if(!b)return;sec.setAttribute("data-puz",b.getAttribute("data-v"));[].forEach.call(tg.querySelectorAll("button"),function(x){x.setAttribute("aria-pressed",x===b)});draw()});
function setHov(i){hov=i;[].forEach.call(svg.querySelectorAll("path"),function(p,k){p.setAttribute("fill",k===i?HT[k]:"none")});[].forEach.call(D.querySelectorAll(".hp_cell"),function(c,k){c.classList.toggle("hp_dim",i>=0&&k!==i)});D.classList.toggle("hp_focus",i>=0)}
[].forEach.call(D.querySelectorAll(".hp_cell"),function(c,i){c.addEventListener("mouseenter",function(){setHov(i)});c.addEventListener("mouseleave",function(){setHov(-1)});c.addEventListener("focusin",function(){setHov(i)});c.addEventListener("focusout",function(){setHov(-1)})});
draw();addEventListener("load",draw);addEventListener("resize",draw);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(draw);
if(window.ResizeObserver)new ResizeObserver(draw).observe(D);
})();
/* #17 Our centres pinned split: page scroll moves the photo track up; the text follows the photo in view */
(function(){var W=document.querySelector('.v2_pinW');if(!W)return;
var st=W.querySelector('.v2_pinSt'),tr=W.querySelector('.v2_pinTrack'),ps=W.querySelectorAll('.v2_pinP'),num=W.querySelector('.v2_pinN span'),n=ps.length,cur=0,hd=document.querySelector('header');
var R=W.querySelector('.v2_pinR'),figs=W.querySelectorAll('.v2_pinF');
function mob(){return window.innerWidth<=900}
function layout(){
  if(mob()){W.style.height='';[].forEach.call(figs,function(f){f.style.transform='';f.style.zIndex='';f.style.removeProperty('--dim')});[].forEach.call(figs,function(f,i){var p=ps[i];if(p&&f.parentNode!==p){p.insertBefore(f,p.firstChild)}});return}
  [].forEach.call(figs,function(f){if(f.parentNode!==tr)tr.appendChild(f)});
  syncTop(true);update()}
function hdB(){if(!hd)return 64;var b=hd.getBoundingClientRect().bottom;return Math.max(0,Math.round(b))}
var lastTop=-1;function syncTop(force){var t=hdB();if(!force&&t===lastTop)return;lastTop=t;W.style.setProperty('--pinTop',t+'px');W.style.height=((window.innerHeight-t)*n)+'px'}
function set(i){if(i===cur)return;cur=i;[].forEach.call(ps,function(p,k){if(k===i)p.setAttribute('data-on','');else p.removeAttribute('data-on')});num.textContent=('0'+(i+1)).slice(-2)}
function update(){if(mob())return;syncTop();var r=W.getBoundingClientRect(),top=parseFloat(getComputedStyle(W).getPropertyValue('--pinTop'))||64,vh=window.innerHeight-top;
  var prog=Math.min(Math.max((top-r.top)/vh,0),n-1);
  [].forEach.call(figs,function(f,i){var d=i-prog,y,dim;
    if(d>0){y=Math.min(d,1)*100;dim=0}else{y=d*22;dim=Math.min(-d,1)*.55}
    f.style.transform='translate3d(0,'+y+'%,0)';f.style.zIndex=i+1;f.style.setProperty('--dim',dim.toFixed(3))});
  set(Math.min(n-1,Math.round(prog)))}
var raf=0;function onS(){if(!raf)raf=requestAnimationFrame(function(){raf=0;update()})}
addEventListener('scroll',onS,{passive:true});addEventListener('resize',layout);addEventListener('load',layout);layout();
})();
/* timelines draw in on scroll */
(function(){var gs=document.querySelectorAll('.v2_tlG');if(!gs.length||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}})},{threshold:.25});
gs.forEach(function(g){g.classList.add('v2_tla');io.observe(g)})})();
/* #7: fit head bodies so the last line ends at the right edge ("ujung ketemu ujung") */
(function(){if(!document.querySelector('.v2p'))return;
var SEL='#v2-hero .v2_lead,#v2-hero .v2_body,#v2-field .x_head .x_body,#v2-selection .x_head .x_body,#v2-approach .v2_oppR .x_body,#v2-data .x_head .x_body,#v2-pathway .x_head .x_body';
function groups(){var g=[];['#v2-hero .v2_heroTx','#v2-field .x_head','#v2-selection .x_head','#v2-approach .v2_oppR','#v2-data .x_head','#v2-pathway .x_head'].forEach(function(s){var r=document.querySelector(s);if(!r)return;var ps=[].slice.call(r.querySelectorAll(s.indexOf('hero')>-1?'.v2_lead,.v2_body':'.x_body'));if(ps.length)g.push(ps)});return g}
function lastFill(c,w){c.style.width=w+'px';var rg=document.createRange();rg.selectNodeContents(c);var rs=rg.getClientRects();if(!rs.length)return{n:0,f:1};var top=rs[rs.length-1].top,l=1e9,r=-1e9,tops={};for(var i=0;i<rs.length;i++){tops[Math.round(rs[i].top)]=1;if(Math.abs(rs[i].top-top)<2){l=Math.min(l,rs[i].left);r=Math.max(r,rs[i].right)}}var cl=c.getBoundingClientRect().left;return{n:Object.keys(tops).length,f:(r-cl)/w}}
function fitAll(){var desk=innerWidth>=901;groups().forEach(function(ps){
ps.forEach(function(p){p.style.width='';p.style.marginLeft='';p.style.maxWidth='';p.classList.remove('v2fit')});
if(!desk)return;var W=ps[0].getBoundingClientRect().width;if(!W)return;
var clones=ps.map(function(p){var c=document.createElement('div');var cs=getComputedStyle(p);c.className=p.className.replace('v2fit','');c.style.cssText='position:absolute;left:0;top:0;visibility:hidden;margin:0;max-width:none;opacity:1;transform:none;text-align:left!important;text-align-last:left!important;text-wrap:wrap!important;white-space:normal';c.innerHTML=p.textContent.replace(/\s+/g,' ').trim().replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/(\S*-\S*)/g,'<span style="white-space:nowrap">$1</span>').replace(/(^|\s)iO(?=[\s\u2019'])/g,'$1<span class="x_iO">iO</span>');p.parentNode.appendChild(c);return c});
var best=null;for(var w=Math.round(W*.8);w<=Math.round(W*1.2);w+=1){var worst=1,multi=false;for(var k=0;k<clones.length;k++){var m=lastFill(clones[k],w);if(m.n>1){multi=true;worst=Math.min(worst,m.f>.965?0:m.f)}}if(!multi)continue;var score=worst-Math.abs(w-W)/W*.25;if(!best||score>best.s)best={s:score,w:w,f:worst}}
clones.forEach(function(c){c.remove()});
if(!best||best.f<.8)return;
ps.forEach(function(p){p.style.maxWidth='none';p.style.width=best.w+'px';p.style.marginLeft=(W-best.w)+'px';var lines=p.querySelectorAll(':scope>div').length;p.classList.add('v2fit')});})}
var t;function go(){clearTimeout(t);t=setTimeout(fitAll,120)}
(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(go);addEventListener('load',go);addEventListener('resize',go)})();
/* #21 T&S "What do you need?": the needs list and the iO orbit share one state; the live spoke runs from iO to the best-fit service. Never scrolls the page. */
(function(){var box=document.querySelector('[data-tsfind]');if(!box)return;
var NS='http://www.w3.org/2000/svg',orb=box.querySelector('.ts_orbit'),hubEl=orb.querySelector('.ts_hub'),svg=box.querySelector('.ts_lines'),opts=[].slice.call(box.querySelectorAll('.ts_opts button')),nodes=[].slice.call(box.querySelectorAll('.ts_node')),ps=[].slice.call(box.querySelectorAll('.ts_fitP')),n=nodes.length,cur=0,live=null,P=[],cx=0,cy=0;
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function el(t,a){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);return e}
function layout(){var w=orb.clientWidth,h=orb.clientHeight;if(!w||!h)return;cx=w/2;cy=h/2;
var R=w<520?Math.min(w,h)/2-36:Math.min(h/2-72,w/2-188);R=Math.max(R,90);
svg.setAttribute('viewBox','0 0 '+w+' '+h);svg.innerHTML='';
svg.appendChild(el('circle',{'class':'ts_ring',cx:cx,cy:cy,r:R}));svg.appendChild(el('circle',{'class':'ts_ring',cx:cx,cy:cy,r:R*.58}));
P=nodes.map(function(b,i){var a=(-90+i*360/n)*Math.PI/180,c=Math.cos(a),s=Math.sin(a),x=cx+R*c,y=cy+R*s;
b.style.left=x+'px';b.style.top=y+'px';b.setAttribute('data-side',Math.abs(c)<.2?(s<0?'t':'b'):(c>0?'r':'l'));
svg.appendChild(el('line',{'class':'ts_spoke',x1:cx,y1:cy,x2:x,y2:y}));return{x:x,y:y}});
live=el('line',{'class':'ts_live'});svg.appendChild(live);draw(false)}
function draw(anim){if(!live||!P[cur])return;var p=P[cur],a=hubEl.offsetWidth/2+6,b=nodes[cur].offsetWidth/2+6,dx=p.x-cx,dy=p.y-cy,L=Math.sqrt(dx*dx+dy*dy)||1,ux=dx/L,uy=dy/L,len=Math.max(L-a-b,0);
live.setAttribute('x1',cx+ux*a);live.setAttribute('y1',cy+uy*a);live.setAttribute('x2',cx+ux*(L-b));live.setAttribute('y2',cy+uy*(L-b));
live.style.strokeDasharray=len+' '+len;
if(anim&&!RM){live.style.transition='none';live.style.strokeDashoffset=len;live.getBoundingClientRect();live.style.transition='';live.style.strokeDashoffset=0}else live.style.strokeDashoffset=0}
function go(i,anim){cur=i;opts.forEach(function(b,j){var on=j===i;b.setAttribute('aria-checked',on?'true':'false');b.tabIndex=on?0:-1});
nodes.forEach(function(b,j){b.setAttribute('data-on',j===i?'true':'false')});ps.forEach(function(p,j){p.setAttribute('data-on',j===i?'true':'false')});draw(anim!==false)}
opts.forEach(function(b,j){b.addEventListener('click',function(){go(j)});b.addEventListener('keydown',function(e){var k=e.key,i=cur;if(k==='ArrowRight'||k==='ArrowDown')i=(cur+1)%n;else if(k==='ArrowLeft'||k==='ArrowUp')i=(cur-1+n)%n;else if(k==='Home')i=0;else if(k==='End')i=n-1;else return;e.preventDefault();go(i);opts[i].focus({preventScroll:true})})});
nodes.forEach(function(b,j){b.addEventListener('click',function(e){e.preventDefault();go(j)})});
layout();addEventListener('load',layout);if(window.ResizeObserver)new ResizeObserver(layout).observe(orb);else addEventListener('resize',layout)})();

/* Two-line rule (brand, binding): any body/lead/card/caption paragraph that renders on exactly 2 lines
   gets the box width giving the most balanced break, then justify + justify-last so both lines end on the same edge.
   1 line or 3+ lines: left alone. Skips paragraphs already sized by a page-specific fitter (.v2fit or inline width). */
(function(){
  var SEL='main p, main figcaption';if(window.__notw2)return;
  function lines(el){
    var tops=[],rights=[],tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n;
    while((n=tw.nextNode())){var t=n.textContent,re=/\S+/g,m;while((m=re.exec(t))){var r=document.createRange();r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);var rs=r.getClientRects();for(var q=0;q<rs.length;q++){if(!rs[q].width)continue;var top=Math.round(rs[q].top),rt=rs[q].right,i=-1;for(var k=0;k<tops.length;k++)if(Math.abs(tops[k]-top)<6){i=k;break}if(i<0){tops.push(top);rights.push(rt)}else rights[i]=Math.max(rights[i],rt)}}}
    return rights;
  }
  function fit(){
    var els=[].slice.call(document.querySelectorAll(SEL));
    function setJ(e,on){var al=e.dataset.tw2al||'left';[e].concat([].slice.call(e.querySelectorAll('div'))).forEach(function(x){if(on){x.style.setProperty('text-align',al,'important');x.style.setProperty('text-align-last',al,'important')}else{x.style.removeProperty('text-align');x.style.removeProperty('text-align-last')}})}
    els.forEach(function(e){if(e.classList.contains('tw2')){e.classList.remove('tw2');setJ(e,false);e.style.removeProperty('max-width');e.style.marginLeft=e.dataset.tw2ml||'';e.style.marginRight=e.dataset.tw2mr||''}});
    var groups=[];
    els.forEach(function(e){
      if(!e.offsetParent||e.closest('nav,header,footer,.x_dock,.v2_pinP')||e.querySelector('p')||e.classList.contains('v2fit')||e.style.width)return;
      var cs=getComputedStyle(e);if(parseFloat(cs.fontSize)>30||/flex|grid/.test(cs.display))return;if(!e.classList.contains('tw2'))e.dataset.tw2al=cs.textAlign==='center'?'center':(e.classList.contains('tw2j')?'justify':'left');
      var g=groups.find(function(x){return x.parent===e.parentNode});if(!g){g={parent:e.parentNode,items:[]};groups.push(g)}g.items.push(e);
    });
    groups.forEach(function(g){
      var data=g.items.map(function(e){
        var W=e.getBoundingClientRect().width,split=!!e.querySelector('div');
        var c=document.createElement(e.tagName);c.className=e.className.replace(/\btw2\b/,'');c.setAttribute('aria-hidden','true');
        c.style.cssText='position:absolute;left:0;top:0;visibility:hidden;pointer-events:none;margin:0;max-width:none!important;min-width:0!important;text-align:left!important;text-align-last:left!important;white-space:normal;text-wrap:wrap';
        c.innerHTML=e.textContent.replace(/[&<>]/g,function(m){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[m]}).replace(/\S*-\S+/g,function(m){return split?'<span style="white-space:nowrap">'+m+'</span>':m}).replace(/\biO\b/g,'<span class="x_iO">iO</span>');
        g.parent.appendChild(c);return {e:e,c:c,W:W};
      });
      function M(d,w){d.c.style.setProperty('width',w+'px','important');var r=lines(d.c),l=d.c.getBoundingClientRect().left,mx=0;r.forEach(function(x){mx=Math.max(mx,x-l)});var f=1;r.forEach(function(x){f=Math.min(f,(x-l)/w)});return {n:r.length,f:f}}
      var W=Math.min.apply(null,data.map(function(d){return d.W}))+0.5;
      var base=data.map(function(d){return M(d,W)});
      var use=data.filter(function(d,i){return (base[i].n>=2&&base[i].n<=8)||d.e.dataset.lines});
      if(use.length){
        var n0=use.map(function(d){return d.e.dataset.lines?+d.e.dataset.lines:M(d,W).n});
        var tgt=use.some(function(d){return d.e.dataset.lines}),lo=tgt?0.4:(Math.max.apply(null,n0)===2?0.55:0.8);
        var best=null;
        var W0=W;if(tgt){var pw=g.parent.clientWidth;if(pw>W)W0=pw}
        for(var w=W0;w>=W*lo;w-=2){var ok=true,sc=1;for(var i=0;i<use.length;i++){var r=M(use[i],w);if(r.n!==n0[i]){ok=false;break}sc=Math.min(sc,r.f)}if(!ok){if(tgt)continue;break}if(!best||sc>best.s+0.002)best={w:w,s:sc}}
        if(best)use.forEach(function(d){var e=d.e;e.dataset.tw2ml=e.style.marginLeft;e.dataset.tw2mr=e.style.marginRight;e.style.setProperty('max-width',best.w+'px','important');var ta=getComputedStyle(e).textAlign;if(e.dataset.tw2al==='center'){e.style.marginLeft='auto';e.style.marginRight='auto'}else if(ta==='right'||ta==='end')e.style.marginLeft='auto';e.classList.add('tw2');setJ(e,true)});
      }
      data.forEach(function(d){d.c.remove()});
    });
    setTimeout(function(){[].forEach.call(document.querySelectorAll('.tw2'),function(e){setJ(e,true)})},500);
    setTimeout(function(){[].forEach.call(document.querySelectorAll('.tw2'),function(e){setJ(e,true)})},1500);
  }
  var t;function go(){clearTimeout(t);t=setTimeout(fit,700)}
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(go);
  window.addEventListener('load',go);window.addEventListener('resize',go);
})();
