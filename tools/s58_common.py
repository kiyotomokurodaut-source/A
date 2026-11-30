#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第58弾: 大学別の推薦・総合型選抜対策（10大学）と `/suisen/` ハブの共通部品。

第57弾までの組み立て（`s49_common`→`s48_common`）をそのまま使い、
このクラスタ固有の部品だけを足す。

* Answer Island（各H2直下の40〜60字の結論言い切り）を `island()` で作る。
  本文の結論ボックスとは別に、H2ごとに「その節の答え」を1文で置く。
* 各ページの軸足は「2027年度（令和9年度）の募集要項で確認できる範囲」に絞る。
  方式名・出願時期・選考要素・併願の可否だけを書き、評定の具体値や合格最低点は
  要項に書かれている範囲を超えて書かない。年度が変われば日程も変わるため、
  すべてのページに「最新の募集要項を必ずご確認ください」「合格を保証するものでは
  ありません」を入れる。
* 大学公式の入試情報ページへ `rel="noopener"` の外部リンクを置く（到達確認は
  2026-12-01）。外部リンクは本文の内部リンク数（8〜14本）には数えない。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
from s49_common import (  # noqa: E402,F401
    checklist, tbl, td, render, check_spec, audit,
)

SUISEN = "/suisen/"
DAIGAKU = "/daigaku-juken/"
SPECIALTY = "/specialty/"
SUISEN_PILLAR = "/specialty/suisen/"
SOGOGATA_PILLAR = "/specialty/sogogata/"

# 大学別ページの一覧（ハブ・パンくず・相互リンクで同じ並びを使う）
UNIVS = [
    ("waseda", "早稲田大学", "早稲田", "/specialty/waseda/"),
    ("keio", "慶應義塾大学", "慶應", "/specialty/keio/"),
    ("sophia", "上智大学", "上智", "/specialty/sophia/"),
    ("meiji", "明治大学", "明治", "/specialty/meiji/"),
    ("aoyama-gakuin", "青山学院大学", "青学", "/specialty/aoyama-gakuin/"),
    ("rikkyo", "立教大学", "立教", "/specialty/rikkyo/"),
    ("chuo", "中央大学", "中央", "/specialty/chuo/"),
    ("hosei", "法政大学", "法政", "/specialty/hosei/"),
    ("tokyo-rika", "東京理科大学", "理科大", "/specialty/tokyo-rika/"),
    ("tsukuba", "筑波大学", "筑波", "/specialty/tsukuba/"),
]

UNIV_PATH = {slug: f"{SUISEN}{slug}/" for slug, *_ in UNIVS}
UNIV_LABEL = {slug: f"{name}の推薦・総合型対策" for slug, name, *_ in UNIVS}


ISLAND_ISSUES: list[tuple[int, str]] = []


def island(text: str) -> str:
    """H2直下の Answer Island（40〜60字の結論言い切り）。"""
    n = len(text)
    if not 40 <= n <= 60:
        ISLAND_ISSUES.append((n, text))
    return f'<p class="s58-island">{text}</p>'


def h2(sid: str, title: str, answer: str) -> str:
    """セクションの開始タグ＋見出し＋Answer Island。"""
    return f'<section id="{sid}"><h2>{title}</h2>' + island(answer)


def ext(url: str, label: str) -> str:
    """大学公式ページへの外部リンク。"""
    return (f'<a href="{url}" target="_blank" rel="noopener">{label}</a>')


def official_note(name: str, *links: tuple[str, str]) -> str:
    """一次情報と免責。各ページの最後の節に置く。"""
    items = "".join(
        f'<li>{ext(url, label)}</li>' for url, label in links)
    return (
        f"<p>方式名・出願時期・選考方法は、{name}が公表している募集要項で"
        "確認できる範囲を書いています。年度が変わると日程も変わりますので、"
        "出願前に必ず最新の募集要項をご確認ください。</p>"
        f'<ul class="s58-sources">{items}</ul>'
        "<p>合格を保証するものではありません。このページが示すのは、"
        "方式を選び、書類と試験の準備をどの順番で進めるかです。"
        "出願資格（学習成績の状況・外国語検定の基準など）は学科ごとに異なるため、"
        "要項の「出願資格・要件」で確認してください。</p>")


def priority_table(rows: list[list[str]]) -> str:
    """「今学期にやること」の3列テーブル。"""
    return tbl("推薦・総合型の準備カレンダー（例）",
               ["時期", "やること", "決めておくこと"],
               [18, 44, 38], rows)


def juken_table(rows: list[list[str]], caption: str) -> str:
    return tbl(caption, ["方式", "対象", "出願時期（2027年度）", "選考の中心"],
               [26, 20, 24, 30], rows)


def pricing_block() -> str:
    """黒田塾の公開料金（税込・月4セット）。"""
    return tbl("黒田塾の料金（税込・月4セット）",
               ["プラン", "月額", "推薦対策での使いどころ"],
               [30, 20, 50],
               [[td("面談のみ", True), td("24,000円"),
                 "出願までの計画と、書類の締切から逆算した週の配分"],
                [td("授業のみ（週1回）", True), td("30,000円"),
                 "小論文か面接のどちらかに絞って回す"],
                [td("面談＋授業（週1回）", True), td("54,990円"),
                 "書類の添削と面接練習を、計画とセットで"],
                [td("面談＋授業（週2回）", True), td("79,990円"),
                 "評定の維持と選考対策を、2科目に分けて並行"],
                [td("面談＋授業（週3回）", True), td("104,990円"),
                 "直前期に、小論文と面接の回数を増やす"]])


def hub_index_block() -> str:
    rows = "".join(
        f'<li><a href="{UNIV_PATH[slug]}">{name}の推薦・総合型対策</a></li>'
        for slug, name, *_ in UNIVS)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>大学別の推薦・総合型対策（10大学）</h2>"
        "<p>志望校が決まっている場合は、その大学のページから読んでください。"
        "方式名・出願時期・選考の組み合わせは大学ごとに違い、"
        "同じ「推薦」でも準備の順番が変わります。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<p>評定・校内選考・時期・費用の考え方は"
        '<a href="/specialty/suisen/">学校推薦型選抜の対策</a>と'
        '<a href="/specialty/sogogata/">総合型選抜の対策</a>に、'
        "書類の書き方は"
        '<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>に'
        "まとめています。このハブは、大学ごとの方式の違いを担当します。</p>"
        "</section>")
