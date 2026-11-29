#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r72（2026-11-29）第42弾: 大阪公立大学の専門対策ページを新設する。

    python3 tools/r72_osaka_kouritsu_r42.py            # 生成・導線の反映
    python3 tools/r72_osaka_kouritsu_r42.py --check    # 書き込まず前提だけ確認

作るページ:

* /specialty/osaka-kouritsu/  大阪公立大学（12学部・学域）
  - 一般選抜の全体: 入学定員2,853人、前期1,728・後期270・公立大学中期437（工学部）
  - 学部・学域別の募集人員（現代システム科学域は学類・学域単位）
  - 前期日程の配点: 共通テストと個別学力検査等の合計（810点〜1,575点）
  - 後期日程・公立大学中期日程の配点と、個別試験を課さない学部
  - 個別学力検査等の時間割（2/25・2/26・3/8・3/12）
  - 2段階選抜・複数学科志望（理学部・工学部は第3志望まで）
  - 検定料30,000円・入学料282,000円（大阪府民）／382,000円・授業料535,800円
  - 総合型20人・学校推薦型364人・指定校17人などの特別選抜
  - 黒田塾の対策・進め方・料金・よくある質問・出典

一次情報:
* 大阪公立大学「2027年度 学生募集要項（一般選抜）」
  https://www.omu.moe/news-files/2026-10-07-b4ebd48d/file-mwine78o.pdf
  （日程 p.1・p.16、募集人員 p.18〜19、選抜方法 p.27〜30、
   別表1 配点 p.32〜40、経済学部後期 別表2 p.44、医学部医学科 別表3 p.46）
* 大阪公立大学「2027年度 入学者選抜要項」
  https://www.omu.moe/news-files/2026-10-07-b4ebd48d/2027senbatsuyoukou.pdf
  （募集人員 p.4〜5、特別選抜 p.22〜34、検定料・学費 p.42）
* 大阪公立大学 入試情報サイト https://www.omu.ac.jp/admissions
* 臨時お知らせサイト（2026年10月2日のシステム障害に伴う掲載）
  https://www.omu.moe/for/examinee/

2026年11月時点で、本学の通常サイトはシステム障害のため閲覧できない状態にあり、
要項は臨時お知らせサイトに掲載されたPDFで確認しています。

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

OMU = "/specialty/osaka-kouritsu/"

BOSHU = ("https://www.omu.moe/news-files/2026-10-07-b4ebd48d/file-mwine78o.pdf")
SENBATSU = ("https://www.omu.moe/news-files/2026-10-07-b4ebd48d/2027senbatsuyoukou.pdf")
NYUSHI = "https://www.omu.ac.jp/admissions"
RINJI = "https://www.omu.moe/for/examinee/"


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


TITLE = "大阪公立大学の専門対策｜12学部の前期・中期・後期配点"
DESC = ("大阪公立大学の2027年度一般選抜を、12学部・学域の募集人員と前期・後期・"
        "公立大学中期の配点、共通テストの比率、総合型・学校推薦型の要件から整理します。")
H1 = ("大阪公立大学専門対策。<br/>12学部・学域の配点から、"
      "前期・中期・後期の受け方を決める。")

BYLINE = ('<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜'
          "東京大学教育学部卒</p>")

NOTE = ('<p class="note">2027年度入学者選抜（2026年度実施）向けの整理です。'
        "募集人員・配点・日程は年度によって変わります。出願の前に、必ず大阪公立大学の"
        "学生募集要項と学校の進路指導で確認してください。2026年11月時点では、"
        "本学の通常サイトがシステム障害のため閲覧できない状態にあり、"
        "要項は臨時お知らせサイトのPDFで確認しています。</p>")

INTRO = (
    "<p>大阪公立大学は、2022年に大阪府立大学と大阪市立大学が統合してできた公立大学で、"
    "現代システム科学域・文・法・経・商・理・工・農・獣医・医・看護・生活科学の"
    "12学部・学域を持ちます。2027年度の入学定員は2,853人で、"
    "一般選抜は前期日程1,728人・後期日程270人・公立大学中期日程437人に分かれます。</p>"
    "<p>配点は学部・学域で大きく違います。前期の満点は、心理学類の英・国型が810点、"
    "法学部と獣医学部が1,550点、医学部医学科が1,575点です。"
    "工学部は中期日程にも募集があり、前期と同じ600点の個別学力検査を課します。"
    "同じ大学の中で、共通テストに賭ける学部と個別試験で逆転する学部が混ざっています。</p>"
    "<p>このページでは、2027年度の一般選抜学生募集要項に載っている募集人員・配点・"
    "時間割・特別選抜の要件を整理します。国公立全体の進め方は"
    '<a href="/specialty/kokkouritsu/">国公立専門対策</a>、'
    '関西の併願は<a href="/specialty/kansai/">関西大学の専門対策</a>も'
    "あわせてご覧ください。</p>"
)

