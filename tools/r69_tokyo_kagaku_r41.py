#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r69（2026-11-29）第41弾: 東京科学大学の専門対策ページを新設する。

    python3 tools/r69_tokyo_kagaku_r41.py            # 生成・導線の反映
    python3 tools/r69_tokyo_kagaku_r41.py --check    # 書き込まず、前提だけ確認

作るページ:

* /specialty/tokyo-kagaku/  東京科学大学（理工学系6学院・医歯学系2学部）
  - 理工学系 一般選抜（前期日程）: 募集人員813人（学院別128〜261人）、個別テスト750点
    （数学300・英語150・物理150・化学150）、共通テスト6教科8科目1,000点は第1段階選抜のみ、
    出願1/25〜2/3・検定料17,000円・第1志望と第2志望・3/9発表・3/15手続・大岡山キャンパス
  - 理工学系 総合型選抜: 一般枠86人・女子枠139人（学院別）、第1段階は共通テスト、
    第2段階は2/7の総合問題、2/9発表・2/17手続
  - 理工学系 学校推薦型選抜: 生命理工学院のみ 一般枠15人・女子枠15人
  - 医歯学系 一般選抜: 前期183人（医学科69・歯学科33ほか）と後期27人。医学科・歯学科の
    前期は共通テスト180点＋個別360点＝540点、理科2科目、面接は配点なし
  - 医歯学系 後期: 共通テスト500点＋小論文100点＋面接100点＝700点
  - 医歯学系 特別選抜: 学校推薦型（医学科5・看護20・検査8・歯学科10・口腔保健衛生4・
    口腔保健工学2）と地域特別枠（医学科11）、評定平均の基準
  - 黒田塾の対策・進め方・料金・よくある質問・出典

一次情報:
* 東京科学大学「令和9（2027）年度 一般選抜（前期日程）学生募集要項」理工学系
  https://admissions.isct.ac.jp/ja/013/undergraduate/guideline
  （募集人員 p.3、出願資格 p.5、出願手続 p.7、選抜方法 p.9〜10）
* 東京科学大学「令和9（2027）年度 総合型選抜学生募集要項」理工学系
* 東京科学大学「令和9（2027）年度 学校推薦型選抜学生募集要項」理工学系
* 東京科学大学「令和9（2027）年度 一般選抜学生募集要項」医歯学系（2026年11月27日公開）
* 東京科学大学「令和9（2027）年度 特別選抜Ⅰ（学校推薦型選抜）学生募集要項」医歯学系

書かないこと: 合格最低点・得点率・倍率・合格保証、他塾の評価。料金は公開している
5プラン・単発添削3,000円・スポット相談12,000円のみ。何度実行しても同じ結果になる。
実行後に tools/line_cro_r27.py と tools/line_cro_r28.py の apply_page を、新設ページに
だけ当てる（全ページ一括実行はしない）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r37_pages as R  # noqa: E402
import r48_links as R48  # noqa: E402
import line_cro_r27 as R27  # noqa: E402
import line_cro_r28 as R28  # noqa: E402

SITE = R.SITE
TODAY = R.TODAY
SPECIALTY_TEMPLATE = R.SPECIALTY_TEMPLATE
page = R.page
node = R.node
speakable_webpage = R.speakable_webpage
breadcrumb = R.breadcrumb
faq = R.faq

KAGAKU = "/specialty/tokyo-kagaku/"

GUIDELINE = "https://admissions.isct.ac.jp/ja/013/undergraduate/guideline"
SE_IPPAN = "https://admissions.isct.ac.jp/ja/013/undergraduate/entrance-examination/se-general"
SOUGOU = "https://admissions.isct.ac.jp/ja/013/undergraduate/entrance-examination/comprehensive"
CHANGES = "https://admissions.isct.ac.jp/ja/013/undergraduate/changes"


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str | None = None) -> str:
    assert len(head) == len(widths), (head, widths)
    assert sum(widths) == 100, sum(widths)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    cap = f"<caption>{caption}</caption>" if caption else ""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">{cap}'
            f"<colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


def toc(items: list[tuple[str, str]]) -> str:
    lis = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in items)
    return ('<nav aria-label="目次" class="r7-toc"><strong>このページで確認すること</strong>'
            f"<ul>{lis}</ul></nav>")


def cards(items: list[tuple[str, str]]) -> str:
    body = "".join(f'<article class="r9-card"><h3>{h}</h3><p>{p}</p></article>'
                   for h, p in items)
    return f'<div class="r9-card-grid">{body}</div>'


TITLE = "東京科学大学の専門対策｜理工750点と医歯学の配点"
DESC = ("東京科学大学の2027年度入試を、理工学系（個別テスト750点・共通テストは第1段階のみ・"
        "総合型と女子枠）と医歯学系（前期540点・後期700点・面接）に分けて、募集人員・配点・"
        "日程から整理します。")
H1 = ("東京科学大学の専門対策。<br/>理工学系の750点と、"
      "医歯学系の2段階を分けて組み立てる。")

BYLINE = ('<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜'
          "東京大学教育学部卒</p>")

INTRO = (
    "<p>東京科学大学は、旧・東京工業大学の理工学系6学院と、旧・東京医科歯科大学の"
    "医歯学系2学部で構成されています。2027年度の入試は、理工学系と医歯学系で"
    "募集要項そのものが別に作られており、配点も日程も共通テストの使い方も異なります。</p>"
    "<p>理工学系の一般選抜（前期日程）は、個別テスト750点（数学300・英語150・物理150・"
    "化学150）で判定し、共通テストは志願者が募集人員の3.5倍を超えたときの第1段階選抜に"
    "だけ使います。医歯学系は前期と後期に分かれ、医学科・歯学科の前期は共通テスト180点＋"
    "個別360点の540点、面接は配点なしで一定の水準以上かどうかを見られます。</p>"
    "<p>このページでは、2027年度の募集要項に載っている募集人員・配点・時間割・出願・"
    "総合型と女子枠・医歯学系の特別選抜を整理します。同じ理系の"
    '<a href="/specialty/tokyo-rika/">東京理科大</a>や'
    '<a href="/specialty/sophia/">上智</a>の方式と並べると、'
    "自分が受けるべき方式が決めやすくなります。</p>"
)

