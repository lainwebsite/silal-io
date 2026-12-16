var root=document.querySelector('#model .pbv[data-opt="C"] .cm6c');if(!root)return;
var li=root.querySelectorAll('.jo_t li'),bt=root.querySelectorAll('.jo_tb'),dp=root.querySelectorAll('.jo_dp'),dt=root.querySelector('.jo_dt');
function go(i){for(var k=0;k<li.length;k++){var on=k===i;li[k].toggleAttribute('data-on',on);dp[k].toggleAttribute('data-on',on);bt[k].setAttribute('aria-expanded',on?'true':'false');}dt.style.setProperty('--jo-i',i);}
[].forEach.call(bt,function(b){b.addEventListener('click',function(e){e.preventDefault();var y=window.scrollY;go(+b.getAttribute('data-i'));if(window.scrollY!==y)window.scrollTo(0,y);});});
go(0);