#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r44（2026-11-29）第22弾: 一橋大学専門対策ページを、2027年度募集要項の配点から組み直す。

    python3 tools/r44_pages.py            # 生成
    python3 tools/r44_pages.py --check    # 生成せずに前提だけ確認

対象は1ページ。

* /specialty/hitotsubashi/
  既存ページ（11/24公開）は課題3つ・表1枚・FAQ4問で、配点の一次情報と
  4教科の添削ガイドへの導線がなかった。同じURLのまま、次の節を足して作り直す。
  - 2027年度一般選抜募集要項の構造（5学部・募集人員・共通テストと第2次試験の配点・
    2段階選抜・日程・試験時間）
  - 第2次試験の記述で見る点（国語・数学・英語・地歴・総合問題）
  - 国語・数学・英語・地歴の4本の添削ガイドとの連動と、1か月で4教科を回す週次例
  - 他塾併用3型（予備校中心／黒田塾中心／単発添削とスポット相談のみ）
  - FAQ 6問＋FAQPage、LINE CTA（上部・中盤・末尾）

数値は、一橋大学が公開している
  令和9(2027)年度 一般選抜募集要項（https://juken.hit-u.ac.jp/admission/info/guidelines/files/R9ippan_youkou.pdf）
だけを使う。配点は学部ごとの表から転記し、共通テスト計・第2次計・総点の合計が
一致することを assert で確かめる。配点の変更や合格者の得点は書かない。
入試制度の記述は年度で変わるため、本文でも募集要項での確認を促す。

第20〜21弾の r42/r43_pages.py と同じ作り（共通の WebSite /
EducationalOrganization / Person ノードはテンプレートの <head> から引き継ぎ、
ページ固有の WebPage / FAQPage / BreadcrumbList / Service だけを差し替える）。

何度実行しても同じ結果になる。実行後に tools/line_cro_r28.py の apply_page を
この1ページにだけ当て、tools/md_export_r26.py・tools/related_links_r31.py・
build.py を通す。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r37_pages as R  # noqa: E402  (第15弾の組み立て関数を再利用する)

SITE = R.SITE
TODAY = R.TODAY
PUBLISHED = "2026-11-24"  # 既存ページの初回公開日（作り直しても変えない）

JUKEN = "https://juken.hit-u.ac.jp/admission/info/guidelines/"
YOUKOU = ("https://juken.hit-u.ac.jp/admission/info/guidelines/files/"
          "R9ippan_youkou.pdf")


def oa(text: str) -> str:
    from urllib.parse import quote
    return R.OA + quote(text)


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str | None = None) -> str:
    """列幅を固定した guide-table。数値・短い列は nowrap で折り返さない。"""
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


def faq_html(qas: list[tuple[str, str]]) -> str:
    return "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qas)


PATH = "/specialty/hitotsubashi/"
TITLE = "一橋大学の専門対策｜配点表と記述答案から設計｜黒田塾"
DESC = ("一橋大学の一般選抜は、共通テストと第2次試験の配点が学部で異なります。2027年度募集要項の"
        "配点表、第2次試験の科目と時間、4教科の記述で見る点、他塾併用3型、FAQ 6問をまとめました。")

# --- 2027年度 一般選抜募集要項の数値（転記） ------------------------------ #
# 学部, 入学定員, 前期, 後期, 学校推薦
BOSHU = [
    ("商学部", 258, 243, None, 15),
    ("経済学部", 258, 185, 58, 15),
    ("法学部", 159, 149, None, 10),
    ("社会学部", 220, 210, None, 10),
    ("ソーシャル・データサイエンス学部", 60, 30, 25, 5),
]
BOSHU_TOTAL = (955, 817, 83, 55)

# 学部, 共通テスト計, 国語, 地理歴史, 数学, 外国語, 総合問題, 第2次計
TENSU = [
    ("商学部", 300, 110, 125, 230, 235, None, 700),
    ("経済学部", 210, 110, 160, 260, 260, None, 790),
    ("法学部", 250, 120, 170, 180, 280, None, 750),
    ("社会学部", 180, 180, 230, 130, 280, None, 820),
    ("ソーシャル・データサイエンス学部", 250, 100, None, 330, 230, 90, 750),
]

