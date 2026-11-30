#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第52弾: C03大学受験の残り5本、志望校別の数学 `/school/` 5本、
C05/C06の学習ガイド5本の共通部品。

第51弾の `s51_common`（＝`s49_common`→`s48_common` の組み立て）をそのまま使い、
大学受験ピラーの記事一覧に「第52弾の5本」と「志望校別の数学」の節を足す。

* 大学受験ピラーは第51弾の10本に5本を加えた15本で作り直し、
  `/school/` へは「志望校別の数学」の小見出しでつなぐ。
* `/school/` は志望校別の数学のハブ（4本）。ピラーからだけでなく、
  `/specialty/`・`/site-map/` からも導線を置く。
* 記事一覧は FAQ の後・まとめの前に置き、本文の内部リンクは8〜14本に保つ。
* 数値は黒田塾の公開料金、文部科学省の学習費調査の公表値、
  自前の東大文系数学50年データ（`todai_bunkei_math_data`）だけを使う。
  他塾の月謝・偏差値・合格最低点・合格実績・入試日程・配点は書かない。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s49_common as C  # noqa: E402
import s51_common as S51  # noqa: E402
from s49_common import (  # noqa: F401
    checklist, tbl, td, render,
)

DAIGAKU_PILLAR = "/daigaku-juken/"
SCHOOL_HUB = "/school/"

# C03 大学受験の配下15本（第51弾の10本＋第52弾の5本）
DAIGAKU_CHILDREN = list(S51.DAIGAKU_CHILDREN) + [
    ("/daigaku-juken/kyotsu-test/", "共通テスト対策の年間設計"),
    ("/daigaku-juken/shouronbun/", "大学受験の小論文対策"),
    ("/daigaku-juken/sogogata/", "総合型選抜の対策"),
    ("/daigaku-juken/juku-hiyou/", "大学受験の塾の費用"),
    ("/daigaku-juken/itsukara/", "大学受験の予備校はいつから始めるか"),
]

DAIGAKU_EXISTING = S51.DAIGAKU_EXISTING

# 志望校別の数学（第52弾）
SCHOOL_CHILDREN = [
    ("/school/todai-bunkei-sugaku/", "東大文系数学の対策（50年・200問の出題分野から）"),
    ("/school/waseda-bunkei-sugaku/", "早稲田の文系数学の対策"),
    ("/school/march-bunkei-sugaku/", "MARCHの文系数学の対策"),
    ("/school/igakubu-sugaku/", "医学部の数学の対策"),
]


def daigaku_index_block() -> str:
    """大学受験ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in DAIGAKU_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in DAIGAKU_EXISTING)
    school = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in SCHOOL_CHILDREN)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>大学受験の記事一覧（塾・受験の進め方）</h2>"
        "<p>このページは大学受験の全体の設計です。科目・時期・塾の形態など、"
        "課題が決まっている場合は該当する記事に進んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>志望校別の数学（科目を絞った対策）</h3>"
        f'<ul class="s49-article-list">{school}</ul>'
        "<p>志望校が決まっている場合の数学は、出題の傾向と時間配分から逆算します。"
        "4本の記事は<a href=\"/school/\">志望校別の数学の一覧</a>にまとめています。</p>"
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>共通テスト・小論文・総合型選抜・塾の費用・予備校の開始時期は、"
        "このピラー配下の記事で扱っています。志望校別の配点と対策は"
        '<a href="/specialty/">大学受験の専門対策</a>にそろっています。</p>'
        "</section>")


def school_index_block() -> str:
    """`/school/` の記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in SCHOOL_CHILDREN)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>志望校別の数学の記事一覧</h2>"
        "<p>志望校が決まっている場合は、その大学・学部の記事から読んでください。"
        "まだ決まっていない場合は、"
        '<a href="/daigaku-juken/">大学受験の塾と学習設計</a>で'
        "科目と時間の配分を決めてから戻ってくると、読み方が定まります。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<p>国語・英語・社会を含めた大学別の対策は"
        '<a href="/specialty/">大学受験の専門対策</a>にあります。'
        "このハブは数学の1科目に絞り、出題の傾向と時間配分の作り方を担当します。</p>"
        "</section>")
