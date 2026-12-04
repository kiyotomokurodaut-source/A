#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r97（2026-12-03）: 大学別推薦ページ12件の内部リンク接続。冪等。

1. /specialty/ ハブに「大学別の推薦・総合型対策」セクション（12カード）を追加し、
   ItemList JSON-LD に12件を追記する（98→110）。
2. /specialty/suisen/ と /specialty/sogogata/ に大学別ページへの導線節を追加。
3. 親の大学別ページ12件に、各大学の推薦ページへの文脈リンク節を追加。
4. /site-map/ に12件のリンクを追加。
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
    ("waseda-suisen", "早稲田", "早稲田の推薦・総合型対策", "指定校推薦と学部ごとの総合型選抜。方式の確認手順から書類・面接まで。", "/specialty/waseda/"),
    ("keio-suisen", "慶應", "慶應の推薦・総合型対策", "FIT入試・SFCのAO入試など学部で異なる方式の確認と書類・論述の準備。", "/specialty/keio/"),
    ("sophia-suisen", "上智", "上智の推薦・総合型対策", "公募制推薦入試の評定・外国語検定の基準確認と学科試問の準備。", "/specialty/sophia/"),
    ("meiji-suisen", "明治", "明治の推薦・総合型対策", "自己推薦特別入試など学部ごとの方式確認と活動材料の言語化。", "/specialty/meiji/"),
    ("aoyama-gakuin-suisen", "青山学院", "青山学院の推薦・総合型対策", "学科ごとの自己推薦入試の条件確認と検定計画。", "/specialty/aoyama-gakuin/"),
    ("rikkyo-suisen", "立教", "立教の推薦・総合型対策", "自由選抜入試の資格・活動の条件確認と書類の準備。", "/specialty/rikkyo/"),
    ("chuo-suisen", "中央", "中央の推薦・総合型対策", "英語運用能力の特別入試など学部で多様な方式の確認手順。", "/specialty/chuo/"),
    ("hosei-suisen", "法政", "法政の推薦・総合型対策", "自己推薦入試の条件確認と書類・小論文・面接の準備。", "/specialty/hosei/"),
    ("kansai-suisen", "関西大学", "関西大学の推薦・総合型対策", "AO入試と特別選抜の確認手順と活動材料の整理。", "/specialty/kansai/"),
    ("kwansei-gakuin-suisen", "関西学院", "関西学院の推薦・総合型対策", "総合型選抜・スポーツ選抜・指定校推薦の使い分けと条件確認。", "/specialty/kwansei-gakuin/"),
    ("doshisha-suisen", "同志社", "同志社の推薦・総合型対策", "自己推薦入試など学部ごとの方式確認と書類の準備。", "/specialty/doshisha/"),
    ("ritsumeikan-suisen", "立命館", "立命館の推薦・総合型対策", "AO選抜入試の学部ごとの違いと出願条件の確認手順。", "/specialty/ritsumeikan/"),
]


def card(slug, label, text):
    return (f'<article class="r9-card"><h3><a href="/specialty/{slug}/">{label}</a></h3>'
            f"<p>{text}</p></article>")


def hub() -> bool:
    p = PUBLIC / "specialty" / "index.html"
    h = p.read_text(encoding="utf-8")
    if "suisen-universities" in h:
        print("hub: already applied")
        return False
    cards = "".join(card(s, label, text) for s, _n, label, text, _p in UNIS)
    section = (
        '<section id="suisen-universities"><h2>大学別の推薦・総合型対策</h2>'
        "<p>推薦・総合型選抜は、大学が同じでも学部ごとに方式と条件が異なります。"
        "志望大学のページで、区分の確認手順と書類・小論文・面接の準備を整理しています。</p>"
        f'<div class="r9-card-grid">{cards}</div></section>'
    )
    anchor = '<section id="exam-grade">'
    assert anchor in h
    h = h.replace(anchor, section + anchor, 1)
    # ItemList 追記
    m = re.search(r'("position":98,"url":"https://kurodaschool\.jp/specialty/kyodai/","name":"[^"]*"\})\]', h)
    assert m, "hub ItemList tail not found"
    add = "".join(
        ',{"@type":"ListItem","position":%d,"url":%s,"name":%s}'
        % (99 + i, json.dumps(f"{SITE}/specialty/{s}/"), json.dumps(label + "ページ"))
        for i, (s, _n, label, _t, _p) in enumerate(UNIS)
    )
    h = h[:m.start()] + m.group(1) + add + "]" + h[m.end():]
    h = h.replace('"numberOfItems":98', '"numberOfItems":110', 1)
    p.write_text(h, encoding="utf-8")
    print("hub: section + ItemList 98->110")
    return True


def hub_pages() -> None:
    links = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a>：{text}</li>'
        for s, _n, label, text, _p in UNIS
    )
    section = (
        '<section id="r97-suisen-universities"><h2>大学別の推薦・総合型対策</h2>'
        "<p>志望大学が決まっている場合は、大学別のページで区分と条件の確認手順を"
        "確認してください。方式は学部ごとに異なるため、大学単位のページから"
        "志望学部の要項へ進む形にしています。</p>"
        f"<ul>{links}</ul></section>"
    )
    for slug in ("suisen", "sogogata", "kobo-suisen"):
        p = PUBLIC / "specialty" / slug / "index.html"
        h = p.read_text(encoding="utf-8")
        if "r97-suisen-universities" in h:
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
        if "r97-suisen-link" in h:
            print(f"{parent}: already applied")
            continue
        section = (
            '<section class="r97-suisen-link" id="r97-suisen-link">'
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
    if "waseda-suisen" in h:
        print("site-map: already applied")
        return
    anchor = '<li><a href="/specialty/suisen/">学校推薦型専門対策</a></li>'
    assert anchor in h
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, _n, label, _t, _p in UNIS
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
