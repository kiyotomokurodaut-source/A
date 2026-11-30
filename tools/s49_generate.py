#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第49弾 C01: 中学受験ピラー `/chugaku-juken/` と前半12本を生成し、導線を配線する。

    python3 tools/s49_generate.py            # 生成＋導線
    python3 tools/s49_generate.py --check    # 生成せず、前提と適用状況だけ確認

作るページ（13本）:
    /chugaku-juken/                     ピラー（3層・学年別・形態比較・料金）
    /chugaku-juken/{juku-nashi, tekisei-kensa, mensetsu, kobetsu, online,
                    sho4, sho5, sho6-maniau, sansu-nigate, shukudai,
                    kakomon, iminasi}/

導線:
    * /site-map/ に「中学受験（塾・受験の進め方）」の節
    * トップの学習ガイド導線に1本
    * /study-guides/ の冒頭に案内
    * 既存の中学受験ページ7本のFAQ直前に文脈リンク

何度実行しても同じ結果になる（マーカーがあれば何もしない）。ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as C  # noqa: E402
import s49_chugaku_a as A  # noqa: E402
import s49_chugaku_b as B  # noqa: E402
import s49_chugaku_c as D  # noqa: E402
import s49_chugaku_d as E  # noqa: E402

PAGES = [A.PILLAR_SPEC, A.JUKU_NASHI, A.TEKISEI_KENSA,
         B.MENSETSU, B.KOBETSU, B.ONLINE, B.SHO4,
         D.SHO5, D.SHO6_MANIAU, D.SANSU_NIGATE,
         E.SHUKUDAI, E.KAKOMON, E.IMINASI]

SITEMAP_SECTION = (
    "<!-- s49:site-map:start -->"
    "<section><h2>中学受験（塾・受験の進め方）</h2><ul>"
    '<li><a href="/chugaku-juken/">中学受験の塾と週の設計（ピラー）</a></li>'
    + "".join(f'<li><a href="{u}">{label}</a></li>'
              for u, label in C.CHILDREN)
    + "".join(f'<li><a href="{u}">{label}</a></li>'
              for u, label in C.EXISTING)
    + "</ul></section><!-- s49:site-map:end -->"
)

HOME_LINK = ('<a href="/chugaku-juken/"><span>中学受験</span>塾の使い方と週の設計'
             '<span aria-hidden="true">↗</span></a>')

GUIDES_NOTE = (
    '<!-- s49:guides-note:start -->'
    '<p class="s49-guides-note">中学受験の塾の使い方（3層・学年別の時間・'
    '塾4形態の比較）は<a href="/chugaku-juken/">中学受験の塾と週の設計</a>に'
    "まとめています。</p><!-- s49:guides-note:end -->"
)

XLINKS = {
    "/junior-high-exam/": (
        '<section id="section-5">',
        '<p>学年別の組み立て（小4の型作り、小5からの追い上げ、小6からの設計）は'
        '<a href="/chugaku-juken/">中学受験の塾と週の設計</a>にまとめています。</p>'),
    "/study-guides/chugaku-juku-itsukara/": (
        '<section id="faq">',
        '<p>開始時期を決めたあとの1年の使い方は、'
        '<a href="/chugaku-juken/sho4/">小4の型作り</a>・'
        '<a href="/chugaku-juken/sho5/">小5からの追い上げ</a>・'
        '<a href="/chugaku-juken/sho6-maniau/">小6からの設計</a>で学年別に'
        "まとめています。</p>"),
    "/study-guides/chugaku-juku-hiyo/": (
        '<section id="faq">',
        '<p>費用に見合っているかの判断は、'
        '<a href="/chugaku-juken/iminasi/">中学受験の塾が意味ないと言われるとき</a>'
        "（直せた問題数での見方）で扱っています。</p>"),
    "/study-guides/chugaku-shou6-aki-nobinai/": (
        '<section id="faq">',
        '<p>秋からの立て直しは、<a href="/chugaku-juken/kakomon/">過去問の使い方</a>と'
        '<a href="/chugaku-juken/sho6-maniau/">小6からの設計</a>も'
        "あわせて読んでください。</p>"),
    "/study-guides/chugaku-juku-follow/": (
        '<section id="sec-9">',
        '<p>宿題が回らない場合は<a href="/chugaku-juken/shukudai/">'
        "塾の宿題が終わらないとき</a>、苦手1科目を個別で見る場合は"
        '<a href="/chugaku-juken/kobetsu/">中学受験の個別指導の選び方</a>を'
        "参照してください。</p>"),
    "/study-guides/kakomon-start-timing/": (
        '<section id="faq">',
        '<p>中学受験に絞った過去問の運用（9月開始・3年分2周・失点の4分類）は'
        '<a href="/chugaku-juken/kakomon/">中学受験の過去問の使い方</a>に'
        "まとめています。</p>"),
    "/study-guides/juku-iminashi/": (
        '<section id="faq">',
        '<p>中学受験に絞った判断は'
        '<a href="/chugaku-juken/iminasi/">中学受験の塾が意味ないと言われるとき</a>'
        "で、5点の点検表としてまとめています。</p>"),
}


def apply_links() -> list[str]:
    notes: list[str] = []

    # 1) サイトマップ
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s49:site-map:start" not in raw:
        anchor = "<section><h2>無料の学習ガイド</h2>"
        if anchor not in raw:
            raise SystemExit("site-map: anchor not found")
        raw = raw.replace(anchor, SITEMAP_SECTION + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append("site-map: 中学受験の節を追加")

    # 2) トップの学習ガイド導線
    p = PUBLIC / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s49:home-chugaku" not in raw:
        anchor = '<nav class="guide-links" aria-label="無料学習ガイド">'
        if anchor not in raw:
            raise SystemExit("home: guide-links not found")
        raw = raw.replace(anchor, anchor + "<!-- s49:home-chugaku -->" + HOME_LINK, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append("home: 学習ガイド導線に1本")

    # 3) /study-guides/ 冒頭
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s49:guides-note:start" not in raw:
        anchor = '<h2 id="r17-guide-list">'
        if anchor not in raw:
            raise SystemExit("study-guides: anchor not found")
        raw = raw.replace(anchor, GUIDES_NOTE + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append("study-guides: 案内を追加")

    # 4) 既存ページの文脈リンク
    for url, (anchor, block) in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s49:xlink" in raw:
            continue
        if anchor not in raw:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s49:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PAGES:
        C.check_spec(spec)

    if args.check:
        print(f"s49: 仕様 {len(PAGES)}件 OK")
        for spec in PAGES:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in PAGES:
        html = C.render(spec)
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        problems = C.audit(spec, html)
        chars = len(C.body_text(html))
        links = len(C.internal_links(html))
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<36} 本文{chars:>5}字  リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    notes = apply_links()
    for n in notes:
        print("配線:", n)

    bad = [r for r in report if r[3]]
    print(f"s49: {len(PAGES)}ページ生成・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
