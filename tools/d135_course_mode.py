#!/usr/bin/env python3
"""d135（2026-12-29）: Course の courseMode を Google が受け付ける値（Online）にそろえる。

JSON-LD の "courseMode": ["オンライン"] は Google の Course 構造化データで
認識される値（Online / Onsite / Blended）ではないため、"Online" に置き換える。
JSON-LD の中の文字列だけを置き換え、本文や日付は変えない。

    python3 tools/d135_course_mode.py           # 適用
    python3 tools/d135_course_mode.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAT = re.compile(r'("courseMode":\s*)\["オンライン"\]')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    n = 0
    for f in (ROOT / "public").rglob("*.html"):
        raw = f.read_text(encoding="utf-8")
        new = PAT.sub(r'\1["Online"]', raw)
        if new != raw:
            n += 1
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d135 course_mode: {'未適用' if a.check else '更新'} {n}ページ")
    return 1 if a.check and n else 0


if __name__ == "__main__":
    raise SystemExit(main())
