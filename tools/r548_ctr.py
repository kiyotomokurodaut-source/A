#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r548: GSC実測に基づくCTR改善（1ページ1変数）。

根拠: GSC再計測（対象期間2026-11-27〜12-24、全体 クリック4,408・表示212,135・CTR 2.1%・平均順位8.3）。
表示が多いのにCTRが極端に低い6ページを対象に、titleのみ or descriptionのみを変更する。
題名の型は本人のCTR指針（数字・判断・意外性・比較・限定／検索意図に直結）。

- study-guides/kyotsu-2027-yoso : 表示13,182・クリック31・CTR 0.2%・順位14.6 → title
- terms/chosasho（GSC表記 /study-guides/chosasho/ の実体）: 表示4,520・クリック4・CTR 0.1%・順位9.1 → title
- specialty/hokudai            : 表示4,420・クリック5・CTR 0.1%・順位7.5 → description（titleは数字入りで据え置き）
- study-guides/winter-chugakusei: 表示5,030・クリック9・CTR 0.2%・順位7.6 → description（titleはd121で変更済みのため）
- terms/tangan（同上 /terms/ 実体）: 表示3,840・クリック20・CTR 0.5%・順位6.5 → title
- specialty/shinshu（GSC表記 /specialty/shinshu-university/ の実体）: 表示6,240・クリック57・CTR 0.9%・順位6.6 → title
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-27"
D.TODAY_JA = "2026年12月27日"

TITLES: dict[str, str] = {
    "study-guides/kyotsu-2027-yoso": "共通テスト2027｜日程はいつ？難易度予想と科目別対策の順番｜黒田塾",
    "terms/chosasho": "調査書とは｜何が書かれる？推薦で見られる項目と、直前では変えられない点｜黒田塾",
    "terms/tangan": "単願とは｜専願との違いは？合格したら入学が前提の受験方式｜黒田塾",
    "specialty/shinshu": "信州大学対策なら黒田塾｜学部別の配点と二次対策を東大卒塾長が直接指導",
}

DESCS: dict[str, str] = {
    "specialty/hokudai": (
        "北海道大学対策は配点比率で決まります。文系は共通テスト315点・個別学力検査450点が軸で、後期の小論文も視野に入ります。"
        "科目ごとの目標点の置き方と、後期まで見た併願の組み方を整理。東大卒塾長が全回担当し、無料相談は45分、返信は原則24時間以内、指導実績は累計50人以上です。"
    ),
    "study-guides/winter-chugakusei": (
        "中学生の冬休みの勉強法は、学年で優先順位がはっきり分かれます。中1・中2は苦手単元の固め直しと毎日の習慣づくり、"
        "中3は高校入試に向けた演習と解き直しが中心。短い冬休みで先にやること・後回しでいいことと、やりすぎない計画の立て方を学年別に整理しました。"
    ),
}


def replace_desc(raw: str, old: str, new: str) -> str:
    out = raw
    for q in (old, html.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"description":"{q}"', f'"description":"{new}"')
        out = out.replace(f'"description": "{q}"', f'"description": "{new}"')
    return out


def main() -> int:
    w = D.W(check=False)
    for rel, new_t in TITLES.items():
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        f = D.page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            print(f"  title {rel}\n    - {old}\n    + {new_t}")
            w.put(f, D.bump(D.replace_title(raw, old, new_t)), "題名")
    for rel, new_d in DESCS.items():
        f = D.page(rel)
        raw = w.read(f)
        old = D.desc_of(raw)
        if old != new_d:
            print(f"  desc {rel}\n    - {old}\n    + {new_d}")
            w.put(f, D.bump(replace_desc(raw, old, new_d)), "説明文")
    for p, text in w.changed.items():
        p.write_text(text, encoding="utf-8")
    print(f"changed files: {len(w.changed)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