# 学部, 共通テストの科目数, 第2次試験の科目
SUBJECTS = [
    ("商学部", "国語・地歴公民2・数学ⅠA／ⅡBC・理科1・外国語1・情報Ⅰ",
     "国語・数学・外国語（英語）・地理歴史1"),
    ("経済学部", "国語・地歴公民2・数学ⅠA／ⅡBC・理科1・外国語1・情報Ⅰ",
     "国語・数学・外国語（英語）・地理歴史1"),
    ("法学部", "国語・地歴公民2・数学ⅠA／ⅡBC・理科1・外国語1・情報Ⅰ",
     "国語・数学・外国語（英語）・地理歴史1"),
    ("社会学部", "国語・地歴公民2・数学ⅠA／ⅡBC・理科1・外国語1・情報Ⅰ",
     "国語・数学・外国語（英語）・地理歴史1"),
    ("ソーシャル・データサイエンス学部", "国語・地歴公民2・数学ⅠA／ⅡBC・理科1・外国語1・情報Ⅰ",
     "数学・国語・外国語（英語）・総合問題"),
]

# 前期日程（2027年度）
SCHEDULE = [
    ("出願期間", "2027年1月25日(月)〜2月3日(水)", "必着。Web出願サイトの登録は最終日17時まで"),
    ("第1段階選抜の発表", "2027年2月10日(水)", "共通テストの素点で学部別に約3倍を通過"),
    ("第2次試験", "2027年2月25日(木)・26日(金)", "一橋大学 国立キャンパス"),
    ("合格者発表", "2027年3月10日(水)", "合格者発表サイトに受験番号を掲載"),
    ("入学手続", "2027年3月15日(月)", "必着。入学料282,000円（2027年度）"),
]

# 第2次試験の時間割（2027年度 前期日程）
TIMETABLE = [
    ("国語", "2月25日 10:30〜12:10", "100分", "商・経済・法・社会・SDS"),
    ("数学", "2月25日 14:00〜16:00", "120分", "商・経済・法・社会・SDS"),
    ("外国語（英語）", "2月26日 10:30〜12:30", "120分", "商・経済・法・社会・SDS"),
    ("地理歴史", "2月26日 14:30〜16:30", "120分", "商・経済・法・社会"),
    ("総合問題", "2月26日 14:30〜15:30", "60分", "SDS のみ"),
]

# --- 表1: 学部と募集人員 -------------------------------------------------- #
T1_ROWS = []
for name, teiin, zenki, kouki, suisen in BOSHU:
    T1_ROWS.append([td(name, True), td(f"{teiin}人", True), td(f"{zenki}人", True),
                    td(f"{kouki}人", True) if kouki else td("—", True),
                    td(f"{suisen}人", True)])
T1_ROWS.append([td("計", True), td(f"{BOSHU_TOTAL[0]}人", True),
                td(f"{BOSHU_TOTAL[1]}人", True), td(f"{BOSHU_TOTAL[2]}人", True),
                td(f"{BOSHU_TOTAL[3]}人", True)])
T1 = tbl(["学部", "入学定員", "前期日程", "後期日程", "学校推薦型"], [36, 16, 16, 16, 16], T1_ROWS)

# --- 表2: 配点（項目×学部の6列。9列だと本文幅で横にはみ出すため） ---------- #
# 項目名, 商, 経済, 法, 社会, SDS
T2_ROWS_DATA = [
    ("共通テスト計", 300, 210, 250, 180, 250),
    ("第2次・国語", 110, 110, 120, 180, 100),
    ("第2次・地理歴史", 125, 160, 170, 230, None),
    ("第2次・数学", 230, 260, 180, 130, 330),
    ("第2次・英語", 235, 260, 280, 280, 230),
    ("第2次・総合問題", None, None, None, None, 90),
    ("第2次計", 700, 790, 750, 820, 750),
    ("総点", 1000, 1000, 1000, 1000, 1000),
]
T2_ROWS = []
for label, *vals in T2_ROWS_DATA:
    cells = [td(label, True)] + [
        td(f"{v:,}点", True) if v else td("—", True) for v in vals]
    T2_ROWS.append(cells)
T2 = tbl(["配点（点）", "商学部", "経済学部", "法学部", "社会学部", "SDS"], [30, 14, 14, 14, 14, 14],
         T2_ROWS, caption="2027年度 一般選抜（前期日程）の配点")

# --- 表3: 共通テストと第2次試験の科目 ------------------------------------ #
T3 = tbl(["学部", "大学入学共通テスト", "第2次試験"], [24, 42, 34], [
    [td(name, True), td(kyotsu), td(niji)] for name, kyotsu, niji in SUBJECTS
])

# --- 表4: 前期日程の流れ -------------------------------------------------- #
T4 = tbl(["事項", "日時", "確認すること"], [18, 24, 58],
         [[td(a, True), td(b, True), td(c)] for a, b, c in SCHEDULE])

# --- 表5: 第2次試験の時間割 ---------------------------------------------- #
T5 = tbl(["教科", "日時", "試験時間", "受験する学部"], [16, 26, 14, 44],
         [[td(a, True), td(b, True), td(c, True), td(d, True)]
          for a, b, c, d in TIMETABLE])

