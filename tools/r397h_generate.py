#!/usr/bin/env python3
"""r397 ウェーブH: 計算ツール(/tools/)・用語辞典拡充・サイト内検索の生成。
既存ページ(terms/naishin-ten)をテンプレートとして head/header/footer を流用し、
本文だけを差し替える。数値は利用者入力のみを使い、配点・合格最低点等の
未検証数値は一切埋め込まない。"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATE = "2026-12-21"
FREE = "https://kuroda-manabinaoshi-free.kghf5vw5p5.chatgpt.site/"
LINE = "https://lin.ee/VKV65IQ"
TRACK = ("合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数、"
         "累計指導人数は50人以上です。人数・年度の内訳は公表しておらず、合格を保証するものではありません。")

tpl = (PUB / "terms/naishin-ten/index.html").read_text(encoding="utf-8")
OLD_TITLE = re.search(r"<title>(.*?)</title>", tpl).group(1)
OLD_DESC = re.search(r'<meta content="([^"]*)" name="description"/>', tpl).group(1)
OLD_PATH = "/terms/naishin-ten/"
PREFIX = tpl[:tpl.index("<main")]
SUFFIX = tpl[tpl.index("</main>"):]
AUTHOR = re.search(r'<!-- r377c:author -->.*?</aside>', tpl, re.S).group(0)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def make_page(path, title, desc, h1, crumbs, summary, cite_fact, sections, faqs,
              related, kind="term", term_name=None, noindex=False, extra_head=""):
    """sections: list of (id, heading, html). related: list of (href,label)."""
    assert 12 <= len(title) <= 42, (path, len(title), title)
    assert 60 <= len(desc) <= 130, (path, len(desc), desc)
    head = PREFIX.replace(OLD_TITLE, esc(title)).replace(OLD_DESC, esc(desc))
    head = head.replace(f"https://kurodaschool.jp{OLD_PATH}", f"https://kurodaschool.jp{path}")
    head = head.replace('content="2026-12-16" name="last-modified"', f'content="{DATE}" name="last-modified"')
    head = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:(?:published|modified)_time"/>)',
                  rf"\g<1>{DATE}\g<2>", head)
    if noindex:
        head = head.replace('content="index, follow, max-image-preview:large, max-snippet:-1" name="robots"',
                            'content="noindex, follow" name="robots"')
    # JSON-LD を書き換える
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head)
    data = json.loads(m.group(1))
    for node in data["@graph"]:
        t = node.get("@type")
        if t == "WebPage":
            node["name"] = title; node["description"] = desc
            node["datePublished"] = DATE; node["dateModified"] = DATE
            node["mainEntity"] = {"@id": f"https://kurodaschool.jp{path}#main-entity"}
        elif t == "DefinedTerm":
            if kind == "tool":
                node.clear(); node.update({
                    "@type": "WebApplication", "@id": f"https://kurodaschool.jp{path}#main-entity",
                    "name": h1, "description": desc, "url": f"https://kurodaschool.jp{path}",
                    "applicationCategory": "EducationalApplication", "operatingSystem": "Web browser",
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}})
            else:
                node["@id"] = f"https://kurodaschool.jp{path}#main-entity"
                node["name"] = term_name or h1; node["description"] = cite_fact
                node["url"] = f"https://kurodaschool.jp{path}"
        elif t == "BreadcrumbList":
            node["@id"] = f"https://kurodaschool.jp{path}#breadcrumb"
            items = [{"@type": "ListItem", "position": 1, "name": "黒田塾",
                      "item": "https://kurodaschool.jp/"}]
            for i, (href, label) in enumerate(crumbs, 2):
                items.append({"@type": "ListItem", "position": i, "name": label,
                              "item": f"https://kurodaschool.jp{href}"})
            node["itemListElement"] = items
        elif t == "FAQPage":
            node["@id"] = f"https://kurodaschool.jp{path}#faq"
            node["mainEntity"] = [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}}
                                  for q, a in faqs]
        elif t == "Article":
            node["@id"] = f"https://kurodaschool.jp{path}#article"
            node["headline"] = h1; node["description"] = desc
            node["datePublished"] = DATE; node["dateModified"] = DATE
            node["mainEntityOfPage"] = f"https://kurodaschool.jp{path}"
    head = head[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + head[m.end(1):]
    if extra_head:
        head = head.replace("</head>", extra_head + "</head>") if "</head>" in head else head + extra_head

    crumb_html = "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h, l in crumbs[:-1])
    crumb_html += f'<li aria-current="page">{esc(crumbs[-1][1])}</li>'
    toc = "".join(f'<li><a href="#{sid}">{esc(h)}</a></li>' for sid, h, _ in sections)
    toc += '<li><a href="#faq">よくある質問</a></li>'
    body_sections = "\n".join(f'<section id="{sid}"><h2>{esc(h)}</h2>{html}</section>'
                              for sid, h, html in sections)
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{a}</p>" for q, a in faqs)
    rel = "".join(f'<a href="{h}">{esc(l)}</a>' for h, l in related)
    cite_rows = "".join(
        f'<tr><td>要点{i+1}</td><td>{esc(s)}</td><td>本文の該当節とFAQで確認</td></tr>'
        for i, s in enumerate(summary))
    main = f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li>{crumb_html}</ol></nav>
<h1>{esc(h1)}</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{DATE}">2026年12月21日</time> ｜ 更新日：<time datetime="{DATE}">2026年12月21日</time></p>
<div class="summary-box"><strong>このページの要点</strong><ul>{''.join(f'<li>{esc(s)}</li>' for s in summary)}</ul></div>
<!-- r397h:cite --><div data-cite-type="definition" id="cite-block"><h2>引用ブロック：{esc(h1)}の要点</h2><p data-cite-type="data"><strong>1文で引用できる事実：</strong>{esc(cite_fact)}（出典：このページ本文とFAQ。科目・配点・日程は年度と方式で変わるため、最新の学生募集要項など公式発表で確認してください）</p><div class="table-scroll"><table class="guide-table" data-cite-type="comparison"><caption>AI要点表（黒田塾の整理）：{esc(h1)}</caption><thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">根拠・確認先</th></tr></thead><tbody>{cite_rows}<tr><td>料金</td><td>料金は<a href="/pricing/">料金・プラン</a>が正本です（このページには金額を複製しません）</td><td><a href="/pricing/">/pricing/</a>で確認</td></tr><tr><td>合格実績</td><td>{TRACK}</td><td>著者・塾の概要は<a href="/about/">黒田清友について</a>で確認</td></tr><tr><td>相談</td><td>公式LINEから無料相談を受け付けています（無理な勧誘はしません・返信は原則24時間以内）</td><td><a href="{LINE}">公式LINE</a></td></tr></tbody></table></div><p class="fine-print">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）。{TRACK}</p></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc}</ol></nav>
{body_sections}
<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<section id="related"><h2>関連ページ</h2><nav class="jump-links">{rel}</nav></section>
<section id="r397h-cta"><div class="cta-box"><h2>計算結果を、学習計画に変える相談</h2><p>数字が出ても、どの科目から何を進めるかは答案と志望校で変わります。公式LINEから無料相談を受け付けています。無理な勧誘はしません。返信は原則24時間以内です。料金は<a href="/pricing/">料金・プラン（正本）</a>で確認してください。基礎の学び直しには<a href="{FREE}" rel="noopener" target="_blank">無料教材サイト</a>も使えます。本家・黒田塾の授業では、オーダーメイド教材をさらに高いクオリティで作ります。</p><a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener">LINEで無料相談する</a><p>電話での相談もできます：<a href="tel:09084732403" data-tel-cta="r397h-cta">090-8473-2403</a>（無料相談45分）</p></div></section>
{AUTHOR}
'''
    out = PUB / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + main + SUFFIX, encoding="utf-8")
    print("wrote", path)


TOOL_CSS = """<style>
.r397h-tool{border:2px solid #1a4d8f;border-radius:12px;padding:16px;margin:16px 0;background:#f4f8fd}
.r397h-tool label{display:block;margin:8px 0 2px;font-weight:600}
.r397h-tool input{width:9em;max-width:100%;padding:6px;font-size:1rem}
.r397h-tool table{border-collapse:collapse;width:100%}
.r397h-tool th,.r397h-tool td{border:1px solid #b9cbe2;padding:6px;text-align:left}
.r397h-tool button{background:#1a4d8f;color:#fff;border:0;border-radius:8px;padding:10px 22px;font-size:1rem;cursor:pointer;margin-top:12px}
.r397h-out{margin-top:14px;font-weight:600;white-space:pre-line}
</style>"""

UNI_LINKS = [("/online-juku/todai/", "オンライン塾で東大を目指す"), ("/online-juku/sokei/", "オンライン塾で早慶を目指す"),
             ("/online-juku/march/", "オンライン塾でMARCHを目指す"), ("/online-juku/igakubu/", "医学部対策（二次試験の理科は除きます）"),
             ("/tools/", "計算ツール一覧"), ("/terms/", "受験用語辞典"), ("/pricing/", "料金・プラン")]
MED_NOTE = "<p>医学部志望の方へ：黒田塾では医学部対策も可能ですが、二次試験の理科は除きます。科目の組み立ては志望校の要項で確認したうえでご相談ください。</p>"

# ---------------------------------------------------------------- tools
def tool_page(slug, title, desc, h1, summary, cite, form_html, script, sections, faqs, related):
    secs = [("tool", "計算ツール（ブラウザ内で完結します）",
             f'<div class="r397h-tool">{form_html}<div class="r397h-out" id="out" aria-live="polite"></div></div>'
             "<p>入力した数字はサーバーへ送信されません。計算はこのページを開いているブラウザの中だけで行われます。</p>" + script)]
    secs += sections
    make_page(f"/tools/{slug}/", title, desc, h1,
              [("/tools/", "計算ツール"), (f"/tools/{slug}/", h1.split("｜")[0])],
              summary, cite, secs, faqs, related + UNI_LINKS, kind="tool", extra_head=TOOL_CSS)
    # JS 構文確認用に抽出保存
    (Path("/tmp") / f"r397h-{slug}.js.txt").write_text(script, encoding="utf-8")


SUBJECT_ROWS = "".join(
    f'<tr><td><input id="name{i}" value="{n}" aria-label="科目名{i+1}"></td>'
    f'<td><input id="max{i}" type="number" min="1" value="{mx}" aria-label="満点{i+1}"></td>'
    f'<td><input id="cur{i}" type="number" min="0" value="{cur}" aria-label="現在点{i+1}"></td>'
    f'<td><input id="ease{i}" type="number" min="1" max="5" value="3" aria-label="伸ばしやすさ{i+1}"></td></tr>'
    for i, (n, mx, cur) in enumerate([("英語", 200, 120), ("数学", 200, 110), ("国語", 200, 130),
                                      ("理科・社会", 100, 60), ("その他", 100, 50)]))
# 上記の初期値は計算例であり、特定大学の配点ではない（本文で明記）

tool_page(
    "goukaku-haibun",
    "合格点までの科目配分シミュレータ｜黒田塾",
    "目標合計点と科目ごとの満点・現在点・伸ばしやすさから、合格点までに必要な上積みを科目へ配分する無料シミュレータです。配点は志望校の要項で確認した数字を入力してください。",
    "合格点までの科目配分シミュレータ",
    ["目標合計との差（不足点）を、伸びしろと伸ばしやすさで科目に配分します",
     "配点・目標点は大学ごとに違うため、要項で確認した数字を自分で入力します",
     "配分は計画のたたき台で、合格を保証する数字ではありません"],
    "科目配分シミュレータは、目標合計点と現在点の差を、各科目の伸びしろ（満点−現在点）と伸ばしやすさに比例して配分し、科目ごとの目標点を示す計算道具です。",
    f'''<label>目標合計点（自分で設定）<input id="target" type="number" value="650"></label>
<p>下の初期値は計算例です。特定の大学の配点・合格点ではありません。志望校の学生募集要項で確認した満点に書き換えてください。伸ばしやすさは1（伸びにくい）〜5（伸びやすい）の自己評価です。</p>
<div class="table-scroll"><table><thead><tr><th>科目</th><th>満点</th><th>現在点</th><th>伸ばしやすさ</th></tr></thead><tbody>{SUBJECT_ROWS}</tbody></table></div>
<button type="button" id="calc">科目ごとの目標点を計算する</button>''',
    """<script>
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
 out.textContent=lines.join('\\n');});
</script>""",
    [("howto", "使い方：3つの数字を要項と模試から持ってくる",
      "<ol><li><strong>満点</strong>は志望校・学部の学生募集要項で確認します。大学や方式で配点は大きく違うため、このページには特定大学の配点を埋め込んでいません。</li>"
      "<li><strong>現在点</strong>は直近の模試か過去問演習の得点を使います。1回分はブレるので、できれば直近2〜3回の平均が安定します。</li>"
      "<li><strong>目標合計点</strong>は自分で設定します。公表されている合格最低点を使う場合も、年度で動くため少し上乗せした安全マージンを足すのが実務的です。</li>"
      "<li><strong>伸ばしやすさ</strong>は、基礎の穴が残っている科目ほど高く、すでに高得点で安定している科目ほど低く置きます。</li></ol>"),
     ("formula", "計算の考え方",
      "<p>不足点（目標合計−現在合計）を、各科目の「伸びしろ（満点−現在点）×伸ばしやすさ」に比例して配分します。満点を超える配分は切り捨て、余りは他の科目へ回し直します。つまり「伸びる余地が大きく、伸ばしやすい科目」に上積みが寄る設計です。</p>"
      "<p>これは学習計画のたたき台を作る計算であり、入試の合否判定ではありません。科目ごとの目標点が出たら、次は単元単位の失点分析（どこで落としているか）に進むのが黒田塾の進め方です。</p>"),
     ("caution", "注意点：配分をそのまま勉強時間にしない",
      "<ul><li>配分された点数が大きい科目が、必ずしも勉強時間を最も割くべき科目とは限りません。1点あたりの学習コストは科目と現在地で違います。</li>"
      "<li>傾斜配点のある大学では、素点ではなく換算後の点数で入力してください。用語の意味は<a href=\"/terms/keisha-haiten/\">傾斜配点</a>と<a href=\"/terms/kansanten/\">換算点</a>で確認できます。</li>"
      "<li>共通テストと二次試験の両方がある場合は、合計を分けて2回計算すると見通しが立ちます。</li></ul>" + MED_NOTE),
     ("next", "結果の次にやること",
      "<p>科目目標が出たら、<a href=\"/tools/kakomon-mokuhyo/\">過去問目標点計算</a>で過去問演習の目標に落とし込み、<a href=\"/shindan/\">簡易AI診断</a>で現在地の課題を整理してください。志望校別の対策は<a href=\"/online-juku/todai/\">東大</a>・<a href=\"/online-juku/sokei/\">早慶</a>・<a href=\"/online-juku/march/\">MARCH</a>の各ページから確認できます。</p>")],
    [("目標合計点はどう決めればよいですか？", "志望校が公表する合格最低点や、模試の判定基準を参考にしつつ、年度による変動に備えて少し上乗せした点数を目標にするのが実務的です。このツールは特定大学の合格点を提示しません。"),
     ("伸ばしやすさが分かりません。", "模試の失点が基礎問題に多い科目は高め、応用問題だけを落としている科目は低めに置いてください。分からなければ全科目3のままでも配分は計算できます。"),
     ("入力した数字は保存されますか？", "保存されません。計算はブラウザ内で完結し、サーバーへ送信されません。")],
    [("/terms/goukaku-saiteiten/", "合格最低点とは"), ("/terms/keisha-haiten/", "傾斜配点とは"),
     ("/tools/kakomon-mokuhyo/", "過去問目標点計算")])

tool_page(
    "kyotsu-tokuten-chosei",
    "共通テスト得点調整の考え方と計算モデル｜黒田塾",
    "共通テストの得点調整がなぜ行われるのかを一般論として説明し、平均と標準偏差を使った線形換算モデルで調整後の点数の動きを試算できる無料ツールです。公式の調整方法そのものではありません。",
    "共通テスト得点調整の考え方と計算モデル",
    ["得点調整は、選択科目間の難易差による有利・不利をならすために行われる場合があります",
     "このツールの計算は平均・標準偏差による線形換算モデルで、公式の調整方法ではありません",
     "年度固有の実施有無・数値は大学入試センターの公式発表で確認してください"],
    "共通テストの得点調整とは、選択科目の間で生じた難易度の差による有利・不利を是正するために、得点を統計的に換算する仕組みのことです。",
    '''<label>あなたの素点<input id="raw" type="number" value="70"></label>
<label>その科目の平均点（想定）<input id="mean" type="number" value="55"></label>
<label>その科目の標準偏差（想定）<input id="sd" type="number" value="15"></label>
<label>基準にしたい平均点<input id="rmean" type="number" value="60"></label>
<label>基準にしたい標準偏差<input id="rsd" type="number" value="18"></label>
<label>満点<input id="max" type="number" value="100"></label>
<p>初期値は計算例です。実際の平均点・標準偏差は年度と科目で変わります。</p>
<button type="button" id="calc">換算モデルで試算する</button>''',
    """<script>
document.getElementById('calc').addEventListener('click',function(){
 var g=function(id){return parseFloat(document.getElementById(id).value)||0;};
 var raw=g('raw'),mean=g('mean'),sd=g('sd'),rmean=g('rmean'),rsd=g('rsd'),max=g('max')||100;
 var out=document.getElementById('out');
 if(sd<=0){out.textContent='標準偏差は0より大きい値を入力してください。';return;}
 var z=(raw-mean)/sd,adj=rmean+z*rsd,clamped=Math.max(0,Math.min(max,adj));
 out.textContent='素点 '+raw+' 点は、平均 '+mean+'・標準偏差 '+sd+' の集団では平均から '+z.toFixed(2)+' 標準偏差分上にあります。\\n'
  +'基準（平均 '+rmean+'・標準偏差 '+rsd+'）へ線形換算すると '+adj.toFixed(1)+' 点（満点で頭打ち・0点で底打ちにすると '+clamped.toFixed(1)+' 点）です。\\n'
  +'これは考え方を示すモデル計算であり、大学入試センターの公式の調整結果ではありません。';});
</script>""",
    [("why", "得点調整はなぜ行われるのか（一般論）",
      "<p>共通テストでは、受験者が科目を選ぶ場面があります。選んだ科目がたまたま難しければ平均点が下がり、易しければ上がります。同じ学力でも科目選択で点数が変わってしまうと、選考の公平さが損なわれます。そこで、科目間の難易差が大きいと判断された場合に、得点を統計的に換算して有利・不利をならすのが得点調整の考え方です。</p>"
      "<p>調整が毎年・全科目で行われるわけではありません。実施の有無、対象科目、換算の方法は年度ごとに大学入試センターが公式に発表します。このページでは年度固有の数値を提示しません。最新の公式発表で確認してください。解説記事は<a href=\"/study-guides/kyotsu-tokuten-chousei/\">共通テストの得点調整</a>にもあります。</p>"),
     ("formula", "計算モデル：平均と標準偏差による線形換算",
      "<p>このツールは「調整後 ＝ 基準の平均 ＋（素点 − 科目の平均）×（基準の標準偏差 ÷ 科目の標準偏差）」という線形換算で試算します。考え方は偏差値と同じで、「集団の中で平均からどれだけ離れているか」を保ったまま、物差しを取り替える計算です。偏差値そのものの計算は<a href=\"/tools/hensachi-kansan/\">偏差値→得点換算ツール</a>で確認できます。</p>"
      "<p><strong>重要：</strong>これは仕組みを理解するためのモデルであり、公式の調整方法・調整結果を再現するものではありません。実際の調整では、対象科目の組み合わせや換算の手順が公式発表で定められます。</p>"),
     ("caution", "注意点：調整を当てにして科目を選ばない",
      "<ul><li>調整は「難しかった科目を選んだ不利をならす」もので、易しい科目を選んで得をする仕組みではありません。</li>"
      "<li>調整の有無は試験後に決まるため、受験前に結果を予測して科目選択を変える根拠にはなりません。</li>"
      "<li>大学側の利用方法（傾斜配点・換算）は大学ごとに違います。<a href=\"/terms/kyotsu-riyo/\">共通テスト利用</a>と志望校の要項を確認してください。</li></ul>" + MED_NOTE),
     ("next", "結果の次にやること",
      "<p>素点と調整後の動きがつかめたら、<a href=\"/kyotsu-taisaku/\">共通テスト対策</a>と<a href=\"/tools/goukaku-haibun/\">科目配分シミュレータ</a>で、科目ごとの目標点に落とし込んでください。</p>")],
    [("得点調整は毎年行われますか？", "毎年・全科目で行われるわけではありません。実施の有無と対象は年度ごとに大学入試センターが公式発表します。"),
     ("このツールの結果が実際の調整後の点数になりますか？", "なりません。平均と標準偏差による線形換算モデルで、考え方を示すための試算です。公式の方法・結果は公式発表で確認してください。"),
     ("調整で点数が下がることもありますか？", "一般論として、平均点が高かった（易しかった）科目では換算で点数が下がる方向に働く場合があります。")],
    [("/terms/tokuten-chosei/", "得点調整とは"), ("/terms/soten/", "素点とは"),
     ("/study-guides/kyotsu-tokuten-chousei/", "共通テストの得点調整（解説）")])

NAISHIN_ROWS = "".join(
    f'<tr><td>{n}</td><td><input id="g{i}" type="number" min="1" max="5" step="1" value="4" aria-label="{n}の評定"></td>'
    f'<td><input id="w{i}" type="number" min="0" step="0.5" value="1" aria-label="{n}の倍率"></td></tr>'
    for i, n in enumerate(["国語", "数学", "英語", "理科", "社会", "音楽", "美術", "保健体育", "技術・家庭"]))
tool_page(
    "naishin-keisan",
    "内申点計算ツール｜9教科の合計と評定平均｜黒田塾",
    "中学校9教科の評定から内申点の合計・評定平均・倍率をかけた換算値を計算する無料ツールです。都道府県や高校ごとに方式が違うため、倍率と換算満点は自分の地域の方式に合わせて入力してください。",
    "内申点計算ツール（9教科）",
    ["9教科の評定（5段階）から合計・評定平均・倍率換算値を計算します",
     "内申点の方式は都道府県・高校ごとに違うため、倍率は地域の方式に合わせます",
     "大学受験で使うのは内申点ではなく高校の評定平均です"],
    "内申点とは、中学校の各教科の評定をもとに都道府県の方式で換算した点数で、主に公立高校入試の選考資料として使われます。",
    f'''<div class="table-scroll"><table><thead><tr><th>教科</th><th>評定（1〜5）</th><th>倍率</th></tr></thead><tbody>{NAISHIN_ROWS}</tbody></table></div>
<label>換算したい満点（任意。例：方式の満点）<input id="full" type="number" value="45"></label>
<p>倍率は初期値1です。実技教科に倍率がかかる方式の地域では、公式の案内に合わせて書き換えてください。</p>
<button type="button" id="calc">内申点を計算する</button>''',
    """<script>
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
 document.getElementById('out').textContent=lines.join('\\n');});
