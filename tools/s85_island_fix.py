#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第85弾: s58/s59 監査の Answer Island 不足と FAQ 不一致（origin r361〜r364 の残り）を直す。

    python3 tools/s85_island_fix.py
    python3 tools/s85_island_fix.py --check
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def fix_island(u: str, h2_text: str, island: str, write: bool) -> bool:
    p = PUBLIC / u.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    n = len(strip_tags(island))
    if not 40 <= n <= 60:
        raise SystemExit(f"island length {n}: {u} / {h2_text} / {island}")
    for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", raw, re.S):
        if strip_tags(m.group(1)) == strip_tags(h2_text):
            tail = raw[m.end():]
            im = re.match(r'\s*<p class="s58-island"[^>]*>.*?</p>', tail, re.S)
            if im:
                new = raw[: m.end()] + im.group(0).split(">", 1)[0] + ">" + island + "</p>" + tail[im.end():]
            else:
                new = raw[: m.end()] + f'<p class="s58-island">{island}</p>' + tail
            if new != raw:
                if write:
                    p.write_text(new, encoding="utf-8")
                return True
            return False
    raise SystemExit(f"h2 not found: {u} / {h2_text}")


def fix_sokei_faq(write: bool) -> bool:
    p = PUBLIC / "online-juku/sokei/index.html"
    raw = p.read_text(encoding="utf-8")
    visible = [strip_tags(x) for x in re.findall(r'<details class="answer-box"><summary>(.*?)</summary>', raw, re.S)]
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    data = json.loads(m.group(1))
    faq = next(x for x in data["@graph"] if x.get("@type") == "FAQPage")
    items = faq.get("mainEntity") or []
    raw_names = [x.get("name", "") for x in items]
    if raw_names == visible:
        return False
    by = {}
    for it in items:
        by.setdefault(strip_tags(it.get("name", "")), []).append(it)
    new_items = []
    for v in visible:
        if v in by and by[v]:
            it = by[v].pop(0)
            it["name"] = v
            new_items.append(it)
        else:
            new_items.append({"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": ""}})
    faq["mainEntity"] = new_items
    s = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    new = raw[: m.start(1)] + s + raw[m.end(1):]
    if write:
        p.write_text(new, encoding="utf-8")
    return True


PATCHES = [
    ("/suisen/", "推薦・総合型選抜の対策とは何か（要点の整理）",
     "推薦対策は、出願資格・書類・小論文・面接を一貫して整える準備です。方式は要項で先に確認します。"),
    ("/suisen/", "推薦・総合型の書類と面接ガイド",
     "志望理由書・活動報告書と面接の質問も、同じ志望理由の軸で一貫させてから準備します。"),
    ("/specialty/suisen/", "学校推薦型選抜 塾を探す方へ：評定対策と書類・面接の両立",
     "評定を守る定期テスト対策と、小論文・志望理由書・面接の準備を両立させて進めます。"),
    ("/specialty/sogogata/", "総合型選抜 塾を探す方へ：書類と面接を一つの軸で仕上げる",
     "志望理由書・活動報告書・小論文・面接のすべてを、一つの志望理由の軸で一貫させます。"),
    ("/online-juku/todai/", "東大の科目別ページと、区分ハブとの役割分担",
     "東大は科目別ページと区分ハブに分かれています。志望科目と併願校に合わせて選べます。"),
    ("/online-juku/sokei/", "早慶 塾は、どう選べばいいか（オンライン塾で早慶を目指す場合）",
     "早慶 塾は、早慶専門塾かどうかより、志望学部の配点と方式に合わせて計画と添削を組めるかで選びます。"),
    ("/online-juku/sokei/", "早慶×科目別の対策ページ",
     "早慶は科目別のページも用意しています。英語・数学・国語・小論文などから選べます。"),
    ("/online-juku/sokei/", "早慶の学部×科目別対策",
     "早慶は学部と科目の組み合わせでも対策ページがあります。志望学部からすぐ探せます。"),
    ("/online-juku/march/", "「MARCH 塾」との役割分担と、科目別ページへの案内",
     "オンライン塾でMARCHを目指す場合はこのページ、塾選び全体は「MARCH塾はどこがいいか」を読んでください。"),
    ("/specialty/kyodai/", "京大の科目別・学部別対策ページ",
     "京大は科目別・学部別のページに分かれています。志望科目と併願校に合わせて選んでください。"),
    ("/specialty/kyodai/", "同じレベル帯の大学も見る（旧帝大）",
     "旧帝大の他大学も比較できます。科目・配点・日程の重なりを見て併願を組み立ててください。"),
    ("/specialty/kankandoritsu/", "関関同立：区分内の大学・学部一覧",
     "関関同立4大学のページから学部別の対策へ進めます。同じレベル帯で並べて併願を組み立てます。"),
    ("/specialty/kankandoritsu/", "「関関同立 塾」との役割分担と、科目別ページへの案内",
     "関関同立4大学の専門対策はこのハブ、塾選びとして比べたい場合は「関関同立の塾」を読んでください。"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    write = not args.check
    n = 0
    for u, h2, island in PATCHES:
        n += fix_island(u, h2, island, write)
    n += fix_sokei_faq(write)
    print("patched:", n)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
