#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第57弾: 志望校×科目のクロスページ（`/school/` 配下6本）の共通部品。

第56弾までの組み立て（`s49_common`→`s48_common`→`r37_pages`）をそのまま使い、
このクラスタ固有の「記事一覧（ハブ）」と、使い回す表だけを足す。

* `/school/` は第52弾で「志望校別の数学」のハブとして作った。第57弾で
  「志望校×科目」に広げ、数学の4本に英語3本・国語1本を足して10本にする。
* 新6本の軸足は「全大問の通し時間配分」「捨てる問題と取る問題の線引き」
  「過去問10年分の回し方」。既存の大学別ガイド（`todai-english-time-allocation`
  など）は残し、skill 別・単元別の内容はそちらへ譲って双方向リンクでつなぐ。
* 数値の線引き: 未確認の大学別配点・合格最低点・入試日程・大問構成は書かない。
  使うのは黒田塾の公開料金、共通テストの公表値（`build.py` の KYOTSU_2027 と
  同源）、文部科学省「令和5年度子供の学習費調査」の学習費、そして
  各大学の募集要項への外部リンクだけ。「合格を保証するものではありません」を統一。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s49_common as S49  # noqa: E402
from s49_common import (  # noqa: E402,F401
    checklist, tbl, td, render, check_spec, audit,
)

SCHOOL = "/school/"
DAIGAKU = "/daigaku-juken/"

# 第52弾で作った4本（数学）。残して、新しい6本と並べる。
SCHOOL_EXISTING = [
    ("/school/todai-bunkei-sugaku/", "東大文系数学（50年・200問の出題分野から）", "math"),
    ("/school/waseda-bunkei-sugaku/", "早稲田の文系数学（学部ごとの方式差から）", "math"),
    ("/school/march-bunkei-sugaku/", "MARCHの文系数学（併願の設計から）", "math"),
    ("/school/igakubu-sugaku/", "医学部の数学（計算量と部分点から）", "math"),
]

# 第57弾で作る6本（志望校×科目）
SCHOOL_NEW = [
    ("/school/kyodai-eigo/", "京大英語（和訳・説明・英作文の通し配分）", "eigo"),
    ("/school/kyodai-sugaku/", "京大数学（完答と部分点の線引き）", "math"),
    ("/school/kyodai-kokugo/", "京大国語（字数指定のない記述を解答欄から設計）", "kokugo"),
    ("/school/hitotsubashi-eigo/", "一橋英語（自由英作文を先に確保する順番）", "eigo"),
    ("/school/hitotsubashi-sugaku/", "一橋数学（文系でも必須の数学を部分点で積む）", "math"),
    ("/school/keio-eigo/", "慶應英語（学部ごとに違う形式を1枚の表にする）", "eigo"),
]

SCHOOL_ALL = [(u, label) for u, label, _ in SCHOOL_EXISTING + SCHOOL_NEW]

GROUPS = [
    ("数学（志望校別）", "math"),
    ("英語（志望校別）", "eigo"),
    ("国語（志望校別）", "kokugo"),
]

# 大学の入試情報（外部リンク）。すべて2026-12-01に到達を確認した公開ページ。
KYOTO_ADMISSIONS = "https://www.kyoto-u.ac.jp/ja/admissions"
HITOTSU_ADMISSIONS = "https://juken.hit-u.ac.jp/admission/info/guidelines/index.html"
KEIO_ADMISSIONS = "https://www.keio.ac.jp/ja/admissions/"
DNC_KYOTSU = "https://www.dnc.ac.jp/kyotsu/"
DNC_PAST = "https://www.dnc.ac.jp/kyotsu/kakomondai/"


def school_index_block() -> str:
    """`/school/` の記事一覧。FAQの後・まとめの前に差し込む。"""
    blocks = []
    for title, key in GROUPS:
        items = [(u, label) for u, label, k in SCHOOL_EXISTING + SCHOOL_NEW if k == key]
        rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)
        blocks.append(f'<h3>{title}</h3><ul class="s49-article-list">{rows}</ul>')
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>志望校×科目の記事一覧</h2>"
        "<p>志望校と科目が決まっている場合は、その組み合わせの記事から読んでください。"
        "各ページは「全大問の通し時間配分」「捨てる問題と取る問題の線引き」"
        "「過去問10年分の回し方」を同じ形で並べています。</p>"
        + "".join(blocks)
        + "<p>まだ志望校が決まっていない場合は、"
        '<a href="/daigaku-juken/">大学受験の塾と学習設計</a>で'
        "入試方式と使う科目を決めてから戻ってくると、読む記事が1つに絞れます。"
        "大学全体の配点・方式・学部別の傾向は"
        '<a href="/specialty/">大学受験の専門対策</a>にあります。'
        "このハブは科目を1つに絞り、通しで解くときの時間と記録を担当します。</p>"
        "</section>")


def pricing_table(context: str) -> str:
    """黒田塾の公開料金。context は3列目（使いどころ）の見出し。"""
    return tbl("黒田塾の料金（税込・月4セット）",
               ["プラン", "月額", context],
               [30, 20, 50],
               [[td("面談のみ", True), td("24,000円"), "時間配分と週の計画だけを整える"],
                [td("授業のみ（週1回）", True), td("30,000円"), "苦手な大問を1つ戻す"],
                [td("面談＋授業（週1回）", True), td("54,990円"), "授業と計画をセットで"],
                [td("面談＋授業（週2回）", True), td("79,990円"), "2科目を並行して厚くする"],
                [td("面談＋授業（週3回）", True), td("104,990円"), "直前期に演習を増やす"]])


KYOTSU_TABLE = tbl(
    "共通テスト（2027年度）の時間・配点と2026年度平均点",
    ["科目", "試験時間", "配点", "2026年度平均点"],
    [40, 22, 14, 24],
    [[td("国語", True), td("90分", True), td("200点", True), td("116.37点", True)],
     [td("数学Ⅰ・A", True), td("70分", True), td("100点", True), td("47.20点", True)],
     [td("数学Ⅱ・B・C", True), td("70分", True), td("100点", True), td("54.52点", True)],
     [td("英語リーディング", True), td("80分", True), td("100点", True), td("62.81点", True)],
     [td("英語リスニング", True), td("解答30分", True), td("100点", True), td("54.65点", True)],
     [td("情報Ⅰ", True), td("60分", True), td("100点", True), td("56.59点", True)]])


def kyotsu_note() -> str:
    return ('<p>出所は大学入試センターの公表資料です。2027年度の日程は'
            f'<a href="{DNC_KYOTSU}" rel="noopener">共通テストの案内</a>、'
            "2026年度の平均点は"
            f'<a href="{DNC_PAST}" rel="noopener">過去問題と平均点</a>で'
            "確認できます。共通テストの得点は自己採点の結果でしか分からないため、"
            "目標点は募集要項の配点と自分の自己採点を並べて決めてください。</p>")


def disclaimer(university: str, extra: str = "") -> str:
    return ('<p>合格を保証するものではありません。このページが示すのは、'
            "通しで解くときの時間の作り方と、記録の残し方です。"
            f"大問の数・試験時間・配点・出題範囲は、{university}が公表する"
            "募集要項と過去問の表紙で確認してください。" + extra + "</p>")
