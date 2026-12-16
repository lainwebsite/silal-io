// service picker: click or arrow keys switch the panel; the page never scrolls (holdTop covers role=tab clicks)
document.querySelectorAll('#outlook [data-tso]').forEach(function(r){
  var tabs=[].slice.call(r.querySelectorAll('.tsoC_tab')),pans=r.querySelectorAll('.tsoC_pan');
  function go(i,focus){tabs.forEach(function(t,k){var on=k===i;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;if(on){pans[k].setAttribute('data-on','')}else{pans[k].removeAttribute('data-on')}});if(focus)tabs[i].focus({preventScroll:true})}
  tabs.forEach(function(t,i){t.addEventListener('click',function(e){e.preventDefault();go(i)});t.addEventListener('keydown',function(e){var d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(!d)return;e.preventDefault();go((i+d+tabs.length)%tabs.length,true)})});
});
