#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r61（2026-11-29）第37弾: 慶應義塾大学 看護医療学部の専門対策ページを新設する。

    python3 tools/r61_keio_kango_r37.py            # 生成・導線の反映
    python3 tools/r61_keio_kango_r37.py --check    # 書き込まず、前提だけ確認

作るページ:

* /specialty/keio-kango/  慶應義塾大学 看護医療学部 看護学科
  （募集人員70名、第1次試験の英語300点・選択1科目200点・小論文の扱い、
   三田キャンパスでの第2次試験、1・2年次SFCと3・4年次の信濃町、
   AO入試A方式・B方式の出願資格と日程）

第36弾の申し送り（慶應の看護医療の単独ページ）への対応。

一次情報:
* 慶應義塾大学「2027年度 一般選抜要項」
  https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf
  （看護医療学部 p.13、入学試験日程 p.2、試験会場 p.32、入学手続 p.36）
* 慶應義塾大学「一般選抜｜入試制度一覧」
  https://www.keio.ac.jp/ja/admissions/faculty/examinations/general-admissions/
* 慶應義塾大学「看護医療学部 AO入試」
  https://www.keio.ac.jp/ja/admissions/faculty/examinations/ao-nmc/
* 慶應義塾大学 看護医療学部「キャンパス」「4年間の学び」「よくある質問」
  https://www.keio.ac.jp/ja/nmc/campus/
  https://www.keio.ac.jp/ja/nmc/about/academic/
  https://www.keio.ac.jp/ja/nmc/faq/

書かないこと: 合格最低点・得点率・倍率・合格保証、他塾の評価。
要項にない数値は書かない。何度実行しても同じ結果になる。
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

KANGO = "/specialty/keio-kango/"

KEIO_YOUKOU = "https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf"
KEIO_IPPAN = ("https://www.keio.ac.jp/ja/admissions/faculty/"
              "examinations/general-admissions/")
KEIO_AO = "https://www.keio.ac.jp/ja/admissions/faculty/examinations/ao-nmc/"
KEIO_CAMPUS = "https://www.keio.ac.jp/ja/nmc/campus/"
KEIO_ACADEMIC = "https://www.keio.ac.jp/ja/nmc/about/academic/"
KEIO_FAQ = "https://www.keio.ac.jp/ja/nmc/faq/"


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


BYLINE = ('<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜'
          "東京大学教育学部卒</p>")


def cta(target: str) -> str:
    return ('<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong>'
            f"<p>志望する{target}と現在の答案、科目ごとの課題を整理し、"
            "対策として次に優先することを決めます。"
            "面談実施後、希望者に90日学習ロードマップ設計キットを進呈します。</p>"
            '<a class="btn btn-dark" href="/contact/?topic=specialty-keio-kango-strategy'
            '&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>')


AUTHOR = ('<section id="author-profile"><h2>このページの著者</h2>'
          "<p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、"
          "大学受験の個別指導と答案添削を続けています。看護医療学部は、英語300点と"
          "選択1科目200点で第1次試験の合否が決まり、小論文と面接が第2次試験に回る"
          "独特の組み立てです。配点の大きい英語から計画を置き、小論文は"
          "試験日に書いて終わりにせず、同じ形式で練習を重ねる進め方を取っています。"
          '詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>')

PRICING_NOTE = (
    '<section id="pricing-note"><h2>料金について</h2>'
    "<p>専門対策の料金は、通常の継続受講と共通の5プラン（月額・税込・月4セット）です。"
    "面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・"
    "週2回79,990円・週3回104,990円で、志望校や地域によって料金が変わることはありません。"
    "答案添削のみは1通3,000円、スポット相談は60分12,000円です。</p>"
    '<p><a href="/pricing/">料金とプランの詳細を見る</a></p></section>'
)

