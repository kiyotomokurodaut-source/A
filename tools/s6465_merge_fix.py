#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第64・65弾と origin/main（r125〜r129）の統合後に残る差分の解消。

    python3 tools/s6465_merge_fix.py            # 実行（冪等）
    python3 tools/s6465_merge_fix.py --check    # 書かずに適用状況だけ確認

背景（2026-12-06 の第64・65弾公開時）:
Muse の r129（`tools/r129_trust_conversion.py`）は、主要13ページと専門ハブ25ページの
最終CTA直前に「担当と実績＋進め方5段階」の信頼ブロックを新設した。このブロックは
`<h2>` の直後が素の `<p>` で、サイト共通の Answer Island（`<p class="s58-island">`・
40〜60字）の作法になっていないため、`tools/s58_audit.py` と `tools/s59_audit.py` が
「H2 の直下に Island がない」で FAIL する。

そこで、各信頼ブロックの H2 直下に、そのページの主題に合わせた 40〜60字の
Answer Island（PDF・CTA ではなく答えの一文）を1つ置き、r129 の元の導入文はその
直後に残す。本文の主張・実績・料金は r129 の記述をそのまま使う（新しい数値は足さない）。

書き方の線引き（既存方針の踏襲）:
* 料金は 24,000／30,000／54,990／79,990／104,990円（税込・月4セット）、入塾金なし。
* 実績の数値・合格者数は書かない（r129 の「累計指導人数50人以上」等はそのまま）。
* 住所・電話は増やさない。診断・療育・医療の主張はしない。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

START = "<!-- r129:trust:start -->"
END = "<!-- r129:trust:end -->"

HUBS = {
    "aoyama-gakuin": "青山学院",
    "chuo": "中央",
    "doshisha": "同志社",
    "eigo": "英語",
    "gakushuin": "学習院",
    "hitotsubashi": "一橋",
    "hosei": "法政",
    "kansai": "関西",
    "keio": "慶應",
    "kou1-kou2": "高1・高2",
    "kyodai": "京都",
    "kyutei": "旧帝大",
    "march-juku": "MARCH塾",
    "meiji": "明治",
    "rikkyo": "立教",
    "ritsumeikan": "立命館",
    "ronin": "浪人",
    "saijuken": "再受験",
    "sogogata": "総合型選抜",
    "sophia": "上智",
    "sugaku": "数学",
    "suisen": "学校推薦型",
    "todai-bunkei": "東大文系",
    "tsushin-kou": "通信制高校",
    "waseda": "早稲田",
}

ISLANDS: dict[str, str] = {
    f"specialty/{slug}/index.html":
        f"{name}の対策も、答案と週の計画を代表・黒田が一人で見て、五つの段階で進めます。入塾金はありません。"
    for slug, name in HUBS.items()
}
ISLANDS.update({
    "index.html": "黒田塾は、代表・黒田が相談から振り返りまで一人で担当する、オンライン専用の塾です。",
    "about/index.html": "このページで、講師の経歴と指導方針、相談から受講までの進め方を確認できます。相談は無料です。",
    "contact/index.html": "相談の担当は代表・黒田一人です。相談から受講までを、五つの段階で進めます。返信は24時間以内です。",
    "junior-high-exam/index.html": "中学受験の家庭学習も、代表・黒田が相談から振り返りまで一人で見ます。入塾金はありません。",
    "online-tutoring/index.html": "オンライン個別指導も、授業と自習の計画を代表・黒田が一人で作ります。入塾金はありません。",
    "pricing/index.html": "料金は、誰がどの頻度で担当するかと並べると比べられます。五つの段階と費用をまとめます。",
    "todai-juku/index.html": "東大対策も、答案の添削と週ごとの計画を、代表・黒田が一人で見ます。入塾金はありません。",
    "university-exam/index.html": "大学受験の計画も、共通テストと二次をまとめて代表・黒田が一人で見ます。入塾金はありません。",
    "study-guides/juku-toriaezu/index.html": "とりあえず選ぶ前に、担当・実績・進め方の三点を並べて比べてください。相談は無料です。",
    "specialty/march/index.html": "MARCH対策も、併願校まで含めた計画を代表・黒田が一人で管理し、五つの段階で進めます。",
    "specialty/sokei-juku/index.html": "早慶対策も、早稲田と慶應の方式ごとの計画を代表・黒田が一人で管理します。入塾金はありません。",
    "specialty/kankandoritsu/index.html": "関関同立対策も、4大学の配点を並べた計画を代表・黒田が一人で作ります。入塾金はありません。",
    "specialty/futoukou-tsushin/index.html": "不登校・通信制からの受験も、いまの生活に合わせた計画を代表・黒田が一人で作ります。相談は無料です。",
})

for _path, _text in ISLANDS.items():
    _n = len(_text)
    if not 40 <= _n <= 60:
        raise SystemExit(f"island length out of range ({_n}): {_path}")


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def pages_with_block() -> list[str]:
    return sorted(
        str(p.relative_to(PUBLIC))
        for p in PUBLIC.rglob("index.html")
        if START in p.read_text(encoding="utf-8")
    )


def fix_one(rel: str, check: bool) -> str | None:
    path = PUBLIC / rel
    raw = path.read_text(encoding="utf-8")
    s = raw.find(START)
    e = raw.find(END, s)
    if s < 0 or e < 0:
        return None
    block = raw[s:e]
    h2 = re.search(r"<h2[^>]*>.*?</h2>", block, re.S)
    if not h2:
        return None
    rest = block[h2.end():]
    pm = re.match(r'\s*<p class="s58-island">', rest)
    if pm:
        return None  # 適用済み
    pm = re.match(r"\s*<p(?: [^>]*)?>(.*?)</p>", rest, re.S)
    if not pm:
        return None
    island = ISLANDS.get(rel)
    if not island:
        raise SystemExit(f"no island text for {rel}")
    original = pm.group(0).strip()
    new_block = (
        block[: h2.end()]
        + f'\n<p class="s58-island">{island}</p>'
        + original
        + rest[pm.end():]
    )
    if not check:
        path.write_text(raw[:s] + new_block + raw[e:], encoding="utf-8")
    return rel


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    pages = pages_with_block()
    applied, skipped, missing = [], [], []
    for rel in pages:
        if rel not in ISLANDS:
            missing.append(rel)
            continue
        r = fix_one(rel, args.check)
        (applied if r else skipped).append(rel)

    verb = "would apply" if args.check else "applied"
    for rel in applied:
        print(f"{verb}: {rel}")
    print(f"\n{len(pages)} r129 blocks | {len(applied)} {verb} | {len(skipped)} skipped")
    if missing:
        print("MISSING island text for r129 blocks:")
        for rel in missing:
            print("  -", rel)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
