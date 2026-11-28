#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r43（2026-11-29）第21弾: 新設した地歴論述の添削ページへ、文脈リンクを既存ページに足す。

    python3 tools/r43_links.py           # 適用
    python3 tools/r43_links.py --check   # 変更の有無だけ確認

やること:

* /specialty/nijishiken/・/specialty/kokkouritsu/・/specialty/shakai/・
  /study-guides/nihonshi-nagare/・/study-guides/sekaishi-yoko/ の各節末に、
  新設ページへの文脈リンクを置く。
* /study-coaching/ と /pricing/ に、60分12,000円のスポット相談から新設ページへ
  つながる文脈リンクを置く（いきなり月額契約する前の整理の導線）。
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

NEW = ("/study-guides/chireki-ronjutsu-tensaku/", "地歴論述（日本史・世界史）の添削")


def link(item: tuple[str, str] = NEW) -> str:
    url, label = item
    return f'<a href="{url}">{label}</a>'


# (ページ, 節id, 足す段落)
INSERTS = [
    ("specialty/nijishiken/index.html", "kijutsu-shitai",
     "<p>国公立二次の地歴（日本史・世界史）の論述は" + link() +
     "に、字数帯別の設計と添削で見る5観点をまとめています。単発添削は1答案3,000円（税込）、"
     "相談だけならスポット相談（60分12,000円・税込）を使えます。</p>"),
    ("specialty/kokkouritsu/index.html", "kijutsu-shitai",
     "<p>国公立二次の地歴論述（日本史・世界史）は" + link() +
     "で、読む・選ぶ・配るの3段階と、字数帯ごとの要素の絞り方から整理しています。</p>"),
    ("specialty/shakai/index.html", "method",
     "<p>日本史・世界史の論述答案を、字数帯と観点から直す手順は" + link() +
     "にまとめています。答案1通だけなら単発添削（1答案3,000円・税込）、配分と順番だけを"
     "決めたい場合はスポット相談（60分12,000円・税込）を使えます。</p>"),
    ("study-guides/nihonshi-nagare/index.html", "nihonshi-ronjutsu",
     "<p>論述答案の直し方は" + link() +
     "に、字数帯別の設計表、添削の5観点、日本史・世界史の自作例のビフォーアフターまで"
     "まとめています。</p>"),
    ("study-guides/sekaishi-yoko/index.html", "sec-5",
     "<p>世界史の論述答案を、地域・時期の枠と「影響」の書き方から直す手順は" + link() +
     "に整理しています。</p>"),
    ("study-coaching/index.html", "fit",
     "<p>月額の契約を決める前に、模試の結果・志望校・併願の組み直しだけを整理したい場合は、"
     "60分12,000円（税込）のスポット相談を使えます。答案の直し方から確かめたい場合は" +
     link() + "をご覧ください。</p>"),
    ("pricing/index.html", "oneoff",
     "<p>スポット相談で何を決められるかは" + link() +
     "の「単発添削とスポット相談（60分12,000円）の使い分け」で、答案の中身を見るのか、"
     "配分と順番を決めるのかの違いから整理しています。</p>"),
]

SITEMAP_ITEMS = ('<li><a href="/study-guides/chireki-ronjutsu-tensaku/">'
                 '地歴論述の添削（日本史・世界史）</a></li>')

# /study-guides/ の一覧カード（日本史の流れのカードの直後に置く）
HUB_ANCHOR = '/study-guides/nihonshi-nagare/'
HUB_CARDS = (
    '<article class="r17-guide-card" data-r17-card data-category="planning">'
    '<span class="r17-category">計画・復習</span>'
    '<h3><a href="/study-guides/chireki-ronjutsu-tensaku/">'
    "地歴論述の添削｜日本史・世界史の点が止まる理由｜黒田塾</a></h3><p>"
    "日本史・世界史の論述で点が止まる理由を、字数帯別の設計と添削の5観点から整理します。"
    "自作例のビフォーアフター、単発添削1答案3,000円の出し方、スポット相談との使い分け、"
    "返却後の知識の穴埋めまでまとめました。</p></article>"
)


def add_hub_cards(raw: str) -> str:
    """学習ガイド一覧の、日本史の流れのカードの直後に1枚を加える（既にあれば何もしない）。"""
    if '/study-guides/chireki-ronjutsu-tensaku/">地歴' in raw:
        return raw
    m = re.search(
        r'<article class="r17-guide-card"[^>]*><span class="r17-category">[^<]*</span>'
        r'<h3><a href="%s">.*?</article>' % re.escape(HUB_ANCHOR), raw, re.S)
    if not m:
        return raw
    return raw[:m.end()] + HUB_CARDS + raw[m.end():]


def bump_dates(raw: str) -> str:
    """last-modified・dateModified・画面上の更新日を TODAY にそろえる。

    ページによって JSON-LD の空白の有無が違うので、両方の書き方を置き換える。
    datePublished は変えない（公開日を今日に書き換えない）。
    """
    old = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not old:
        return raw
    prev = old.group(1)
    raw = raw.replace(old.group(0), f'<meta content="{TODAY}" name="last-modified"/>')
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev != TODAY:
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
