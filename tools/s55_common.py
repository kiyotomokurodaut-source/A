#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第55弾: C13 科目別ピラー `/subject/` と前半10本の共通部品。

第54弾の `s54_common`（＝`s53_common`→`s52_common`→`s51_common`→`s49_common`
→`s48_common` の組み立て）をそのまま使い、このクラスタ固有の「記事一覧（ハブ）」
と共通の数値だけを足す。

* `/subject/` は「科目ごとに、頻出単元の優先順・1問あたりの時間配分・復習の
  手順をそろえる」ピラー。学習計画（`/plan/`）とは軸足を分ける。計画は
  「いつ・どれだけ」、科目は「どの単元から・1問に何分・どう直すか」。
* 既存の科目別学習ガイド18本（`eitango-teichaku`・`english-reading-diagnosis`・
  `kyotsu-math-1a`・`kyotsu-math-2bc`・`math-vector`・`math-suretsu`・
  `math-kakuritsu`・`math-bisekibun`・`math-kijutsu-tensaku`・`gendaibun-yomikata`・
  `kobun-tango-bunpo`・`kanbun-kuho`・`kijutsu-kakenai`・`kokugo-kijutsu-tensaku`・
  `nihonshi-nagare`・`sekaishi-yoko`・`joho-1-taisaku`・`eigo-kijutsu-tensaku`）と
  `/chugaku-juken/sansu-nigate/` は残し、双方向リンクでつなぐ。新規ページは
  「単元の順番・1問の時間・復習の回し方」を担当し、既存は「読み方・覚え方・
  つまずきの原因」を担当する。
* 数値は、黒田塾の公開料金（`build.py` の PRICING と同じ5プラン・単発添削
  3,000円・スポット相談12,000円）と、共通テストの公表値（`build.py` の
  KYOTSU_2027。2027年度の日程・時間・配点、2026年度本試験の平均点）と、
  自前の一次データ（`/data/todai-bunkei-math-50years/` の出題分野の集計）
  だけを使う。他塾の偏差値・合格実績・合格最低点・大学別配点・入試日程は書かない。
* 記事一覧は FAQ の後・まとめの前に置き、本文の内部リンクは8〜14本に保つ。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s54_common as S54  # noqa: E402
from s54_common import (  # noqa: F401
    PLANS, checklist, plan_table, tbl, td,
)

SUBJECT = "/subject/"
GUIDES = "/study-guides/"

# C13 前半10本（第55弾）。残りの後半10科目は第56弾で同じ形に足す。
SUBJECT_CHILDREN = [
    ("/subject/sansu/", "中学受験・小学生の算数（文章題・図形・計算の回し方）"),
    ("/subject/math-1a/", "数学Ⅰ・A（単元の優先順と70分の配分）"),
    ("/subject/math-2b/", "数学Ⅱ・B・C（数列・ベクトル・微積の演習順）"),
    ("/subject/math-3c/", "数学Ⅲ・C（計算練習から入試標準題へ）"),
    ("/subject/eigo-choubun/", "英語長文（精読から速読への順序）"),
    ("/subject/eisakubun/", "英作文（和文英訳・自由英作文の型と減点）"),
    ("/subject/listening/", "英語リスニング（先読みと復習の手順）"),
    ("/subject/gendaibun/", "現代文（評論文・小説の読み順と根拠取り）"),
    ("/subject/kobun/", "古文（助動詞・敬語・主語補いの順序）"),
    ("/subject/kanbun/", "漢文（句法・返り点・再読文字の習得順）"),
    # 第56弾で追加（後半10科目）
    ("/subject/nihonshi/", "日本史（時代区分・史料問題・論述の優先順）"),
    ("/subject/sekaishi/", "世界史（地域×時代のタテヨコ整理と論述）"),
    ("/subject/chiri/", "地理（統計・地形図・系統地理から地誌へ）"),
    ("/subject/seikei/", "政治・経済（制度比較と計算問題の回し方）"),
    ("/subject/rinri/", "倫理（思想の対比表と読解の優先順）"),
    ("/subject/butsuri/", "物理（力学・電磁気の立式手順と扱える範囲）"),
    ("/subject/kagaku/", "化学（理論計算・無機・有機の演習順）"),
    ("/subject/joho-1/", "情報Ⅰ（プログラミング・データ分析の得点順）"),
    ("/subject/shouronbun/", "小論文（課題文読解・構成メモ・添削3周）"),
    ("/subject/mensetsu/", "面接（志望理由との整合・想定問答・60秒の型）"),
]

