var sec=document.querySelector('#pb-model .pbv[data-opt="C"]');if(!sec)return;
var wr=sec.querySelector('.pbc_wrap'),its=[].slice.call(sec.querySelectorAll('.pbc_it'));var raf=0;
function upd(){raf=0;if(sec.hidden||!wr.offsetParent)return;var r=wr.getBoundingClientRect(),mid=innerHeight*0.6,f=Math.max(0,Math.min(1,(mid-r.top)/r.height));
wr.style.setProperty('--fill',(f*100).toFixed(2)+'%');its.forEach(function(it){var n=it.querySelector('.pbc_node').getBoundingClientRect();it.classList.toggle('is-past',n.top+n.height/2<mid)})}
function q(){if(!raf)raf=requestAnimationFrame(upd)}
addEventListener('scroll',q,{passive:true});addEventListener('resize',q);document.addEventListener('pbv:show',function(e){if(e.detail&&e.detail.id==='pb-model')q()});q();