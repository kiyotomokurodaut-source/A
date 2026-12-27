(function(){
 'use strict';
 function mark(name){
  try{if(typeof window.gtag==='function')window.gtag('event',name,{page_path:location.pathname,transport_type:'beacon'});}catch(_){}
 }
 const box=document.querySelector('.ks-calc');
 if(box){
  const nums=Array.from(box.querySelectorAll('input')),out=box.querySelector('output');
  const update=()=>{
   const [score,target,weight]=nums.map(x=>x.valueAsNumber);
   if(nums.some(x=>!x.validity.valid||!Number.isFinite(x.valueAsNumber))){out.textContent='得点率は0〜100％、換算満点は1〜10000点の範囲で入力してください。';return;}
   const fmt=x=>Number(x.toFixed(2)).toLocaleString('ja-JP',{maximumFractionDigits:2});
   const d=Math.abs(target-score)*weight/100;
   out.textContent='換算後は '+fmt(score*weight/100)+' 点。'+(target===score?'目標と同点です。':'目標を '+(d<0.005?'0.005点未満':fmt(d)+' 点')+(target>score?'下回ります。':'上回ります。'));
  };
  box.addEventListener('input',update);box.addEventListener('change',()=>mark('weight_compare'),{once:true});update();
 }
 document.addEventListener('click',function(e){
  const el=e.target.closest('a,button,summary');
  if(!el)return;
  if(el.matches('.ks-pane summary')&&!el.parentElement.open)mark('practice_open');
  if(el.matches('#tabs button,button.mode')&&document.getElementById('subject'))mark('route_select');
  if(el.tagName!=='A'||el.origin!==location.origin)return;
  const ev={'/contact/':'consult_open','/pricing/':'pricing_open','/tools/benkyo-keikaku/':'plan_open','/daigaku-juken/sankosho-route/level-betsu/':'route_open','/data/kyotsu-heikinten/':'average_open'}[el.pathname];
  if(ev&&el.pathname!==location.pathname)mark(ev);
 },true);
 const sub=document.getElementById('subject');if(sub&&document.getElementById('tabs'))sub.addEventListener('change',()=>mark('route_subject'));
 document.addEventListener('ks:plan-built',()=>mark('plan_created'));
})();
