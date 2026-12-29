#!/usr/bin/env python3
"""d140（2026-12-29）: 本文の短い個別ページ（/kyotsu/ など）に、実践的な節を1つ差し込む。

本文は tools/d140_section_data.py の PAGES（"ディレクトリ/スラッグ" → HTML）。
「よくある質問」の節（なければ「関連ページ」の節）の直前に、マーカー付きで入れる。日付は今日にそろえる。

    python3 tools/d140_section_enrich.py           # 適用
    python3 tools/d140_section_enrich.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from d131_guides_enrich import bump  # noqa: E402
from d140_section_data import PAGES  # noqa: E402

ANCHORS = [
    re.compile(r'<section[^>]*>\s*<h2[^>]*>よくある質問'),
    re.compile(r'<section[^>]*>\s*<h2[^>]*>関連ページ</h2>'),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for rel, body in PAGES.items():
        f = ROOT / "public" / rel / "index.html"
        if not f.exists():
            print(f"  （ページなし）{rel}")
            continue
        raw = f.read_text(encoding="utf-8")
        key = rel.replace("/", ":")
        s, e = f"<!-- d140:{key} -->", f"<!-- /d140:{key} -->"
        block = f"{s}{body.strip()}{e}\n"
        if s in raw:
            cur = re.search(re.escape(s) + r".*?" + re.escape(e) + r"\n?", raw, re.S)
            if cur.group(0) == block:
                continue
            new = raw[:cur.start()] + block + raw[cur.end():]
        else:
            m = None
            for pat in ANCHORS:
                m = pat.search(raw)
                if m:
                    break
            if not m:
                print(f"  （位置なし）{rel}")
                continue
            new = raw[:m.start()] + block + raw[m.start():]
        new = bump(new)
        changed += 1
        if not a.check:
            f.write_text(new, encoding="utf-8")
    print(f"d140 section_enrich: {'未適用' if a.check else '更新'} {changed}ページ（全{len(PAGES)}本）")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
