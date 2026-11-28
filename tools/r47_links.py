#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r47（2026-11-29）第25弾: 新設した両立ガイドへ、文脈リンクを既存ページに足す。

    python3 tools/r47_links.py           # 適用
    python3 tools/r47_links.py --check   # 変更の有無だけ確認

やること:

* /specialty/kokkouritsu/・/specialty/kou1-kou2/・/specialty/kyotsu-test/・
  /specialty/nijishiken/・/study-guides/university-study-plan/ の節末に、
  /study-guides/sogogata-ippan-ryoritsu/ への文脈リンクを置く。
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

NEW_URL = "/study-guides/sogogata-ippan-ryoritsu/"
NEW_LABEL = "総合型・推薦と一般選抜の両立"


def link() -> str:
    return f'<a href="{NEW_URL}">{NEW_LABEL}</a>'


INSERTS = [
    ("specialty/kokkouritsu/index.html", "combine",
     "<p>総合型選抜・学校推薦型選抜にも出す場合は、" + link() +
     "に、専願か併願かの確認、国公立の入学手続のルール、月別の配分をまとめています。"
     "国公立の一般選抜は前期・後期で計2校まで出願でき、総合型に合格して入学手続を完了すると"
     "前期・後期の合格者となれない扱いです。</p>"),
    ("specialty/kou1-kou2/index.html", "early-start",
     "<p>高1・高2のうちに総合型・推薦と一般選抜の両方を視野に入れる場合は、" + link() +
     "で、志望校の選抜方法の書き出し方と、高3の月別の配分を先に確認しておくと、"
     "書類の締切で一般の勉強が止まりにくくなります。</p>"),
    ("specialty/kyotsu-test/index.html", "combine",
     "<p>総合型選抜で共通テストを課す方式を選ぶと、共通テストの対策がそのまま選考にも効きます。"
     "専願か併願か、入学手続の期日を含めた組み方は" + link() +
     "で整理しています。</p>"),
    ("specialty/nijishiken/index.html", "combine",
     "<p>総合型・推薦に合格したあとの一般選抜の扱いと、不合格だったときの切り替えは" + link() +
     "にまとめています。国公立大学では、総合型に合格して入学手続を完了すると、"
     "前期・後期日程の合格者となれません。</p>"),
    ("study-guides/university-study-plan/index.html", "r17-hierarchy",
     "<p>総合型・推薦と一般選抜の両方を出す場合は、" + link() +
     "の月別の配分を、この記事の年間・月間の計画に重ねてください。"
     "出願と合格発表の時期が方式で違うため、先に締切の早い順に並べるのが組みやすくなります。</p>"),
]

SITEMAP_ANCHOR = '<li><a href="/study-guides/shoronbun-kakikata/">'
SITEMAP_ITEM = ('<li><a href="/study-guides/sogogata-ippan-ryoritsu/">'
                '総合型・推薦と一般選抜の両立</a></li>')

HUB_ANCHOR = '<a href="/study-guides/shibou-riyusho/">'
HUB_CARD = (
    '<article class="r17-guide-card" data-r17-card data-category="strategy">'
    '<span class="r17-category">受験戦略</span>'
    '<h3><a href="/study-guides/sogogata-ippan-ryoritsu/">'
    "総合型・推薦と一般選抜の両立｜併願の確認と月別の配分</a></h3><p>"
    "総合型・学校推薦型と一般選抜の両立を、専願か併願かの確認、制度上の日程、"
    "国公立の入学手続のルール、月別の時間配分、共通の練習にできる記述と小論文の順で"
    "整理します。</p></article>"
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
    if NEW_URL + '">総合型' in raw:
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
