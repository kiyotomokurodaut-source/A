#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r64（2026-11-29）第38弾: 慶應義塾大学 薬学部の専門対策ページを新設する。

    python3 tools/r64_keio_yakugaku_r38.py            # 生成・導線の反映
    python3 tools/r64_keio_yakugaku_r38.py --check    # 書き込まず、前提だけ確認

作るページ:

* /specialty/keio-yakugaku/  慶應義塾大学 薬学部（薬学科・薬科学科）
  （一般選抜の募集人員100名・50名、理科（化学）150点・外国語100点・数学100点の
   350点、3時限の時間割と出題範囲、学科併願不可、2月10日試験・2月21日発表、
   三田キャンパス、1年次日吉と2年次以降の芝共立、指定校推薦は薬学科のみ）

第37弾の申し送り（慶應の薬学部・医学部の単独ページ）への対応。

一次情報:
* 慶應義塾大学「2027年度 一般選抜要項」
  https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf
  （薬学部 p.14、入学試験日程 p.2、試験会場一覧 p.32、入学に必要な費用 p.40）
* 慶應義塾大学「一般選抜｜入試制度一覧」
  https://www.keio.ac.jp/ja/admissions/faculty/examinations/general-admissions/
* 慶應義塾大学「指定校による推薦入試」
  https://www.keio.ac.jp/ja/admissions/faculty/examinations/recommendation-designated/
* 慶應義塾大学 薬学部「薬学科（6年制）の学びの流れ」
  https://www.keio.ac.jp/ja/pha/about/academics-pharmacy/
* 慶應義塾大学 薬学部「薬科学科（4年制）の学びの流れ」
  https://www.keio.ac.jp/ja/pha/about/academics-ph-science/
* 慶應義塾大学「芝共立キャンパス」
  https://www.keio.ac.jp/ja/about/campus/shiba/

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

YAKU = "/specialty/keio-yakugaku/"

YOUKOU = "https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf"
IPPAN = "https://www.keio.ac.jp/ja/admissions/faculty/examinations/general-admissions/"
SUISEN = ("https://www.keio.ac.jp/ja/admissions/faculty/examinations/"
          "recommendation-designated/")
PHA = "https://www.keio.ac.jp/ja/pha/about/academics-pharmacy/"
PHAS = "https://www.keio.ac.jp/ja/pha/about/academics-ph-science/"
SHIBA = "https://www.keio.ac.jp/ja/about/campus/shiba/"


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


TITLE = "慶應義塾大学薬学部の専門対策｜化学150点と学科選択"
DESC = ("慶應義塾大学薬学部の2027年度一般選抜を、薬学科100名・薬科学科50名の募集人員、"
        "化学150点・英語100点・数学100点の配点と時間割から整理します。学科の選び方、"
        "三田キャンパスでの試験、指定校推薦までをまとめました。")
H1 = "慶應義塾大学薬学部の専門対策。<br/>化学150点の1科目勝負と、6年制・4年制の選択。"

BYLINE = ('<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜'
          "東京大学教育学部卒</p>")

INTRO = (
    "<p>慶應義塾大学薬学部の一般選抜は、理科（化学）150点・外国語（英語）100点・"
    "数学100点の3科目350点です。大学入学共通テストは使わず、2月10日の1日で"
    "3科目を解き、その総点で合否が決まります。化学1科目が総点の約43%を占めるため、"
    "化学の完成度がそのまま合否に近づきます。</p>"
    "<p>学科は薬学科（6年制・100名）と薬科学科（4年制・50名）の2つで、"
    "出願時にどちらかを選び、併願はできません。薬学科は薬剤師を、薬科学科は"
    "創薬・研究の道を想定した学科で、学費も6年間と4年間で変わります。"
    "このページでは、2027年度の一般選抜要項に載っている募集人員・配点・時間割・"
    "出願・キャンパス・指定校推薦を整理します。慶應の他学部の対策は"
    "<a href=\"/specialty/keio/\">慶應義塾大学の専門対策</a>にまとめました。</p>"
)

