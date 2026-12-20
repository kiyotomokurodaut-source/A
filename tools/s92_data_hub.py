#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: /data/ ハブページに新設3データ（名古屋大学・九州大学・北海道大学）のカードを追加する。

    python3 tools/s92_data_hub.py            # 適用（冪等）
    python3 tools/s92_data_hub.py --check    # 未適用の確認だけ（exit 1）
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "data" / "index.html"

CARDS = (
    '<!-- s92:card:nagoya-2027 --><article class="r9-card">'
    '<h3><a href="/data/nagoya-2027/">名古屋大学 令和9年度 一般選抜 学部別の配点・募集人員データ</a></h3>'
    "<p>名古屋大学 令和9年度 一般選抜の前期日程（全学部）・後期日程（医学部医学科のみ）、"
    "前期日程の募集人員1,738人、文学部2,150点〜教育学部2,750点の学部別配点、"
    "2段階選抜と高得点者選抜を公式入学者選抜要項で確認して整理しています。</p></article>"
    '<!-- s92:card:kyushu-2027 --><article class="r9-card">'
    '<h3><a href="/data/kyushu-2027/">九州大学 令和9年度 一般選抜 学部別の配点・募集人員データ</a></h3>'
    "<p>九州大学 令和9年度 一般選抜の前期日程2,012人・後期日程275人（入学定員2,549人）、"
    "共創学部1,525点・文学部775点・理学部1,175点・工学部1,220点の前期配点、"
    "第1段階選抜の倍率を公式学生募集要項で確認して整理しています。</p></article>"
    '<!-- s92:card:hokudai-2027 --><article class="r9-card">'
    '<h3><a href="/data/hokudai-2027/">北海道大学 令和9年度 一般選抜 前期の配点・募集人員データ</a></h3>'
    "<p>北海道大学 令和9年度 一般選抜の前期日程1,940人・後期日程436人、"
    "総合入試（文系・理系）と学部別入試の配点（共通テスト315点＋個別450点＝765点、"
    "医学部医学科・歯学部は840点）、第1段階選抜の倍率を公式学生募集要項で確認して整理しています。</p></article>"
)

SUMMARY_LI = (
    "<li>名古屋大学・九州大学・北海道大学の令和9年度 一般選抜データ"
    "（募集人員・配点・日程・第1段階選抜）を追加</li>"
)
NEEDLE = "<li>一橋大学・東京科学大学（理工学系）・大阪大学・東北大学の令和9年度 一般選抜データ（募集人員・配点・日程・出題範囲）を追加</li>"


def apply(raw: str) -> str:
    if "<!-- s92:card:nagoya-2027 -->" not in raw:
        marker = "<!-- s91:card:tohoku-2027 -->"
        i = raw.find(marker)
        if i < 0:
            raise SystemExit("s91 tohoku-2027 カードが見つかりません")
        j = raw.find("</article>", i) + len("</article>")
        raw = raw[:j] + CARDS + raw[j:]
    if "名古屋大学・九州大学・北海道大学の令和9年度 一般選抜データ" not in raw and NEEDLE in raw:
        raw = raw.replace(NEEDLE, NEEDLE + SUMMARY_LI, 1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    raw = HUB.read_text(encoding="utf-8")
    new = apply(raw)
    if args.check:
        print("s92 /data/ ハブ: PASS" if new == raw else "s92 /data/ ハブ: 未適用あり")
        return 0 if new == raw else 1
    if new != raw:
        HUB.write_text(new, encoding="utf-8")
        print("updated /data/index.html")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