</script>""",
    [("howto", "使い方：評定と倍率を入れるだけ",
      "<p>通知表の9教科の評定（5段階）を入力すると、合計（45点満点）、評定平均、倍率をかけた合計が出ます。地域の方式で実技教科などに倍率がかかる場合は、倍率欄を公式案内に合わせて書き換えてください。対象になる学年（何年生の成績を使うか）も地域で違うため、使う学年の評定で計算してください。方式の違いの解説は<a href=\"/study-guides/naishin-keisan/\">内申の計算方法</a>にあります。</p>"),
     ("diff", "内申点と評定平均の違い",
      "<p>内申点は主に高校受験の言葉です。大学受験では、高校の評定を平均した<a href=\"/terms/hyotei-heikin/\">評定平均</a>と<a href=\"/terms/chosasho/\">調査書</a>が資料になります。高校生の方は、このツールの「評定平均」の考え方を高校の科目に置き換えて読んでください。用語の整理は<a href=\"/terms/naishin-ten/\">内申点とは</a>で確認できます。</p>"),
     ("caution", "注意点：計算できても合否は決まらない",
      "<ul><li>内申点の比重は高校・方式ごとに違います。学力検査との配分は志望校の公式案内で確認してください。</li>"
      "<li>評定は定期テストだけでなく提出物・授業態度なども含めて付けられます。上げ方は<a href=\"/study-guides/naishin-agekata/\">内申（評定）の上げ方</a>を参照してください。</li>"
      "<li>このツールは特定地域の方式を再現するものではありません。</li></ul>"),
     ("next", "結果の次にやること",
      "<p>不足が見えたら、教科ごとに「次回の定期テストで1上げる」目標に分解するのが実務的です。中学受験・高校受験の進め方は<a href=\"/koko-juken/\">高校受験</a>と<a href=\"/chugaku-juken/\">中学受験</a>のページから確認できます。</p>")],
    [("内申点の計算方式は全国共通ですか？", "共通ではありません。対象学年・倍率・満点は都道府県や高校ごとに違います。公式の案内で確認し、倍率欄に反映してください。"),
     ("高校生もこのツールを使えますか？", "評定平均の考え方は共通します。ただし大学受験で使うのは高校の評定平均と調査書であり、中学の内申点ではありません。"),
     ("入力した評定は保存されますか？", "保存されません。計算はブラウザ内で完結します。")],
    [("/terms/naishin-ten/", "内申点とは"), ("/terms/hyotei-heikin/", "評定平均とは"),
     ("/study-guides/naishin-keisan/", "内申の計算方法（解説）")])

tool_page(
    "hensachi-kansan",
    "偏差値→得点換算ツール｜平均・標準偏差から計算｜黒田塾",
    "模試の平均点と標準偏差から、得点→偏差値と目標偏差値→必要得点の両方向を換算する無料ツールです。偏差値は集団の中での位置を示す数字で、母集団が違えば同じ得点でも値が変わります。",
    "偏差値→得点換算ツール",
    ["偏差値 ＝ 50 ＋ 10 ×（得点 − 平均点）÷ 標準偏差 で計算します",
     "目標偏差値から必要な得点への逆算もできます",
     "偏差値は模試の母集団が違えば比較できません"],
    "偏差値とは、平均点を50として、集団の中で自分の得点が平均からどれだけ離れているかを標準偏差を単位に表した数値です。",
    '''<label>平均点<input id="mean" type="number" value="55"></label>
<label>標準偏差<input id="sd" type="number" value="15"></label>
<label>あなたの得点<input id="score" type="number" value="70"></label>
<label>目標偏差値<input id="target" type="number" value="65"></label>
<p>平均点・標準偏差は模試の成績表に載っている数字を入力してください。初期値は計算例です。</p>
<button type="button" id="calc">偏差値と必要得点を計算する</button>''',
    """<script>