ISSUES = (
    '<section id="issues"><h2>慶應義塾大学薬学部を目指す受験生の課題</h2>'
    "<h3>1. 化学150点で、総点の約43%を占める</h3>"
    "<p>3科目の配点は化学150点・英語100点・数学100点です。化学1科目で350点の"
    "4割を超えるため、化学の失点は他科目で取り返しにくくなります。"
    "逆に、化学が仕上がっている人にとっては、配点の面で有利に働く入試です。</p>"
    "<h3>2. 薬学科と薬科学科は、併願できない</h3>"
    "<p>学科は出願時に選択し、薬学科と薬科学科の併願はできません。"
    "検定料の支払い後は学科の変更も認められません。6年制と4年制では"
    "卒業後の進路も学費も違うため、出願前に決めておく必要があります。</p>"
    "<h3>3. 1年次と2年次以降で、キャンパスが変わる</h3>"
    "<p>薬学科・薬科学科とも、1年次は日吉キャンパスで週1回は芝共立キャンパスの"
    "授業を受講し、2年次以降は芝共立キャンパス（東京都港区芝公園）で学びます。"
    "自宅から通う場合は、2年次以降の通学先を前提に住まいを考えます。</p>"
    "<h3>4. 数学は範囲が限定され、化学は1科目だけ</h3>"
    "<p>理科は「化学基礎・化学」だけで、物理や生物は選べません。数学は数学Ⅰ・Ⅱ・Ⅲ・"
    "A・B・Cが出題範囲ですが、A・B・Cは単元が限定されています。"
    "範囲を確認せずに全体を広くやると、時間が足りなくなります。</p></section>"
)

EXAM_T = tbl(["学科", "募集人員", "試験日", "合格発表", "配点"],
             [22, 16, 16, 16, 30],
             [[td("薬学科（6年制）", True), td("100名", True), td("2月10日（水）", True),
               td("2月21日（日）", True),
               td("理科（化学）150・外国語100・数学100＝350点")],
              [td("薬科学科（4年制）", True), td("50名", True), td("2月10日（水）", True),
               td("2月21日（日）", True), td("配点は薬学科と同じ350点", True)]],
             "2027年度 慶應義塾大学薬学部 一般選抜の募集人員・日程・配点（一般選抜要項）")

EXAM = (
    '<section id="exam2027"><h2>2027年度 一般選抜の募集人員と配点</h2>'
    "<p>慶應義塾大学の一般選抜は全10学部で実施され、学部ごとに試験日が分かれます。"
    "薬学部の試験は2月10日です。学科ごとに募集人員が決まり、"
    "配点と試験科目は共通です。</p>"
    + EXAM_T
    + "<h3>時間割</h3>"
    + tbl(["時限", "時間", "教科", "配点", "出題範囲"],
          [10, 24, 14, 10, 42],
          [[td("集合", True), td("9:30", True), td("—", True), td("（計350）", True),
            td("—", True)],
           [td("第1時限", True), td("10:00〜11:40（100分）", True), td("理科", True),
            td("150点", True), td("「化学基礎」「化学」"),
            ],
           [td("第2時限", True), td("13:00〜14:20（80分）", True), td("外国語", True),
            td("100点", True),
            td("英語コミュニケーションⅠ〜Ⅲ、論理・表現Ⅰ〜Ⅲ")],
           [td("第3時限", True), td("15:20〜17:00（100分）", True), td("数学", True),
            td("100点", True),
            td("数学Ⅰ・Ⅱ・Ⅲ・A・B・C（Aは図形の性質・場合の数と確率・整数の性質、"
               "Bは数列・統計的な推測、Cはベクトル・平面上の曲線と複素数平面）")]],
          "2027年度 慶應義塾大学薬学部 一般選抜の時間割と出題範囲（一般選抜要項）")
    + "<h3>合否は総点で決まり、共通テストは使わない</h3>"
    "<p>合否判定は「入学試験における総合点により判定します」と要項に明記されています。"
    "大学入学共通テストの成績は使いません。3科目の合計350点がそのまま判定の対象です。"
    "解答用紙の一部にはマークシートが使われる予定で、HBの黒鉛筆とプラスチック製"
    "消しゴムの持参が必要です。</p></section>"
)

