#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第50弾: C02 高校受験ピラー `/koko-juken/` と前半8本の共通部品。

C01（中学受験）と同じ組み立て（`s49_common` → `s48_common`）を使い、
高校受験クラスタの「記事一覧（ハブ）」だけを足す。

* 既存の高校受験ガイド（`/study-guides/koukou-naishin/` など5本）は残し、
  ピラーから「あわせて読みたい」としてつなぐ。軸足は、既存＝単発の論点、
  新規＝1年・3年の設計と運用に置く。
* 記事一覧は FAQ の後・まとめの前に置き、本文の内部リンクは8〜14本に保つ。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s49_common as C  # noqa: E402
from s49_common import (  # noqa: F401
    PILLAR as CHUGAKU_PILLAR, checklist, tbl, td, render,
)

KOKO_PILLAR = "/koko-juken/"

# 前半8本（第51弾で後半6本を足す）
KOKO_CHILDREN = [
    ("/koko-juken/juku-itsukara/", "高校受験の塾はいつから始めるか"),
    ("/koko-juken/chu3-natsu/", "中3の夏からでも間に合う条件"),
    ("/koko-juken/kobetsu/", "高校受験の個別指導の選び方"),
    ("/koko-juken/online/", "高校受験をオンラインで完結させる"),
    ("/koko-juken/shibouko/", "志望校の決め方（5つの順番）"),
    ("/koko-juken/heigan/", "併願パターンの組み方"),
    ("/koko-juken/suisen/", "推薦・特色選抜の対策"),
    ("/koko-juken/iminasi/", "高校受験の塾が意味ないと言われるとき"),
]

# すでにある高校受験のページ（残して、ピラーからつなぐ）
KOKO_EXISTING = [
    ("/study-guides/koukou-naishin/", "高校受験の内申が足りないとき"),
    ("/study-guides/koukou-chu3-aki/", "中3の秋に伸びないとき"),
    ("/study-guides/koukou-juku-hiyo/", "高校受験の塾の費用"),
    ("/study-guides/koukou-juken-online-juku/", "高校受験のオンライン塾の選び方"),
    ("/study-guides/koukou-mensetsu/", "高校受験の面接対策"),
    ("/study-guides/heiganko-kimekata/", "併願校の決め方（日程・費用・レベル）"),
]

# 第51弾でつくる後半（リンクにはしない）
PLANNED = ["小論文", "不登校", "中2から", "中1から", "滑り止め", "塾を辞めたい"]


def index_block() -> str:
    """ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in KOKO_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in KOKO_EXISTING)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>高校受験の記事一覧（塾・受験の進め方）</h2>"
        "<p>このページは全体の設計です。課題が決まっている場合は、"
        "該当する記事に直接進んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>内申・費用・面接・オンライン塾の選び方は、既存の学習ガイドで"
        "詳しく扱っています。このピラーは、中学3年間をどう組み立てるかを"
        "担当します。</p>"
        "</section>")
