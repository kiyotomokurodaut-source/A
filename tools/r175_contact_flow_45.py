#!/usr/bin/env python3
"""r175: 無料相談フロー文脈に残った「30分」表記を「45分」へ統一する（r174の残存消化）。

対象は無料相談の流れ・面談希望の案内に限る。月額プランの構成要素である
「面談30分」「30分面談」「週1回30分の面談」等は無料相談と無関係のため変更しない。
「<strong>30分の面談</strong>」と「30分の相談で、今の状況」は /contact/ 内の
無料相談フロー（s64手順・quick-start節）にのみ現れる文脈のため、対象を
/contact/ に限定する。

冪等：置換後文字列は置換前パターンを含まない。
対象は public/ 配下の index.html。index.md は md_export_r26.py で再生成する。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

GLOBAL_PATTERNS: list[tuple[str, str]] = [
    ("30分の流れを読んでから決める", "45分の流れを読んでから決める"),
    ("30分相談の流れを見る", "45分相談の流れを見る"),
    ("30分の相談の流れを見る", "45分の相談の流れを見る"),
    ("相談の入口（LINE・相談文・30分の流れ）を見る", "相談の入口（LINE・相談文・45分の流れ）を見る"),
    ("30分の面談を希望する方は", "45分の面談を希望する方は"),
]

CONTACT_ONLY_PATTERNS: list[tuple[str, str]] = [
    ("<strong>30分の面談</strong>", "<strong>45分の面談</strong>"),
    ("30分の相談で、今の状況と最初の7日間", "45分の相談で、今の状況と最初の7日間"),
]


def main() -> int:
    check = "--check" in sys.argv
    total = 0
    changed_files: list[str] = []
    for path in sorted(PUBLIC.rglob("index.html")):
        text = path.read_text(encoding="utf-8")
        new = text
        patterns = list(GLOBAL_PATTERNS)
        if path.parent == PUBLIC / "contact":
            patterns += CONTACT_ONLY_PATTERNS
        for old, repl in patterns:
            n = new.count(old)
            if n:
                total += n
                new = new.replace(old, repl)
        if new != text:
            changed_files.append(str(path.relative_to(ROOT)))
            if not check:
                path.write_text(new, encoding="utf-8")
    print(f"replacements: {total}")
    for f in changed_files:
        print(f"  {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
