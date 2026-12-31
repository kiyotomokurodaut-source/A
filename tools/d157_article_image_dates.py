#!/usr/bin/env python3
"""d157: 構造化データの小さな欠けを埋める。冪等。新しい日付や画像は作らない。
1. Article ノードに image がないページへ、そのページ自身の og:image を入れる。
2. byline のないページで、構造化データの dateModified と meta last-modified / article:modified_time が
   食い違うとき、いちばん新しい既存の日付にそろえる。"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
OG = re.compile(r'<meta content="(https://[^"]+)" property="og:image"/>|<meta property="og:image" content="(https://[^"]+)"')
STYLES = (dict(ensure_ascii=False, separators=(",", ":")), dict(ensure_ascii=False, separators=(", ", ": ")))
DM = re.compile(r'("dateModified":\s*")(\d{4}-\d{2}-\d{2})(")')
LM = re.compile(r'(<meta content=")(\d{4}-\d{2}-\d{2})(" name="last-modified"/>)')
AM = re.compile(r'(<meta content=")(\d{4}-\d{2}-\d{2})(" property="article:modified_time"/>)')


def add_image(raw: str) -> str:
    m = OG.search(raw)
    if not m:
        return raw
    img = m.group(1) or m.group(2)

    def sub(x: re.Match) -> str:
        js = x.group(2)
        if '"Article"' not in js and '"BlogPosting"' not in js:
            return x.group(0)
        d = json.loads(js)
        style = next((o for o in STYLES if json.dumps(d, **o) == js), STYLES[0])
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        ch = False
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") in ("Article", "BlogPosting") and not n.get("image"):
                n["image"] = img
                ch = True
        return x.group(1) + json.dumps(d, **style) + x.group(3) if ch else x.group(0)
    return LD.sub(sub, raw)


def sync_dates(raw: str) -> str:
    if 'class="byline"' in raw:
        return raw
    vals = [x[1] for x in DM.findall(raw)] + [x[1] for x in LM.findall(raw)] + [x[1] for x in AM.findall(raw)]
    if len(set(vals)) <= 1:
        return raw
    mod = max(vals)
    raw = DM.sub(lambda x: x.group(1) + mod + x.group(3), raw)
    raw = LM.sub(lambda x: x.group(1) + mod + x.group(3), raw)
    return AM.sub(lambda x: x.group(1) + mod + x.group(3), raw)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    c = {"image": 0, "dates": 0}
    changed = 0
    for p in PUB.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        new = add_image(raw)
        if new != raw:
            c["image"] += 1
        n2 = sync_dates(new)
        if n2 != new:
            c["dates"] += 1
        if n2 != raw:
            changed += 1
            if not a.check:
                p.write_text(n2, encoding="utf-8")
    print(f"d157 article_image_dates: {'未適用' if a.check else '更新'} {changed}ページ {c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
