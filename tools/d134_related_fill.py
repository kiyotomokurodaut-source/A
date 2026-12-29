#!/usr/bin/env python3
"""d134（2026-12-29）: 「あわせて読みたい学習ガイド」の節がない、または3本未満の学習ガイドだけに、
r31（tools/related_links_r31.py）と同じ選び方で関連ガイドを入れる。

r31 を全体に再実行すると、ほかの作業が手を入れた400本以上の節まで書き換わるため、
対象を節が足りないページに限る。日付は今日にそろえる。

    python3 tools/d134_related_fill.py           # 適用
    python3 tools/d134_related_fill.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import related_links_r31 as R  # noqa: E402
from d131_guides_enrich import bump  # noqa: E402

EMPTY = '<span class="r31-theme">（）</span>'
BLOCK = re.compile(re.escape(R.START) + r"(.*?)" + re.escape(R.END), re.S)


def short(raw: str) -> bool:
    m = BLOCK.search(raw)
    return not m or m.group(1).count("<li>") < 3


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    idx = R.build_index()
    inbound = R.inbound_counts()
    changed = 0
    for url in sorted(idx):
        info = idx[url]
        if EMPTY in info["raw"]:
            # 共通の科目・テーマがない組み合わせで空の括弧が出るため、括弧ごと外す
            new = info["raw"].replace(EMPTY, "")
            changed += 1
            if not a.check:
                info["path"].write_text(new, encoding="utf-8")
            continue
        if not short(info["raw"]):
            continue
        chunk = R.block(url, idx, inbound)
        if not chunk:
            print(f"  （候補なし）{url}")
            continue
        new = R.insert(info["raw"], chunk).replace(EMPTY, "")
        if new == info["raw"]:
            continue
        if short(new):
            print(f"  （3本未満のまま）{url}")
        new = bump(new)
        changed += 1
        if not a.check:
            info["path"].write_text(new, encoding="utf-8")
    print(f"d134 related_fill: {'未適用' if a.check else '更新'} {changed}ページ")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
