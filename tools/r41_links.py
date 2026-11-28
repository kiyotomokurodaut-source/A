#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r41（2026-11-29）第19弾: 新設2ページへの文脈リンクを、既存ページに足す。

    python3 tools/r41_links.py           # 適用
    python3 tools/r41_links.py --check   # 変更の有無だけ確認

やること:

* /specialty/kokugo/・/specialty/sugaku/・/specialty/nijishiken/・
  /specialty/kokkouritsu/・/study-guides/kijutsu-kakenai/・
  /study-guides/todai-bunkei-math-strategy/ の各節末に、新設2ページへの文脈リンクを置く。
* /site-map/ の学習ガイド一覧に2ページを加える。
* 本文を変えたページは last-modified・dateModified・画面上の更新日を TODAY にそろえる。
* /specialty/nijishiken/ に残っていた「。もあわせてご覧ください。」の欠け文を直す。

何度実行しても同じ結果になる（リンクが既にあれば何もしない）。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-11-29"

KOKUGO = ("/study-guides/kokugo-kijutsu-tensaku/", "国語の記述答案の添削（現代文・古文・漢文）")
MATH = ("/study-guides/math-kijutsu-tensaku/", "数学の記述答案の書き方と添削")


def link(item: tuple[str, str]) -> str:
    url, label = item
    return f'<a href="{url}">{label}</a>'


# (ページ, 節id, 足す段落)
INSERTS = [
    ("specialty/kokugo/index.html", "method",
     "<p>記述答案の作り方を、設問の条件分解から書き直しの順番まで整理したガイドもあります。"
     "国語の記述で点が動かないときは" + link(KOKUGO) + "をご覧ください。</p>"),
    ("specialty/sugaku/index.html", "method",
     "<p>答案の書き方と、減点されやすい箇所の直し方は" + link(MATH) +
     "で、5段階の基準と自作例を交えて整理しています。</p>"),
    ("specialty/nijishiken/index.html", "kijutsu-shitai",
     "<p>科目ごとの答案の作り方は、国語が" + link(KOKUGO) + "、数学が" + link(MATH) +
     "にまとまっています。設問の条件分解と5段階の基準まで、科目ごとに踏み込んでいます。</p>"),
    ("specialty/kokkouritsu/index.html", "kijutsu-shitai",
     "<p>国公立二次の国語と数学の答案は、それぞれ" + link(KOKUGO) + "と" + link(MATH) +
     "で、設問の条件分解と5段階の基準から整理しています。</p>"),
    ("study-guides/kijutsu-kakenai/index.html", "kijutsu-grading",
     "<p>科目ごとの詳しい見方は、国語が" + link(KOKUGO) + "、数学が" + link(MATH) +
     "にまとまっています。</p>"),
    ("study-guides/todai-bunkei-math-strategy/index.html", "math-kijutsu-grading",
     "<p>答案の書き方そのものは" + link(MATH) +
     "で、減点の型と、型ごとに直す1行を整理しています。</p>"),
    ("study-guides/todai-english-writing/index.html", "r17-writing-check",
     "<p>書き上げた英作文は、問題文と答案を1組にして添削に出すと、要素の過不足と語数の配分を"
     "確認できます。答案の出し方は" + link(KOKUGO) + "の「答案の出し方」の節が参考になります。"
     "単発添削は1答案3,000円（税込）で、志望校と答案が決まっていれば1通から試せます。</p>"),
]

# /specialty/nijishiken/ の欠け文（第18弾でリンクを差し替えた際に残った断片）
BROKEN = "答案の共有方法と返却の期日は、申込み時に決めます。もあわせてご覧ください。"
FIXED = ('答案の共有方法と返却の期日は、申込み時に決めます。'
         '記述の作り方は「<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>」'
         "もあわせてご覧ください。")

SITEMAP_ITEMS = (
    '<li><a href="/study-guides/kokugo-kijutsu-tensaku/">国語の記述答案の添削（現代文・古文・漢文）</a></li>'
    '<li><a href="/study-guides/math-kijutsu-tensaku/">数学の記述答案の書き方と添削（東大・京大・早慶）</a></li>'
)

# /study-guides/ の一覧カード（記述問題が書けない原因と対策の直後に置く）
HUB_ANCHOR = '/study-guides/kijutsu-kakenai/'
HUB_CARDS = (
    '<article class="r17-guide-card" data-r17-card data-category="planning">'
    '<span class="r17-category">計画・復習</span><h3><a href="/study-guides/kokugo-kijutsu-tensaku/">'
    "国語の記述答案の添削｜現代文・古文・漢文の直し方｜黒田塾</a></h3><p>"
    "国公立二次・私大の国語記述で点が動かない原因を、設問の条件分解・採点観点・減点パターン別に"
    "整理します。単発添削1答案3,000円の出し方と、返却後の書き直しサイクルまでまとめました。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="math">'
    '<span class="r17-category">数学</span><h3><a href="/study-guides/math-kijutsu-tensaku/">'
    "数学の記述答案の書き方と添削｜東大・京大・早慶｜黒田塾</a></h3><p>"
    "答えは合っているのに減点される答案と、途中まででも部分点が残る答案の差を、条件整理・方針・"
    "場合分け・論証・計算の5段階で整理します。単発添削1答案3,000円の出し方もまとめました。</p></article>"
)


def add_hub_cards(raw: str) -> str:
    """学習ガイド一覧の、記述問題のカードの直後に2枚を加える（既にあれば何もしない）。"""
    if "/study-guides/kokugo-kijutsu-tensaku/\">国語" in raw:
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
        if rel.endswith("nijishiken/index.html") and BROKEN in new:
            new = new.replace(BROKEN, FIXED)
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
        print(("要修正" if args.check else "修正") + ": study-guides/index.html（一覧カード2枚）")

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
