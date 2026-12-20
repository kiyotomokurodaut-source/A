#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: CTAマイクロコピーに「無料・勧誘なし・24時間以内返信」を明記。

    python3 tools/s92_cta.py            # 適用（冪等）
    python3 tools/s92_cta.py --check    # 未適用なら exit 1

- 全ページの r27 中盤CTAの2行を、事実を変えずに言い切る形へ:
    無理な勧誘はしません（相談だけでも歓迎） → 無料・勧誘なし（相談だけでも歓迎）
    東大教育学部卒の黒田が直接返信（原則24時間以内） → 東大教育学部卒の黒田が直接返信（24時間以内返信）
- 生成器（s81_common / line_cro_r27 ほか）の同文字列も同期し、--check を保つ。
- 電話番号は追加しない。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

OLD1 = "無理な勧誘はしません（相談だけでも歓迎）"
NEW1 = "無料・勧誘なし（相談だけでも歓迎）"
OLD2 = "東大教育学部卒の黒田が直接返信（原則24時間以内）"
NEW2 = "東大教育学部卒の黒田が直接返信（24時間以内返信）"
OLD2B = "東大教育学部卒の黒田が直接返信（原則24時間以内）"
NEW2B = "東大教育学部卒の黒田が直接返信（24時間以内返信）"

GEN_FILES = [
    "tools/s81_common.py", "tools/s81_fix_merge.py", "tools/s82b_fix_baseline.py",
    "tools/s85_baseline_fix.py", "tools/line_cro_r27.py",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed = 0
    old_left = 0
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        if OLD1 not in raw and OLD2 not in raw:
            continue
        old_left += raw.count(OLD1) + raw.count(OLD2)
        new = raw.replace(OLD1, NEW1).replace(OLD2, NEW2)
        if new != raw:
            changed += 1
            if not args.check:
                p.write_text(new, encoding="utf-8")

    gen_changed = 0
    for rel in GEN_FILES:
        f = ROOT / rel
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8")
        n = t.replace(OLD1, NEW1).replace(OLD2B, NEW2B)
        if n != t:
            gen_changed += 1
            if not args.check:
                f.write_text(n, encoding="utf-8")

    if args.check:
        if changed or gen_changed:
            print(f"s92_cta: 未適用 HTML {changed}ページ / 生成器 {gen_changed}本")
            return 1
        print("s92_cta: PASS（CTAマイクロコピー統一済み）")
        return 0
    print(f"s92_cta: HTML {changed}ページ更新 / 生成器 {gen_changed}本更新")
    return 0


if __name__ == "__main__":
    sys.exit(main())
