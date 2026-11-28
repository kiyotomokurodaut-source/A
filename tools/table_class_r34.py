#!/usr/bin/env python3
"""第13弾: 全ページの <table> に class="guide-table" を付与し、罫線・ヘッダー色を統一する。

背景（第12弾で判明）:
  `guide_r29.py` 系の生成物をはじめ、既存ページの <table> に class が付いておらず、
  ブラウザ既定の表（罫線もヘッダー色も無し）で表示され、ハブ・新設ガイドの
  `.guide-table` と見た目が揃っていなかった。

方針:
  * `public/**/*.html` の <table> のうち class 属性を持たないものに `class="guide-table"` を付ける
    （インライン style はそのまま残す）。
  * 表を包む要素が無い場合は `<div class="table-scroll">` で包み、狭い画面での横スクロールを確保する。
  * 次の表は対象外（CSS で専用の見た目が定義済みのコンポーネント）:
      - `.r17-table` の中の表（カード型の罫線デザイン）
      - `.ks-plan-wrap` の中の表（トップの料金表）／`planner-table`／`price-table`／`r6-table`

  python3 tools/table_class_r34.py           … 修正を書き込む
  python3 tools/table_class_r34.py --check   … 修正が必要な表が残っていれば非0で終了

標準ライブラリのみ。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

# 表を包むスクロール要素（この中の表はラップ不要）
SCROLL_WRAPPERS = ("table-scroll", "r17-table", "ks-plan-wrap", "planner-wrap")

# 専用デザインのため統一対象外のコンポーネント（表自身につくクラス）
KEEP_CLASSES = {"r6-table", "planner-table", "price-table", "spec-table"}
# 専用デザインのため統一対象外のコンポーネント（包む div のクラス）
KEEP_WRAPPERS = {"r17-table", "ks-plan-wrap", "planner-wrap"}

TABLE_OPEN = re.compile(r"<table\b([^>]*)>", re.IGNORECASE)
DIV_OPEN = re.compile(r"<div\b([^>]*)>", re.IGNORECASE)


def classes_of(attrs: str) -> set[str]:
    m = re.search(r'class\s*=\s*"([^"]*)"', attrs)
    return set(m.group(1).split()) if m else set()


def nearest_div_classes(html: str, pos: int) -> set[str]:
    """pos より前で最後に開いた <div>（閉じていなければそれ）のクラス。"""
    opened: list[set[str]] = []
    depth: list[int] = []
    for m in re.finditer(r"<div\b[^>]*>|</div>", html[:pos], re.IGNORECASE):
        if m.group(0).lower() == "</div>":
            if opened:
                opened.pop()
                depth.pop()
        else:
            opened.append(classes_of(m.group(0)[4:-1]))
            depth.append(m.start())
    return opened[-1] if opened else set()


def add_class(attrs: str) -> str:
    rest = attrs.strip()
    return ' class="guide-table"' + (" " + rest if rest else "") + (" " if attrs != attrs.rstrip() else "")


def process(html: str) -> tuple[str, list[str]]:
    """冪等。戻り値: (新しいHTML, 変更の説明リスト)。"""
    changes: list[str] = []

    # 1) class 付与
    out: list[str] = []
    pos = 0
    for m in TABLE_OPEN.finditer(html):
        attrs = m.group(1)
        cls = classes_of(attrs)
        if cls:  # guide-table など付与済み
            continue
        if nearest_div_classes(html, m.start()) & KEEP_WRAPPERS:
            continue
        out.append(html[pos:m.start()])
        out.append(f"<table{add_class(attrs)}>")
        pos = m.end()
        changes.append(f'class付与: <table{attrs}>')
    out.append(html[pos:])
    html2 = "".join(out)

    # 2) スクロール要素が無い表を <div class="table-scroll"> で包む
    out2: list[str] = []
    pos = 0
    for m in TABLE_OPEN.finditer(html2):
        if "guide-table" not in classes_of(m.group(1)):
            continue
        wrapper = nearest_div_classes(html2, m.start())
        if wrapper & set(SCROLL_WRAPPERS):
            continue
        close = html2.find("</table>", m.end())
        if close == -1:
            continue
        close_end = close + len("</table>")
        out2.append(html2[pos:m.start()])
        out2.append('<div class="table-scroll">' + html2[m.start():close_end] + "</div>")
        pos = close_end
        changes.append("table-scroll で包んだ表")
    out2.append(html2[pos:])
    return "".join(out2), changes


def iter_pages():
    yield from sorted(PUBLIC.rglob("*.html"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="修正が必要なら非0で終了")
    args = ap.parse_args()

    touched: list[tuple[Path, int]] = []
    total = 0
    for page in iter_pages():
        src = page.read_text(encoding="utf-8")
        new, changes = process(src)
        if changes:
            touched.append((page, len(changes)))
            total += len(changes)
            if not args.check:
                page.write_text(new, encoding="utf-8")

    for page, n in touched:
        action = "要修正" if args.check else "修正"
        print(f"{action}: {page.relative_to(ROOT)} ({n}箇所)")
    print(f"--- {len(touched)}ページ / {total}箇所 ---")
    if args.check and touched:
        print("FAIL: guide-table の付いていない表、またはスクロール要素の外の表が残っています")
        return 1
    print("OK: 全ページの表に guide-table が付いています")
    return 0


if __name__ == "__main__":
    sys.exit(main())
