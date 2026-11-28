#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r38（2026-11-29）第16弾: 小論文・総合型・推薦・高1高2の導線を実測で補強する。

    python3 tools/r38_sections.py           # 適用
    python3 tools/r38_sections.py --check   # 変更の有無だけ確認

対象と足すもの:

* /specialty/shoronbun/   単発添削3,000円・スポット相談12,000円の比較表、
                          添削の4段階（テーマ→構成→根拠→推敲）表、FAQ 2問、
                          「添削だけでも頼めますか」の回答を料金ページの範囲に合わせる
* /specialty/sogogata/    志望理由書1本から試す導線（比較表・代筆しない線引き）、FAQ 1問、
                          「志望理由書の添削だけでも」の回答を同じく合わせる
* /specialty/suisen/      小論文・書類の添削を単発で試す導線（比較表）、FAQ 1問
* /specialty/kou1-kou2/   高1・高2の年間の組み方表と、費用の入口（スポット相談・面談のみ・
                          年間一括）の表、FAQ 2問
* /study-guides/shibou-riyusho/  1本だけ添削に出すときの受け方（4段階の表）
* /study-guides/eigo-gaibu-kentei-nyushi/  2027年度実例表の直後にLINE導線（第15弾の申し送り）
* /study-guides/ と /site-map/  新ガイド「小論文の書き方」の項目

事実は公開済みの料金表（単発添削1答案3,000円・スポット相談60分12,000円・月額5プラン・
年間一括は12か月を10か月分・添削の回数）と、文部科学省「令和9年度大学入学者選抜実施要項」で
確認できる範囲だけを使う。確認していない割引・特典・日数は書かない。
何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-11-29"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"

NEW_GUIDE = "/study-guides/shoronbun-kakikata/"


def read(path: str) -> str:
    return (PUBLIC / path.lstrip("/") / "index.html").read_text(encoding="utf-8")


def write(path: str, text: str, check: bool) -> None:
    p = PUBLIC / path.lstrip("/") / "index.html"
    old = p.read_text(encoding="utf-8")
    if old == text:
        print(f"unchanged: {path}")
        return
    if check:
        print(f"would update: {path}")
        return
    p.write_text(text, encoding="utf-8")
    print(f"updated: {path}")


def touch_dates(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw, count=1)
    raw = re.sub(r'"dateModified": ?"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r"公開版 \d{4}-\d{2}-\d{2}", f"公開版 {TODAY}", raw, count=1)
    return raw


def insert_before(raw: str, anchor: str, chunk: str, path: str) -> str:
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit(f"{path}: anchor not found: {anchor[:60]}")
    return raw[:i] + chunk + raw[i:]


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str | None = None) -> str:
    assert len(head) == len(widths)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    cap = f"<caption>{caption}</caption>" if caption else ""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">{cap}'
            f"<colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def oa(text: str) -> str:
    return OA + quote(text)


# --------------------------------------------------------------------------- #
# 共通の表
# --------------------------------------------------------------------------- #
def menu_table(rows: list[list[str]]) -> str:
    return tbl(["入口", "料金（税込）", "向いている場面", "返ってくるもの"],
               [22, 18, 34, 26], rows)


SINGLE_ROWS = [
    [td("単発添削"), td("1答案 3,000円", True),
     td("まず1通を直して、指摘の質を確かめたい"), td("答案1通の添削と、次に直す点の指示")],
    [td("スポット相談"), td("60分 12,000円", True),
     td("答案と志望校を持ち込み、直近1か月の順番まで決めたい"), td("60分の相談（通話またはテキスト）と優先順位")],
]

SHORONBUN_MENU = menu_table(SINGLE_ROWS + [
    [td("面談のみ（月額）"), td("24,000円", True),
     td("計画と進捗の確認だけを続けたい（答案添削は含まない）"), td("週1回30分の面談と、計画の週次更新")],
    [td("面談＋授業（週1回）"), td("54,990円", True),
     td("型の指導から入り、毎週答案を書き直したい"), td("30分面談＋90分授業、答案添削は月4通まで")],
])

