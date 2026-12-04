#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r110 補助: 新規ガイド2本への内部リンクを既存ページに追加し、孤立を解消する（冪等）。

- /specialty/futoukou-tsushin/ の用語リンク並びに「高卒認定から大学受験を目指す方法」を追加
- /study-guides/kyotsu-kakomon/ の関連ページ並びに「共通テスト対策に塾は必要か」を追加
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

EDITS = [
    (
        PUBLIC / "specialty/futoukou-tsushin/index.html",
        '<a href="/terms/kosotsu-nintei/">高卒認定とは</a>',
        '<a href="/terms/kosotsu-nintei/">高卒認定とは</a>'
        '<a href="/study-guides/kounin-daigaku-juken/">高卒認定から大学受験を目指す方法</a>',
        "/study-guides/kounin-daigaku-juken/",
    ),
    (
        PUBLIC / "study-guides/kyotsu-kakomon/index.html",
        '<a href="/study-guides/kakomon-start-timing/">過去問はいつから解くか</a>',
        '<a href="/study-guides/kakomon-start-timing/">過去問はいつから解くか</a>'
        '<a href="/study-guides/kyotsu-juku-hitsuyo/">共通テスト対策に塾は必要か</a>',
        "/study-guides/kyotsu-juku-hitsuyo/",
    ),
]


def main() -> int:
    for path, anchor, replacement, marker in EDITS:
        text = path.read_text(encoding="utf-8")
        if marker in text:
            print("skip (already linked)", path)
            continue
        if anchor not in text:
            raise SystemExit(f"anchor not found in {path}")
        path.write_text(text.replace(anchor, replacement, 1), encoding="utf-8")
        print("linked", path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