ISSUES = (
    '<section id="issues"><h2>大阪公立大学を目指す受験生の課題</h2>'
    "<h3>1. 12学部・学域で、前期の満点が810点から1,575点まで開く</h3>"
    "<p>前期日程の満点は、心理学類の英・国型と理・数型が810点、文学部が875点、"
    "法学部が1,550点、獣医学部が1,550点、医学部医学科が1,575点です。"
    "同じ1点でも重さが違うため、志望学部の満点を先に確認しないと目標点の計算がずれます。</p>"
    "<h3>2. 後期と中期は、募集が小さく方式も独特</h3>"
    "<p>後期日程の募集は270人で、経済学部は高得点選抜35人・ユニーク選抜15人に分かれ、"
    "どちらも個別学力検査を課しません。商学部と農学部の緑地環境科学科も個別試験なしです。"
    "工学部の中期日程は437人で、3月8日に理科・数学・外国語を解きます。</p>"
    "<h3>3. 理学部と工学部は、第3志望まで出せる</h3>"
    "<p>理学部の前期と工学部の前期・中期は、出願時に第3志望まで学科を選べます。"
    "ただし、物理学科・化学科は理科の指定科目があり、第1志望の指定科目を受験しないと"
    "第2・第3志望を含めて合否判定の対象になりません。中期は同じ類の学科からしか選べません。</p>"
    "<h3>4. 医学部医学科は、志願者数にかかわらず2段階選抜</h3>"
    "<p>ほかの学部は志願者数が募集人員の6倍などを超えたときに2段階選抜を行うことがありますが、"
    "医学部医学科は志願者数にかかわらず、共通テストの成績で第1段階選抜を行います。"
    "第1段階を通過しないと、2月26日の面接に進めません。</p></section>"
)

OUTLINE_T = tbl(
    ["項目", "2027年度の内容"], [24, 76],
    [[td("学部・学域", True), td("12学部・学域（現代システム科学域・文・法・経・商・理・工・"
                          "農・獣医・医・看護・生活科学）")],
     [td("入学定員", True), td("2,853人")],
     [td("一般選抜", True), td("前期1,728人・後期270人・公立大学中期437人（工学部のみ）")],
     [td("特別選抜", True), td("総合型20人・学校推薦型364人・指定校17人・専門学科6人・"
                        "国際バカロレア5人など")],
     [td("共通テスト", True), td("6教科7〜8科目が中心。法学部は950点、工学部は620点")],
     [td("個別試験", True), td("国語・数学・理科・外国語・小論文・面接から学部ごとに指定")],
     [td("試験場", True), td("中百舌鳥・杉本・森之宮・阿倍野の各キャンパス")],
     [td("出願", True), td("2027年1月25日〜2月3日必着（Web登録は1月22日10時から）")]],
    "2027年度 大阪公立大学 一般選抜の全体（学生募集要項 p.1・p.16〜19）")

OUTLINE = (
    '<section id="outline2027"><h2>2027年度は、前期・後期・中期の3日程で募集する</h2>'
    "<p>大阪公立大学の一般選抜は、国公立大学と同じ分離分割方式の前期・後期に、"
    "公立大学中期日程を加えた3日程です。中期日程を実施するのは工学部だけで、"
    "3月8日に試験を行います。同一日程の国公立大学には併願できませんが、"
    "異なる日程なら本学の他学部も含めて併願できます。</p>"
    + OUTLINE_T
    + "<p>前期の合格発表は3月9日、中期は3月23日、後期は3月22日です。"
    "前期に合格して入学手続をすると、中期・後期を受験しても合格者とはなりません。</p></section>"
)

BOSHU_T = tbl(
    ["学部・学域", "学科・学類", "定員", "前期", "後期", "中期"], [22, 34, 12, 12, 10, 10],
    [[td("現代システム科学域"), td("知識情報システム学類"), td("50人", True), td("40人", True),
      td("—"), td("—")],
     [td(""), td("環境社会システム学類"), td("70人", True), td("50人", True), td("—"), td("—")],
     [td(""), td("教育福祉学類"), td("45人", True), td("30人", True), td("—"), td("—")],
     [td(""), td("心理学類"), td("35人", True), td("30人", True), td("—"), td("—")],
     [td(""), td("学域単位募集"), td("60人", True), td("20人", True), td("35人", True), td("—")],
     [td("文学部"), td("4学科（学部単位募集）"), td("160人", True), td("125人", True),
      td("30人", True), td("—")],
     [td("法学部"), td("法学科"), td("183人", True), td("158人", True), td("25人", True), td("—")],
     [td("経済学部"), td("経済学科"), td("295人", True), td("185人", True), td("50人", True),
      td("—")],
     [td("商学部"), td("商学科・公共経営学科"), td("270人", True), td("198人", True),
      td("18人", True), td("—")],
     [td("理学部"), td("6学科（数学・物理・化学・生物・地球・生物化学）"), td("299人", True),
      td("204人", True), td("58人", True), td("—")],
     [td("工学部"), td("12学科"), td("741人", True), td("273人", True), td("—"),
      td("437人", True)],
     [td("農学部"), td("3学科"), td("150人", True), td("90人", True), td("30人", True), td("—")],
     [td("獣医学部"), td("獣医学科"), td("40人", True), td("35人", True), td("—"), td("—")],
     [td("医学部"), td("医学科"), td("92人", True), td("76人", True), td("—"), td("—")],
     [td(""), td("リハビリテーション学科 理学療法学専攻"), td("25人", True), td("15人", True),
      td("2人", True), td("—")],
     [td(""), td("リハビリテーション学科 作業療法学専攻"), td("25人", True), td("15人", True),
      td("2人", True), td("—")],
     [td("看護学部"), td("看護学科"), td("160人", True), td("85人", True), td("20人", True),
      td("—")],
     [td("生活科学部"), td("食栄養・居住環境・人間福祉の3学科"), td("153人", True),
      td("99人", True), td("—"), td("—")],
     [td("合計"), td(""), td("2,853人", True), td("1,728人", True), td("270人", True),
      td("437人", True)]],
    "2027年度 一般選抜の学部・学域別募集人員（学生募集要項 p.18〜19）")

