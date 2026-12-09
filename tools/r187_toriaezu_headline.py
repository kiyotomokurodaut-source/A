#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r187（2026-12-09）: 「塾 とりあえず」で1位表示の /study-guides/juku-toriaezu/ の
見出し改革（本人の指示：『「とりあえず塾」の見出し、信頼と実績や逆転合格(明治)
などが見えるように。上位表示されるやつを活かして』）。

    python3 tools/r187_toriaezu_headline.py           # 適用（冪等）
    python3 tools/r187_toriaezu_headline.py --check   # 適用が残っていれば 1 を返す

方針:
- 1位に効いている要素は壊さない：title 先頭の「とりあえず塾」と「何から決めるか」、
  H1 の骨格（とりあえず塾。何から決めるか、意味がないと言われる理由…）は維持する。
- 追加するのは見出しレベルのみ：title・description・H1・冒頭リードに、
  検証済み事実の範囲で「実績」と「逆転合格（明治）」を出す。
  使う事実：合格実績は東大・慶應・医学部・難関中学など、MARCH合格実績多数
  （いずれも本人提示・使用済みの文言）。合格率・人数内訳などの数値は作らない。
- build.py の制限（TITLE 12〜40字、DESC 60〜130字）を満たす。
- r133 CTR第1陣12ページには含まれていないページであることを確認済み。
- 公開はしない（未公開キュー。本人の指示でチャット側がまとめて公開する）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-09"
D.TODAY_JA = "2026年12月9日"

REL = "study-guides/juku-toriaezu"

NEW_TITLE = "とりあえず塾｜何から決めるかと、東大・明治など逆転合格の実績｜黒田塾"
NEW_DESC = (
    "「とりあえず塾」と探し始めた段階で決めることは3つだけです。目的・科目・予算の"
    "確認項目、形式の違い、相談や体験で見るべき点を整理します。東大・慶應・明治など"
    "MARCH合格実績多数の黒田塾が、逆転合格につながる決め方までまとめました。"
)

BODY: list[tuple[str, str, int]] = [
    (
        "<h1>とりあえず塾。何から決めるか、意味がないと言われる理由から考える。</h1>",
        "<h1>とりあえず塾。何から決めるか、意味がないと言われる理由と、逆転合格につながる選び方から考える。</h1>",
        1,
    ),
    (
        "この記事では、探し始めの順番と、相談や体験の場で確認すべき項目を整理します。",
        "この記事では、探し始めの順番と、相談や体験の場で確認すべき項目を整理します。"
        "迷ったときの判断材料になるのが実績です。書き手の黒田塾は、東大・慶應・医学部・"
        "難関中学などへの合格実績があり、MARCHへの合格実績も多数あります"
        "（明治大学への逆転合格の実績を含みます）。",
        1,
    ),
]


def apply_page(w: D.W) -> None:
    f = D.page(REL)
    raw = w.read(f)
    new = raw
    old_title = D.title_of(raw)
    if old_title != NEW_TITLE:
        new = D.replace_title(new, old_title, NEW_TITLE)
    old_desc = D.desc_of(raw)
    if old_desc != NEW_DESC:
        assert old_desc and new.count(old_desc) >= 1, f"{REL}: desc not found"
        new = new.replace(old_desc, NEW_DESC)
    for old, repl, expect in BODY:
        if repl in new:
            continue  # 適用済み（冪等）
        n = new.count(old)
        assert n == expect, f"{REL}: expected {expect} of {old[:40]!r}, got {n}"
        new = new.replace(old, repl)
    if new != raw:
        w.put(f, D.bump(new), "r187 とりあえず塾 見出し改革")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(NEW_TITLE) <= 40, f"title length {len(NEW_TITLE)}: {NEW_TITLE}"
    assert 60 <= len(NEW_DESC) <= 130, f"desc length {len(NEW_DESC)}"

    w = D.W(check=args.check)
    apply_page(w)

    if args.check:
        if w.changed:
            print(f"check: {len(w.changed)} file(s) would change")
            return 1
        print("check: no changes pending")
        return 0
    for p, content in w.changed.items():
        p.write_text(content, encoding="utf-8")
    print(f"applied: {len(w.changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
