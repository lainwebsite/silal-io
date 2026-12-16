var root=document.querySelector('#rt-value .pbv[data-opt="B"] .acb_acc');if(!root)return;
var mq=matchMedia('(max-width:900px)');
root.addEventListener('click',function(e){var t=e.target.closest('.acb_t');if(!t)return;var p=t.parentElement;
 var was=p.hasAttribute('data-on');
 if(mq.matches&&was){p.removeAttribute('data-on');t.setAttribute('aria-expanded','false');return}
 root.querySelectorAll('.acb_p').forEach(function(x){var on=x===p;if(on)x.setAttribute('data-on','');else x.removeAttribute('data-on');x.querySelector('.acb_t').setAttribute('aria-expanded',on?'true':'false')});
});
