#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r101（2026-12-04）: サイトのLINEボタン（line.me/R/oaMessage）の最初の文面の末尾に、
どのページから来たかの目印「［サイト:/ページのパス/］」を足す。冪等。

手順書: /mnt/project-files/kuroda-juku-strategy/LINEの経路の目印.md
- 文章の文面（「。」を含むもの）だけに足す。
- 「セミナー」「英単語帳」「面談希望」など、キーワードを送ってもらう短い文面は、
  LINEの自動応答が完全一致かどうか未確認のため変えない。
- lin.ee の友だち追加リンクとフォームのリンクは変えない。
パイプラインでは、LINEボタンを作り直すツール（line_cro_r28 など）より後に実行する。

    python3 tools/r101_line_markers.py
    python3 tools/r101_line_markers.py --check   # 目印の付いていない文章の文面を数える
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

PUBLIC = Path(__file__).resolve().parents[1] / "public"
LINK = re.compile(r'(line\.me/R/oaMessage/%40670gzfpd/\?)([^"\'<>\s)]+)')


def page_path(f: Path) -> str:
    rel = f.relative_to(PUBLIC).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def needs(text: str) -> bool:
    return "。" in text and "［サイト:" not in text


def main() -> int:
    check = "--check" in sys.argv
    pages = links = missing = 0
    for f in sorted(PUBLIC.rglob("*.html")):
        s = f.read_text(encoding="utf-8")
        if "oaMessage" not in s:
            continue
        marker = quote(f"［サイト:{page_path(f)}］", safe="/")

        def sub(m: re.Match) -> str:
            nonlocal links, missing
            text = unquote(m.group(2))
            if not needs(text):
                return m.group(0)
            if check:
                missing += 1
                return m.group(0)
            links += 1
            return m.group(1) + m.group(2) + marker

        new = LINK.sub(sub, s)
        if new != s:
            f.write_text(new, encoding="utf-8")
            pages += 1
    if check:
        print(f"目印のない文章の文面: {missing}")
        return 1 if missing else 0
    print(f"LINE目印: {links}リンク / {pages}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