ISSUES = (
    '<section id="issues"><h2>東京科学大学を目指す受験生の課題</h2>'
    "<h3>1. 理工学系と医歯学系で、要項も配点も別物になる</h3>"
    "<p>同じ大学ですが、理工学系（理・工・物質理工・情報理工・生命理工・環境・社会理工の"
    "6学院）と医歯学系（医学部・歯学部）は、募集要項が別に公表されています。"
    "理工学系は個別テスト750点で共通テストは足切りにだけ使い、医歯学系は共通テストを"
    "180〜720点に換算して個別テストと合算します。同じ「東京科学大学」として対策を"
    "まとめると、配点の読み違いが起きます。</p>"
    "<h3>2. 理工学系は、共通テストの1,000点が合否に入らない</h3>"
    "<p>理工学系の共通テストは6教科8科目1,000点ですが、これは全学院の志願者計が"
    "募集人員計の3.5倍を超えたときの第1段階選抜にだけ使います。"
    "第1段階を通れば、合否は個別テスト750点と調査書で決まります。"
    "共通テストの得点を積む勉強と、数学300点・理科300点の記述を書く勉強は、"
    "同じ比重で並べると足りなくなります。</p>"
    "<h3>3. 医歯学系は、共通テストが180点まで圧縮される</h3>"
    "<p>医学科と歯学科の前期は、共通テスト6教科8科目1,000点を180点に換算し、"
    "個別テスト360点と合わせた540点で判定します。共通テストで差がつきにくい代わりに、"
    "数学・理科2科目・英語の記述で差がつきます。理科は出願後に変更できないため、"
    "2科目の選択は出願前に決め切る必要があります。</p>"
    "<h3>4. 女子枠は総合型・学校推薦型の中にある</h3>"
    "<p>理工学系には2024年度から総合型選抜・学校推薦型選抜に女子枠が設けられ、"
    "2027年度は総合型で139人、学校推薦型で15人を募集します。一般選抜（前期日程）に"
    "女子枠はありません。女子枠は戸籍上の性別が女性であることが出願資格で、"
    "理学院・工学院・物質理工学院・情報理工学院では一般枠との併願ができません。</p>"
    "</section>"
)

OUTLINE_T = tbl(
    ["項目", "理工学系（6学院）", "医歯学系（2学部）"], [20, 40, 40],
    [[td("募集要項", True), td("理工学系として別に公表"),
      td("医歯学系として別に公表")],
     [td("一般選抜", True),
      td("前期日程のみ。募集人員813人"),
      td("前期183人・後期27人")],
     [td("共通テスト", True),
      td("6教科8科目1,000点。第1段階選抜にだけ使用"),
      td("前期6教科8科目／後期5教科7科目。得点を換算して合算")],
     [td("個別テスト", True),
      td("数学300・英語150・物理150・化学150の750点"),
      td("学科で異なる。医学科・歯学科は数学120・理科120・外国語120")],
     [td("面接", True), td("総合型・学校推薦型で実施"),
      td("全学科で実施。前期は口腔保健工学専攻だけ120点、後期は100点")],
     [td("キャンパス", True), td("大岡山（目黒区大岡山）"),
      td("湯島（文京区湯島）。前期の学力検査は代々木ゼミナール本部校")]],
    "2027年度 東京科学大学の2つの系の違い（各学生募集要項）")

OUTLINE = (
    '<section id="outline2027"><h2>2027年度は、理工学系と医歯学系で要項が分かれている</h2>'
    "<p>東京科学大学は2024年10月に旧・東京工業大学と旧・東京医科歯科大学が統合して"
    "できた大学です。入試は統合後も系ごとに運営され、2027年度も理工学系と医歯学系で"
    "別々の募集要項が公表されています。まず自分がどちらの系を受けるのかを確定させ、"
    "そのうえで配点を読みます。</p>"
    + OUTLINE_T
    + "<p>理工学系の募集要項は2026年10月19日、医歯学系の一般選抜の募集要項は"
    "2026年11月27日に公表されました。どちらも冊子での配布はなく、"
    "受験生サイトのPDFが一次情報です。</p></section>"
)

RIKOU_IPPAN_T = tbl(
    ["学院", "募集人員", "2年目以降の系"], [26, 16, 58],
    [[td("理学院"), td("128人", True),
      td("数学系・物理学系・化学系・地球惑星科学系")],
     [td("工学院"), td("261人", True),
      td("機械系・システム制御系・電気電子系・情報通信系・経営工学系")],
     [td("物質理工学院"), td("133人", True), td("材料系・応用化学系")],
     [td("情報理工学院"), td("106人", True), td("数理・計算科学系・情報工学系")],
     [td("生命理工学院"), td("105人", True), td("生命理工学系")],
     [td("環境・社会理工学院"), td("80人", True),
      td("建築学系・土木・環境工学系・融合理工学系")],
     [td("合計"), td("813人", True), td("—")]],
    "2027年度 理工学系 一般選抜（前期日程）の募集人員（学生募集要項 p.3）")

RIKOU_TIME_T = tbl(
    ["試験日", "科目", "時間", "配点"], [22, 20, 34, 24],
    [[td("2月25日（木）", True), td("数学", True), td("9:30〜12:30（180分）"),
      td("300点", True)],
     [td("2月25日（木）", True), td("英語", True), td("14:00〜15:30（90分）"),
      td("150点", True)],
     [td("2月26日（金）", True), td("物理", True), td("9:30〜11:30（120分）"),
      td("150点", True)],
     [td("2月26日（金）", True), td("化学", True), td("13:00〜15:00（120分）"),
      td("150点", True)],
     [td("合計", True), td("4科目", True), td("—"), td("750点", True)]],
    "2027年度 理工学系 個別テストの時間割と配点（学生募集要項 p.10）")

