#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r44（2026-11-29）第22弾: 4教科の添削ガイドを横につなぎ、主要ハブから導線を足す。

    python3 tools/r44_links.py           # 適用
    python3 tools/r44_links.py --check   # 変更の有無だけ確認

やること:

* 国語・数学・英語・地歴の4本の添削ガイドに「同じ順番で見る、他の教科の添削ガイド」の
  節を1つずつ置き、互いにリンクさせる（4本が相互に3本ずつリンクする）。
* /specialty/（科目×大学・大学別のハブ）の #method と /area/（47都道府県のハブ）の
  #online に、4教科のガイドへの文脈リンクを1段落ずつ置く（県別ページの受け皿の底上げ）。
* /specialty/kyodai/・/specialty/waseda/・/specialty/keio/・/specialty/todai-bunkei/ の
  #method に、4教科のガイドへの文脈リンクを1段落ずつ置く。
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

GUIDES = [
    ("/study-guides/kokugo-kijutsu-tensaku/", "国語の記述答案の添削（現代文・古文・漢文）"),
    ("/study-guides/math-kijutsu-tensaku/", "数学の記述答案の書き方と添削"),
    ("/study-guides/eigo-kijutsu-tensaku/", "英語記述の添削（自由英作文・和文英訳・和訳・要約）"),
    ("/study-guides/chireki-ronjutsu-tensaku/", "地歴論述の添削（日本史・世界史）"),
]


def link(url: str, label: str) -> str:
    return f'<a href="{url}">{label}</a>'


def all_links(sep: str = "・") -> str:
    return sep.join(link(u, l) for u, l in GUIDES)


# --- 1. 4教科のガイド同士を相互リンク ------------------------------------- #
def other_subjects(url: str) -> str:
    items = "".join(f"<li>{link(u, l)}</li>" for u, l in GUIDES if u != url)
    return ('<section id="other-subjects"><h2>同じ順番で見る、他の教科の添削ガイド</h2>'
            "<p>答案の直し方は、科目が変わっても順番は同じです。設問の要求を読み、"
            "要素を拾い、並べ、字数に収める。この順番のどこで崩れているかを見て、"
            "次に直す一点を決めます。他の教科のガイドも、同じ順番で見る点を科目ごとに"
            "整理しています。</p><ul>" + items + "</ul></section>")


# --- 2. 主要ハブ・大学別ページに足す1段落 --------------------------------- #
SPECIALTY_METHOD = (
    "<p>記述答案の直し方は、科目ごとの添削ガイドにまとめています。"
    + all_links() +
    "。どの教科も、設問の要求を読み、要素を拾い、並べ、字数に収める順番で見て、"
    "次に直す一点を返します。単発添削は1答案3,000円（税込）から使えます。</p>")

AREA_ONLINE = (
    "<p>答案の添削は、住んでいる地域にかかわらず同じ内容です。科目ごとの直し方は"
    + all_links() +
    "に、設問の条件分解から書き直しの単位まで整理しています。答案は撮影して送れるため、"
    "通話が難しい日も進められます。</p>")

UNIVERSITY = {
    "specialty/kyodai/index.html": (
        "<p>京都大学の記述・論述の答案は、科目ごとの添削ガイドで直し方を確認できます。"
        + all_links() +
        "。国語・数学・英語・地歴のどれも、設問の要求を読み、要素を拾い、並べ、"
        "字数に収める順番で見ます。</p>"),
    "specialty/waseda/index.html": (
        "<p>早稲田大学の記述・論述・英作文の答案は、科目ごとの添削ガイドで直し方を"
        "確認できます。" + all_links() +
        "。学部ごとに形式が違うため、まず志望学部の過去問で字数と設問の型を確かめ、"
        "そのうえで答案を出してください。</p>"),
    "specialty/keio/index.html": (
        "<p>慶應義塾大学の記述・論述・小論文の答案は、科目ごとの添削ガイドで直し方を"
        "確認できます。" + all_links() +
        "。設問の条件を答案の外に書き出し、要素の過不足を確かめるところから始めます。</p>"),
    "specialty/todai-bunkei/index.html": (
        "<p>東大文系の記述答案は、科目ごとの添削ガイドで直し方を確認できます。"
        + all_links() +
        "。東大は設問ごとに字数が分かれるため、短い設問ほど因果を省かないことを"
        "先に確かめてください。</p>"),
}

# (ページ, 節id, 足す段落)
INSERTS = [("specialty/index.html", "method", SPECIALTY_METHOD),
           ("area/index.html", "online", AREA_ONLINE),
           ("specialty/kokkouritsu/index.html", "combine",
            '<p>国公立のなかでも一橋大学は、学部ごとに第2次試験の配点が700〜820点と分かれ、'
            "同じ4教科でも国語・地理歴史・数学・英語の重みが入れ替わります。志望学部の配点表と"
            '4教科の答案を並べた設計は<a href="/specialty/hitotsubashi/">一橋大学専門対策</a>'
            "にまとめています。</p>")]
INSERTS += [(rel, "method", para) for rel, para in UNIVERSITY.items()]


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

    # 4教科の相互リンク
    for url, _label in GUIDES:
        path = PUBLIC / url.strip("/") / "index.html"
        raw = path.read_text(encoding="utf-8")
        new = raw
        if '<section id="other-subjects">' not in new:
            block = other_subjects(url)
            anchor = '<section id="related-specialty">'
            if anchor in new:
                new = new.replace(anchor, block + anchor, 1)
            else:
                new = new.replace("</main>", block + "</main>", 1)
        new = bump_dates(new)
        if new != raw:
            changed += 1
            print(("要修正" if args.check else "修正") + f": {url}（相互リンク）")
            if not args.check:
                path.write_text(new, encoding="utf-8")

    # ハブ・大学別ページ
    for rel, sid, para in INSERTS:
        path = PUBLIC / rel
        raw = path.read_text(encoding="utf-8")
        new = bump_dates(append_to_section(raw, sid, para))
        if new != raw:
            changed += 1
            print(("要修正" if args.check else "修正") + f": {rel} (#{sid})")
            if not args.check:
                path.write_text(new, encoding="utf-8")

    print(f"--- {changed}ページ ---")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