FLOW = (
    '<section id="flow"><h2>対策の進め方</h2>'
    + tbl(["段階", "主な目的", "終了条件の例"], [16, 44, 40],
          [[td("診断", True), td("英語・選択科目・小論文の現在地を、配点に置き換えて確認"),
            td("科目ごとに、あと何点をどこから取るかを説明できる")],
           [td("土台", True), td("英語の読解と語彙、選択科目の基礎を固める"),
            td("時間をかければ、根拠を持って解ける")],
           [td("形式へ", True), td("過去問で時間配分と小論文の書き方を固める"),
            td("失点の原因を分類し、次の練習を自分で決められる")],
           [td("面接・書類", True), td("第2次試験の面接、AO入試の書類を準備する"),
            td("書いた内容を、口頭で説明できる")]],
          "対策の4段階（黒田塾）")
    + '<p>過去問を始める時期の考え方は「<a href="/study-guides/kakomon-start-timing/">'
    "過去問はいつから解き始めるか</a>」、大学受験全体の計画は"
    '<a href="/study-guides/university-study-plan/">大学受験の勉強計画</a>に'
    "まとめました。</p></section>"
)

SUISEN_GUIDES = (
    "<p>総合型・推薦の準備は、"
    '<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>・'
    '<a href="/study-guides/mensetsu-taisaku/">面接の準備</a>・'
    '<a href="/study-guides/suisen-itsukara/">対策はいつから</a>で確認できます。</p>'
)


def sources(*items: tuple[str, str]) -> str:
    lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>'
                  for u, t in items)
    return ('<section id="sources"><h2>出典</h2><ul>' + lis + "</ul>"
            "<p>本ページは、上の一次情報に書かれた募集人員・配点・日程・出願資格・"
            "キャンパスの記載だけを転記しています。合格最低点・得点率・倍率は"
            "掲載していません。</p></section>")


def related(*links: tuple[str, str]) -> str:
    lis = "".join(f'<a href="{u}">{t}</a>' for u, t in links)
    return f'<nav aria-label="関連ページ" class="jump-links">{lis}</nav>'


EDITOR = ('<p class="editor-note"><a href="/about/#editorial-policy">'
          "教材の編集方針・誤りの連絡窓口</a></p>")

TITLE = "慶應義塾大学看護医療学部の専門対策｜英語300点と小論文"
DESC = (
    "慶應義塾大学看護医療学部は、英語300点と数学・化学・生物から1科目200点の500点で"
    "第1次試験を判定し、小論文は第2次試験で評価します。2027年度の募集人員70名、"
    "時間割、日程、AO入試A方式・B方式の要件を整理します。"
)
H1 = ("慶應義塾大学看護医療学部の専門対策。<br/>"
      "英語300点と1科目200点の500点を、小論文と面接へつなぐ。")

INTRO = (
    "<p>慶應義塾大学看護医療学部の看護学科は、2027年度の一般選抜で70名を募集します。"
    "第1次試験は英語300点（90分）、数学・化学・生物から1科目200点（80分）、"
    "小論文（70分）の3科目で、配点があるのは英語と選択科目の合計500点です。"
    "小論文は第1次試験の選考には使われず、第2次試験の選考で評価されます。"
    "ただし小論文を受験しなかった場合は第1次試験が不合格になるため、"
    "3科目すべてを受ける必要があります。大学入学共通テストは使いません。</p>"
    "<p>第2次試験は、第1次試験の合格者だけが受けます。2月20日に三田キャンパスで、"
    "調書記入25分と面接が行われ、受験番号によって午前の部・午後の部のどちらかに"
    "指定されます。1・2年次は湘南藤沢キャンパス（SFC）、3年次は主として信濃町キャンパス、"
    "4年次はSFCと信濃町キャンパスの両方で学ぶため、合格後の4年間の移動も"
    "出願前に見ておくと計画が立ちます。東京大学教育学部を卒業した黒田清友が、"
    "英語・数学・小論文・面接を担当します。</p>"
)

TOC = toc([
    ("issues", "課題"),
    ("exam2027", "募集人員・配点・時間割"),
    ("schedule", "日程と出願"),
    ("campus", "4年間のキャンパス"),
    ("essay", "小論文の扱いと対策"),
    ("ao", "AO入試 A方式・B方式"),
    ("method", "黒田塾の対策"),
    ("flow", "対策の進め方"),
    ("pricing-note", "料金"),
    ("faq", "よくある質問"),
])