RIKOU_KYOTSU_T = tbl(
    ["教科", "配点", "科目"], [16, 14, 70],
    [[td("国語", True), td("200点", True), td("『国語』")],
     [td("地理歴史・公民", True), td("100点", True),
      td("『地理総合、地理探究』『歴史総合、日本史探究』『歴史総合、世界史探究』"
         "『公共、倫理』『公共、政治・経済』から1科目")],
     [td("数学", True), td("200点", True),
      td("『数学Ⅰ、数学A』『数学Ⅱ、数学B、数学C』の2科目")],
     [td("理科", True), td("200点", True), td("『物理』『化学』『生物』『地学』から2科目")],
     [td("外国語", True), td("200点", True),
      td("英語（リスニングを含む）などから1科目。英語はリーディング100点＋"
         "リスニング100点")],
     [td("情報", True), td("100点", True), td("『情報Ⅰ』")],
     [td("合計", True), td("1,000点", True), td("6教科8科目")]],
    "2027年度 理工学系 共通テストの教科・科目と配点（学生募集要項 p.9）")

RIKOU_SCHEDULE_T = tbl(
    ["事項", "日程"], [26, 74],
    [[td("共通テスト", True), td("2027年1月16日（土）・17日（日）")],
     [td("出願期間", True),
      td("2027年1月25日（月）〜2月3日（水）17時必着（Web登録は1月22日10時から）")],
     [td("第1段階選抜の発表", True), td("2月9日（火）12時頃。Web出願サイトのマイページ")],
     [td("個別テスト", True), td("2月25日（木）・26日（金）。大岡山キャンパス")],
     [td("合格発表", True), td("3月9日（火）12時頃")],
     [td("入学手続", True), td("3月15日（月）15時必着（Web手続）")],
     [td("追加合格の有無", True), td("3月29日（月）12時頃に公表")],
     [td("入学検定料", True),
      td("17,000円。ほかにサービス利用料990円、成績開示を希望する場合は500円")]],
    "2027年度 理工学系 一般選抜（前期日程）の日程（学生募集要項 p.3・p.7）")

RIKOU_IPPAN = (
    '<section id="rikou-ippan"><h2>理工学系 一般選抜（前期日程）は、個別テスト750点で決まる</h2>'
    "<p>理工学系の一般選抜は前期日程だけで、後期日程はありません。"
    "募集人員は6学院あわせて813人です。出願のときに第1志望と第2志望の2つの学院を"
    "登録でき、第1志望が不合格でも第2志望で合格となることがあります。"
    "個別テストの得点が同じ場合は、志望順位が高い者が上位になります。</p>"
    + RIKOU_IPPAN_T
    + "<h3>個別テストは4科目750点</h3>"
    "<p>2日間で数学・英語・物理・化学の4科目を解きます。4科目とも必須で、"
    "1科目でも受験しないと不合格です。数学は180分で300点と、配点も時間も最も重くなります。"
    "英語は90分150点、物理と化学は120分150点ずつです。</p>"
    + RIKOU_TIME_T
    + "<h3>共通テストは、第1段階選抜にだけ使う</h3>"
    "<p>共通テストは6教科8科目1,000点です。ただしこの得点は、全学院の志願者計が"
    "募集人員計の3.5倍を超えた場合の第1段階選抜にだけ使います（第1段階選抜は"
    "必ず実施されるものではありません）。第1段階で不合格になった場合、"
    "入学検定料のうち13,000円が返還されます。</p>"
    + RIKOU_KYOTSU_T
    + "<h3>出願と日程</h3>"
    "<p>Web出願は1月22日10時から登録でき、書類は2月3日17時必着です。"
    "出願後は志望学院と志望順を変更できません。国公立大学の「前期－後期」の併願は"
    "認められますが、「前期－前期」「後期－後期」の併願は認められません。</p>"
    + RIKOU_SCHEDULE_T
    + "<p>総合型選抜・学校推薦型選抜に合格した人は、2027年2月17日までに"
    "所定の辞退手続をして許可された場合を除き、前期日程を受験できません。"
    "他の国公立大学の総合型・学校推薦型に合格した人も、同じ期限までに辞退しないと、"
    "本学を受験しても合格者となれません。</p></section>"
)

RIKOU_SOUGOU_T = tbl(
    ["学院", "一般枠", "女子枠"], [40, 30, 30],
    [[td("理学院"), td("8人", True), td("15人", True)],
     [td("工学院"), td("17人", True), td("70人", True)],
     [td("物質理工学院"), td("20人", True), td("25人", True)],
     [td("情報理工学院"), td("6人", True), td("20人", True)],
     [td("生命理工学院"), td("15人", True), td("—")],
     [td("環境・社会理工学院A（建築学系）"), td("8人", True), td("3人", True)],
     [td("環境・社会理工学院B（土木・環境工学系）"), td("6人", True), td("3人", True)],
     [td("環境・社会理工学院C（融合理工学系）"), td("6人", True), td("3人", True)],
     [td("合計"), td("86人", True), td("139人", True)]],
    "2027年度 理工学系 総合型選抜の募集人員（総合型選抜学生募集要項 p.5）")

RIKOU_SOUGOU_2_T = tbl(
    ["学院", "第2段階の内容", "配点"], [22, 54, 24],
    [[td("理学院（一般枠）"), td("面接のみ。活動実績報告書についての質疑応答"),
      td("総合問題100点", True)],
     [td("理学院（女子枠）"),
      td("数学Ⅲの筆記30点＋共通テスト物理30点＋化学30点＋面接10点"),
      td("100点", True)],
     [td("工学院"), td("面接。物理・数学（数学Ⅲを含む）のテーマを説明する"),
      td("100点（女子枠は共テ100点を加え200点）", )],
     [td("物質理工学院"), td("面接。科学的な知識と考え方の試問"),
      td("200点（女子枠240点）", )],
     [td("情報理工学院"), td("面接。活動実績報告書の発表と質疑応答"),
      td("100点", True)],
     [td("生命理工学院"), td("生物の筆記90分と面接"),
      td("160点（共テ60点を含む）", )],
     [td("環境・社会理工学院A"), td("造形課題120分。建築に関連する形態の造形と説明"),
      td("100点", True)],
     [td("環境・社会理工学院B"), td("筆記を含む面接。公共的な課題の整理と解決"),
      td("100点", True)],
     [td("環境・社会理工学院C"), td("面接。環境・社会の課題に独自の見解をまとめる"),
      td("100点", True)]],
    "2027年度 理工学系 総合型選抜 第2段階選抜の内容と配点（同要項 p.14・p.16）")

