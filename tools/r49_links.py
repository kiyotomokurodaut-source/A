#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r49（2026-11-29）第27弾: 新設した北海道大学のページへ、内部リンクを足す。

    python3 tools/r49_links.py           # 適用
    python3 tools/r49_links.py --check   # 変更の有無だけ確認

やること:

* /specialty/ の「大学別単独の専門対策ページ」にカードを1枚加え、ItemList にも1件足す。
* /specialty/kokkouritsu/・/specialty/nijishiken/ の節末に、北海道大学への文脈リンクを置く。
* /site-map/ の大学別一覧に1行加える。
* 第26弾が `/specialty/hokkaido/`（北海道の都道府県ページ）に張っていた
  「北海道大学専門対策」というアンカーの行き先を `/specialty/hokudai/` に直す。
* /specialty/hokkaido/（北海道）から、北海道大学の募集人員・配点への導線を1本置く。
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

HOKUDAI = "/specialty/hokudai/"
HOKKAIDO = "/specialty/hokkaido/"

HOKUDAI_CARD = (
    '<article class="r9-card"><h3><a href="/specialty/hokudai/">北海道大学専門対策</a></h3>'
    "<p>2027年度の募集人員2,528人と、総合入試（文系95・理系1,034）・学部別入試の配点を確認し、"
    "文系4学部の3教科と後期の小論文から科目配分を設計する北海道大学対策です。</p></article>"
)

HUB_ANCHOR = '<article class="r9-card"><h3><a href="/specialty/icu/">'

KOKKOURITSU_PARA = (
    "<p>北海道大学は、総合入試と学部別入試で募集の単位が分かれます。前期日程は"
    '<a href="/specialty/hokudai/">北海道大学専門対策</a>'
    "に、総合入試（文系95人・理系1,034人）と学部別入試811人の募集人員、共通テスト315点・"
    "個別450点の配点、文系4学部の2次科目と試験時間、後期の小論文（180分・160〜340点）を"
    "まとめています。</p>"
)

NIJISHIKEN_PARA = (
    "<p>北海道大学の文系4学部は、2次が国語120分・地理歴史または数学90分・外国語90分の3教科で、"
    "文学部と総合入試（文系）は地理歴史か数学を選び、教育・法・経済は数学が必須です。"
    "後期は小論文だけで、文学部200点・教育300点・法340点・経済160点と配点の比率が変わります。"
    '募集人員・配点・試験時間は<a href="/specialty/hokudai/">北海道大学専門対策</a>にまとめました。</p>'
)

HOKKAIDO_PARA = (
    '<p>北海道大学そのものの募集人員・配点・2次科目は、'
    '<a href="/specialty/hokudai/">北海道大学専門対策</a>'
    "に2027年度の入学者選抜要項から整理しました。道内の他大学との併願は、このページの表を使ってください。</p>"
)

SITEMAP_ANCHOR = '<li><a href="/specialty/kyushu/">九州大学専門対策</a></li>'
SITEMAP_ITEM = '<li><a href="/specialty/hokudai/">北海道大学専門対策</a></li>'

WRONG_LINK = f'<a href="{HOKKAIDO}">北海道大学専門対策</a>'
RIGHT_LINK = f'<a href="{HOKUDAI}">北海道大学専門対策</a>'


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


def add_hub_card(raw: str) -> str:
    if f'href="{HOKUDAI}"' in raw:
        return raw
    i = raw.find(HUB_ANCHOR)
    if i < 0:
        raise SystemExit("hub card anchor not found")
    return raw[:i] + HOKUDAI_CARD + raw[i:]


def add_hub_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for node in data.get("@graph", []):
        if node.get("@type") == "ItemList" and node.get("@id", "").endswith("#itemlist"):
            items = node["itemListElement"]
            have = {it.get("url") for it in items}
            url = SITE + HOKUDAI
            if url in have:
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": url, "name": "北海道大学の専門対策"})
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
    if f'href="{HOKUDAI}"' in raw:
        return raw
    if SITEMAP_ANCHOR not in raw:
        raise SystemExit("site-map anchor not found")
    return raw.replace(SITEMAP_ANCHOR, SITEMAP_ANCHOR + SITEMAP_ITEM, 1)


def fix_wrong_links() -> int:
    """第26弾が北海道（都道府県）ページ宛てに張った「北海道大学専門対策」を直す。"""
    fixed = 0
    for p in sorted(PUBLIC.glob("specialty/*/index.html")):
        if p.parent.name == "hokudai":
            continue
        raw = p.read_text(encoding="utf-8")
        if WRONG_LINK not in raw:
            continue
        new = bump_dates(raw.replace(WRONG_LINK, RIGHT_LINK))
        p.write_text(new, encoding="utf-8")
        print(f"fixed anchor: {p.relative_to(PUBLIC)}")
        fixed += 1
    return fixed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    jobs = [
        ("specialty/index.html", [add_hub_card, add_hub_itemlist]),
        ("specialty/kokkouritsu/index.html", [("method", KOKKOURITSU_PARA)]),
        ("specialty/nijishiken/index.html", [("combine", NIJISHIKEN_PARA)]),
        ("site-map/index.html", [add_sitemap]),
        ("specialty/hokkaido/index.html", [("universities", HOKKAIDO_PARA)]),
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
                if f'href="{HOKUDAI}"' in new:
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

    if args.check:
        n = sum(1 for p in PUBLIC.glob("specialty/*/index.html") if WRONG_LINK in p.read_text(encoding="utf-8"))
        print(f"would fix anchors: {n}")
    else:
        changed += fix_wrong_links()

    print(f"changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
