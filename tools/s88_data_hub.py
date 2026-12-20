#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第88弾: /data/ ハブページに新設4データ（早稲田・慶應・上智・明治）のカードを追加する。

    python3 tools/s88_data_hub.py            # 適用（冪等）
    python3 tools/s88_data_hub.py --check    # 未適用の確認だけ（exit 1）
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "data" / "index.html"

CARDS = (
    '<!-- s88:card:waseda-2027 --><article class="r9-card">'
    '<h3><a href="/data/waseda-2027/">早稲田大学 令和9年度 一般選抜 配点・日程データ</a></h3>'
    "<p>早稲田大学 令和9年度一般選抜・大学入学共通テスト利用入試の学部別方式・募集人員・配点・日程を、"
    "公式の入学試験要項で確認して整理しています。</p></article>"
    '<!-- s88:card:keio-2027 --><article class="r9-card">'
    '<h3><a href="/data/keio-2027/">慶應義塾大学 令和9年度 一般選抜 配点・科目データ</a></h3>'
    "<p>慶應義塾大学 令和9年度一般選抜の学部別配点・科目・募集人員と、文学部の英語外部試験利用"
    "（英検CSE総合スコア2500以上）の条件を整理しています。</p></article>"
    '<!-- s88:card:sophia-2027 --><article class="r9-card">'
    '<h3><a href="/data/sophia-2027/">上智大学 令和9年度 一般選抜 方式・配点データ</a></h3>'
    "<p>上智大学 令和9年度一般選抜の3方式（TEAP・共テ併用・共テ利用）と、外部検定の加点・みなし得点、"
    "配点・試験日を公式要項で確認して整理しています。</p></article>"
    '<!-- s88:card:meiji-2027 --><article class="r9-card">'
    '<h3><a href="/data/meiji-2027/">明治大学 令和9年度 一般選抜 配点・日程データ</a></h3>'
    "<p>明治大学 令和9年度一般選抜の3制度（学部別・全学部統一・共テ利用）と、学部別の配点・試験日、"
    "全学部統一の科目構成を公式要項で確認して整理しています。</p></article>"
)

SUMMARY_LI = (
    "<li>第88弾で早稲田大学・慶應義塾大学・上智大学・明治大学の令和9年度 一般選抜データ"
    "（方式・募集人員・配点・日程）を追加</li>"
)


def apply(raw: str) -> str:
    if "<!-- s88:card:waseda-2027 -->" not in raw:
        marker = "<!-- s87:card:kuroda-pricing -->"
        i = raw.find(marker)
        if i < 0:
            raise SystemExit("s87 kuroda-pricing カードが見つかりません")
        j = raw.find("</article>", i) + len("</article>")
        raw = raw[:j] + CARDS + raw[j:]
    if "第88弾で早稲田大学" not in raw and "第87弾で共通テスト" in raw:
        needle = "<li>第87弾で共通テスト（令和9年度）・東大・京大の入試データ、英検のCSEスコア、黒田塾の料金データを追加</li>"
        if needle in raw:
            raw = raw.replace(needle, needle + SUMMARY_LI, 1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    raw = HUB.read_text(encoding="utf-8")
    new = apply(raw)
    if args.check:
        print("s88 /data/ ハブ: PASS" if new == raw else "s88 /data/ ハブ: 未適用あり")
        return 0 if new == raw else 1
    if new != raw:
        HUB.write_text(new, encoding="utf-8")
        print("updated /data/index.html")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
