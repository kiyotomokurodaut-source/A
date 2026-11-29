#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r48（2026-11-29）: /specialty/ ハブに、新規6ページへのカードを追加する。

冪等：対象リンクが既にあれば追加しない。
  #pages（志望校別）: sokei-juku / kyutei / kyutei-juku /
                      chihou-kokkouritsu-juku / igakubu-juku
  #exam-grade（試験種別別）: kobo-suisen
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "specialty" / "index.html"

CARDS = {
    "pages": [
        ("/specialty/sokei-juku/", "早慶対策の塾",
         "早稲田・慶應を学部と方式ごとに分けて設計する対策。英語と小論文・論述を軸に、塾選びの観点からまとめました。"),
        ("/specialty/kyutei/", "旧帝大対策",
         "旧帝大7大学の配点比率と記述の性格の違いから逆算する対策の全体像。大学ごとの確認手順を整理します。"),
        ("/specialty/kyutei-juku/", "旧帝大対策の塾",
         "配点の設計と記述答案の添削で選ぶ旧帝大の塾。地方在住でもオンラインで同じ条件で受講できます。"),
        ("/specialty/chihou-kokkouritsu-juku/", "地方国公立対策の塾",
         "地元の国公立大学の配点に絞って設計する対策。前後期と私立併願の組み立ても含みます。"),
        ("/specialty/igakubu-juku/", "医学部対策の塾",
         "学力の計画に面接・小論文までを一つの計画で進める医学部対策。理科との分担の前提も明記します。"),
    ],
    "exam-grade": [
        ("/specialty/kobo-suisen/", "公募推薦対策",
         "学校推薦型選抜（公募制）の出願条件の確認と、学力試験・小論文・面接を一般選抜と両立させる設計です。"),
    ],
}


def card(href: str, label: str, text: str) -> str:
    return (
        f'<article class="r9-card"><h3><a href="{href}">{label}</a></h3>'
        f"<p>{text}</p></article>"
    )


def main() -> int:
    raw = HUB.read_text(encoding="utf-8")
    changed = False
    for section, cards in CARDS.items():
        todo = [c for c in cards if f'href="{c[0]}"' not in raw]
        if not todo:
            continue
        anchor = f'<section id="{section}">'
        start = raw.find(anchor)
        if start < 0:
            print(f"section not found: {section}", file=sys.stderr)
            return 1
        end = raw.find("</div></section>", start)
        if end < 0:
            print(f"grid end not found: {section}", file=sys.stderr)
            return 1
        insert = "".join(card(*c) for c in todo)
        raw = raw[:end] + insert + raw[end:]
        changed = True
        print(f"{section}: added {len(todo)} cards")
    if changed:
        HUB.write_text(raw, encoding="utf-8")
        print("wrote", HUB.relative_to(ROOT))
    else:
        print("no changes (already linked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
