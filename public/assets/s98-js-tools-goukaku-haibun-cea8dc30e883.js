document.getElementById('calc').addEventListener('click',function(){
 var target=parseFloat(document.getElementById('target').value)||0,rows=[],cur=0,max=0;
 for(var i=0;i<5;i++){var r={name:document.getElementById('name'+i).value||('科目'+(i+1)),
  max:parseFloat(document.getElementById('max'+i).value)||0,
  cur:parseFloat(document.getElementById('cur'+i).value)||0,
  ease:Math.min(5,Math.max(1,parseFloat(document.getElementById('ease'+i).value)||3))};
  r.head=Math.max(0,r.max-r.cur);rows.push(r);cur+=r.cur;max+=r.max;}
 var gap=target-cur,out=document.getElementById('out');
 if(gap<=0){out.textContent='現在点の合計 '+cur+' 点は目標 '+target+' 点に達しています。次は本番のブレに備えた安全マージンを目標に足して再計算してください。';return;}
 var remain=gap,alloc=rows.map(function(){return 0;});
 for(var iter=0;iter<20&&remain>0.01;iter++){
  var w=rows.map(function(r,j){return Math.max(0,r.head-alloc[j])*r.ease;});
  var ws=w.reduce(function(a,b){return a+b;},0);if(ws<=0)break;
  var used=0;rows.forEach(function(r,j){var add=Math.min(r.head-alloc[j],remain*w[j]/ws);alloc[j]+=add;used+=add;});
  remain-=used;if(used<=0.01)break;}
 var lines=['現在合計 '+cur+' / 満点 '+max+' 点。目標まであと '+gap.toFixed(1)+' 点です。'];
 rows.forEach(function(r,j){lines.push(r.name+'：現在 '+r.cur+' 点 → 目標 '+(r.cur+alloc[j]).toFixed(1)+' 点（+'+alloc[j].toFixed(1)+' 点、満点 '+r.max+' 点）');});
 if(remain>0.01)lines.push('注意：全科目を満点にしても目標に '+remain.toFixed(1)+' 点届きません。目標設定か満点の入力を見直してください。');
 out.textContent=lines.join('\n');});