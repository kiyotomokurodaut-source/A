#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第76弾(3): AI検索向け構造化データの強化（Course / EducationalOrganization）。

    python3 tools/s76_aio_schema.py            # 適用（冪等）
    python3 tools/s76_aio_schema.py --check    # 書かずに未適用だけ確認

  * /pricing/ の継続受講5プランの Course ノードに、@id・inLanguage・url・teaches・
    coursePrerequisites・courseWorkload（月4セット分の時間）を追加する。
    料金・名称・offers の値は既存のまま（料金の正本は /pricing/ の本文）。
  * EducationalOrganization / Person の knowsAbout は tools/site_entity_r24.py に追加済み。
    全ページへの同期は tools/entity_speakable_r26.py が行う（--check で確認できる）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

sys.path.insert(0, str(ROOT / "tools"))
import site_entity_r24 as E  # noqa: E402

PRICING = PUBLIC / "pricing" / "index.html"

# Course名 → ( @id 断片, 月4セット分の学習時間 ISO8601 )
COURSE_EXTRA = {
    "黒田塾の継続受講（面談のみ）": ("course-interview-only", "PT2H"),
    "黒田塾の継続受講（授業のみ（週1回））": ("course-lesson-only", "PT6H"),
    "黒田塾の継続受講（面談＋授業（週1回））": ("course-week1", "PT8H"),
    "黒田塾の継続受講（面談＋授業（週2回））": ("course-week2", "PT14H"),
    "黒田塾の継続受講（面談＋授業（週3回））": ("course-week3", "PT20H"),
}
TEACHES = "大学受験（英語・数学・国語・社会・小論文・面接）と中学受験"
PREREQ = "なし（45分の無料相談で現在地を確認してから決めます）"

# ORG/PERSON の knowsAbout に必ず入っているべき語（第76弾で追加）
ORG_TERMS = ["高校受験", "共通テスト対策", "学校推薦型選抜", "総合型選抜", "浪人生の学習管理",
             "オンライン塾", "個別指導塾", "中学受験の集団塾フォロー"]
PERSON_TERMS = ["高校受験", "共通テスト", "学校推薦型選抜", "総合型選抜", "浪人生", "オンライン個別指導"]


def enrich_course(node: dict) -> bool:
    name = node.get("name")
    if name not in COURSE_EXTRA:
        return False
    frag, workload = COURSE_EXTRA[name]
    changed = False
    want = {
        "@id": f"{SITE}/pricing/#{frag}",
        "inLanguage": "ja",
        "url": f"{SITE}/pricing/",
        "teaches": TEACHES,
        "coursePrerequisites": PREREQ,
    }
    for k, v in want.items():
        if node.get(k) != v:
            node[k] = v
            changed = True
    inst = node.get("hasCourseInstance")
    if isinstance(inst, dict) and inst.get("courseWorkload") != workload:
        inst["courseWorkload"] = workload
        changed = True
    return changed


def process_pricing(check: bool) -> bool:
    raw = PRICING.read_text(encoding="utf-8")
    open_tag = '<script type="application/ld+json">'
    close_tag = "</script>"
    out = []
    pos = 0
    changed_any = False
    while True:
        s = raw.find(open_tag, pos)
        if s < 0:
            out.append(raw[pos:])
            break
        e = raw.find(close_tag, s)
        if e < 0:
            out.append(raw[pos:])
            break
        body = raw[s + len(open_tag):e]
        try:
            data = json.loads(body)
        except Exception:
            out.append(raw[pos:e + len(close_tag)])
            pos = e + len(close_tag)
            continue
        nodes = data.get("@graph") if isinstance(data, dict) else None
        changed = False
        if isinstance(nodes, list):
            for node in nodes:
                if isinstance(node, dict) and node.get("@type") == "Course":
                    if enrich_course(node):
                        changed = True
        if changed:
            sep = (", ", ": ") if '": ' in body else (",", ":")
            body = json.dumps(data, ensure_ascii=False, separators=sep)
            changed_any = True
        out.append(raw[pos:s + len(open_tag)])
        out.append(body)
        out.append(close_tag)
        pos = e + len(close_tag)
    if changed_any and not check:
        PRICING.write_text("".join(out), encoding="utf-8")
    return changed_any


def check_entity() -> list[str]:
    problems = []
    org = E.ORG_NODE.get("knowsAbout", [])
    per = E.PERSON_NODE.get("knowsAbout", [])
    for t in ORG_TERMS:
        if t not in org:
            problems.append(f"ORG knowsAbout lacks {t}")
    for t in PERSON_TERMS:
        if t not in per:
            problems.append(f"PERSON knowsAbout lacks {t}")
    # 全ページの ORG ノードが最新定義かを確認（同期は entity_speakable_r26.py）
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    if '"高校受験"' not in raw:
        problems.append("index.html ORG node is not synced (run entity_speakable_r26.py)")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = process_pricing(args.check)
    problems = check_entity()
    if args.check:
        print(f"check: pricing Course 未適用={'あり' if changed else 'なし'} / entity problems={len(problems)}")
        for p in problems[:10]:
            print("  -", p)
        return 1 if (changed or problems) else 0
    print(f"第76弾(Course構造化データ): pricing {'更新' if changed else '変更なし'}")
    for p in problems:
        print("  warn:", p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
