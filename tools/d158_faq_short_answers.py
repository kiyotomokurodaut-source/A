#!/usr/bin/env python3
"""d158: FAQ の回答が30字未満で、AIが引用しにくいものに、サイトの既存の事実から一文を足す。冪等。
表示側（HTML）と FAQPage 構造化データの両方を同じ文にそろえる。"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
RULES = [
    ("季節講習0円", "料金は月額20,000円（税込）からで、プランごとの内容は料金のページにまとめています。"),
    ("保護者様のご同席が必須です", "相談は45分・無料で、公式LINEまたは電話（090-8473-2403）から予約できます。"),
    ("専門理科は対象外です", "大学受験の理科は物理基礎・化学基礎・生物基礎・地学基礎までを担当し、高校受験の理科は全範囲に対応します。"),
    ("他科目との配分も含めてサポートします", "面談で、科目ごとの演習時間と直し方を週単位で決めます。"),
    ("1対1でバランスを設計します", "面談で、推薦の準備と一般入試の勉強の時間配分を週ごとに見直します。"),
    ("1対1オンラインで受講できます", "授業はビデオ通話で行い、答案は撮影して共有します。"),
    ("現在地と優先順位を整理します", "相談は45分・無料で、入塾を前提にしなくてもかまいません。"),
]
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def short_answers(raw: str) -> list[str]:
    out = []
    for js in LD.findall(raw):
        try:
            d = json.loads(js)
        except ValueError:
            continue
        for n in (d.get("@graph", [d]) if isinstance(d, dict) else d):
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                for q in n.get("mainEntity", []):
                    t = q.get("acceptedAnswer", {}).get("text", "")
                    if len(t) < 30:
                        out.append(t)
    return out


def fix(raw: str) -> str:
    for t in set(short_answers(raw)):
        ext = next((e for k, e in RULES if k in t), None)
        if not ext:
            continue
        new_t = t + ext
        raw = raw.replace(t + "<", new_t + "<").replace(t + '"', new_t + '"')
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for p in PUB.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        if "FAQPage" not in raw:
            continue
        new = fix(raw)
        if new != raw:
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d158 faq_short_answers: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
