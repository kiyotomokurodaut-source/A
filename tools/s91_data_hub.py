#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第91弾: /data/ ハブページに新設4データ（一橋大学・東京科学大学・大阪大学・東北大学）のカードを追加する。

    python3 tools/s91_data_hub.py            # 適用（冪等）
    python3 tools/s91_data_hub.py --check    # 未適用の確認だけ（exit 1）
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "data" / "index.html"

CARDS = (
    '<!-- s91:card:hitotsubashi-2027 --><article class="r9-card">'
    '<h3><a href="/data/hitotsubashi-2027/">一橋大学 令和9年度 一般選抜 前期・後期の配点と日程データ</a></h3>'
    "<p>一橋大学 令和9年度一般選抜の前期日程・後期日程（後期は経済・ソーシャル・データサイエンスのみ）、"
    "学部別の募集人員、共通テストと第2次試験の配点、出題範囲を公式募集要項で確認して整理しています。</p></article>"
    '<!-- s91:card:isct-2027 --><article class="r9-card">'
    '<h3><a href="/data/isct-2027/">東京科学大学 令和9年度 一般選抜（理工学系）4科目の配点・日程データ</a></h3>'
    "<p>東京科学大学（理工学系）令和9年度 一般選抜（前期日程）の募集人員813人、"
    "個別テスト4科目（数学300点・英語150点・物理150点・化学150点）の配点と試験時間、"
    "共通テスト（第1段階選抜にのみ使用）の配点を公式募集要項で確認して整理しています。</p></article>"
    '<!-- s91:card:osaka-2027 --><article class="r9-card">'
    '<h3><a href="/data/osaka-2027/">大阪大学 令和9年度 一般選抜（前期日程）学部別配点・日程データ</a></h3>'
    "<p>大阪大学 令和9年度 一般選抜（前期日程）の日程、学部別の募集人員、文学部・理学部・工学部などの配点、"
    "個別テスト等の科目と試験時間を公式募集要項で確認して整理しています。</p></article>"
    '<!-- s91:card:tohoku-2027 --><article class="r9-card">'
    '<h3><a href="/data/tohoku-2027/">東北大学 令和9年度 一般選抜 学部別配点・募集人員データ</a></h3>'
    "<p>東北大学 令和9年度 一般選抜の前期日程・後期日程、入学定員2,400人・前期1,494人・後期80人の募集人員、"
    "学部別の配点、前期の全学部の配点表を公式学生募集要項で確認して整理しています。</p></article>"
)

SUMMARY_LI = (
    "<li>第91弾で一橋大学・東京科学大学（理工学系）・大阪大学・東北大学の令和9年度 一般選抜データ"
    "（募集人員・配点・日程・出題範囲）を追加</li>"
)


def apply(raw: str) -> str:
    if "<!-- s91:card:hitotsubashi-2027 -->" not in raw:
        marker = "<!-- s90:card:ritsumeikan-2027 -->"
        i = raw.find(marker)
        if i < 0:
            raise SystemExit("s90 ritsumeikan-2027 カードが見つかりません")
        j = raw.find("</article>", i) + len("</article>")
        raw = raw[:j] + CARDS + raw[j:]
    needle = "<li>第90弾で関西大学・関西学院大学・同志社大学・立命館大学（関関同立4大学）の令和9年度 一般選抜データ（日程・方式・配点・英語の扱い）を追加</li>"
    if "第91弾で一橋大学" not in raw and needle in raw:
        raw = raw.replace(needle, needle + SUMMARY_LI, 1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    raw = HUB.read_text(encoding="utf-8")
    new = apply(raw)
    if args.check:
        print("s91 /data/ ハブ: PASS" if new == raw else "s91 /data/ ハブ: 未適用あり")
        return 0 if new == raw else 1
    if new != raw:
        HUB.write_text(new, encoding="utf-8")
        print("updated /data/index.html")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