ISSUES = (
    '<section id="issues"><h2>慶應看護医療学部を目指す受験生の課題</h2>'
    "<h3>1. 英語300点が、第1次試験の6割を占める</h3>"
    "<p>第1次試験の配点は英語300点と選択1科目200点の500点で、英語が6割です。"
    "英語は選択科目より100点大きく、選択科目で取り返すには同じだけの差を作る必要があります。"
    "出題範囲は英語コミュニケーションⅠ〜Ⅲと論理・表現Ⅰ〜Ⅲです。</p>"
    "<h3>2. 選択科目は出願時に決まり、変更できない</h3>"
    "<p>数学・化学・生物のうち1科目を、出願時に選びます。検定料の支払い後に"
    "変更は認められません。数学は数学Ⅰ・Ⅱ・A・B・Cで、数学Ⅲは範囲に入りません。"
    "数学Aは「図形の性質」「場合の数と確率」、数学Bは「数列」「統計的な推測」、"
    "数学Cは「ベクトル」「平面上の曲線と複素数平面」が出題範囲です。"
    "化学は化学基礎・化学、生物は生物基礎・生物が範囲です。</p>"
    "<h3>3. 小論文は第1次試験では使われないが、欠席すると不合格</h3>"
    "<p>小論文は第1次試験の日の最後（14:50〜16:00・70分）に行われますが、"
    "第1次試験の合否判定には使われません。一方で、小論文を受験しなかった場合は"
    "第1次試験が不合格になると要項に明記されています。第2次試験では"
    "小論文と面接を合わせて評価するため、練習を後回しにすると"
    "第1次試験を通過した後に書く力が足りない状態になります。</p>"
    "<h3>4. 第1次合格の発表から、第2次試験まで3日</h3>"
    "<p>第1次試験は2月11日、合格発表は2月17日の10時、第2次試験は2月20日です。"
    "合格発表から3日で面接に臨むことになるため、面接の準備は"
    "第1次試験の前から始めておく必要があります。受験番号で午前・午後が"
    "指定され、変更はできません。</p></section>"
)

EXAM_T = tbl(
    ["時限", "科目", "時間", "配点", "出題範囲"],
    [10, 22, 20, 16, 32],
    [
        [td("第1時限", True), td("外国語（英語）", True), td("10:00〜11:30<br/>（90分）"),
         td("300点", True),
         td("英語コミュニケーションⅠ・Ⅱ・Ⅲ、論理・表現Ⅰ・Ⅱ・Ⅲ")],
        [td("第2時限", True), td("数学・化学・生物から1科目", True),
         td("12:45〜14:05<br/>（80分）"), td("200点", True),
         td("数学Ⅰ・Ⅱ・A・B・C（数学Ⅲを除く）／化学基礎・化学／生物基礎・生物")],
        [td("第3時限", True), td("小論文", True), td("14:50〜16:00<br/>（70分）"),
         td("第1次では<br/>判定に使わない", True),
         td("知識、理解力、分析力、構想力、表現力を問う。第2次試験の選考で評価する")],
    ],
    "2027年度 慶應義塾大学 看護医療学部 第1次試験の科目・配点（一般選抜要項）",
)

EXAM = (
    '<section id="exam2027"><h2>募集人員・配点・時間割</h2>'
    "<p>ここからは、慶應義塾大学が公表した「2027年度 一般選抜要項」の"
    "看護医療学部の記載だけを使います。募集人員は看護学科70名で、"
    "学部内に他の学科はありません。</p>"
    + EXAM_T
    + "<h3>合否判定は2段階で、第1次は小論文以外の500点</h3>"
    "<p>第1次試験は、小論文以外の英語300点と選択科目200点の合計500点で判定します。"
    "最終的な合否は、第1次試験と第2次試験の成績を総合して決まります。"
    "第1次試験の合格発表に補欠はありません。第2次試験の結果は、"
    "2月25日の10時に発表されます。</p>"
    "<h3>外国語と小論文は、選択科目にかかわらず共通問題</h3>"
    "<p>数学・化学・生物のどれを選んでも、外国語と小論文は同じ問題です。"
    "選択科目だけが変わります。英語の試験時間は90分で、"
    "選択科目は80分、小論文は70分です。昼休みを挟んで3科目を続けて受ける"
    "時間割になるため、過去問もこの順番と時刻で通してください。</p>"
    "</section>"
)

