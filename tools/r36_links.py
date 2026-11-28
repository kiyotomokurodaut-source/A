#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r36（2026-11-29）第14弾: 新しい2ページへの導線を既存ページに入れる。

    python3 tools/r36_links.py           # 適用
    python3 tools/r36_links.py --check   # 変更が必要かを表示（書き込みなし）

* /specialty/kyodai/ への導線: /specialty/（カード＋ItemList）、/specialty/kyoto/、
  /site-map/、/specialty/osaka/・/specialty/kobe/（関連リンク）、/pricing/
* /study-guides/online-tutoring-fees/ への導線: /study-guides/（カード）、/pricing/、
  /study-guides/private-tutoring-fees/、/juku/
何度実行しても同じ結果になる（既にあるものは足さない）。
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

KYODAI = "/specialty/kyodai/"
FEE = "/study-guides/online-tutoring-fees/"

KYODAI_CARD = ('<article class="r9-card"><h3><a href="/specialty/kyodai/">京都大学専門対策</a></h3>'
               '<p>前期日程のみの配点を学部ごとに確認し、記述・論述の答案から科目配分を設計する京都大学対策です。</p></article>')

FEE_CARD = ('<article class="r17-guide-card" data-r17-card data-category="choice">'
            '<span class="r17-category">塾・指導の選び方</span>'
            '<h3><a href="/study-guides/online-tutoring-fees/">オンライン個別指導の料金｜月額の仕組みと追加費用の見抜き方</a></h3>'
            '<p>オンライン個別指導の月額は、1回の長さ・回数・含まれる支援で中身が変わります。'
            '月額の内訳、追加費用の見抜き方、90分1回あたりへの換算と黒田塾5プランの照合を整理します。</p></article>')


def read(path: str) -> str:
    return (PUBLIC / path.lstrip("/") / "index.html").read_text(encoding="utf-8")


def write(path: str, text: str, check: bool) -> bool:
    p = PUBLIC / path.lstrip("/") / "index.html"
    old = p.read_text(encoding="utf-8")
    if old == text:
        print(f"unchanged: {path}")
        return False
    if not check:
        p.write_text(text, encoding="utf-8")
        print(f"updated: {path}")
    else:
        print(f"would update: {path}")
    return True


def touch_dates(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw, count=1)
    raw = re.sub(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r"公開版 \d{4}-\d{2}-\d{2}", f"公開版 {TODAY}", raw, count=1)
    return raw


def add_kyodai_card(raw: str) -> str:
    if f'href="{KYODAI}"' in raw:
        return raw
    anchor = '<article class="r9-card"><h3><a href="/specialty/osaka/">大阪大学専門対策</a></h3>'
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit("specialty card anchor not found")
    return raw[:i] + KYODAI_CARD + raw[i:]