BOSHU_SEC = (
    '<section id="boshu"><h2>募集人員は前期1,728人。後期と中期は枠が小さい</h2>'
    "<p>前期日程は12学部・学域のすべてで募集し、いちばん大きいのは工学部の273人です。"
    "後期日程は270人で、経済学部50人・理学部58人・文学部30人が中心です。"
    "中期日程は工学部だけで437人を募集し、前期の273人を上回ります。</p>"
    + BOSHU_T
    + "<p>医学部医学科の前期76人には大阪府指定医療枠1人が含まれます。"
    "文学部・法学部・経済学部・商学部・獣医学部・看護学部は学部単位で募集し、"
    "理学部・工学部・農学部・生活科学部と医学部医学科は学科単位で募集します。</p></section>"
)

ZENKI_T = tbl(
    ["学部・学域", "共通テスト", "個別", "満点", "個別学力検査等の科目"], [28, 13, 11, 12, 36],
    [[td("現代システム 知識情報システム学類"), td("500点", True), td("450点", True),
      td("950点", True), td("数学250点・外国語200点")],
     [td("現代システム 環境社会システム学類（英・国型）"), td("475点", True), td("400点", True),
      td("875点", True), td("国語200点・外国語200点")],
     [td("現代システム 環境社会システム学類（理・数型）"), td("425点", True), td("400点", True),
      td("825点", True), td("理科200点・数学200点")],
     [td("現代システム 教育福祉学類"), td("475点", True), td("400点", True), td("875点", True),
      td("国語200点・外国語200点（英・小論型は小論文200点・外国語200点）")],
     [td("現代システム 心理学類（英・国型・理・数型）"), td("410点", True), td("400点", True),
      td("810点", True), td("国語200点・外国語200点／理科200点・数学200点")],
     [td("現代システム 学域単位募集（英・数型）"), td("475点", True), td("450点", True),
      td("925点", True), td("数学250点・外国語200点")],
     [td("現代システム 学域単位募集（英・国型・理・数型・英・小論型）"), td("475点", True),
      td("400点", True), td("875点", True), td("国語・外国語、または理科・数学、または小論文・外国語")],
     [td("文学部"), td("475点", True), td("400点", True), td("875点", True),
      td("国語200点・外国語200点")],
     [td("法学部"), td("950点", True), td("600点", True), td("1,550点", True),
      td("国語300点・外国語300点")],
     [td("経済学部"), td("475点", True), td("450点", True), td("925点", True),
      td("国語150点・数学150点・外国語150点")],
     [td("商学部"), td("525点", True), td("500点", True), td("1,025点", True),
      td("国語160点・数学170点・外国語170点")],
     [td("理学部 6学科"), td("475点", True), td("500点", True), td("975点", True),
      td("数学200点・理科200点・外国語100点")],
     [td("工学部"), td("620点", True), td("600点", True), td("1,220点", True),
      td("数学250点・理科200点・外国語150点")],
     [td("農学部"), td("475点", True), td("600点", True), td("1,075点", True),
      td("理科200点・数学300点・外国語100点")],
     [td("獣医学部"), td("850点", True), td("700点", True), td("1,550点", True),
      td("理科200点・数学300点・外国語200点")],
     [td("医学部 医学科"), td("675点", True), td("900点", True), td("1,575点", True),
      td("理科300点・数学300点・外国語300点。面接は配点なし")],
     [td("医学部 リハビリテーション学科"), td("850点", True), td("400点", True),
      td("1,250点", True), td("国語・理科・面接")],
     [td("看護学部"), td("950点", True), td("400点", True), td("1,350点", True),
      td("国語か数学200点・理科200点")],
     [td("生活科学部 食栄養学科"), td("525点", True), td("450点", True), td("975点", True),
      td("数学175点・理科175点・外国語100点")],
     [td("生活科学部 居住環境学科"), td("525点", True), td("300点", True), td("825点", True),
      td("数学150点・外国語150点")],
     [td("生活科学部 人間福祉学科"), td("525点", True), td("300点", True), td("825点", True),
      td("国語か数学150点・外国語150点")]],
    "2027年度 前期日程の配点（学生募集要項 別表1 p.32〜40）")

ZENKI = (
    '<section id="zenki"><h2>前期日程は、共通テストと個別試験の比率が学部で逆になる</h2>'
    "<p>前期日程は、大学入学共通テストと個別学力検査等の得点を合算します。"
    "法学部は共通テスト950点＋個別600点の1,550点、獣医学部は850点＋700点の1,550点、"
    "工学部は620点＋600点の1,220点です。共通テストの比重が高いのは看護学部で、"
    "1,350点のうち950点（約70％）を共通テストが占めます。</p>"
    "<p>一方、文学部は475点＋400点、理学部は475点＋500点、農学部は475点＋600点で、"
    "個別学力検査の比重が高くなります。心理学類は満点が810点と小さく、"
    "1科目の失点が順位に響きやすい方式です。</p>"
    + ZENKI_T
    + "<h3>共通テストは6教科7〜8科目。法学部は国語200点・地歴公民200点</h3>"
    "<p>共通テストの教科・科目は学部・学域ごとに指定されます。文学部・法学部などは"
    "6教科8科目で、情報Ⅰの配点は25点から50点です。法学部は国語200点・"
    "地歴公民200点・数学200点・理科100点・外国語200点・情報50点の950点で、"
    "国語と地歴公民の配点が大きくなっています。理学部の前期は6教科8科目475点で、"
    "外国語は100点、情報は25点です。</p></section>"
)

