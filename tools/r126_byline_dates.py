#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r126: byline に公開日・更新日の可視表示がないページへ、ページ自身の
datePublished / last-modified を使って日付を補う（r29の学習ガイド形式に合わせる）。

    python3 tools/r126_byline_dates.py            # 書き込み
    python3 tools/r126_byline_dates.py --check    # 点検のみ（残件数を表示）

新しい日付は作らない。byline がないページ・日付が読めないページは対象外。
冪等：byline 内に「更新日」があれば skip する。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

BYLINE_RE = re.compile(r'<p class="byline">(.*?)</p>', re.S)
PUB_RE = re.compile(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})"')
MOD_RES = [
    re.compile(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>'),
    re.compile(r'<meta name="last-modified" content="(\d{4}-\d{2}-\d{2})">'),
]


def jp(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(y)}年{int(m)}月{int(d)}日"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed = 0
    remaining = 0
    for path in sorted(PUBLIC.glob("**/index.html")):
        raw = path.read_text(encoding="utf-8")
        if "更新日" in raw or "最終更新" in raw:
            continue
        pub_m = PUB_RE.search(raw)
        mod_m = next((r.search(raw) for r in MOD_RES if r.search(raw)), None)
        if not mod_m:
            dm = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})"', raw)
            mod_m = dm
        b_m = BYLINE_RE.search(raw)
        if b_m and "更新" in b_m.group(1):
            continue  # 既に何らかの更新表記がある byline は触らない
        if not mod_m or not b_m:
            remaining += 1
            continue
        mod = mod_m.group(1)
        if pub_m:
            pub = pub_m.group(1)
            suffix = (
                f'｜公開日：<time datetime="{pub}">{jp(pub)}</time>'
                f' ｜ 更新日：<time datetime="{mod}">{jp(mod)}</time>'
            )
        else:
            # datePublished を持たないトップレベルページは更新日のみ補う
            suffix = f'｜更新日：<time datetime="{mod}">{jp(mod)}</time>'
        new = raw[: b_m.start()] + f'<p class="byline">{b_m.group(1)}{suffix}</p>' + raw[b_m.end():]
        if args.check:
            changed += 1
            continue
        path.write_text(new, encoding="utf-8")
        changed += 1

    label = "対象（未適用）" if args.check else "適用"
    print(f"{label}: {changed} ページ / 日付・byline不足で対象外: {remaining} ページ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