SUBJECT = (
    '<section id="subject"><h2>化学・英語・数学の3科目を、どう配分するか</h2>'
    "<p>同じ350点でも、科目ごとに必要な勉強の質は違います。"
    "化学は範囲が「化学基礎・化学」に絞られ、150点。英語は100点で80分、"
    "数学は100点で100分です。</p>"
    "<h3>化学150点：範囲が狭いぶん、完成度で差がつく</h3>"
    "<p>理科は化学1科目だけなので、物理や生物に時間を割く必要はありません。"
    "そのぶん、化学の全範囲を一度も落とさずに仕上げられるかが勝負になります。"
    "理論・無機・有機のどこか1分野が抜けると、150点の中で大きく失います。</p>"
    "<h3>英語100点：80分で、長文と語彙を処理する</h3>"
    "<p>英語は100点で80分です。薬学部の英語は配点が化学の3分の2ですが、"
    "薬学系の長文に慣れているかで読み切れる量が変わります。"
    "同志社大学の英語（100分200点）のような時間の余裕はないため、"
    "1問あたりの処理速度を先に固めます。</p>"
    "<h3>数学100点：範囲を絞って、100分で取り切る</h3>"
    "<p>数学は数学Ⅰ・Ⅱ・Ⅲ・A・B・Cから出ますが、A・B・Cは単元が限定されています。"
    "「整数の性質」「統計的な推測」「平面上の曲線と複素数平面」まで含まれるため、"
    "学校の進度によっては未習の単元が残ります。出願前に範囲の穴を確認し、"
    "過去問で出た単元から埋めます。</p></section>"
)

APPLY = (
    '<section id="apply"><h2>出願・検定料・試験会場</h2>'
    "<p>出願は、インターネットの出願登録と入学検定料の支払い、出願書類の郵送の"
    "両方を行って完了します。登録と支払いは2026年12月24日（木）10:00から"
    "2027年1月18日（月）17:00まで、書類の郵送は1月4日（月）から1月18日（月）まで"
    "（締切日消印有効、速達・簡易書留）です。日本国外からの出願は締切日必着です。</p>"
    + tbl(["項目", "内容"], [24, 76],
          [[td("入学検定料", True), td("35,000円（1学部につき）。ほかに1回の出願登録につき"
                                     "サービス利用料1,100円")],
           [td("試験会場", True), td("三田キャンパス（東京都港区三田）。受験番号で"
                                   "試験場・試験教室が指定される")],
           [td("合格発表", True), td("2027年2月21日（日）10:00。マイページで確認する")],
           [td("入学金等の支払期限", True), td("2027年3月1日（月）")]],
          "2027年度 慶應義塾大学薬学部 一般選抜の出願・会場・発表（一般選抜要項）")
    + "<p>試験会場は三田キャンパスで、地方会場はありません。試験当日は車での入構が"
    "できず、送迎も遠慮するよう案内されています。前日までの下見のための立ち入りも"
    "控えるよう求められています。</p></section>"
)

