#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第51弾: C02 高校受験の後半6本と、C03 大学受験ピラー＋前半10本の共通部品。

第50弾の `s50_common`（＝`s49_common`→`s48_common` の組み立て）をそのまま使い、
高校受験・大学受験の「記事一覧（ハブ）」だけを足す。

* 高校受験は第50弾の前半8本に後半6本を足して14本にし、ピラー `/koko-juken/` を完成させる。
* 大学受験は新規ピラー `/daigaku-juken/` に前半10本をぶら下げ、既存の
  `/university-exam/`（サービスページ）・`/specialty/`・`/study-guides/` とは
  軸足を分けて双方向リンクでつなぐ（第52弾で残り5本と `/school/` 4本を足す）。
* 記事一覧は FAQ の後・まとめの前に置き、本文の内部リンクは8〜14本に保つ。
* 数値は黒田塾の公開料金だけを使い、他塾の相場・合格実績・偏差値・入試日程は書かない。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s49_common as C  # noqa: E402
from s49_common import (  # noqa: F401
    checklist, tbl, td, render,
)

KOKO_PILLAR = "/koko-juken/"
DAIGAKU_PILLAR = "/daigaku-juken/"

# C02 高校受験の配下14本（第50弾の8本＋第51弾の6本）
KOKO_CHILDREN = [
    ("/koko-juken/juku-itsukara/", "高校受験の塾はいつから始めるか"),
    ("/koko-juken/chu1/", "中1から塾に通う場合の設計"),
    ("/koko-juken/chu2/", "中2から塾に通う場合の設計"),
    ("/koko-juken/chu3-natsu/", "中3の夏からでも間に合う条件"),
    ("/koko-juken/kobetsu/", "高校受験の個別指導の選び方"),
    ("/koko-juken/online/", "高校受験をオンラインで完結させる"),
    ("/koko-juken/shibouko/", "志望校の決め方（5つの順番）"),
    ("/koko-juken/heigan/", "併願パターンの組み方"),
    ("/koko-juken/suberidome/", "滑り止め校の選び方"),
    ("/koko-juken/suisen/", "推薦・特色選抜の対策"),
    ("/koko-juken/shouronbun/", "高校受験の小論文の書き方"),
    ("/koko-juken/iminasi/", "高校受験の塾が意味ないと言われるとき"),
    ("/koko-juken/yametai/", "中学生が塾を辞めたいと言ったとき"),
    ("/koko-juken/futoko/", "不登校から高校受験するとき"),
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

# C03 大学受験の配下10本（第52弾で kyotsu-test・shouronbun・sogogata・
# juku-hiyou・itsukara と /school/ 4本を足す）
DAIGAKU_CHILDREN = [
    ("/daigaku-juken/keikaku/", "大学受験の学習計画の立て方"),
    ("/daigaku-juken/sankosho-route/", "参考書ルートの組み方"),
    ("/daigaku-juken/kobetsu/", "大学受験の個別指導の選び方"),
    ("/daigaku-juken/online/", "大学受験をオンラインで完結させる"),
    ("/daigaku-juken/dokugaku/", "大学受験を独学で進める自習管理"),
    ("/daigaku-juken/tensaku/", "答案添削の受け方"),
    ("/daigaku-juken/ko3-natsu/", "高3の夏から間に合う条件"),
    ("/daigaku-juken/seiseki-agaranai/", "塾に通っても成績が上がらないとき"),
    ("/daigaku-juken/ronin/", "浪人と予備校の選び方"),
    ("/daigaku-juken/iminasi/", "大学受験の塾が意味ないと言われるとき"),
]

# すでにある大学受験のページ（残して、ピラーからつなぐ）
DAIGAKU_EXISTING = [
    ("/university-exam/", "大学受験の個別指導（サービス）"),
    ("/specialty/", "大学受験の専門対策（志望校別）"),
    ("/study-guides/juku-itsukara/", "大学受験の塾はいつから始めるか"),
    ("/study-guides/juku-hiyo-souba/", "塾の費用相場の読み方"),
    ("/study-guides/dokugaku-susumekata/", "塾なし独学の進め方と限界"),
    ("/study-guides/kou3-aki-maniau/", "高3の秋から間に合うか"),
    ("/study-guides/12gatsu-kara/", "大学受験を12月から始める"),
    ("/study-guides/university-study-plan/", "大学受験の勉強計画（週間例）"),
    ("/study-guides/kobetsu-vs-shudan/", "個別指導と集団塾の違い"),
    ("/study-guides/yobiko-vs-kojinjuku/", "大手予備校と個人塾の違い"),
    ("/study-guides/seiseki-agaranai/", "勉強しても成績が上がらない理由"),
    ("/study-guides/juku-iminashi/", "塾は意味ないと言われる理由"),
    ("/study-guides/shoronbun-kakikata/", "小論文の書き方"),
]

# 第52弾で足す予定（リンクにはせず、一覧の末尾で予告だけする）
DAIGAKU_PLANNED = ["共通テスト対策", "小論文", "総合型選抜", "塾の費用", "予備校はいつから"]


def koko_index_block() -> str:
    """高校受験ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in KOKO_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in KOKO_EXISTING)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>高校受験の記事一覧（塾・受験の進め方）</h2>"
        "<p>このページは中学3年間の全体の設計です。課題が決まっている場合は、"
        "該当する記事に直接進んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>内申・費用・面接・オンライン塾の選び方は、既存の学習ガイドで"
        "詳しく扱っています。このピラーは、中学3年間をどう組み立てるかを"
        "担当します。</p>"
        "</section>")


def daigaku_index_block() -> str:
    """大学受験ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in DAIGAKU_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in DAIGAKU_EXISTING)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>大学受験の記事一覧（塾・受験の進め方）</h2>"
        "<p>このページは大学受験の全体の設計です。科目・時期・塾の形態など、"
        "課題が決まっている場合は該当する記事に進んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>共通テスト対策・小論文・総合型選抜・塾の費用・予備校の開始時期は、"
        "次の更新で追加します。志望校別の対策は"
        '<a href="/specialty/">大学受験の専門対策</a>にそろっています。</p>'
        "</section>")