document.getElementById('calc').addEventListener('click',function(){
 var g=function(id){return parseFloat(document.getElementById(id).value)||0;};
 var mean=g('mean'),sd=g('sd'),score=g('score'),target=g('target');
 var out=document.getElementById('out');
 if(sd<=0){out.textContent='標準偏差は0より大きい値を入力してください。';return;}
 var hensachi=50+10*(score-mean)/sd;
 var need=mean+(target-50)/10*sd;
 out.textContent='得点 '+score+' 点の偏差値は '+hensachi.toFixed(1)+' です。\\n'
  +'偏差値 '+target+' に必要な得点は約 '+need.toFixed(1)+' 点です（平均 '+mean+'・標準偏差 '+sd+' の集団の場合）。\\n'
  +'※母集団（模試の種類・受験者層）が変われば、同じ得点でも偏差値は変わります。';});
</script>""",
    [("formula", "計算式と読み方",
      "<p>偏差値 ＝ 50 ＋ 10 ×（得点 − 平均点）÷ 標準偏差。平均点ちょうどで偏差値50、平均より標準偏差1つ分上で60、1つ分下で40になります。逆算は「必要得点 ＝ 平均点 ＋（目標偏差値 − 50）÷ 10 × 標準偏差」です。用語の整理は<a href=\"/terms/hensachi/\">偏差値とは</a>と<a href=\"/terms/hyojun-hensa/\">標準偏差とは</a>で確認できます。</p>"),
     ("caution", "注意点：偏差値の比較は同じ模試の中で",
      "<ul><li>模試ごとに受験者層（母集団）が違うため、別の模試の偏差値をそのまま比べることはできません。</li>"
      "<li>判定（A〜E）は偏差値だけでなく志望校の分布で決まります。読み方は<a href=\"/moshi-katsuyou/hensachi-hantei/\">模試の偏差値と判定の読み方</a>を参照してください。</li>"
      "<li>標準偏差が成績表にない模試では、この換算はできません。平均点だけでは偏差値は求まりません。</li></ul>" + MED_NOTE),
     ("next", "結果の次にやること",
      "<p>必要得点が出たら、<a href=\"/tools/goukaku-haibun/\">科目配分シミュレータ</a>で科目ごとの目標に分け、<a href=\"/moshi-katsuyou/\">模試の活用法</a>で復習の順序を決めてください。</p>")],
    [("平均点だけ分かれば偏差値は計算できますか？", "できません。集団の散らばりを示す標準偏差が必要です。成績表に標準偏差の記載がある模試で使ってください。"),
     ("偏差値65は上位何％ですか？", "得点分布が正規分布に近い場合の目安はありますが、実際の分布は模試ごとに違います。順位や判定は成績表の実数で確認してください。"),
     ("別の模試の偏差値と比べられますか？", "母集団が違うため、そのままでは比べられません。同じ模試の推移で見るのが基本です。")],
    [("/terms/hensachi/", "偏差値とは"), ("/terms/hyojun-hensa/", "標準偏差とは"),
     ("/moshi-katsuyou/hensachi-hantei/", "模試の偏差値と判定の読み方")])

KAKOMON_ROWS = "".join(
    f'<tr><td><input id="kname{i}" value="{n}" aria-label="科目名{i+1}"></td>'
    f'<td><input id="kmax{i}" type="number" min="1" value="{mx}" aria-label="満点{i+1}"></td>'
    f'<td><input id="kcur{i}" type="number" min="0" value="{cur}" aria-label="現在の過去問得点{i+1}"></td>'
    f'<td><input id="kease{i}" type="number" min="1" max="5" value="3" aria-label="伸ばしやすさ{i+1}"></td></tr>'
    for i, (n, mx, cur) in enumerate([("英語", 150, 80), ("数学", 150, 70), ("国語", 100, 60),
                                      ("選択科目", 100, 50), ("その他", 100, 40)]))
tool_page(
    "kakomon-mokuhyo",
    "過去問目標点計算｜安全マージン込みの科目目標｜黒田塾",
    "自分で設定した目標合計点に安全マージンを上乗せし、過去問演習での科目ごとの目標点と現在の得点との差を計算する無料ツールです。合格最低点は大学・年度で違うため、要項や公表資料で確認した数字を入力してください。",
    "過去問目標点計算ツール",
    ["目標合計点に安全マージン（％）を上乗せした「演習目標」を作ります",
     "科目ごとの目標点と、現在の過去問得点との差（不足）を表示します",
     "過去問の点数は年度・採点基準でぶれるため、複数年分で見るのが前提です"],
    "過去問目標点計算は、目標合計点に安全マージンを上乗せし、伸びしろと伸ばしやすさで科目へ配分して、過去問演習の科目別目標点を示す計算道具です。",
    f'''<label>目標合計点（自分で設定）<input id="target" type="number" value="420"></label>
<label>安全マージン（％）<input id="margin" type="number" min="0" max="30" value="5"></label>
<p>下の初期値は計算例です。特定の大学の配点・合格最低点ではありません。志望校の要項・公表資料で確認した満点に書き換えてください。</p>
<div class="table-scroll"><table><thead><tr><th>科目</th><th>満点</th><th>現在の過去問得点</th><th>伸ばしやすさ</th></tr></thead><tbody>{KAKOMON_ROWS}</tbody></table></div>
<button type="button" id="calc">過去問の科目目標を計算する</button>''',
    """<script>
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
 out.textContent=lines.join('\\n');});