RIKOU_SOUGOU = (
    '<section id="rikou-sougou"><h2>理工学系の総合型・学校推薦型は、女子枠を含めて設計されている</h2>'
    "<p>理工学系は一般選抜のほかに、総合型選抜と学校推薦型選抜を行います。"
    "どちらも2024年度から女子枠を設け、2027年度の総合型は一般枠86人・女子枠139人、"
    "学校推薦型は生命理工学院だけで一般枠15人・女子枠15人を募集します。"
    "総合型と学校推薦型の併願はできません。</p>"
    + RIKOU_SOUGOU_T
    + "<h3>第1段階は共通テスト、第2段階は2月7日の総合問題</h3>"
    "<p>総合型は、出願書類と共通テストで第1段階を行い、2月7日に大岡山キャンパスで"
    "第2段階の総合問題を実施します。第1段階の共通テストの配点は学院で異なり、"
    "工学院の一般枠は1,300点、物質理工学院の女子枠は1,200点、"
    "その他の多くは1,000点です。理学院は活動実績報告書を重視し、"
    "情報理工学院は概ね780点以上かどうかを基準にします。</p>"
    + RIKOU_SOUGOU_2_T
    + "<h3>出願から入学手続まで</h3>"
    "<p>出願は2026年12月14日（月）〜16日（水）で、Web登録は12月11日9時からです。"
    "第1段階の合格発表は2027年2月3日（水）18時15分頃、第2段階は2月7日（日）、"
    "合格発表は2月9日（火）12時頃、入学手続の締切は2月17日（水）15時です。"
    "総合型の合格者は入学を確約する必要があり、辞退は特別な事情がある場合に限り、"
    "2月17日15時までに辞退届を提出して許可されたときにだけ認められます。</p>"
    "<h3>女子枠のルール</h3>"
    "<p>女子枠は、戸籍上の性別が「女性」であることが出願資格です。"
    "理学院・工学院・物質理工学院・情報理工学院では一般枠と女子枠の併願ができません。"
    "環境・社会理工学院だけは一般枠と女子枠を併願でき、両方に合格した場合は"
    "女子枠での合格となります。志望できるのは1つの学院だけです。</p>"
    "<h3>学校推薦型選抜は生命理工学院のみ</h3>"
    "<p>学校推薦型選抜は生命理工学院だけで、一般枠15人・女子枠15人を募集します。"
    "学校長の推薦が必要で、1校2人までです。出願資格には、数学Ⅰ・Ⅱ・Ⅲ・A・B・Cに"
    "対応する科目をすべて既修または出願時に履修していること、"
    "「生物」「物理」「化学」のうち2科目以上を既修または履修していることが入ります。"
    "出願期間・日程は総合型と同じで、総合型との併願はできません。</p></section>"
)

IGAKU_BOSHU_T = tbl(
    ["学部・学科・専攻", "入学定員", "前期", "後期", "特別選抜"], [36, 16, 16, 16, 16],
    [[td("医学部 医学科"), td("97名", True), td("69名", True), td("10名", True),
      td("18名", True)],
     [td("医学部 保健衛生学科 看護学専攻"), td("55名", True), td("35名", True),
      td("—"), td("20名", True)],
     [td("医学部 保健衛生学科 検査技術学専攻"), td("35名", True), td("20名", True),
      td("7名", True), td("8名", True)],
     [td("歯学部 歯学科"), td("53名", True), td("33名", True), td("10名", True),
      td("10名", True)],
     [td("歯学部 口腔保健学科 口腔保健衛生学専攻"), td("22名", True), td("18名", True),
      td("—"), td("4名", True)],
     [td("歯学部 口腔保健学科 口腔保健工学専攻"), td("10名", True), td("8名", True),
      td("—"), td("2名", True)],
     [td("合計"), td("272名", True), td("183名", True), td("27名", True),
      td("62名", True)]],
    "2027年度 医歯学系の募集人員（一般選抜学生募集要項 p.7）")

IGAKU_HAIBUN_T = tbl(
    ["学部・学科・専攻", "共通テスト", "個別テスト等", "合計"], [40, 20, 20, 20],
    [[td("医学部 医学科"), td("180点", True), td("360点", True), td("540点", True)],
     [td("歯学部 歯学科"), td("180点", True), td("360点", True), td("540点", True)],
     [td("保健衛生学科 看護学専攻"), td("560点", True), td("300点", True),
      td("860点", True)],
     [td("保健衛生学科 検査技術学専攻"), td("720点", True), td("360点", True),
      td("1,080点", True)],
     [td("口腔保健学科 口腔保健衛生学専攻"), td("630点", True), td("300点", True),
      td("930点", True)],
     [td("口腔保健学科 口腔保健工学専攻"), td("720点", True), td("360点", True),
      td("1,080点", True)]],
    "2027年度 医歯学系 前期日程の配点（同要項 p.17）")

IGAKU_TIME_T = tbl(
    ["学科・専攻", "個別テスト等", "時間", "配点"], [26, 30, 22, 22],
    [[td("医学科・歯学科・検査技術学専攻"),
      td("数学／理科（2科目）／外国語／面接"), td("90分／120分／90分"),
      td("各120点＋面接", )],
     [td("看護学専攻・口腔保健衛生学専攻"),
      td("小論文／外国語／面接"), td("120分／90分"), td("180点＋120点", )],
     [td("口腔保健工学専攻"),
      td("小論文／外国語／面接"), td("60分／90分"), td("120点＋120点＋面接120点", )]],
    "2027年度 医歯学系 前期日程の個別テスト等（同要項 p.19〜20）")