KOUKI_T = tbl(
    ["学部・学域", "日程", "共通テスト", "個別等", "満点", "内容"], [26, 10, 13, 11, 12, 28],
    [[td("現代システム 学域単位募集"), td("後期", True), td("850点", True), td("100点", True),
      td("950点", True), td("面接100点")],
     [td("文学部"), td("後期", True), td("475点", True), td("400点", True), td("875点", True),
      td("小論文400点（150分）")],
     [td("法学部"), td("後期", True), td("190点", True), td("300点", True), td("490点", True),
      td("小論文300点（150分）")],
     [td("経済学部 高得点選抜（35人）"), td("後期", True), td("475点", True), td("—"),
      td("475点", True), td("個別学力検査なし")],
     [td("経済学部 ユニーク選抜（15人）"), td("後期", True), td("475点", True), td("—"),
      td("475点", True), td("書類（調査書・自己推薦書・特別活動要覧）")],
     [td("商学部"), td("後期", True), td("600点", True), td("—"), td("600点", True),
      td("個別学力検査なし")],
     [td("理学部 数学科"), td("後期", True), td("525点", True), td("500点", True),
      td("1,025点", True), td("数学500点（150分）")],
     [td("理学部 物理学科"), td("後期", True), td("400点", True), td("400点", True),
      td("800点", True), td("数学・理科（150分）")],
     [td("理学部 化学科"), td("後期", True), td("730点", True), td("300点", True),
      td("1,030点", True), td("外国語300点（120分）")],
     [td("理学部 生物学科"), td("後期", True), td("600点", True), td("400点", True),
      td("1,000点", True), td("理科400点（90分）")],
     [td("理学部 地球学科"), td("後期", True), td("625点", True), td("300点", True),
      td("925点", True), td("口述試験300点")],
     [td("理学部 生物化学科"), td("後期", True), td("850点", True), td("200点", True),
      td("1,050点", True), td("口述試験200点")],
     [td("工学部"), td("中期", True), td("310点", True), td("600点", True), td("910点", True),
      td("数学240点・理科240点・外国語120点（3月8日）")],
     [td("農学部 応用生物科学科"), td("後期", True), td("725点", True), td("200点", True),
      td("925点", True), td("小論文200点（60分）")],
     [td("農学部 生命機能化学科"), td("後期", True), td("750点", True), td("200点", True),
      td("950点", True), td("小論文200点（60分）")],
     [td("農学部 緑地環境科学科"), td("後期", True), td("750点", True), td("—"),
      td("750点", True), td("個別学力検査なし")],
     [td("医学部 リハビリテーション学科 理学療法学専攻"), td("後期", True), td("750点", True),
      td("300点", True), td("1,050点", True), td("面接300点")],
     [td("医学部 リハビリテーション学科 作業療法学専攻"), td("後期", True), td("650点", True),
      td("300点", True), td("950点", True), td("面接300点")],
     [td("看護学部"), td("後期", True), td("950点", True), td("50点", True), td("1,000点", True),
      td("面接50点")]],
    "2027年度 後期日程・公立大学中期日程の配点（学生募集要項 p.18〜19・別表1・別表2）")

KOUKI = (
    '<section id="kouki"><h2>後期と中期は、個別試験を課さない学部がある</h2>'
    "<p>後期日程は270人で、学部によって試験の中身が大きく変わります。文学部と法学部は"
    "小論文、理学部は数学・理科・外国語・口述試験、農学部は小論文、看護学部と"
    "医学部リハビリテーション学科は面接です。経済学部は高得点選抜35人・ユニーク選抜15人に"
    "分かれ、どちらも個別学力検査を課しません。</p>"
    + KOUKI_T
    + "<p>工学部の中期日程は437人で、3月8日に理科120分・数学120分・外国語60分を解きます。"
    "会場は中百舌鳥キャンパス・杉本キャンパス・名古屋試験場から選べます。"
    "中期の第2・第3志望は、第1志望と同じ類（第1類・第2類・第3類）の学科からだけ選べます。</p></section>"
)

JIKAN_T = tbl(
    ["学部・学域", "2月25日（木）", "2月26日（金）"], [36, 40, 24],
    [[td("現代システム 知識情報システム学類・学域（英・数型）"), td("外国語（100分）"),
      td("数学（120分）")],
     [td("現代システム 環境社会・心理・学域（英・国型）"), td("国語（90分）・外国語（100分）"),
      td("—")],
     [td("現代システム 環境社会・心理・学域（理・数型）"), td("理科（90分）"), td("数学（90分）")],
     [td("現代システム 教育福祉・学域（英・小論型）"), td("小論文（120分）・外国語（100分）"),
      td("—")],
     [td("文学部"), td("国語（120分）・外国語（100分）"), td("—")],
     [td("法学部"), td("国語（90分）・外国語（100分）"), td("—")],
     [td("経済学部・商学部"), td("国語（90分）・外国語（100分）"), td("数学（90分）")],
     [td("理学部"), td("理科（150分）・外国語（100分）"), td("数学（120分）")],
     [td("工学部・農学部・獣医学部"), td("理科（150分）・外国語（100分）"), td("数学（120分）")],
     [td("医学部 医学科"), td("理科（150分）・外国語（100分）"), td("数学（120分）・面接")],
     [td("医学部 リハビリテーション学科"), td("面接・外国語（100分）"), td("面接")],
     [td("看護学部"), td("国語（90分）・外国語（100分）"), td("数学（90分）")],
     [td("生活科学部 食栄養学科"), td("理科（90分）・外国語（100分）"), td("数学（90分）")],
     [td("生活科学部 居住環境学科"), td("外国語（100分）"), td("数学（90分）")],
     [td("生活科学部 人間福祉学科"), td("国語（90分）・外国語（100分）"), td("数学（90分）")]],
    "2027年度 前期日程の個別学力検査等の時間割（学生募集要項 p.30〜31）")

