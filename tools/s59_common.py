#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第59弾: 「東大・京大・早慶・MARCH・関関同立 × 塾」の受け皿づくりと共通部品。

第58弾までの組み立て（`s49_common`→`s48_common`）をそのまま使い、
このスプリント固有の部品だけを足す。

* 新設ページは「塾をどう選ぶか」に軸足を置く。配点・日程・出題傾向は
  既存の /specialty/<大学>/ と /specialty/kankandoritsu/ が持っているため、
  ここでは重複させず、頼む範囲・費用・併用の設計を担当する。
* 数値は各大学が公表した2027年度（令和9年度）の入試要項・入試ガイドで
  確認できる範囲だけを使う。合格最低点・偏差値・他塾の相場は書かない。
* 5大学群の看板ページ（/todai-juku/ ・ /specialty/kyodai-juku/ ・
  /specialty/sokei-juku/ ・ /specialty/march-juku/ ・
  /specialty/kankandoritsu-juku/）は、H2直下の Answer Island と FAQ で
  「〇〇 塾」の検索意図に答える形に揃える。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
from s58_common import (  # noqa: E402,F401
    checklist, ext, h2, island, juken_table, official_note, pricing_block,
    priority_table, render, tbl, td,
)

TODAY = "2026-12-02"
DAIGAKU = "/daigaku-juken/"
SPECIALTY = "/specialty/"
SCHOOL = "/school/"
SUISEN = "/suisen/"
SCHOOL_PILLAR = "/school/"
SUISEN_PILLAR = "/specialty/suisen/"
SOGOGATA_PILLAR = "/specialty/sogogata/"

# 5大学群の看板ページ（この並びを各ページの内部リンクで共通に使う）
FLAGSHIP = [
    ("/todai-juku/", "東大受験の塾"),
    ("/specialty/kyodai-juku/", "京大の塾"),
    ("/specialty/sokei-juku/", "早慶対策の塾"),
    ("/specialty/march-juku/", "MARCH受験の塾"),
    ("/specialty/kankandoritsu-juku/", "関関同立の塾"),
]

# 関関同立4大学（英語ページ・推薦ページ・導線で同じ並びを使う）
UNIVS = [
    ("doshisha", "同志社大学", "同志社",
     "/specialty/doshisha/", "/school/doshisha-eigo/", "/suisen/doshisha/"),
    ("ritsumeikan", "立命館大学", "立命館",
     "/specialty/ritsumeikan/", "/school/ritsumeikan-eigo/",
     "/suisen/ritsumeikan/"),
    ("kwansei-gakuin", "関西学院大学", "関西学院",
     "/specialty/kwansei-gakuin/", "/school/kwansei-gakuin-eigo/",
     "/suisen/kwansei-gakuin/"),
    ("kansai", "関西大学", "関西",
     "/specialty/kansai/", "/school/kansai-eigo/", "/suisen/kansai/"),
]

EIGO_LABEL = {slug: f"{name}の英語対策" for slug, name, *_ in UNIVS}
SUISEN_LABEL = {slug: f"{name}の推薦・総合型対策" for slug, name, *_ in UNIVS}

KYODAI_SUISEN = "/suisen/kyodai/"
KYODAI_SUISEN_LABEL = "京都大学の特色入試対策"


def flagship_links(exclude: str = "") -> str:
    """5大学群の看板ページへの内部リンク（本文用）。"""
    items = [(u, label) for u, label in FLAGSHIP if u != exclude]
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def eigo_links(exclude: str = "") -> str:
    items = [(u, EIGO_LABEL[s]) for s, _n, _sh, _sp, u, _su in UNIVS
             if u != exclude]
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def suisen_links(exclude: str = "") -> str:
    items = [(u, SUISEN_LABEL[s]) for s, _n, _sh, _sp, _e, u in UNIVS
             if u != exclude]
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def keiyaku_table() -> str:
    """関関同立4大学の文系3教科と英語の配点（2027年度・要項/ガイド）。"""
    return tbl(
        "2027年度 関関同立 文系3教科の総点と英語の配点（各大学の入試要項・入試ガイド）",
        ["大学", "文系3教科の総点", "英語の配点・時間", "英語の条件"],
        [18, 26, 26, 30],
        [
            [td("同志社", True), "500点（全学部・学部個別）",
             "200点／100分", "法学部・経済学部は80点の基準点。79点以下は不合格"],
            [td("立命館", True), "320点（全学統一）・370点（学部個別配点）",
             "120点／80分", "基準点なし。IR方式（英語資格試験利用型）がある"],
            [td("関西学院", True), "550点（全学部）・600点（学部個別）",
             "200〜300点", "傾斜配点型は学部で英語200〜300点。資格利用の3教科型がある"],
            [td("関西", True), "450点（全学日程1・2）",
             "200点／90分（全学日程1）・150点（全学日程2）",
             "2教科型［英語外部試験利用方式］はCEFR B1以上で加点"],
        ])