IGAKU_SCHEDULE_T = tbl(
    ["事項", "前期日程", "後期日程"], [24, 38, 38],
    [[td("募集人員", True), td("183人"), td("27人（医学科10・歯学科10・検査7）")],
     [td("共通テスト", True), td("6教科8科目"),
      td("5教科7科目（地理歴史・公民を除く）")],
     [td("第1段階選抜", True),
      td("医学科・歯学科のみ募集人員の約4倍。2月9日13時発表"),
      td("医学科は約12倍・歯学科は約10倍。2月26日13時発表")],
     [td("個別テスト等", True), td("2月25日・26日"),
      td("小論文3月12日・面接3月13日")],
     [td("合格発表", True), td("3月9日13時"), td("3月23日13時")],
     [td("入学手続", True), td("3月9日〜12日"), td("3月23日〜27日")],
     [td("追加合格", True), td("3月28日以降に電話で連絡"),
      td("—")]],
    "2027年度 医歯学系 前期・後期日程の概要（同要項 p.15〜25）")

IGAKU_IPPAN = (
    '<section id="igaku-ippan"><h2>医歯学系は、前期と後期で試験の中身が変わる</h2>'
    "<p>医歯学系の一般選抜は、国公立大学と同じ分離分割方式で、前期日程と後期日程に"
    "分かれます。前期は学科ごとに個別テストの科目が異なり、後期は医学科・歯学科・"
    "検査技術学専攻だけが小論文と面接で選抜します。前期と後期は学内併願ができますが、"
    "前期に合格して3月12日までに入学手続をすると、後期を受験しても合格者とはなりません。</p>"
    + IGAKU_BOSHU_T
    + "<h3>医学科・歯学科の前期は、共通テスト180点＋個別360点</h3>"
    "<p>医学科と歯学科の前期は、共通テスト1,000点を180点に換算し、個別テスト360点と"
    "合わせた540点で判定します。個別テストは数学90分120点、理科120分120点、"
    "外国語90分120点で、理科は物理・化学・生物から2科目を選びます。"
    "選択した科目は出願後に変更できません。面接は2月26日に湯島キャンパスで行われ、"
    "配点はありませんが、一定の水準以上でないと合格になりません。</p>"
    + IGAKU_HAIBUN_T
    + IGAKU_TIME_T
    + "<p>看護学専攻と口腔保健衛生学専攻は小論文120分180点と外国語120点、"
    "口腔保健工学専攻は小論文60分120点・外国語120点・面接120点です。"
    "2027年度から口腔保健工学専攻の実技試験が廃止され、外国語の試験が導入されました。</p>"
    "<h3>共通テストの科目と換算</h3>"
    "<p>前期は6教科8科目です。国語・数学Ⅰ,A・数学Ⅱ,B,C・情報Ⅰが必須で、"
    "地理歴史・公民から1科目、理科から2科目、外国語から1科目を選びます。"
    "看護学専攻・口腔保健衛生学専攻・口腔保健工学専攻の理科は、「物理基礎・化学基礎・"
    "生物基礎」の3つの出題範囲から2つ、または「物理」「化学」「生物」の3科目から"
    "2科目を選びます。英語はリーディング100点を150点、リスニング100点を50点に換算し、"
    "200点満点として使います。</p>"
    + IGAKU_SCHEDULE_T
    + "<p>出願は2027年1月25日（月）10時から2月3日（水）15時まで（書類は17時必着）で、"
    "前期と後期を併願する場合は日程ごとに書類を別に郵送します。"
    "入学検定料は17,830円（検定料17,000円＋郵送料830円）で、"
    "Web出願サイトの手数料が別にかかります。前期の学力検査は代々木ゼミナール本部校"
    "代ゼミタワー（東京都渋谷区代々木2-25-7）、面接は湯島キャンパスです。</p></section>"
)

IGAKU_TOKUBETSU_T = tbl(
    ["選抜", "募集人員", "主な要件・日程"], [26, 26, 48],
    [[td("特別選抜Ⅰ（学校推薦型・医学科）"), td("5名", True),
      td("評定平均4.7以上、または特筆すべき特性・課外活動。1校2名まで")],
     [td("特別選抜Ⅰ（学校推薦型・看護学専攻）"), td("20名", True),
      td("学習成績概評A（評定平均4.3以上）。1校2名まで")],
     [td("特別選抜Ⅰ（学校推薦型・検査技術学専攻）"), td("8名", True),
      td("評定平均4.0以上。1校1名まで")],
     [td("特別選抜Ⅰ（学校推薦型・歯学科）"), td("10名", True),
      td("歯学への関心と英語力。1校2名まで")],
     [td("地域特別枠推薦選抜（医学科）"), td("11名", True),
      td("地域の推薦枠。学校推薦型との併願は不可")],
     [td("選考", True), td("小論文・面接・書類", ),
      td("小論文2026年11月24日、面接11月25日。第1段階11月16日、最終合格12月11日")]],
    "2027年度 医歯学系 特別選抜の募集人員と要件（特別選抜Ⅰ学生募集要項 p.7〜9）")

IGAKU_TOKUBETSU = (
    '<section id="igaku-tokubetsu"><h2>医歯学系の特別選抜は、評定平均の基準が学科ごとに違う</h2>'
    "<p>医歯学系の特別選抜は、学校推薦型選抜・国際バカロレア選抜・帰国生選抜・"
    "地域特別枠推薦選抜に分かれます。医学部医学科の18名は、地域特別枠11名・"
    "学校推薦型5名・国際バカロレア2名の内訳です。学校推薦型は小論文と面接、"
    "出願書類で選考し、2026年11月24日に小論文、25日に面接が行われました。</p>"
    + IGAKU_TOKUBETSU_T
    + "<p>学校推薦型の合格者または入学手続者が募集人員に満たない場合は、"
    "その不足分が一般選抜（前期日程）の募集人員に加わります。"
    "2027年度の特別選抜はすでに選考が終わっているため、これから出願する人は"
    "一般選抜の前期・後期が対象です。</p></section>"
)

