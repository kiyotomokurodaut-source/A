#!/usr/bin/env python3
"""d155: 地域ページのうち、対象地域（areaServed）を示す Service の構造化データがない19ページに、
ほかの地域ページ（例：/area/funabashi/）と同じ形の Service を足す。冪等。住所は載せない。"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
AREAS = {
    "amagasaki": ("尼崎市", "兵庫県"), "asahikawa": ("旭川市", "北海道"), "bunkyo": ("文京区", "東京都"),
    "fujisawa": ("藤沢市", "神奈川県"), "fukuyama": ("福山市", "広島県"), "ichikawa": ("市川市", "千葉県"),
    "kawagoe": ("川越市", "埼玉県"), "kawasaki": ("川崎市", "神奈川県"), "kurashiki": ("倉敷市", "岡山県"),
    "kurume": ("久留米市", "福岡県"), "matsudo": ("松戸市", "千葉県"), "morioka": ("盛岡市", "岩手県"),
    "nerima": ("練馬区", "東京都"), "okazaki": ("岡崎市", "愛知県"), "setagaya": ("世田谷区", "東京都"),
    "shibuya": ("渋谷区", "東京都"), "suita": ("吹田市", "大阪府"), "toyohashi": ("豊橋市", "愛知県"),
    "yokkaichi": ("四日市市", "三重県"),
}
MARK = "<!-- d155:service -->"


def block(slug: str) -> str:
    city, pref = AREAS[slug]
    d = {
        "@context": "https://schema.org", "@type": "Service",
        "@id": f"https://kurodaschool.jp/area/{slug}/#service",
        "name": f"黒田塾 {city}のオンライン個別指導",
        "url": f"https://kurodaschool.jp/area/{slug}/",
        "provider": {"@id": "https://kurodaschool.jp/#organization"},
        "areaServed": {"@type": "City", "name": city, "containedInPlace": {"@type": "AdministrativeArea", "name": pref}},
        "serviceType": "オンライン個別指導・学習管理",
    }
    return MARK + '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for slug in AREAS:
        p = PUB / "area" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if MARK in raw:
            continue
        if f'"https://kurodaschool.jp/area/{slug}/#service"' in raw:
            continue
        new = raw.replace("</head>", block(slug) + "</head>", 1)
        if new != raw:
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d155 area_service: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