# C13 は第56弾で完了（21本）。予告は残さない。
SUBJECT_PLANNED: list[str] = []

# すでにある科目別の学習ガイド（残して、ピラーから文脈リンクでつなぐ）
SUBJECT_EXISTING = [
    ("/study-guides/eitango-teichaku/", "英単語が定着しない原因と覚え方（反復の設計）"),
    ("/study-guides/english-reading-diagnosis/", "英単語は分かるのに長文が読めないときの確認法"),
    ("/study-guides/kyotsu-math-1a/", "共通テスト数学Ⅰ・Aの時間配分と撤退ライン"),
    ("/study-guides/kyotsu-math-2bc/", "共通テスト数学Ⅱ・B・Cの時間配分と選択"),
    ("/study-guides/math-vector/", "ベクトルが苦手なとき（図形との接続）"),
    ("/study-guides/math-suretsu/", "数列が苦手なとき（漸化式の型）"),
    ("/study-guides/math-kakuritsu/", "確率が苦手なとき（場合の数から）"),
    ("/study-guides/math-bisekibun/", "微分・積分が苦手なとき（計算とグラフ）"),
    ("/study-guides/math-kijutsu-tensaku/", "数学の記述答案の書き方と添削"),
    ("/study-guides/math-self-solve/", "解説は分かるのに自力で解けないときの復習法"),
    ("/study-guides/gendaibun-yomikata/", "現代文の読み方（根拠から選択肢を選ぶ）"),
    ("/study-guides/kobun-tango-bunpo/", "古文単語・文法の覚え方（読解への定着）"),
    ("/study-guides/kanbun-kuho/", "漢文句法の覚え方（返り点と書き下し）"),
    ("/study-guides/kijutsu-kakenai/", "記述問題が書けない原因と対策"),
    ("/study-guides/kokugo-kijutsu-tensaku/", "国語の記述答案の添削（現代文・古文・漢文）"),
    ("/study-guides/nihonshi-nagare/", "日本史の流れのつかみ方"),
    ("/study-guides/sekaishi-yoko/", "世界史の横のつながり"),
    ("/study-guides/joho-1-taisaku/", "共通テスト情報Ⅰの対策"),
    ("/study-guides/eigo-kijutsu-tensaku/", "英語記述の添削（自由英作文・和文英訳・和訳・要約）"),
    ("/chugaku-juken/sansu-nigate/", "中学受験の算数が苦手なとき（原因別の戻り方）"),
]

# --- 共通テスト（2027年度）の公表値。build.py の KYOTSU_2027 と同じ値だけを使う ---
KYOTSU = {
    "date_main": "2027年1月16日（土）・17日（日）",
    "kokugo": ("90分", 200, 116.37),
    "math1a": ("70分", 100, 47.20),
    "math2bc": ("70分", 100, 54.52),
    "english_r": ("80分", 100, 62.81),
    "english_l": ("60分（解答30分）", 100, 54.65),
    "joho1": ("60分", 100, 56.59),
}
KYOTSU_SOURCE = "https://www.dnc.ac.jp/kyotsu/"
DNC_PAST = "https://www.dnc.ac.jp/kyotsu/kakomondai/"
MEXT_COURSE = ("https://www.mext.go.jp/content/20260115-mxt_kyoiku02-100002620_04.pdf")

