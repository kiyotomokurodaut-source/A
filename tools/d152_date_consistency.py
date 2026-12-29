#!/usr/bin/env python3
"""d152: 記事上部bylineの公開日・更新日と、構造化データ（datePublished/dateModified）・
meta（last-modified / article:modified_time）の食い違いをそろえる。冪等。新しい日付は作らない。
- 公開日：構造化データの datePublished（複数あれば最も早いもの）。無ければbylineの表示日付。
- 更新日：構造化データの dateModified・meta last-modified・bylineの更新日表示のうち、最も新しいもの。
- byline の <time datetime> と表示日付を一致させる（入れ替わっていたものも直す）。"""
from __future__ import annotations
import argparse
import re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
BY = re.compile(r'(<p class="byline">[^\n]*?公開日：)<time datetime="([\d-]+)">(\d{4})年(\d{1,2})月(\d{1,2})日</time>( ｜ 更新日：)<time datetime="([\d-]+)">(\d{4})年(\d{1,2})月(\d{1,2})日</time>(</p>)')
DP = re.compile(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})"')
DM = re.compile(r'("dateModified":\s*")(\d{4}-\d{2}-\d{2})(")')
LM = re.compile(r'(<meta content=")(\d{4}-\d{2}-\d{2})(" name="last-modified"/>)')
AM = re.compile(r'(<meta content=")(\d{4}-\d{2}-\d{2})(" property="article:modified_time"/>)')


def ja(d: str) -> str:
    y, m, dd = d.split("-")
    return f"{int(y)}年{int(m)}月{int(dd)}日"


def iso(y: str, m: str, d: str) -> str:
    return f"{y}-{int(m):02d}-{int(d):02d}"


def fix(s: str) -> str:
    m = BY.search(s)
    if not m:
        return s
    pub_txt = iso(m.group(3), m.group(4), m.group(5))
    mod_txt = iso(m.group(8), m.group(9), m.group(10))
    dps = DP.findall(s)
    pub = min(dps) if dps else pub_txt
    cands = [mod_txt] + [x[1] for x in DM.findall(s)] + [x[1] for x in LM.findall(s)]
    mod = max(cands)
    if mod < pub:
        mod = pub
    by = (f'{m.group(1)}<time datetime="{pub}">{ja(pub)}</time>{m.group(6)}'
          f'<time datetime="{mod}">{ja(mod)}</time>{m.group(11)}')
    s = s[:m.start()] + by + s[m.end():]
    s = DM.sub(lambda x: x.group(1) + mod + x.group(3), s)
    s = LM.sub(lambda x: x.group(1) + mod + x.group(3), s)
    s = AM.sub(lambda x: x.group(1) + mod + x.group(3), s)
    return s


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for p in PUB.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        if 'class="byline"' not in raw:
            continue
        new = fix(raw)
        if new != raw:
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d152 date_consistency: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
