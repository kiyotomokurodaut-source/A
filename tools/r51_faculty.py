#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r51（2026-11-29）第29弾: 早慶の学部別ページに2027年度の公式要項を反映し、
/specialty/keio/ のタイトル・説明を検索意図（答案添削・小論文・オンライン個別指導）
に合わせて直す。

    python3 tools/r51_faculty.py           # 適用
    python3 tools/r51_faculty.py --check   # 変更の有無だけ確認

一次情報:

* 早稲田大学「2027年度 一般選抜・大学入学共通テスト利用入試 入学試験要項」
  （https://admission.waseda.jp/youkou/waseda-2027.pdf・2026年公表）
* 慶應義塾大学「2027年度 一般選抜要項」
  （https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf・2026年11月6日公開）
* 慶應義塾大学経済学部「2027年度以降の『経済学部一般選抜』の試験科目変更等について」
  （https://www.keio.ac.jp/ja/admissions/faculty/news/20241206-01/・2024年12月6日）

やること:

1. /specialty/waseda-seikei/・/specialty/waseda-hogaku/・/specialty/keio-keizai/・
   /specialty/keio-sfc/ に <section id="exam2027"> を足す（募集人員・配点・日程・
   科目の選び方・採点の方法）。目次とFAQ（各2問）も同じ内容にそろえる。
2. /specialty/keio/ の title・description を「答案添削」「小論文」
   「オンライン個別指導」の語を含む形に差し替え、小論文の配点差の誤り（3倍→2倍）を
   直し、経済学部の小論文休止を追記する。
3. 数値は要項の表から転記したものだけを書き、合格最低点・得点率は書かない。
   合格実績は他大学と同じ標準表記のまま触れない。

何度実行しても同じ結果になる（id="exam2027" があれば本文は足さない）。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-11-29"

W_SEIKEI = "specialty/waseda-seikei/index.html"
W_HOGAKU = "specialty/waseda-hogaku/index.html"
K_KEIZAI = "specialty/keio-keizai/index.html"
K_SFC = "specialty/keio-sfc/index.html"
KEIO = "specialty/keio/index.html"

