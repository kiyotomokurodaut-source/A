#!/usr/bin/env python3
"""d163（2026-12-31）: 組織の JSON-LD の受付時間の説明をそろえる。

各ページの EducationalOrganization は openingHoursSpecification が「毎日0:00〜23:59」で、
説明文が「オンライン相談の受付（LINE・相談文・電話）。」だった。電話は実際には
月〜金10:00〜21:00・土10:00〜18:00・日曜休み（トップの contactPoint と本文の表記）なので、
24時間の受付は公式LINE・相談文であることを明記し、電話の時間を書き添える。
日付（dateModified）は変えない（本文の変更ではないため）。冪等・--check対応。
"""
from __future__ import annotations
import argparse
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
OLD = "オンライン相談の受付（LINE・相談文・電話）。"
NEW = "公式LINE・相談文によるオンライン相談の受付（24時間）。電話の受付は月〜金10:00〜21:00、土10:00〜18:00、日曜休み。"


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    n = 0
    for p in sorted(PUB.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        if OLD not in raw:
            continue
        n += 1
        if not a.check:
            p.write_text(raw.replace(OLD, NEW), encoding="utf-8")
    print(f"d163 contact_hours_entity: {'未適用' if a.check else '更新'} {n}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
