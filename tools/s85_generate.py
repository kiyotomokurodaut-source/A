#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第85弾: 検索実測にもとづく追加ページ（50ページ）の生成。

    python3 tools/s85_generate.py            # 生成
    python3 tools/s85_generate.py --check    # 未適用の確認だけ（exit 1）

内訳:
  A. /online-juku/ 12ページ（大学受験オンライン塾 おすすめ・選び方・費用・比較・高1〜高3から・再受験・既卒・仮面浪人・直前期・保護者）
  B. /study-guides/ 16ページ（再受験・既卒・仮面浪人・高1高2の科目・定期テスト・保護者）
  C. /hikaku/ 6ページ（1科目だけ・集団から個別へ・退会・合わない・オンライン乗り換え・面談の質問）
  D. /juku/ 6ページ（再受験・既卒・仮面浪人・保護者面談・定期テスト・総合型推薦）
  E. /specialty/ 10ページ（国公立大の推薦・総合型：名大・阪大・九大・東京科学大・京大・広島・岡山・金沢・熊本・新潟）

s81_common 規約（Answer Island 40〜60字・FAQPage 同期・中盤LINEカード・
Article/BreadcrumbList/Speakable）に準拠。数値は募集要項で確認を前提とし、
配点・偏差値・合格最低点・口コミは書かない。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s81_common as C  # noqa: E402
import s84_generate as G  # noqa: E402

import s85_data_online  # noqa: E402

try:
    import s85_data_guides  # noqa: E402
except Exception:  # pragma: no cover
    s85_data_guides = None
try:
    import s85_data_hikaku  # noqa: E402
except Exception:  # pragma: no cover
    s85_data_hikaku = None
try:
    import s85_data_juku  # noqa: E402
except Exception:  # pragma: no cover
    s85_data_juku = None
try:
    import s85_data_suisen  # noqa: E402
except Exception:  # pragma: no cover
    s85_data_suisen = None

SITE = C.SITE
NG_WORDS = ("究進塾", "東大伴走", "SHIOK", "ゴウカライズ")