CAMPUS = (
    '<section id="campus"><h2>6年制と4年制、キャンパスと学費</h2>'
    "<p>薬学科は6年制で薬剤師を、薬科学科は4年制で創薬・研究を担う科学者を"
    "育てる学科です。どちらも1年次は日吉キャンパス（神奈川県横浜市港北区）で、"
    "週1回は芝共立キャンパスの授業を受講します。2年次以降は芝共立キャンパス"
    "（東京都港区芝公園）に移ります。</p>"
    + tbl(["項目", "薬学科（6年制）", "薬科学科（4年制）"], [34, 33, 33],
          [[td("募集人員（一般選抜）", True), td("100名", True), td("50名", True)],
           [td("1年次", True), td("日吉キャンパス（週1回は芝共立）"),
            td("日吉キャンパス（週1回は芝共立）")],
           [td("2年次以降", True), td("芝共立キャンパス（2〜6年）"),
            td("芝共立キャンパス（2〜4年）")],
           [td("学びの中心", True), td("薬剤師養成。4〜5年次に薬局・病院での実務実習"),
            td("研究者・技術者養成。3年次秋から研究室に配属され、卒業研究")],
           [td("初年度納入額", True), td("2,863,350円", True), td("2,543,350円", True)]],
          "2027年度 慶應義塾大学薬学部の学科別の概要（一般選抜要項・薬学部公式）")
    + "<h3>初年度納入額の内訳</h3>"
    "<p>薬学科は入学金200,000円・在籍基本料70,000円・授業料1,990,000円・"
    "施設設備費370,000円・実験実習費230,000円のほか、学生自治会費・"
    "学生健康保険互助組合費を合わせて2,863,350円です。薬科学科は授業料1,670,000円で、"
    "合計2,543,350円です。入学金と学生健康保険互助組合加入費は初年度のみで、"
    "それ以外は春学期・秋学期の2回に分けて納入できます。学費にはスライド制が"
    "適用されるため、在学中の金額は毎年変わります。</p>"
    "<h3>6年間と4年間で、かかる期間が違う</h3>"
    "<p>薬学科は6年制で、薬剤師国家試験の受験資格を得る課程です。薬科学科は4年制で、"
    "多くの学生が大学院へ進みます。同じ薬学部でも、在学する年数と卒業後の進路が"
    "違うため、学費の比較は年間の額ではなく、卒業までの総額と進路で見てください。</p>"
    "</section>"
)

SUISEN_SEC = (
    '<section id="suisen"><h2>指定校推薦と、総合型の有無</h2>'
    "<p>薬学部には、日本語で出願できる総合型選抜はありません。推薦で入学する道は、"
    "指定校による推薦入試（学校推薦型選抜）だけで、対象は薬学科のみです。"
    "薬科学科は指定校推薦の対象になっていません。</p>"
    "<p>指定校推薦は、慶應義塾が指定した高校の学校長推薦による制度で、"
    "出願は11月頃、例年6月頃に推薦を依頼する高校へ募集要項が送られます。"
    "2026年度の選考結果では、薬学科の募集人員30名に対して志願者23名・合格者23名でした。"
    "指定校の一覧・評定の基準・選考方法は公表されていないため、"
    "在籍校が指定校かどうかと条件は、高校の進路指導で確認してください。</p>"
    "<p>一般選抜で薬学科を目指す場合、指定校推薦の枠とは別の募集人員100名の中で"
    "判定されます。総合型・推薦の準備と一般選抜の対策を並行する場合は、"
    '<a href="/study-guides/sogogata-ippan-ryoritsu/">総合型・推薦と一般選抜の両立</a>'
    "で月ごとの配分を確認してください。</p></section>"
)

METHOD = (
    '<section id="method"><h2>黒田塾の慶應薬学部対策は、化学の完成度から</h2>'
    + cards([
        ("化学150点を、最初に固める",
         "総点の約43%が化学です。理論・無機・有機のどこにも穴を残さず、"
         "150点の中で大きく失わない状態を先に作ります。"),
        ("数学は出題範囲を絞って対策する",
         "数学Ⅰ・Ⅱ・Ⅲ・A・B・Cのうち、A・B・Cは単元が限定されています。"
         "範囲を確認し、未習の単元から埋めます。"),
        ("英語は80分で処理する練習にする",
         "英語は100点・80分です。薬学系の長文を読み切る速度を、"
         "時間を計った演習で固めます。"),
        ("学科は出願前に決め、併願しない前提で組む",
         "薬学科と薬科学科は併願できず、支払い後の変更も認められません。"
         "6年制・4年制の進路と学費を確認してから出願します。"),
        ("他塾・学校の授業を前提に、不足分だけを足す",
         "化学の演習量が足りているなら、過去問の時間配分と答案の見方だけを"
         "補う設計もできます。"),
        ("単発添削と月額プランを使い分ける",
         "答案添削のみは1通3,000円、スポット相談は60分12,000円です。"
         "継続する場合は月額24,000円からで、志望校や地域で料金は変わりません。"),
    ])
    + "<p>担当科目は英語・数学・国語・社会・小論文・面接です。"
    "大学二次試験レベルの理科は指導対象外のため、化学は学校・予備校と分担し、"
    "黒田塾では演習の順序と時間配分、答案の確認を担当します。</p></section>"
)

