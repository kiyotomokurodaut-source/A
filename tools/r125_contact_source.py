#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r125（2026-12-05）: 素の /contact/ リンクに流入帰属タグを付与する。冪等。

r124監査 #57 の残課題対応。ナビ・フッター共通パーツを含む素の
href="/contact/" （1,661件・687ページ）には topic/source がなく、
どのページから相談導線に入ったか追えなかった。

計測台帳 funnel-ledger.md 第4-2節の正式 taxonomy に従う:
- topic = 発生元ページの識別子（URLパスをハイフン連結。トップは home、
  既存の topic=specialty-<slug> / study-guides-<slug> の命名と同一規則）
- source = site（サイト内CTAの標準値。新規付与分から正式値を使う方針どおり）
- 遷移先アンカーは既存のタグ付きリンクと同一の #consultation-flow

既存のタグ付きリンク（topic/source 付き）は変更しない。
/contact/ 自身のページと 404 は対象外。canonical 等の絶対URLは対象外。

    python3 tools/r125_contact_source.py
    python3 tools/r125_contact_source.py --check  # 素リンクの残数を数える
"""
from __future__ import annotations

import sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / "public"
PLAIN = 'href="/contact/"'
SKIP = {"404.html", "contact/index.html"}


def topic_id(f: Path) -> str:
    rel = f.relative_to(PUBLIC).as_posix()
    if rel == "index.html":
        return "home"
    path = rel[: -len("/index.html")] if rel.endswith("/index.html") else rel
    return path.replace("/", "-")


def main() -> int:
    check = "--check" in sys.argv
    pages = links = remaining = 0
    for f in sorted(PUBLIC.rglob("*.html")):
        rel = f.relative_to(PUBLIC).as_posix()
        if rel in SKIP:
            continue
        s = f.read_text(encoding="utf-8")
        n = s.count(PLAIN)
        if not n:
            continue
        if check:
            remaining += n
            continue
        tagged = (
            f'href="/contact/?topic={topic_id(f)}&amp;source=site#consultation-flow"'
        )
        f.write_text(s.replace(PLAIN, tagged), encoding="utf-8")
        pages += 1
        links += n
    if check:
        print(f"素の /contact/ リンク残数（対象外ページ除く）: {remaining}")
        return 1 if remaining else 0
    print(f"/contact/ 帰属タグ: {links}リンク / {pages}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