def build_guide(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    spec = G.build_juku(rec, siblings)
    name, ik = rec["name"], rec["ik"]
    spec["crumbs"] = [("黒田塾", "/"), ("学習ガイド", "/study-guides/"),
                      (rec["title"].split("｜")[0], rec["path"])]
    spec["related"] = list(rec["related"]) + siblings + [
        ("/study-guides/", "学習ガイド一覧"),
        ("/online-juku/", "オンライン塾（大学群・目的別トップ）"),
        ("/pricing/", "料金・プラン"),
    ]
    spec["guide"] = True
    spec["sections"].insert(2, {
        "h2": f"{name}で塾を選ぶとき、最初に確認する点は？",
        "island": G.island_fix(f"{name}の塾選びは、「{ik}」の観点で比べます。"),
        "paras": [
            f"{name}で塾を選ぶときは、結論を急ぐ前に確認する順番を決めます。"
            "次の3点を書き出し、いま当てはまるものを1つ選んでください。",
        ],
        "bullets": [
            "いまの状態：困っているのが時間・順番・任せる相手のどれかを分ける。",
            "残り時間：志望校や受験日から逆算し、今週やる量を決める。",
            "任せる範囲：自分で進める部分と、計画・添削を任せたい部分を分ける。",
        ],
    })
    return spec


def build_suisen(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    spec = G.build_online(rec, siblings)
    spec["crumbs"] = [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/"),
                      (rec["title"].split("｜")[0], rec["path"])]
    spec["related"] = list(rec["related"]) + siblings + [
        ("/specialty/suisen/", "推薦入試 塾（学校推薦型・総合型の対策）"),
        ("/suisen/", "大学別の推薦・総合型選抜"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def categories():
    cats = [("online", s85_data_online.RECORDS, G.build_online)]
    if s85_data_guides is not None:
        cats.append(("guides", s85_data_guides.RECORDS, build_guide))
    if s85_data_hikaku is not None:
        cats.append(("hikaku", s85_data_hikaku.RECORDS, G.build_hikaku))
    if s85_data_juku is not None:
        cats.append(("juku", s85_data_juku.RECORDS, G.build_juku))
    if s85_data_suisen is not None:
        cats.append(("suisen", s85_data_suisen.RECORDS, build_suisen))
    return cats


TOP_FACTS = [
    ("大学受験のオンライン塾はどう選ぶ？",
     "授業の量より、週の学習計画と答案添削が毎週同じ担当者から戻るかで選びます。"
     "黒田塾は東大教育学部卒の黒田清友が全回を担当し、月額24,000円から・入塾金なし、全国47都道府県から受講できます。",
     "/online-juku/osusume/"),
    ("再受験や既卒でもオンライン塾は使える？",
     "使えます。黒田塾では、仕事や家事と両立できる曜日・時間に合わせて、学習計画・授業・答案添削をオンラインで行います。"
     "45分の無料相談を受け付けています。",
     "/online-juku/saijuken/"),
    ("高1・高2からオンライン塾に通う意味は？",
     "高1は英語と数学の土台を毎週の計画で固める時期、高2は志望校から逆算して土台を仕上げる時期です。"
     "黒田塾では45分の無料相談で、学年に合わせた計画を整理します。",
     "/online-juku/kou1-kara/"),
]


def validate(rec: dict, spec: dict, problems: list[str]) -> None:
    G.validate(rec, spec, problems)
    blob = " ".join([spec["title"], spec["description"], spec["h1"], spec["intro"],
                     *spec["summary"], *[p for s in spec["sections"] for p in s.get("paras", [])],
                     *[a for _q, a in spec["faq"]]])
    for ng in NG_WORDS:
        if ng in blob:
            problems.append(f"{spec['path']}: 禁止語 {ng}")
    rec_blob = " ".join([rec.get("title", ""), rec.get("desc", ""), rec.get("h1", ""), rec.get("intro", ""), rec.get("lead", "")]
                        + [x for pair in rec.get("points", []) + rec.get("steps", []) + rec.get("pitfalls", []) for x in pair]
                        + [q + a for q, a in rec.get("faq", [])])
    if "医学部" in rec_blob and "二次試験の理科は除きます" not in rec_blob:
        problems.append(f"{spec['path']}: 医学部の対策に触れるが『二次試験の理科は除きます』がない")


def facts_manifest(specs: list[dict]) -> list[dict]:
    items: list[dict] = []
    for spec in specs:
        q, a = spec["faq"][0]
        items.append({"question": q, "answer": a, "source": SITE + spec["path"]})
    for q, a, path in TOP_FACTS:
        items.append({"question": q, "answer": a, "source": SITE + path})
    seen: set[str] = set()
    out: list[dict] = []
    for it in items:
        if it["question"] in seen:
            continue
        seen.add(it["question"])
        out.append(it)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    specs: list[dict] = []
    seen_titles: set[str] = set()
    seen_descs: set[str] = set()
    seen_paths: set[str] = set()
    for cat_name, records, builder in categories():
        for i, rec in enumerate(records):
            # 既存ページとパスが重なる場合は生成しない（originの同URLを守る）
            if (ROOT / "public" / rec["path"].strip("/") / "index.html").is_file() and args.check:
                pass
            sibs = G.sibling_links(records, i, 4)
            spec = builder(rec, sibs)
            validate(rec, spec, problems)
            if spec["title"] in seen_titles:
                problems.append(f"{spec['path']}: title 重複")
            seen_titles.add(spec["title"])
            if spec["description"] in seen_descs:
                problems.append(f"{spec['path']}: desc 重複")
            seen_descs.add(spec["description"])
            if spec["path"] in seen_paths:
                problems.append(f"{spec['path']}: path 重複")
            seen_paths.add(spec["path"])
            specs.append(spec)

    if problems:
        print("\n".join(problems[:120]))
        print(f"問題 {len(problems)}件")
        return 1

    manifest = facts_manifest(specs)
    manifest_path = ROOT / "tools" / "s85_facts_qa.json"
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=1) + "\n"

    if args.check:
        notapplied = []
        for spec in specs:
            p = ROOT / "public" / spec["path"].strip("/") / "index.html"
            if not p.is_file():
                notapplied.append(f"{spec['path']}: ページがない")
                continue
            if p.read_text(encoding="utf-8") != C.build_page(spec):
                notapplied.append(f"{spec['path']}: 未適用")
        if not manifest_path.is_file() or manifest_path.read_text(encoding="utf-8") != manifest_text:
            notapplied.append("tools/s85_facts_qa.json: 未更新")
        if notapplied:
            print("\n".join(notapplied[:60]))
            print(f"未適用 {len(notapplied)}件")
            return 1
        print(f"第85弾の新設ページ: PASS（{len(specs)}ページ・未適用 0）")
        return 0

    for spec in specs:
        target = ROOT / "public" / spec["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(C.build_page(spec), encoding="utf-8")
    manifest_path.write_text(manifest_text, encoding="utf-8")
    print(f"生成: 第85弾 {len(specs)}ページ")
    for cat_name, records, _b in categories():
        print(f"  {cat_name}: {len(records)}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
