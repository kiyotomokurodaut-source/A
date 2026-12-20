#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第88弾: 新設63ページ＋公開データ4ページのハブ配線と文脈リンク（冪等・--check あり）。

    python3 tools/s88_wire.py            # 適用
    python3 tools/s88_wire.py --check    # 未適用の確認のみ

1) /site-map/ に第88弾の追加ページ一覧（s88:hub-links）を入れる。
2) 既存の関連ページに、新しいハブへの文脈リンク（s88:rel）を入れる。
s84/s85/s86/s87/s88 の生成ページは --check（生成物との完全一致）を守るため対象外。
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

import s88_generate as SG  # noqa: E402

HUB_START = "<!-- s88:hub-links:start -->"
HUB_END = "<!-- s88:hub-links:end -->"
REL_START = "<!-- s88:rel:start -->"
REL_END = "<!-- s88:rel:end -->"

DATA_PATHS = [
    ("/data/waseda-2027/", "早稲田大学 令和9年度 一般選抜 配点・日程データ"),
    ("/data/keio-2027/", "慶應義塾大学 令和9年度 一般選抜 配点・科目データ"),
    ("/data/sophia-2027/", "上智大学 令和9年度 一般選抜 方式・配点データ"),
    ("/data/meiji-2027/", "明治大学 令和9年度 一般選抜 配点・日程データ"),
]


def generated_paths() -> set[str]:
    out: set[str] = set()
    for name in ("s84_facts_qa.json", "s85_facts_qa.json", "s86_facts_qa.json",
                 "s87_facts_qa.json", "s88_facts_qa.json"):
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
        + '<section id="s88-hub-links"><h2>第88弾の追加ページ（宅浪・一浪、中高一貫校生、推薦の書類・面接、共通テスト分野別、体験・転塾、私大データ）</h2>'
        + '<p class="s58-island">宅浪・一浪、中高一貫校生、推薦入試の書類と面接、共通テストの分野別対策、'
          "オンライン塾の体験・転塾、早慶上智・明治の令和9年度データを追加しています。</p>"
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + HUB_END
    )