SOGOGATA_MENU = menu_table(SINGLE_ROWS + [
    [td("面談＋授業（週1回）"), td("54,990円", True),
     td("書類と面接を、一つの軸で仕上げたい"), td("30分面談＋90分授業、書類・答案の添削は月4通まで")],
])

SUISEN_MENU = menu_table(SINGLE_ROWS + [
    [td("面談＋授業（週1回）"), td("54,990円", True),
     td("評定の設計と小論文・面接を、並行して進めたい"), td("30分面談＋90分授業、答案添削は月4通まで")],
])

GRADING_ROWS = [
    [td("1. テーマ"), td("設問が何を問い、どの条件（字数・資料・立場）を課しているか"),
     td("問いを一文で言い換え、条件を余白に書き出す。ずれていれば書き出しから組み直す")],
    [td("2. 構成"), td("段落の役割と順序、字数の配分"),
     td("段落の最初の一文だけを並べ、流れが追えるかを確認する")],
    [td("3. 根拠"), td("主張を支える資料・具体例・数値が、問いに効いているか"),
     td("根拠のない主張に印を付け、資料か経験のどちらで支えるかを決める")],
    [td("4. 推敲"), td("一文の長さ、主語と述語の対応、接続詞、字数と表記"),
     td("声に出して読み、息継ぎできない文を分ける。字数を数える")],
]

GRADING_TABLE = tbl(["段階", "見ること", "直し方"], [14, 44, 42], GRADING_ROWS)


# --------------------------------------------------------------------------- #
# 1. /specialty/shoronbun/
# --------------------------------------------------------------------------- #
SHORONBUN = """<section id="single-menu"><h2>「まず1答案だけ」から始める｜単発添削3,000円とスポット相談12,000円</h2>
<p>小論文の対策は、いきなり毎週の授業を組むより、いま書いた1答案を一度見てもらうほうが早く進むことがあります。答案を撮影して送り、返ってきた指摘で「次に直す一点」を決めるところから始められます。志望校と選抜の方式が決まっていれば、1通の答案だけでも次の一手は決まります。</p>
__MENU__
<p>単発添削は1答案3,000円（税込）で、継続受講の契約は発生しません。科目は英語・数学・国語・社会・小論文です。スポット相談は60分12,000円（税込）で、通話でもテキストだけでも実施できます。単発添削は答案の受領前、スポット相談は実施日の前日まで、無料で取り消せます。</p>
<p>続けて見てほしい場合は、面談＋授業（週1回）の答案添削が月4通まで、週2回・週3回は回数無制限です。面談のみ（月額24,000円）は学習計画と進捗確認が中心で、答案添削は含みません。必要な分だけ単発添削を組み合わせることもできます。金額と含まれる範囲の正本は「<a href="/pricing/">料金・プラン</a>」です。</p>
</section>
<section id="grading-flow"><h2>添削は「テーマ→構成→根拠→推敲」の4段階で返す</h2>
<p>小論文の添削でよくあるのは、表現を直すだけで終わってしまうことです。一文ずつは整っても、設問の問いに答えていなければ点は動きません。黒田塾の添削は、答案を次の4つの順で見ます。前の段階がずれているときは、後の段階を直しても評価が動かないためです。</p>
__GRADING__
<p>返却のときは、4段階のうち「次の1通で直す段階」を1つに絞って伝えます。全部を一度に直そうとすると、次の答案で同じ指摘が戻ってくるためです。書き直した答案で同じ指摘が減っているかを、次の添削で確認します。書き方の手順そのものは「<a href="/study-guides/shoronbun-kakikata/">小論文の書き方（テーマ→構成→根拠→推敲の4段階）</a>」にまとめました。</p>
<p>添削は、本人の経験と一次情報をもとに、構成と論理を整える支援です。文章そのものを代わりに書く（代筆）ことはしません。総合型選抜では、文部科学省の実施要項で、志願者本人が記載する資料を評価に活用することが示されており、代わりに書かれた文章は面接の深掘りに耐えないためです。</p>
</section>
"""

