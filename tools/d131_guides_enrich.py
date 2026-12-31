#!/usr/bin/env python3
"""d131（2026-12-29〜）: 本文が3,000字に届かない学習ガイドへの加筆。

本文は tools/d131_guides_data.py（スラッグ → HTML 断片）。各ページの
「よくある質問（FAQ）」の節の直前に、マーカー付きで差し込む（再実行で置き換え）。
数値・統計・出典の要る主張は書いていない（手順・判断基準・失敗と直し方のみ）。
差し込んだページは meta last-modified・JSON-LD dateModified・画面の更新日を今日に揃える。

使い方:
    python3 tools/d131_guides_enrich.py           # 適用
    python3 tools/d131_guides_enrich.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from d131_guides_data import EXTRA, EXTRA2, GUIDES  # noqa: E402

PUBLIC = ROOT / "public" / "study-guides"
TODAY = "2027-01-01"
TODAY_JA = "2027年1月1日"
FAQ = re.compile(r'<section[^>]*>\s*<h2[^>]*>よくある質問（FAQ）</h2>')
FLOW = re.compile(r'<section[^>]*>\s*<h2[^>]*>黒田塾の進め方と料金</h2>')
FAQ2 = re.compile(r'<section id="faq">\s*<h2[^>]*>よくある質問</h2>')
NEXT = re.compile(r'<section[^>]*>\s*<h2[^>]*>次に試すこと</h2>')
FAQ3 = re.compile(r'<section[^>]*>\s*<h2[^>]*>\d+\. よくある質問（FAQ）</h2>')
FAQ4 = re.compile(r'<h2[^>]*>\d+\. よくある質問（FAQ）</h2>')
NIJI = re.compile(r'<(?:section|div)[^>]*>\s*<h2[^>]*>2027年度 前期2次試験')
FAQ5 = re.compile(r'<h2[^>]*>よくある質問（FAQ）</h2>')
FAQ6 = re.compile(r'<h2[^>]*>(?:よくある質問|関連ページ・無料ツール)</h2>')
FAQ7 = re.compile(r'<h2[^>]*>[^<]{1,40}についてよくある質問</h2>')
PRICE = re.compile(r'<section[^>]*>\s*<h2[^>]*>黒田塾の料金プラン比較')


def mark(slug: str) -> tuple[str, str]:
    return f"<!-- d131:{slug} -->", f"<!-- /d131:{slug} -->"


def bump(raw: str) -> str:
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{TODAY}">', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified": "{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                 f'<meta content="{TODAY}" property="article:modified_time"/>', raw)
    raw = re.sub(r'(最終更新日?)：\d{4}-\d{2}-\d{2}', rf'\g<1>：{TODAY}', raw)
    return raw


def apply(slug: str, body: str, raw: str) -> str:
    a, b = mark(slug)
    block = f"{a}{body.strip()}{b}\n"
    if a in raw:
        cur = re.search(re.escape(a) + r".*?" + re.escape(b) + r"\n?", raw, re.S)
        if cur and cur.group(0) == block:
            return raw
        return bump(raw[:cur.start()] + block + raw[cur.end():])
    m = FAQ.search(raw) or FLOW.search(raw) or FAQ2.search(raw) or NEXT.search(raw) or FAQ3.search(raw) or PRICE.search(raw) or FAQ4.search(raw) or NIJI.search(raw) or FAQ5.search(raw) or FAQ6.search(raw) or FAQ7.search(raw)
    if not m:
        print(f"  （FAQの位置なし）{slug}")
        return raw
    pos = m.start()
    k = raw.rfind("<section", 0, pos)
    if k >= 0 and re.fullmatch(r'<section[^>]*>\s*', raw[k:pos]):
        pos = k  # 見出しだけの節の中に入れず、その節の手前に置く
    return bump(raw[:pos] + block + raw[pos:])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for slug, body in GUIDES.items():
        body = body + EXTRA.get(slug, "") + EXTRA2.get(slug, "")
        f = (ROOT / "public" / slug.strip("/") / "index.html") if slug.startswith("/") else (PUBLIC / slug / "index.html")
        if not f.exists():
            print(f"  （ページなし）{slug}")
            continue
        raw = f.read_text(encoding="utf-8")
        new = apply(slug, body, raw)
        if new != raw:
            changed += 1
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d131 guides_enrich: {'未適用' if a.check else '更新'} {changed}ページ（全{len(GUIDES)}本）")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