METHOD = (
    '<section id="method"><h2>黒田塾の東京科学大学対策は、配点から逆算して科目を配分する</h2>'
    + cards([
        ("理工学系の750点を、数学300点から組み立てる",
         "数学は180分300点で、4科目のうち4割を占めます。演習量を増やす前に、"
         "大問ごとの完答と部分点の取り方を答案で確認し、300点のうちどこで積むかを決めます。"),
        ("共通テストは、足切りの1,000点として扱う",
         "理工学系の共通テストは第1段階選抜にだけ使います。3.5倍を超えた年に"
         "確実に通る水準を確保したうえで、個別テストの記述に時間を移します。"),
        ("医歯学系は、共通テストの圧縮と面接を分けて準備する",
         "医学科・歯学科の共通テストは1,000点を180点に圧縮するため、共通テストの100点差は"
         "18点差になります。"
         "個別の記述と、配点のない面接の水準を別に作ります。"),
        ("物理・化学の記述答案を、毎週添削する",
         "理工学系の物理・化学は各150点、医歯学系の理科は120点です。"
         "計算の途中式と、理由を書く答案を撮影して共有し、減点の型を潰します。"),
        ("総合型・女子枠は、出願書類から逆算する",
         "総合型は活動実績報告書と志望理由書800字が選考に入ります。"
         "第2段階の面接で聞かれる内容を前提に、書類の書き方から整えます。"),
    ])
    + "<p>黒田塾は教室を持たないオンライン専業で、答案は撮影して共有し、"
    "添削と面談はオンラインで完結します。通話が苦手な場合はテキストのみでも進められます。"
    "単発の答案添削は1回3,000円から、スポット相談は60分12,000円で受けられます。</p></section>"
)

FLOW_T = tbl(
    ["段階", "主な目的", "終了条件の例"], [16, 44, 40],
    [[td("診断", True), td("系と学院・学科、受ける方式を確定する"),
      td("配点と日程を1枚に整理し、科目ごとの目標点を書ける")],
     [td("土台", True), td("数学・理科の範囲の穴を、単元ごとに埋める"),
      td("共通テストで足切りを超える得点が安定する")],
     [td("記述", True), td("個別テストの答案を、時間内に書き切る"),
      td("数学は180分、理科は120分で見直しまで終わる")],
     [td("詰め", True), td("面接・小論文・出願書類を仕上げる"),
      td("志望理由書800字と面接の想定問答が完成する")]],
    "東京科学大学対策の進め方（黒田塾）")

FLOW = ('<section id="flow"><h2>対策の進め方</h2>'
        "<p>系と学院を決めずに勉強を始めると、共通テストと個別テストの配分が"
        "決まりません。診断で配点を1枚に整理してから、土台・記述・詰めの順に進めます。</p>"
        + FLOW_T + "</section>")

PRICING = (
    '<section id="pricing-note"><h2>料金について</h2>'
    "<p>専門対策の料金は、通常の継続受講と共通の5プラン（月額・税込・月4セット）です。"
    "面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・"
    "週2回79,990円・週3回104,990円で、志望校や地域によって料金が変わることはありません。"
    "単発の答案添削は1回3,000円、スポット相談は60分12,000円です。</p>"
    '<p><a href="/pricing/">料金の詳細</a>と'
    '<a href="/materials/">教材プラン</a>もあわせてご覧ください。</p></section>'
)

