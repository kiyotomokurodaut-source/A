document.getElementById('calc').addEventListener('click',function(){
 var sum=0,wsum=0,wmax=0;
 for(var i=0;i<9;i++){var g=parseFloat(document.getElementById('g'+i).value)||0;
  var w=parseFloat(document.getElementById('w'+i).value)||0;
  g=Math.max(0,Math.min(5,g));sum+=g;wsum+=g*w;wmax+=5*w;}
 var full=parseFloat(document.getElementById('full').value)||0;
 var lines=['9教科の評定合計：'+sum+' / 45','評定平均：'+(sum/9).toFixed(2),
  '倍率をかけた合計：'+wsum.toFixed(1)+' / '+wmax.toFixed(1)];
 if(full>0&&wmax>0)lines.push('満点 '+full+' 点へ換算すると：'+(wsum/wmax*full).toFixed(1)+' 点');
 lines.push('※方式は都道府県・高校ごとに違います。対象学年・倍率・満点は公式の案内で確認してください。');
 document.getElementById('out').textContent=lines.join('\n');});