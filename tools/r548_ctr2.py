#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r548 追加分:
A2. CTR改善の対象拡大（GSC実測 2026-11-27〜12-24）: 5ページのtitle＋立命館のdescription。
    - terms/keisha-haiten（GSC表記 /study-guides/keisha/ の「傾斜配点とは」受け実体）: 表示3,430・CTR 0.5%・順位7.2、クエリ「傾斜配点とは」表示853・CTR 0.4%
    - study-guides/todai-border: 表示2,930・CTR 0.4%・順位6.8
    - study-guides/kyutei-towa（GSC表記 /specialty/kyutei-towa/ の実体）: 表示2,650・CTR 0.6%・順位8.5
    - specialty/ritsumeikan: 表示2,210・CTR 0.4%・順位7.9 → titleは数字入り固定型のため description を変更（北大と同じ扱い）
    - terms/kamen-ronin-term（「仮面浪人とは」表示3,115・クリック1・順位8.9／「仮面浪人」表示1,603・クリック0 の受け実体）
    - terms/nijidankai-senbatsu（「二段階選抜」表示1,148・クリック0・順位10.4 の受け実体）
B2. build --check 指摘の修正: 編集ページの last-modified / article:modified_time を dateModified と一致させる。
C2. 北大 description が上限超過（139字→130字以内へ短縮）。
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
    "terms/keisha-haiten": "傾斜配点とは｜得意科目が何点有利になる？計算の考え方と対策｜黒田塾",
    "study-guides/kyutei-towa": "旧帝大とは｜7大学一覧と難易度の違い、目指す順番の決め方｜黒田塾",
    "terms/kamen-ronin-term": "仮面浪人とは｜やめる判断はいつ？単位・生活と両立する進め方｜黒田塾",
    "terms/nijidankai-senbatsu": "二段階選抜とは｜何倍で足切り？実施大学の確認方法と基準の見方｜黒田塾",
    "study-guides/todai-border": "東大の共通テストボーダーは何％？科類別の得点率と出願判断｜黒田塾",
}

DESCS: dict[str, str] = {
    "specialty/hokudai": (
        "北海道大学対策は配点比率で決まります。文系は共通テスト315点・個別学力検査450点が軸で、後期の小論文も視野に入ります。"
        "科目ごとの目標点の置き方と後期まで見た併願の組み方を整理。東大卒塾長が全回担当、無料相談45分・原則24時間以内に返信。"
    ),
    "specialty/ritsumeikan": (
        "立命館大学対策は方式選びで決まります。全学統一は320点、学部個別は配点方式が異なり、受け方で必要な得点の形が変わります。"
        "方式を並べて科目ごとの目標点を先に置く進め方を整理。東大卒塾長が全回担当、無料相談45分・原則24時間以内に返信。"
    ),
}

# r548で編集した全ページ（日付メタ統一の対象）
DATE_PAGES = [
    "online-juku", "specialty/ronin", "area/tokyo-23ku", "specialty/seisei-meigaku",
    "specialty/kankandoritsu", "study-guides/kyotsu-2027-yoso", "terms/chosasho",
    "terms/tangan", "specialty/shinshu", "specialty/hokudai",
    "study-guides/winter-chugakusei",
    "terms/keisha-haiten", "study-guides/kyutei-towa", "terms/kamen-ronin-term",
    "terms/nijidankai-senbatsu", "study-guides/todai-border", "specialty/ritsumeikan",
]


def replace_desc(raw: str, old: str, new: str) -> str:
    out = raw
    for q in (old, html.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"description":"{q}"', f'"description":"{new}"')
        out = out.replace(f'"description": "{q}"', f'"description": "{new}"')
    return out


def bump_all_dates(raw: str) -> str:
    raw = D.bump(raw)  # last-modified / dateModified / byline更新日
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
                 rf"\g<1>{D.TODAY}\g<2>", raw)
    return raw


def main() -> int:
    w = D.W(check=False)
    for rel, new_t in TITLES.items():
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        f = D.page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            print(f"  title {rel}\n    - {old}\n    + {new_t}")
            w.put(f, D.replace_title(raw, old, new_t), "題名")
    for rel, new_d in DESCS.items():
        assert 60 <= len(new_d) <= 130, (rel, len(new_d))
        f = D.page(rel)
        raw = w.read(f)
        old = D.desc_of(raw)
        if old != new_d:
            print(f"  desc {rel} ({len(new_d)}字)\n    - {old}\n    + {new_d}")
            w.put(f, replace_desc(raw, old, new_d), "説明文")
    for rel in DATE_PAGES:
        f = D.page(rel)
        raw = w.read(f)
        new = bump_all_dates(raw)
        if new != raw:
            w.put(f, new, "日付メタ統一")
    for p, text in w.changed.items():
        p.write_text(text, encoding="utf-8")
    print(f"changed files: {len(w.changed)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