FLOW = (
    '<section id="flow"><h2>対策の進め方</h2>'
    + tbl(["段階", "主な目的", "終了条件の例"], [16, 44, 40],
          [[td("診断", True), td("学科を決め、3科目の目標点を置く"),
            td("化学・英語・数学で、それぞれ何点取るかを説明できる")],
           [td("化学の土台", True), td("理論・無機・有機の全範囲を一度通す"),
            td("どの単元も、初見の問題で手が止まらない")],
           [td("形式へ", True), td("過去問で時間配分を固める"),
            td("3時限の時間で、失点の原因を分類できる")],
           [td("出願・仕上げ", True), td("学科を確定し、出願書類を整える"),
            td("出願期間と試験日を、自分で言える")]],
          "対策の4段階（黒田塾）")
    + '<p>過去問を始める時期の考え方は「<a href="/study-guides/kakomon-start-timing/">'
    "過去問はいつから解き始めるか</a>」、大学受験全体の計画は"
    '<a href="/study-guides/university-study-plan/">大学受験の勉強計画</a>に'
    "まとめました。</p></section>"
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
    ("慶應義塾大学薬学部の一般選抜は、何点満点ですか？",
     "理科（化学）150点・外国語（英語）100点・数学100点の350点です。"
     "2月10日に3科目を1日で解き、総点で合否が決まります。"
     "大学入学共通テストは使いません。"),
    ("薬学科と薬科学科は、併願できますか？",
     "できません。学科は出願時に選択し、入学検定料の支払い後は変更も認められません。"
     "薬学科は6年制で薬剤師を、薬科学科は4年制で創薬・研究を担う科学者を育てる学科です。"),
    ("指定校推薦はありますか？",
     "指定校による推薦入試があり、対象は薬学科のみです。薬科学科は対象外です。"
     "出願は11月頃で、2026年度は募集人員30名に対して志願者23名・合格者23名でした。"
     "指定校の一覧や評定の基準は公表されていないため、在籍校の進路指導で確認してください。"),
    ("試験会場はどこですか？",
     "三田キャンパス（東京都港区三田）です。地方会場はありません。"
     "試験は2月10日、合格発表は2月21日10時で、マイページで確認します。"
     "出願登録と検定料の支払いは2026年12月24日10時〜2027年1月18日17時、"
     "書類の郵送は1月4日〜18日（消印有効）です。"),
    ("数学の出題範囲は、どこまでですか？",
     "数学Ⅰ・Ⅱ・Ⅲ・A・B・Cが出題範囲です。ただしAは「図形の性質」「場合の数と確率」"
     "「整数の性質」、Bは「数列」「統計的な推測」、Cは「ベクトル」"
     "「平面上の曲線と複素数平面」に限定されています。"),
    ("1年次と2年次以降で、キャンパスは変わりますか？",
     "変わります。薬学科・薬科学科とも1年次は日吉キャンパスで、週1回は"
     "芝共立キャンパスの授業を受講します。2年次以降は芝共立キャンパスに移ります。"
     "初年度納入額は薬学科2,863,350円、薬科学科2,543,350円です。"),
]

AUTHOR = ('<section id="author-profile"><h2>このページの著者</h2>'
          "<p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、"
          "大学受験の個別指導と答案添削を続けています。慶應の薬学部は、"
          "理科が化学1科目150点に絞られ、化学の完成度が合否に直結する入試です。"
          "配点と出題範囲を並べたうえで、3科目の時間配分から逆算する計画を取っています。"
          '詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>')