SHORONBUN_QA = [
    ("1答案だけでも見てもらえますか？",
     "見てもらえます。単発添削は1答案3,000円（税込）で、継続受講の契約は不要です。科目は英語・数学・"
     "国語・社会・小論文です。答案は撮影して共有し、申込み時に合意した期日までに返します。"),
    ("添削は、どの順番で見てもらえますか？",
     "テーマ→構成→根拠→推敲の順に見ます。前の段階がずれている場合は、後の段階を直しても評価が動かないため、"
     "後の段階は後回しにします。返却のときに、次の1通で直す段階を1つに絞って伝えます。"),
]
SHORONBUN_FAQ_OLD = ("はい。面談のみの学習管理プランで、添削と計画の確認だけを担当する形も選べます。"
                     "頻度は選考までの期間に合わせて整理します。")
SHORONBUN_FAQ_NEW = ("はい。1通だけなら、単発添削（1答案3,000円・税込）で頼めます。継続して見てほしい場合は、"
                     "面談＋授業（週1回）の答案添削が月4通まで、週2回・週3回は回数無制限です。"
                     "面談のみ（月額24,000円）は計画と進捗確認が中心で、答案添削は含みません。"
                     "頻度は選考までの期間に合わせて整理します。")


# --------------------------------------------------------------------------- #
# 2. /specialty/sogogata/
# --------------------------------------------------------------------------- #
SOGOGATA = """<section id="single-menu"><h2>志望理由書1本から、添削を試す</h2>
<p>総合型選抜の準備は、書類の下書きが1本あるかどうかで進み方が変わります。完成した下書きは要りません。いま書けている範囲を持ってきて、どこが足りないかを分けるところから始めます。</p>
__MENU__
<p>単発添削は、小論文などの答案1通を添削して返す入口です（科目は英語・数学・国語・社会・小論文）。志望理由書・活動報告書などの書類は、面談＋授業（週1回）の添削（月4通まで）、または週2回・週3回の回数無制限の範囲で扱います。書類を1本だけ見たい場合は、単発添削の対象になるかを申込み時に確認します。</p>
<p>書類は、本人の経験と本人の言葉が前提です。経験そのものを創作したり、文章を代わりに書いたりはしません。総合型選抜では、文部科学省の令和9年度大学入学者選抜実施要項で、志願者本人が記載する資料（活動報告書・大学入学希望理由書・学修計画書など）を評価に活用することが示されています。本人が説明できる文章に仕上げることを優先します。書き方は「<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>」、小論文の手順は「<a href="/study-guides/shoronbun-kakikata/">小論文の書き方（4段階）</a>」にまとめました。</p>
</section>
"""

SOGOGATA_QA = [
    ("書類を1本だけ見てもらうことはできますか？",
     "志望理由書・活動報告書などの書類は、面談＋授業（週1回）の添削（月4通まで）、または週2回・週3回の"
     "回数無制限の範囲で扱います。1本だけ見たい場合は、単発添削（1答案3,000円・税込）の対象になるかを"
     "申込み時に確認します。面接の練習だけを先に始めることもできます。"),
]
SOGOGATA_FAQ_OLD = ("はい。面談のみの学習管理プランで書類の添削と計画だけを担当する形も選べます。"
                    "面接対策まで含めるかどうかは、選考の形式に合わせて診断で整理します。")
SOGOGATA_FAQ_NEW = ("志望理由書・活動報告書などの書類は、面談＋授業（週1回）の添削（月4通まで）、"
                    "または週2回・週3回の回数無制限の範囲で扱います。計画だけを任せる面談のみ"
                    "（月額24,000円）に添削は含みません。1本だけ見たい場合は、単発添削"
                    "（1答案3,000円・税込）の対象になるかを申込み時に確認します。"
                    "面接対策まで含めるかどうかは、選考の形式に合わせて診断で整理します。")