FAQ = [
    ("東京科学大学は、理工学系と医歯学系で入試が違いますか？",
     "違います。理工学系（理・工・物質理工・情報理工・生命理工・環境・社会理工の6学院）と"
     "医歯学系（医学部・歯学部）は、2027年度も募集要項が別に公表されています。"
     "理工学系の一般選抜は前期日程だけで、個別テスト750点と調査書で判定し、"
     "共通テストは第1段階選抜にだけ使います。医歯学系は前期と後期に分かれ、"
     "共通テストの得点を換算して個別テスト等と合算します。"),
    ("理工学系の一般選抜は、何点満点ですか？",
     "個別テストが750点です。数学300点（180分）、英語150点（90分）、"
     "物理150点（120分）、化学150点（120分）の4科目で、4科目とも必須です。"
     "2月25日に数学と英語、2月26日に物理と化学を解きます。"
     "共通テスト6教科8科目1,000点は、志願者計が募集人員計の3.5倍を超えたときの"
     "第1段階選抜にだけ使います。"),
    ("理工学系の共通テストは、何科目必要ですか？",
     "6教科8科目です。国語200点、地理歴史・公民100点、数学200点、理科200点、"
     "外国語200点、情報100点の合計1,000点で、指定科目を1つでも受験していないと"
     "合格の対象になりません。地理歴史・公民を2科目受験した場合は第1解答科目を使います。"),
    ("理工学系の総合型選抜の女子枠は、どんな枠ですか？",
     "2024年度から設けられた、戸籍上の性別が「女性」である人が出願できる枠です。"
     "2027年度は総合型で139人（理15・工70・物質理工25・情報理工20・"
     "環境・社会理工A/B/C各3）、学校推薦型で15人（生命理工）を募集します。"
     "理・工・物質理工・情報理工では一般枠と女子枠の併願ができませんが、"
     "環境・社会理工学院だけは併願でき、両方に合格すると女子枠での合格になります。"),
    ("医学科の前期日程は、何点満点ですか？",
     "540点です。共通テスト6教科8科目1,000点を180点に換算し、個別テスト360点"
     "（数学120点・理科120点・外国語120点）と合わせます。面接は2月26日に"
     "湯島キャンパスで行われますが、配点はなく、一定の水準以上かどうかで評価されます。"),
    ("医学科の理科は、何科目ですか？",
     "物理・化学・生物から2科目です。120分で120点、1科目60点ずつになります。"
     "選択した科目は出願後に変更できません。歯学科と検査技術学専攻も同じ2科目です。"),
    ("医歯学系の後期日程は、どんな試験ですか？",
     "医学科10人・歯学科10人・検査技術学専攻7人の募集で、共通テスト500点、"
     "小論文100点、面接100点の合計700点です。共通テストは5教科7科目"
     "（地理歴史・公民を除く）で、小論文は120分、3月12日に行われます。"
     "医学科の小論文は英文で出題される場合があります。"),
    ("医歯学系の入学検定料はいくらですか？",
     "17,830円です。入学検定料17,000円と郵送料830円の合計で、"
     "Web出願サイトの手数料が別にかかります。前期と後期を併願する場合は、"
     "日程ごとに検定料と書類が必要です。"),
    ("総合型・学校推薦型に合格すると、前期日程は受けられませんか？",
     "受けられません。理工学系の総合型・学校推薦型の合格者は、2027年2月17日までに"
     "所定の辞退手続をして許可された場合を除き、前期日程を受験できません。"
     "また、他の国公立大学の総合型・学校推薦型に合格した人も、同じ期限までに"
     "辞退しないと、本学を受験しても合格者となれません。"),
    ("第2志望の学院を登録すると、どうなりますか？",
     "理工学系の一般選抜では、第1志望と第2志望の2つの学院を登録できます。"
     "第1志望が不合格でも第2志望で合格となることがあります。"
     "個別テストの得点が同じ場合は、志望順位が高い人が上位になります。"
     "出願後は志望学院も志望順も変更できません。"),
    ("総合型で必要な書類は何ですか？",
     "全学院共通で調査書と志望理由書800字が必要です。理学院（一般枠）と"
     "情報理工学院は活動実績報告書、環境・社会理工学院の女子枠も活動実績報告書が"
     "必要です。生命理工学院の女子枠は、志望理由書に学習・活動・研究の実績を"
     "含めて書きます。"),
    ("オンラインだけでも東京科学大学の対策はできますか？",
     "できます。黒田塾は教室を持たないオンライン専業で、全国47都道府県から"
     "同じ料金・同じ内容で受講できます。数学や理科の答案は撮影して共有し、"
     "添削はオンラインで完結します。通話が苦手な場合はテキストのみでも進められます。"),
]

MAIN = (
    '<main class="detail" id="main-content">'
    '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
    '<li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li>'
    '<li aria-current="page">東京科学大学専門対策</li></ol></nav>'
    f"<h1>{H1}</h1>"
    + BYLINE
    + INTRO
    + '<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong>'
    "<p>東京科学大学の系と学院、受ける方式、現在の答案を並べ、"
    "科目ごとの配分を決めます。"
    "面談実施後、希望者に90日学習ロードマップ設計キットを進呈します。</p>"
    '<a class="btn btn-dark" href="/contact/?topic=specialty-tokyo-kagaku-strategy'
    '&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>'
    '<p class="note">2027年度入学者選抜（2026年度実施）向けの整理です。'
    "募集人員・配点・日程・方式は年度によって変わります。"
    "出願の前に、必ず東京科学大学の学生募集要項と学校の進路指導で確認してください。</p>"
    + toc([("issues", "課題"), ("outline2027", "2つの系の違い"),
           ("rikou-ippan", "理工学系 一般選抜"),
           ("rikou-sougou", "理工学系 総合型・推薦"),
           ("igaku-ippan", "医歯学系 前期・後期"),
           ("igaku-tokubetsu", "医歯学系 特別選抜"),
           ("method", "黒田塾の対策"), ("flow", "対策の進め方"),
           ("pricing-note", "料金"), ("faq", "よくある質問")])
    + ISSUES
    + OUTLINE
    + RIKOU_IPPAN
    + RIKOU_SOUGOU
    + IGAKU_IPPAN
    + IGAKU_TOKUBETSU
    + METHOD
    + FLOW
    + PRICING
    + '<section id="faq"><h2>東京科学大学の対策についてよくある質問</h2>'
    + R.details(FAQ)
    + "</section>"
    + '<section id="sources"><h2>出典</h2><ul>'
    + f'<li><a href="{GUIDELINE}" rel="noopener" target="_blank">'
      "東京科学大学「募集要項」（理工学系・医歯学系の2027年度募集要項一覧）</a></li>"
    + f'<li><a href="{SE_IPPAN}" rel="noopener" target="_blank">'
      "東京科学大学「一般選抜（前期日程）」理工学系</a></li>"
    + f'<li><a href="{SOUGOU}" rel="noopener" target="_blank">'
      "東京科学大学「総合型選抜」理工学系</a></li>"
    + f'<li><a href="{CHANGES}" rel="noopener" target="_blank">'
      "東京科学大学「入試制度の変更点」</a></li>"
    + "</ul><p>本ページは、上の一次情報のうち募集人員・配点・日程・出願要件だけを"
    "転記しています。合格最低点・得点率・倍率は掲載していません。"
    "年度で変わるため、出願の前に必ず学生募集要項で確認してください。</p></section>"
    + '<nav aria-label="関連ページ" class="jump-links">'
    '<a href="/specialty/">大学受験の専門対策トップ</a>'
    '<a href="/specialty/tokyo-rika/">東京理科大専門対策</a>'
    '<a href="/specialty/sophia/">上智専門対策</a>'
    '<a href="/specialty/igakubu-buntan/">医学部受験の分担型対策</a>'
    '<a href="/specialty/sugaku/">数学専門対策</a></nav>'
    '<p class="editor-note"><a href="/about/#editorial-policy">'
    "教材の編集方針・誤りの連絡窓口</a></p>"
    '<section id="related-specialty-links"><h2>あわせて確認したい専門対策</h2>'
    "<p>志望校のグループや科目が近いページもあわせてご覧ください。"
    '<a href="/specialty/tokyo-rika/">東京理科大専門対策。方式と学科別の配点から、'
    "理系の出願を組み立てる。</a>・"
    '<a href="/specialty/sophia/">上智専門対策。3方式と英語外部検定の扱いを確認する。</a>・'
    '<a href="/specialty/igakubu-buntan/">医学部受験の分担型対策。理科2科目の配分を決める。</a>・'
    '<a href="/specialty/sugaku/">数学専門対策。計算・方針・答案を分けて、300点の数学を作る。</a>・'
    '<a href="/specialty/tokyo/">東京都の大学受験対策</a></p></section>'
    "</main>"
)


