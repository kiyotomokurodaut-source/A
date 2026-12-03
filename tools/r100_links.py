#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r100（2026-12-03）: 大学別推薦ページ第4弾12件の内部リンク接続。冪等。

1. /specialty/ ハブに第4弾セクション（12カード）を追加し、ItemList を 128→140 に。
2. /specialty/suisen/・sogogata・kobo-suisen に第4弾への導線節を追加。
3. 親ページ（産近甲龍4件はグループページ共有）に推薦ページへの文脈リンク節を追加。
4. /site-map/ に12件のリンクを追加。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

# slug, 表示名, カード見出し, カード本文, 親ページ, 親ページ内表記
UNIS = [
    ("tohoku-suisen", "東北", "東北大の推薦・総合型対策", "AO入試の段階選考と共通テストの配分設計。", "/specialty/tohoku-dai/", "東北大学"),
    ("hokudai-suisen", "北大", "北大の推薦・総合型対策", "フロンティア入試と学校推薦型の使い分け。", "/specialty/hokudai/", "北海道大学"),
    ("kobe-suisen", "神戸", "神戸大の推薦・総合型対策", "「志」特別選抜の書類と学力の配分設計。", "/specialty/kobe/", "神戸大学"),
    ("ochanomizu-suisen", "お茶の水女子", "お茶の水女子大の推薦・総合型対策", "新フンボルト入試の探究の言語化。", "/specialty/ochanomizu/", "お茶の水女子大学"),
    ("tokyo-gakugei-suisen", "東京学芸", "東京学芸大の推薦・総合型対策", "教員志望の理由と専攻の学びの接続。", "/specialty/tokyo-gakugei/", "東京学芸大学"),
    ("tokyo-rika-suisen", "東京理科", "東京理科大の推薦・総合型対策", "学力試験と書類の配分設計。", "/specialty/tokyo-rika/", "東京理科大学"),
    ("icu-suisen", "ICU", "ICUの推薦・総合型対策", "リベラルアーツで深める問いの言語化。", "/specialty/icu/", "国際基督教大学"),
    ("dokkyo-suisen", "獨協", "獨協大の推薦・総合型対策", "語学の学びへの関心の言語化。", "/specialty/dokkyo/", "獨協大学"),
    ("kyoto-sangyo-suisen", "京都産業", "京都産業大の推薦・総合型対策", "学部ごとの方式確認と校内選考の準備。", "/specialty/sankinkoryu/", "京都産業大学"),
    ("kindai-suisen", "近畿", "近畿大の推薦・総合型対策", "学部ごとの方式確認と校内選考の準備。", "/specialty/sankinkoryu/", "近畿大学"),
    ("konan-suisen", "甲南", "甲南大の推薦・総合型対策", "学部の学びと自分の関心の接続の言語化。", "/specialty/sankinkoryu/", "甲南大学"),
    ("ryukoku-suisen", "龍谷", "龍谷大の推薦・総合型対策", "学部の学びと自分の関心の接続の言語化。", "/specialty/sankinkoryu/", "龍谷大学"),
]


def card(slug, label, text):
    return (f'<article class="r9-card"><h3><a href="/specialty/{slug}/">{label}</a></h3>'
            f"<p>{text}</p></article>")


def hub() -> None:
    p = PUBLIC / "specialty" / "index.html"
    h = p.read_text(encoding="utf-8")
    if "suisen-universities4" in h:
        print("hub: already applied")
        return
    cards = "".join(card(s, label, text) for s, _n, label, text, _p, _f in UNIS)
    section = (
        '<section id="suisen-universities4"><h2>大学別の推薦・総合型対策（国立・東京理科・ICU・産近甲龍）</h2>'
        "<p>国立大学・東京理科大学・ICU・産近甲龍の推薦・総合型選抜は、学部ごとに実施の有無と選考方法が異なります。"
        "志望大学のページで、区分の確認手順と書類・小論文・面接の準備を整理しています。</p>"
        f'<div class="r9-card-grid">{cards}</div></section>'
    )
    anchor = '<section id="exam-grade">'
    assert anchor in h
    h = h.replace(anchor, section + anchor, 1)
    m = re.search(r'("position":128,"url":"https://kurodaschool\.jp/specialty/nihon-joshi-suisen/","name":"[^"]*"\})\]', h)
    assert m, "hub ItemList tail not found"
    add = "".join(
        ',{"@type":"ListItem","position":%d,"url":%s,"name":%s}'
        % (129 + i, json.dumps(f"{SITE}/specialty/{s}/"), json.dumps(label + "ページ"))
        for i, (s, _n, label, _t, _p, _f) in enumerate(UNIS)
    )
    h = h[:m.start()] + m.group(1) + add + "]" + h[m.end():]
    h = h.replace('"numberOfItems":128', '"numberOfItems":140', 1)
    p.write_text(h, encoding="utf-8")
    print("hub: section + ItemList 128->140")


def hub_pages() -> None:
    links = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a>：{text}</li>'
        for s, _n, label, text, _p, _f in UNIS
    )
    section = (
        '<section id="r100-suisen-universities"><h2>大学別の推薦・総合型対策（国立・東京理科・ICU・産近甲龍）</h2>'
        "<p>志望大学が決まっている場合は、大学別のページで区分と条件の確認手順を"
        "確認してください。方式は学部ごとに異なるため、大学単位のページから"
        "志望学部の要項へ進む形にしています。</p>"
        f"<ul>{links}</ul></section>"
    )
    for slug in ("suisen", "sogogata", "kobo-suisen"):
        p = PUBLIC / "specialty" / slug / "index.html"
        h = p.read_text(encoding="utf-8")
        if "r100-suisen-universities" in h:
            print(f"{slug}: already applied")
            continue
        anchor = '<section id="faq">'
        assert anchor in h, slug
        h = h.replace(anchor, section + anchor, 1)
        p.write_text(h, encoding="utf-8")
        print(f"{slug}: section added")


def parents() -> None:
    for slug, _name, _label, _text, parent, formal in UNIS:
        p = PUBLIC / parent.strip("/") / "index.html"
        h = p.read_text(encoding="utf-8")
        sec_id = f"r100-suisen-link-{slug}"
        if sec_id in h:
            print(f"{parent} ({slug}): already applied")
            continue
        section = (
            f'<section class="r100-suisen-link" id="{sec_id}">'
            f"<h2>{formal}の推薦・総合型選抜を目指す方へ</h2>"
            f"<p>{formal}の学校推薦型選抜・総合型選抜は、学部ごとに方式と出願条件が"
            "異なります。区分の確認手順、評定の見方、書類・小論文・面接の準備は"
            f'<a href="/specialty/{slug}/">{formal}の推薦・総合型対策</a>で'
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
        print(f"{parent} ({slug}): link section added")


def sitemap_page() -> None:
    p = PUBLIC / "site-map" / "index.html"
    h = p.read_text(encoding="utf-8")
    if "tohoku-suisen" in h:
        print("site-map: already applied")
        return
    anchor = '<li><a href="/specialty/suisen/">学校推薦型専門対策</a></li>'
    assert anchor in h
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, _n, label, _t, _p, _f in UNIS
    )
    h = h.replace(anchor, anchor + add, 1)
    p.write_text(h, encoding="utf-8")
    print("site-map: 12 links added")


def main() -> int:
    hub()
    hub_pages()
    parents()
    sitemap_page()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
