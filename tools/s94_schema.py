#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第94弾: 主要コース・料金ページの Course/Offer 構造化データを点検・補強する。

    python3 tools/s94_schema.py            # 適用（冪等）
    python3 tools/s94_schema.py --check    # 未適用なら exit 1

- /online-juku/ ハブ: Course（継続受講5プラン）＋AggregateOffer を追加。
- /online-juku/sokei/: Course の offers を /pricing/ 正本の5プランに合わせ、
  Service.serviceType の途切れた文言（「早慶対策の塾なら」）を直す。
- /pricing/ 正本との完全一致（面談のみ24,000円・授業のみ（週1回）30,000円・
  面談＋授業54,990〜104,990円・税込・月4セット・入塾金なし・45分の無料相談・
  オンライン個別＋オンライン集団＋都内対面出講相談可）を --check で毎回照合する。
- 変更したページの更新日を3点そろえて TODAY にする。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

MARK = "<!-- s94:course-jsonld -->"
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)

OFFERS = [
    ("面談のみ", 24000, "面談30分・月4セット"),
    ("授業のみ（週1回）", 30000, "90分授業を週1回"),
    ("面談＋授業（週1回）", 54990, "週1回の30分面談＋90分授業を週1回"),
    ("面談＋授業（週2回）", 79990, "週1回の30分面談＋90分授業を週2回"),
    ("面談＋授業（週3回）", 104990, "週1回の30分面談＋90分授業を週3回"),
]


def offer_objs() -> list[dict]:
    return [
        {
            "@type": "Offer", "name": name, "price": price, "priceCurrency": "JPY",
            "category": "月額（税込・月4セット分）", "description": desc,
            "availability": "https://schema.org/InStock", "url": "https://kurodaschool.jp/pricing/",
        }
        for name, price, desc in OFFERS
    ]


def course_obj(url: str, name: str, description: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": name,
        "description": description,
        "url": url,
        "provider": {"@id": "https://kurodaschool.jp/#organization"},
        "inLanguage": "ja",
        "hasCourseInstance": {
            "@type": "CourseInstance",
            "courseMode": ["Online"],
            "location": {"@type": "VirtualLocation", "url": url},
            "offers": offer_objs(),
        },
        "offers": {
            "@type": "AggregateOffer", "lowPrice": 24000, "highPrice": 104990,
            "priceCurrency": "JPY", "offerCount": 5, "url": "https://kurodaschool.jp/pricing/",
        },
    }


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>'
                  r'|<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    raw = re.sub(r'<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 f'<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    return raw


