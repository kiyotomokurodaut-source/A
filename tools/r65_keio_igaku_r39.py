#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r65（2026-11-29）第39弾: 慶應義塾大学 医学部の専門対策ページを新設する。

    python3 tools/r65_keio_igaku_r39.py            # 生成・導線の反映
    python3 tools/r65_keio_igaku_r39.py --check    # 書き込まず、前提だけ確認

作るページ:

* /specialty/keio-igaku/  慶應義塾大学 医学部 医学科
  （一般選抜の募集人員66名・うち1名は栃木県地域枠、第1次試験は三田キャンパスで
   理科200点（物理・化学・生物から2科目）・数学150点・外国語150点の500点、
   第2次試験は3月1日に日吉キャンパスで小論文60分と調書記入・面接、
   出願・検定料60,000円・会場・学費・帰国生/外国人留学生の枠）

一次情報:
* 慶應義塾大学「2027年度 一般選抜要項」
  https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf
  （医学部 p.8、栃木県地域枠 p.9、日程 p.3、試験会場 p.32、入学に必要な費用 p.40、
  入学手続 p.36）
* 慶應義塾大学「一般選抜｜入試制度一覧」
  https://www.keio.ac.jp/ja/admissions/faculty/examinations/general-admissions/
* 慶應義塾大学「入試制度一覧」（帰国生・IB・外国人留学生の対象学部）
  https://www.keio.ac.jp/ja/admissions/faculty/examinations/
* 慶應義塾大学「2026/2027年度 帰国生対象入学試験 募集要項」
  https://www.keio.ac.jp/fixed-files/kikoku_youkou.pdf
* 慶應義塾大学「2027年度 医学部外国人留学生対象入学試験 募集要項」
  https://www.keio.ac.jp/fixed-files/ryugaku_medicine_youkou.pdf
* 慶應義塾大学 医学部「医学部の学びの流れ」
  https://www.keio.ac.jp/ja/med/about/academics/
* 慶應義塾大学 医学部 医学科「カリキュラム」
  https://www.keio.ac.jp/ja/med/department/medicine/curriculum/
* 慶應義塾大学「信濃町キャンパス」
  https://www.keio.ac.jp/ja/about/campus/shinanomachi/

書かないこと: 合格最低点・得点率・倍率・合格保証、他塾の評価。
実行後に tools/line_cro_r27.py と tools/line_cro_r28.py の apply_page を、
新設ページにだけ当てる（全ページ一括実行はしない）。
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

IGAKU = "/specialty/keio-igaku/"

YOUKOU = "https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf"
IPPAN = "https://www.keio.ac.jp/ja/admissions/faculty/examinations/general-admissions/"
SEIDO = "https://www.keio.ac.jp/ja/admissions/faculty/examinations/"
KIKOKU = "https://www.keio.ac.jp/fixed-files/kikoku_youkou.pdf"
RYUGAKU = "https://www.keio.ac.jp/fixed-files/ryugaku_medicine_youkou.pdf"
MANABI = "https://www.keio.ac.jp/ja/med/about/academics/"
CURRICULUM = "https://www.keio.ac.jp/ja/med/department/medicine/curriculum/"
SHINANO = "https://www.keio.ac.jp/ja/about/campus/shinanomachi/"


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str) -> str:
    assert len(head) == len(widths), (head, widths)
    assert sum(widths) == 100, sum(widths)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">'
            f"<caption>{caption}</caption><colgroup>{cols}</colgroup>"
            f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>")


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


TITLE = "慶應義塾大学医学部の専門対策｜500点と第2次小論文・面接"
DESC = ("慶應義塾大学医学部の2027年度一般選抜を、募集人員66名（栃木県地域枠1名を含む）、"
        "第1次500点（理科200・数学150・英語150）、3月1日の第2次小論文60分と面接から"
        "整理します。出願・会場・学費・帰国生の枠までまとめました。")
H1 = ("慶應義塾大学医学部の専門対策。<br/>500点の第1次と、"
      "日吉で行う第2次小論文・面接を分けて準備する。")

BYLINE = ('<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜'
          "東京大学教育学部卒</p>")

INTRO = (
    "<p>慶應義塾大学医学部の一般選抜は、第1次試験と第2次試験の2段階です。"
    "第1次は理科200点・数学150点・外国語150点の500点を、2月9日の1日で解きます。"
    "理科は物理・化学・生物から2科目を選び、1科目100点ずつです。"
    "第2次は3月1日に日吉キャンパスで行われ、60分の小論文と面接で評価されます。</p>"
    "<p>第1次と第2次は会場が違い、日程も2月と3月に分かれます。"
    "理科の選択科目は出願時に決めて変更できないため、出願の前に2科目を決め切る必要があります。"
    "このページでは、2027年度の一般選抜要項に載っている募集人員・配点・時間割・出願・学費と、"
    "栃木県地域枠・帰国生・外国人留学生の枠を整理します。慶應の他学部の対策は"
    '<a href="/specialty/keio/">慶應義塾大学の専門対策</a>、'
    "医学部受験の科目分担は"
    '<a href="/specialty/igakubu-buntan/">医学部受験の分担型対策</a>にまとめました。</p>'
)