DATE_T = tbl(
    ["項目", "2027年度の日程"],
    [24, 76],
    [
        [td("出願登録", True), td("2026年12月24日（木）10:00〜2027年1月18日（月）17:00。")],
        [td("出願書類の郵送", True), td("2027年1月4日（月）から1月18日（月）まで（締切日消印有効、"
                                        "速達・簡易書留）。")],
        [td("入学検定料", True), td("35,000円。文学部・経済学部・法学部・商学部・理工学部・"
                                    "総合政策学部・環境情報学部・看護医療学部・薬学部は1学部につき同額です。")],
        [td("第1次試験", True), td("2月11日（木・祝）。")],
        [td("第1次合格発表", True), td("2月17日（水）10:00。マイページの通知欄に掲載されます。")],
        [td("第2次試験", True), td("2月20日（土）。三田キャンパスで、調書記入25分と面接。"
                                   "午前の部・午後の部の指定は変更できません。")],
        [td("最終合格発表", True), td("2月25日（木）10:00。")],
        [td("入学金等の支払期限", True), td("3月4日（木）。")],
        [td("入学手続の締切", True), td("3月12日（金）。")],
    ],
    "2027年度 慶應義塾大学 看護医療学部 一般選抜の日程（一般選抜要項）",
)

SCHEDULE = (
    '<section id="schedule"><h2>日程と出願</h2>'
    "<p>出願はインターネットの登録と、書類の郵送の両方が必要です。"
    "登録は2026年12月24日から始まり、2027年1月18日の17時で締め切られます。"
    "書類の郵送は1月4日から受け付けられ、1月18日の消印有効です。</p>"
    + DATE_T
    + "<h3>第1次試験の会場は受験票で確認し、第2次試験は三田</h3>"
    "<p>第1次試験の会場は、学部・選択科目・受験番号によって指定されます。"
    "要項は会場を電話やメールで案内しないため、受験票で確認してください。"
    "第2次試験は三田キャンパスです。第1次試験の会場と第2次試験の会場は"
    "異なる場合があるため、移動の時間を含めて当日の予定を組みます。</p>"
    "<h3>合格発表はマイページで確認する</h3>"
    "<p>合格発表はキャンパス内の掲示や郵送では行われません。"
    "マイページ上で確認する形で、第1次試験の合格者には発表日の10時以降、"
    "遅くとも11時までに通知欄への掲載が始まると要項に書かれています。"
    "第2次試験の指定（午前の部・午後の部）も、この通知で確認します。</p>"
    "</section>"
)

CAMPUS_T = tbl(
    ["学年", "主なキャンパス", "学びの内容"],
    [10, 22, 68],
    [
        [td("1年", True), td("湘南藤沢（SFC）"),
         td("表現力・コミュニケーション能力・情報リテラシーを修得する。医学部・看護医療学部・"
            "薬学部の三学部初期合同教育に参加する。")],
        [td("2年", True), td("湘南藤沢（SFC）"),
         td("看護学の基礎として、対象である人間の理解と看護ケアに必要な知識・技術を身につける。"
            "三学部中期合同教育に参加する。")],
        [td("3年", True), td("信濃町"),
         td("専門知識と援助技術を身につけ、演習と臨地実習を行う。"
            "慶應義塾大学病院を中心とした実習の中心になる。")],
        [td("4年", True), td("SFC・信濃町"),
         td("選択したコースで専門性を深める。保健師・助産師コースの履修者は専門領域の学びを"
            "発展させる。三学部合同教育でチーム医療を実践する。")],
    ],
    "慶應義塾大学 看護医療学部の4年間の学び（学部のキャンパス・カリキュラムの案内）",
)

CAMPUS = (
    '<section id="campus"><h2>4年間のキャンパス</h2>'
    "<p>看護医療学部は、湘南藤沢キャンパス（SFC）と信濃町キャンパスの2つを行き来しながら"
    "学びます。1・2年次は主としてSFC、3年次は主として信濃町、4年次は両方です。"
    "出願の前に、この移動を含めて4年間の生活を想像しておくと、"
    "住まいやアルバイトの計画も立てやすくなります。</p>"
    + CAMPUS_T
    + "<h3>医学部・薬学部との三学部合同教育</h3>"
    "<p>慶應義塾大学は医学部・看護医療学部・薬学部の3つの医療系学部で、"
    "チーム医療を見据えた合同教育を行っています。1年次の初期合同教育、"
    "2年次の中期合同教育、4年次の合同教育と段階が進みます。"
    "看護師資格に加えて、保健師・助産師の資格取得をめざすコースも用意されています"
    "（人数制限があり、助産師コースは女子に限られます）。</p>"
    "<h3>5年一貫プログラム</h3>"
    "<p>看護学への関心と研究意欲をもつ学生向けに、4年次から大学院科目を先取りし、"
    "最短5年で学士と修士の2つの学位を取得できる5年一貫プログラムがあります。"
    "学部卒業後に大学院健康マネジメント研究科へ進む道とは別の制度です。</p>"
    "</section>"
)