def add_kyodai_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty ItemList script not found")
    data = json.loads(m.group(1))
    for node in data.get("@graph", []):
        if node.get("@type") == "ItemList" and node.get("@id", "").endswith("#itemlist"):
            items = node["itemListElement"]
            if any(it.get("url") == SITE + KYODAI for it in items):
                return raw
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "url": SITE + KYODAI, "name": "京都大学の専門対策"})
            for i, it in enumerate(items, 1):
                it["position"] = i
            node["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_kyoto_university_link(raw: str) -> str:
    if f'href="{KYODAI}"' in raw:
        return raw
    anchor = '<a href="/specialty/todai-bunkei/">東大（文科）の専門対策</a>'
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit("kyoto uni-links anchor not found")
    return raw[:i] + '<a href="/specialty/kyodai/">京都大学の専門対策</a>' + raw[i:]


def add_sitemap(raw: str) -> str:
    if f'href="{KYODAI}"' in raw:
        return raw
    anchor = '<li><a href="/specialty/osaka/">大阪大学専門対策</a></li>'
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit("sitemap anchor not found")
    raw = raw[:i] + '<li><a href="/specialty/kyodai/">京都大学専門対策</a></li>' + raw[i:]
    # 学習ガイドの一覧にも1本足す
    guide_anchor = '<li><a href="/study-guides/online-tutoring-vs-agency/">オンライン家庭教師の個人契約と会社経由の違い</a></li>'
    j = raw.find(guide_anchor)
    if j != -1 and f'href="{FEE}"' not in raw:
        raw = raw[:j] + ('<li><a href="/study-guides/online-tutoring-fees/">オンライン個別指導の料金の見方</a></li>'
                         + raw[j:])
    return raw


def add_specialty_related(raw: str) -> str:
    """大阪大学・神戸大学の関連リンクに京都大学を足す。"""
    if f'href="{KYODAI}"' in raw:
        return raw
    for anchor in ('<a href="/specialty/kansai/">関西大学専門対策</a>',
                   '<a href="/specialty/doshisha/">同志社大学専門対策</a>'):
        i = raw.find(anchor)
        if i != -1:
            return raw[:i] + '<a href="/specialty/kyodai/">京都大学専門対策</a>' + raw[i:]
    raise SystemExit("specialty related anchor not found")


def add_pricing_fee(raw: str) -> str:
    if f'href="{FEE}"' in raw:
        return raw
    anchor = '<p><a href="/study-guides/">料金の考え方は「塾の選び方」</a></p>'
    # 料金ページには「あわせて読む学習ガイド」のカードがある。最初の案内文の直後に段落を足す。
    marker = '料金に含まれるもの・別に確認するもの'
    i = raw.find(marker)
    if i == -1:
        raise SystemExit("pricing anchor not found")
    para = ('<p>月額の内訳と追加費用の見抜き方は「<a href="/study-guides/online-tutoring-fees/">'
            'オンライン個別指導の料金の見方</a>」で、項目ごとに確認できます。</p>')
    j = raw.find("</p>", i)
    return raw[:j + 4] + para + raw[j + 4:]


def add_fees_guide_hub(raw: str) -> str:
    if f'href="{FEE}"' in raw:
        return raw
    anchor = '<section id="related-specialty">'
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit("fees guide anchor not found")
    para = ('<section><h2>月額の内訳を、項目ごとに確かめる</h2><p>この記事の料金の見方は、'
            '<a href="/study-guides/online-tutoring-fees/">オンライン個別指導の料金の見方</a>'
            'で、入会金・諸経費・教材費・季節講習・オプションの5項目に分けて整理しています。</p></section>\n')
    return raw[:i] + para + raw[i:]


def add_juku_fee(raw: str) -> str:
    if f'href="{FEE}"' in raw:
        return raw
    anchor = '<h2>料金は「面談だけ」「授業だけ」「両方」から選べます'
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit("juku pricing section not found")
    j = raw.find("</section>", i)
    para = ('<p>月額に何が含まれるか、追加費用をどこで見抜くかは「'
            '<a href="/study-guides/online-tutoring-fees/">オンライン個別指導の料金の見方</a>」'
            'で項目ごとに確認できます。</p>')
    return raw[:j] + para + raw[j:]


def add_guide_card(raw: str) -> str:
    if f'href="{FEE}"' in raw:
        return raw
    anchor = '<article class="r17-guide-card" data-r17-card data-category="math"><span class="r17-category">数学</span>'
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit("study-guides card anchor not found")
    return raw[:i] + FEE_CARD + raw[i:]


JOBS = [
    ("/specialty/", [add_kyodai_card, add_kyodai_itemlist]),
    ("/specialty/kyoto/", [add_kyoto_university_link]),
    ("/site-map/", [add_sitemap]),
    ("/pricing/", [add_pricing_fee]),
    ("/study-guides/", [add_guide_card]),
    ("/study-guides/private-tutoring-fees/", [add_fees_guide_hub]),
    ("/juku/", [add_juku_fee]),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    for path, fns in JOBS:
        raw = read(path)
        original = raw
        for fn in fns:
            raw = fn(raw)
        if raw != original:
            raw = touch_dates(raw)
        write(path, raw, args.check)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
