#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第49弾: C01 中学受験ピラー `/chugaku-juken/` と前半12本の共通部品。

第48弾の `s48_common`（組み立て・監査・LINE導線）をそのまま使い、
このクラスタ固有の「記事一覧（ハブ）」だけを足す。

* 記事一覧は FAQ の後・まとめの前に置く。監査（本文内リンク8〜14本）は
  目次から FAQ までを数えるため、13本のハブ一覧を本文中に置くと本数が
  溢れる。ピラーから配下すべてへリンクを張りつつ、本文のリンク設計は
  8〜14本に保つための配置。
* 数値は黒田塾の公開料金（build.py の PRICING・単発メニュー）だけを使い、
  中学受験の費用・偏差値・合格実績の外部統計は書かない。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s48_common as C  # noqa: E402
from s48_common import (  # noqa: F401
    SITE, TODAY, LINE, OA, esc, tbl, td, checklist, faq_html, line_module,
    prefill_text, graph_builder, body_text, internal_links, check_spec, audit,
)

PILLAR = "/chugaku-juken/"

# 今回つくる前半12本（ピラー配下）。第50弾で後半を足す前提で並べる。
CHILDREN = [
    ("/chugaku-juken/juku-nashi/", "中学受験を塾なしで進める条件"),
    ("/chugaku-juken/tekisei-kensa/", "公立中高一貫の適性検査対策"),
    ("/chugaku-juken/mensetsu/", "中学受験の面接対策"),
    ("/chugaku-juken/kobetsu/", "中学受験の個別指導の選び方"),
    ("/chugaku-juken/online/", "中学受験のオンライン塾"),
    ("/chugaku-juken/sho4/", "小学4年生の塾と1年の組み立て"),
    ("/chugaku-juken/sho5/", "小学5年から塾に入る場合"),
    ("/chugaku-juken/sho6-maniau/", "小学6年からでも間に合う条件"),
    ("/chugaku-juken/sansu-nigate/", "中学受験の算数が苦手なとき"),
    ("/chugaku-juken/shukudai/", "塾の宿題が終わらないとき"),
    ("/chugaku-juken/kakomon/", "中学受験の過去問の使い方"),
    ("/chugaku-juken/iminasi/", "中学受験の塾が意味ないと言われるとき"),
    # 第50弾で追加（後半9本）
    ("/chugaku-juken/juku-yasui/", "中学受験の塾は安いほど良いのか"),
    ("/chugaku-juken/tenshuku/", "中学受験の転塾"),
    ("/chugaku-juken/tsuiteikenai/", "中学受験で塾についていけないとき"),
    ("/chugaku-juken/yametai/", "中学受験の塾を辞めたいと言われたとき"),
    ("/chugaku-juken/oya-support/", "中学受験の親のサポート"),
    ("/chugaku-juken/stress/", "中学受験のストレス"),
    ("/chugaku-juken/kokugo-kijutsu/", "中学受験の国語の記述"),
    ("/chugaku-juken/hensachi/", "中学受験の偏差値が上がらないとき"),
    ("/chugaku-juken/ganzho/", "中学受験の願書の書き方"),
]

# すでにある中学受験のページ（残して、ピラーから文脈リンクでつなぐ）
EXISTING = [
    ("/junior-high-exam/", "中学受験の家庭教師・学習管理（塾との併用）"),
    ("/study-guides/chugaku-juku-itsukara/", "中学受験の塾はいつから始めるか"),
    ("/study-guides/chugaku-juku-hiyo/", "中学受験の塾の費用と総額の出し方"),
    ("/study-guides/chugaku-juku-follow/", "集団塾のフォローを週1〜2回で組む"),
    ("/study-guides/chugaku-shou6-aki-nobinai/", "小6の秋に伸びないときの直し方"),
    ("/study-guides/kakomon-start-timing/", "過去問はいつから解くか（中学・大学共通）"),
    ("/study-guides/chugaku-juken-12gatsu-shutsugan/", "12月に出願が始まる学校の一覧"),
]

# 第50弾で後半9本を CHILDREN に足した（PLANNED は空）。
PLANNED: list[str] = []


def index_block(spec: dict) -> str:
    """ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(
        f'<li><a href="{url}">{label}</a></li>' for url, label in CHILDREN)
    old = "".join(
        f'<li><a href="{url}">{label}</a></li>' for url, label in EXISTING)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>中学受験の記事一覧（塾・受験の進め方）</h2>"
        "<p>このページから、課題別の記事に進めます。上から順に読む必要はなく、"
        "いま困っている項目を1つ選んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>塾の開始時期と費用は既存の学習ガイドで詳しく扱っています。"
        "このピラーは「塾をどう使うか」の設計を担当します。</p>"
        "</section>")


def render(spec: dict) -> str:
    """s48 の組み立てでページを作り、ピラーだけ記事一覧を差し込む。"""
    html = C.render(spec)
    if spec.get("index_block"):
        anchor = '<section id="summary">'
        assert anchor in html, spec["path"]
        html = html.replace(anchor, spec["index_block"] + anchor, 1)
    return html