# --- 表6: 記述で見る点（4教科＋総合問題） -------------------------------- #
T6 = tbl(["科目", "答案で見る点", "書き直しの単位"], [16, 56, 28], [
    [td("国語", True),
     td("設問の要求（理由・説明・心情）と本文の根拠が対応しているか。要素の過不足と、"
        "字数内の配分。古文・漢文は単語・文法・句法の正確さと主語の補い"),
     td("根拠の位置を指せるかを先に確かめ、同じ設問を書き直す")],
    [td("数学", True),
     td("最初の方針、使った条件、場合分けの抜け、論証の飛躍、部分点になる途中過程。"
        "答えだけを書いていないか"),
     td("方針と使う条件を3行で書き直してから、答案を通す")],
    [td("外国語（英語）", True),
     td("設問が求める要素（理由・語数・指定語）が入っているか。文の骨格とつなぎの語。"
        "和訳は構造の取り方、英作文は日本語の構成を先に決めているか"),
     td("要素を3つに絞り、同じ1題を制限語数で書き直す")],
    [td("地理歴史", True),
     td("問いの要求（原因・影響・比較・変化）に沿って要素を選び、因果でつないでいるか。"
        "指定の時代・地域の枠の内側か。用語の羅列で終わっていないか"),
     td("要素を並べ替えてから、制限字数で書き直す")],
    [td("総合問題（SDS）", True),
     td("資料やデータから読み取った値を、根拠として答案に置いているか。計算の過程と、"
        "そこから言えることの区別"),
     td("読み取った値と、そこから言える結論を分けて書き直す")],
])

# --- 表7: 4教科の添削ガイド ---------------------------------------------- #
T7 = tbl(["科目", "ガイド", "扱っていること"], [14, 34, 52], [
    [td("国語", True),
     td('<a href="/study-guides/kokugo-kijutsu-tensaku/">国語の記述答案の添削</a>'),
     td("現代文・古文・漢文の条件分解、要素の拾い方、字数内の配分、書き直しの単位")],
    [td("数学", True),
     td('<a href="/study-guides/math-kijutsu-tensaku/">数学の記述答案の書き方と添削</a>'),
     td("方針の書き出し、場合分け、論証の飛躍、部分点になる途中過程、答案の通し方")],
    [td("英語", True),
     td('<a href="/study-guides/eigo-kijutsu-tensaku/">英語記述の添削（自由英作文・和文英訳・和訳・要約）</a>'),
     td("設問タイプ別の減点ポイント、要素の絞り方、制限語数での書き直し")],
    [td("地理歴史", True),
     td('<a href="/study-guides/chireki-ronjutsu-tensaku/">地歴論述の添削（日本史・世界史）</a>'),
     td("読む・選ぶ・配るの3段階、字数帯別の設計、添削の5観点、知識の穴埋め")],
])

# --- 表8: 1か月で4教科を回す例 ------------------------------------------- #
T8 = tbl(["週", "添削に出す答案", "面談・授業で決めること", "自分でやること"], [10, 34, 32, 24], [
    [td("1週目", True),
     td("国語の記述1題（志望学部の字数帯）"),
     td("設問の要求と根拠の対応を確認し、次に直す一点を決める"),
     td("同じ設問を、根拠を指しながら書き直す")],
    [td("2週目", True),
     td("英語1題（和訳または自由英作文）と数学1題（方針だけ）"),
     td("英語は要素の絞り方、数学は場合分けと論証の飛躍を確認する"),
     td("数学は方針3行を書いてから答案を通す")],
    [td("3週目", True),
     td("地理歴史の論述1題（日本史・世界史のどちらか）"),
     td("設問の条件を書き出し、字数帯ごとの要素の数を決める"),
     td("要素を並べ替えて、制限字数で書き直す")],
    [td("4週目", True),
     td("過去問1年分のうち、記述の大問を2つ"),
     td("時間配分と、学部の配点に対する優先順位を見直す"),
     td("同じ大問を時間を計って解き直し、失点の種類を記録する")],
])

# --- 表9: 他塾併用3型 ---------------------------------------------------- #
T9 = tbl(["型", "向く状況", "黒田塾が持つもの", "月の費用の目安（税込）"], [16, 28, 32, 24], [
    [td("予備校・映像講座が中心", True),
     td("知識の講義は予備校で足りているが、答案の添削と週次の計画が抜けている"),
     td("答案添削、週1回30分の面談、科目ごとの優先順位の見直し"),
     td("面談のみ24,000円、または単発添削3,000円×通数")],
    [td("黒田塾が中心", True),
     td("配点から科目の順番を決め、記述を毎週見てほしい"),
     td("週1回の面談＋90分授業、答案添削（週1回のプランで月4通）"),
     td("54,990円〜（週1回）。週2回79,990円、週3回104,990円")],
    [td("単発添削とスポット相談のみ", True),
     td("まず答案1〜2通と、直近1か月の順番だけを決めたい"),
     td("答案の中身の添削と、60分の相談（配分・併願・順番）"),
     td("単発添削3,000円×通数＋スポット相談12,000円")],
])