# --------------------------------------------------------------------------- #
# 3. /specialty/suisen/
# --------------------------------------------------------------------------- #
SUISEN = """<section id="single-menu"><h2>小論文・書類の添削だけを、単発で試す</h2>
<p>推薦の準備は、評定と選考対策を同時に進めるため、すべてを月額の授業でそろえる必要はありません。いま書いた小論文1通から始められます。校内選考や出願の時期が決まっている場合は、そこから逆算して必要な分だけを組みます。</p>
__MENU__
<p>単発添削は1答案3,000円（税込）で、継続受講の契約は発生しません。科目は英語・数学・国語・社会・小論文です。スポット相談は60分12,000円（税込）で、現在の評定と準備状況から、残り期間で何を優先するかを決めます。答案は撮影して共有し、添削は申込み時に合意した期日までに返します。</p>
</section>
"""

SUISEN_QA = [
    ("小論文の添削だけでも頼めますか？",
     "頼めます。単発添削は1答案3,000円（税込）で、継続受講の契約は不要です。科目は英語・数学・国語・社会・"
     "小論文です。志望理由書などの書類は、面談＋授業（週1回）の添削（月4通まで）または週2回・週3回の"
     "回数無制限の範囲で扱います。"),
    ("スポット相談（60分12,000円）では、何を決められますか？",
     "評定と選考の2軸で、残り期間の優先順位を決めます。校内選考と出願の時期、小論文・面接の準備、"
     "学科や共通テストの配分を並べ、次に手を付ける順番を1つに絞ります。通話が難しい場合は、"
     "テキストだけでも実施できます。"),
]


# --------------------------------------------------------------------------- #
# 4. /specialty/kou1-kou2/
# --------------------------------------------------------------------------- #
KOU12 = """<section id="early-start"><h2>高1・高2から始めるなら、年間の組み方から決める</h2>
<p>高1・高2の対策は、教材を増やすことではなく、学年ごとの役割を決めることから始まります。次の表は、高1の後半から高2の終わりまでの組み方の例です。学校の進度と部活の日程に合わせて入れ替えてください。</p>
__YEAR__
<p>この時期に決めておきたいのは、科目の順番だけではありません。定期テストの結果と探究活動の記録を残しておくと、高3で総合型選抜・学校推薦型選抜の選択肢を残せます。小論文や志望理由書の準備は高2の後半からでも間に合いますが、評定は後から動かせません。選抜ごとの準備は「<a href="/specialty/sogogata/">総合型選抜専門対策</a>」「<a href="/specialty/suisen/">学校推薦型専門対策</a>」にまとめました。</p>
<h3>費用の入口は、続ける期間で選ぶ</h3>
<p>高1・高2から始める場合、月額を1か月ずつ足していくより、続ける期間を先に決めたほうが総額を抑えられます。まず1回で年間の組み方を決めたい場合はスポット相談（60分12,000円）、毎月の計画を外部に置きたい場合は面談のみ（月額24,000円）、授業も必要な場合は面談＋授業（週1回54,990円〜）です。12か月前払いの年間一括は2か月分が無料になります（例：面談＋授業（週1回）は549,900円）。</p>
__COST__
<p>単発添削（1答案3,000円）は、小論文や記述の答案を1通だけ見たいときに使えます。金額と含まれる範囲の正本は「<a href="/pricing/">料金・プラン</a>」です。小論文の書き方は「<a href="/study-guides/shoronbun-kakikata/">小論文の書き方（テーマ→構成→根拠→推敲）</a>」にまとめました。</p>
</section>
"""

KOU12_YEAR = tbl(
    ["時期", "主目的", "やること", "決めること"],
    [16, 26, 34, 24],
    [
        [td("高1・2学期〜3学期"), td("英語と数学の土台を作る"),
         td("単語・文法の既習範囲、計算と典型問題の解き直し"), td("平日に固定できる学習の時刻")],
        [td("高2・1学期"), td("志望校の形式を知り、基準を持つ"),
         td("志望校・学部の出題形式を1年分の過去問で確認"), td("必要な科目と、固める順番")],
        [td("高2・2学期"), td("入試標準へ接続する"),
         td("英数国の演習量を増やし、記述答案を書き始める"), td("評定と受験勉強の比重")],
        [td("高2・3学期"), td("高3の計画に切り替える"),
         td("共通テスト形式に触れ、苦手単元を1つに絞る"), td("総合型・推薦を出すかどうか")],
    ],
    caption="高1後半から高2末までの組み方の例（学校の進度・部活の日程で前後する）",
)

