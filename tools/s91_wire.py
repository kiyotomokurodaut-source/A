#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第91弾: 新設56ページ＋公開データ4ページのハブ配線と文脈リンク（冪等・--check あり）。

    python3 tools/s91_wire.py            # 適用
    python3 tools/s91_wire.py --check    # 未適用の確認のみ

1) /site-map/ に第91弾の追加ページ一覧（s91:hub-links）を入れる。
2) 既存の関連ページに、新しいハブ・データへの文脈リンク（s91:rel）を入れる。
s84〜s91 の生成ページは --check（生成物との完全一致）を守るため対象外。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
sys.path.insert(0, str(ROOT / "tools"))

import s91_generate as SG  # noqa: E402

HUB_START = "<!-- s91:hub-links:start -->"
HUB_END = "<!-- s91:hub-links:end -->"
REL_START = "<!-- s91:rel:start -->"
REL_END = "<!-- s91:rel:end -->"

DATA_PATHS = [
    ("/data/hitotsubashi-2027/", "一橋大学 令和9年度 一般選抜 前期・後期の配点と日程データ"),
    ("/data/isct-2027/", "東京科学大学 令和9年度 一般選抜（理工学系）4科目の配点・日程データ"),
    ("/data/osaka-2027/", "大阪大学 令和9年度 一般選抜（前期日程）学部別配点・日程データ"),
    ("/data/tohoku-2027/", "東北大学 令和9年度 一般選抜 学部別配点・募集人員データ"),
]


def generated_paths() -> set[str]:
    out: set[str] = set()
    for name in ("s84_facts_qa.json", "s85_facts_qa.json", "s86_facts_qa.json",
                 "s87_facts_qa.json", "s88_facts_qa.json", "s89_facts_qa.json",
                 "s90_facts_qa.json", "s91_facts_qa.json"):
        p = ROOT / "tools" / name
        if p.is_file():
            for it in json.loads(p.read_text(encoding="utf-8")):
                src = it.get("source", "")
                if src.startswith(SITE):
                    out.add(src[len(SITE):])
    return out


def title_of(url_path: str) -> str:
    p = PUBLIC / url_path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return html.unescape(m.group(1)).split("｜")[0]


def site_map_block() -> str:
    items: list[str] = []
    for key, records, label in SG.CLUSTERS:
        for rec in records:
            u = SG.path_of(key, rec)
            items.append(f'<li><a href="{u}">{html.escape(title_of(u), quote=False)}</a></li>')
    for u, label in DATA_PATHS:
        items.append(f'<li><a href="{u}">{html.escape(label, quote=False)}</a></li>')
    return (
        HUB_START
        + '<section id="s91-hub-links"><h2>第91弾の追加ページ（難関国公立大の科目別攻略、参考書・問題集の進め方と復習、高卒認定・通信制高校・ブランクからの大学受験、難関国公立4大学の令和9年度データ）</h2>'
        + '<p class="s58-island">一橋大学・東京科学大学・大阪大学・東北大学・名古屋大学・九州大学・北海道大学の科目別攻略、'
          "科目別の参考書と復習の進め方、高卒認定・通信制高校・ブランクありからの大学受験、"
          "難関国公立4大学（一橋・東京科学・阪大・東北）の令和9年度一般選抜データを追加しています。</p>"
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + HUB_END
    )


