#!/usr/bin/env python3
"""d136（2026-12-29）: JSON-LD の Article に mainEntityOfPage がないページへ、canonical URL を入れる。

JSON-LD の中の Article ノードだけを書き換え、本文や日付は変えない。

    python3 tools/d136_article_mep.py           # 適用
    python3 tools/d136_article_mep.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
CANON = re.compile(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"|<link[^>]*href="([^"]+)"[^>]*rel="canonical"')


def fix(node, url: str) -> bool:
    hit = False
    if isinstance(node, dict):
        if node.get("@type") in ("Article", "BlogPosting", "NewsArticle") and not node.get("mainEntityOfPage"):
            node["mainEntityOfPage"] = {"@type": "WebPage", "@id": url}
            hit = True
        for v in node.values():
            hit = fix(v, url) or hit
    elif isinstance(node, list):
        for v in node:
            hit = fix(v, url) or hit
    return hit


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    n = 0
    for f in (ROOT / "public").rglob("*.html"):
        raw = f.read_text(encoding="utf-8")
        if '"Article"' not in raw:
            continue
        m = CANON.search(raw)
        if not m:
            continue
        url = m.group(1) or m.group(2)
        changed = False

        def rep(mm):
            nonlocal changed
            try:
                d = json.loads(mm.group(2))
            except ValueError:
                return mm.group(0)
            if not fix(d, url):
                return mm.group(0)
            changed = True
            compact = "\n" not in mm.group(2).strip() and ", " not in mm.group(2)[:200]
            body = json.dumps(d, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(d, ensure_ascii=False)
            return mm.group(1) + body + mm.group(3)

        new = LD.sub(rep, raw)
        if changed:
            n += 1
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d136 article_mep: {'未適用' if a.check else '更新'} {n}ページ")
    return 1 if a.check and n else 0


if __name__ == "__main__":
    raise SystemExit(main())
