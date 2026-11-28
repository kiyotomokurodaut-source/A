#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r48（2026-11-29）第26弾: 新設した東北大学・九州大学のページへ、内部リンクを足す。

    python3 tools/r48_links.py           # 適用
    python3 tools/r48_links.py --check   # 変更の有無だけ確認

やること:

* /specialty/ の「大学別単独の専門対策ページ」にカードを2枚加え、ItemList にも2件足す。
* /specialty/kokkouritsu/・/specialty/nijishiken/ の節末に、東北大学・九州大学への文脈リンクを置く。
* /site-map/ の大学別一覧に2行加える。
* 本文を変えたページは last-modified・dateModified・画面上の更新日を TODAY にそろえる。

何度実行しても同じ結果になる（リンクが既にあれば何もしない）。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-11-29"

TOHOKU = "/specialty/tohoku/"
KYUSHU = "/specialty/kyushu/"

TOHOKU_CARD = (
    '<article class="r9-card"><h3><a href="/specialty/tohoku/">東北大学専門対策</a></h3>'
    "<p>2027年度の募集人員1,494人と学部別の配点を確認し、国語150分・数学100分・英語100分の"
    "2次から科目配分を設計する東北大学対策です。</p></article>"
)
KYUSHU_CARD = (
    '<article class="r9-card"><h3><a href="/specialty/kyushu/">九州大学専門対策</a></h3>'
    "<p>2027年度の配点と後期の小論文（180分300点）を学部ごとに確認し、"
    "前期と後期の答案から科目配分を設計する九州大学対策です。</p></article>"
)

HUB_ANCHOR = '<article class="r9-card"><h3><a href="/specialty/icu/">'

KOKKOURITSU_PARA = (
    "<p>旧帝大の二次は、学部ごとに科目の重みが変わります。東北大学は文学部が共通テスト700点・"
    '個別1,300点で国語150分、<a href="/specialty/tohoku/">東北大学専門対策</a>に'
    "募集人員・配点・試験時間をまとめています。九州大学は文学部が共通テスト275点・個別500点で、"
    '後期は小論文180分300点です。<a href="/specialty/kyushu/">九州大学専門対策</a>'
    "で、前期と後期の科目を分けて整理しています。</p>"
)

NIJISHIKEN_PARA = (
    "<p>二次で問われる記述の量は、大学と学部で違います。東北大学の文学部は国語150分・500点で"
    "5科目を1科目として出題し、九州大学は文学部の国語120分に加えて、後期に180分300点の"
    "小論文を課します。募集人員・配点・試験時間は"
    '<a href="/specialty/tohoku/">東北大学専門対策</a>と'
    '<a href="/specialty/kyushu/">九州大学専門対策</a>にまとめました。</p>'
)

SITEMAP_ANCHOR = '<li><a href="/specialty/nagoya/">名古屋大学専門対策</a></li>'
SITEMAP_ITEMS = ('<li><a href="/specialty/tohoku/">東北大学専門対策</a></li>'
                 '<li><a href="/specialty/kyushu/">九州大学専門対策</a></li>')


def bump_dates(raw: str) -> str:
    old = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not old:
        return raw
    prev = old.group(1)
    raw = raw.replace(old.group(0), f'<meta content="{TODAY}" name="last-modified"/>', 1)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev != TODAY:
        y, m, d = (int(x) for x in TODAY.split("-"))
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">{y}年{m}月{d}日</time>', raw)
    return raw


def add_hub_cards(raw: str) -> str:
    if f'href="{TOHOKU}"' in raw or f'href="{KYUSHU}"' in raw:
        return raw
    i = raw.find(HUB_ANCHOR)
    if i < 0:
        raise SystemExit("hub card anchor not found")
    return raw[:i] + TOHOKU_CARD + KYUSHU_CARD + raw[i:]


def add_hub_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for node in data.get("@graph", []):
        if node.get("@type") == "ItemList" and node.get("@id", "").endswith("#itemlist"):
            items = node["itemListElement"]
            have = {it.get("url") for it in items}
            added = False
            for url, name in ((SITE + TOHOKU, "東北大学の専門対策"),
                              (SITE + KYUSHU, "九州大学の専門対策")):
                if url not in have:
                    items.append({"@type": "ListItem", "position": len(items) + 1,
                                  "url": url, "name": name})
                    added = True
            if not added:
                return raw
            for i, it in enumerate(items, 1):
                it["position"] = i
            node["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def append_to_section(raw: str, section_id: str, para: str) -> str:
    pat = re.compile(r'(<section id="%s">)(.*?)(</section>)' % re.escape(section_id), re.S)
    m = pat.search(raw)
    if not m:
        raise SystemExit(f"section not found: {section_id}")
    return raw[:m.end(2)] + para + raw[m.end(2):]


def add_sitemap(raw: str) -> str:
    if f'href="{TOHOKU}"' in raw:
        return raw
    if SITEMAP_ANCHOR not in raw:
        raise SystemExit("site-map anchor not found")
    return raw.replace(SITEMAP_ANCHOR, SITEMAP_ANCHOR + SITEMAP_ITEMS, 1)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    jobs = [
        ("specialty/index.html", [add_hub_cards, add_hub_itemlist]),
        ("specialty/kokkouritsu/index.html", [("method", KOKKOURITSU_PARA)]),
        ("specialty/nijishiken/index.html", [("combine", NIJISHIKEN_PARA)]),
        ("site-map/index.html", [add_sitemap]),
    ]
    changed = 0
    for rel, ops in jobs:
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        new = raw
        for op in ops:
            if callable(op):
                new = op(new)
            else:
                sid, para = op
                if f'href="{TOHOKU}"' in new:
                    print(f"skip: {rel} (already links)")
                    continue
                new = append_to_section(new, sid, para)
        if new == raw:
            print(f"unchanged: {rel}")
            continue
        new = bump_dates(new)
        if args.check:
            print(f"would update: {rel}")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {rel}")
        changed += 1

    print(f"changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
