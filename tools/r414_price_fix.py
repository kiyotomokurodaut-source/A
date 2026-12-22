#!/usr/bin/env python3
"""r414: fix stale pre-2026-12-21 pricing left in the tree.

Canonical pricing (/pricing/, revised 2026-12-21): monthly plans
20,000 / 40,000 / 55,000 / 90,000 / 120,000 JPY (tax incl., 4 sets/month);
annual prepay = 10 months' worth (2 months free).

Stale items found by tools/r414_price_audit.py:
- "24,000〜120,000" range wording in 30 HTML pages + their .md mirrors
  (all occurrences state Kuroda's own tuition range; no legitimate use).
- data/kuroda-pricing/data.json: 面談のみ 24000 (now 20000), 授業のみ
  30000 (now 40000), and annualPrepay 240000/300000/799900/1049900
  (now monthly x10 = 200000/400000/900000/1200000).
- data/kuroda-pricing/data.csv: annual column 240,000 / 300,000 for the
  first two plans (now 200,000 / 400,000).
Idempotent: replacements are exact-match and verified by counts.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
changed = []

# 1) range wording in HTML + MD mirrors
for p in sorted(ROOT.rglob("*")):
    if p.is_file() and p.suffix in (".html", ".md"):
        t = p.read_text(encoding="utf-8", errors="ignore")
        if "24,000〜120,000" in t:
            p.write_text(t.replace("24,000〜120,000", "20,000〜120,000"), encoding="utf-8")
            changed.append(str(p.relative_to(ROOT)))

# 2) dataset JSON
jp = ROOT / "data/kuroda-pricing/data.json"
t = jp.read_text(encoding="utf-8")
pairs = [
    ('"monthly": 24000', '"monthly": 20000'),
    ('"annualPrepay": 240000', '"annualPrepay": 200000'),
    ('"monthly": 30000', '"monthly": 40000'),
    ('"annualPrepay": 300000', '"annualPrepay": 400000'),
    ('"annualPrepay": 799900', '"annualPrepay": 900000'),
    ('"annualPrepay": 1049900', '"annualPrepay": 1200000'),
]
for old, new in pairs:
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
jp.write_text(t, encoding="utf-8")
changed.append("data/kuroda-pricing/data.json")

# 3) dataset CSV annual column
cp = ROOT / "data/kuroda-pricing/data.csv"
t = cp.read_text(encoding="utf-8")
for old, new in [('"240,000円"', '"200,000円"'), ('"300,000円"', '"400,000円"')]:
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
cp.write_text(t, encoding="utf-8")
changed.append("data/kuroda-pricing/data.csv")

print(f"changed files: {len(changed)}")
for c in changed:
    print(" ", c)