QA = [
    ("一橋大学は、何学部ありますか？",
     "商学部・経済学部・法学部・社会学部・ソーシャル・データサイエンス学部の5学部です。"
     "2027年度の一般選抜募集要項では、入学定員の合計が955人、前期日程の募集人員が817人、"
     "後期日程が83人、学校推薦型選抜が55人と示されています。学部によって第2次試験の科目も"
     "配点も異なるため、志望学部の表を先に確認してください。"),
    ("後期日程は、どの学部で実施されますか？",
     "2027年度は経済学部とソーシャル・データサイエンス学部の2学部です。商学部・法学部・"
     "社会学部は前期日程のみで、後期日程は実施しません。前期日程と後期日程の併願はできますが、"
     "前期日程どうし、後期日程どうしの併願はできません。"),
    ("大学入学共通テストは、何科目必要ですか？",
     "国語、地理歴史・公民から2科目、数学Ⅰ・数学Aと数学Ⅱ・数学B・数学C、理科から1科目、"
     "外国語から1科目、情報Ⅰの6教科です。配点は学部で異なり、社会学部は共通テストの理科が"
     "90点、法学部は情報Ⅰが30点と、同じ6教科でも重みが変わります。"),
    ("第2次試験では、何が出題されますか？",
     "商学部・経済学部・法学部・社会学部は、国語・数学・外国語（英語）・地理歴史1科目です。"
     "地理歴史は試験場で1科目を選びます。ソーシャル・データサイエンス学部は数学・国語・"
     "外国語（英語）・総合問題で、数学の配点が330点と大きくなっています。"),
    ("文系数学が苦手でも、一橋大学は目指せますか？",
     "配点と残り期間から、到達する範囲を決める進め方をとります。2027年度の第2次試験の数学は、"
     "法学部180点・社会学部130点・商学部230点・経済学部260点で、学部によって重みが違います。"
     "すべてを解けるようにするのではなく、頻出の形式と部分点になる途中過程から固めます。"
     "到達目標は面談で、模試の結果と並べて決めます。"),
    ("添削は、何科目・何通まで出せますか？",
     "国語・数学・英語・地理歴史（社会）・小論文の答案を添削します。継続受講では、"
     "面談＋授業（週1回）が月4通まで、週2回・週3回は回数無制限です。継続の契約をせずに"
     "1通だけ見たい場合は、単発添削（1答案3,000円・税込）を使えます。大学二次試験レベルの"
     "理科（物理・化学・生物・地学）は対象外です。"),
]

MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li><li aria-current="page">一橋大学専門対策</li></ol></nav>
<h1>一橋大学専門対策。<br/>学部ごとの配点から、4教科の記述答案を仕上げる。</h1>
<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-11-24">2026年11月24日</time> ｜ 更新日：<time datetime="2026-11-29">2026年11月29日</time></p>
<p class="intro">一橋大学の一般選抜は、大学入学共通テストと第2次試験の配点が学部ごとに変わります。2027年度の募集要項では、5学部の第2次試験は700点から820点で、同じ「文系」でも国語・数学・英語・地理歴史の重みが別々です。このページでは、公式の募集要項で確認できる募集人員・配点・日程と試験時間、第2次試験の記述で見る点、国語・数学・英語・地歴の4教科の添削ガイドとのつながり、他塾との併用3型までを整理します。配点は年度で変わるため、出願前には必ず募集要項の表で確認してください。</p>
<div class="summary-box"><strong>このページの要点</strong><ul><li>一橋大学の一般選抜は5学部。第2次試験は商・経済・法・社会が国語・数学・英語・地歴1科目、SDSは数学・国語・英語・総合問題</li><li>第2次試験の配点は学部で700〜820点。社会学部は共通テストの理科が90点、SDSは数学が330点</li><li>後期日程は経済学部とソーシャル・データサイエンス学部のみ</li><li>記述の直し方は4教科で同じ順番。単発添削は1答案3,000円（税込）</li></ul></div>
<div class="seo-cta"><strong>30分の無料「一橋大・配点診断」</strong><p>志望学部の配点表と、いま持っている答案を並べ、4教科のどこから手をつけるかを決めます。答案1通と模試の結果があれば足ります。通話が苦手な場合はテキストだけでも実施できます。</p><a class="btn btn-dark" href="/contact/?topic=specialty-hitotsubashi-strategy&amp;source=site#consultation-flow">一橋大・配点診断を申し込む</a></div>
<nav aria-label="目次" class="r7-toc"><strong>一橋大学対策で確認すること</strong><ul><li><a href="#issues">課題</a></li><li><a href="#exam">一般選抜の構造（2027年度）</a></li><li><a href="#method">黒田塾の対策</a></li><li><a href="#shiten">記述で見る点</a></li><li><a href="#tensaku">4教科の添削ガイド</a></li><li><a href="#flow">対策の進め方</a></li><li><a href="#combine">他塾併用3型</a></li><li><a href="#pricing-note">料金について</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="issues"><h2>一橋大学を目指すときに、先に分ける3つ</h2><h3>1. 学部で配点が違うことを、勉強の前に確かめる</h3><p>一橋大学は文系の学部が中心ですが、学部によって第2次試験の配点は同じではありません。2027年度は、商学部700点・経済学部790点・法学部750点・社会学部820点・ソーシャル・データサイエンス学部750点で、共通テストとの比率も変わります。配点を確かめずに4教科を均等に勉強すると、配点の大きい科目の記述が仕上がらないまま本番を迎えることがあります。</p><h3>2. 記述の答案が「書けたつもり」で止まっている</h3><p>第2次試験は記述と論述が中心で、知識があることと答案として点になることは別です。要素の拾い方、並べ方、字数や時間の中での構成が合っていないと、勉強量のわりに点が伸びません。答案を添削し、失点の種類を分けることが先決です。</p><h3>3. 数学と地理歴史のどちらを厚くするか、決まっていない</h3><p>文系受験生にとって数学は負担が大きく、後回しになりがちです。一方で、法学部は国語120点・地理歴史170点・数学180点・英語280点、社会学部は国語180点・地理歴史230点・数学130点・英語280点と、数学と地理歴史の重みは学部で入れ替わります。捨てるか取り組むかではなく、配点と残り期間から到達目標を決める必要があります。</p></section>
<section id="exam"><h2>一橋大学の一般選抜の構造（2027年度募集要項）</h2><p>ここからは、一橋大学が公開している令和9（2027）年度一般選抜募集要項の記載だけを使います。募集人員・配点・日程は年度で変わるため、出願する年度の募集要項で確認してください。特定の予備校や塾の評価を述べるものではありません。</p><h3>学部と募集人員</h3><p>一般選抜は前期日程と後期日程に分かれ、後期日程を実施するのは経済学部とソーシャル・データサイエンス学部だけです。商学部・法学部・社会学部は前期日程のみで募集します。</p>
__T1__
<h3>共通テストと第2次試験の配点</h3><p>総点はどの学部も1,000点で、その内訳が学部ごとに違います。共通テストは180点から300点、第2次試験は700点から820点です。第2次試験の科目別の配点も、国語・地理歴史・数学・英語で入れ替わります。</p>
__T2__
<h3>受験する科目</h3><p>大学入学共通テストは、全学部で国語・地理歴史公民2科目・数学ⅠAとⅡBC・理科1科目・外国語1科目・情報Ⅰの6教科です。第2次試験は、商・経済・法・社会が国語・数学・外国語（英語）・地理歴史1科目、ソーシャル・データサイエンス学部が数学・国語・外国語（英語）・総合問題です。</p>
__T3__
<p>社会学部は共通テストの理科が90点と大きく、法学部は情報Ⅰが30点、商学部は情報Ⅰが50点と、同じ6教科でも重みが変わります。理科は共通テストのレベルまでを黒田塾で扱い、大学二次試験レベルの理科は対象外です。</p><p>第1段階選抜は、共通テストの素点を学部別に並べ、募集人員の約3倍を通過させます。共通テストの時点で足切りがあるため、二次試験の配点が大きくても、共通テストの6教科を捨てる設計は取れません。</p>
<h3>前期日程の流れと、第2次試験の時間割</h3><p>2027年度の前期日程は、出願が1月25日から2月3日まで、第1段階選抜の発表が2月10日、第2次試験が2月25日・26日、合格者発表が3月10日です。第2次試験は2日間にわたり、国語と数学が1日目、英語と地理歴史（SDSは総合問題）が2日目です。</p>
__T4__
__T5__
<p>試験時間は国語100分、数学120分、英語120分、地理歴史120分、総合問題60分です。英語は聞き取り・書き取り試験を行わないため、読解と表現の答案が中心になります。時間配分は、過去問を時間を計って解いた記録から決めてください。出典は<a href="__YOUKOU__" rel="noopener" target="_blank">一橋大学 令和9(2027)年度 一般選抜募集要項（PDF）</a>と<a href="__JUKEN__" rel="noopener" target="_blank">一橋大学 入試制度・募集要項（公式）</a>です。</p></section>
<section id="method"><h2>黒田塾の一橋大学対策は、配点と答案から組み立てる</h2><div class="r9-card-grid"><article class="r9-card"><h3>配点からの逆算</h3><p>志望学部の配点表を開き、科目ごとの目標点と優先順位を決めます。数値は募集要項の表から写し、こちらで作った数字は使いません。</p></article><article class="r9-card"><h3>4教科の記述答案の添削</h3><p>国語・数学・英語・地理歴史の答案を、設問の要求・要素・構成・字数の順で見ます。失点の種類を分け、次に直す一点を返します。</p></article><article class="r9-card"><h3>文系数学の到達設計</h3><p>配点と現在地から到達目標を決め、頻出の形式と部分点になる途中過程から固めます。解けない問題を放置せず、取る範囲を先に決めます。</p></article></div><p>担当科目は英語・数学・国語・社会・小論文です。一橋大学の文系科目は黒田塾の指導範囲と重なりますが、志望学部と現在の学力によって優先順位は変わります。診断で科目ごとの現在地を確認したうえで比重を決めます。</p><p>一橋大学対策は、難関大学向けの勉強を量でこなすことではありません。配点と答案から「どの科目の、どの失点を先に直すか」を言語化できれば、週ごとの計画は具体的に決まります。面談ではこの優先順位を定期的に見直します。二次試験全体の考え方は<a href="/specialty/nijishiken/">二次試験・記述専門対策</a>、国公立の共通テストと二次の両立は<a href="/specialty/kokkouritsu/">国公立大学の専門対策</a>もあわせてご覧ください。</p></section>
<section id="shiten"><h2>第2次試験の記述で、どこを見るか</h2><p>科目が変わっても、答案の作り方は同じ順番です。設問の要求を読み、要素を拾い、並べ、字数に収める。この順番のどこで崩れているかを分けないと、表現だけを直しても点は動きません。添削では、科目ごとに見る点を変えながら、直す順番はそろえます。</p>
__T6__
<p>国語・数学・英語・地理歴史のうち、自分では見つけにくいのは「要素は足りているのに、順番か字数で崩れている」型です。用語も表現も正しく読める答案になりやすいため、模試の点数にも表れにくいまま残ります。設問の条件を答案の外に書き出し、各文がその条件のどれに当たるかを指せるかで確かめてください。配点や採点基準は大学・学部・年度で異なるため、点数の断定はしません。</p></section>
<section id="tensaku"><h2>国語・数学・英語・地歴の添削ガイドと、1か月の回し方</h2><p>4教科それぞれの直し方は、科目別の添削ガイドにまとめています。共通するのは、答案を「設問の要求・要素・構成・字数」の順で見て、次に直す一点を決め、同じ問題を書き直すところまでを1セットにすることです。</p>
__T7__
<p>4教科を同時に始めると、どれも中途半端になります。1か月で4教科を1回ずつ回し、5週目からは直した答案の再提出に充てる形が組みやすいと思います。次の表は、週1回の面談＋授業（月4通までの添削）を使う場合の例です。単発添削だけの場合は、この順番のまま1教科ずつ出す形に置き換えてください。</p>
__T8__
<p>添削に出すときは、問題文（または問題番号）と答案を1組にし、字数・指定語句・時代や地域の範囲をメモに写して添えてください。迷った箇所を一言書いておくと、答案と迷いのずれが、直す段階を示します。答案は撮影して送るか、ファイルとして共有します。返却は申込み時に合意した期日までです。</p></section>
<section id="flow"><h2>対策の進め方</h2><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:16%"/><col style="width:44%"/><col style="width:40%"/></colgroup><thead><tr><th>段階</th><th>主な目的</th><th>終了条件の例</th></tr></thead><tbody><tr><td style="white-space:nowrap">診断</td><td>志望学部の配点と、科目別の答案の現状を確認する</td><td>科目ごとの目標点と優先順位を、自分で説明できる</td></tr><tr><td style="white-space:nowrap">記述の定着</td><td>科目別の演習と添削の反復で、答案の型を作る</td><td>根拠を持って、時間内に答案を仕上げられる</td></tr><tr><td style="white-space:nowrap">形式への仕上げ</td><td>過去問で時間配分と科目間の比重を調整する</td><td>失点原因を分類し、次の演習を自分で決められる</td></tr></tbody></table></div><p>過去問を始める時期の考え方は<a href="/study-guides/kakomon-start-timing/">過去問はいつから解き始めるか</a>、大学受験全体の計画の立て方は<a href="/study-guides/university-study-plan/">大学受験の勉強計画</a>にまとめました。共通テストと二次の比重は、11月から12月にかけて一度決め直してください。</p></section>
<section id="combine"><h2>予備校・学校・他塾とどう組み合わせるか（併用3型）</h2><p>一橋大学の対策は、黒田塾だけで全部を抱える形に限りません。学校や予備校の講義は知識のインプットに有効なので、すでに通っている場合は、その進度を前提に、答案の添削と週次の計画だけを足す形が組みやすくなります。予備校の講座と重なる部分は削り、不足分だけを設計します。</p>
__T9__
<p>どの型でも、志望学部の配点表を先に開き、第2次試験の科目別配点を書き出すところから始めます。予備校のテキストと黒田塾の添削が重なる場合は、答案の提出先を1つに決めてください。同じ答案を2か所に出すと、指摘が食い違ったときに直す順番が決まらなくなります。</p></section>
<section id="pricing-note"><h2>料金について</h2><p>専門対策の料金は、通常の継続受講と共通の5プラン（月額・税込・月4セット）です。面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円で、志望校によって料金が変わることはありません。単発添削は1答案3,000円、スポット相談は60分12,000円です。12か月前払いの年間一括は2か月分が無料になります。</p><p><a href="/pricing/">料金とプランの詳細を見る</a></p></section>
<section id="faq"><h2>一橋大学対策についてよくある質問</h2>__FAQ__</section>
<section id="summary"><h2>まとめ</h2><ul><li>一橋大学の一般選抜は5学部。第2次試験の配点は700〜820点で、学部ごとに科目の重みが違う</li><li>後期日程は経済学部とソーシャル・データサイエンス学部のみ。前期日程は2月25日・26日</li><li>記述は「設問の要求・要素・構成・字数」の順で見て、次に直す一点を決める</li><li>4教科は1か月で1回ずつ回し、5週目から書き直しに充てる</li><li>単発添削1答案3,000円、相談は60分12,000円のスポット相談から</li></ul><p>まずは、志望学部の配点表を開き、第2次試験の科目別配点を書き出してください。そのうえで、いま持っている答案を1通、設問の条件と並べてみる。どの科目の、どの段階で止まっているかが分かれば、次の1週間にやることは決まります。</p></section>
<section id="related-specialty-links"><h2>あわせて確認したい専門対策</h2><p>国語・数学・英語・地歴の記述は、それぞれの添削ガイドで詳しく扱っています。<a href="/study-guides/kokugo-kijutsu-tensaku/">国語の記述答案の添削</a>・<a href="/study-guides/math-kijutsu-tensaku/">数学の記述答案の書き方と添削</a>・<a href="/study-guides/eigo-kijutsu-tensaku/">英語記述の添削</a>・<a href="/study-guides/chireki-ronjutsu-tensaku/">地歴論述の添削</a>。大学・科目の受け皿は<a href="/specialty/nijishiken/">二次試験・記述専門対策</a>・<a href="/specialty/kokkouritsu/">国公立大学の専門対策</a>・<a href="/specialty/shakai/">社会の専門対策</a>・<a href="/specialty/osaka/">大阪大学専門対策</a>・<a href="/specialty/kyodai/">京都大学専門対策</a>・<a href="/specialty/sugaku/">数学専門対策</a>・<a href="/specialty/eigo/">英語専門対策</a>です。</p></section>
__MID__
<div class="cta-box"><h2>一橋大学の配点から、いま最優先の一手を決める。</h2><p>30分の無料相談で、志望学部の配点、4教科の答案、直近1か月の順番を一緒に決めます。答案1通と模試の結果があれば足ります。</p><a class="btn btn-line" href="/contact/?topic=specialty-hitotsubashi-strategy&amp;source=site#consultation-flow">無料の一橋大・配点診断へ</a><p><a href="/pricing/">単発添削（1答案3,000円）・スポット相談（60分12,000円）の料金を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/specialty/">大学受験の専門対策トップ</a><a href="/specialty/kokkouritsu/">国公立専門対策</a><a href="/specialty/nijishiken/">二次試験・記述専門対策</a><a href="/specialty/sugaku/">数学専門対策</a><a href="/pricing/">料金・プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>
</main>"""

MID = (
    '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
    '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
    '<h2 class="r27-heading" id="r27-cta-title">一橋大学の配点を、答案と並べて確かめる</h2>'
    '<p class="r27-lead">志望学部の配点表が決まれば、4教科のどこから手をつけるかは決まります。</p>'
    '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
    '<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>'
    '<li>答案は撮影でOK。通話が苦手ならテキストのみでも可</li></ul>'
    '<div class="r27-actions">'
    f'<a class="r27-line" href="{oa("一橋大学の対策を相談したいです。学年・志望学部・模試の結果・答案を送るので、配点から見て次にやることを決めてください。")}" target="_blank" rel="noopener" data-line-cta="mid-specialty-hitotsubashi" data-cta-variant="b">自分の条件でLINE相談する（無料）</a>'
    '<a class="r27-alt" href="/contact/?topic=specialty-hitotsubashi&amp;source=r27#consultation-flow">フォームで相談する（通話なし）</a>'
    "</div>"
    '<p class="r27-fact">無料・30分／オンライン（通話が苦手ならテキストのみでも可）／単発添削は1答案3,000円（税込）／スポット相談は60分12,000円（税込）</p>'
    "</section><!-- r27:cro-mid:end -->"
)


def main_html() -> str:
    return (MAIN
            .replace("__T1__", T1)
            .replace("__T2__", T2)
            .replace("__T3__", T3)
            .replace("__T4__", T4)
            .replace("__T5__", T5)
            .replace("__T6__", T6)
            .replace("__T7__", T7)
            .replace("__T8__", T8)
            .replace("__T9__", T9)
            .replace("__YOUKOU__", YOUKOU)
            .replace("__JUKEN__", JUKEN)
            .replace("__FAQ__", faq_html(QA))
            .replace("__MID__", MID))


def graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            new.append(R.speakable_webpage(
                R.node(base, "WebPage"), path=PATH, title=TITLE, desc=DESC,
                published=PUBLISHED,
                extra={"about": {"@id": SITE + PATH + "#service"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + PATH + "#faq"}))
            new[-1]["dateModified"] = TODAY
        elif t == "FAQPage":
            new.append(R.faq(R.node(base, "FAQPage"), PATH, QA))
        elif t == "BreadcrumbList":
            new.append(R.breadcrumb(R.node(base, "BreadcrumbList"), PATH, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("一橋大学専門対策", SITE + PATH),
            ]))
        elif t == "Service":
            s = R.node(base, "Service")
            s.update({
                "@id": SITE + PATH + "#service",
                "name": TITLE,
                "url": SITE + PATH,
                "description": DESC,
                "dateModified": TODAY,
                "serviceType": "一橋大学の専門対策（オンライン個別指導）",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + PATH,
                    "serviceLocation": {"@type": "VirtualLocation", "url": SITE + PATH},
                },
            })
            new.append(s)
        else:
            new.append(n)
    return new


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 120, len(DESC)
    assert "一橋" in TITLE
    # 配点表の合計が一致すること（転記ミスをここで止める）
    for name, kyotsu, kokugo, chireki, sugaku, gaikoku, sougou, niji in TENSU:
        parts = [kokugo, chireki, sugaku, gaikoku, sougou]
        assert sum(v for v in parts if v) == niji, (name, parts, niji)
        assert kyotsu + niji == 1000, (name, kyotsu, niji)
    # 表2（項目×学部）と TENSU の一致
    lookup = dict(zip([r[0] for r in T2_ROWS_DATA], [r[1:] for r in T2_ROWS_DATA]))
    for i, (name, kyotsu, kokugo, chireki, sugaku, gaikoku, sougou, niji) in enumerate(TENSU):
        assert lookup["共通テスト計"][i] == kyotsu, name
        assert lookup["第2次・国語"][i] == kokugo, name
        assert lookup["第2次・地理歴史"][i] == chireki, name
        assert lookup["第2次・数学"][i] == sugaku, name
        assert lookup["第2次・英語"][i] == gaikoku, name
        assert lookup["第2次・総合問題"][i] == sougou, name
        assert lookup["第2次計"][i] == niji, name
        assert lookup["総点"][i] == 1000, name
    # 募集人員の合計
    assert [sum(row[i] or 0 for row in BOSHU) for i in (1, 2, 3, 4)] == list(BOSHU_TOTAL)
    assert len(QA) == 6
    for i in range(1, 10):
        assert MAIN.count(f"__T{i}__") == 1, i

    html = R.page(R.SPECIALTY_TEMPLATE,
                  title=TITLE, desc=DESC, path=PATH,
                  og_type="website", og_image=SITE + "/og/university-exam.png",
                  build_graph=graph, main_html=main_html(),
                  slug="specialty-hitotsubashi", published=PUBLISHED,
                  cta_old="specialty-meiji", cta_new="specialty-hitotsubashi")
    target = PUBLIC / PATH.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    if args.check:
        print(f"{target.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        target.write_text(html, encoding="utf-8")
        print(f"wrote {target.relative_to(PUBLIC)} ({len(html)} chars)")
    print(f"  title {len(TITLE)} / desc {len(DESC)}")
    print(f"  学部 {len(TENSU)} / 表 {html.count('<table')} / FAQ {len(QA)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
