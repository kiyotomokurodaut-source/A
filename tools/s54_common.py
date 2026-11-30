#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第54弾: C14 学習計画ピラー `/plan/` と配下6本、C15 不登校・独学・通信と
C17 保護者の学習ガイド8本の共通部品。

第53弾の `s53_common`（＝`s52_common`→`s51_common`→`s49_common`→`s48_common` の
組み立て）をそのまま使い、このクラスタ固有の「記事一覧（ハブ）」と共通の数値だけを足す。

* `/plan/` は学習計画・計画表・週間スケジュール・模試の復習・記録・過去問の
  親ページ。既存の `weekly-study-plan`・`mock-exam-review`・`daigaku-juken/keikaku`
  などは残し、軸足を分けて双方向リンクでつなぐ。
* C15/C17 の8本は `/study-guides/` 配下。既存の `juku-awanai-sign`・
  `parents-koekake`・`parents-mock-exam-bad-result`・`/koko-juken/futoko/`・
  `/specialty/tsushin-kou/` と重ならない角度に絞る（各ページ冒頭で明記）。
* 数値は黒田塾の公開料金（`build.py` の PRICING と同じ5プラン）と、
  文部科学省「令和5年度子供の学習費調査」の学習塾費だけを使う。
  他塾の月謝・偏差値・合格実績・合格最低点・入試日程・出席扱いの要件は書かない。
* 記事一覧は FAQ の後・まとめの前に置き、本文の内部リンクは8〜14本に保つ。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s53_common as S53  # noqa: E402
from s53_common import (  # noqa: F401
    MEXT_NOTE, MEXT_ROWS, MEXT_URL, PLANS, checklist, mext_table, plan_table, tbl, td,
)

PLAN = "/plan/"
GUIDES = "/study-guides/"

# C14 学習計画の配下6本
PLAN_CHILDREN = [
    ("/plan/keikakuhyou/", "受験の計画表の作り方（1枚にまとめる）"),
    ("/plan/1week-chuugakusei/", "中学生の1週間の勉強スケジュール"),
    ("/plan/moshi-fukushuu/", "模試の復習の方法（日程と量の設計）"),
    ("/plan/hensachi-ageru/", "偏差値を上げる勉強法（正答率帯で決める）"),
    ("/plan/kiroku/", "勉強の記録のつけ方（3種類だけで足りる）"),
    ("/plan/kakomon-nannen/", "過去問は何年分やるか"),
]

# すでにある計画・復習・記録のページ（残して、ピラーから文脈リンクでつなぐ）
PLAN_EXISTING = [
    ("/study-guides/weekly-study-plan/", "学習計画表の作り方と週間計画（テンプレート）"),
    ("/study-guides/university-study-plan/", "大学受験の勉強計画（24時間の週間例）"),
    ("/study-guides/mock-exam-review/", "模試の復習（失点原因の整理とシート）"),
    ("/study-guides/kou3-nenkan-schedule/", "高3の年間スケジュール"),
    ("/study-guides/kakomon-start-timing/", "過去問はいつから解くか"),
    ("/daigaku-juken/keikaku/", "大学受験の計画の4階層（年→月→週→日）"),
]

# C15/C17 の8本（/study-guides/ 配下）
GUIDES_CHILDREN = [
    ("/study-guides/futoko-daigaku-juken/", "不登校から大学受験するときの制度と出願",
     "不登校 大学受験の制度・出願・学習の組み立て"),
    ("/study-guides/juku-ikenai-online/", "塾に行けないときのオンラインの使い方",
     "塾 行けない 理由別に、オンラインで解決できること"),
    ("/study-guides/tsushinsei-daigaku-juken/", "通信制高校から大学受験するときの手続き",
     "通信制 大学受験の単位・調査書・出願"),
    ("/study-guides/juku-awanai-ko/", "塾が合わない子のタイプ別の合わせ方",
     "塾 合わない 子の5類型と、調整と代替"),
    ("/study-guides/juken-oya-dekirukoto/", "受験で親ができること・親のストレス",
     "受験 親 できること4つと、親のストレス"),
    ("/study-guides/moshi-kekka-mikata/", "模試の結果の見方（結果票の読み方）",
     "模試 結果 見方の5つの数字"),
    ("/study-guides/kodomo-yaruki-koekake/", "子どものやる気を引き出す声かけ",
     "子ども やる気 声かけの型"),
    ("/study-guides/juku-dai-takai-tomobataraki/", "塾代が高いと感じたとき（共働きの家計）",
     "塾 代 高い 共働きの費用と時間"),
]


def plan_index_block() -> str:
    """学習計画ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in PLAN_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in PLAN_OLD)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>学習計画の記事一覧</h2>"
        "<p>このページは計画の全体像です。決めたいことが1つに絞れている場合は、"
        "該当する記事から読んでください。「計画を立てる」「模試を復習する」"
        "「記録する」「過去問を回す」の4つに分かれています。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>計画表のテンプレート、大学受験の週間例、模試の失点原因の整理シートは"
        "既存の学習ガイドにあります。このピラーは「どの順番で、どれだけやるか」を"
        "決める部分を担当します。</p>"
        "</section>")


# 既存ページ（記事一覧に出す順）
PLAN_OLD = PLAN_EXISTING


def guides_note() -> str:
    return (
        '<!-- s54:guides-note:start -->'
        '<p class="s49-guides-note">計画表・週間スケジュール・模試の復習・記録・過去問の'
        "回し方は<a href=\"/plan/\">受験の学習計画</a>に、"
        "不登校・通信制からの受験は"
        '<a href="/study-guides/futoko-daigaku-juken/">不登校から大学受験</a>・'
        '<a href="/study-guides/tsushinsei-daigaku-juken/">通信制から大学受験</a>、'
        "保護者の関わり方は"
        '<a href="/study-guides/juken-oya-dekirukoto/">受験で親ができること</a>に'
        "まとめています。</p><!-- s54:guides-note:end -->")


def plan_note() -> str:
    """`/plan/` 配下の記事の末尾に置く、ピラーへ戻す案内。"""
    return ('<p class="s48-more">学習計画の全体（期間・単位・記録の3層）は'
            '<a href="/plan/">受験の学習計画</a>にまとめています。</p>')