JIKAN = (
    '<section id="jikan"><h2>個別学力検査は、2月25日と26日に分かれる</h2>'
    "<p>前期日程の個別学力検査は、2月25日と26日の2日間です。初日は国語・理科・小論文・"
    "外国語、2日目は数学と外国語が中心で、医学部医学科の面接は26日に行われます。"
    "理学部・工学部・農学部・獣医学部は初日に理科150分と外国語、2日目に数学120分です。</p>"
    + JIKAN_T
    + "<p>看護学部と生活科学部の人間福祉学科は、国語と数学のどちらか1教科を"
    "出願時に選んで登録します。医学部リハビリテーション学科の面接は、"
    "外国語の前後どちらかの時間帯で、時間は受験票で通知されます。</p></section>"
)

KAKO_T = tbl(
    ["項目", "2027年度の内容"], [26, 74],
    [[td("出願期間", True), td("2027年1月25日（月）〜2月3日（水）必着。"
                        "Web登録は1月22日10時から")],
     [td("第1段階選抜", True), td("前期2月10日・中期2月17日・後期2月17日に発表。"
                          "医学部医学科は志願者数にかかわらず実施")],
     [td("2段階選抜の基準", True), td("志願者数が募集人員の6倍（学部・学域で異なる）を"
                            "超えた場合に実施することがある")],
     [td("複数学科志望", True), td("理学部の前期、工学部の前期・中期は第3志望まで。"
                          "中期は同じ類の学科から選ぶ")],
     [td("入学検定料", True), td("30,000円。別にWeb出願の手数料")],
     [td("入学料", True), td("大阪府民とその子282,000円、その他382,000円")],
     [td("授業料", True), td("年額535,800円（入学後に納付）。獣医学部は実験実習負担金"
                       "185,000円が別にかかる")],
     [td("追加合格", True), td("2027年3月28日（日）。入学手続完了者が定員を下回った場合")]],
    "2027年度 出願・選抜・費用の要点（学生募集要項 p.1・p.27〜30、入学者選抜要項 p.42）")

KAKO = (
    '<section id="kako"><h2>出願・2段階選抜・費用の要点</h2>'
    "<p>出願は1月25日から2月3日必着で、Web登録は1月22日10時から始められます。"
    "出願書類は簡易書留で郵送し、2月1日以前の発信局消印があれば期間後の到着も"
    "受理されます。入学検定料は30,000円です。</p>"
    + KAKO_T
    + "<p>医学部医学科を除く学部・学域では、志願者数が募集人員の6倍などを超えた場合に"
    "2段階選抜を実施することがあります。第1段階の基準は年度によって変わります。</p></section>"
)

TOKUBETSU_T = tbl(
    ["選抜", "募集人員", "主な要件・日程"], [26, 22, 52],
    [[td("総合型選抜"), td("20人", True),
      td("教育福祉学類6人・海洋システム工学科5人・都市学科4人・医学科5人。"
         "出願9月、選考10〜11月、発表11月〜翌年2月")],
     [td("学校推薦型選抜"), td("364人", True),
      td("学部・学域ごとに評定4.0以上と教科平均4.2以上を組み合わせる。"
         "経済学部は英語重点38人・数学重点22人、商学部は英語重点25人・数学重点15人")],
     [td("学校推薦型選抜〈指定校〉"), td("17人", True),
      td("建築学科・食栄養学科など、本学が指定する高校等のみ")],
     [td("学校推薦型選抜〈商業科等対象〉"), td("8人", True),
      td("商業に関する科目を20単位以上修得。簿記2級・情報処理1級などの資格")],
     [td("専門学科・総合学科卒業生特別選抜"), td("6人", True),
      td("商学部。商業科目20単位以上と簿記・情報処理の資格、共通テスト")],
     [td("国際バカロレア特別選抜"), td("5人", True),
      td("IBフルディプロマ。言語Aを日本語で履修し成績4以上")],
     [td("産業動物獣医師地域枠・SSH・ユネスコスクール・帰国生徒・社会人・私費留学生"), td("若干名"),
      td("獣医学部・理学部・工学部など。募集要項で要件を確認")]],
    "2027年度 特別選抜の募集人員（学生募集要項 p.18〜19、入学者選抜要項 p.22〜34）")

TOKUBETSU = (
    '<section id="tokubetsu"><h2>総合型20人・学校推薦型364人。評定と英語が要件になる</h2>'
    "<p>一般選抜のほかに、総合型選抜・学校推薦型選抜・専門学科卒業生特別選抜・"
    "国際バカロレア特別選抜などがあります。総合型は20人で、教育福祉学類・"
    "海洋システム工学科・都市学科・医学部医学科に限られます。</p>"
    + TOKUBETSU_T
    + "<h3>学校推薦型は、全体4.0と教科平均4.2の組み合わせ</h3>"
    "<p>学校推薦型の多くは、調査書の全体の学習成績4.0以上に加えて、"
    "外国語と国語・数学などの3教科の平均4.2以上を求めます。"
    "現代システム科学域の心理学類は英検2級以上が出願要件で、2027年度から"
    "大学入学共通テストの成績も選考に入ります。知識情報システム学類は"
    "文系型・理系型に分かれ、文系型は面接を廃止して共通テストと書類で判定します。</p>"
    "<p>学校推薦型の合格者は、辞退の許可がない限り前期日程を受験しても合格者となりません。"
    "出願前に、一般選抜との関係を確認してください。</p></section>"
)

