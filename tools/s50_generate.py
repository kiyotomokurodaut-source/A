#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第50弾: C01中学受験の後半9本と、C02高校受験ピラー＋前半8本を生成し、導線を配る。

    python3 tools/s50_generate.py            # 生成＋導線
    python3 tools/s50_generate.py --check    # 生成せず、仕様と適用状況を確認

作るページ（18本）:
    C01: /chugaku-juken/{juku-yasui, ganzho, kokugo-kijutsu, tsuiteikenai,
                         yametai, oya-support, stress, tenshuku, hensachi}/
    C02: /koko-juken/（ピラー）と配下8本

導線:
    * /site-map/ の中学受験の節を21本に作り直し、高校受験の節を足す
    * トップの学習ガイド導線に高校受験を1本
    * /study-guides/ の冒頭に高校受験の案内
    * 既存の高校受験ガイド5本のFAQ直前に文脈リンク

何度実行しても同じ結果になる（マーカー間を差し替える）。ローカル完結（pushしない）。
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
import s50_chugaku_e as CE  # noqa: E402
import s50_chugaku_f as CF  # noqa: E402
import s50_chugaku_g as CG  # noqa: E402
import s50_common as S50  # noqa: E402
import s50_koko_a as KA  # noqa: E402
import s50_koko_b as KB  # noqa: E402
import s50_koko_c as KC  # noqa: E402

CHUGAKU_PAGES = [CE.JUKU_YASUI, CE.GANZHO, CE.KOKUGO_KIJUTSU,
                 CF.TSUITEIKENAI, CF.YAMETAI, CF.OYA_SUPPORT,
                 CG.STRESS, CG.TENSHUKU, CG.HENSACHI]

KOKO_PAGES = [KA.KOKO_PILLAR_SPEC, KA.JUKU_ITSUKARA, KA.CHU3_NATSU,
              KB.KOBETSU, KB.SHIBOUKO, KB.IMINASI,
              KC.HEIGAN, KC.ONLINE, KC.SUISEN]

PAGES = CHUGAKU_PAGES + KOKO_PAGES

# 中学受験ピラーは、後半9本を足した一覧で作り直す
PILLAR = A.PILLAR_SPEC

S49_START = "<!-- s49:site-map:start -->"
S49_END = "<!-- s49:site-map:end -->"
S50_START = "<!-- s50:koko-site-map:start -->"
S50_END = "<!-- s50:koko-site-map:end -->"


def _lis(items) -> str:
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def s49_section() -> str:
    return (S49_START
            + "<section><h2>中学受験（塾・受験の進め方）</h2><ul>"
            '<li><a href="/chugaku-juken/">中学受験の塾と週の設計（ピラー）</a></li>'
            + _lis(C.CHILDREN) + _lis(C.EXISTING)
            + "</ul></section>" + S49_END)


def s50_section() -> str:
    return (S50_START
            + "<section><h2>高校受験（塾・受験の進め方）</h2><ul>"
            '<li><a href="/koko-juken/">高校受験の3年間の設計（ピラー）</a></li>'
            + _lis(S50.KOKO_CHILDREN) + _lis(S50.KOKO_EXISTING)
            + "</ul></section>" + S50_END)


HOME_LINK = ('<a href="/koko-juken/"><span>高校受験</span>'
             '3年間の設計と塾の使い方<span aria-hidden="true">↗</span></a>')

GUIDES_NOTE = (
    '<!-- s50:guides-note:start -->'
    '<p class="s49-guides-note">高校受験の3層（内申・当日点・制度）と学年別の'
    'カレンダーは<a href="/koko-juken/">高校受験の3年間の設計</a>に'
    "まとめています。</p><!-- s50:guides-note:end -->"
)

XLINKS = {
    "/study-guides/koukou-naishin/": (
        '<p>内申が足りないときに志望校をどう選ぶかは'
        '<a href="/koko-juken/shibouko/">志望校の決め方</a>、推薦の条件は'
        '<a href="/koko-juken/suisen/">推薦・特色選抜の対策</a>で'
        "整理しています。</p>"),
    "/study-guides/koukou-chu3-aki/": (
        '<p>9月以降の立て直しは<a href="/koko-juken/chu3-natsu/">'
        "中3の夏からでも間に合う条件</a>、志望校の見直しと併願は"
        '<a href="/koko-juken/heigan/">併願パターンの組み方</a>を'
        "あわせて読んでください。</p>"),
    "/study-guides/koukou-juku-hiyo/": (
        '<p>費用を残り月数で見る考え方は<a href="/koko-juken/juku-itsukara/">'
        "高校受験の塾はいつから始めるか</a>で、開始時期と総額を"
        "並べて整理しています。</p>"),
    "/study-guides/koukou-mensetsu/": (
        '<p>推薦の面接と作文の準備は<a href="/koko-juken/suisen/">'
        "推薦・特色選抜の対策</a>で、日程と校内選考を含めて"
        "まとめています。</p>"),
    "/study-guides/koukou-juken-online-juku/": (
        '<p>オンラインで1年を回す週の設計は'
        '<a href="/koko-juken/online/">高校受験をオンラインで完結させる</a>で'
        "扱っています。</p>"),
}