ISSUES = (
    '<section id="issues"><h2>慶應義塾大学医学部を目指す受験生の課題</h2>'
    "<h3>1. 第1次と第2次で、会場も日程も分かれる</h3>"
    "<p>第1次試験は2月9日で三田キャンパス、第2次試験は3月1日で日吉キャンパスです。"
    "第1次の合格発表は2月19日で、そこから第2次までの約10日間に、小論文と面接の準備を"
    "詰めることになります。2月の時点で第1次の準備と第2次の準備を並行して進めておかないと、"
    "合格発表から本番までの10日間では足りません。</p>"
    "<h3>2. 理科は2科目を出願時に選び、変更できない</h3>"
    "<p>理科は物理・化学・生物の3つから2科目を選び、各100点で合計200点です。"
    "選択は出願時に行い、入学検定料の支払い後は変更が認められません。"
    "得意・不得意だけで決めると、出願後に組み替えが効かないため、"
    "第1次の得点設計まで含めて2科目を決める必要があります。</p>"
    "<h3>3. 小論文と面接は、第2次だけで評価される</h3>"
    "<p>第2次試験は小論文60分と、調書記入・面接です。面接は原則として受験番号順で、"
    "最後の面接の終了予定は17時です。小論文は短い時間で書き切る形式のため、"
    "構成を決めてから書く練習を、秋のうちに始めておく必要があります。</p>"
    "<h3>4. 検定料と初年度納入額が、他学部と違う</h3>"
    "<p>医学部の入学検定料は60,000円で、他学部の35,000円とは異なります。"
    "初年度納入額は3,973,350円で、6年間の学費は入学前に家族で確認しておく金額です。"
    "併願する学部が増えると検定料も積み上がるため、出願の組み立ては早めに決めます。</p>"
    "</section>"
)

EXAM_T = tbl(["項目", "2027年度の内容"], [24, 76],
             [[td("募集人員", True),
               td("医学科66名。うち1名は栃木県地域枠として募集します。")],
              [td("第1次試験", True),
               td("2月9日（火）。三田キャンパス。理科200点・数学150点・外国語150点の"
                  "合計500点で判定します。")],
              [td("第2次試験", True),
               td("3月1日（月）。日吉キャンパス。第1次試験の合格者だけが受験できます。"
                  "小論文60分と、調書記入・面接です。")],
              [td("第1次合格発表", True), td("2月19日（金）10:00。補欠者の発表はありません。")],
              [td("合格発表", True), td("3月5日（金）10:00。マイページで確認します。")],
              [td("出願", True),
               td("登録と検定料の支払いが2026年12月24日（木）10:00〜2027年1月18日（月）17:00、"
                  "書類の郵送が1月4日（月）〜18日（月）（消印有効、速達・簡易書留）です。")],
              [td("入学検定料", True), td("60,000円（1学部につき）。ほかに1回の出願登録につき"
                                          "サービス利用料1,100円がかかります。")],
              [td("共通テスト", True),
               td("使いません。一般選抜要項に大学入学共通テストの記載はなく、"
                  "本学の試験だけで判定します。")]],
             "2027年度 慶應義塾大学医学部 一般選抜の概要（一般選抜要項）")

