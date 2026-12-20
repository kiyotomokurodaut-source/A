#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第89弾: 新設52ページ＋公開データ4ページのハブ配線と文脈リンク（冪等・--check あり）。

    python3 tools/s89_wire.py            # 適用
    python3 tools/s89_wire.py --check    # 未適用の確認のみ

1) /site-map/ に第89弾の追加ページ一覧（s89:hub-links）を入れる。
2) 既存の関連ページに、新しいハブ・データへの文脈リンク（s89:rel）を入れる。
s84〜s89 の生成ページは --check（生成物との完全一致）を守るため対象外。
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

import s89_generate as SG  # noqa: E402

HUB_START = "<!-- s89:hub-links:start -->"
HUB_END = "<!-- s89:hub-links:end -->"
REL_START = "<!-- s89:rel:start -->"
REL_END = "<!-- s89:rel:end -->"

DATA_PATHS = [
    ("/data/aoyama-2027/", "青山学院大学 令和9年度 一般選抜 方式・配点データ"),
    ("/data/rikkyo-2027/", "立教大学 令和9年度 一般入試・共テ利用データ"),
    ("/data/chuo-2027/", "中央大学 令和9年度 一般選抜 方式・配点データ"),
    ("/data/hosei-2027/", "法政大学 令和9年度 一般選抜 方式・日程データ"),
]


def generated_paths() -> set[str]:
    out: set[str] = set()
    for name in ("s84_facts_qa.json", "s85_facts_qa.json", "s86_facts_qa.json",
                 "s87_facts_qa.json", "s88_facts_qa.json", "s89_facts_qa.json"):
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
        + '<section id="s89-hub-links"><h2>第89弾の追加ページ（記述・論述対策、志望校別の併願戦略、模試の活用と復習、過去問の使い方、MARCH4大学データ）</h2>'
        + '<p class="s58-island">記述・論述の答案の作り方、志望校別の併願の組み方、模試の判定・失点分類・解き直し、'
          "過去問の時期・年数・復習、青山学院・立教・中央・法政の令和9年度データを追加しています。</p>"
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + HUB_END
    )