ESSAY = (
    '<section id="essay"><h2>小論文の扱いと対策</h2>'
    "<h3>第1次試験の合否には使わず、第2次試験で評価する</h3>"
    "<p>要項には、小論文は第1次試験の選考では使用せず、第2次試験の選考に使用すると"
    "書かれています。第1次試験の合否は英語と選択科目の500点で決まり、"
    "小論文の出来は第1次試験の結果に影響しません。ただし、小論文を受験しなかった場合は"
    "第1次試験が不合格になります。</p>"
    "<h3>問われるのは、知識・理解力・分析力・構想力・表現力</h3>"
    "<p>小論文の内容は、要項で「知識、理解力、分析力、構想力、表現力を問う」と"
    "説明されています。70分という時間で、資料や問いを読み取り、"
    "自分の考えを構成して書く力が試されます。配点は公表されていません。</p>"
    "<h3>黒田塾では、第1次試験の前から小論文を書く</h3>"
    "<p>第1次試験の合否に関係しないからと後回しにすると、"
    "第2次試験の3日前に初めて書くことになります。黒田塾では、"
    "第1次試験の対策と同じ時期から、資料の要約、論点の整理、構成、表記の確認を"
    "70分で回す練習を置きます。書いた答案は1通3,000円から添削し、"
    "次に直す一点を決めて書き直します。書き方の型は"
    '<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>とも重なるため、'
    "AO入試の書類と合わせて練習できます。</p>"
    "<h3>第2次試験は、調書記入25分と面接</h3>"
    "<p>第2次試験では、面接の前に25分の調書記入があります。"
    "面接は受験番号順に行われ、午前の部は12時30分、午後の部は17時が"
    "終了予定時刻とされています。面接で聞かれる内容は公表されていませんが、"
    "看護を志望する理由と、入学後に学びたいことを自分の言葉で説明できる状態に"
    "しておく必要があります。</p>"
    + SUISEN_GUIDES
    + "</section>"
)

AO_T = tbl(
    ["項目", "A方式", "B方式"],
    [20, 40, 40],
    [
        [td("募集人員", True), td("若干名（A方式・B方式の合計）", ), td("若干名（A方式・B方式の合計）")],
        [td("評定の条件", True), td("数値の基準なし。活動の成果で出願する"),
         td("全体の学習成績の状況4.5以上")],
        [td("出願資格の中心", True),
         td("看護・医療・保健・福祉に関連した活動、社会活動、資格・技能、学術・文化・芸術・"
            "スポーツの成果、学業、指導的な役割、自由研究・自主学習のいずれかに"
            "該当すると自己評価できること"),
         td("学業成績が優秀で、学部の学習・研究環境を活用して志望理由や学習計画の目標を"
            "実現する意欲と能力があること")],
        [td("主な提出書類", True), td("志望理由書、活動報告書"), td("志望理由書、学習計画書")],
        [td("面接", True), td("第2次選考（10月24日・湘南藤沢キャンパス）"),
         td("第2次選考（10月24日・湘南藤沢キャンパス）")],
    ],
    "2027年度 慶應義塾大学 看護医療学部 AO入試のA方式・B方式（AO入試募集要項・入試制度一覧）",
)