REL = {
    "/specialty/takuro/": [
        ("/takkyo/", "宅浪の塾（一浪の1年計画と科目別の進め方）"),
        ("/takkyo/takkyo-hiyou/", "宅浪の費用"),
    ],
    "/online-juku/ronin/": [
        ("/takkyo/", "宅浪の塾（時期別・科目別）"),
        ("/takkyo/ichirou-plan/", "一浪の1年計画"),
    ],
    "/specialty/kamen-ronin/": [
        ("/takkyo/kamen-ronin-plan/", "仮面浪人の1年計画"),
        ("/takkyo/", "宅浪の塾"),
    ],
    "/online-juku/kamen-ronin/": [
        ("/takkyo/kamen-ronin-plan/", "仮面浪人の1年計画（週次ルーティン）"),
    ],
    "/study-guides/kamen-ronin-study/": [
        ("/takkyo/kamen-ronin-plan/", "仮面浪人の1年計画"),
    ],
    "/daigaku-juken/ronin/": [
        ("/takkyo/", "宅浪の塾（一浪の1年計画）"),
    ],
    "/specialty/suisen/": [
        ("/suisen-taisaku/", "推薦入試の塾（指定校・公募・総合型の書類と面接）"),
        ("/suisen-taisaku/shiteikou-kounai/", "指定校推薦の校内選考"),
    ],
    "/specialty/sogogata/": [
        ("/suisen-taisaku/", "推薦入試の塾（書類と面接）"),
        ("/suisen-taisaku/sogogata-shibou/", "総合型選抜の志望理由書"),
    ],
    "/study-guides/koubo-suisen-taisaku/": [
        ("/suisen-taisaku/kobo-shoronbun/", "公募推薦の小論文"),
        ("/suisen-taisaku/kobo-mensetsu/", "公募推薦の面接"),
    ],
    "/study-guides/shibou-riyusho/": [
        ("/suisen-taisaku/sogogata-shibou/", "総合型選抜の志望理由書の構成"),
    ],
    "/study-guides/shoronbun-kakikata/": [
        ("/suisen-taisaku/kobo-shoronbun/", "公募推薦の小論文"),
    ],
    "/study-guides/mensetsu-taisaku/": [
        ("/suisen-taisaku/shiteikou-mensetsu/", "指定校推薦の面接"),
        ("/suisen-taisaku/kobo-mensetsu/", "公募推薦の面接"),
    ],
    "/kyotsu/": [
        ("/kyotsu-taisaku/", "共通テスト分野別対策（情報I・地歴公民・国語・文系数学）"),
        ("/kyotsu-taisaku/joho-program/", "共通テスト情報Iのプログラミング"),
    ],
    "/kyotsu/joho/": [
        ("/kyotsu-taisaku/joho-program/", "情報Iのプログラミング"),
        ("/kyotsu-taisaku/joho-data/", "情報Iのデータ分析"),
        ("/kyotsu-taisaku/joho-network/", "情報Iのネットワークとセキュリティ"),
    ],
    "/study-guides/kyotsu-joho-programming/": [
        ("/kyotsu-taisaku/joho-data/", "情報Iのデータ分析"),
    ],
    "/study-guides/kyotsu-kokugo/": [
        ("/kyotsu-taisaku/kokugo-gendaibun/", "共通テスト国語の現代文"),
        ("/kyotsu-taisaku/kokugo-kobun/", "共通テスト国語の古文"),
    ],
    "/study-guides/kyotsu-math-1a/": [
        ("/kyotsu-taisaku/bunkei-math-1a/", "共通テスト文系数学のⅠA"),
    ],
    "/study-guides/kyotsu-math-2bc/": [
        ("/kyotsu-taisaku/bunkei-math-2bc/", "共通テスト文系数学のⅡBC"),
    ],
    "/study-guides/kyotsu-chiri/": [
        ("/kyotsu-taisaku/chireki-erabikata/", "共通テスト地歴公民の科目選択"),
    ],
    "/online-juku/erabikata/": [
        ("/tenshu/online-erabikata/", "オンライン塾の選び方（確認する5点）"),
        ("/tenshu/", "オンライン塾の体験・無料相談・転塾"),
    ],
    "/hikaku/taiken-jugyo/": [
        ("/tenshu/taiken-jugyo/", "オンライン塾の体験授業の準備と見る点"),
    ],
    "/study-guides/tenjuku-timing/": [
        ("/tenshu/tenshu-timing/", "塾の転塾タイミング"),
    ],
    "/study-guides/tenjuku-demerit/": [
        ("/tenshu/tenshu-tejun/", "塾の転塾の手順"),
    ],
    "/specialty/waseda/": [
        ("/data/waseda-2027/", "早稲田大学 令和9年度 一般選抜 配点・日程データ"),
    ],
    "/specialty/keio/": [
        ("/data/keio-2027/", "慶應義塾大学 令和9年度 一般選抜 配点・科目データ"),
    ],
    "/specialty/sophia/": [
        ("/data/sophia-2027/", "上智大学 令和9年度 一般選抜 方式・配点データ"),
    ],
    "/specialty/meiji/": [
        ("/data/meiji-2027/", "明治大学 令和9年度 一般選抜 配点・日程データ"),
    ],
    "/data/": [
        ("/data/waseda-2027/", "早稲田大学 令和9年度 一般選抜 配点・日程データ"),
        ("/data/keio-2027/", "慶應義塾大学 令和9年度 一般選抜 配点・科目データ"),
        ("/data/sophia-2027/", "上智大学 令和9年度 一般選抜 方式・配点データ"),
        ("/data/meiji-2027/", "明治大学 令和9年度 一般選抜 配点・日程データ"),
    ],
    "/data/kyotsu-test-2027/": [
        ("/kyotsu-taisaku/", "共通テスト分野別対策"),
    ],
    "/data/todai-2027/": [
        ("/chuko/", "中高一貫校生の大学受験"),
    ],
}


def rel_block(links) -> str:
    a = "".join(
        f'<a href="{href}">{html.escape(label, quote=False)}</a>' for href, label in links
    )
    return (
        REL_START
        + f'<nav class="s88-rel" aria-label="関連する対策ページ"><p><strong>関連する対策ページ：</strong>{a}</p></nav>'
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
        print("s88 配線: PASS" if changed == 0 else "s88 配線: 未適用あり")
        return 1 if changed else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