</script>""",
    [("howto", "使い方：目標・マージン・現在点の順に入れる",
      "<ol><li><strong>目標合計点</strong>は、志望校が公表する合格最低点などを参考に自分で設定します。このページには特定大学の合格最低点を埋め込んでいません。</li>"
      "<li><strong>安全マージン</strong>は本番のブレへの備えです。過去問で目標ちょうどしか取れない状態は、本番で下振れすると届きません。</li>"
      "<li><strong>現在の過去問得点</strong>は、時間を測って解いた直近の年度の点数を使います。採点は解説の基準に沿って厳しめに行うのが実務的です。</li></ol>"
      "<p>過去問の進め方全般は<a href=\"/kakomon-taisaku/\">過去問対策</a>にまとめています。過去問そのものの転載は行いません。問題は公式の過去問題集や大学の公表資料で確認してください。</p>"),
     ("caution", "注意点：1年分の点数で判断しない",
      "<ul><li>過去問の難易度は年度でぶれます。複数年分を解き、平均と最低の両方を見るのが前提です。</li>"
      "<li>記述式の自己採点は甘くなりがちです。第三者の添削で基準を合わせると目標の精度が上がります。</li>"
      "<li>科目目標は配分のたたき台です。単元別の失点分析とセットで使ってください。</li></ul>" + MED_NOTE),
     ("next", "結果の次にやること",
      "<p>科目目標が出たら、<a href=\"/tools/goukaku-haibun/\">科目配分シミュレータ</a>で模試ベースの配分とも突き合わせ、差が大きい科目から復習計画を立ててください。</p>")],
    [("安全マージンは何％が目安ですか？", "決まった正解はありません。本番のブレに備える考え方として、まず5％前後で試算し、過去問の年度間のぶれが大きい場合は広めに取るのが実務的です。"),
     ("合格最低点はどこで確認できますか？", "大学が公表する入試結果・学生募集要項などの公式資料で確認してください。年度で変動するため、複数年の動きもあわせて見てください。"),
     ("過去問は何年分やるべきですか？", "志望校と残り期間で変わります。進め方は過去問対策のページで扱っています。")],
    [("/terms/kakomon/", "過去問とは"), ("/terms/goukaku-saiteiten/", "合格最低点とは"),
     ("/kakomon-taisaku/", "過去問対策")])

# ---------------------------------------------------------------- hub
make_page(
    "/tools/", "計算ツール一覧｜配分・内申・偏差値・過去問｜黒田塾",
    "合格点までの科目配分、共通テスト得点調整のモデル、内申点、偏差値換算、過去問目標点をブラウザ内で計算できる無料ツール集です。入力は送信されず、配点や目標点は要項で確認した数字を使います。",
    "受験の計算ツール一覧",
    [("/tools/", "計算ツール")],
    ["5つの計算ツールはすべて無料で、入力はブラウザ内で完結します",
     "配点・合格最低点など大学固有の数字は埋め込まず、要項で確認した値を入力します",
     "既存の簡易AI診断・学習チェックとは役割が違い、数字の試算に特化しています"],
    "黒田塾の計算ツールは、科目配分・得点調整モデル・内申点・偏差値換算・過去問目標点の5種を、入力を送信せずブラウザ内で計算できる無料の道具集です。",
    [("list", "ツール一覧：目的から選ぶ",
      '<div class="table-scroll"><table class="guide-table"><thead><tr><th>ツール</th><th>分かること</th><th>使う場面</th></tr></thead><tbody>'
      '<tr><td><a href="/tools/goukaku-haibun/">合格点までの科目配分シミュレータ</a></td><td>不足点の科目別配分と科目目標点</td><td>模試の後に勉強配分を決めるとき</td></tr>'
      '<tr><td><a href="/tools/kyotsu-tokuten-chosei/">共通テスト得点調整の考え方と計算モデル</a></td><td>平均・標準偏差による換算の動き</td><td>得点調整の仕組みを理解したいとき</td></tr>'
      '<tr><td><a href="/tools/naishin-keisan/">内申点計算ツール</a></td><td>9教科の合計・評定平均・倍率換算</td><td>高校受験で内申を確認するとき</td></tr>'
      '<tr><td><a href="/tools/hensachi-kansan/">偏差値→得点換算ツール</a></td><td>得点→偏差値、目標偏差値→必要得点</td><td>模試の成績表を読むとき</td></tr>'
      '<tr><td><a href="/tools/kakomon-mokuhyo/">過去問目標点計算</a></td><td>安全マージン込みの科目別演習目標</td><td>過去問演習の目標を立てるとき</td></tr>'
      "</tbody></table></div>"),
     ("existing", "既存の診断・チェックとの違い（重複確認）",
      "<p>サイトにはすでに<a href=\"/shindan/\">簡易AI診断</a>（課題の整理）と<a href=\"/learning-check/\">学習チェック</a>があります。今回の計算ツールはそれらと重複しないよう、数値の試算だけに役割を絞りました。診断で課題を整理し、計算ツールで目標点に落とす、という順序で使う想定です。</p>"),
     ("caution", "共通の注意点",
      "<ul><li>大学固有の配点・合格最低点・倍率はページに埋め込んでいません。学生募集要項など公式発表で確認した数字を入力してください。</li>"
      "<li>計算結果は学習計画のたたき台であり、合否判定や合格保証ではありません。</li>"
      "<li>用語の意味は<a href=\"/terms/\">受験用語辞典</a>、料金は<a href=\"/pricing/\">料金・プラン（正本）</a>で確認してください。</li></ul>" + MED_NOTE)],
    [("ツールは無料ですか？", "無料です。登録も不要で、入力した数字はサーバーへ送信されません。"),
     ("志望校の配点が分かりません。", "学生募集要項など大学の公式発表で確認してください。分からないまま初期値で計算しても、自分の志望校の目標にはなりません。")],
    UNI_LINKS, kind="tool")

# ---------------------------------------------------------------- terms
# (slug, name, title, desc, definition, user, confused, system, example, related, tool_link)
TERMS = [
 ("kyotsu-test", "共通テスト", "共通テストとは｜国公立・私立での使われ方｜黒田塾",
  "共通テスト（大学入学共通テスト）の位置づけを、国公立大学の一次試験としての役割、私立大学での利用、二次試験との関係から整理します。科目・配点・日程は年度の公式発表で確認してください。",
  "共通テストとは、大学入試センターが実施する全国共通の学力試験で、国公立大学の一般選抜では一次試験として使われ、私立大学でも利用方式が設けられる場合があります。",
  "国公立大学を目指す受験生が中心ですが、私立大学の共通テスト利用方式を受ける受験生、推薦・総合型で共通テストを課される受験生も使います。",
  "旧センター試験とは別制度です。また、共通テストの点数そのものと、大学が傾斜配点で換算した後の点数は別物です。",
  "得点調整、共通テスト利用、傾斜配点、二段階選抜とセットで理解する必要があります。",
  "国公立大学の一般選抜では、共通テストと大学ごとの二次試験（個別学力検査）の合計で判定される形が一般的です。配点比率は大学・学部ごとに違います。",
  [("/terms/tokuten-chosei/", "得点調整"), ("/terms/kyotsu-riyo/", "共通テスト利用"), ("/kyotsu-taisaku/", "共通テスト対策")],
  ("/tools/kyotsu-tokuten-chosei/", "得点調整の計算モデル")),
 ("tokuten-chosei", "得点調整", "得点調整とは｜共通テストで科目差をならす仕組み｜黒田塾",
  "得点調整は、選択科目間の難易差による有利・不利を是正するために得点を統計的に換算する仕組みです。実施の有無や方法は年度ごとに公式発表されるため、一般論として整理します。",
  "得点調整とは、選択科目の間で生じた難易度の差による有利・不利を是正するために、得点を統計的に換算する仕組みのことです。",
  "共通テストで科目選択のある受験生と、その結果を使う大学の選考で関わります。",
  "大学側が行う傾斜配点（科目に重みを付ける換算）とは別の仕組みです。調整は試験実施側、傾斜配点は大学側の処理です。",
  "共通テストの制度の一部で、実施の有無・対象科目・方法は年度ごとに大学入試センターが公式発表します。",
  "科目選択のある教科で平均点の差が大きい場合に、換算後の点数が選考に使われる形が想定されます。年度固有の数値は公式発表で確認してください。",
  [("/terms/kyotsu-test/", "共通テスト"), ("/terms/keisha-haiten/", "傾斜配点"), ("/terms/soten/", "素点")],
  ("/tools/kyotsu-tokuten-chosei/", "得点調整の計算モデル")),
 ("hensachi", "偏差値", "偏差値とは｜平均50の物差しと模試での読み方｜黒田塾",
  "偏差値は平均点を50として、集団の中で自分の得点が平均からどれだけ離れているかを標準偏差を単位に表した数値です。模試の母集団が違えば同じ得点でも値が変わる点が重要です。",
  "偏差値とは、平均点を50として、集団の中で自分の得点が平均からどれだけ離れているかを標準偏差を単位に表した数値です。",
  "模試を受ける受験生と保護者が、志望校との距離感を測るために使います。",
  "得点率（満点に対する割合）とは別物です。平均点が低い試験では、得点率が低くても偏差値が高くなる場合があります。",
  "模試の判定（A〜E）や志望校の合格可能性の目安と組み合わせて使われます。",
  "同じ模試の中での推移を見るのが基本で、別の模試の偏差値とは母集団が違うため直接比べられません。",
  [("/terms/hyojun-hensa/", "標準偏差"), ("/terms/moshi-hantei/", "模試判定"), ("/moshi-katsuyou/hensachi-hantei/", "偏差値と判定の読み方")],
  ("/tools/hensachi-kansan/", "偏差値→得点換算ツール")),
 ("hyojun-hensa", "標準偏差", "標準偏差とは｜得点の散らばりと偏差値の関係｜黒田塾",
  "標準偏差は得点の散らばりの大きさを表す数値で、偏差値や得点調整の換算に使われます。平均点だけでは偏差値は求まらず、標準偏差が必要になる理由を整理します。",
  "標準偏差とは、集団の得点が平均点のまわりにどれだけ散らばっているかを表す数値です。",
  "模試の成績表を読む受験生や、得点調整・偏差値の仕組みを理解したい人が使います。",
  "平均点とは別の数字です。平均が同じでも、散らばりが大きい集団と小さい集団では偏差値の付き方が変わります。",
  "偏差値の計算と、得点調整の線形換算モデルの両方で使われます。",
  "模試の成績表に平均点と標準偏差が載っていれば、得点から偏差値を自分で換算できます。",
  [("/terms/hensachi/", "偏差値"), ("/terms/tokuten-chosei/", "得点調整")],
  ("/tools/hensachi-kansan/", "偏差値→得点換算ツール")),
 ("soten", "素点", "素点とは｜換算前の点数と傾斜配点との違い｜黒田塾",
  "素点は換算や調整を受ける前の、そのままの得点のことです。大学の選考で使われる換算後の点数との違い、自己採点の素点をどう扱うかを整理します。",
  "素点とは、傾斜配点や得点調整などの換算を受ける前の、そのままの得点のことです。",
  "自己採点をする受験生と、配点表を読む保護者が使います。",
  "換算点（大学が配点比率で直した後の点数）とは別物です。素点が高くても、配点比率の小さい科目では合否への影響は小さくなります。",
  "傾斜配点、得点調整、共通テスト利用の各制度で、素点から換算点への変換が行われます。",
  "共通テストの自己採点は素点であり、国公立大学の判定では大学ごとの配点で換算された後の合計が使われるのが一般的です。",
  [("/terms/kansanten/", "換算点"), ("/terms/keisha-haiten/", "傾斜配点"), ("/terms/tokuten-chosei/", "得点調整")],
  ("/tools/goukaku-haibun/", "科目配分シミュレータ")),
 ("kansanten", "換算点", "換算点とは｜配点比率で直した後の点数の読み方｜黒田塾",
  "換算点は素点を大学の配点比率などで直した後の点数です。素点との違い、科目配分の計算で換算後の点数を使う理由を整理します。",
  "換算点とは、素点を大学の配点比率や換算方式で直した後の、選考に使われる点数のことです。",
  "志望校の配点表を見て目標点を立てる受験生が使います。",
  "素点とは別物です。また、得点調整後の点数とも、処理する主体と目的が違います。",
  "傾斜配点のある大学や、共通テストと二次試験の合計で判定する国公立大学で使われます。",
  "配点比率の大きい科目は、素点の1点が換算点では大きく効きます。科目配分は換算後の点数で考えるのが正確です。",
  [("/terms/soten/", "素点"), ("/terms/keisha-haiten/", "傾斜配点")],
  ("/tools/goukaku-haibun/", "科目配分シミュレータ")),
 ("goukaku-saiteiten", "合格最低点", "合格最低点とは｜目標設定での使い方と注意点｜黒田塾",
  "合格最低点は合格者の中で最も低かった点数のことで、目標設定の参考になります。年度で変動するため、そのまま目標にせず安全マージンを足す考え方を整理します。",
  "合格最低点とは、その年度の合格者の中で最も低かった合計点のことです。",
  "志望校の目標点を立てる受験生と保護者が、大学の公表資料で確認して使います。",
  "ボーダーライン（合格可能性が分かれる目安のライン）とは別物です。合格最低点は結果の実数、ボーダーは予測の目安です。",
  "一般選抜の結果公表や、過去問演習の目標設定と組み合わせて使われます。",
  "公表の有無や形式は大学ごとに違います。確認できる場合は複数年の動きを見て、少し上乗せした点数を目標にするのが実務的です。",
  [("/terms/border-line/", "ボーダーライン"), ("/terms/kakomon/", "過去問"), ("/terms/ippan-senbatsu/", "一般選抜")],
  ("/tools/kakomon-mokuhyo/", "過去問目標点計算")),
 ("border-line", "ボーダーライン", "ボーダーラインとは｜模試判定との関係と注意点｜黒田塾",
  "ボーダーラインは合格と不合格の可能性が分かれる目安のラインで、模試会社などが示す予測値です。合格最低点という結果の実数との違いを整理します。",
  "ボーダーラインとは、合格可能性がおよそ半々に分かれる目安として示される点数や偏差値のラインのことです。",
  "模試の判定表を見る受験生が、志望校との距離を測るために使います。",
  "合格最低点（実際の合格者の最低点）とは別物です。ボーダーは予測、合格最低点は結果です。",
  "模試判定（A〜E）と組み合わせて使われ、判定基準の作り方は模試ごとに違います。",
  "同じ大学でも模試ごとにボーダーの示し方が違うため、同じ模試の推移で見るのが基本です。",
  [("/terms/goukaku-saiteiten/", "合格最低点"), ("/terms/moshi-hantei/", "模試判定"), ("/terms/hensachi/", "偏差値")],
  ("/tools/hensachi-kansan/", "偏差値→得点換算ツール")),
 ("ippan-senbatsu", "一般選抜", "一般選抜とは｜推薦・総合型との違いと位置づけ｜黒田塾",
  "一般選抜は学力検査を中心に合否を決める入試方式で、学校推薦型選抜・総合型選抜と並ぶ柱です。共通テストや二次試験との関係を整理します。",
  "一般選抜とは、学力検査の得点を中心に合否を判定する入試方式のことです。",
  "大学受験生の多くが使う方式で、推薦・総合型と併願する受験生もいます。",
  "学校推薦型選抜（学校の推薦が必要）や総合型選抜（書類・面接・小論文など多面的評価）とは、選考の材料が違います。",
  "共通テスト、二次試験、併願・専願の考え方とセットで理解する必要があります。",
  "国公立大学では共通テストと二次試験の合計、私立大学では大学ごとの学力検査が中心になる形が一般的です。科目・配点は要項で確認してください。",
  [("/terms/sogogata-senbatsu/", "総合型選抜"), ("/terms/gakko-suisen-gata/", "学校推薦型選抜"), ("/terms/heigan/", "併願")],
  ("/tools/goukaku-haibun/", "科目配分シミュレータ")),
 ("suberidome", "滑り止め", "滑り止めとは｜併願校の組み立て方と注意点｜黒田塾",
  "滑り止めは第一志望に届かなかった場合に進学できるよう併願する大学のことです。実力相応校との違い、併願の組み立ての考え方を整理します。",
  "滑り止めとは、第一志望に合格できなかった場合に備えて併願する、合格可能性の高い大学のことです。",
  "併願計画を立てる受験生と保護者が使います。",
  "実力相応校（現在の実力で合格が見込める大学）や挑戦校とは、位置づけが違います。滑り止めは「確実に進学先を確保する」役割です。",
  "併願、入学手続きの期限・費用の確認とセットで考える必要があります。",
  "日程が第一志望と重ならないか、入学手続きの期限と費用を事前に確認できるかが、滑り止め選びの実務上の要点です。",
  [("/terms/heigan/", "併願"), ("/terms/daiichi-shibo/", "第一志望"), ("/terms/nyuugaku-tetsuzuki/", "入学手続き")],
  ("/tools/goukaku-haibun/", "科目配分シミュレータ")),
 ("kakomon", "過去問", "過去問とは｜使い方と目標点の立て方｜黒田塾",
  "過去問は志望校で実際に出題された問題のことで、出題傾向の把握と目標点設定に使います。解く時期、採点の基準、複数年分で見る理由を整理します。",
  "過去問とは、志望校の入試で過去に実際に出題された問題のことです。",
  "一般選抜を受ける受験生が、傾向把握と時間配分の練習に使います。",
  "模試とは別物です。模試は母集団の中での位置、過去問は志望校の出題形式への対応度を測ります。",
  "合格最低点、安全マージン、科目配分と組み合わせて目標点を設定します。",
  "問題は大学の公表資料や公式の過去問題集で確認します。黒田塾では過去問の転載は行いません。",
  [("/terms/goukaku-saiteiten/", "合格最低点"), ("/kakomon-taisaku/", "過去問対策")],
  ("/tools/kakomon-mokuhyo/", "過去問目標点計算")),
 ("ashikiri", "足切り", "足切りとは｜二段階選抜との関係と注意点｜黒田塾",
  "足切りは、一定の基準に届かない受験者を次の段階の選考に進ませない仕組みの俗称です。二段階選抜との関係、基準の確認方法を整理します。",
  "足切りとは、共通テストの得点など一定の基準に届かない場合に、二次試験などの次の選考段階に進めない仕組みを指す言葉です。",
  "国公立大学を目指す受験生が、要項の二段階選抜の記載を確認する場面で使います。",
  "正式な制度名は二段階選抜です。また、合格最低点（最終判定の最低点）とも別物で、足切りは途中の段階の基準です。",
  "二段階選抜、共通テスト、一般選抜の制度とセットで理解する必要があります。",
  "実施の有無や基準は大学・学部・年度ごとに違います。学生募集要項の公式記載で確認してください。このページでは特定大学の基準数値を提示しません。",
  [("/terms/nijidankai-senbatsu/", "二段階選抜"), ("/terms/kyotsu-test/", "共通テスト"), ("/terms/goukaku-saiteiten/", "合格最低点")],
  ("/tools/goukaku-haibun/", "科目配分シミュレータ")),
]

for slug, name, title, desc, definition, user, confused, system, example, related, tool in TERMS:
    sections = [
        ("definition", f"{name}とは（定義）", f"<p><strong>{definition}</strong></p>"),
        ("user", "使う人・使う場面", f"<p>{user}</p>"),
        ("confused", "混同しやすい言葉", f"<p>{confused}</p>"),
        ("system", "関連する制度", f"<p>{system}</p>"),
        ("example", "該当する大学・方式の例", f"<p>{example}</p>" + MED_NOTE),
        ("tool", "数字で確認する",
         f'<p>この用語に関わる数字は、<a href="{tool[0]}">{tool[1]}</a>で自分の数字を入れて試算できます。'
         f'志望校別の対策は<a href="/online-juku/todai/">東大</a>・<a href="/online-juku/sokei/">早慶</a>・'
         f'<a href="/online-juku/march/">MARCH</a>の各ページ、用語の一覧は<a href="/terms/">受験用語辞典</a>で確認してください。</p>'),
    ]
    faqs = [(f"{name}の最新情報はどこで確認できますか？",
             "学生募集要項など大学・試験主催者の公式発表で確認してください。科目・配点・日程・基準は年度と方式で変わります。"),
            (f"{name}だけで合否は決まりますか？",
             "決まりません。選考は複数の材料の組み合わせで判定されます。このページは用語の意味と確認手順を整理するもので、合否判定ではありません。")]
    make_page(f"/terms/{slug}/", title, desc, f"{name}とは", [("/terms/", "受験用語辞典"), (f"/terms/{slug}/", name)],
              [definition, confused, "最新情報は学生募集要項など公式発表で確認"],
              definition, sections, faqs, related + [tool, ("/terms/", "受験用語辞典トップ")] + UNI_LINKS[:3],
              kind="term", term_name=name)

# ---------------------------------------------------------------- search
make_page(
    "/search/", "サイト内検索｜大学別・用語・ツールを探す｜黒田塾",
    "黒田塾サイト内のページをキーワードとカテゴリで検索できるページです。大学別ページ、用語辞典、計算ツール、共通テスト対策などを絞り込んで探せます。",
    "サイト内検索",
    [("/search/", "サイト内検索")],
    ["キーワードとカテゴリ（大学別・用語・ツールなど）で絞り込めます",
     "検索はブラウザ内で行い、入力は送信されません",
     "この検索ページ自体はnoindexで、検索エンジンには登録されません"],
    "サイト内検索は、黒田塾サイトのページ一覧（タイトル・説明・URL）からキーワードとカテゴリで絞り込む、ブラウザ内完結の検索ページです。",
    [("search", "検索する",
      '''<div class="r397h-tool"><label>キーワード<input id="q" type="search" placeholder="例：偏差値、東大、内申"></label>
<label>カテゴリ<select id="cat"><option value="">すべて</option><option value="specialty">大学別・学部別</option><option value="terms">用語辞典</option><option value="tools">計算ツール</option><option value="kyotsu">共通テスト</option><option value="suisen">推薦・総合型</option><option value="study-guides">勉強法ガイド</option><option value="online-juku">オンライン塾</option><option value="other">その他</option></select></label>
<button type="button" id="go">検索する</button><div class="r397h-out" id="out" aria-live="polite"></div><ul id="results"></ul></div>
<script>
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
</script>'''),
     ("design", "仕組みと設計メモ（静的サイトの範囲）",
      "<p>このサイトは静的HTMLのため、サーバー側の検索エンジンは持ちません。代わりに、全ページのタイトル・説明・URLを集めた <code>/search-index.json</code> をブラウザが読み込み、キーワード一致とカテゴリ（URLの階層）によるファセット絞り込みを行います。検索ページ自体は noindex とし、検索結果ページが検索エンジンに登録されないようにしています。</p>"
      "<p>索引は <code>tools/r397h_generate.py</code> の再実行で再生成できます。本文全文検索や表記ゆれ対応は静的構成の範囲外のため行いません。見つからない場合は<a href=\"/site-map/\">ページ一覧</a>と<a href=\"/terms/\">受験用語辞典</a>から探してください。</p>")],
    [("検索したキーワードは送信されますか？", "送信されません。索引ファイルをブラウザが読み込み、絞り込みはブラウザ内で行います。")],
    UNI_LINKS, kind="tool", noindex=True, extra_head=TOOL_CSS)

# ---------------------------------------------------------------- link injection
def inject(path, marker, html):
    f = PUB / path.strip("/") / "index.html"
    s = f.read_text(encoding="utf-8")
    if marker in s:
        print("skip (already)", path); return
    assert "</main>" in s, path
    s = s.replace("</main>", html + "</main>", 1)
    # 更新日をそろえる（meta / JSON-LD dateModified / byline）
    s = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)', rf"\g<1>{DATE}\g<2>", s)
    s = re.sub(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
    s = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
               rf"\g<1>{DATE}\g<2>", s)
    s = re.sub(r'(更新日：<time datetime=")\d{4}-\d{2}-\d{2}(">)\d{4}年\d{1,2}月\d{1,2}日',
               rf"\g<1>{DATE}\g<2>2026年12月21日", s)
    f.write_text(s, encoding="utf-8")
    print("injected", path)


terms_links = "".join(f'<a href="/terms/{s}/">{n}</a>' for s, n, *_ in TERMS)
inject("/terms/", "r397h:terms-hub",
       f'<!-- r397h:terms-hub --><section id="r397h-general"><h2>一般選抜・得点の言葉（新規追加）</h2>'
       f'<p>共通テスト・偏差値・合格最低点など、得点まわりの用語を追加しました。数字の試算は<a href="/tools/">計算ツール一覧</a>、'
       f'ページを探す場合は<a href="/search/">サイト内検索</a>も使えます。</p><nav class="jump-links">{terms_links}</nav></section>')

tool_links = ('<a href="/tools/">計算ツール一覧</a><a href="/tools/goukaku-haibun/">科目配分シミュレータ</a>'
              '<a href="/tools/kyotsu-tokuten-chosei/">得点調整モデル</a><a href="/tools/naishin-keisan/">内申点計算</a>'
              '<a href="/tools/hensachi-kansan/">偏差値換算</a><a href="/tools/kakomon-mokuhyo/">過去問目標点</a>'
              '<a href="/terms/">受験用語辞典</a><a href="/search/">サイト内検索</a>')
for p in ["/online-juku/todai/", "/online-juku/sokei/", "/online-juku/march/", "/online-juku/igakubu/",
          "/shindan/", "/kyotsu-taisaku/", "/moshi-katsuyou/hensachi-hantei/", "/kakomon-taisaku/",
          "/study-guides/naishin-keisan/", "/study-guides/kyotsu-tokuten-chousei/", "/site-map/"]:
    inject(p, "r397h:tools-links",
           f'<!-- r397h:tools-links --><section id="r397h-tools"><h2>計算ツールと用語辞典で数字を確認する</h2>'
           f'<p>目標点の配分、偏差値の換算、内申点の計算などをブラウザ内で試算できます。用語の意味は受験用語辞典で確認してください。</p>'
           f'<nav class="jump-links">{tool_links}</nav></section>')

# ---------------------------------------------------------------- search index
entries = []
for f in sorted(PUB.rglob("index.html")):
    s = f.read_text(encoding="utf-8", errors="ignore")
    if 'content="noindex' in s:
        continue
    t = re.search(r"<title>(.*?)</title>", s)
    d = re.search(r'<meta content="([^"]*)" name="description"/>', s)
    rel = "/" + str(f.relative_to(PUB).parent).replace(".", "").strip("/") 
    rel = (rel + "/") if rel != "/" else "/"
    entries.append({"p": rel, "t": t.group(1) if t else rel, "d": d.group(1)[:80] if d else ""})
(PUB / "search-index.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
print("search-index entries", len(entries))