EXAM = (
    '<section id="exam2027"><h2>2027年度 一般選抜の募集人員と配点</h2>'
    "<p>医学部の募集人員は66名で、そのうち1名が栃木県地域枠です。"
    "試験は第1次と第2次の2段階で、第1次の合否は500点の総合点で決まり、"
    "最終合否は第1次試験と第2次試験の成績を総合して判定されます。</p>"
    + EXAM_T
    + "<h3>第1次試験の時間割</h3>"
    "<p>第1次試験は1日で3科目を解きます。集合は9時30分で、"
    "理科から始まり、数学、外国語の順です。各時限の間には休憩があります。</p>"
    + tbl(["時限", "時間", "教科", "配点", "出題範囲"], [11, 26, 12, 12, 39],
          [[td("集合", True), td("9:30", True), td("—", True), td("計500点"),
            td("—")],
           [td("第1時限", True), td("10:00〜12:00（120分）"), td("理科", True),
            td("200点", True),
            td("「物理」「化学」「生物」から2科目を選択（各100点）。"
               "物理＝物理基礎・物理、化学＝化学基礎・化学、生物＝生物基礎・生物")],
           [td("第2時限", True), td("13:20〜15:00（100分）"), td("数学", True),
            td("150点", True),
            td("数学Ⅰ・Ⅱ・Ⅲ・A・B・C。Aは「図形の性質」「場合の数と確率」、"
               "Bは「数列」「統計的な推測」、Cは「ベクトル」"
               "「平面上の曲線と複素数平面」が出題範囲")],
           [td("第3時限", True), td("15:45〜17:15（90分）"), td("外国語", True),
            td("150点", True),
            td("英語コミュニケーションⅠ〜Ⅲ、論理・表現Ⅰ〜Ⅲ")]],
          "2027年度 慶應義塾大学医学部 第1次試験の時間割と出題範囲（一般選抜要項）")
    + "<h3>第2次試験の時間割</h3>"
    "<p>第2次試験は日吉キャンパスで行います。小論文のあとに調書記入と面接があり、"
    "面接は原則として受験番号順です。最後の面接の終了予定時刻は17時ですが、"
    "進行状況によっては過ぎる場合があります。</p>"
    + tbl(["時限", "時間", "内容"], [16, 30, 54],
          [[td("集合", True), td("8:45", True),
            td("第2次試験は8時15分から入場できます")],
           [td("第1時限", True), td("9:00〜10:00（60分）"), td("小論文")],
           [td("以降", True), td("第1時限終了後", True),
            td("調書記入・面接。面接は受験番号順で、終了予定は17時")]],
          "2027年度 慶應義塾大学医学部 第2次試験の時間割（一般選抜要項）")
    + "<h3>理科の選択と、当日の注意</h3>"
    "<p>理科の2科目は出願時に選択し、入学検定料の支払い後は変更できません。"
    "第1次試験の試験場は、選んだ理科の組み合わせ（物理・化学／物理・生物／化学・生物）"
    "ごとに受験番号で指定されます。遅刻の限度は第1時限が試験開始後30分、"
    "第2時限が15分、第3時限は開始時刻で、1時限でも受験しないと不合格になります。"
    "第2次試験の遅刻限度は第1時限の開始後10分です。</p>"
    "<p>第2次試験の日は、昼休みに試験場の外へ出ることができません。"
    "面接が午後になる場合もあるため、昼食と飲み物を持参します。"
    "面接を待つ間の読書は認められていますが、電子機器の使用は認められません。</p></section>"
)

SUBJECT = (
    '<section id="subject"><h2>理科200点・数学150点・英語150点を、どう配分するか</h2>'
    "<p>500点の内訳は理科200点、数学150点、外国語150点です。"
    "理科が2科目で200点と最も重く、数学と英語は同じ150点です。</p>"
    "<h3>理科200点：2科目の完成度が、そのまま総点になる</h3>"
    "<p>理科は物理・化学・生物から2科目を選び、それぞれ100点です。"
    "1科目だけ得意でも、もう1科目が伸びなければ200点のうち半分を落とします。"
    "選択は出願時に決めて変更できないため、秋の模試の結果だけでなく、"
    "入試の形式に合わせた演習での伸びを見て決めます。</p>"
    "<h3>数学150点：範囲は広く、100分で処理する</h3>"
    "<p>数学は数学Ⅰ・Ⅱ・Ⅲ・A・B・Cが出題範囲で、A・B・Cは単元が限定されています。"
    "100分で150点のため、1問あたりに使える時間は短くありません。"
    "記述式の答案で、方針と計算の過程を残す練習が必要です。</p>"
    "<h3>英語150点：90分で長文を読み切る</h3>"
    "<p>外国語は90分で150点です。慶應の英語は長文の読解が中心で、"
    "語数が多い文章を処理する速度と、段落の役割を押さえる読み方が問われます。"
    "医学部の英語は配点が理科と同じ150点のため、英語で失う点は理科1科目分に近い重さになります。</p>"
    "<h3>第2次の小論文60分と面接</h3>"
    "<p>第2次試験の小論文は60分です。資料や課題文を読み、限られた時間で構成を決めて"
    "書き切る必要があります。面接では、志望理由と、医学・医療への関心が問われます。"
    "第1次の対策と並行して、小論文の型と面接で話す内容を、秋から少しずつ作っておきます。</p>"
    "</section>"
)

APPLY = (
    '<section id="apply"><h2>出願・検定料・試験会場</h2>'
    "<p>出願は、インターネットの出願登録と入学検定料の支払い、出願書類の郵送の"
    "両方を行って完了します。登録と支払いは2026年12月24日（木）10:00から"
    "2027年1月18日（月）17:00まで、書類の郵送は1月4日（月）から1月18日（月）まで"
    "（締切日消印有効、速達・簡易書留）です。日本国外からの出願は締切日必着です。</p>"
    + tbl(["項目", "内容"], [26, 74],
          [[td("入学検定料", True),
            td("60,000円（医学部・1学部につき）。ほかに1回の出願登録につき"
               "サービス利用料1,100円。他学部は35,000円です")],
           [td("第1次試験会場", True),
            td("三田キャンパス（東京都港区三田）。理科の選択科目の組み合わせごとに、"
               "受験番号で試験場が指定されます")],
           [td("第2次試験会場", True),
            td("日吉キャンパス（神奈川県横浜市港北区）。第1次試験とは会場が異なります")],
           [td("第1次合格発表", True), td("2027年2月19日（金）10:00。補欠の発表はありません")],
           [td("合格発表", True), td("2027年3月5日（金）10:00。マイページで確認します")],
           [td("入学金等の支払期限", True), td("2027年3月12日（金）")],
           [td("入学手続の締切", True), td("2027年3月12日（金）")],
           [td("延納者の授業料等", True), td("2027年3月24日（水）13:00")]],
          "2027年度 慶應義塾大学医学部 一般選抜の出願・会場・日程（一般選抜要項）")
    + "<p>試験会場への車での入構はできず、送迎も控えるよう案内されています。"
    "下見のための立ち入りも控えるよう求められています。"
    "補欠者には、2027年3月24日（水）以降、第2次試験で記入した電話番号に"
    "入学の意思を確認する連絡が入ることがあります。</p></section>"
)

