#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第86弾: 主要勝負ページへ AI検索向け要約ブロック（s86_blocks）を配置する。

    python3 tools/s86_aio_blocks.py            # 適用（冪等）
    python3 tools/s86_aio_blocks.py --check    # 未適用の確認だけ（exit 1）

各ページの `<section id="faq">` の直前に `<!-- s86:ai-summary:start -->` ブロックを置く。
すでにある場合は内容を差し替える（冪等）。s81_common.build_page も同じ位置に挿入する
ため、s84/s85 の生成ページは build_page の出力と一致する。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s86_blocks  # noqa: E402

START = "<!-- s86:ai-summary:start -->"
END = "<!-- s86:ai-summary:end -->"
PAT = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def apply_page(path: str, check: bool, problems: list[str]) -> int:
    d = next(b for b in s86_blocks.BLOCKS if b["path"] == path)
    n = len(strip_tags(d["island"]))
    if not 40 <= n <= 60:
        problems.append(f"{path}: island が{n}字（40〜60字）")
    p = PUBLIC / path.strip("/") / "index.html"
    if not p.is_file():
        problems.append(f"{path}: ページがない")
        return 0
    raw = p.read_text(encoding="utf-8")
    blk = s86_blocks.block_html(d)
    if PAT.search(raw):
        new = PAT.sub(lambda _m: blk, raw, count=1)
        if raw.count(START) > 1:
            problems.append(f"{path}: s86 ブロックが複数ある")
        if new == raw:
            return 0
        if not check:
            p.write_text(new, encoding="utf-8")
        return 1
    i = raw.find('<section id="faq"')
    if i < 0:
        i = raw.rfind("</main>")
        if i < 0:
            problems.append(f"{path}: </main> がない")
            return 0
        new = raw[:i] + blk + raw[i:]
    else:
        new = raw[:i] + blk + raw[i:]
    if not check:
        p.write_text(new, encoding="utf-8")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    problems: list[str] = []
    changed = 0
    for path in s86_blocks.targets():
        changed += apply_page(path, args.check, problems)
    if problems:
        print("\n".join(problems))
        print(f"問題 {len(problems)}件")
        return 1
    print(("未適用 " if args.check else "更新 ") + str(changed) + " ページ")
    if args.check:
        print("s86 AI要約ブロック: PASS" if changed == 0 else "s86 AI要約ブロック: 未適用あり")
        return 1 if changed else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
