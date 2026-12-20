#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第90弾: /data/ ハブページに新設4データ（関西大学・関西学院大学・同志社大学・立命館大学）のカードを追加する。

    python3 tools/s90_data_hub.py            # 適用（冪等）
    python3 tools/s90_data_hub.py --check    # 未適用の確認だけ（exit 1）
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "data" / "index.html"

CARDS = (
    '<!-- s90:card:kansai-2027 --><article class="r9-card">'
    '<h3><a href="/data/kansai-2027/">関西大学 令和9年度 一般選抜 日程・方式・科目型データ</a></h3>'
    "<p>関西大学 令和9年度一般選抜の3方式（一般入試・共通テスト利用入試併用・共通テスト利用入試）、"
    "全学日程1・学部独自日程・全学日程2の日程、出願期間、科目型の特徴を公式入試サイトで確認して整理しています。</p></article>"
    '<!-- s90:card:kwansei-2027 --><article class="r9-card">'
    '<h3><a href="/data/kwansei-2027/">関西学院大学 令和9年度 一般選抜 日程・方式・共テ利用データ</a></h3>'
    "<p>関西学院大学 令和9年度一般選抜の一般入試（全学部日程・学部個別日程・英数日程・共通テスト併用日程）と"
    "共通テスト利用入試（1月出願・3月出願）の科目型、出願締切、併願減額を公式入試ガイドで確認して整理しています。</p></article>"
    '<!-- s90:card:doshisha-2027 --><article class="r9-card">'
    '<h3><a href="/data/doshisha-2027/">同志社大学 令和9年度 一般選抜 配点・日程データ</a></h3>'
    "<p>同志社大学 令和9年度一般選抜の全学部日程・学部個別日程、学部別の配点、英語の基準点（法学部・経済学部）、"
    "英語外部試験制度の有無、出願期間を公式入学試験要項で確認して整理しています。</p></article>"
    '<!-- s90:card:ritsumeikan-2027 --><article class="r9-card">'
    '<h3><a href="/data/ritsumeikan-2027/">立命館大学 令和9年度 一般選抜 配点・方式データ</a></h3>'
    "<p>立命館大学 令和9年度一般選抜の全学統一方式・学部個別配点方式の配点、共通テスト方式（2月・3月選考）、"
    "英語外部資格試験スコアの特例措置、出願期間を公式入学試験要項で確認して整理しています。</p></article>"
)

SUMMARY_LI = (
    "<li>第90弾で関西大学・関西学院大学・同志社大学・立命館大学（関関同立4大学）の令和9年度 一般選抜データ"
    "（日程・方式・配点・英語の扱い）を追加</li>"
)


def apply(raw: str) -> str:
    if "<!-- s90:card:kansai-2027 -->" not in raw:
        marker = "<!-- s89:card:hosei-2027 -->"
        i = raw.find(marker)
        if i < 0:
            raise SystemExit("s89 hosei-2027 カードが見つかりません")
        j = raw.find("</article>", i) + len("</article>")
        raw = raw[:j] + CARDS + raw[j:]
    needle = "<li>第89弾で青山学院大学・立教大学・中央大学・法政大学（MARCH残り4大学）の令和9年度 一般選抜データ（方式・配点・英語外部試験利用・共通テスト利用）を追加</li>"
    if "第90弾で関西大学" not in raw and needle in raw:
        raw = raw.replace(needle, needle + SUMMARY_LI, 1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    raw = HUB.read_text(encoding="utf-8")
    new = apply(raw)
    if args.check:
        print("s90 /data/ ハブ: PASS" if new == raw else "s90 /data/ ハブ: 未適用あり")
        return 0 if new == raw else 1
    if new != raw:
        HUB.write_text(new, encoding="utf-8")
        print("updated /data/index.html")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