REL = {
    "/data/": [
        ("/data/hitotsubashi-2027/", "一橋大学 令和9年度 一般選抜データ"),
        ("/data/isct-2027/", "東京科学大学 令和9年度 一般選抜データ"),
        ("/data/osaka-2027/", "大阪大学 令和9年度 一般選抜データ"),
        ("/data/tohoku-2027/", "東北大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/hitotsubashi/": [
        ("/data/hitotsubashi-2027/", "一橋大学 令和9年度 一般選抜データ"),
        ("/kokuritsu-koryaku/hitotsubashi-eigo/", "一橋大学の英語攻略"),
        ("/kokuritsu-koryaku/hitotsubashi-sugaku/", "一橋大学の数学攻略"),
    ],
    "/specialty/hitotsubashi-hogaku/": [
        ("/kokuritsu-koryaku/hitotsubashi-eigo/", "一橋大学の英語攻略"),
        ("/data/hitotsubashi-2027/", "一橋大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/tokyo-kagaku/": [
        ("/data/isct-2027/", "東京科学大学 令和9年度 一般選抜データ"),
        ("/kokuritsu-koryaku/isct-sugaku/", "東京科学大学の数学攻略"),
        ("/kokuritsu-koryaku/isct-rika/", "東京科学大学の理科攻略"),
    ],
    "/specialty/tokyo-kagaku-sugaku/": [
        ("/kokuritsu-koryaku/isct-sugaku/", "東京科学大学の数学攻略"),
        ("/data/isct-2027/", "東京科学大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/osaka/": [
        ("/data/osaka-2027/", "大阪大学 令和9年度 一般選抜データ"),
        ("/kokuritsu-koryaku/osaka-eigo/", "阪大英語の攻略"),
        ("/kokuritsu-koryaku/osaka-sugaku/", "阪大数学の攻略"),
    ],
    "/specialty/osaka-eigo/": [
        ("/kokuritsu-koryaku/osaka-eigo/", "阪大英語の攻略"),
        ("/data/osaka-2027/", "大阪大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/tohoku/": [
        ("/data/tohoku-2027/", "東北大学 令和9年度 一般選抜データ"),
        ("/kokuritsu-koryaku/tohoku-eigo/", "東北大学の英語攻略"),
        ("/kokuritsu-koryaku/tohoku-sugaku/", "東北大学の数学攻略"),
    ],
    "/specialty/tohoku-eigo/": [
        ("/kokuritsu-koryaku/tohoku-eigo/", "東北大学の英語攻略"),
        ("/data/tohoku-2027/", "東北大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/nagoya/": [
        ("/kokuritsu-koryaku/nagoya-eigo/", "名古屋大学の英語攻略"),
        ("/kokuritsu-koryaku/nagoya-sugaku/", "名古屋大学の数学攻略"),
        ("/kokuritsu-koryaku/", "難関国公立大の科目別攻略"),
    ],
    "/specialty/nagoya-sugaku/": [
        ("/kokuritsu-koryaku/nagoya-sugaku/", "名古屋大学の数学攻略"),
    ],
    "/specialty/kyushu/": [
        ("/kokuritsu-koryaku/kyushu-eigo/", "九州大学の英語攻略"),
        ("/kokuritsu-koryaku/kyushu-sugaku/", "九州大学の数学攻略"),
        ("/kokuritsu-koryaku/", "難関国公立大の科目別攻略"),
    ],
    "/specialty/kyushu-eigo/": [
        ("/kokuritsu-koryaku/kyushu-eigo/", "九州大学の英語攻略"),
    ],
    "/specialty/hokudai/": [
        ("/kokuritsu-koryaku/hokkaido-eigo/", "北海道大学の英語攻略"),
        ("/kokuritsu-koryaku/hokkaido-sugaku/", "北海道大学の数学攻略"),
        ("/kokuritsu-koryaku/", "難関国公立大の科目別攻略"),
    ],
    "/specialty/hokudai-sugaku/": [
        ("/kokuritsu-koryaku/hokkaido-sugaku/", "北海道大学の数学攻略"),
    ],
    "/study-guides/sankosho-mondaisyu-susumekata/": [
        ("/sankosho-fukushuu/", "参考書・問題集の進め方と復習"),
        ("/sankosho-fukushuu/ichisatsu/", "参考書を1冊完璧にする進め方"),
        ("/sankosho-fukushuu/fukushuu-hou/", "復習の間隔と回し方"),
    ],
    "/daigaku-juken/sankosho-route/": [
        ("/sankosho-fukushuu/", "参考書・問題集の進め方と復習"),
        ("/sankosho-fukushuu/level-betsu/", "参考書のレベル別選び方"),
        ("/sankosho-fukushuu/mondaishu-erabi/", "問題集の選び方"),
    ],
    "/study-guides/kounin-daigaku-juken/": [
        ("/kousotsu-nintei/", "高卒認定・通信制高校・ブランクからの大学受験"),
        ("/kousotsu-nintei/kamoku-menjo/", "高卒認定の科目と免除"),
        ("/kousotsu-nintei/shutsugan/", "高卒認定の出願と日程"),
    ],
    "/specialty/tsushin-kou/": [
        ("/kousotsu-nintei/", "高卒認定・通信制高校・ブランクからの大学受験"),
        ("/kousotsu-nintei/tsushin-ippan/", "通信制高校と一般受験の両立"),
        ("/kousotsu-nintei/tsushin-report/", "通信制高校のレポートと試験"),
    ],
    "/terms/kosotsu-nintei/": [
        ("/kousotsu-nintei/", "高卒認定・通信制高校・ブランクからの大学受験"),
        ("/kousotsu-nintei/kamoku-menjo/", "高卒認定の科目と免除"),
        ("/kousotsu-nintei/nannido/", "高卒認定の難易度"),
    ],
    "/futoko/": [
        ("/kousotsu-nintei/futoko-kousotsu/", "不登校から高卒認定へ"),
        ("/kousotsu-nintei/", "高卒認定・通信制高校・ブランクからの大学受験"),
    ],
    "/study-guides/shakaijin-nyushi/": [
        ("/kousotsu-nintei/shakaijin-kousotsu/", "社会人からの高卒認定"),
        ("/kousotsu-nintei/blank/", "ブランクありからの大学受験"),
    ],
}


def rel_block(links) -> str:
    a = "".join(
        f'<a href="{href}">{html.escape(label, quote=False)}</a>' for href, label in links
    )
    return (
        REL_START
        + f'<nav class="s91-rel" aria-label="関連する対策ページ"><p><strong>関連する対策ページ：</strong>{a}</p></nav>'
        + REL_END
    )


def replace_block(raw: str, start: str, end: str, block: str) -> str:
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if pat.search(raw):
        return pat.sub(lambda _m: block, raw, count=1)
    i = raw.rfind("</main>")
    if i < 0:
        raise SystemExit("</main> が見つかりません")
    return raw[:i] + block + raw[i:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    gen = generated_paths()
    changed = 0

    def apply(path: str, fn) -> None:
        nonlocal changed
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"ページがありません: {path}")
        raw = p.read_text(encoding="utf-8")
        new = fn(raw)
        if new != raw:
            changed += 1
            if not args.check:
                p.write_text(new, encoding="utf-8")

    apply("/site-map/", lambda raw: replace_block(raw, HUB_START, HUB_END, site_map_block()))
    skipped = []
    for path, links in REL.items():
        if path in gen:
            skipped.append(path)
            continue
        apply(path, lambda raw, links=links: replace_block(raw, REL_START, REL_END, rel_block(links)))

    print(f"changed: {changed}" + (f" / skipped(generated): {skipped}" if skipped else ""))
    if args.check:
        print("s91 配線: PASS" if changed == 0 else "s91 配線: 未適用あり")
        return 1 if changed else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