REL = {
    "/study-guides/eigo-kijutsu-tensaku/": [
        ("/kijutsu/", "記述・論述対策（科目別の答案の作り方）"),
        ("/kijutsu/eigo-choubun/", "英語長文の記述"),
        ("/kijutsu/jiyuu-eisakubun/", "自由英作文"),
    ],
    "/study-guides/kokugo-kijutsu-tensaku/": [
        ("/kijutsu/", "記述・論述対策（科目別）"),
        ("/kijutsu/gendaibun/", "現代文の記述"),
        ("/kijutsu/kobun-kanbun/", "古文・漢文の記述"),
    ],
    "/study-guides/math-kijutsu-tensaku/": [
        ("/kijutsu/", "記述・論述対策（科目別）"),
        ("/kijutsu/bunkei-sugaku/", "文系数学の記述"),
        ("/kijutsu/rikei-sugaku/", "理系数学の記述"),
    ],
    "/study-guides/chireki-ronjutsu-tensaku/": [
        ("/kijutsu/", "記述・論述対策（科目別）"),
        ("/kijutsu/shakai/", "地歴の論述"),
    ],
    "/study-guides/kijutsu-kakenai/": [
        ("/kijutsu/", "記述・論述対策（科目別の入口）"),
    ],
    "/study-guides/shoronbun-kakikata/": [
        ("/kijutsu/shoronbun/", "小論文の記述"),
        ("/kijutsu/", "記述・論述対策"),
    ],
    "/study-guides/todai-english-writing/": [
        ("/kijutsu/jiyuu-eisakubun/", "自由英作文"),
        ("/kijutsu/youyaku/", "要約の記述"),
    ],
    "/specialty/kokkouritsu/": [
        ("/kijutsu/", "記述・論述対策（国公立二次）"),
        ("/heigan-senryaku/kokuritsu-shiritsu/", "国公立×私大の併願"),
    ],
    "/study-guides/mock-exam-review/": [
        ("/moshi-katsuyou/", "模試の活用と復習"),
        ("/moshi-katsuyou/fukushuu/", "模試の復習手順"),
        ("/moshi-katsuyou/shitten-bunrui/", "模試の失点分類"),
    ],
    "/moshi/": [
        ("/moshi-katsuyou/", "模試の活用と復習（判定・失点・解き直し）"),
    ],
    "/study-guides/shinken-moshi-review/": [
        ("/moshi-katsuyou/fukushuu/", "模試の復習手順"),
        ("/moshi-katsuyou/zenshin-sundai/", "全統模試と駿台模試の違い"),
    ],
    "/study-guides/zentou-moshi-review/": [
        ("/moshi-katsuyou/zenshin-sundai/", "全統模試と駿台模試の違い"),
    ],
    "/study-guides/kakomon-start-timing/": [
        ("/kakomon-taisaku/", "過去問の使い方（時期・年数・復習）"),
        ("/kakomon-taisaku/itsukara/", "過去問はいつから"),
    ],
    ("/study-guides/kakomon-score-stuck/"): [
        ("/kakomon-taisaku/", "過去問の使い方"),
        ("/kakomon-taisaku/tokorenai/", "過去問で点が取れない"),
    ],
    "/study-guides/akabon-kakomon-tsukaikata/": [
        ("/kakomon-taisaku/akahon/", "赤本・青本・黒本の違い"),
        ("/kakomon-taisaku/nansuunen/", "過去問は何年分"),
    ],
    "/study-guides/heiganko-kimekata/": [
        ("/heigan-senryaku/", "志望校別の併願戦略"),
        ("/heigan-senryaku/kousuu/", "併願校の数と絞り方"),
    ],
    "/specialty/igakubu-juku/": [
        ("/heigan-senryaku/igakubu/", "医学部の併願戦略"),
    ],
    "/study-guides/igakubu-heigan/": [
        ("/heigan-senryaku/igakubu/", "医学部の併願戦略"),
    ],
    "/specialty/shoronbun/": [
        ("/kijutsu/shoronbun/", "小論文の記述"),
    ],
    "/specialty/aoyama-gakuin/": [
        ("/data/aoyama-2027/", "青山学院大学 令和9年度 一般選抜 方式・配点データ"),
    ],
    "/specialty/rikkyo/": [
        ("/data/rikkyo-2027/", "立教大学 令和9年度 一般入試・共テ利用データ"),
    ],
    "/specialty/chuo/": [
        ("/data/chuo-2027/", "中央大学 令和9年度 一般選抜 方式・配点データ"),
    ],
    "/specialty/hosei/": [
        ("/data/hosei-2027/", "法政大学 令和9年度 一般選抜 方式・日程データ"),
    ],
    "/data/": [
        ("/data/aoyama-2027/", "青山学院大学 令和9年度 一般選抜 方式・配点データ"),
        ("/data/rikkyo-2027/", "立教大学 令和9年度 一般入試・共テ利用データ"),
        ("/data/chuo-2027/", "中央大学 令和9年度 一般選抜 方式・配点データ"),
        ("/data/hosei-2027/", "法政大学 令和9年度 一般選抜 方式・日程データ"),
    ],
}


def rel_block(links) -> str:
    a = "".join(
        f'<a href="{href}">{html.escape(label, quote=False)}</a>' for href, label in links
    )
    return (
        REL_START
        + f'<nav class="s89-rel" aria-label="関連する対策ページ"><p><strong>関連する対策ページ：</strong>{a}</p></nav>'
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
        p = PUBLIC / path.strip("/") / "index.html" if path != "/" else PUBLIC / "index.html"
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
        print("s89 配線: PASS" if changed == 0 else "s89 配線: 未適用あり")
        return 1 if changed else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
