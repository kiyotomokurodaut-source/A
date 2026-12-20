#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: ユーザー向けHTMLから制作バッチ表記（「第◯弾」）を撤去する。

    python3 tools/s92_labels.py            # 適用（冪等）
    python3 tools/s92_labels.py --check    # 残存があれば exit 1

方針:
- 公開HTML（public/**/*.html）に残る「第81弾で追加」「第2弾」「第85弾」などの
  制作バッチ由来の見出し・文言を、利用者に意味の通る自然な日本語へ置き換える。
- 表現は事実を変えない（「対策ページを用意している大学です」等）。
- .md は build.py が HTML から再生成するため対象外。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
PAT = re.compile(r"第[0-9０-９]+弾")

# 順に適用する (pattern, replacement)。文脈ごとに自然な言い方へ。
RULES: list[tuple[str, str]] = [
    # 見出し・ラベルの括弧書き
    (r"・第[0-9]+弾追加）", "）"),
    (r"（第[0-9]+弾追加）", ""),
    (r"（第[0-9]+弾で[0-9]+本を追加）", ""),
    (r"（第[0-9]+弾）", ""),
    # 「対策ページを追加した大学です」
    (r"第[0-9]+弾で対策ページを追加した大学です", "対策ページを用意している大学です"),
    # 関連ページの見出し
    (r"<strong>第[0-9]+弾で追加・強化した関連ページ：</strong>", "<strong>あわせて読みたい関連ページ：</strong>"),
    (r"<strong>第[0-9]+弾で追加したガイド：</strong>", "<strong>あわせて読みたいガイド：</strong>"),
    (r"<strong>第[0-9]+弾で追加した[^<]*ガイド：</strong>", "<strong>あわせて読みたいガイド：</strong>"),
    (r"第[0-9]+弾で追加した共通テストのガイド：", "あわせて読みたい共通テストのガイド："),
    (r"第[0-9]+弾で追加した[0-9]+本のうち、このページに関係するガイドです。", "このページに関係するガイドです。"),
    # site-map の追加ページ見出し
    (r"第[0-9]+弾の追加ページ（", "追加ページ（"),
    (r"第[0-9]+弾の学習ガイド", "学習ガイド"),
    # data ハブの更新履歴
    (r"第[0-9]+弾では、", ""),
    (r"第[0-9]+弾で", ""),
    # study-guides ハブの見出し
    (r"第[0-9]+弾で追加した学習ガイド（", "学習ガイド（"),
    # zenkoku-gakubu の先行公開注記
    (r"第[0-9]+弾より前に公開した", "先行公開した"),
    # その他の見出し
    (r"第[0-9]+弾で追加した大学別・医学部の対策ページ", "大学別・医学部の対策ページ"),
    (r"第[0-9]+弾で追加した", "追加した"),
]


def apply_text(text: str) -> str:
    for pat, rep in RULES:
        text = re.sub(pat, rep, text)
    return text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed = 0
    residual: list[tuple[str, str]] = []
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        if not PAT.search(raw):
            continue
        new = apply_text(raw)
        if new != raw:
            changed += 1
            if not args.check:
                p.write_text(new, encoding="utf-8")
        for m in PAT.finditer(new):
            a = max(0, m.start() - 30)
            b = min(len(new), m.end() + 30)
            residual.append((str(p.relative_to(PUBLIC)), new[a:b].replace("\n", " ")))

    if args.check:
        if changed or residual:
            print(f"NGlabels: 未適用 {changed}ページ / 残存 {len(residual)}件")
            for f, ctx in residual[:20]:
                print("  ", f, "|", ctx)
            return 1
        print("s92_labels: PASS（第◯弾の表記 0件）")
        return 0

    print(f"s92_labels: {changed}ページ更新 / 残存 {len(residual)}件")
    for f, ctx in residual[:20]:
        print("  ", f, "|", ctx)
    return 0 if not residual else 1


if __name__ == "__main__":
    sys.exit(main())
