#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r63 (2026-12-01): SEO抜本強化7h 第4ラン相当。
- 次バッチH2残件4件: 中学受験 男子校・女子校 / 大学受験 数学 計算ミス / 現代文 点数安定しない / 世界史 用語覚えられない
- CTA生成時埋め込み: 推薦系(sogogata/suisen)・中学受験系(junior-high-exam)・高校受験系(koukou guide) に文面表示oaMessageカード
- /shindan/ 結果画面: 診断タイプ名入りの文面を常時表示するLINEカード化 (JS 2ファイル)
未検証の数値・基準は書かない。冪等ではない。
"""
import pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"

def oa(msg):
    return OA + quote(msg, safe="")

def once(t, old, new, label):
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"[NG] {label}: anchor {n}")
    return t.replace(old, new, 1)

def cta_section(sid, msg):
    return (f'<section id="{sid}"><div class="cta-box"><h2>LINEで相談する（文面は入力済みです）</h2>'
            f'<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。</p>'
            f'<p class="r63-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')

def add_before_mainend(path, block, label):
    p = PUB / path
    t = p.read_text(encoding="utf-8")
    if "r63-" in t:
        raise SystemExit(f"[NG] {label}: already has r63")
    t = once(t, "</main>", block + "</main>", label)
    p.write_text(t, encoding="utf-8")
    print(label, "ok")

# 1. junior-high-exam: H2 section + CTA
JH_MSG = "中学受験について相談したいです。学年と今の塾・成績の状況を送るので、進め方を相談したいです。"
jh_sec = ('<section id="school-type-jh"><h2>男子校・女子校など、学校の種別で対策はどう変わるか</h2>'
 "<p>中学受験で男子校・女子校を志望する場合も、対策の出発点は「学校の種別」ではなく、その学校の過去問の形式です。出題の分量、記述の有無、算数で図形や速さのどの単元が重いかは、同じ男子校・女子校の中でも学校ごとに違います。種別のイメージで教材や進め方を決めず、志望校の過去問と募集要項を確認することが正本です。</p>"
 "<p>点検の順番は3つです。①過去問で、科目ごとの配点と制限時間に対する分量を確認する。②直近の模試や答案で、その形式で落としている単元を特定する。③残り期間で、その単元に戻る時間と過去問を解き直す時間を配分する。共学校も含め、学校種別が違ってもこの順番は変わりません。違うのは、戻る単元と演習の比重だけです。</p>"
 "<p>学校選びの段階では、種別だけで絞らず、通学時間、学校の進め方、入試科目の構成を並べて比べます。志望順位が固まっていない場合は、第一志望の形式に寄せた対策を軸にしつつ、基礎の単元を落とさない組み立てにすると、併願校が変わっても崩れにくくなります。過去問の見方は、このページの「過去問と合格最低点の見方」の節もあわせて確認してください。具体的な合格最低点などの数値は、学校の公表資料で確認するのが正本です。</p></section>")
add_before_mainend("junior-high-exam/index.html", jh_sec + cta_section("r63-cta-jh", JH_MSG), "junior-high")

# 2. careless-mistake: math calc section
cm_sec = ('<section id="math-calc-miss"><h2>大学受験の数学で計算ミスが多いときの直し方</h2>'
 "<p>大学受験の数学で計算ミスが多い場合、この記事の分類を数学用に当てはめると、符号の処理、式の転記、途中の計算を飛ばすことによる取り違え、の3か所に偏ることが多くあります。まず直近の演習3回分で、ミスが起きた行に印を付け、どの場所で起きたかを数えます。場所が特定できないまま演習量を増やしても、同じ行で同じミスが繰り返されます。</p>"
 "<p>直し方は場所ごとに違います。符号は、式変形の行ごとに符号だけを先に確認する手順を固定します。転記は、問題文の数値を写すときに指でなぞって照合する一手間を入れます。計算を飛ばす癖には、暗算で処理していた部分を1行書くルールを決めます。いずれも「気をつける」ではなく、手順として答案に組み込むことが要点です。</p>"
 "<p>本番形式の演習では、解き終わったあとの見直しで計算ミスだけを探す時間を分けて確保します。見直しの順番や、自分のミス一覧の作り方は、この記事の前半の節のとおりです。計算ミスが減らない場合は、計算以前に方針の立て方で焦りが生じていることもあるため、答案を持って切り分けてもらう方法もあります。</p></section>")
add_before_mainend("study-guides/careless-mistake/index.html", cm_sec, "careless-math")

# 3. gendaibun: unstable score
gd_sec = ('<section id="score-unstable"><h2>現代文の点数が安定しないときの点検</h2>'
 "<p>現代文の点数が安定しない場合、原因は「読める文章と読めない文章の差」にあることが多くあります。評論では取れるのに小説で落とす、本文の内容は分かるのに選択肢で外す、記述が部分点で止まるなど、崩れる場所は人によって違います。まず直近の模試や過去問3回分で、文章の種類と設問の形式ごとに失点を並べ、崩れる条件を特定します。</p>"
 "<p>点検の観点は3つです。①文章の種類（評論・小説・随筆）で偏りがあるか。②設問の形式（選択肢・抜粋・記述）で偏りがあるか。③時間配分が崩れて後半を急いでいないか。偏りが見えたら、その条件だけを対象に、本文の構造の取り方と根拠の探し方を戻します。偏りが見えない場合は、選択肢の比べ方（本文にない要素を消す手順）が演習ごとにぶれている可能性が高くなります。</p>"
 "<p>現代文は、解く量より「外した設問で、本文のどこに戻ればよかったか」を毎回記録するほうが安定に近づきます。記録が3回分たまると自分の崩れ方が見えるため、次に直す場所を1つに絞れます。</p></section>")
add_before_mainend("study-guides/gendaibun-yomikata/index.html", gd_sec, "gendaibun")

# 4. sekaishi: terms
sk_sec = ('<section id="terms-memorize"><h2>世界史の用語が覚えられないときは、流れとセットで戻す</h2>'
 "<p>世界史の用語が覚えられない場合、用語だけを単独で暗記しようとしていることが多くあります。用語は、地域ごとの縦の流れと、同時代の横のつながりの中に置いたときに定着します。覚えられない用語が出たら、その用語が「どの地域の、どの時代の、何の出来事に関わるか」を先に置き直します。</p>"
 "<p>戻り方は、①用語の前後の出来事を流れの中で確認する、②同じ時代の他地域と並べて違いを1つ書く、③翌日と週末に、用語を見て出来事を説明できるかで点検する、の3段階です。説明できない用語は、暗記の回数ではなく、置く場所（流れのどこか）が曖昧なままになっています。</p>"
 "<p>用語の定着は、この記事の「縦の流れ」「横のつながり」の節の組み立てと一体です。過去問で用語を問われたときに、出来事と結びつけて答えられるかが、定着の判断基準になります。</p></section>")
add_before_mainend("study-guides/sekaishi-yoko/index.html", sk_sec, "sekaishi")

# 5. CTA cards: recommendation cluster + koukou
REC_MSG = "推薦・総合型選抜を考えています。学年と評定・活動の状況を送るので、出願までの進め方を相談したいです。"
add_before_mainend("specialty/sogogata/index.html", cta_section("r63-cta-rec", REC_MSG), "sogogata-cta")
add_before_mainend("specialty/suisen/index.html", cta_section("r63-cta-rec", REC_MSG), "suisen-cta")
KK_MSG = "高校受験について相談したいです。学年と内申・定期テストの状況を送るので、進め方を相談したいです。"
add_before_mainend("study-guides/koukou-juken-online-juku/index.html", cta_section("r63-cta-kk", KK_MSG), "koukou-cta")

# 6. shindan JS: always show displayed-message LINE card with type name
old = """ if(primary==='line'){
  var names=state.subjects.map(function(id){return SUBJECT_NAME[id];}).join('・');
  var msg='簡易AI診断を受けました。タイプは「'+t.type+'」、困っているのは '+names+' です。相談したいです。';
  html+='<p>LINEで相談するときは、診断結果をそのまま送ると話が早くなります。<a href="https://line.me/R/oaMessage/%40670gzfpd/?'+encodeURIComponent(msg)+'" target="_blank" rel="noopener">無料相談を申し込む</a>（内容を確認してから送信してください）</p>';
 }"""
new = """ var names=state.subjects.map(function(id){return SUBJECT_NAME[id];}).join('・');
 var msg='簡易AI診断を受けました。タイプは「'+t.type+'」、困っているのは '+names+' です。相談したいです。';
 html+='<div class="cta-box r63-line-card"><h3>診断結果を文面に入れて、LINEで相談する</h3><p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。結果をコピーして貼る必要はありません。</p><p class="r63-line-msg">送信される文面：「'+esc(msg)+'」</p><p><a class="btn btn-line" href="https://line.me/R/oaMessage/%40670gzfpd/?'+encodeURIComponent(msg)+'" target="_blank" rel="noopener">無料相談を申し込む</a></p><p>通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。</p></div>';"""
for js in ["public/assets/shindan-diagnosis-r32-1117687acf29.js", "public/assets/shindan-diagnosis-r32.js"]:
    p = ROOT / js
    t = p.read_text(encoding="utf-8")
    t = once(t, old, new, js)
    p.write_text(t, encoding="utf-8")
    print(js, "ok")
print("r63 done")
