#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第69弾-4: `/terms/`（受験用語辞典72ページ）の情報密度と内部リンクを底上げする。

    python3 tools/s69_terms_depth.py            # 実行（冪等）
    python3 tools/s69_terms_depth.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

なぜやるか（2026-12-08 の実測）:
- `/terms/` 配下は72ページすべてが同じテンプレートで、本文は1,745〜2,000字。要点・見解・FAQ・
  関連用語はあるが、「その用語を自分の受験計画のどこで使うか」が無く、ページ間の差が小さい。
  GSCでは /terms/ 配下の37ページが「クロール済み・インデックス未登録」だった。
- 薄いページを増やすのではなく、各ページに固有の1節（本文＋確認項目3つ＋文脈リンク1本）を足し、
  サイト全体の平均品質を上げる。用語の定義・料金・日付以外の数値は変えない。

足すもの（`<section id="related-terms">` の直前）:
  <section id="s69-depth"><h2>この用語を、自分の受験計画に当てはめる</h2>
    本文（用語ごとに固有・文脈リンク1本）＋確認項目3つ
  </section>
更新日は 2026-12-08 に揃える（本文を変えたため）。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

from s69_terms_data import TERMS  # noqa: E402

MARK = "<!-- s69:terms-depth -->"
ANCHOR = '<section id="related-terms">'
TODAY = "2026-12-08"


def section(body: str, checks: list[str]) -> str:
    items = "".join(f"<li>{c}</li>" for c in checks)
    return (
        f'{MARK}<section id="s69-depth"><h2>この用語を、自分の受験計画に当てはめる</h2>'
        f"<p>{body}</p>"
        '<div class="s48-check"><p class="s48-check-title"><strong>確認しておくこと</strong></p>'
        f'<ul class="s48-checklist">{items}</ul></div></section>'
    )


def bump_date(h: str) -> str:
    h = re.sub(r'更新日：<time datetime="2026-12-0[1-7]">2026年12月0[1-7]日</time>',
               f'更新日：<time datetime="{TODAY}">2026年12月8日</time>', h)
    h = h.replace('"dateModified":"2026-12-06"', f'"dateModified":"{TODAY}"')
    h = h.replace('"dateModified":"2026-12-03"', f'"dateModified":"{TODAY}"')
    h = h.replace('content="2026-12-06" name="last-modified"',
                  f'content="{TODAY}" name="last-modified"')
    h = h.replace('content="2026-12-03" name="last-modified"',
                  f'content="{TODAY}" name="last-modified"')
    return h


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    for slug, (body, checks) in TERMS.items():
        p = PUBLIC / "terms" / slug / "index.html"
        if not p.is_file():
            print(f" ! /terms/{slug}/ が無い", file=sys.stderr)
            return 1
        for href in re.findall(r'href="(/[^"]*)"', body):
            target = PUBLIC / href.strip("/")
            if not (target / "index.html").is_file() and not target.is_file():
                print(f" ! /terms/{slug}/: リンク先が無い {href}", file=sys.stderr)
                return 1
        h = p.read_text(encoding="utf-8")
        if MARK in h:
            continue
        if ANCHOR not in h:
            print(f" ! /terms/{slug}/: 挿入位置が見つからない", file=sys.stderr)
            return 1
        todo.append(slug)
        if args.check:
            continue
        h = h.replace(ANCHOR, section(body, checks) + ANCHOR, 1)
        h = bump_date(h)
        p.write_text(h, encoding="utf-8")

    done = sum(
        1 for slug in TERMS
        if MARK in (PUBLIC / "terms" / slug / "index.html").read_text(encoding="utf-8")
    )
    print(f"/terms/: 対象 {len(TERMS)}ページ / 適用済み {done} / 今回 {len(todo)}")
    if args.check:
        return 0 if done == len(TERMS) else 1
    return 0 if done == len(TERMS) else 1


if __name__ == "__main__":
    sys.exit(main())
