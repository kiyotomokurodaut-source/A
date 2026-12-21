#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾(r397統合後): 文書が二重化したページ（<html> が2回）を内側の完全な文書に直す。"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
fixed = []
for p in sorted(PUBLIC.rglob("*.html")):
    s = p.read_text(encoding="utf-8", errors="ignore")
    if s.count("<html") == 2:
        i = s.find("<html", 100)
        inner = s[i:]
        if inner.rstrip().endswith("</html>"):
            p.write_text(inner, encoding="utf-8")
            fixed.append(str(p))
print(f"s98_nestedfix: fixed {len(fixed)} {fixed}")
