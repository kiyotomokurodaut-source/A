document.getElementById('calc').addEventListener('click',function(){
 var target=parseFloat(document.getElementById('target').value)||0;
 var margin=Math.max(0,parseFloat(document.getElementById('margin').value)||0);
 var goal=target*(1+margin/100),rows=[],cur=0,max=0;
 for(var i=0;i<5;i++){var r={name:document.getElementById('kname'+i).value||('科目'+(i+1)),
  max:parseFloat(document.getElementById('kmax'+i).value)||0,
  cur:parseFloat(document.getElementById('kcur'+i).value)||0,
  ease:Math.min(5,Math.max(1,parseFloat(document.getElementById('kease'+i).value)||3))};
  r.head=Math.max(0,r.max-r.cur);rows.push(r);cur+=r.cur;max+=r.max;}
 var out=document.getElementById('out'),gap=goal-cur;
 var lines=['目標合計 '+target+' 点＋安全マージン '+margin+'％ ＝ 演習目標 '+goal.toFixed(1)+' 点（満点 '+max+' 点）。',
  '現在の過去問合計は '+cur+' 点（得点率 '+(max?100*cur/max:0).toFixed(1)+'％）です。'];
 if(gap<=0){lines.push('現在の合計は演習目標に達しています。別の年度の過去問でも安定するか確認してください。');}
 else{var remain=gap,alloc=rows.map(function(){return 0;});
  for(var iter=0;iter<20&&remain>0.01;iter++){
   var w=rows.map(function(r,j){return Math.max(0,r.head-alloc[j])*r.ease;});
   var ws=w.reduce(function(a,b){return a+b;},0);if(ws<=0)break;
   var used=0;rows.forEach(function(r,j){var add=Math.min(r.head-alloc[j],remain*w[j]/ws);alloc[j]+=add;used+=add;});
   remain-=used;if(used<=0.01)break;}
  lines.push('演習目標まであと '+gap.toFixed(1)+' 点。科目別の目標は次のとおりです。');
  rows.forEach(function(r,j){lines.push(r.name+'：現在 '+r.cur+' 点 → 目標 '+(r.cur+alloc[j]).toFixed(1)+' 点（不足 '+alloc[j].toFixed(1)+' 点、満点 '+r.max+' 点）');});
  if(remain>0.01)lines.push('注意：全科目満点でも演習目標に '+remain.toFixed(1)+' 点届きません。入力を見直してください。');}
 out.textContent=lines.join('\n');});