INBOUND = {
    "/chugaku-juken/sansu-nigate/": (
        '<p>点数が伸びない原因を数字で見る場合は'
        '<a href="/chugaku-juken/hensachi/">中学受験の偏差値が上がらないとき</a>'
        "（失点の4分類）をあわせて読んでください。</p>"),
    "/chugaku-juken/kakomon/": (
        '<p>過去問の得点が動かないときは、'
        '<a href="/chugaku-juken/hensachi/">偏差値が上がらないときの見方</a>'
        "で失点の種類を分けてください。</p>"),
    "/koko-juken/juku-itsukara/": (
        '<p>塾に通っても成果が出ない場合は'
        '<a href="/koko-juken/iminasi/">高校受験の塾が意味ないと言われるとき</a>'
        "（成果を測る3つの数字）を先に確かめてください。</p>"),
}


def wire_sitemap() -> list[str]:
    notes = []
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if S49_START in raw and S49_END in raw:
        head, rest = raw.split(S49_START, 1)
        _, tail = rest.split(S49_END, 1)
        raw = head + s49_section() + tail
        notes.append("site-map: 中学受験の節を21本に更新")
    if S50_START not in raw:
        anchor = "<section><h2>無料の学習ガイド</h2>"
        if anchor not in raw:
            raise SystemExit("site-map: anchor not found")
        raw = raw.replace(anchor, s50_section() + anchor, 1)
        notes.append("site-map: 高校受験の節を追加")
    p.write_text(raw, encoding="utf-8")
    return notes


def wire_home() -> list[str]:
    p = PUBLIC / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s50:home-koko" in raw:
        return []
    marker = "<!-- s49:home-chugaku -->"
    if marker in raw:
        end = raw.find("</a>", raw.find(marker)) + len("</a>")
        raw = raw[:end] + "<!-- s50:home-koko -->" + HOME_LINK + raw[end:]
        p.write_text(raw, encoding="utf-8")
        return ["home: 学習ガイド導線に高校受験を1本（中学受験の隣）"]
    anchor = '<nav class="guide-links" aria-label="無料学習ガイド">'
    if anchor not in raw:
        raise SystemExit("home: guide-links not found")
    raw = raw.replace(anchor, anchor + "<!-- s50:home-koko -->" + HOME_LINK, 1)
    p.write_text(raw, encoding="utf-8")
    return ["home: 学習ガイド導線に高校受験を1本"]


def wire_guides() -> list[str]:
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s50:guides-note:start" in raw:
        return []
    anchor = "<!-- s49:guides-note:end -->"
    if anchor not in raw:
        raise SystemExit("study-guides: s49 note not found")
    raw = raw.replace(anchor, anchor + GUIDES_NOTE, 1)
    p.write_text(raw, encoding="utf-8")
    return ["study-guides: 高校受験の案内を追加"]


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s50:xlink" in raw:
            continue
        anchor = '<section id="faq">'
        if anchor not in raw:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s50:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def wire_inbound() -> list[str]:
    """被リンク3本未満のページに、文脈リンクを1本ずつ足す（#35のWARNを消す）。"""
    notes = []
    for url, block in INBOUND.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s50:inbound" in raw:
            continue
        anchor = '<section id="faq">'
        if anchor not in raw:
            raise SystemExit(f"{url}: inbound anchor not found")
        raw = raw.replace(anchor, f"<!-- s50:inbound -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"inbound: {url}")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in [PILLAR] + PAGES:
        C.check_spec(spec)

    if args.check:
        print(f"s50: 仕様 {len(PAGES) + 1}件 OK")
        for spec in [PILLAR] + PAGES:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in [PILLAR] + PAGES:
        html = C.render(spec)
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        problems = C.audit(spec, html)
        chars = len(C.body_text(html))
        links = len(C.internal_links(html))
        qa = len(spec["qa"])
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<34} 本文{chars:>5}字 FAQ{qa:>2} リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    for note in (wire_sitemap() + wire_home() + wire_guides()
                 + wire_xlinks() + wire_inbound()):
        print("配線:", note)

    bad = [r for r in report if r[3]]
    print(f"s50: {len(report)}ページ生成・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
