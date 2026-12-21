#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾(r397統合後): 表示幅66超の title を自動で整える（deep #121、#123・長さ制約を維持）。"""
from __future__ import annotations
import argparse, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def dw(t: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in t)


def grams(s: str):
    return {s[i:i+3] for i in range(len(s)-2)}


def shrink(head: str, h1: str, limit: int = 66) -> str:
    # 候補: 括弧内を除く / 末尾の「の対策」を除く / 切り詰め
    cands = [head]
    no_paren = re.sub(r"（[^）]*）", "", head)
    cands.append(no_paren)
    for c in list(cands):
        cands.append(re.sub(r"の対策$", "", c))
        cands.append(re.sub(r"対策$", "", c))
    for c in cands:
        t = c.rstrip(" 　") + "｜黒田塾"
        if dw(t) <= limit and gigi_ok(t, h1):
            return t
    # 切り詰め: 黒田塾なしで limit まで
    base = no_paren.rstrip()
    while base and dw(base) > limit:
        base = base[:-1]
    t = base.rstrip(" 　｜")
    if gigi_ok(t, h1) and len(t) >= 8:
        return t
    return ""


def gigi_ok(title: str, h1: str) -> bool:
    head = title.split("｜")[0]
    return any(g in h1 for g in grams(head))


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); args = ap.parse_args()
    titles = {}
    for p in PUBLIC.rglob("index.html"):
        m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
        if m:
            titles[p] = m.group(1)
    used = set(titles.values())
    changed = []
    for p, t in list(titles.items()):
        if dw(t) <= 66:
            continue
        s = p.read_text(encoding="utf-8")
        h1m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        h1 = re.sub(r"<[^>]+>", "", h1m.group(1)) if h1m else ""
        head = t.split("｜")[0]
        nt = shrink(head, h1)
        if not nt:
            print("cannot shrink", p, dw(t), t)
            continue
        if nt in used:
            print("dup title", nt); continue
        used.discard(t); used.add(nt)
        s2 = re.sub(r"<title>.*?</title>", lambda m: f"<title>{nt}</title>", s, count=1, flags=re.S)
        for a, b in (("og:title", "property"), ("twitter:title", "name")):
            s2 = s2.replace(f'content="{t}" {b}="{a}"', f'content="{nt}" {b}="{a}"')
            s2 = s2.replace(f'{b}="{a}" content="{t}"', f'{b}="{a}" content="{nt}"')
        changed.append((str(p.relative_to(PUBLIC)), nt))
        if not args.check:
            p.write_text(s2, encoding="utf-8")
    print(f"s98_wide: changed {len(changed)}")
    for c in changed: print("  ", c)
    return 1 if (args.check and changed) else 0


if __name__ == "__main__":
    raise SystemExit(main())
