#!/usr/bin/env python3
"""r414 audit: list every '24,000' occurrence in public/*.html with context.

Classification is manual (printed contexts); only occurrences that state
Kuroda's own tuition range with the stale 24,000 lower bound are stale.
Legitimate uses (other schools' fees, per-item prices) must be left alone.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
pat = re.compile(r"24,000")

hits = []
for p in sorted(ROOT.rglob("index.html")):
    t = p.read_text(encoding="utf-8", errors="ignore")
    for m in pat.finditer(t):
        s = max(0, m.start() - 60)
        e = min(len(t), m.end() + 60)
        ctx = re.sub(r"\s+", " ", t[s:e])
        hits.append((str(p.relative_to(ROOT)), ctx))

print(f"total occurrences: {len(hits)}")
for f, c in hits:
    print(f"--- {f}\n    {c}")