def extract_offer_prices(raw: str) -> list[int]:
    prices = []
    for m in LD_RE.finditer(raw):
        d = json.loads(m.group(2))
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        for n in nodes:
            if not isinstance(n, dict):
                continue
            if n.get("@type") == "Offer" and isinstance(n.get("price"), (int, float)):
                prices.append(int(n["price"]))
            ci = n.get("hasCourseInstance")
            if isinstance(ci, dict):
                offs = ci.get("offers")
                if isinstance(offs, dict):
                    offs = [offs]
                for o in offs or []:
                    if isinstance(o, dict) and str(o.get("price", "")).isdigit():
                        prices.append(int(o["price"]))
    return prices


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    problems = []

    # ---- /pricing/ 正本の照合 ----
    pp = PUBLIC / "pricing" / "index.html"
    praw = pp.read_text(encoding="utf-8")
    prices = sorted(set(extract_offer_prices(praw)))
    if prices != [24000, 30000, 54990, 79990, 104990]:
        problems.append(f"pricing offer prices mismatch: {prices}")
    for kw in ["24,000円", "30,000円", "54,990円", "79,990円", "104,990円", "45分", "入塾金", "オンライン集団", "対面", "出講", "90分"]:
        if kw not in praw:
            problems.append(f"pricing missing: {kw}")

    # ---- /online-juku/ hub に Course を追加 ----
    hp = PUBLIC / "online-juku" / "index.html"
    hraw = hp.read_text(encoding="utf-8")
    if MARK not in hraw:
        todo.append("hub:course")
    else:
        if sorted(set(extract_offer_prices(hraw))) != [24000, 30000, 54990, 79990, 104990]:
            problems.append("hub course offers mismatch")

    # ---- /online-juku/sokei/ の Course/Service を補強 ----
    sp = PUBLIC / "online-juku" / "sokei" / "index.html"
    sraw = sp.read_text(encoding="utf-8")
    need_sokei = False
    for m in LD_RE.finditer(sraw):
        d = json.loads(m.group(2))
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        for n in nodes:
            if n.get("@type") == "Service" and n.get("serviceType") == "早慶対策の塾なら":
                need_sokei = True
            if n.get("@type") == "Course":
                ci = n.get("hasCourseInstance") or {}
                offs = ci.get("offers")
                if not isinstance(offs, list) or len(offs) < 5:
                    need_sokei = True
                elif sorted({int(o.get("price", 0)) for o in offs if isinstance(o, dict)}) != [24000, 30000, 54990, 79990, 104990]:
                    need_sokei = True
    if need_sokei:
        todo.append("sokei:course")

    if problems:
        print("問題:", problems[:10])
        return 1

    if args.check:
        if todo:
            print(f"s94_schema: 未適用 {len(todo)}件 {todo}")
            return 1
        # 正本一致の再確認（sokei の prices が5プラン）
        sprices = sorted(set(extract_offer_prices(sraw)))
        if sprices != [24000, 30000, 54990, 79990, 104990]:
            print(f"s94_schema: sokei prices mismatch {sprices}")
            return 1
        print("s94_schema: PASS")
        return 0

    # apply hub
    if MARK not in hraw:
        c = course_obj(
            "https://kurodaschool.jp/online-juku/",
            "黒田塾のオンライン個別指導（大学群別・継続受講）",
            "東大・早慶・MARCHなど大学群別に、学習計画と答案添削をオンラインで提供する個別指導。"
            "月額・税込・月4セットで5プラン、入塾金なし。標準はオンライン個別指導で、"
            "オンライン集団授業と東京都内での対面授業・出講は応相談。45分の無料相談あり。",
        )
        block = (MARK + '<script type="application/ld+json">'
                 + json.dumps(c, ensure_ascii=False, separators=(",", ":")) + "</script>")
        # head 内の最後の ld+json の直後へ
        last = list(LD_RE.finditer(hraw))[-1]
        hraw2 = hraw[:last.end()] + block + hraw[last.end():]
        hraw2 = bump(hraw2)
        hp.write_text(hraw2, encoding="utf-8")

    # apply sokei
    if need_sokei:
        out = []
        last = 0
        for m in LD_RE.finditer(sraw):
            d = json.loads(m.group(2))
            nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
            changed = False
            for n in nodes:
                if not isinstance(n, dict):
                    continue
                if n.get("@type") == "Service" and n.get("serviceType") == "早慶対策の塾なら":
                    n["serviceType"] = "早慶対策のオンライン個別指導"
                    changed = True
                if n.get("@type") == "Course":
                    n["url"] = "https://kurodaschool.jp/online-juku/sokei/"
                    ci = n.setdefault("hasCourseInstance", {"@type": "CourseInstance"})
                    ci["courseMode"] = ["Online"]
                    ci["offers"] = offer_objs()
                    n["offers"] = {
                        "@type": "AggregateOffer", "lowPrice": 24000, "highPrice": 104990,
                        "priceCurrency": "JPY", "offerCount": 5, "url": "https://kurodaschool.jp/pricing/",
                    }
                    n["teaches"] = "大学受験（英語・数学・国語・社会・小論文・面接）"
                    n["coursePrerequisites"] = "なし（45分の無料相談で現在地を確認してから決めます）"
                    changed = True
            if changed:
                out.append(sraw[last:m.start(2)])
                out.append(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
                last = m.end(2)
        out.append(sraw[last:])
        sraw2 = "".join(out)
        sraw2 = bump(sraw2)
        sp.write_text(sraw2, encoding="utf-8")

    print("s94_schema: hubにCourse追加・sokeiのCourse/Service補強・/pricing/正本照合OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
