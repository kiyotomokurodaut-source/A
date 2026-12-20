#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: 構造化データの datePublished 補強（主要ハブ・法務ページ29本）。

    python3 tools/s92_schema_dates.py            # 適用（冪等）
    python3 tools/s92_schema_dates.py --check    # 未適用なら exit 1

- WebPage / ProfilePage / CollectionPage / ContactPage / FAQPage のノードが
  dateModified だけを持ち datePublished を欠く場合、dateModified と同じ日付を
  datePublished として追加する（初出日が未記録のため、公開済みの更新日を採用）。
- JSON-LD の他の値・並びは変えない。パースできることを検証する。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
PAGE_TYPES = ("WebPage", "ProfilePage", "CollectionPage", "ContactPage", "FAQPage")


def patch_body(body: str) -> str | None:
    if '"dateModified"' not in body or '"datePublished"' in body:
        return None
    if not any(f'"@type":"{t}"' in body or f'"@type": "{t}"' in body for t in PAGE_TYPES):
        return None
    m = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})"', body)
    if not m:
        return None
    date = m.group(1)
    new = body[:m.start()] + f'"datePublished":"{date}",' + body[m.start():]
    try:
        json.loads(new)
    except Exception:
        return None
    return new


def process(page: Path) -> bool:
    raw = page.read_text(encoding="utf-8")
    if '"datePublished"' in raw:
        return False
    changed = False

    def repl(m: re.Match) -> str:
        nonlocal changed
        new_body = patch_body(m.group(2))
        if new_body is None:
            return m.group(0)
        changed = True
        return m.group(1) + new_body + m.group(3)

    new_raw = LD_RE.sub(repl, raw)
    if changed:
        page.write_text(new_raw, encoding="utf-8")
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    todo = [p for p in sorted(PUBLIC.rglob("index.html"))
            if '"datePublished"' not in p.read_text(encoding="utf-8", errors="ignore")]
    if args.check:
        if todo:
            print(f"s92_schema_dates: 未適用 {len(todo)}ページ")
            for p in todo[:10]:
                print("  ", p.relative_to(PUBLIC))
            return 1
        print("s92_schema_dates: PASS（datePublished 欠落 0）")
        return 0
    n = sum(1 for p in todo if process(p))
    print(f"s92_schema_dates: {n}ページへ datePublished を追加")
    return 0


if __name__ == "__main__":
    sys.exit(main())