CAMPUS = (
    '<section id="campus"><h2>6年間のキャンパスと、初年度納入額</h2>'
    "<p>医学部は6年制で、1年次は日吉キャンパス、2年次以降は信濃町キャンパスで学びます。"
    "1年次は日吉が中心ですが、毎週水曜日の午後は信濃町キャンパスで「医学概論」などの"
    "講義を受けます。2年次からは医学専門教育が信濃町で本格的に始まり、"
    "3年次から臨床医学、4年次2学期から臨床実習の準備、5年次からは慶應義塾大学病院などで"
    "臨床実習が始まります。6年次の2月に医師国家試験を受けます。</p>"
    "<p>医学部・看護医療学部・薬学部の3学部には「医療系三学部合同教育」があり、"
    "チーム医療を見据えて学部を越えて学ぶ科目があります。"
    "1年次から6年次まで一貫したプロフェッショナリズム教育も、慶應の医学部の特徴です。</p>"
    + tbl(["費用", "2027年度 初年度納入額"], [46, 54],
          [[td("入学金", True), td("200,000円（初年度のみ）")],
           [td("在籍基本料", True), td("70,000円")],
           [td("授業料", True), td("3,040,000円")],
           [td("施設設備費", True), td("430,000円")],
           [td("実験実習費", True), td("230,000円")],
           [td("学生自治会費・健康保険互助組合"),
            td("3,350円（自治会費750円・加入費100円・組合費2,500円）")],
           [td("合計", True), td("3,973,350円")],
           [td("分納の場合", True), td("春学期2,086,725円・秋学期1,886,625円")]],
          "2027年度 慶應義塾大学医学部の初年度納入額（一般選抜要項）")
    + "<p>入学金と学生健康保険互助組合加入費は初年度のみで、それ以外は春学期・秋学期の"
    "2回に分けて納入できます。学費にはスライド制が適用され、在学中の金額は毎年変わります。"
    "6年間の総額は、初年度の額だけでは決まりません。</p></section>"
)

TOCHIGI = (
    '<section id="tochigi"><h2>栃木県地域枠（1名）の仕組み</h2>'
    "<p>医学部の募集人員66名のうち1名は、栃木県地域枠です。"
    "一般枠との併願はできず、出願のときにどちらかを選びます。"
    "第1次試験は一般枠と同一の内容で、第2次試験では小論文・面接に加えて、"
    "栃木県地域枠独自の面接が行われます。</p>"
    + tbl(["項目", "内容"], [26, 74],
          [[td("募集人員", True), td("1名（医学部66名のうち）")],
           [td("併願", True), td("一般枠との併願はできません。出願後の変更も認められません")],
           [td("第1次試験", True), td("一般枠と同一の内容・配点（500点）")],
           [td("第2次試験", True), td("小論文・面接に加えて、栃木県地域枠独自の面接を実施")],
           [td("出願資格", True),
            td("栃木県内の高等学校もしくは中等教育学校を卒業した者・2027年3月卒業見込みの者、"
               "または出願時の住民票上の住所が栃木県内の者")],
           [td("修学資金", True),
            td("入学金を含む学費相当分（6年間で2,200万円）を栃木県が貸与")],
           [td("返還免除", True),
            td("栃木県が指定する公的医療機関等で、貸与期間の1.5倍の期間（通常は9年間、"
               "初期臨床研修の2年間を含む）勤務すると免除")]],
          "2027年度 慶應義塾大学医学部 一般選抜（栃木県地域枠）（一般選抜要項）")
    + "<p>出願には同意書が必要で、住民票で資格を満たす場合は、2026年12月1日以降に発行された"
    "マイナンバーの記載がない住民票を添えます。返還免除の要件を満たさない場合は、"
    "貸与額に年10％の利息を加えて一括返還することになります。"
    "地域枠は義務と費用の両方で一般枠と条件が違うため、家庭で話したうえで決める制度です。</p>"
    "</section>"
)