def build_graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            new.append(speakable_webpage(
                node(base, "WebPage"), path=KAGAKU, title=TITLE, desc=DESC,
                published=TODAY,
                extra={"about": {"@id": SITE + KAGAKU + "#service"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + KAGAKU + "#faq"}))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), KAGAKU, FAQ))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), KAGAKU, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("東京科学大学専門対策", SITE + KAGAKU),
            ]))
        elif t == "Service":
            s = node(base, "Service")
            s.update({
                "@id": SITE + KAGAKU + "#service",
                "name": TITLE,
                "url": SITE + KAGAKU,
                "description": DESC,
                "dateModified": TODAY,
                "serviceType": "東京科学大学の大学受験対策",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + KAGAKU,
                    "serviceLocation": {"@type": "VirtualLocation",
                                        "url": SITE + KAGAKU},
                },
            })
            new.append(s)
        else:
            new.append(n)
    return new


# --------------------------------------------------------------------------- #
# 導線
# --------------------------------------------------------------------------- #
CARD = (
    '<article class="r9-card"><h3><a href="/specialty/tokyo-kagaku/">'
    "東京科学大専門対策</a></h3><p>理工学系は個別テスト750点（数学300・英語150・物理150・"
    "化学150）と、共通テストは第1段階選抜のみ。医歯学系は医学科・歯学科の前期540点と"
    "後期700点、面接と特別選抜の評定基準までを要項で整理します。</p></article>"
)


def add_specialty_card(raw: str) -> str:
    if '<a href="/specialty/tokyo-kagaku/">' in raw:
        m = re.search(r'<article class="r9-card"><h3><a href="/specialty/tokyo-kagaku/">'
                      r'.*?</article>', raw, re.S)
        if m and m.group(0) != CARD:
            return raw[:m.start()] + CARD + raw[m.end():]
        return raw
    anchor = ('<article class="r9-card"><h3><a href="/specialty/tokyo-rika/">')
    if anchor not in raw:
        raise SystemExit("specialty tokyo-rika card anchor not found")
    return raw.replace(anchor, CARD + anchor, 1)


def add_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for n in data.get("@graph", []):
        if n.get("@type") == "ItemList" and str(n.get("@id", "")).endswith("#itemlist"):
            items = n["itemListElement"]
            url = SITE + KAGAKU
            if url in {it.get("url") for it in items}:
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": url, "name": "東京科学大学の専門対策"})
            for i, it in enumerate(items, 1):
                it["position"] = i
            n["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_sitemap(raw: str) -> str:
    if 'href="/specialty/tokyo-kagaku/"' in raw:
        return raw
    anchor = '<li><a href="/specialty/tokyo-rika/">東京理科大専門対策</a></li>'
    if anchor not in raw:
        raise SystemExit("site-map tokyo-rika anchor not found")
    return raw.replace(
        anchor,
        anchor + '<li><a href="/specialty/tokyo-kagaku/">東京科学大専門対策</a></li>',
        1)


def add_rikadai_link(raw: str) -> str:
    """東京理科大ページの関連リンクに、東京科学大への導線を足す（冪等）。"""
    if 'href="/specialty/tokyo-kagaku/"' in raw:
        return raw
    anchor = ('<a href="/specialty/sugaku/">数学専門対策</a></nav>')
    if anchor in raw:
        return raw.replace(
            anchor,
            '<a href="/specialty/sugaku/">数学専門対策</a>'
            '<a href="/specialty/tokyo-kagaku/">東京科学大学専門対策</a></nav>',
            1)
    m = re.search(r'<section id="related-specialty-links">.*?</section>', raw, re.S)
    if not m:
        raise SystemExit("tokyo-rika related links not found")
    block = m.group(0)
    new = block.replace(
        "</p></section>",
        "・<a href=\"/specialty/tokyo-kagaku/\">東京科学大学専門対策。"
        "理工学系750点と医歯学系の2段階を分けて準備する。</a></p></section>", 1)
    if new == block:
        raise SystemExit("tokyo-rika related links paragraph not found")
    return raw[:m.start()] + new + raw[m.end():]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 120, len(DESC)
    assert len(FAQ) == 12, len(FAQ)

    html = page(
        SPECIALTY_TEMPLATE,
        title=TITLE, desc=DESC, path=KAGAKU,
        og_type="website", og_image=SITE + "/og/university-exam.png",
        build_graph=build_graph,
        main_html=MAIN, slug="specialty-tokyo-kagaku", published=TODAY,
        cta_old="specialty-tokyo-rika", cta_new="specialty-tokyo-kagaku",
    )

    path = PUBLIC / KAGAKU.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    html = R27.apply_page(path, html, KAGAKU)
    html = R28.apply_page(path, html, KAGAKU)
    if args.check:
        print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        path.write_text(html, encoding="utf-8")
        print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")

    edits = [
        ("specialty/index.html", add_specialty_card),
        ("specialty/index.html", add_itemlist),
        ("specialty/tokyo-rika/index.html", add_rikadai_link),
        ("site-map/index.html", add_sitemap),
    ]
    for rel, fn in edits:
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        new = fn(raw)
        if new == raw:
            print(f"unchanged: {rel} ({fn.__name__})")
            continue
        new = R48.bump_dates(new)
        if args.check:
            print(f"would update: {rel} ({fn.__name__})")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {rel} ({fn.__name__})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
