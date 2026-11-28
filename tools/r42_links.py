#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r42（2026-11-29）第20弾: 新設した英語記述の添削ページへ、文脈リンクを既存ページに足す。

    python3 tools/r42_links.py           # 適用
    python3 tools/r42_links.py --check   # 変更の有無だけ確認

やること:

* /specialty/eigo/・/study-guides/todai-english-writing/・
  /study-guides/kijutsu-kakenai/・/specialty/nijishiken/・
  /specialty/kokkouritsu/ の各節末に、新設ページへの文脈リンクを置く。
* /study-guides/ の一覧カード（英語カテゴリ）を1枚加える。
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

NEW = ("/study-guides/eigo-kijutsu-tensaku/", "英語記述の添削（自由英作文・和文英訳・和訳・要約）")


def link(item: tuple[str, str] = NEW) -> str:
    url, label = item
    return f'<a href="{url}">{label}</a>'


# (ページ, 節id, 足す段落)
INSERTS = [
    ("specialty/eigo/index.html", "method",
     "<p>英作文・和文英訳・英文和訳・要約の答案を、設問タイプ別にどこから直すかは" + link() +
     "に、減点ポイントと答案の出し方までまとめています。単発添削は1答案3,000円（税込）です。</p>"),
    ("study-guides/todai-english-writing/index.html", "todai-english-writing-check",
     "<p>自分で見直しても残る誤りは、答案を添削に出すと見つかります。自由英作文・和文英訳・"
     "英文和訳・要約の直し方は" + link() + "に、設問タイプ別の観点と音読・書き直しの順番まで"
     "整理しています。</p>"),
    ("study-guides/kijutsu-kakenai/index.html", "kijutsu-grading",
     "<p>英語の記述（自由英作文・和文英訳・和訳・要約）は" + link() +
     "で、設問タイプ別の減点ポイントと答案の出し方から整理しています。</p>"),
    ("specialty/nijishiken/index.html", "kijutsu-shitai",
     "<p>英語の自由英作文・和文英訳・英文和訳・要約の答案は" + link() +
     "に、設問タイプ別の観点と書き直しの単位まで整理しています。</p>"),
    ("specialty/kokkouritsu/index.html", "kijutsu-shitai",
     "<p>国公立二次の英語（自由英作文・和文英訳・英文和訳・要約）は" + link() +
     "で、設問の型ごとに直す場所を整理しています。</p>"),
]

SITEMAP_ITEMS = ('<li><a href="/study-guides/eigo-kijutsu-tensaku/">'
                 '英語記述の添削（自由英作文・和文英訳・和訳・要約）</a></li>')

# /study-guides/ の一覧カード（英作文のカードの直後に置く）
HUB_ANCHOR = '/study-guides/todai-english-writing/'
HUB_CARDS = (
    '<article class="r17-guide-card" data-r17-card data-category="english">'
    '<span class="r17-category">英語</span><h3><a href="/study-guides/eigo-kijutsu-tensaku/">'
    "英語記述の添削｜自由英作文・和文英訳・和訳・要約の直し方｜黒田塾</a></h3><p>"
    "自由英作文・和文英訳・英文和訳・要約で点が動かない原因を、設問タイプ別の減点ポイントと"
    "添削の観点で整理します。自作例のビフォーアフター、単発添削1答案3,000円の出し方、"
    "返却後の音読と書き直しのサイクルまでまとめました。</p></article>"
)


def add_hub_cards(raw: str) -> str:
    """学習ガイド一覧の、英作文のカードの直後に1枚を加える（既にあれば何もしない）。"""
    if '/study-guides/eigo-kijutsu-tensaku/">英語' in raw:
        return raw
    m = re.search(
        r'<article class="r17-guide-card"[^>]*><span class="r17-category">[^<]*</span>'
        r'<h3><a href="%s">.*?</article>' % re.escape(HUB_ANCHOR), raw, re.S)
    if not m:
        return raw
    return raw[:m.end()] + HUB_CARDS + raw[m.end():]


def bump_dates(raw: str) -> str:
    old = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not old or old.group(1) == TODAY:
        return raw
    prev = old.group(1)
    raw = raw.replace(old.group(0), f'<meta content="{TODAY}" name="last-modified"/>')
    raw = raw.replace(f'"dateModified":"{prev}"', f'"dateModified":"{TODAY}"')
    y, m, d = TODAY.split("-")
    raw = raw.replace(f'更新日：<time datetime="{prev}">{int(y)}年{int(m)}月{int(d)}日</time>',
                      f'更新日：<time datetime="{TODAY}">{int(y)}年{int(m)}月{int(d)}日</time>')
    return raw


def append_to_section(raw: str, section_id: str, para: str) -> str:
    pat = re.compile(r'(<section id="%s">)(.*?)(</section>)' % re.escape(section_id), re.S)
    m = pat.search(raw)
    if not m:
        return raw
    body = m.group(2)
    if para in body:
        return raw
    return raw[:m.start()] + m.group(1) + body + para + m.group(3) + raw[m.end():]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0

    for rel, sid, para in INSERTS:
        path = PUBLIC / rel
        raw = path.read_text(encoding="utf-8")
        new = append_to_section(raw, sid, para)
        new = bump_dates(new)
        if new != raw:
            changed += 1
            print(("要修正" if args.check else "修正") + f": {rel} (#{sid})")
            if not args.check:
                path.write_text(new, encoding="utf-8")

    # /study-guides/ の一覧カード
    hub = PUBLIC / "study-guides/index.html"
    raw = hub.read_text(encoding="utf-8")
    new = add_hub_cards(raw)
    if new != raw:
        if not args.check:
            hub.write_text(new, encoding="utf-8")
        changed += 1
        print(("要修正" if args.check else "修正") + ": study-guides/index.html（一覧カード1枚）")

    # /site-map/ の学習ガイド一覧
    sm = PUBLIC / "site-map/index.html"
    raw = sm.read_text(encoding="utf-8")
    anchor = "<h2>無料の学習ガイド</h2><ul>"
    if SITEMAP_ITEMS not in raw and anchor in raw:
        raw = raw.replace(anchor, anchor + SITEMAP_ITEMS, 1)
        if not args.check:
            sm.write_text(raw, encoding="utf-8")
        changed += 1
        print(("要修正" if args.check else "修正") + ": site-map/index.html")

    print(f"--- {changed}ページ ---")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