KOU12_COST = tbl(
    ["入口", "料金（税込）", "向いている場面"],
    [26, 22, 52],
    [
        [td("スポット相談（60分）"), td("12,000円", True), td("1回で年間の組み方と科目の順番を決めたい")],
        [td("単発添削（1答案）"), td("3,000円", True), td("書いた答案を1通だけ見て、指摘の質を確かめたい")],
        [td("面談のみ（月額）"), td("24,000円", True), td("毎月の計画と進捗を外部に置きたい（授業なし）")],
        [td("面談＋授業（週1回）"), td("54,990円", True), td("説明と計画の両方が必要。添削は月4通まで")],
        [td("年間一括（12か月前払い）"), td("10か月分の額", True), td("高1・高2から続ける期間が決まっている（2か月分無料）")],
    ],
)

KOU12_QA = [
    ("高1から月額のプランにすると、年間でいくらですか？",
     "面談のみなら月額24,000円、授業も含む面談＋授業（週1回）なら月額54,990円です（いずれも税込・月4セット）。"
     "12か月前払いの年間一括は2か月分が無料になり、面談＋授業（週1回）は549,900円（税込）で12か月です。"
     "途中解約・休会の扱いは契約前に確認してください。"),
    ("高1・高2から、小論文や志望理由書の対策もできますか？",
     "できます。高2の後半から始めれば、総合型選抜・学校推薦型選抜に間に合います。ただし評定は後から動かせないため、"
     "定期テストの対策を優先し、小論文は単発添削（1答案3,000円）や面談の中で少しずつ進める形が現実的です。"),
]


# --------------------------------------------------------------------------- #
# 5. /study-guides/shibou-riyusho/
# --------------------------------------------------------------------------- #
SHIBOU = """<section id="single-grading"><h2>1本だけ添削に出すときの受け方</h2>
<p>志望理由書は、書き上げてから一度も第三者に見せずに出すと、自分では気づけないズレが残ります。「なぜこの大学か」が薄い、経験と学びたいことがつながっていない、抽象語に具体例が付いていない、といったズレです。どれも、書いた本人には見えにくいものです。</p>
<p>添削も、小論文と同じ順番で見ます。材料→構成→根拠→推敲の順です。前の段階がずれているときは、表現を直しても伝わりません。</p>
__GRADING__
<p>4段階のうち、材料（経験と大学情報）がそろっていない場合は、文章を直すより先に棚卸しをします。構成は4つのブロック（現在の関心→大学で学びたいこと→なぜこの大学か→入学後と将来）が並んでいるか、根拠はその大学でなければならない理由になっているか、推敲は声に出して読めるかを見ます。</p>
<p>まず1本だけ見たい場合は、単発添削（1答案3,000円・税込）の対象になるかを申込み時に確認します。継続して見る場合は、面談＋授業（週1回）の添削が月4通まで、週2回・週3回は回数無制限です。文章を代わりに書く（代筆）ことはしません。書類は本人の経験と本人の言葉が前提です。小論文の手順は「<a href="/study-guides/shoronbun-kakikata/">小論文の書き方（4段階）</a>」、選抜全体は「<a href="/specialty/sogogata/">総合型選抜専門対策</a>」をご覧ください。</p>
</section>
"""

SHIBOU_QA = [
    ("志望理由書を、1本だけ添削してもらえますか？",
     "単発添削（1答案3,000円・税込）の対象になるかを申込み時に確認します。継続して見る場合は、"
     "面談＋授業（週1回）の添削が月4通まで、週2回・週3回は回数無制限です。文章を代わりに書く"
     "（代筆）ことはせず、本人の経験と一次情報をもとに構成と論理を整えます。"),
]


