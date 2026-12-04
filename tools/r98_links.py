#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r98（2026-12-03）: 大学別推薦ページ第2弾8件の内部リンク接続。冪等。

1. /specialty/ ハブに第2弾セクション（8カード）を追加し、ItemList を 110→118 に。
2. /specialty/suisen/・sogogata・kobo-suisen に第2弾への導線節を追加。
3. 親の大学別ページ8件に推薦ページへの文脈リンク節を追加。
4. /site-map/ に8件のリンクを追加。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

UNIS = [
    ("chiba-suisen", "千葉大", "千葉大の推薦・総合型対策", "学部ごとの学校推薦型・総合型の確認手順と共通テストの要否。", "/specialty/chiba/"),
    ("tsukuba-suisen", "筑波大", "筑波大の推薦・総合型対策", "学群・学類ごとの方式確認と活動材料の言語化。", "/specialty/tsukuba/"),
    ("yokohama-kokuritsu-suisen", "横国大", "横国大の推薦・総合型対策", "学部ごとの方式確認と共通テストの要否で変わる学力配分。", "/specialty/yokohama-kokuritsu/"),
    ("tokyo-toritsu-suisen", "都立大", "都立大の推薦・総合型対策", "学部ごとの方式確認と出願資格の範囲の確認手順。", "/specialty/tokyo-toritsu/"),
    ("saitama-suisen", "埼玉大", "埼玉大の推薦・総合型対策", "学部ごとの方式確認と一般選抜との両立配分。", "/specialty/saitama/"),
    ("hitotsubashi-suisen", "一橋大", "一橋大の推薦・総合型対策", "学校推薦型選抜の確認手順と社会科学を学ぶ理由の言語化。", "/specialty/hitotsubashi/"),
    ("tokyo-gaigo-suisen", "東京外大", "東京外大の推薦・総合型対策", "方式確認と専攻言語・地域への関心の言語化。", "/specialty/tokyo-gaigo/"),
    ("gakushuin-suisen", "学習院", "学習院の推薦・総合型対策", "指定校推薦の校内選考と学部ごとの総合型の確認手順。", "/specialty/gakushuin/"),
]


def card(slug, label, text):
    return (f'<article class="r9-card"><h3><a href="/specialty/{slug}/">{label}</a></h3>'
            f"<p>{text}</p></article>")


def hub() -> None:
    p = PUBLIC / "specialty" / "index.html"
    h = p.read_text(encoding="utf-8")
    if "suisen-universities2" in h:
        print("hub: already applied")
        return
    cards = "".join(card(s, label, text) for s, _n, label, text, _p in UNIS)
    section = (
        '<section id="suisen-universities2"><h2>大学別の推薦・総合型対策（国公立・学習院）</h2>'
        "<p>国公立大学の学校推薦型選抜は、共通テストの要否や出願資格が学部ごとに異なります。"
        "志望大学のページで、区分の確認手順と書類・小論文・面接の準備を整理しています。</p>"
        f'<div class="r9-card-grid">{cards}</div></section>'
    )
    anchor = '<section id="exam-grade">'
    assert anchor in h
    h = h.replace(anchor, section + anchor, 1)
    m = re.search(r'("position":110,"url":"https://kurodaschool\.jp/specialty/ritsumeikan-suisen/","name":"[^"]*"\})\]', h)
    assert m, "hub ItemList tail not found"
    add = "".join(
        ',{"@type":"ListItem","position":%d,"url":%s,"name":%s}'
        % (111 + i, json.dumps(f"{SITE}/specialty/{s}/"), json.dumps(label + "ページ"))
        for i, (s, _n, label, _t, _p) in enumerate(UNIS)
    )
    h = h[:m.start()] + m.group(1) + add + "]" + h[m.end():]
    h = h.replace('"numberOfItems":110', '"numberOfItems":118', 1)
    p.write_text(h, encoding="utf-8")
    print("hub: section + ItemList 110->118")


def hub_pages() -> None:
    links = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a>：{text}</li>'
        for s, _n, label, text, _p in UNIS
    )
    section = (
        '<section id="r98-suisen-universities"><h2>大学別の推薦・総合型対策（国公立・学習院）</h2>'
        "<p>志望大学が決まっている場合は、大学別のページで区分と条件の確認手順を"
        "確認してください。方式は学部ごとに異なるため、大学単位のページから"
        "志望学部の要項へ進む形にしています。</p>"
        f"<ul>{links}</ul></section>"
    )
    for slug in ("suisen", "sogogata", "kobo-suisen"):
        p = PUBLIC / "specialty" / slug / "index.html"
        h = p.read_text(encoding="utf-8")
        if "r98-suisen-universities" in h:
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
        if "r98-suisen-link" in h:
            print(f"{parent}: already applied")
            continue
        section = (
            '<section class="r98-suisen-link" id="r98-suisen-link">'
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
    if "chiba-suisen" in h:
        print("site-map: already applied")
        return
    anchor = '<li><a href="/specialty/suisen/">学校推薦型専門対策</a></li>'
    assert anchor in h
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, _n, label, _t, _p in UNIS
    )
    h = h.replace(anchor, anchor + add, 1)
    p.write_text(h, encoding="utf-8")
    print("site-map: 8 links added")


def main() -> int:
    hub()
    hub_pages()
    parents()
    sitemap_page()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
