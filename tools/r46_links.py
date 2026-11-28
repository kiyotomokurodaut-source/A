#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r46（2026-11-29）第24弾: 新設した高校受験の塾選びガイドへ、文脈リンクを既存ページに足す。

    python3 tools/r46_links.py           # 適用
    python3 tools/r46_links.py --check   # 変更の有無だけ確認

やること:

* /study-guides/junior-high-online-tutoring/・/study-guides/choosing-a-juku/・
  /study-guides/shinnendo-juku-erabi/・/junior-high-exam/ の節末に、
  /study-guides/koukou-juken-online-juku/ への文脈リンクを置く。
* /study-guides/ の一覧カードを1枚加える。
* /site-map/ の学習ガイド一覧に1行加える。
* 本文を変えたページは last-modified・dateModified・画面上の更新日を TODAY にそろえる。

何度実行しても同じ結果になる（リンクが既にあれば何もしない）。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-11-29"

NEW_URL = "/study-guides/koukou-juken-online-juku/"
NEW_LABEL = "高校受験のオンライン塾の選び方"


def link() -> str:
    return f'<a href="{NEW_URL}">{NEW_LABEL}</a>'


INSERTS = [
    ("study-guides/junior-high-online-tutoring/index.html", "sec-5",
     "<p>高校受験（中3）でオンライン塾を比べる場合は" + link() +
     "に、志望校・苦手科目・体験授業・教材・復習・料金の確認項目を整理しています。"
     "お子さまが中学生のときの塾選びは、中学受験の併用とは確認する順番が変わります。</p>"),
    ("study-guides/choosing-a-juku/index.html", "individual-juku",
     "<p>高校受験でオンライン塾を比べる場合の確認項目は" + link() +
     "にまとめています。苦手な1科目だけ頼むときの設計と、料金・契約の見方から整理しています。</p>"),
    ("study-guides/shinnendo-juku-erabi/index.html", "sec-5",
     "<p>高校受験で塾を選ぶときの確認項目は" + link() +
     "で、体験授業で聞く3つの質問と、苦手科目だけ頼むときの分け方を整理しています。</p>"),
    ("junior-high-exam/index.html", "juku-follow",
     "<p>お子さまが高校受験（中3）に進む場合の塾選びは" + link() +
     "に、学校別の対策・答案の見方・授業のない日の復習の確認順をまとめています。</p>"),
]

SITEMAP_ANCHOR = '<li><a href="/study-guides/choosing-a-juku/">'
SITEMAP_ITEM = ('<li><a href="/study-guides/koukou-juken-online-juku/">'
                '高校受験のオンライン塾の選び方</a></li>')

HUB_ANCHOR = '<a href="/study-guides/junior-high-online-tutoring/">'
HUB_CARD = (
    '<article class="r17-guide-card" data-r17-card data-category="choice">'
    '<span class="r17-category">塾・指導の選び方</span>'
    '<h3><a href="/study-guides/koukou-juken-online-juku/">'
    "高校受験のオンライン塾の選び方｜苦手科目だけ頼む確認項目</a></h3><p>"
    "高校受験のオンライン塾を、志望校・苦手科目・体験授業・教材・復習・料金の順に確認する項目で"
    "整理します。苦手な1科目だけ頼むときの設計と、3行で相談する書き方もまとめました。</p></article>"
)


def bump_dates(raw: str) -> str:
    old = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not old:
        return raw
    prev = old.group(1)
    raw = raw.replace(old.group(0), f'<meta content="{TODAY}" name="last-modified"/>')
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev != TODAY:
        y, m, d = (int(x) for x in TODAY.split("-"))
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">{y}年{m}月{d}日</time>', raw)
    return raw


def append_to_section(raw: str, section_id: str, para: str) -> str:
    pat = re.compile(r'(<section id="%s">)(.*?)(</section>)' % re.escape(section_id), re.S)
    m = pat.search(raw)
    if not m:
        raise SystemExit(f"section not found: {section_id}")
    return raw[:m.end(2)] + para + raw[m.end(2):]


def add_hub_card(raw: str) -> str:
    if NEW_URL + '">高校受験' in raw:
        return raw
    i = raw.find(HUB_ANCHOR)
    if i < 0:
        raise SystemExit("hub anchor not found")
    end = raw.find("</article>", i)
    if end < 0:
        raise SystemExit("hub card end not found")
    end += len("</article>")
    return raw[:end] + HUB_CARD + raw[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed = 0
    for rel, sid, para in INSERTS:
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        if NEW_URL in raw:
            print(f"skip: {rel} (already links)")
            continue
        new = bump_dates(append_to_section(raw, sid, para))
        if args.check:
            print(f"would update: {rel}")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {rel}")
        changed += 1

    hub = PUBLIC / "study-guides" / "index.html"
    raw = hub.read_text(encoding="utf-8")
    new = bump_dates(add_hub_card(raw))
    if new != raw:
        if args.check:
            print("would update: study-guides/index.html (card)")
        else:
            hub.write_text(new, encoding="utf-8")
            print("update: study-guides/index.html (card)")
        changed += 1
    else:
        print("skip: study-guides/index.html (card)")

    sm = PUBLIC / "site-map" / "index.html"
    raw = sm.read_text(encoding="utf-8")
    if SITEMAP_ITEM not in raw:
        if SITEMAP_ANCHOR not in raw:
            raise SystemExit("site-map anchor not found")
        i = raw.find(SITEMAP_ANCHOR)
        end = raw.find("</li>", i) + len("</li>")
        new = bump_dates(raw[:end] + SITEMAP_ITEM + raw[end:])
        if args.check:
            print("would update: site-map/index.html")
        else:
            sm.write_text(new, encoding="utf-8")
            print("update: site-map/index.html")
        changed += 1
    else:
        print("skip: site-map/index.html")

    print(f"changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