METHOD = (
    '<section id="method"><h2>黒田塾の大阪公立大学対策は、学部の満点と比率から配分する</h2>'
    + cards([
        ("学部・学域の満点を、最初に1枚にまとめる",
         "810点の心理学類と1,575点の医学科では、同じ10点の重さが違います。"
         "志望学部の満点と共通テスト・個別の比率を1枚に書き、科目ごとの目標点を置きます。"),
        ("共通テストと個別の比率で、時間の配分を変える",
         "看護学部は共通テストが約70％、法学部は約61％です。文学部・理学部・農学部は"
         "個別試験の比重が高く、12月から記述の答案を書く時間を増やします。"),
        ("後期・中期は、個別試験の中身から決める",
         "文学部と法学部の後期は小論文、理学部は数学・理科・外国語・口述、"
         "経済学部と商学部は個別試験なしです。中期は工学部だけで、理科・数学・外国語の"
         "3科目を3月8日に解きます。"),
        ("理学部・工学部の第3志望は、理科の科目で決まる",
         "第3志望まで出せても、物理学科・化学科の指定科目を受験していないと"
         "合否判定の対象になりません。出願前に、第1志望から第3志望までの理科の科目を"
         "並べて確かめます。"),
        ("小論文・面接は、学部の配点から逆算する",
         "法学部の後期は小論文300点、文学部は400点、看護学部の後期は面接50点です。"
         "配点の大きい学部は11月から、小さい学部は共通テストの後に集中して仕上げます。"),
    ])
    + "<p>黒田塾は教室を持たないオンライン専業で、答案は撮影して共有し、"
    "添削と面談はオンラインで完結します。通話が苦手な場合はテキストのみでも進められます。"
    "単発の答案添削は1回3,000円から、スポット相談は60分12,000円で受けられます。</p></section>"
)

FLOW_T = tbl(
    ["段階", "主な目的", "終了条件の例"], [16, 44, 40],
    [[td("診断", True), td("志望学部の満点・比率・日程を確定する"),
      td("配点を1枚に整理し、科目ごとの目標点を書ける")],
     [td("土台", True), td("共通テストの指定科目を、得点できる状態にする"),
      td("2段階選抜の基準を超える得点が安定する")],
     [td("記述", True), td("個別学力検査の答案を、時間内に書き切る"),
      td("国語90分・数学120分・理科150分で見直しまで終わる")],
     [td("詰め", True), td("小論文・面接・出願書類を仕上げる"),
      td("小論文1本と面接の想定問答が、当日までに完成する")]],
    "大阪公立大学対策の進め方（黒田塾）")

FLOW = ('<section id="flow"><h2>対策の進め方</h2>'
        "<p>学部を決めずに勉強を始めると、共通テストと個別試験の配分が決まりません。"
        "診断で配点を1枚に整理してから、土台・記述・詰めの順に進めます。</p>"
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
    ("大阪公立大学の2027年度一般選抜は、何学部で何名を募集しますか？",
     "12学部・学域で、入学定員は2,853人です。一般選抜は前期日程1,728人・"
     "後期日程270人・公立大学中期日程437人に分かれ、中期は工学部だけで募集します。"
     "ほかに総合型20人・学校推薦型364人・指定校17人などの特別選抜があります。"),
    ("前期日程の満点は、学部によってどれくらい違いますか？",
     "810点から1,575点まで開きます。心理学類の英・国型と理・数型が810点、"
     "生活科学部の居住環境学科と人間福祉学科が825点、文学部が875点、"
     "工学部が1,220点、法学部と獣医学部が1,550点、医学部医学科が1,575点です。"),
    ("共通テストの比率が高い学部はどこですか？",
     "看護学部が1,350点のうち950点（約70％）、法学部が1,550点のうち950点（約61％）、"
     "生活科学部の食栄養学科が975点のうち525点（約54％）です。"
     "一方、農学部は1,075点のうち475点、理学部は975点のうち475点で、"
     "個別学力検査の比重が高くなります。"),
    ("公立大学中期日程は、どの学部が実施しますか？",
     "工学部だけです。3月8日に理科120分・数学120分・外国語60分を解き、"
     "共通テスト310点＋個別600点の910点で判定します。募集人員は437人で、"
     "前期の273人を上回ります。会場は中百舌鳥・杉本の両キャンパスと名古屋試験場です。"),
    ("後期日程で、個別試験がない学部はありますか？",
     "経済学部（高得点選抜・ユニーク選抜とも）、商学部、農学部の緑地環境科学科です。"
     "経済学部のユニーク選抜は調査書・自己推薦書・特別活動要覧などの書類で判定します。"
     "これらの学部は後期の試験日に来学する必要がありません。"),
    ("理学部と工学部の第3志望は、どう扱われますか？",
     "理学部の前期と工学部の前期・中期では、出願時に第3志望まで学科を選べます。"
     "ただし、物理学科と化学科は理科の指定科目があり、第1志望の指定科目を受験しないと"
     "第2・第3志望を含めて合否判定の対象になりません。工学部の中期は、"
     "第1志望と同じ類（第1類・第2類・第3類）の学科からしか選べません。"),
    ("医学部医学科の前期は、何点満点ですか？",
     "1,575点です。共通テスト6教科8科目675点と、個別学力検査900点"
     "（理科300点・数学300点・外国語300点）の合計で、面接は2月26日に行われますが"
     "配点はありません。医学科は志願者数にかかわらず2段階選抜を実施するため、"
     "共通テストの得点で第1段階を通過する必要があります。"),
    ("個別学力検査の科目と時間を教えてください。",
     "前期は2月25日に国語・理科・小論文・外国語、26日に数学と外国語を行います。"
     "理学部・工学部・農学部・獣医学部は初日に理科150分・外国語100分、"
     "2日目に数学120分です。文学部は国語120分、法学部は国語90分、"
     "工学部の中期は理科120分・数学120分・外国語60分です。"),
    ("入学検定料と学費はいくらですか？",
     "入学検定料は30,000円で、別にWeb出願の手数料がかかります。入学料は"
     "大阪府民とその子が282,000円、その他が382,000円、授業料は年額535,800円です。"
     "獣医学部は実験機器・実習充実負担金185,000円が年額で別にかかります。"),
    ("総合型選抜は、どの学部で実施しますか？",
     "総合型は20人で、教育福祉学類6人・海洋システム工学科5人・都市学科4人・"
     "医学部医学科5人です。出願は9月、選考は10月から11月、合格発表は11月から"
     "翌年2月にかけて行われます。工学部の都市学科は、志願者が募集人員の2倍を"
     "超えた場合、出願書類による選考を先に行うことがあります。"),
    ("学校推薦型選抜は、どんな基準ですか？",
     "364人を募集し、学部・学域ごとに調査書の全体の学習成績4.0以上と、"
     "外国語・国語・数学などの3教科平均4.2以上を組み合わせます。"
     "経済学部は英語重点38人・数学重点22人、商学部は英語重点25人・数学重点15人です。"
     "心理学類は英検2級以上が出願要件で、2027年度から共通テストの成績も選考に入ります。"),
    ("オンラインだけでも大阪公立大学の対策はできますか？",
     "できます。黒田塾は教室を持たないオンライン専業で、全国47都道府県から"
     "同じ料金・同じ内容で受講できます。答案は撮影して共有し、添削はオンラインで"
     "完結します。理科は共通テストのレベルまでを対象とし、大学2次レベルの理科は"
     "分担を決めて進めます。"),
]