OTHER = (
    '<section id="other"><h2>総合型・指定校推薦はなく、帰国生と留学生の枠がある</h2>'
    "<p>医学部には、日本語で出願できる総合型選抜と、指定校による推薦入試がありません。"
    "一般選抜以外の入口は、帰国生対象入学試験と外国人留学生対象入学試験です。"
    "国際バカロレア（IB）入試は法学部だけの実施で、医学部にはありません。</p>"
    + tbl(["入試", "募集人員", "2027年度の主な内容"], [22, 16, 62],
          [[td("一般選抜", True), td("66名", True),
            td("第1次2月9日・第2次3月1日。500点＋小論文・面接")],
           [td("栃木県地域枠", True), td("1名", True),
            td("一般選抜の中で募集。第2次に独自の面接")],
           [td("帰国生対象入学試験", True), td("若干名", True),
            td("2027年4月入学のみ。日本国籍・永住者・特別永住者のいずれかが必要。"
               "出願2026年7月3日〜14日、第1次（書類）発表9月8日、第2次9月27日、"
               "最終合格発表9月29日")],
           [td("外国人留学生対象入学試験"), td("若干名", True),
            td("日本留学試験（日本語・数学コース2・理科2科目）とTOEFL iBTまたはIELTSを提出。"
               "第1次（書類）発表9月8日、第2次9月27日は信濃町キャンパスで"
               "総合問題（数学）・模擬講義・面接、最終合格発表9月29日")]],
          "2027年度 慶應義塾大学医学部の入試制度（入試制度一覧・各募集要項）")
    + "<p>帰国生と外国人留学生の2027年度入試は、いずれも2026年9月に選考が終わっています。"
    "次年度の募集要項は、例年5月下旬頃に公開されます。"
    "同一年度に帰国生入試と外国人留学生入試の両方に出願することはできません。</p>"
    "<p>指定校推薦の対象は経済学部・法学部・商学部・理工学部・薬学部薬学科で、"
    "医学部は入っていません。推薦で慶應の医学部を考える場合は、"
    "まず在籍校が指定校かどうかを進路指導で確認してください。</p></section>"
)

METHOD = (
    '<section id="method"><h2>黒田塾の慶應医学部対策は、英語と小論文・面接から</h2>'
    + cards([
        ("英語150点を、理科と同じ重さで扱う",
         "英語は理科と同じ150点です。長文の処理速度と、段落の役割を押さえる読み方を、"
         "時間を計った演習で固めます。"),
        ("小論文は60分で書き切る型を作る",
         "第2次試験の小論文は60分です。課題文の読み取り、構成、根拠の置き方を"
         "答案ごとに確認し、時間内に書き切る練習を重ねます。"),
        ("面接で話す内容を、秋から言葉にする",
         "志望理由と医学・医療への関心を、面接で一貫して話せる形に整えます。"
         "第1次試験の準備と並行して、短い時間で練習します。"),
        ("数学は範囲を確認し、記述で残す",
         "数学Ⅰ・Ⅱ・Ⅲ・A・B・Cが出題範囲で、A・B・Cは単元が限定されています。"
         "範囲の穴を確認し、方針と計算の過程を答案に残す練習をします。"),
        ("理科は学校・予備校と分担する",
         "大学二次試験レベルの理科は指導対象外です。理科の演習は学校・予備校で進め、"
         "黒田塾では演習の順序と時間配分、答案の確認を担当します。"),
        ("第1次と第2次の日程から逆算する",
         "第1次は2月9日、第2次は3月1日です。合格発表から第2次までの10日間に"
         "何をするかを決め、年間の計画に組み込みます。"),
    ])
    + "<p>担当科目は英語・数学・国語・社会・小論文・面接です。"
    "理科（物理・化学・生物）は、大学二次試験レベルを指導対象外としているため、"
    "理科は学校・予備校と分担し、黒田塾では英語・数学と小論文・面接、"
    "そして全体の学習計画を担当します。</p></section>"
)

FLOW = (
    '<section id="flow"><h2>対策の進め方</h2>'
    + tbl(["段階", "主な目的", "終了条件の例"], [20, 40, 40],
          [[td("診断", True), td("理科の2科目を決め、4科目の目標点を置く"),
            td("理科2科目と英語・数学で、それぞれ何点取るかを説明できる")],
           [td("英語と数学の土台", True), td("長文の読み方と、数学の範囲の穴を埋める"),
            td("時間を計った演習で、失点の原因を分類できる")],
           [td("小論文と面接", True), td("60分で書き切る型と、話す内容を作る"),
            td("構成メモから答案を書き切れる")],
           [td("出願・仕上げ", True), td("理科の2科目を確定し、出願書類を整える"),
            td("出願期間と試験日を、自分で言える")]],
          "対策の4段階（黒田塾）")
    + '<p>過去問を始める時期の考え方は「<a href="/study-guides/kakomon-start-timing/">'
    "過去問はいつから解き始めるか</a>」、大学受験全体の計画は"
    '<a href="/study-guides/university-study-plan/">大学受験の勉強計画</a>に'
    "まとめました。医学部の科目分担は"
    '<a href="/specialty/igakubu-buntan/">医学部受験の分担型対策</a>で確認できます。</p></section>'
)