# --------------------------------------------------------------------------- #
# 6. /study-guides/eigo-gaibu-kentei-nyushi/ のCTA位置（第15弾の申し送り）
# --------------------------------------------------------------------------- #
EIGO_ANCHOR = ("<p>慶應義塾大学とMARCHの各大学は、科目構成と方式の組み方が学部ごとに異なります。")
EIGO_CTA = ('<p class="r28-table-cta">この表の方式を、自分の学年・志望校で確かめる： '
            f'<a href="{oa("英検利用入試の表を見ました。学年・志望校・いまの英検の級やスコアを送るので、出願方式と取得時期を相談したいです。")}" '
            'target="_blank" rel="noopener" data-line-cta="table-eigo-2027">LINEで相談する</a> '
            '<span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p>')


# --------------------------------------------------------------------------- #
# 7. 学習ガイド一覧のカードとサイトマップ
# --------------------------------------------------------------------------- #
CARD = ('<article class="r17-guide-card" data-r17-card data-category="choice">'
        '<span class="r17-category">出願・志望校</span>'
        '<h3><a href="/study-guides/shoronbun-kakikata/">小論文の書き方｜テーマ→構成→根拠→推敲の4段階</a></h3>'
        '<p>小論文を、テーマの把握・構成・根拠・推敲の4段階に分けて書く手順。各段階で決めること、'
        '60分800字・90分1,200字の時間配分例、同じ1本を3回書き直す回し方、添削で見る順番までを整理します。</p></article>')

CARD_ANCHOR = ('<article class="r17-guide-card" data-r17-card data-category="choice">'
               '<span class="r17-category">出願・志望校</span><h3><a href="/study-guides/mensetsu-taisaku/">')

SITEMAP_ITEM = ('<li><a href="/study-guides/shoronbun-kakikata/">小論文の書き方（テーマ→構成→根拠→推敲の4段階）</a></li>')
SITEMAP_ANCHOR = '<li><a href="/study-guides/chugaku-juku-follow/">'


# --------------------------------------------------------------------------- #
# ヘルパー
# --------------------------------------------------------------------------- #
def add_faq(raw: str, path: str, qas: list[tuple[str, str]]) -> str:
    section = re.search(r'<section id="faq">.*?</section>', raw, re.S)
    if not section:
        raise SystemExit(f"{path}: no #faq section")
    block = section.group(0)
    add = ""
    for q, a in qas:
        if f"<summary>{q}</summary>" not in block:
            add += f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
    raw = raw[:section.end() - len("</section>")] + add + raw[section.end() - len("</section>"):]

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    data = json.loads(m.group(1))
    for node in data.get("@graph", []):
        if node.get("@type") == "FAQPage":
            have = {q.get("name") for q in node["mainEntity"]}
            for q, a in qas:
                if q not in have:
                    node["mainEntity"].append({"@type": "Question", "name": q,
                                               "acceptedAnswer": {"@type": "Answer", "text": a}})
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw[:m.start(1)] + payload + raw[m.end(1):]