def pricing_block_s59(header: str, uses: list[str]) -> str:
    """黒田塾の公開料金（税込・月4セット）。3列目はページの文脈に合わせる。"""
    assert len(uses) == 5, uses
    plans = [("面談のみ", "24,000円"), ("授業のみ（週1回）", "30,000円"),
             ("面談＋授業（週1回）", "54,990円"), ("面談＋授業（週2回）", "79,990円"),
             ("面談＋授業（週3回）", "104,990円")]
    return tbl("黒田塾の料金（税込・月4セット）",
               ["プラン", "月額", header], [30, 20, 50],
               [[td(name, True), td(price), use]
                for (name, price), use in zip(plans, uses)])


def kyouiku_note() -> str:
    """対応科目の線引き（全ページ共通の文言）。"""
    return ("<p>対応科目は英語・数学（算数）・国語・社会・小論文・面接です。"
            "大学二次試験レベルの理科は指導対象外のため、理科が中心の学部は"
            "学校・予備校と分担する前提で相談してください。</p>"
            "<p>合格を保証するものではありません。配点・科目・日程・出願資格は"
            "各大学の募集要項が正本です。年度が変われば条件も変わるため、"
            "出願前に必ず最新の要項で確認してください。</p>")


def hub_block_school() -> str:
    """/school/ に置く、関関同立4大学の英語ページの一覧。"""
    rows = "".join(
        f'<li><a href="{e}">{name}の英語対策</a></li>'
        for _s, name, _sh, _sp, e, _su in UNIVS)
    return (
        "<!-- s59:school-list:start -->"
        '<section class="s49-articles"><h3>関関同立の英語（4大学）</h3>'
        "<p>関関同立は英語の配点と試験時間が大学で違います。同志社は100分200点、"
        "立命館は80分120点、関西学院は方式により200〜300点、関西大学は90分200点です。"
        "同じ「英語の対策」でも、時間配分から作り直す必要があります。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "</section>"
        "<!-- s59:school-list:end -->")


def hub_block_suisen() -> str:
    """/suisen/ に置く、関関同立4大学と京都大学の推薦ページの一覧。"""
    rows = "".join(
        f'<li><a href="{s}">{name}の推薦・総合型対策</a></li>'
        for _slug, name, _sh, _sp, _e, s in UNIVS)
    return (
        "<!-- s59:suisen-list:start -->"
        '<section class="s49-articles"><h2>関関同立と京都大学の推薦・総合型（5大学）</h2>'
        '<p class="s58-island">関関同立4大学は9月〜11月、京都大学は書類・共通テスト・考査の3層で選ばれます。</p>'
        "<p>関関同立は方式の名前も出願時期も大学で違います。同志社と関西大学は"
        "9月上旬に出願し、10月に2次選考、11月に発表という流れです。"
        "京都大学は全学部・学科で特色入試を実施し、書類審査に共通テストと"
        "学部ごとの考査を組み合わせます。</p>"
        f'<ul class="s49-article-list">{rows}'
        f'<li><a href="{KYODAI_SUISEN}">{KYODAI_SUISEN_LABEL}</a></li></ul>'
        "</section>"
        "<!-- s59:suisen-list:end -->")


def hub_block_specialty() -> str:
    """/specialty/ に置く、5大学群の塾ページの一覧。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in FLAGSHIP)
    return (
        "<!-- s59:specialty-list:start -->"
        '<section class="s49-articles"><h2>5大学群の塾選び（東大・京大・早慶・MARCH・関関同立）</h2>'
        "<p>出題傾向と配点は大学別の専門対策ページ、塾に何を頼むかは"
        "こちらの5ページで確認できます。志望校が決まっている場合は、"
        "その大学群のページから読んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "</section>"
        "<!-- s59:specialty-list:end -->")


def hub_block_daigaku() -> str:
    """/daigaku-juken/ に置く、5大学群の塾ページへの案内。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in FLAGSHIP)
    return (
        "<!-- s59:daigaku-link:start -->"
        "<h3>5大学群（東大・京大・早慶・MARCH・関関同立）の塾選び</h3>"
        "<p>志望校の配点と日程を並べたうえで、塾に頼む範囲を決める手順を"
        "大学群ごとにまとめています。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<!-- s59:daigaku-link:end -->")


def hub_block_university() -> str:
    """/university-exam/ に置く、5大学群の塾ページへの案内。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in FLAGSHIP)
    return (
        "<!-- s59:university-link:start -->"
        '<section><h2>大学群ごとの塾の選び方</h2>'
        "<p>東大・京大・早慶・MARCH・関関同立は、配点も日程も塾に頼む範囲も"
        "変わります。志望校の大学群から、塾に何を頼むかを確認してください。</p>"
        f'<ul class="s49-article-list">{rows}</ul></section>'
        "<!-- s59:university-link:end -->")


def list_check() -> None:
    """生成前の一覧整合（パスの重複・系列の取り違え）を確認する。"""
    paths = [u for u, _ in FLAGSHIP] + [e for *_x, e, _s in UNIVS] + \
            [s for *_x, s in UNIVS] + [KYODAI_SUISEN]
    assert len(paths) == len(set(paths)), "duplicated path in s59 lists"
    for slug, name, short, spec, eigo, suisen in UNIVS:
        assert spec.startswith(SPECIALTY) and eigo.startswith(SCHOOL) \
            and suisen.startswith(SUISEN), slug
    assert S49 is not None