AO = (
    '<section id="ao"><h2>AO入試 A方式・B方式</h2>'
    "<p>看護医療学部のAO入試は、高等学校長の推薦を必要としない自由応募の入試です。"
    "第1次選考は書類、第2次選考は面接で、募集人員はA方式・B方式を合わせて若干名です。"
    "2つの方式は出願資格と提出書類が違い、併願はできません。出願後に方式を"
    "変更することもできません。</p>"
    + AO_T
    + "<h3>志望理由書と、活動報告書または学習計画書</h3>"
    "<p>A方式は活動報告書、B方式は学習計画書を、志望理由書とあわせて提出します。"
    "どちらの方式も、志願者評価書2通（親・兄弟姉妹以外の2名に作成を依頼）と"
    "入学志願者調書が必要です。書類は特別な理由がない限り志願者本人が自筆で書く"
    "決まりで、原本に加えて同一サイズのコピー2部を提出します。</p>"
    "<h3>評定4.5が届かない場合は、A方式の条件を確かめる</h3>"
    "<p>B方式は全体の学習成績の状況4.5以上が出願資格です。A方式には同じ数値基準が"
    "ありませんが、活動の成果を要項の項目に照らして説明できる必要があります。"
    "評定が4.5に届かないから自動的にA方式で出願できるわけではないため、"
    "自分の活動がどの項目に当たるかを、要項の言葉で確かめてください。</p>"
    "<h3>日程は9月の出願から11月の合格まで</h3>"
    "<p>2027年度入学者向けのAO入試は、出願が2026年9月15日（火）10時〜9月17日（木）"
    "（消印有効）、第1次選考（書類）の合格発表が10月16日（金）、第2次選考（面接）が"
    "10月24日（土）で湘南藤沢キャンパスの看護医療学部校舎、第2次合格発表が11月2日、"
    "入学手続期間が11月30日〜12月4日です。2027年度のAO入試はすでに終了しているため、"
    "次の年度の日程は大学の発表で確認してください。</p></section>"
)

METHOD = (
    '<section id="method"><h2>黒田塾の看護医療学部対策は、英語300点の配分から</h2>'
    + cards([
        ("英語300点を、どこから取るかに分ける",
         "第1次試験の500点のうち300点が英語です。読解・語彙・文法・作文のうち、"
         "いま得点になっている部分と落としている部分を答案から分け、"
         "90分の時間配分まで含めて練習します。"),
        ("選択1科目を、出願前に決める",
         "数学・化学・生物は出願後に変更できません。数学は数学Ⅲを含まず、"
         "数学Bの「統計的な推測」と数学Cの「平面上の曲線と複素数平面」までが範囲です。"
         "化学は化学基礎・化学、生物は生物基礎・生物までが範囲になるため、履修状況と得意不得意から1科目を決めます。"),
        ("小論文を70分で書き切る練習",
         "第1次試験の日に行われ、第2次試験で評価されます。資料の読み取りから"
         "構成、表記の確認までを70分で回し、答案を1通3,000円から添削します。"),
        ("第2次試験の面接と調書",
         "第2次試験は調書記入25分と面接です。志望理由、入学後に学びたいこと、"
         "看護師・保健師・助産師の資格をどう考えているかを、自分の言葉で話せるようにします。"),
        ("AO入試の書類",
         "志望理由書、活動報告書（A方式）または学習計画書（B方式）、志願者評価書2通の"
         "準備を担当します。書いた内容と面接で話す内容がずれないように整えます。"),
        ("4年間のキャンパス移動を含めた計画",
         "1・2年次はSFC、3年次は信濃町、4年次は両方です。実習が始まる学年と"
         "受験科目の関係を見て、在学中の学びと再受験の両方に使える計画を立てます。"),
    ])
    + "</section>"
)