def replace_answer(raw: str, path: str, question: str, old: str, new: str) -> str:
    """画面の <details> の回答だけを差し替え、FAQPage の同じ質問の回答も合わせる。"""
    tag = f"<summary>{question}</summary><p>{old}</p>"
    if tag in raw:
        raw = raw.replace(tag, f"<summary>{question}</summary><p>{new}</p>", 1)
    elif f"<summary>{question}</summary><p>{new}</p>" not in raw:
        raise SystemExit(f"{path}: FAQ answer not found: {question}")

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    data = json.loads(m.group(1))
    hit = False
    for node in data.get("@graph", []):
        if node.get("@type") != "FAQPage":
            continue
        for q in node["mainEntity"]:
            if q.get("name") == question:
                q["acceptedAnswer"]["text"] = new
                hit = True
    if not hit:
        raise SystemExit(f"{path}: FAQPage question not found: {question}")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw[:m.start(1)] + payload + raw[m.end(1):]


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    chk = args.check

    # --- /specialty/shoronbun/
    raw = read("/specialty/shoronbun/")
    if 'id="single-menu"' not in raw:
        chunk = (SHORONBUN.replace("__MENU__", SHORONBUN_MENU)
                 .replace("__GRADING__", GRADING_TABLE))
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->", chunk, "/specialty/shoronbun/")
        raw = add_faq(raw, "/specialty/shoronbun/", SHORONBUN_QA)
        raw = replace_answer(raw, "/specialty/shoronbun/", "添削だけでも頼めますか？",
                             SHORONBUN_FAQ_OLD, SHORONBUN_FAQ_NEW)
        raw = touch_dates(raw)
    write("/specialty/shoronbun/", raw, chk)

    # --- /specialty/sogogata/
    raw = read("/specialty/sogogata/")
    if 'id="single-menu"' not in raw:
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->",
                            SOGOGATA.replace("__MENU__", SOGOGATA_MENU), "/specialty/sogogata/")
        raw = add_faq(raw, "/specialty/sogogata/", SOGOGATA_QA)
        raw = replace_answer(raw, "/specialty/sogogata/", "志望理由書の添削だけでも頼めますか？",
                             SOGOGATA_FAQ_OLD, SOGOGATA_FAQ_NEW)
        raw = touch_dates(raw)
    write("/specialty/sogogata/", raw, chk)

    # --- /specialty/suisen/
    raw = read("/specialty/suisen/")
    if 'id="single-menu"' not in raw:
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->",
                            SUISEN.replace("__MENU__", SUISEN_MENU), "/specialty/suisen/")
        raw = add_faq(raw, "/specialty/suisen/", SUISEN_QA)
        raw = touch_dates(raw)
    write("/specialty/suisen/", raw, chk)

    # --- /specialty/kou1-kou2/
    raw = read("/specialty/kou1-kou2/")
    if 'id="early-start"' not in raw:
        chunk = (KOU12.replace("__YEAR__", KOU12_YEAR).replace("__COST__", KOU12_COST))
        raw = insert_before(raw, '<section id="pricing-note">', chunk, "/specialty/kou1-kou2/")
        raw = add_faq(raw, "/specialty/kou1-kou2/", KOU12_QA)
        raw = touch_dates(raw)
    write("/specialty/kou1-kou2/", raw, chk)

    # --- /study-guides/shibou-riyusho/
    raw = read("/study-guides/shibou-riyusho/")
    if 'id="single-grading"' not in raw:
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->",
                            SHIBOU.replace("__GRADING__", GRADING_TABLE),
                            "/study-guides/shibou-riyusho/")
        raw = add_faq(raw, "/study-guides/shibou-riyusho/", SHIBOU_QA)
        raw = touch_dates(raw)
    write("/study-guides/shibou-riyusho/", raw, chk)

    # --- /study-guides/eigo-gaibu-kentei-nyushi/
    raw = read("/study-guides/eigo-gaibu-kentei-nyushi/")
    if 'data-line-cta="table-eigo-2027"' not in raw:
        i = raw.find(EIGO_ANCHOR)
        if i == -1:
            raise SystemExit("eigo: 2027年度実例表の段落が見つからない")
        j = raw.find("</p>", i) + len("</p>")
        raw = raw[:j] + EIGO_CTA + raw[j:]
        raw = touch_dates(raw)
    write("/study-guides/eigo-gaibu-kentei-nyushi/", raw, chk)

    # --- /study-guides/ のカード
    raw = read("/study-guides/")
    if "/study-guides/shoronbun-kakikata/" not in raw:
        raw = insert_before(raw, CARD_ANCHOR, CARD, "/study-guides/")
        raw = touch_dates(raw)
    write("/study-guides/", raw, chk)

    # --- /site-map/
    raw = read("/site-map/")
    if "/study-guides/shoronbun-kakikata/" not in raw:
        raw = insert_before(raw, SITEMAP_ANCHOR, SITEMAP_ITEM, "/site-map/")
        raw = touch_dates(raw)
    write("/site-map/", raw, chk)

    # --- 新設ページの存在確認
    if not (PUBLIC / NEW_GUIDE.strip("/") / "index.html").exists():
        print(f"note: {NEW_GUIDE} は未生成。先に tools/r38_pages.py を実行する", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
