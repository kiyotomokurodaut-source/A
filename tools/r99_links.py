#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r99（2026-12-03）: 大学別推薦ページ第3弾10件の内部リンク接続。冪等。

1. /specialty/ ハブに第3弾セクション（10カード）を追加し、ItemList を 118→128 に。
2. /specialty/suisen/・sogogata・kobo-suisen に第3弾への導線節を追加。
3. 親の大学別ページ10件に推薦ページへの文脈リンク節を追加。
4. /site-map/ に10件のリンクを追加。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

UNIS = [
    ("nihon-suisen", "日本", "日本大の推薦・総合型対策", "学部・学科ごとの方式確認と校内選考の準備。", "/specialty/nihon/"),
    ("toyo-suisen", "東洋", "東洋大の推薦・総合型対策", "社会課題と学部の学びの接続の言語化。", "/specialty/toyo/"),
    ("komazawa-suisen", "駒澤", "駒澤大の推薦・総合型対策", "学部の学びと自分の関心の接続の言語化。", "/specialty/komazawa/"),
    ("senshu-suisen", "専修", "専修大の推薦・総合型対策", "実社会の出来事と学部の学びの接続の言語化。", "/specialty/senshu/"),
    ("seikei-suisen", "成蹊", "成蹊大の推薦・総合型対策", "学部ごとの方式確認と校内選考の準備。", "/specialty/seikei/"),
    ("seijo-suisen", "成城", "成城大の推薦・総合型対策", "文系学部の学びのテーマの言語化。", "/specialty/seijo/"),
    ("meiji-gakuin-suisen", "明治学院", "明治学院大の推薦・総合型対策", "学びたい分野と社会への関わり方の言語化。", "/specialty/meiji-gakuin/"),
    ("tsuda-suisen", "津田塾", "津田塾大の推薦・総合型対策", "英語と国際的な学びへの関心の言語化。", "/specialty/tsuda/"),
    ("tokyo-joshi-suisen", "東京女子", "東京女子大の推薦・総合型対策", "文系の学びのテーマの絞り込み。", "/specialty/tokyo-joshi/"),
    ("nihon-joshi-suisen", "日本女子", "日本女子大の推薦・総合型対策", "学科ごとの学びと自分の関心の接続。", "/specialty/nihon-joshi/"),
]


def card(slug, label, text):
    return (f'<article class="r9-card"><h3><a href="/specialty/{slug}/">{label}</a></h3>'
            f"<p>{text}</p></article>")


def hub() -> None:
    p = PUBLIC / "specialty" / "index.html"
    h = p.read_text(encoding="utf-8")
    if "suisen-universities3" in h:
        print("hub: already applied")
        return
    cards = "".join(card(s, label, text) for s, _n, label, text, _p in UNIS)
    section = (
        '<section id="suisen-universities3"><h2>大学別の推薦・総合型対策（日東駒専・成成明学・女子大）</h2>'
        "<p>日東駒専・成成明学・女子大の推薦・総合型選抜は、学部ごとに実施の有無と選考方法が異なります。"
        "志望大学のページで、区分の確認手順と書類・小論文・面接の準備を整理しています。</p>"
        f'<div class="r9-card-grid">{cards}</div></section>'
    )
    anchor = '<section id="exam-grade">'
    assert anchor in h
    h = h.replace(anchor, section + anchor, 1)
    m = re.search(r'("position":118,"url":"https://kurodaschool\.jp/specialty/gakushuin-suisen/","name":"[^"]*"\})\]', h)
    assert m, "hub ItemList tail not found"
    add = "".join(
        ',{"@type":"ListItem","position":%d,"url":%s,"name":%s}'
        % (119 + i, json.dumps(f"{SITE}/specialty/{s}/"), json.dumps(label + "ページ"))
        for i, (s, _n, label, _t, _p) in enumerate(UNIS)
    )
    h = h[:m.start()] + m.group(1) + add + "]" + h[m.end():]
    h = h.replace('"numberOfItems":118', '"numberOfItems":128', 1)
    p.write_text(h, encoding="utf-8")
    print("hub: section + ItemList 118->128")


def hub_pages() -> None:
    links = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a>：{text}</li>'
        for s, _n, label, text, _p in UNIS
    )
    section = (
        '<section id="r99-suisen-universities"><h2>大学別の推薦・総合型対策（日東駒専・成成明学・女子大）</h2>'
        "<p>志望大学が決まっている場合は、大学別のページで区分と条件の確認手順を"
        "確認してください。方式は学部ごとに異なるため、大学単位のページから"
        "志望学部の要項へ進む形にしています。</p>"
        f"<ul>{links}</ul></section>"
    )
    for slug in ("suisen", "sogogata", "kobo-suisen"):
        p = PUBLIC / "specialty" / slug / "index.html"
        h = p.read_text(encoding="utf-8")
        if "r99-suisen-universities" in h:
            print(f"{slug}: already applied")
            continue
        anchor = '<section id="faq">'
        assert anchor in h, slug
        h = h.replace(anchor, section + anchor, 1)
        p.write_text(h, encoding="utf-8")
        print(f"{slug}: section added")


def parents() -> None:
    for slug, name, _label, _text, parent in UNIS:
        p = PUBLIC / parent.strip("/") / "index.html"
        h = p.read_text(encoding="utf-8")
        if "r99-suisen-link" in h:
            print(f"{parent}: already applied")
            continue
        section = (
            '<section class="r99-suisen-link" id="r99-suisen-link">'
            f"<h2>{name}の推薦・総合型選抜を目指す方へ</h2>"
            f"<p>{name}の学校推薦型選抜・総合型選抜は、学部ごとに方式と出願条件が"
            "異なります。区分の確認手順、評定の見方、書類・小論文・面接の準備は"
            f'<a href="/specialty/{slug}/">{name}の推薦・総合型対策</a>で'
            "整理しています。一般選抜の対策と合わせて、使える選抜を先に確定させる"
            "ことが配分を決める前提です。</p></section>"
        )
        for anchor in ('<section id="faq">', '<nav aria-label="関連ページ"'):
            if anchor in h:
                h = h.replace(anchor, section + anchor, 1)
                break
        else:
            raise AssertionError(f"no anchor in {parent}")
        p.write_text(h, encoding="utf-8")
        print(f"{parent}: link section added")


def sitemap_page() -> None:
    p = PUBLIC / "site-map" / "index.html"
    h = p.read_text(encoding="utf-8")
    if "nihon-suisen" in h:
        print("site-map: already applied")
        return
    anchor = '<li><a href="/specialty/suisen/">学校推薦型専門対策</a></li>'
    assert anchor in h
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, _n, label, _t, _p in UNIS
    )
    h = h.replace(anchor, anchor + add, 1)
    p.write_text(h, encoding="utf-8")
    print("site-map: 10 links added")


def main() -> int:
    hub()
    hub_pages()
    parents()
    sitemap_page()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