FAQ = [
    ("慶應義塾大学看護医療学部の2027年度の配点を教えてください。",
     "第1次試験は英語300点（90分）、数学・化学・生物から1科目200点（80分）、"
     "小論文（70分）です。配点があるのは英語と選択科目の合計500点で、"
     "小論文は第1次試験の選考には使わず、第2次試験の選考で評価します。"
     "募集人員は看護学科70名、大学入学共通テストは使いません。"),
    ("看護医療学部の小論文は、第1次試験で使われないのですか？",
     "第1次試験の合否判定には使われません。合否は英語300点と選択科目200点の"
     "500点で決まります。ただし小論文を受験しなかった場合は第1次試験が不合格に"
     "なります。第2次試験では小論文と面接を合わせて評価するため、"
     "書く練習を後回しにはできません。"),
    ("数学・化学・生物は、どれを選べばよいですか？",
     "出願時に1科目を選び、検定料の支払い後は変更できません。数学は数学Ⅰ・Ⅱ・A・B・Cで、"
     "数学Ⅲは範囲外です。数学Aは「図形の性質」「場合の数と確率」、数学Bは「数列」"
     "「統計的な推測」、数学Cは「ベクトル」「平面上の曲線と複素数平面」が出題範囲です。"
     "化学と生物は基礎・発展の両方が範囲になります。履修状況と、入学後の学びで"
     "必要になる科目から決めてください。"),
    ("第2次試験は、どこで何を行いますか？",
     "第1次試験の合格者を対象に、2月20日（土）に三田キャンパスで行います。"
     "調書記入25分と面接で、受験番号によって午前の部・午後の部のどちらかに指定されます。"
     "指定は変更できません。第2次試験の合格発表は2月25日（木）10時です。"),
    ("看護医療学部のAO入試は、A方式とB方式で何が違いますか？",
     "B方式は全体の学習成績の状況4.5以上が出願資格で、志望理由書と学習計画書を"
     "提出します。A方式は評定の数値基準がなく、看護・医療・保健・福祉の活動や"
     "資格・技能、学業などの成果のいずれかに該当すると自己評価して出願し、"
     "志望理由書と活動報告書を提出します。A方式とB方式の併願はできません。"),
    ("1年生から4年生まで、キャンパスは変わりますか？",
     "変わります。1・2年次は湘南藤沢キャンパス（SFC）、3年次は主として信濃町キャンパス、"
     "4年次はSFCと信濃町キャンパスの両方です。3年次は慶應義塾大学病院を中心とした"
     "実習が中心になります。"),
]

