#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r88（2026-12-02）: Search Console で「明治大学 塾」「日東駒専 塾」「icu 塾」「小論文 塾」
「東大文系塾」「茗荷谷 塾」など『〇〇 塾』の検索に表示が出ているのに、専門ページの
タイトルに「塾」がない。大学・科目別ページの「〇〇の専門対策」を「〇〇対策の塾」に、
地域ページの「オンライン個別指導」を「オンライン塾」にそろえる。冪等。"""
import re
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "public" / "specialty"
SKIP = {"bukatsu-intai", "kikokusei", "saijuken", "ronin", "kokkouritsu", "nijishiken",
        "futoukou-hokenshitsu", "futoukou-tsushin"}
EXPLICIT = {
    "dokkyo": ("獨協大学の大学受験対策｜", "獨協大学対策の塾｜"),
    "tokyo-gaigo": ("東京外国語大学の大学受験対策｜", "東京外国語大学対策の塾｜"),
    "kyutei": ("旧帝大対策｜", "旧帝大対策の塾｜"),
    "sophia": ("上智大学の専門対策｜上智受験の個別指導塾｜", "上智大学対策の塾｜学部別の個別指導と受験計画｜"),
}


def width(s):
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)


changed = 0
for d in sorted(P.iterdir()):
    f = d / "index.html"
    if not f.exists() or d.name in SKIP:
        continue
    s = f.read_text()
    m = re.search(r"<title>([^<]*)</title>", s)
    if not m:
        continue
    old = m.group(1)
    head, sep, rest = old.partition("｜")
    new = old
    if d.name in EXPLICIT:
        a, b = EXPLICIT[d.name]
        new = old.replace(a, b, 1)
    elif "塾" not in head and head.endswith("の専門対策"):
        new = head[:-len("の専門対策")] + "対策の塾" + sep + rest
    elif "塾" not in head and head.endswith("専門対策"):
        new = head[:-len("専門対策")] + "対策の塾" + sep + rest
    elif old.endswith("からの大学受験｜東大卒講師のオンライン個別指導"):
        new = old.replace("東大卒講師のオンライン個別指導", "東大卒講師のオンライン塾｜黒田塾")
    if new == old:
        continue
    assert width(new) <= 66, (d.name, new, width(new))
    s = s.replace(old, new)
    f.write_text(s); changed += 1
    print(f"{d.name}: {old} -> {new}")
print("changed", changed)
