document.getElementById('calc').addEventListener('click',function(){
 var g=function(id){return parseFloat(document.getElementById(id).value)||0;};
 var raw=g('raw'),mean=g('mean'),sd=g('sd'),rmean=g('rmean'),rsd=g('rsd'),max=g('max')||100;
 var out=document.getElementById('out');
 if(sd<=0){out.textContent='標準偏差は0より大きい値を入力してください。';return;}
 var z=(raw-mean)/sd,adj=rmean+z*rsd,clamped=Math.max(0,Math.min(max,adj));
 out.textContent='素点 '+raw+' 点は、平均 '+mean+'・標準偏差 '+sd+' の集団では平均から '+z.toFixed(2)+' 標準偏差分上にあります。\n'
  +'基準（平均 '+rmean+'・標準偏差 '+rsd+'）へ線形換算すると '+adj.toFixed(1)+' 点（満点で頭打ち・0点で底打ちにすると '+clamped.toFixed(1)+' 点）です。\n'
  +'これは考え方を示すモデル計算であり、大学入試センターの公式の調整結果ではありません。';});