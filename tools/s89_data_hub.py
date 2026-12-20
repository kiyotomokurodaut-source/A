#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第89弾: /data/ ハブページに新設4データ（青山学院・立教・中央・法政）のカードを追加する。

    python3 tools/s89_data_hub.py            # 適用（冪等）
    python3 tools/s89_data_hub.py --check    # 未適用の確認だけ（exit 1）
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "data" / "index.html"

CARDS = (
    '<!-- s89:card:aoyama-2027 --><article class="r9-card">'
    '<h3><a href="/data/aoyama-2027/">青山学院大学 令和9年度 一般選抜 方式・配点データ</a></h3>'
    "<p>青山学院大学 令和9年度一般選抜の全学部日程・個別学部日程の方式、学部別の配点、"
    "大学入学共通テスト利用入学者選抜の科目型、出願・試験日を、公式要項で確認して整理しています。</p></article>"
    '<!-- s89:card:rikkyo-2027 --><article class="r9-card">'
    '<h3><a href="/data/rikkyo-2027/">立教大学 令和9年度 一般入試・共テ利用データ</a></h3>'
    "<p>立教大学 令和9年度一般入試・大学入学共通テスト利用入試の仕組み、英語資格・検定試験6種類の使い方、"
    "共通テスト利用の科目型（3・4・6科目型）、出願の流れを公式要項・Q&Aで確認して整理しています。</p></article>"
    '<!-- s89:card:chuo-2027 --><article class="r9-card">'
    '<h3><a href="/data/chuo-2027/">中央大学 令和9年度 一般選抜 方式・配点データ</a></h3>'
    "<p>中央大学 令和9年度一般選抜の5学部共通選抜・学部別選抜・大学入学共通テスト利用選抜の区分、"
    "主な配点、英語外部試験利用方式の出願要件を公式要項で確認して整理しています。</p></article>"
    '<!-- s89:card:hosei-2027 --><article class="r9-card">'
    '<h3><a href="/data/hosei-2027/">法政大学 令和9年度 一般選抜 方式・日程データ</a></h3>'
    "<p>法政大学 令和9年度一般選抜のA方式・T日程・英語外部試験利用入試・大学入学共通テスト利用入試"
    "（B方式・C方式）の仕組みと日程、2027年度の主な変更点を公式要項・入試情報サイトで確認して整理しています。</p></article>"
)

SUMMARY_LI = (
    "<li>第89弾で青山学院大学・立教大学・中央大学・法政大学（MARCH残り4大学）の令和9年度 一般選抜データ"
    "（方式・配点・英語外部試験利用・共通テスト利用）を追加</li>"
)


def apply(raw: str) -> str:
    if "<!-- s89:card:aoyama-2027 -->" not in raw:
        marker = "<!-- s88:card:meiji-2027 -->"
        i = raw.find(marker)
        if i < 0:
            raise SystemExit("s88 meiji-2027 カードが見つかりません")
        j = raw.find("</article>", i) + len("</article>")
        raw = raw[:j] + CARDS + raw[j:]
    needle = "<li>第88弾で早稲田大学・慶應義塾大学・上智大学・明治大学の令和9年度 一般選抜データ（方式・募集人員・配点・日程）を追加</li>"
    if "第89弾で青山学院大学" not in raw and needle in raw:
        raw = raw.replace(needle, needle + SUMMARY_LI, 1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    raw = HUB.read_text(encoding="utf-8")
    new = apply(raw)
    if args.check:
        print("s89 /data/ ハブ: PASS" if new == raw else "s89 /data/ ハブ: 未適用あり")
        return 0 if new == raw else 1
    if new != raw:
        HUB.write_text(new, encoding="utf-8")
        print("updated /data/index.html")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
