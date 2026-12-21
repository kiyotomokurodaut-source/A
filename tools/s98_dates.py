#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: article:modified_time / article:published_time メタを Article JSON-LD の
dateModified / datePublished に同期する（build --check・deep #115 の日付不一致を解消）。冪等。

    python3 tools/s98_dates.py [--check]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def article_dates(raw: str):
    pub = mod = None
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        if '"Article"' not in b and '"BlogPosting"' not in b:
            continue
        try:
            d = json.loads(b)
        except Exception:
            continue
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") in ("Article", "BlogPosting"):
                pub = pub or n.get("datePublished")
                mod = mod or n.get("dateModified")
    return pub, mod


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    for p in sorted(PUBLIC.rglob("index.html")):
        raw = p.read_text(encoding="utf-8")
        pub, mod = article_dates(raw)
        if not mod:
            continue
        new = raw
        for key, val in (("article:modified_time", mod), ("article:published_time", pub)):
            pass
        # meta name="last-modified" も dateModified に合わせる（deep #115 三重一致）
        m3 = re.search(r'<meta content="([^"]*)" name="last-modified"/>', new)
        if m3 and m3.group(1) != mod:
            new = new.replace(m3.group(0), f'<meta content="{mod}" name="last-modified"/>', 1)
        for key, val in (("article:modified_time", mod), ("article:published_time", pub)):
            if not val:
                continue
            m = re.search(r'<meta content="([^"]*)" property="%s"/>' % re.escape(key), new)
            if m and m.group(1) != val:
                new = new.replace(m.group(0), f'<meta content="{val}" property="{key}"/>', 1)
            else:
                m2 = re.search(r'<meta property="%s" content="([^"]*)"/>' % re.escape(key), new)
                if m2 and m2.group(1) != val:
                    new = new.replace(m2.group(0), f'<meta property="{key}" content="{val}"/>', 1)
        if new != raw:
            changed.append(str(p))
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"s98_dates: changed {len(changed)} pages")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
