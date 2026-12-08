#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第69弾-3: `/contact/?topic=...` の重複URL（クロールバジェットの浪費）を抑える。

    python3 tools/s69_contact_crawl.py            # 実行（冪等）
    python3 tools/s69_contact_crawl.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

問題（2026-12-08 の実測）:
- サイト内の `<a href="/contact/?topic=...">` は 3,284本・1,702種類のURL。695ページすべてに存在する。
- どれも同じ `/contact/` を表示し、canonical も `/contact/` を指す。検索エンジンには
  「同じ内容のURLが1,700通り」に見えるため、クロールの配分を奪う。

方針（導線とJSプリセットを壊さない）:
- URLは変えない（`?topic=` は相談文のプリセットに使われており、JSもその前提）。
- リンクに `rel="nofollow"` を付けて、クローラに「このURLは辿らなくてよい」と伝える。
  利用者の操作・遷移・プリセットの挙動は一切変わらない。
- robots.txt の `Disallow: /contact/?*` は使わない（r134で一度外した経緯があり、
  ブロックすると検索結果にURLだけが残る）。canonical は既に `/contact/` を指している。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

A_TAG = re.compile(r"<a\s[^>]*>")
CONTACT_HREF = re.compile(r'href="/contact/\?')


def add_nofollow(tag: str) -> str:
    if "nofollow" in tag:
        return tag
    m = re.search(r'rel="([^"]*)"', tag)
    if m:
        rel = m.group(1).strip()
        return tag[:m.start(1)] + f"{rel} nofollow" + tag[m.end(1):]
    return tag[:-1] + ' rel="nofollow">' if tag.endswith(">") else tag


def patch(path: Path) -> int:
    h = path.read_text(encoding="utf-8")
    count = 0

    def repl(m: re.Match[str]) -> str:
        nonlocal count
        tag = m.group(0)
        if not CONTACT_HREF.search(tag):
            return tag
        if "nofollow" in tag:
            return tag
        count += 1
        return add_nofollow(tag)

    new = A_TAG.sub(repl, h)
    if new != h:
        path.write_text(new, encoding="utf-8")
    return count


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    files = sorted(PUBLIC.rglob("*.html"))
    total_links = 0
    todo_files = 0
    for p in files:
        h = p.read_text(encoding="utf-8")
        tags = [t for t in A_TAG.findall(h) if CONTACT_HREF.search(t)]
        missing = [t for t in tags if "nofollow" not in t]
        total_links += len(tags)
        if missing:
            todo_files += 1
            if not args.check:
                total_links += 0
                patch(p)
    if args.check:
        print(f"contact?topic リンク {total_links}本 / nofollow 未付与のファイル {todo_files}")
        return 0 if todo_files == 0 else 1

    # 実行後の確認
    left = 0
    for p in files:
        h = p.read_text(encoding="utf-8")
        left += sum(1 for t in A_TAG.findall(h) if CONTACT_HREF.search(t) and "nofollow" not in t)
    print(f"contact?topic リンク {total_links}本 / 未付与 {left}本")
    return 0 if left == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