MAIN = (
    '<main class="detail" id="main-content">'
    '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
    '<li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li>'
    '<li aria-current="page">大阪公立大学専門対策</li></ol></nav>'
    f"<h1>{H1}</h1>"
    + BYLINE
    + INTRO
    + '<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong>'
    "<p>大阪公立大学の志望学部の満点・比率と現在の答案を並べ、"
    "前期・中期・後期の受け方を決めます。"
    "面談実施後、希望者に90日学習ロードマップ設計キットを進呈します。</p>"
    '<a class="btn btn-dark" href="/contact/?topic=specialty-osaka-kouritsu-strategy'
    '&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>'
    + NOTE
    + toc([("issues", "課題"), ("outline2027", "募集人員の全体"),
           ("boshu", "学部・学域別の募集人員"), ("zenki", "前期日程の配点"),
           ("kouki", "後期・中期の配点"), ("jikan", "試験の時間割"),
           ("kako", "出願・2段階選抜・費用"), ("tokubetsu", "総合型・学校推薦型"),
           ("method", "黒田塾の対策"), ("flow", "対策の進め方"),
           ("pricing-note", "料金"), ("faq", "よくある質問")])
    + ISSUES
    + OUTLINE
    + BOSHU_SEC
    + ZENKI
    + KOUKI
    + JIKAN
    + KAKO
    + TOKUBETSU
    + METHOD
    + FLOW
    + PRICING
    + '<section id="faq"><h2>大阪公立大学の対策についてよくある質問</h2>'
    + R.details(FAQ)
    + "</section>"
    + '<section id="sources"><h2>出典</h2><ul>'
    + f'<li><a href="{BOSHU}" rel="noopener" target="_blank">'
      "大阪公立大学「2027年度 学生募集要項（一般選抜）」</a></li>"
    + f'<li><a href="{SENBATSU}" rel="noopener" target="_blank">'
      "大阪公立大学「2027年度 入学者選抜要項」</a></li>"
    + f'<li><a href="{NYUSHI}" rel="noopener" target="_blank">'
      "大阪公立大学「入試情報」</a></li>"
    + f'<li><a href="{RINJI}" rel="noopener" target="_blank">'
      "大阪公立大学「受験生の方へのお知らせ（臨時お知らせサイト）」</a></li>"
    + "</ul><p>本ページは、上の一次情報のうち募集人員・配点・日程・出願要件だけを"
    "転記しています。合格最低点・得点率・倍率は掲載していません。"
    "2026年11月時点で本学の通常サイトはシステム障害のため閲覧できず、"
    "要項は臨時お知らせサイトのPDFで確認しました。年度で変わるため、"
    "出願の前に必ず学生募集要項で確認してください。</p></section>"
    + '<nav aria-label="関連ページ" class="jump-links">'
    '<a href="/specialty/">大学受験の専門対策トップ</a>'
    '<a href="/specialty/kokkouritsu/">国公立専門対策</a>'
    '<a href="/specialty/osaka/">大阪大学専門対策</a>'
    '<a href="/specialty/kansai/">関西大学の専門対策</a>'
    '<a href="/specialty/kyotsu-test/">共通テスト専門対策</a></nav>'
    '<p class="editor-note"><a href="/about/#editorial-policy">'
    "教材の編集方針・誤りの連絡窓口</a></p>"
    '<section id="related-specialty-links"><h2>あわせて確認したい専門対策</h2>'
    "<p>関西の国公立と私大の併願先もあわせてご覧ください。"
    '<a href="/specialty/osaka/">大阪大学専門対策。前期日程の配点から、'
    "文系5学部の答案を仕上げる。</a>・"
    '<a href="/specialty/kobe/">神戸大学専門対策。共通テストと二次の配点を、'
    "学部ごとに確かめる。</a>・"
    '<a href="/specialty/kyodai/">京都大学専門対策。前期日程の記述を、'
    "学部ごとの配点から組み立てる。</a>・"
    '<a href="/specialty/kansai/">関西大学の専門対策。私大の併願を、'
    "日程から組み立てる。</a>・"
    '<a href="/specialty/kokkouritsu/">国公立専門対策。共通テストと二次の配点から、'
    "逆算して仕上げる。</a>・"
    '<a href="/specialty/sugaku/">数学専門対策。計算・方針・答案を分けて、'
    "自力で解ける形へ。</a></p></section>"
    "</main>"
)