PRICING_NOTE = (
    '<section id="pricing-note"><h2>料金について</h2>'
    "<p>専門対策の料金は、通常の継続受講と共通の5プラン（月額・税込・月4セット）です。"
    "面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・"
    "週2回79,990円・週3回104,990円で、志望校や地域によって料金が変わることはありません。"
    "答案添削のみは1通3,000円、スポット相談は60分12,000円です。</p>"
    '<p><a href="/pricing/">料金とプランの詳細を見る</a></p></section>'
)

FAQ = [
    ("慶應義塾大学医学部の一般選抜は、何点満点ですか？",
     "第1次試験が理科200点・数学150点・外国語150点の500点です。"
     "理科は物理・化学・生物から2科目を選び、各100点です。"
     "第1次の合否はこの500点の総合点で決まり、最終合否は第1次試験と第2次試験の"
     "成績を総合して判定されます。大学入学共通テストは使いません。"),
    ("第2次試験は、いつ・どこで行われますか？",
     "2027年3月1日（月）に日吉キャンパスで行われます。第1次試験の会場は三田キャンパスで、"
     "会場が異なります。第2次試験は第1次試験の合格者だけが受験でき、"
     "9時から60分の小論文、そのあとに調書記入と面接があります。"
     "第1次の合格発表は2月19日10時、最終合格発表は3月5日10時です。"),
    ("理科の2科目は、あとから変更できますか？",
     "できません。理科は物理・化学・生物から2科目を出願時に選択し、"
     "入学検定料の支払い後は変更が認められません。第1次試験の試験場も、"
     "選んだ理科の組み合わせごとに受験番号で指定されます。"),
    ("栃木県地域枠とは、どんな制度ですか？",
     "医学部66名のうち1名を、栃木県地域枠として募集します。一般枠との併願はできず、"
     "第1次試験は一般枠と同一、第2次試験では小論文・面接に加えて独自の面接が行われます。"
     "栃木県内の高校の卒業（見込み）か、出願時の住民票が栃木県内であることが必要で、"
     "合格すると6年間で2,200万円の修学資金が貸与され、指定の公的医療機関等で"
     "貸与期間の1.5倍の期間（通常9年）勤務すると返還が免除されます。"),
    ("医学部に、総合型選抜や指定校推薦はありますか？",
     "日本語で出願できる総合型選抜と、指定校による推薦入試はありません。"
     "一般選抜以外の入口は、帰国生対象入学試験と外国人留学生対象入学試験です。"
     "帰国生入試は2027年4月入学のみで、日本国籍・永住者・特別永住者のいずれかが必要です。"
     "IB入試は法学部だけの実施で、医学部にはありません。"),
    ("試験会場と検定料を教えてください。",
     "第1次試験は三田キャンパス（東京都港区三田）、第2次試験は日吉キャンパス"
     "（神奈川県横浜市港北区）です。入学検定料は医学部が60,000円で、"
     "他学部の35,000円とは異なります。ほかに1回の出願登録につきサービス利用料1,100円が"
     "かかります。出願登録は2026年12月24日10時〜2027年1月18日17時です。"),
]

AUTHOR = ('<section id="author-profile"><h2>このページの著者</h2>'
          "<p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、"
          "大学受験の個別指導と答案添削を続けています。慶應の医学部は、第1次の500点と、"
          "日吉で行う第2次の小論文・面接が分かれており、2月と3月で準備の内容が変わります。"
          "配点と日程を並べたうえで、理科の選択と第2次までの期間から逆算する計画を取っています。"
          '詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>')

EDITOR = ('<p class="editor-note"><a href="/about/#editorial-policy">'
          "教材の編集方針・誤りの連絡窓口</a></p>")

