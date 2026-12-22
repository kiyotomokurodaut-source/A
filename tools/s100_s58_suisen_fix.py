#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第100弾: 推薦・総合型（s58 対象ページ）の Answer Island 欠落を埋める。

対象（public/）:
  suisen/  suisen/waseda/  suisen/keio/  suisen/sophia/
  specialty/suisen/  specialty/sogogata/
s58_audit が「Island がない」と判定する H2 の直後に 40〜60字の s58-island を置く。
    python3 tools/s100_s58_suisen_fix.py [--check]
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"

ISLANDS = {
    ("suisen", "あわせて読みたい関連ページ"):
        "推薦・総合型の準備は、方式と出願時期を確認してから、関連するページの順に読むと迷いません。",
    ("suisen", "引用ブロック：大学別の推薦・総合型対策は、方式名と出願時期から読み分けるの要点"):
        "大学別の推薦・総合型対策は、方式名と出願時期から読み分け、必要書類を先に確かめます。",

    ("suisen/waseda", "同じテーマでよく一緒に読まれるページ"):
        "早稲田の推薦・総合型の次に読むページを、志望校や方式に合わせてテーマ別に並べています。",
    ("suisen/waseda", "あわせて確認したい関連ページ"):
        "早稲田の推薦・総合型で次に確認したいページを、出願時期や書類の順にまとめています。",
    ("suisen/waseda", "近いテーマの関連ページ"):
        "学年や志望校、準備の進み具合に合わせて、近いテーマの関連ページから確認できます。",

    ("suisen/keio", "同じテーマでよく一緒に読まれるページ"):
        "慶應の推薦・総合型の次に読むページを、志望校や方式に合わせてテーマ別に並べています。",
    ("suisen/keio", "あわせて確認したい関連ページ"):
        "慶應の推薦・総合型で次に確認したいページを、出願時期や書類の順にまとめています。",
    ("suisen/keio", "近いテーマの関連ページ"):
        "学年や志望校、準備の進み具合に合わせて、近いテーマの関連ページから確認できます。",

    ("suisen/sophia", "同じテーマでよく一緒に読まれるページ"):
        "上智の推薦・総合型の次に読むページを、志望校や方式に合わせてテーマ別に並べています。",
    ("suisen/sophia", "あわせて確認したい関連ページ"):
        "上智の推薦・総合型で次に確認したいページを、出願時期や書類の順にまとめています。",
    ("suisen/sophia", "近いテーマの関連ページ"):
        "学年や志望校、準備の進み具合に合わせて、近いテーマの関連ページから確認できます。",

    ("specialty/suisen", "書類の前に、現在地と志望理由を確かめる"):
        "推薦・総合型は書類の前に、現在地と志望理由を書き出してから方式を選ぶと迷いません。",
    ("specialty/sogogata", "引用ブロック：総合型選抜塾は、志望理由書・小論文・面接を一つの軸で仕上げる塾を。の要点"):
        "総合型選抜は、志望理由書・小論文・面接を一つの軸で仕上げると、準備がぶれません。",
}
PAGES = sorted({p for p, _ in ISLANDS})


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def add_islands(slug: str, raw: str) -> str:
    ms, me = raw.find("<main"), raw.find("</main>")
    if ms < 0 or me < 0:
        return raw
    main = raw[ms:me]
    for (p, head), text in ISLANDS.items():
        if p != slug:
            continue
        done = any(strip_tags(m.group(2)) == head
                   for m in re.finditer(
                       r'(<h2[^>]*>)(.*?)(</h2>)(\s*<p class="s58-island")', main, re.S))
        if done:
            continue
        target = next((m for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", main, re.S)
                       if strip_tags(m.group(1)) == head), None)
        if target is None:
            print(f"  [warn] heading not found: {slug} :: {head}")
            continue
        main = main[:target.end()] + f'<p class="s58-island">{text}</p>' + main[target.end():]
    return raw[:ms] + main + raw[me:]


def bump_date(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")', rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta property="article:modified_time" content=")\d{4}-\d{2}-\d{2}(")',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def bump_md(md: str) -> str:
    md = re.sub(r'^updated: "\d{4}-\d{2}-\d{2}"', f'updated: "{TODAY}"', md, count=1, flags=re.M)
    md = md.replace("更新日：2026年12月22日", f"更新日：{TODAY_JA}")
    return md


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changes = []

    def push(path: Path, new: str):
        old = path.read_text(encoding="utf-8")
        if old == new:
            return
        changes.append(str(path.relative_to(ROOT)))
        if not args.check:
            path.write_text(new, encoding="utf-8")

    for slug in PAGES:
        hp = PUBLIC / slug / "index.html"
        mp = PUBLIC / slug / "index.md"
        raw = hp.read_text(encoding="utf-8")
        new = add_islands(slug, raw)
        if new != raw:
            push(hp, bump_date(new))
            if mp.exists():
                push(mp, bump_md(mp.read_text(encoding="utf-8")))
    print(f"changes: {len(changes)}")
    for c in changes[:20]:
        print("  ", c)
    if args.check and changes:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
