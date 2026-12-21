#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾(r397統合後): インラインJSが1KBを超えるページのツールスクリプトを外部JSへ移す（deep #106）。"""
from __future__ import annotations
import argparse, hashlib, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def page_inline_js(s: str):
    return [m for m in re.finditer(r'<script(?![^>]*ld\+json)([^>]*)>(.*?)</script>', s, re.S) if m.group(2).strip()]


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); args = ap.parse_args()
    changed = []
    for p in sorted(PUBLIC.rglob("index.html")):
        s = p.read_text(encoding="utf-8")
        js = page_inline_js(s)
        total = sum(len(m.group(2).encode()) for m in js)
        if total <= 1000:
            continue
        # 最大のスクリプトを外部化
        big = max(js, key=lambda m: len(m.group(2).encode()))
        body = big.group(2).strip()
        h = hashlib.sha256(body.encode()).hexdigest()[:12]
        slug = str(p.relative_to(PUBLIC)).replace("/index.html", "").replace("/", "-") or "home"
        name = f"s98-js-{slug}-{h}.js"
        outp = PUBLIC / "assets" / name
        if not args.check:
            outp.write_text(body, encoding="utf-8")
        repl = f'<script defer src="/assets/{name}"></script>'
        s2 = s[:big.start()] + repl + s[big.end():]
        changed.append(str(p.relative_to(PUBLIC)))
        if not args.check:
            p.write_text(s2, encoding="utf-8")
    print(f"s98_inlinejs: changed {len(changed)} {changed}")
    return 1 if (args.check and changed) else 0


if __name__ == "__main__":
    raise SystemExit(main())