MAIN = (
    '<main class="detail" id="main-content">'
    '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
    '<li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li>'
    '<li aria-current="page">慶應義塾大学医学部専門対策</li></ol></nav>'
    f"<h1>{H1}</h1>"
    + BYLINE
    + INTRO
    + '<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong>'
    "<p>慶應義塾大学医学部の志望と現在の答案、理科2科目の状況を整理し、"
    "対策として次に優先することを決めます。"
    "面談実施後、希望者に90日学習ロードマップ設計キットを進呈します。</p>"
    '<a class="btn btn-dark" href="/contact/?topic=specialty-keio-igaku-strategy'
    '&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>'
    '<p class="note">2027年度入学者選抜（2026年度実施）向けの整理です。'
    "募集人員・配点・日程・方式・学費は年度によって変わります。"
    "出願の前に、必ず慶應義塾大学の一般選抜要項と学校の進路指導で確認してください。</p>"
    + toc([("issues", "課題"), ("exam2027", "募集人員と配点"),
           ("subject", "4科目の配分"), ("apply", "出願・会場"),
           ("campus", "キャンパスと学費"), ("tochigi", "栃木県地域枠"),
           ("other", "総合型・推薦・帰国生"), ("method", "黒田塾の対策"),
           ("flow", "対策の進め方"), ("pricing-note", "料金"),
           ("faq", "よくある質問")])
    + ISSUES
    + EXAM
    + SUBJECT
    + APPLY
    + CAMPUS
    + TOCHIGI
    + OTHER
    + METHOD
    + FLOW
    + PRICING_NOTE
    + '<section id="faq"><h2>慶應義塾大学医学部の対策についてよくある質問</h2>'
    + R.details(FAQ)
    + "</section>"
    + '<section id="sources"><h2>出典</h2><ul>'
    + f'<li><a href="{YOUKOU}" rel="noopener" target="_blank">'
      "慶應義塾大学「2027年度 一般選抜要項」</a></li>"
    + f'<li><a href="{IPPAN}" rel="noopener" target="_blank">'
      "慶應義塾大学「一般選抜｜入試制度一覧」</a></li>"
    + f'<li><a href="{SEIDO}" rel="noopener" target="_blank">'
      "慶應義塾大学「入試制度一覧」</a></li>"
    + f'<li><a href="{KIKOKU}" rel="noopener" target="_blank">'
      "慶應義塾大学「2026/2027年度 帰国生対象入学試験 募集要項」</a></li>"
    + f'<li><a href="{RYUGAKU}" rel="noopener" target="_blank">'
      "慶應義塾大学「2027年度 医学部外国人留学生対象入学試験 募集要項」</a></li>"
    + f'<li><a href="{MANABI}" rel="noopener" target="_blank">'
      "慶應義塾大学 医学部「医学部の学びの流れ」</a></li>"
    + f'<li><a href="{SHINANO}" rel="noopener" target="_blank">'
      "慶應義塾大学「信濃町キャンパス」</a></li>"
    + "</ul><p>本ページは、上の一次情報に書かれた募集人員・配点・日程・出題範囲・"
    "学費・推薦と他方式の記載だけを転記しています。合格最低点・得点率・倍率は"
    "掲載していません。年度や方式で変わるため、出願の前に一般選抜要項で"
    "確認してください。</p></section>"
    + '<nav aria-label="関連ページ" class="jump-links">'
      '<a href="/specialty/keio/">慶應義塾大学の専門対策</a>'
      '<a href="/specialty/keio-yakugaku/">慶應義塾大学薬学部の専門対策</a>'
      '<a href="/specialty/keio-kango/">慶應義塾大学看護医療学部の専門対策</a>'
      '<a href="/specialty/igakubu-buntan/">医学部受験の分担型対策</a>'
      '<a href="/specialty/kyotsu-test/">共通テスト専門対策</a>'
      "</nav>"
    + AUTHOR
    + EDITOR
    + "</main>"
)


def build_graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            new.append(speakable_webpage(
                node(base, "WebPage"), path=IGAKU, title=TITLE, desc=DESC,
                published=TODAY,
                extra={"about": {"@id": SITE + IGAKU + "#service"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + IGAKU + "#faq"}))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), IGAKU, FAQ))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), IGAKU, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("慶應義塾大学医学部専門対策", SITE + IGAKU),
            ]))
        elif t == "Service":
            s = node(base, "Service")
            s.update({
                "@id": SITE + IGAKU + "#service",
                "name": TITLE,
                "url": SITE + IGAKU,
                "description": DESC,
                "dateModified": TODAY,
                "serviceType": "慶應義塾大学医学部の大学受験対策",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + IGAKU,
                    "serviceLocation": {"@type": "VirtualLocation",
                                        "url": SITE + IGAKU},
                },
            })
            new.append(s)
        else:
            new.append(n)
    return new


# --------------------------------------------------------------------------- #
# 導線
# --------------------------------------------------------------------------- #
def add_specialty_card(raw: str) -> str:
    if 'href="/specialty/keio-igaku/"' in raw and \
            '<article class="r9-card"><h3><a href="/specialty/keio-igaku/">' in raw:
        return raw
    anchor = ('<article class="r9-card"><h3><a href="/specialty/keio-yakugaku/">'
              "慶應薬学部専門対策</a></h3>")
    if anchor not in raw:
        raise SystemExit("specialty card anchor not found")
    card = ('<article class="r9-card"><h3><a href="/specialty/keio-igaku/">'
            "慶應医学部専門対策</a></h3><p>医学科66名（うち栃木県地域枠1名）と、"
            "第1次500点（理科200・数学150・英語150）、3月1日の第2次小論文60分と面接。"
            "会場・学費・帰国生枠までを整理します。</p></article>")
    return raw.replace(anchor, card + anchor, 1)


