#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第101弾: 大学別「○○大学対策の塾」タイトルの固有化（title_sim 0.71以上 25件 → 0件）。

d126 で大学別ページ168本の題名を「○○大学対策の塾｜…｜黒田塾」に統一した結果、
脚本名が短い大学同士で bigram Jaccard が 0.71 以上になるペアが25件あった
（例: 広島大学×県立広島大学 0.78、東京大学×帝京大学 0.75）。

title_sim.py は最初の「｜」以降を比較から外すため、第1区切り（head）に
その大学の既存ページに書かれている固有の事実（学部数・キャンパス・方式など）を
「（…）」で添え、head の bigram を大学ごとに固有にする。

- 検索語「○○大学 対策」は head 冒頭のまま（「○○大学対策の塾（…）」）。
- 表示幅 ≤66（deep #121）・title 文字数 15〜65（aio #17）・H1 主題語一致（#123）を維持。
- 数値・固有名詞はそのページ本文に既出の事実だけを使う（新規の数値は作らない）。

    python3 tools/s101_title_unique.py           # 適用
    python3 tools/s101_title_unique.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "public" / "specialty"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"

# slug -> 新しい title（既存の第2区切りは維持。幅が66を超える場合のみ第2区切りを短縮）
NEW_TITLES = {
    "aichi-daigaku": "愛知大学対策の塾（名古屋・豊橋）｜愛大受験の個別指導｜黒田塾",
    "bunkyo-daigaku": "文教大学対策の塾（3キャンパス）｜文教大受験の個別指導｜黒田塾",
    "chukyo": "中京大学対策の塾（名古屋・豊田）｜中京大受験の個別指導｜黒田塾",
    "fukuoka-daigaku": "福岡大学対策の塾（九州最大級の私立）｜福大受験の個別指導｜黒田塾",
    "fukushima-daigaku": "福島大学対策の塾（人文社会・理工・農）｜福大受験｜黒田塾",
    "hiroshima-daigaku": "広島大学対策の塾（12学部）｜広大受験の個別指導｜黒田塾",
    "ibaraki-daigaku": "茨城大学対策の塾（水戸・日立・阿見）｜茨大受験の個別指導｜黒田塾",
    "josai-daigaku": "城西大学対策の塾（坂戸・千代田）｜城西大受験の個別指導｜黒田塾",
    "kansai": "関西大学対策の塾（14学部）｜関大受験の個別指導｜黒田塾",
    "kenritsu-hiroshima-daigaku": "県立広島大学対策の塾（地域創生・保健福祉）｜県立広島大受験｜黒田塾",
    "kochi-daigaku": "高知大学対策の塾（朝倉・物部）｜高知大受験の個別指導｜黒田塾",
    "komazawa": "駒澤大学対策の塾（世田谷・仏教学部）｜駒澤受験の個別指導｜黒田塾",
    "kumamoto-daigaku": "熊本大学対策の塾（熊本の国立）｜熊大受験の個別指導｜黒田塾",
    "kyushu": "九州大学対策の塾（12学部）｜後期の小論文と配点対策｜黒田塾",
    "matsuyama": "松山大学対策の塾（松山市の私立）｜松山大受験の個別指導｜黒田塾",
    "meijo": "名城大学対策の塾（10学部）｜名城受験の個別指導｜黒田塾",
    "miyazaki-daigaku": "宮崎大学対策の塾（宮崎市・木花）｜宮崎大受験の個別指導｜黒田塾",
    "nagasaki-daigaku": "長崎大学対策の塾（長崎市の国立）｜長崎大受験の個別指導｜黒田塾",
    "nanzan": "南山大学対策の塾（8学部）｜南山受験の個別指導｜黒田塾",
    "nihon": "日本大学対策の塾（学部ごとに形式が違う）｜日大受験｜黒田塾",
    "okayama-daigaku": "岡山大学対策の塾（10学部）｜岡大受験の個別指導｜黒田塾",
    "reitaku-daigaku": "麗澤大学対策の塾（4学部）｜麗澤大受験の個別指導｜黒田塾",
    "rikkyo": "立教大学対策の塾（英語は資格利用）｜立教受験の個別指導｜黒田塾",
    "saga-daigaku": "佐賀大学対策の塾（佐賀市・本庄）｜佐賀大受験の個別指導｜黒田塾",
    "seijo": "成城大学対策の塾（4学部）｜成城受験の個別指導｜黒田塾",
    "shiga-daigaku": "滋賀大学対策の塾（彦根・大津）｜滋賀大受験の個別指導｜黒田塾",
    "shinshu": "信州大学対策の塾（8学部）｜信大受験の個別指導｜黒田塾",
    "shizuoka-daigaku": "静岡大学対策の塾（静岡の国立）｜静大受験の個別指導｜黒田塾",
    "teikyo": "帝京大学対策の塾（八王子・板橋）｜帝京大受験の個別指導｜黒田塾",
    "todai": "東京大学対策の塾（10学部）｜東大卒塾長が直接指導｜黒田塾",
    "tokushima-daigaku": "徳島大学対策の塾（徳島市の国立）｜徳島大受験の個別指導｜黒田塾",
    "toyama-daigaku": "富山大学対策の塾（9学部）｜富大受験の個別指導｜黒田塾",
}


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def bump(raw: str) -> str:
    """更新日を TODAY にそろえる（d126 と同じ書式）。"""
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{TODAY}">', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                 f'<meta content="{TODAY}" property="article:modified_time"/>', raw)
    raw = re.sub(r'<meta property="article:modified_time" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta property="article:modified_time" content="{TODAY}">', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def process(check: bool) -> int:
    pending = 0
    for slug, new in NEW_TITLES.items():
        f = SPEC / slug / "index.html"
        raw = f.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        if not m:
            raise SystemExit(f"title not found: {slug}")
        old = m.group(1)
        if old == new:
            continue
        # 幅・文字数の確認
        w = display_width(new)
        if w > 66:
            raise SystemExit(f"width {w} > 66: {slug} {new}")
        if not (15 <= len(new) <= 65):
            raise SystemExit(f"length {len(new)}: {slug}")
        if not old.endswith("｜黒田塾"):
            raise SystemExit(f"unexpected old title: {slug} {old}")
        pending += 1
        if check:
            print(f"  pending: /specialty/{slug}/  {old} -> {new}")
            continue
        n = raw.count(old)
        if n == 0:
            raise SystemExit(f"old title not found in html: {slug}")
        raw = raw.replace(old, new)
        raw = bump(raw)
        f.write_text(raw, encoding="utf-8")
        print(f"  updated: /specialty/{slug}/  ({n} spots)  w={w}")
    if check:
        print(f"pending: {pending}")
        return 1 if pending else 0
    print(f"done: {pending} pages updated")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    sys.exit(process(args.check))
