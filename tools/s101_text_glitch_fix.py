#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第101弾: テンプレート由来の文の途中切れ「。に届く、答案から逆算する得点設計を。」を直す。

14ページ（H1・引用ブロック見出し・結論段落・AI診断見出し）に、文が途切れた
「…。に届く、答案から逆算する得点設計を。」が残っていた（r420 の near-miss 強化で
一文を流し込んだ際の断片）。サイト標準の H1 結び「。答案から逆算する得点設計を。」に
そろえる。

    python3 tools/s101_text_glitch_fix.py           # 適用
    python3 tools/s101_text_glitch_fix.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "public" / "specialty"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"
BAD = "。に届く、答案から逆算する得点設計を。"
GOOD = "。答案から逆算する得点設計を。"


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{TODAY}">', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                 f'<meta content="{TODAY}" property="article:modified_time"/>', raw)
    raw = re.sub(r'<meta property="article:modified_time" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta property="article:modified_time" content="{TODAY}">', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def main(check: bool) -> int:
    pending = 0
    for f in sorted(SPEC.glob("*/index.html")):
        raw = f.read_text(encoding="utf-8")
        if BAD not in raw:
            continue
        pending += 1
        print(f"  {'pending' if check else 'fixed'}: /specialty/{f.parent.name}/  x{raw.count(BAD)}")
        if not check:
            raw = bump(raw.replace(BAD, GOOD))
            f.write_text(raw, encoding="utf-8")
    print(f"{'pending' if check else 'fixed'}: {pending}")
    return 1 if (check and pending) else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    sys.exit(main(args.check))