# --- 自前の一次データ（東大文系数学 1977〜2026年・200題）の分野別内訳 ---------------
# tools/todai_bunkei_math_data.py の RECORDS から数えた値（主分野で1問1回）。
TODAI_MATH_MIX = [
    ("図形と方程式（座標・円・軌跡）", 49, "24.5%"),
    ("微分・積分", 42, "21.0%"),
    ("確率・場合の数", 31, "15.5%"),
    ("整数", 20, "10.0%"),
    ("関数・方程式（2次関数など）", 13, "6.5%"),
    ("行列（旧課程）", 10, "5.0%"),
    ("ベクトル", 10, "5.0%"),
    ("図形と計量（三角比・平面図形）", 9, "4.5%"),
    ("複素数", 5, "2.5%"),
    ("数列", 5, "2.5%"),
    ("三角関数", 4, "2.0%"),
    ("指数・対数", 2, "1.0%"),
]
TODAI_DATA_URL = "/data/todai-bunkei-math-50years/"


def todai_mix_table(caption: str = "東大文系数学50年・200題の分野別内訳（黒田塾の集計）") -> str:
    rows = [[td(a), td(str(b), True), td(c, True)] for a, b, c in TODAI_MATH_MIX]
    return tbl(caption,
               ["主分野", "出題数（200題中）", "割合"],
               [56, 22, 22], rows)


def kyotsu_table() -> str:
    """共通テストの時間・配点・2026年度平均（公表値）。"""
    return tbl("共通テスト（2027年度）の時間・配点と2026年度平均点",
               ["科目", "試験時間", "配点", "2026年度平均点"],
               [40, 22, 14, 24],
               [[td("国語", True), td("90分", True), td("200点", True), td("116.37点", True)],
                [td("数学Ⅰ・A", True), td("70分", True), td("100点", True), td("47.20点", True)],
                [td("数学Ⅱ・B・C", True), td("70分", True), td("100点", True), td("54.52点", True)],
                [td("英語リーディング", True), td("80分", True), td("100点", True), td("62.81点", True)],
                [td("英語リスニング", True), td("解答30分", True), td("100点", True),
                 td("54.65点", True)],
                [td("情報Ⅰ", True), td("60分", True), td("100点", True), td("56.59点", True)]])


def subject_index_block() -> str:
    """科目別ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in SUBJECT_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in SUBJECT_EXISTING)
    planned = "・".join(SUBJECT_PLANNED)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>科目別の記事一覧（単元の優先順と時間配分）</h2>"
        "<p>このページは科目の選び方と時間の配分です。科目が決まっている場合は、"
        "該当する記事に直接進んでください。各ページは「頻出単元の優先順」"
        "「1問あたりの時間」「復習の手順」を同じ形で並べています。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存の科目別ガイド）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>単語の覚え方、読み方の診断、つまずきの原因別の戻り方は、既存の学習ガイドで"
        "詳しく扱っています。このピラーと配下の記事は「どの順番で、1問に何分かけて、"
        "どう直すか」を決める部分を担当します。</p>"
        + (f"<p>{planned}は、次の更新で同じ形のページを追加します。</p>" if planned else "")
        + "</section>")


def subject_note() -> str:
    """`/subject/` 配下の記事の末尾に置く、ピラーへ戻す案内。"""
    return ('<p class="s48-more">科目をまたいだ優先順位と文理別の時間配分は'
            '<a href="/subject/">科目別の勉強法（ピラー）</a>にまとめています。</p>')


def guides_note() -> str:
    return (
        '<!-- s55:guides-note:start -->'
        '<p class="s49-guides-note">単元の優先順・1問あたりの時間・復習の手順から'
        "科目ごとに組み直す場合は"
        '<a href="/subject/">科目別の勉強法</a>に、'
        "数学Ⅰ・Aの単元の順番は"
        '<a href="/subject/math-1a/">数学Ⅰ・Aの優先順位</a>、'
        "英語長文は"
        '<a href="/subject/eigo-choubun/">英語長文の読み進め方</a>に'
        "まとめています。</p><!-- s55:guides-note:end -->")