def build_graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            new.append(speakable_webpage(
                node(base, "WebPage"), path=OMU, title=TITLE, desc=DESC,
                published=TODAY,
                extra={"about": {"@id": SITE + OMU + "#service"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + OMU + "#faq"}))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), OMU, FAQ))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), OMU, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("大阪公立大学専門対策", SITE + OMU),
            ]))
        elif t == "Service":
            s = node(base, "Service")
            s.update({
                "@id": SITE + OMU + "#service",
                "name": TITLE,
                "url": SITE + OMU,
                "description": DESC,
                "dateModified": TODAY,
                "serviceType": "大阪公立大学の大学受験対策",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + OMU,
                    "serviceLocation": {"@type": "VirtualLocation",
                                        "url": SITE + OMU},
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
    '<article class="r9-card"><h3><a href="/specialty/osaka-kouritsu/">'
    "大阪公立大学専門対策</a></h3><p>12学部・学域の募集人員と前期・後期・"
    "公立大学中期の配点。共通テストの比率、理学部・工学部の第3志望、"
    "総合型20人と学校推薦型364人を2027年度要項で整理します。</p></article>"
)


def add_card(raw: str) -> str:
    if '<a href="/specialty/osaka-kouritsu/">' in raw:
        m = re.search(r'<article class="r9-card"><h3><a href="/specialty/osaka-kouritsu/">'
                      r'.*?</article>', raw, re.S)
        if m and m.group(0) != CARD:
            return raw[:m.start()] + CARD + raw[m.end():]
        return raw
    anchor = '<article class="r9-card"><h3><a href="/specialty/ochanomizu/">'
    if anchor not in raw:
        raise SystemExit("specialty ochanomizu card anchor not found")
    return raw.replace(anchor, CARD + anchor, 1)


def add_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for n in data.get("@graph", []):
        if n.get("@type") == "ItemList" and str(n.get("@id", "")).endswith("#itemlist"):
            items = n["itemListElement"]
            url = SITE + OMU
            if url in {it.get("url") for it in items}:
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": url, "name": "大阪公立大学の専門対策"})
            for i, it in enumerate(items, 1):
                it["position"] = i
            n["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_sitemap(raw: str) -> str:
    new = '<li><a href="/specialty/osaka-kouritsu/">大阪公立大学専門対策</a></li>'
    if new in raw:
        return raw
    anchor = '<li><a href="/specialty/osaka/">大阪大学専門対策</a></li>'
    if anchor not in raw:
        raise SystemExit("site-map osaka anchor not found")
    return raw.replace(anchor, anchor + new, 1)


def add_kokkouritsu_link(raw: str) -> str:
    if 'href="/specialty/osaka-kouritsu/"' in raw:
        return raw
    anchor = ('<a href="/specialty/saitama/">埼玉大学専門対策。'
              "共通テストと二次の配分から、科目ごとの目標点を逆算する。</a>")
    if anchor not in raw:
        raise SystemExit("kokkouritsu related anchor not found")
    return raw.replace(
        anchor,
        anchor + '・<a href="/specialty/osaka-kouritsu/">大阪公立大学専門対策。'
        "12学部・学域の配点と、中期日程の工学部を確認する。</a>",
        1)


def add_osaka_link(raw: str) -> str:
    if 'href="/specialty/osaka-kouritsu/"' in raw:
        return raw
    anchor = '<a href="/specialty/kobe/">神戸大学専門対策</a>'
    if anchor not in raw:
        raise SystemExit("osaka page kobe link not found")
    return raw.replace(
        anchor,
        anchor + '・<a href="/specialty/osaka-kouritsu/">大阪公立大学専門対策</a>',
        1)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 120, len(DESC)
    assert len(FAQ) == 12, len(FAQ)

    html = page(
        SPECIALTY_TEMPLATE,
        title=TITLE, desc=DESC, path=OMU,
        og_type="website", og_image=SITE + "/og/university-exam.png",
        build_graph=build_graph,
        main_html=MAIN, slug="specialty-osaka-kouritsu", published=TODAY,
        cta_old="specialty-meiji", cta_new="specialty-osaka-kouritsu",
    )

    path = PUBLIC / OMU.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    html = R27.apply_page(path, html, OMU)
    html = R28.apply_page(path, html, OMU)
    if args.check:
        print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        path.write_text(html, encoding="utf-8")
        print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")

    edits = [
        ("specialty/index.html", add_card),
        ("specialty/index.html", add_itemlist),
        ("site-map/index.html", add_sitemap),
        ("specialty/kokkouritsu/index.html", add_kokkouritsu_link),
        ("specialty/osaka/index.html", add_osaka_link),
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