EDITOR = ('<p class="editor-note"><a href="/about/#editorial-policy">'
          "教材の編集方針・誤りの連絡窓口</a></p>")

MAIN = (
    '<main class="detail" id="main-content">'
    '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
    '<li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li>'
    '<li aria-current="page">慶應義塾大学薬学部専門対策</li></ol></nav>'
    f"<h1>{H1}</h1>"
    + BYLINE
    + INTRO
    + '<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong>'
    "<p>慶應義塾大学薬学部の志望学科と現在の答案、科目ごとの課題を整理し、"
    "対策として次に優先することを決めます。"
    "面談実施後、希望者に90日学習ロードマップ設計キットを進呈します。</p>"
    '<a class="btn btn-dark" href="/contact/?topic=specialty-keio-yakugaku-strategy'
    '&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>'
    '<p class="note">2027年度入学者選抜（2026年度実施）向けの整理です。'
    "募集人員・配点・日程・方式・学費は年度によって変わります。"
    "出願の前に、必ず慶應義塾大学の一般選抜要項と学校の進路指導で確認してください。</p>"
    + toc([("issues", "課題"), ("exam2027", "募集人員と配点"),
           ("subject", "3科目の配分"), ("apply", "出願・会場"),
           ("campus", "6年制と4年制"), ("suisen", "指定校推薦"),
           ("method", "黒田塾の対策"), ("flow", "対策の進め方"),
           ("pricing-note", "料金"), ("faq", "よくある質問")])
    + ISSUES
    + EXAM
    + SUBJECT
    + APPLY
    + CAMPUS
    + SUISEN_SEC
    + METHOD
    + FLOW
    + PRICING_NOTE
    + '<section id="faq"><h2>慶應義塾大学薬学部の対策についてよくある質問</h2>'
    + R.details(FAQ)
    + "</section>"
    + '<section id="sources"><h2>出典</h2><ul>'
    + f'<li><a href="{YOUKOU}" rel="noopener" target="_blank">'
      "慶應義塾大学「2027年度 一般選抜要項」</a></li>"
    + f'<li><a href="{IPPAN}" rel="noopener" target="_blank">'
      "慶應義塾大学「一般選抜｜入試制度一覧」</a></li>"
    + f'<li><a href="{SUISEN}" rel="noopener" target="_blank">'
      "慶應義塾大学「指定校による推薦入試」</a></li>"
    + f'<li><a href="{PHA}" rel="noopener" target="_blank">'
      "慶應義塾大学 薬学部「薬学科（6年制）の学びの流れ」</a></li>"
    + f'<li><a href="{PHAS}" rel="noopener" target="_blank">'
      "慶應義塾大学 薬学部「薬科学科（4年制）の学びの流れ」</a></li>"
    + f'<li><a href="{SHIBA}" rel="noopener" target="_blank">'
      "慶應義塾大学「芝共立キャンパス」</a></li>"
    + "</ul><p>本ページは、上の一次情報に書かれた募集人員・配点・日程・出題範囲・"
    "学費・推薦の記載だけを転記しています。合格最低点・得点率・倍率は掲載していません。"
    "年度や方式で変わるため、出願の前に一般選抜要項で確認してください。</p></section>"
    + '<nav aria-label="関連ページ" class="jump-links">'
      '<a href="/specialty/keio/">慶應義塾大学の専門対策</a>'
      '<a href="/specialty/keio-rikou/">慶應義塾大学理工学部の専門対策</a>'
      '<a href="/specialty/keio-kango/">慶應義塾大学看護医療学部の専門対策</a>'
      '<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>'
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
                node(base, "WebPage"), path=YAKU, title=TITLE, desc=DESC,
                published=TODAY,
                extra={"about": {"@id": SITE + YAKU + "#service"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + YAKU + "#faq"}))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), YAKU, FAQ))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), YAKU, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("慶應義塾大学薬学部専門対策", SITE + YAKU),
            ]))
        elif t == "Service":
            s = node(base, "Service")
            s.update({
                "@id": SITE + YAKU + "#service",
                "name": TITLE,
                "url": SITE + YAKU,
                "description": DESC,
                "dateModified": TODAY,
                "serviceType": "慶應義塾大学薬学部の大学受験対策",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + YAKU,
                    "serviceLocation": {"@type": "VirtualLocation",
                                        "url": SITE + YAKU},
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
    if 'href="/specialty/keio-yakugaku/"' in raw:
        return raw
    anchor = ('<article class="r9-card"><h3><a href="/specialty/tokyo-rika/">'
              "東京理科大専門対策</a></h3>")
    if anchor not in raw:
        raise SystemExit("specialty card anchor not found")
    card = ('<article class="r9-card"><h3><a href="/specialty/keio-yakugaku/">'
            "慶應薬学部専門対策</a></h3><p>薬学科100名・薬科学科50名の募集人員と、"
            "化学150点・英語100点・数学100点の350点。1日3科目の時間割、"
            "数学の出題範囲、6年制と4年制の選び方、指定校推薦までを整理します。</p></article>")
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
            url = SITE + YAKU
            if url in have:
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": url, "name": "慶應義塾大学薬学部の専門対策"})
            for i, it in enumerate(items, 1):
                it["position"] = i
            n["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_keio_link(raw: str) -> str:
    if 'href="/specialty/keio-yakugaku/"' in raw:
        return raw
    old = ('<a href="/specialty/keio-kango/">看護医療学部</a>のページにまとめています。')
    new = ('<a href="/specialty/keio-kango/">看護医療学部</a>・'
           '<a href="/specialty/keio-yakugaku/">薬学部</a>のページにまとめています。')
    if old not in raw:
        raise SystemExit("keio faculty link paragraph not found")
    return raw.replace(old, new, 1)


def add_keio_suisen_link(raw: str) -> str:
    """薬学部の指定校推薦の段落末に、薬学部ページへの導線を置く（冪等）。"""
    sent = ('薬学部の募集人員・配点・出題範囲は'
            '<a href="/specialty/keio-yakugaku/">慶應義塾大学薬学部専門対策</a>'
            "にまとめました。")
    raw = raw.replace("。" + sent, "。", 1)  # 段落途中に入っていた場合は戻す
    anchor = "まず在籍校が指定校かどうかを進路指導で確認してください。</p>"
    if anchor not in raw:
        return raw
    if anchor.replace("</p>", "") + sent in raw:
        return raw
    return raw.replace(anchor, anchor[:-4] + sent + "</p>", 1)


def add_sitemap(raw: str) -> str:
    if 'href="/specialty/keio-yakugaku/"' in raw:
        return raw
    anchor = ('<li><a href="/specialty/keio-kango/">'
              "慶應義塾大学看護医療学部の専門対策</a></li>")
    if anchor not in raw:
        raise SystemExit("site-map keio kango anchor not found")
    return raw.replace(
        anchor,
        anchor + '<li><a href="/specialty/keio-yakugaku/">'
                 "慶應義塾大学薬学部の専門対策</a></li>",
        1)


def add_hub_link(raw: str) -> str:
    """関関同立ハブの関連リンクに慶應薬学部は不要。/specialty/ の大学カードに追加。"""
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
        title=TITLE, desc=DESC, path=YAKU,
        og_type="website", og_image=SITE + "/og/university-exam.png",
        build_graph=build_graph,
        main_html=MAIN, slug="specialty-keio-yakugaku", published=TODAY,
        cta_old="specialty-meiji", cta_new="specialty-keio-yakugaku",
    )

    path = PUBLIC / YAKU.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    html = R27.apply_page(path, html, YAKU)
    html = R28.apply_page(path, html, YAKU)
    if args.check:
        print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        path.write_text(html, encoding="utf-8")
        print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")

    edits = [
        ("specialty/index.html", add_specialty_card),
        ("specialty/index.html", add_itemlist),
        ("specialty/keio/index.html", add_keio_link),
        ("specialty/keio/index.html", add_keio_suisen_link),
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
