var INDEX=null;
function catOf(p){if(p.indexOf('/specialty/')===0)return 'specialty';if(p.indexOf('/terms/')===0)return 'terms';
 if(p.indexOf('/tools/')===0)return 'tools';if(p.indexOf('/kyotsu')===0)return 'kyotsu';
 if(p.indexOf('/suisen')===0)return 'suisen';if(p.indexOf('/study-guides/')===0)return 'study-guides';
 if(p.indexOf('/online-juku/')===0)return 'online-juku';return 'other';}
function run(){var q=document.getElementById('q').value.trim(),cat=document.getElementById('cat').value;
 var out=document.getElementById('out'),ul=document.getElementById('results');ul.innerHTML='';
 if(!INDEX){out.textContent='検索データを読み込んでいます。少し待ってからもう一度押してください。';return;}
 var hits=INDEX.filter(function(e){return (!cat||catOf(e.p)===cat)&&(!q||(e.t+e.d+e.p).indexOf(q)>=0);});
 out.textContent=hits.length+' 件見つかりました（最大100件を表示）。';
 hits.slice(0,100).forEach(function(e){var li=document.createElement('li');
  var a=document.createElement('a');a.href=e.p;a.textContent=e.t;li.appendChild(a);
  li.appendChild(document.createTextNode(' — '+e.d));ul.appendChild(li);});}
fetch('/search-index.json').then(function(r){return r.json();}).then(function(d){INDEX=d;run();})
 .catch(function(){document.getElementById('out').textContent='検索データを読み込めませんでした。サイトマップから探してください。';});
document.getElementById('go').addEventListener('click',run);
document.getElementById('q').addEventListener('input',run);
document.getElementById('cat').addEventListener('change',run);