def add_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for n in data.get("@graph", []):
        if n.get("@type") == "ItemList" and str(n.get("@id", "")).endswith("#itemlist"):
            items = n["itemListElement"]
            have = {it.get("url") for it in items}
            url = SITE + IGAKU
            if url in have:
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": url, "name": "慶應義塾大学医学部の専門対策"})
            for i, it in enumerate(items, 1):
                it["position"] = i
            n["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_keio_faculty_link(raw: str) -> str:
    """慶應ハブの学部別ページ一覧に医学部を足す（冪等）。"""
    if '<a href="/specialty/keio-igaku/">' not in raw:
        anchor = '<p>学部別ページ：<a href="/specialty/keio-keizai/">'
        if anchor not in raw:
            raise SystemExit("keio faculty list paragraph not found")
        raw = raw.replace(
            anchor,
            '<p>学部別ページ：<a href="/specialty/keio-igaku/">慶應義塾大学医学部の専門対策。'
            "第1次500点と第2次の小論文・面接を、日程から逆算する専門対策です。</a>・"
            '<a href="/specialty/keio-keizai/">',
            1)
    tail = ('・<a href="/specialty/keio-yakugaku/">薬学部</a>のページにまとめています。')
    if '<a href="/specialty/keio-igaku/">医学部</a>' not in raw and tail in raw:
        raw = raw.replace(
            tail,
            '・<a href="/specialty/keio-igaku/">医学部</a>' + tail,
            1)
    return raw


def fix_keio_suisen(raw: str) -> str:
    """医学部の入試制度の説明を正す（IB入試は法学部のみ・医学部ページへの導線）。"""
    old_sent = ("医学部は一般選抜のほかに、帰国生入試・国際バカロレア（IB）入試・"
                "外国人留学生入試の枠があります。")
    new_sent = ("医学部は一般選抜のほかに、帰国生対象入学試験と外国人留学生対象入学試験の"
                "枠があります（国際バカロレア（IB）入試は法学部のみの実施です）。"
                "医学部の募集人員・配点・日程は"
                '<a href="/specialty/keio-igaku/">慶應義塾大学医学部専門対策</a>'
                "にまとめました。")
    if old_sent in raw:
        raw = raw.replace(old_sent, new_sent, 1)
    return raw


def fix_keio_table(raw: str) -> str:
    """ハブの学部別表の医学部の行を正す。"""
    old = ("<td>一般選抜と、帰国生・IB・外国人留学生の枠。</td>")
    new = ("<td>一般選抜と、帰国生・外国人留学生の枠（IB入試は法学部のみ）。</td>")
    if old in raw:
        return raw.replace(old, new, 1)
    return raw


def add_sitemap(raw: str) -> str:
    if 'href="/specialty/keio-igaku/"' in raw:
        return raw
    anchor = ('<li><a href="/specialty/keio-yakugaku/">'
              "慶應義塾大学薬学部の専門対策</a></li>")
    if anchor not in raw:
        raise SystemExit("site-map keio yakugaku anchor not found")
    return raw.replace(
        anchor,
        anchor + '<li><a href="/specialty/keio-igaku/">'
                 "慶應義塾大学医学部の専門対策</a></li>",
        1)


def add_igakubu_link(raw: str) -> str:
    """医学部受験の分担型対策ページから、慶應医学部へ導線を置く（冪等）。"""
    if 'href="/specialty/keio-igaku/"' in raw:
        return raw
    anchor = ('<a href="/specialty/tokyo/">東京都の大学受験対策</a></nav>')
    if anchor in raw:
        raw = raw.replace(
            anchor,
            '<a href="/specialty/tokyo/">東京都の大学受験対策</a>'
            '<a href="/specialty/keio-igaku/">慶應義塾大学医学部の専門対策</a></nav>',
            1)
    para = "<p>私立大学の医学部にも、学校推薦型選抜や同窓会・卒業生の推薦による入試があります。"
    if para in raw:
        tail = "同じ「推薦」として並べず、義務と費用の両方で比較してください。</p>"
        sent = ("慶應義塾大学医学部のように、日本語の総合型選抜も指定校推薦も行わず、"
                "一般選抜と帰国生・外国人留学生の枠だけで募集する大学もあります。"
                "募集人員・配点・日程は"
                '<a href="/specialty/keio-igaku/">慶應義塾大学医学部専門対策</a>'
                "にまとめました。")
        if tail in raw:
            raw = raw.replace(tail, tail[:-4] + sent + "</p>", 1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 120, len(DESC)
    assert len(FAQ) == 6

    html = page(
        SPECIALTY_TEMPLATE,
        title=TITLE, desc=DESC, path=IGAKU,
        og_type="website", og_image=SITE + "/og/university-exam.png",
        build_graph=build_graph,
        main_html=MAIN, slug="specialty-keio-igaku", published=TODAY,
        cta_old="specialty-meiji", cta_new="specialty-keio-igaku",
    )

    path = PUBLIC / IGAKU.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    html = R27.apply_page(path, html, IGAKU)
    html = R28.apply_page(path, html, IGAKU)
    if args.check:
        print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        path.write_text(html, encoding="utf-8")
        print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")

    edits = [
        ("specialty/index.html", add_specialty_card),
        ("specialty/index.html", add_itemlist),
        ("specialty/keio/index.html", add_keio_faculty_link),
        ("specialty/keio/index.html", fix_keio_suisen),
        ("specialty/keio/index.html", fix_keio_table),
        ("specialty/igakubu-buntan/index.html", add_igakubu_link),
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
