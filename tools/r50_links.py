#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r50（2026-11-29）第28弾: 第27弾の申し送り（内部リンク最適化）を回収する。

    python3 tools/r50_links.py           # 適用
    python3 tools/r50_links.py --check   # 変更の有無だけ確認

やること:

1. /specialty/hokudai/ への被リンクを増やす。京都大学（/specialty/kyodai/ #exam）・
   神戸大学（/specialty/kobe/ #exam）・/study-guides/chihou-online-strategy/ #sec-2・
   /university-exam/ #section-2 に、募集単位と配点の文脈リンクを置く。
2. /study-guides/kyotsu-kakomon/ と /study-guides/kyotsu-2027-yoso/ から、
   強化した /study-guides/kyotsu-math-1a/・kyotsu-math-2bc/・english-reading-diagnosis/ へ、
   検索語（時間配分・撤退ライン・読むスピード・語/分）に沿ったアンカーテキストで導線を置く。
3. 本文を変えたページの last-modified・dateModified を TODAY にそろえる。

何度実行しても同じ結果になる（同じ段落がすでにあれば何もしない）。
生成物（r31 の関連ガイド・jump-links）には触れない。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-11-29"

KYODAI_P = (
    "<p>他の旧帝大も、募集単位と配点は年度ごとに変わります。2027年度の募集人員・配点・"
    "2次科目は、<a href=\"/specialty/tohoku/\">東北大学専門対策</a>・"
    "<a href=\"/specialty/kyushu/\">九州大学専門対策</a>・"
    "<a href=\"/specialty/hokudai/\">北海道大学専門対策</a>に、公式要項から転記しています。</p>"
)

KOBE_P = (
    "<p>旧帝大の募集単位と配点は、<a href=\"/specialty/hokudai/\">北海道大学専門対策</a>"
    "（総合入試と学部別入試の2本立て）・<a href=\"/specialty/tohoku/\">東北大学専門対策</a>・"
    "<a href=\"/specialty/kyushu/\">九州大学専門対策</a>にまとめました。国公立全体の併願設計は"
    "<a href=\"/specialty/kokkouritsu/\">国公立大学の専門対策</a>をご覧ください。</p>"
)

CHIHOU_P = (
    "<p>地方からの国公立併願では、募集単位と配点が大学・学類で違うことが計画の前提になります。"
    "北海道大学の総合入試と学部別入試は<a href=\"/specialty/hokudai/\">北海道大学専門対策</a>、"
    "筑波大学の総合選抜と学類・専門学群選抜は<a href=\"/specialty/tsukuba/\">筑波大学専門対策</a>に、"
    "2027年度の募集人員と配点をまとめています。</p>"
)

UNIV_P = (
    "<p>大学別の募集単位・配点は、<a href=\"/specialty/hokudai/\">北海道大学専門対策</a>・"
    "<a href=\"/specialty/tsukuba/\">筑波大学専門対策</a>・"
    "<a href=\"/specialty/waseda/\">早稲田大学専門対策</a>・"
    "<a href=\"/specialty/keio/\">慶應義塾大学専門対策</a>に、2027年度の公式要項から整理しています。</p>"
)

KAKOMON_P = (
    "<p>時間配分そのものは、先に決めておくと練習が安定します。数学Ⅰ・Aは"
    "<a href=\"/study-guides/kyotsu-math-1a/\">70分の時間配分と撤退ライン</a>、数学Ⅱ・B・Cは"
    "<a href=\"/study-guides/kyotsu-math-2bc/\">70分の時間配分と撤退ライン</a>で、"
    "大問ごとの通過時刻を決めてください。英語の長文で時間が足りない場合は、"
    "<a href=\"/study-guides/english-reading-diagnosis/\">読むスピードを語/分で測る方法</a>で、"
    "読むのが遅いのか設問処理が遅いのかを分けます。</p>"
)

YOSO_P = (
    "<p>予想問題を本番の時刻で解く前に、科目ごとの時間配分を決めておきます。数学Ⅰ・Aは"
    "<a href=\"/study-guides/kyotsu-math-1a/\">70分の時間配分と撤退ライン</a>、数学Ⅱ・B・Cは"
    "<a href=\"/study-guides/kyotsu-math-2bc/\">70分の時間配分</a>、英語の長文は"
    "<a href=\"/study-guides/english-reading-diagnosis/\">読むスピード（語/分）の測り方</a>を"
    "基準にしてください。</p>"
)

JOBS = [
    ("specialty/kyodai/index.html", "exam", KYODAI_P),
    ("specialty/kobe/index.html", "exam", KOBE_P),
    ("study-guides/chihou-online-strategy/index.html", "sec-2", CHIHOU_P),
    ("university-exam/index.html", "section-2", UNIV_P),
    ("study-guides/kyotsu-kakomon/index.html", "sec-3", KAKOMON_P),
    ("study-guides/kyotsu-2027-yoso/index.html", "sec-5", YOSO_P),
]


def bump_dates(raw: str) -> str:
    m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not m:
        return raw
    prev = m.group(1)
    raw = raw.replace(m.group(0), f'<meta content="{TODAY}" name="last-modified"/>', 1)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev != TODAY:
        y, mo, d = (int(x) for x in TODAY.split("-"))
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">{y}年{mo}月{d}日</time>', raw)
    return raw


def add_para(raw: str, section_id: str, para: str) -> str:
    if para in raw:
        return raw
    pat = re.compile(r'(<section id="%s">)(.*?)(</section>)' % re.escape(section_id), re.S)
    m = pat.search(raw)
    if not m:
        raise SystemExit(f"section not found: {section_id}")
    return raw[:m.end(2)] + para + raw[m.end(2):]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0
    for rel, sid, para in JOBS:
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        new = add_para(raw, sid, para)
        if new == raw:
            print(f"unchanged: {rel}")
            continue
        new = bump_dates(new)
        if args.check:
            print(f"would update: {rel} (#{sid})")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {rel} (#{sid})")
        changed += 1
    print(f"changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
