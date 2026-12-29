#!/usr/bin/env python3
"""d133（2026-12-29〜）: 大学×科目ページ（/specialty/<大学>-<科目>/）への加筆。

本文は tools/d133_subject_data.py。各ページの「黒田塾の受講プランと年間総額」の節
（なければ「よくある質問」、「本番講評・速報枠」の節、さらになければ「関連ガイド・無料ツール」の節）の直前に、マーカー付きで差し込む。日付は今日に揃える。

    python3 tools/d133_subject_enrich.py           # 適用
    python3 tools/d133_subject_enrich.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from d131_guides_enrich import bump  # noqa: E402
from d133_subject_data import PAGES  # noqa: E402

SPEC = ROOT / "public" / "specialty"
PLAN = re.compile(r'<section[^>]*>\s*<h2[^>]*>黒田塾の受講プランと年間総額')
FAQ = re.compile(r'<section id="faq">\s*<h2[^>]*>よくある質問</h2>')
SOKUHO = re.compile(r'<section[^>]*>\s*<h2>4\. [^<]*本番講評')
REL = re.compile(r'<section[^>]*>\s*<h2[^>]*>関連ガイド・無料ツール</h2>')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for slug, body in PAGES.items():
        f = SPEC / slug / "index.html"
        if not f.exists():
            print(f"  （ページなし）{slug}")
            continue
        raw = f.read_text(encoding="utf-8")
        s, e = f"<!-- d133:{slug} -->", f"<!-- /d133:{slug} -->"
        block = f"{s}{body.strip()}{e}\n"
        if s in raw:
            cur = re.search(re.escape(s) + r".*?" + re.escape(e) + r"\n?", raw, re.S)
            if cur.group(0) == block:
                continue
            new = raw[:cur.start()] + block + raw[cur.end():]
        else:
            m = PLAN.search(raw) or SOKUHO.search(raw) or FAQ.search(raw) or REL.search(raw)
            if not m:
                print(f"  （位置なし）{slug}")
                continue
            new = raw[:m.start()] + block + raw[m.start():]
        new = bump(new)
        changed += 1
        if not a.check:
            f.write_text(new, encoding="utf-8")
    print(f"d133 subject_enrich: {'未適用' if a.check else '更新'} {changed}ページ（全{len(PAGES)}本）")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