MAIN = (
    '<main class="detail" id="main-content">'
    '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
    '<li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li>'
    '<li aria-current="page">慶應義塾大学看護医療学部専門対策</li></ol></nav>'
    f"<h1>{H1}</h1>"
    + BYLINE
    + INTRO
    + cta("看護医療学部")
    + '<p class="note">2027年度入学者選抜（2026年度実施）向けの整理です。'
    "募集人員・配点・日程・出願資格は年度によって変わります。"
    "出願の前に、必ず慶應義塾大学の募集要項と学校の進路指導で確認してください。</p>"
    + TOC
    + ISSUES
    + EXAM
    + SCHEDULE
    + CAMPUS
    + ESSAY
    + AO
    + METHOD
    + FLOW
    + PRICING_NOTE
    + '<section id="faq"><h2>慶應義塾大学看護医療学部の対策についてよくある質問</h2>'
    + R.details(FAQ)
    + "</section>"
    + sources(
        (KEIO_YOUKOU, "慶應義塾大学「2027年度 一般選抜要項」（看護医療学部・入学試験日程・試験会場）"),
        (KEIO_IPPAN, "慶應義塾大学「一般選抜｜入試制度一覧」"),
        (KEIO_AO, "慶應義塾大学「看護医療学部 アドミッションズ・オフィスによる自由応募入試（AO入試）」"),
        (KEIO_CAMPUS, "慶應義塾大学 看護医療学部「キャンパス」"),
        (KEIO_ACADEMIC, "慶應義塾大学 看護医療学部「4年間の学び」"),
        (KEIO_FAQ, "慶應義塾大学 看護医療学部「よくある質問（FAQ）」"),
    )
    + related(
        ("/specialty/keio/", "慶應義塾大学の専門対策（学部別の一覧）"),
        ("/specialty/keio-shoronbun/", "慶應義塾大学の小論文専門対策"),
        ("/specialty/keio-rikou/", "慶應義塾大学理工学部専門対策"),
        ("/specialty/keio-sfc/", "慶應SFC（総合政策・環境情報）専門対策"),
        ("/specialty/igakubu-buntan/", "医学部・看護系の受験対策"),
        ("/study-guides/kakomon-start-timing/", "過去問はいつから解き始めるか"),
        ("/study-guides/mensetsu-taisaku/", "面接の準備"),
    )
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
                node(base, "WebPage"), path=KANGO, title=TITLE, desc=DESC,
                published=TODAY,
                extra={"about": {"@id": SITE + KANGO + "#service"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + KANGO + "#faq"}))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), KANGO, FAQ))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), KANGO, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("慶應義塾大学看護医療学部専門対策", SITE + KANGO),
            ]))
        elif t == "Service":
            s = node(base, "Service")
            s.update({
                "@id": SITE + KANGO + "#service",
                "name": TITLE,
                "url": SITE + KANGO,
                "description": DESC,
                "dateModified": TODAY,
                "serviceType": "慶應義塾大学看護医療学部の大学受験対策",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + KANGO,
                    "serviceLocation": {"@type": "VirtualLocation",
                                        "url": SITE + KANGO},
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
    '<article class="r9-card"><h3><a href="/specialty/keio-kango/">'
    "慶應義塾大学看護医療学部専門対策</a></h3>"
    "<p>英語300点と選択1科目200点の500点、第2次試験で評価する小論文、"
    "三田での面接、SFCと信濃町の4年間、AO入試A方式・B方式を整理します。</p></article>"
)


def add_specialty_card(raw: str) -> str:
    if 'href="/specialty/keio-kango/"' in raw:
        return raw
    anchor = ("学門A〜Eの募集人員と500点の配点、2年次の学科配属、物理・化学が必須の理科、"
              "分野志向型入試までを2027年度の要項から整理します。</p></article>")
    if anchor not in raw:
        raise SystemExit("specialty keio-rikou card not found")
    return raw.replace(anchor, anchor + CARD, 1)


def add_keio_link(raw: str) -> str:
    if 'href="/specialty/keio-kango/"' in raw:
        return raw
    old = '<a href="/specialty/keio-rikou/">理工学部</a>のページにまとめています。'
    if old not in raw:
        raise SystemExit("keio faculty list not found")
    return raw.replace(
        old,
        '<a href="/specialty/keio-rikou/">理工学部</a>・'
        '<a href="/specialty/keio-kango/">看護医療学部</a>のページにまとめています。',
        1)


def add_keio_ao_link(raw: str) -> str:
    if "A方式・B方式の出願資格と書類の違い" in raw:
        return raw
    anchor = "第2次選考（面接）が10月24日（土）で、会場は湘南藤沢キャンパス、合格発表は11月2日（月）です。</p>"
    if anchor not in raw:
        raise SystemExit("keio ao paragraph not found")
    return raw.replace(
        anchor,
        "第2次選考（面接）が10月24日（土）で、会場は湘南藤沢キャンパス、"
        "合格発表は11月2日です。A方式・B方式の出願資格と書類の違いは"
        '<a href="/specialty/keio-kango/">慶應義塾大学看護医療学部専門対策</a>に'
        "まとめました。</p>",
        1)


def add_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for n in data.get("@graph", []):
        if n.get("@type") == "ItemList" and str(n.get("@id", "")).endswith("#itemlist"):
            items = n["itemListElement"]
            have = {it.get("url") for it in items}
            url = SITE + KANGO
            if url in have:
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": url, "name": "慶應義塾大学看護医療学部の専門対策"})
            for i, it in enumerate(items, 1):
                it["position"] = i
            n["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_sitemap(raw: str) -> str:
    if 'href="/specialty/keio-kango/"' in raw:
        return raw
    anchor = '<li><a href="/specialty/keio-sfc/">慶應義塾大学SFCの専門対策</a></li>'
    if anchor not in raw:
        raise SystemExit("site-map keio sfc anchor not found")
    return raw.replace(
        anchor,
        anchor + '<li><a href="/specialty/keio-kango/">慶應義塾大学看護医療学部の専門対策</a></li>',
        1)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 120, len(DESC)
    assert len(FAQ) == 6

    html = page(
        SPECIALTY_TEMPLATE,
        title=TITLE, desc=DESC, path=KANGO,
        og_type="website", og_image=SITE + "/og/university-exam.png",
        build_graph=build_graph,
        main_html=MAIN, slug="specialty-keio-kango", published=TODAY,
        cta_old="specialty-meiji", cta_new="specialty-keio-kango",
    )

    path = PUBLIC / KANGO.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    html = R27.apply_page(path, html, KANGO)
    html = R28.apply_page(path, html, KANGO)
    if args.check:
        print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        path.write_text(html, encoding="utf-8")
        print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")

    edits = [
        ("specialty/index.html", add_specialty_card),
        ("specialty/index.html", add_itemlist),
        ("specialty/keio/index.html", add_keio_link),
        ("specialty/keio/index.html", add_keio_ao_link),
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
