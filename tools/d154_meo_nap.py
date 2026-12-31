#!/usr/bin/env python3
"""d154: MEO向けに、全ページの組織（#organization）の構造化データへ電話番号をそろえて入れる。冪等。
名前・電話（NAP）の一貫性：本人の方針どおり電話番号は公開、住所は非公開のまま（address は足さない）。
- EducationalOrganization 直下に telephone がなければ足す
- contactPoint（1件のdict）に telephone がなければ足す"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
ORG = "https://kurodaschool.jp/#organization"
TEL = "+81-90-8473-2403"
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
STYLES = (dict(ensure_ascii=False, separators=(",", ":")), dict(ensure_ascii=False, separators=(", ", ": ")))


def fix_node(n: dict) -> bool:
    ch = False
    if "telephone" not in n:
        n["telephone"] = TEL
        ch = True
    cp = n.get("contactPoint")
    if isinstance(cp, dict) and "telephone" not in cp:
        cp["telephone"] = TEL
        ch = True
    return ch


def fix(raw: str) -> str:
    def sub(m: re.Match) -> str:
        js = m.group(2)
        if ORG not in js:
            return m.group(0)
        d = json.loads(js)
        style = next((o for o in STYLES if json.dumps(d, **o) == js), STYLES[0])
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        ch = False
        for n in nodes:
            if isinstance(n, dict) and n.get("@id") == ORG and str(n.get("@type", "")).endswith("Organization"):
                ch |= fix_node(n)
        if not ch:
            return m.group(0)
        return m.group(1) + json.dumps(d, **style) + m.group(3)
    return LD.sub(sub, raw)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for p in PUB.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        if ORG not in raw:
            continue
        new = fix(raw)
        if new != raw:
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d154 meo_nap: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