KEIO_TITLE = "慶應義塾大学の答案添削・小論文｜オンライン個別指導｜黒田塾"
KEIO_DESC = (
    "慶應義塾大学の小論文と答案添削をオンラインで。文学部・法学部の小論文は100点、"
    "SFCは200点で総点の半分を占めます。2027年度の学部別の配点と科目から計画を組み、"
    "答案1通3,000円から添削します。"
)


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str | None = None) -> str:
    assert sum(widths) == 100, sum(widths)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    cap = f"<caption>{caption}</caption>" if caption else ""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(c for c in cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">{cap}'
            f"<colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


# --------------------------------------------------------------------------- #
# 早稲田大学 政治経済学部（2027年度 入学試験要項 p.11）
# --------------------------------------------------------------------------- #
WS_T1 = tbl(["項目", "2027年度の内容"],
            [22, 78],
            [[td("募集人員", True), td("政治学科100人、経済学科140人、国際政治経済学科60人（学部合計300人）。学科の併願はできません。")],
             [td("大学入学共通テスト", True), td("3〜4教科4科目・配点合計100点。必須3教科3科目（国語・数学Ⅰ,A・英語）が各25点、選択1教科1科目が25点です。")],
             [td("本学で課す試験", True), td("総合問題（120分／100点）。2月20日（土）13:00〜15:00です。")],
             [td("合否判定", True), td("大学入学共通テストの得点（100点）と総合問題の得点（100点）を合算した200点で判定します。")],
             [td("合格発表", True), td("2月28日（日）")],
             [td("入学手続", True), td("第1次が3月8日（月）、Web入力・書類郵送が3月12日（金）、第2次が3月24日（水）です。")]],
            "2027年度 政治経済学部 一般選抜（早稲田大学 入学試験要項）")

WS_SECTION = """<section id="exam2027"><h2>2027年度の募集人員・配点・日程（公式要項）</h2><p>ここからは、早稲田大学が公表した「2027年度 一般選抜・大学入学共通テスト利用入試 入学試験要項」の政治経済学部の記載だけを使います。出願期間は2027年1月6日（水）から1月19日（火）まで（消印有効）です。</p>__WT1__
<h3>共通テストの換算</h3><p>国語と英語は、それぞれ配点200点を25点に換算します。地歴・公民・数学・理科・情報は、それぞれ配点100点を25点に換算します。選択科目は、指定された範囲内で2科目以上受験している場合、最高得点の科目の成績を大学側が自動的に抽出して合否判定に使います。地歴・公民と理科は第1解答科目が使われ、第2解答科目は使われません。</p>
<h3>英語は、大学入学共通テストで判定する</h3><p>政治経済学部の一般選抜では、英語の単独試験を課していません。英語力は大学入学共通テストの「英語」（リーディング100点・リスニング100点の合計200点を25点に換算）で判定し、本学で課すのは総合問題だけです。3教科型の学部のように「英語の長文を本学の試験で解く」形ではないため、共通テストの英語で落とすと、総合問題で取り返すしかありません。</p>
<h3>総合問題で問われること</h3><p>総合問題は、日英両言語による長文を読み解いたうえで解答する形式で、記述式の解答を含みます。英語4技能のうち「書く」能力を問う問題も設けられます。和文と英文の両方を読み、内容を踏まえて自分の言葉で書く力が、100点の中身です。</p>
<h3>学科の選び方</h3><p>政治学科・経済学科・国際政治経済学科の3学科は、出願の時点で1つを選び、併願はできません。学科によって募集人員が違い、経済学科が最も多くなっています。学科を決めずに対策を始めると、総合問題の対策は共通でも、出願後の変更ができないため、出願前に決めておく必要があります。</p></section>"""

WS_FAQ = [
    ("早稲田大学政治経済学部の2027年度の配点を教えてください。",
     "2027年度の一般選抜は、大学入学共通テスト（3〜4教科4科目・配点100点）と総合問題"
     "（120分・100点）の合計200点で判定します。共通テストは必須3教科3科目（国語・数学Ⅰ,A・"
     "英語）が各25点、選択1教科1科目が25点で、国語と英語は200点を25点に、地歴・公民・数学・"
     "理科・情報は100点を25点に換算します。募集人員は政治学科100人・経済学科140人・"
     "国際政治経済学科60人で、学科の併願はできません。"),
    ("政治経済学部は、英語の試験がありますか？",
     "2027年度の一般選抜では、英語の単独試験は課されません。英語は大学入学共通テストの"
     "「英語」の得点（リーディング100点・リスニング100点の合計200点を25点に換算）で判定し、"
     "本学で課すのは日英両言語の長文を読む総合問題（120分・100点）だけです。"
     "共通テストの英語で失点すると、総合問題で取り返す設計になります。"),
]

# --------------------------------------------------------------------------- #
# 早稲田大学 法学部（2027年度 入学試験要項 p.11）
# --------------------------------------------------------------------------- #
WH_T1 = tbl(["項目", "2027年度の内容"],
            [22, 78],
            [[td("募集人員", True), td("350人")],
             [td("外国語", True), td("90分／60点。①英語 ②ドイツ語 ③フランス語 ④中国語から1科目を選びます。")],
             [td("国語", True), td("90分／50点")],
             [td("地歴・公民または数学", True), td("60分／40点。①世界史 ②日本史 ③政治・経済 ④数学から1科目を選びます。")],
             [td("合否判定", True), td("3教科の合計150点で判定します。")],
             [td("試験日・合格発表", True), td("2月15日（月）／2月24日（水）")],
             [td("入学手続", True), td("第1次が3月4日（木）、Web入力・書類郵送が3月12日（金）、第2次が3月24日（水）です。")]],
            "2027年度 法学部 一般選抜（早稲田大学 入学試験要項）")

WH_SECTION = """<section id="exam2027"><h2>2027年度の募集人員・配点・日程（公式要項）</h2><p>ここからは、早稲田大学が公表した「2027年度 一般選抜・大学入学共通テスト利用入試 入学試験要項」の法学部の記載だけを使います。募集人員は350人、出願期間は2027年1月6日（水）から1月19日（火）まで（消印有効）です。</p>__WT1__
<h3>外国語は、選ぶ言語で判定の方法が変わる</h3><p>外国語は①英語②ドイツ語③フランス語④中国語から1科目を選びます。②〜④を選ぶ受験者は、大学入学共通テストの当該科目を受験し、その得点（200点満点）を法学部の配点60点に調整して利用します。英語を選ぶ場合は本学の試験（90分）で判定します。出願後に受験科目を変えることはできません。</p>
<h3>地歴・公民と数学の選び方</h3><p>地歴・公民または数学は、①世界史②日本史③政治・経済④数学から1科目です。数学を選ぶ受験者は、大学入学共通テストの「数学Ⅰ，数学A」と「数学Ⅱ，数学B，数学C」を受験し、その合計（200点満点）を40点に調整して利用します。世界史・日本史・政治・経済を選ぶ場合は、本学の試験（60分）で判定します。</p>
<h3>試験当日の時間割</h3><p>1時限は10:00〜11:30の外国語、2時限は13:00〜14:30の国語、3時限は15:30〜16:30の地歴・公民です。英語以外の外国語を選んだ受験者は第2時限からの受験となり、12:00から入場が認められます。数学を選んだ受験者は第2時限までの受験で、第2時限の終了後に退場します。同じ法学部でも、選んだ科目で受験する時限が変わります。</p>
<h3>合格発表と手続</h3><p>合格発表は2月24日（水）です。入学手続は第1次が3月4日（木）、Web入力・書類郵送が3月12日（金）、第2次が3月24日（水）です。政治経済学部（2月20日・発表2月28日）とは日程が違うため、併願する場合は両方の予定を並べてください。</p></section>"""

WH_FAQ = [
    ("早稲田大学法学部の2027年度の配点を教えてください。",
     "2027年度の一般選抜は、外国語90分60点・国語90分50点・地歴・公民または数学60分40点の"
     "3教科150点で判定します。外国語は①英語②ドイツ語③フランス語④中国語から1科目、"
     "地歴・公民または数学は①世界史②日本史③政治・経済④数学から1科目を選びます。"
     "試験日は2月15日（月）、合格発表は2月24日（水）、募集人員は350人です。"),
    ("法学部の外国語は、英語以外でも受けられますか？",
     "ドイツ語・フランス語・中国語を選ぶことはできますが、その場合は大学入学共通テストの"
     "当該科目を受験し、その得点（200点満点）を60点に調整して利用します。本学の90分の試験で"
     "判定するのは英語を選んだ場合です。英語以外を選ぶと第2時限（13:00）からの受験になり、"
     "地歴・公民または数学の選択によっては第2時限までで終わります。"),
]

# --------------------------------------------------------------------------- #
# 慶應義塾大学 経済学部（2027年度 一般選抜要項 p.9・2024年12月6日公表資料）
# --------------------------------------------------------------------------- #
KK_T1 = tbl(["項目", "2027年度の内容"],
            [22, 78],
            [[td("募集人員", True), td("A方式400人、B方式200人（経済学科）")],
             [td("外国語", True), td("100分／200点。英語（英語コミュニケーションⅠ・Ⅱ・Ⅲ、論理・表現Ⅰ・Ⅱ・Ⅲ）")],
             [td("A方式の2科目目", True), td("数学（100分／200点）。数学Ⅰ・Ⅱ・A・B・C")],
             [td("B方式の2科目目", True), td("地理歴史（100分／200点）。世界史か日本史から1科目（1500年以降が中心）")],
             [td("小論文", True), td("2027年度の一般選抜から課しません（休止）")],
             [td("試験日・合格発表", True), td("2月13日（土）／2月25日（木）")],
             [td("出願登録", True), td("2026年12月24日（木）10:00〜2027年1月18日（月）17:00")]],
            "2027年度 経済学部 一般選抜（慶應義塾大学 一般選抜要項）")

KK_SECTION = """<section id="exam2027"><h2>2027年度の募集人員・配点・日程（公式要項）</h2><p>ここからは、慶應義塾大学が公表した「2027年度 一般選抜要項」（2026年11月6日公開）と、経済学部の「2027年度以降の『経済学部一般選抜』の試験科目変更等について」（2024年12月6日公表）の記載だけを使います。</p>__KT1__
<h3>2027年度から、小論文が休止になった</h3><p>経済学部は、2027年度の一般選抜から小論文を課さず、外国語（英語）と数学または地理歴史の2科目に変わります。同学部は2024年12月6日の公表資料で、1999年度に復活させた小論文を休止し、数学と地理歴史の試験時間・配点を拡大すると説明しています。小論文で測ろうとしてきた思考力・判断力・表現力は、英語や地理歴史の論述問題ではかると判断した、というのが公表された理由です。</p>
<h3>A方式とB方式で、入学後の履修タイプが変わる</h3><p>A方式は外国語と数学、B方式は外国語と地理歴史の2科目で、どちらも400点です。出願の時点で方式を選び、入学検定料の支払い後は変更できません。A方式を選ぶと履修タイプA（経済理論・数学先習型）、B方式を選ぶと履修タイプB（経済実態・歴史先習型）になり、入学後のカリキュラムが変わります。方式は「受けやすい科目」だけで決めず、入学後の学び方まで見て選んでください。</p>
<h3>採点は二段階で行われる</h3><p>A方式は、外国語の問題の一部と数学の問題の一部の合計点が一定の得点に達した受験生について、残りの問題を採点します。B方式は、外国語の問題の一部が一定の得点に達した受験生について、外国語の残りと地理歴史を採点します。最初に採点される部分は、問題冊子の表紙に明示されます。前半で足切りがある構造のため、時間配分は「前半を落とさない」ことを先に決めてください。</p>
<h3>数学の出題範囲</h3><p>数学は数学Ⅰ・Ⅱ・A・B・Cで、数学Ⅱの「微分・積分の考え」は一般の多項式を扱います。数学Bは「数列」、数学Cは「ベクトル」が出題範囲で、これらの範囲と応用が問われます。地理歴史は世界史か日本史から1科目を選び、いずれも1500年以降を中心に出題されます。</p></section>"""

KK_FAQ = [
    ("慶應義塾大学経済学部は、2027年度も小論文がありますか？",
     "2027年度の一般選抜から、小論文は課されません（休止）。外国語（英語・100分200点）と、"
     "A方式は数学（100分200点）、B方式は地理歴史（100分200点）の2科目400点で判定します。"
     "同学部は2024年12月6日の公表資料で、小論文を休止し、数学と地理歴史の試験時間と配点を"
     "拡大すると説明しています。募集人員はA方式400人・B方式200人、試験日は2月13日（土）です。"),
    ("経済学部のA方式とB方式は、どう違いますか？",
     "A方式は外国語と数学、B方式は外国語と地理歴史の2科目で、どちらも400点です。"
     "配点は同じですが、A方式は履修タイプA（経済理論・数学先習型）、B方式は履修タイプB"
     "（経済実態・歴史先習型）になり、入学後のカリキュラムが変わります。出願後の方式変更は"
     "認められていないため、科目の得意不得意だけでなく、入学後に学びたい内容から選んでください。"),
]

# --------------------------------------------------------------------------- #
# 慶應義塾大学 SFC（2027年度 一般選抜要項 p.15-16）
# --------------------------------------------------------------------------- #
KS_T1 = tbl(["項目", "2027年度の内容"],
            [22, 78],
            [[td("募集人員", True), td("総合政策学部225人、環境情報学部225人")],
             [td("第1時限", True), td("120分／200点（10:00〜12:00）。外国語、数学、外国語および数学、情報および数学の4通りから1つを選びます。")],
             [td("第2時限", True), td("小論文 120分／200点（13:20〜15:20）。選択した教科にかかわらず共通の問題です。")],
             [td("合否判定", True), td("第1時限200点と小論文200点の合計400点。選択教科の採点結果と小論文を組み合わせて最終判定します。")],
             [td("試験日", True), td("総合政策学部が2月17日（水）、環境情報学部が2月18日（木）")],
             [td("合格発表", True), td("2月25日（木）")]],
            "2027年度 SFC 一般選抜（慶應義塾大学 一般選抜要項）")

KS_SECTION = """<section id="exam2027"><h2>2027年度の募集人員・配点・日程（公式要項）</h2><p>ここからは、慶應義塾大学が公表した「2027年度 一般選抜要項」の総合政策学部・環境情報学部の記載だけを使います。</p>__KT1__
<h3>第1時限は、4通りから1つを選ぶ</h3><p>第1時限（120分・200点）は、「外国語」だけ、「数学」だけ、「外国語および数学」、「情報および数学」の4通りから1つを選びます。いずれも同一試験時間内に実施され、出願の時点で選んだ教科以外では受験できません。入学検定料の支払い後に変更することもできません。小論文はいずれの組み合わせでも共通の問題です。</p>
<h3>数学の出題範囲は、学部と選択の組み合わせで変わる</h3><p>総合政策学部の数学は数学Ⅰ・Ⅱ・A・Bで、数学Aからは「図形の性質」「場合の数と確率」「数学と人間の活動」、数学Bからは「数列」「統計的な推測」が出題されます。環境情報学部の数学は数学Ⅲ・Cまで入り、数学Cからは「ベクトル」「平面上の曲線と複素数平面」も出ます。ただし環境情報学部で「情報および数学」「外国語および数学」を選ぶと、数学Ⅲと数学Cは出題範囲から除かれます。同じ「数学選択」でも、何を選ぶかで範囲が変わります。</p>
<h3>小論文は、選択教科にかかわらず共通問題</h3><p>小論文は120分・200点で、問いに対して自らの考えを論述する形式です。発想、論理的構成、表現を総合的に評価すると要項に書かれています。第1時限200点と合わせて400点になり、小論文が総点の半分を占めます。合否は、選択した教科の採点結果と小論文の採点結果を組み合わせて最終判定されます。</p>
<h3>学部の選び方</h3><p>総合政策学部と環境情報学部は、募集人員が各225人、配点も同じ400点です。試験日が2月17日（水）と2月18日（木）で分かれているため、両方を受験することはできます。出題の性格は学部で違うため、過去問は両方を見たうえで、第1時限の選択（外国語・数学・情報の組み合わせ）を決めてください。</p></section>"""

KS_FAQ = [
    ("慶應SFCの2027年度の配点と、第1時限の選び方を教えてください。",
     "第1時限（120分・200点）と小論文（120分・200点）の合計400点です。第1時限は"
     "「外国語」「数学」「外国語および数学」「情報および数学」の4通りから1つを選び、"
     "同一試験時間内に実施されます。小論文はどの組み合わせでも共通の問題です。"
     "募集人員は総合政策学部225人・環境情報学部225人、試験日は2月17日（水）と"
     "2月18日（木）、合格発表は2月25日（木）です。"),
    ("SFCの数学は、数学Ⅲまで必要ですか？",
     "環境情報学部の数学は数学Ⅲ・Cまでが出題範囲に入りますが、「情報および数学」"
     "または「外国語および数学」を選ぶと数学Ⅲと数学Cは範囲から除かれます。"
     "総合政策学部の数学は数学Ⅰ・Ⅱ・A・Bで、数学Ⅲは入りません。"
     "数学Aからは「図形の性質」「場合の数と確率」「数学と人間の活動」、数学Bからは"
     "「数列」「統計的な推測」が出題されます。出願時の選択で範囲が変わるため、"
     "先に第1時限の組み合わせを決めてください。"),
]


def faq_details(qa: tuple[str, str]) -> str:
    q, a = qa
    return f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'


def add_section(raw: str, section: str, anchor: str = '<section id="method">') -> str:
    if 'id="exam2027"' in raw:
        return raw
    if anchor not in raw:
        raise SystemExit(f"anchor not found: {anchor}")
    return raw.replace(anchor, section + anchor, 1)


def add_toc(raw: str, label: str = "2027年度の募集人員・配点") -> str:
    m = re.search(r'<nav aria-label="目次"[^>]*>.*?</nav>', raw, re.S)
    if not m:
        raise SystemExit("toc not found")
    if label in m.group(0):
        return raw
    block = m.group(0)
    li = f'<li><a href="#exam2027">{label}</a></li>'
    if '<li><a href="#method">' in block:
        new = block.replace('<li><a href="#method">', li + '<li><a href="#method">', 1)
    else:
        new = block.replace("</ul>", li + "</ul>", 1)
    return raw.replace(block, new, 1)


def add_faq(raw: str, qas: list[tuple[str, str]]) -> str:
    """FAQのdetailsを足し、FAQPage JSON-LD の mainEntity も同じ内容にそろえる。"""
    m = re.search(r'(<section id="faq">.*?)(</section>)', raw, re.S)
    if not m:
        raise SystemExit("faq section not found")
    body = m.group(1)
    for q, _a in qas:
        if f"<summary>{q}</summary>" in body:
            continue
        body = body + faq_details((q, _a))
    raw = raw[:m.start(1)] + body + raw[m.end(1):]

    sm = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not sm:
        raise SystemExit("jsonld not found")
    data = json.loads(sm.group(1))
    touched = False
    for node in data.get("@graph", []):
        if node.get("@type") == "FAQPage":
            ents = node.get("mainEntity") or []
            have = {e.get("name") for e in ents}
            for q, a in qas:
                if q in have:
                    continue
                ents.append({"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}})
                touched = True
            node["mainEntity"] = ents
    if not touched:
        return raw
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw[:sm.start(1)] + payload + raw[sm.end(1):]


def bump_dates(raw: str) -> str:
    m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not m:
        raise SystemExit("last-modified not found")
    prev = m.group(1)
    raw = raw.replace(m.group(0), f'<meta content="{TODAY}" name="last-modified"/>', 1)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev != TODAY:
        y, mo, d = (int(x) for x in TODAY.split("-"))
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">{y}年{mo}月{d}日</time>', raw)
    return raw


def retitle_keio(raw: str) -> str:
    """keio の title/description を、答案添削・小論文・オンライン個別指導の語でそろえる。"""
    raw = re.sub(r"<title>.*?</title>", f"<title>{KEIO_TITLE}</title>", raw, count=1, flags=re.S)
    raw = re.sub(r'<meta content="[^"]*" name="description"/>',
                 f'<meta content="{KEIO_DESC}" name="description"/>', raw, count=1)
    raw = re.sub(r'<meta content="[^"]*" property="og:title"/>',
                 f'<meta content="{KEIO_TITLE}" property="og:title"/>', raw, count=1)
    raw = re.sub(r'<meta content="[^"]*" property="og:description"/>',
                 f'<meta content="{KEIO_DESC}" property="og:description"/>', raw, count=1)
    raw = re.sub(r'<meta content="[^"]*" name="twitter:title"/>',
                 f'<meta content="{KEIO_TITLE}" name="twitter:title"/>', raw, count=1)
    raw = re.sub(r'<meta content="[^"]*" name="twitter:description"/>',
                 f'<meta content="{KEIO_DESC}" name="twitter:description"/>', raw, count=1)
    return raw


def fix_keio_shoronbun(raw: str) -> str:
    """小論文の配点差の誤り（3倍→2倍）を直し、経済学部の休止を追記する。"""
    raw = raw.replace("<h3>小論文の配点が、学部で3倍違う</h3>",
                      "<h3>小論文の配点が、学部で2倍違う</h3>", 1)
    old = ("同じ「慶應の小論文対策」でも、必要な練習量と時間は学部で変わります。</p>")
    new = ("同じ「慶應の小論文対策」でも、必要な練習量と時間は学部で変わります。"
           "2027年度から経済学部の小論文は休止され、外国語と数学または地理歴史の"
           "2科目（各200点・各100分）に変わります。</p>")
    if old in raw:
        raw = raw.replace(old, new, 1)
    return raw


def fix_keio_keizai(raw: str) -> str:
    """経済学部の小論文休止に合わせて、課題・対策カード・タイトルの記述をそろえる。"""
    raw = raw.replace("<h3>3. 小論文の準備が後回しになる</h3>",
                      "<h3>3. 数学と地理歴史のどちらで受けるかが決まらない</h3>", 1)
    raw = raw.replace(
        "小論文は配点科目でありながら、対策の開始が遅れがちです。経済に関する資料を読み、"
        "自分の立場を文章で示す練習は、短期間では身につきません。早い時期から少しずつ書き、"
        "添削と書き直しを繰り返す計画が必要です。",
        "2027年度から小論文が休止し、A方式は数学200点、B方式は地理歴史200点の勝負になります。"
        "数学は数学Ⅲまで範囲に入らず、地理歴史は1500年以降が中心です。どちらも論述式の答案が"
        "配点を持つため、方式を決めたらその科目の記述を早めに固める必要があります。", 1)
    raw = raw.replace("<h3>小論文の添削と書き直し</h3>",
                      "<h3>数学・地理歴史の記述の仕上げ</h3>", 1)
    raw = raw.replace(
        "資料の読み取りと立場の示し方を、添削と書き直しの反復で仕上げます。"
        "経済学部で求められる論の立て方に慣れていきます。",
        "数学は方針と計算の根拠、地理歴史は因果と年代の組み立てを、答案ごとに確認します。"
        "前半の足切りを越える答案を先に作り、そのうえで後半の論述を仕上げます。", 1)
    raw = raw.replace("代表の黒田清友が英語と第二科目、小論文までを一貫して見ます。",
                      "代表の黒田清友が英語と第二科目の答案までを一貫して見ます。", 1)
    raw = raw.replace("小論文そのものの固め方は", "小論文が必要な文学部・法学部・SFCの固め方は", 1)
    return raw


def retitle_keio_keizai(raw: str) -> str:
    title = "慶應義塾大学経済学部の大学受験対策｜英語と数学・地歴｜黒田塾"
    desc = (
        "慶應義塾大学経済学部は2027年度から小論文が休止し、英語と数学または地理歴史の"
        "2科目400点になりました。方式ごとの科目の選び方と、数学・地歴の記述答案の対策を"
        "まとめました。東大卒講師がオンラインで直接担当します。"
    )
    assert 15 <= len(title) <= 65 and 50 <= len(desc) <= 120, (len(title), len(desc))
    raw = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", raw, count=1, flags=re.S)
    for pat, val, tail in (
        (r'<meta content="[^"]*" name="description"/>', desc, ' name="description"/>'),
        (r'<meta content="[^"]*" property="og:title"/>', title, ' property="og:title"/>'),
        (r'<meta content="[^"]*" property="og:description"/>', desc, ' property="og:description"/>'),
        (r'<meta content="[^"]*" name="twitter:title"/>', title, ' name="twitter:title"/>'),
        (r'<meta content="[^"]*" name="twitter:description"/>', desc, ' name="twitter:description"/>'),
    ):
        raw = re.sub(pat, lambda _m, v=val, t=tail: f'<meta content="{v}"{t}', raw, count=1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 15 <= len(KEIO_TITLE) <= 65, len(KEIO_TITLE)
    assert 50 <= len(KEIO_DESC) <= 120, len(KEIO_DESC)

    changed = 0
    for rel, sec, qas in ((W_SEIKEI, WS_SECTION.replace("__WT1__", WS_T1), WS_FAQ),
                          (W_HOGAKU, WH_SECTION.replace("__WT1__", WH_T1), WH_FAQ),
                          (K_KEIZAI, KK_SECTION.replace("__KT1__", KK_T1), KK_FAQ),
                          (K_SFC, KS_SECTION.replace("__KT1__", KS_T1), KS_FAQ)):
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        new = add_section(raw, sec)
        new = add_toc(new)
        new = add_faq(new, qas)
        if rel == K_KEIZAI:
            new = retitle_keio_keizai(fix_keio_keizai(new))
        if new == raw:
            print(f"unchanged: {rel}")
            continue
        new = bump_dates(new)
        if args.check:
            print(f"would update: {rel}")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {rel}")
        changed += 1

    p = PUBLIC / KEIO
    raw = p.read_text(encoding="utf-8")
    new = fix_keio_shoronbun(raw)
    new = retitle_keio(new)
    if new != raw:
        new = bump_dates(new)
        if args.check:
            print(f"would update: {KEIO}")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {KEIO}")
        changed += 1
    else:
        print(f"unchanged: {KEIO}")
    print(f"changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
