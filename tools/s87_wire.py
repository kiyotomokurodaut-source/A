#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第87弾: 新設55ページ＋公開データ5ページのハブ配線と文脈リンク（冪等・--check あり）。

    python3 tools/s87_wire.py            # 適用
    python3 tools/s87_wire.py --check    # 未適用の確認のみ

1) /site-map/ に第87弾の追加ページ一覧（s87:hub-links）を入れる。
2) /chiho-juku/ ハブに地方オンライン8ページの一覧（s87:chiho-links）を入れる。
3) 既存の関連ページ（英検・共通テスト利用・小論文・面接・地方・高3・料金）に
   文脈リンク（s87:rel）を入れて、新しいハブへの入口を増やす。
s84/s85/s86/s87 の生成ページは --check（生成物との完全一致）を守るため対象外。
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
sys.path.insert(0, str(ROOT / "tools"))

import s87_data_eiken  # noqa: E402
import s87_data_kyotsu  # noqa: E402
import s87_data_shogon  # noqa: E402
import s87_data_kou3  # noqa: E402
import s87_data_chiho  # noqa: E402

HUB_START = "<!-- s87:hub-links:start -->"
HUB_END = "<!-- s87:hub-links:end -->"
CHIHO_START = "<!-- s87:chiho-links:start -->"
CHIHO_END = "<!-- s87:chiho-links:end -->"
REL_START = "<!-- s87:rel:start -->"
REL_END = "<!-- s87:rel:end -->"

DATA_PATHS = [
    "/data/kyotsu-test-2027/",
    "/data/todai-2027/",
    "/data/kyodai-2027/",
    "/data/eiken-2026/",
    "/data/kuroda-pricing/",
]

CLUSTERS = [
    ("eiken", s87_data_eiken.RECORDS),
    ("kyotsu", s87_data_kyotsu.RECORDS),
    ("shogon", s87_data_shogon.RECORDS),
    ("kou3", s87_data_kou3.RECORDS),
    ("chiho", s87_data_chiho.RECORDS),
]


def generated_paths() -> set[str]:
    import json

    out: set[str] = set()
    for name in ("s84_facts_qa.json", "s85_facts_qa.json", "s86_facts_qa.json", "s87_facts_qa.json"):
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
    items = []
    for _name, records in CLUSTERS:
        for rec in records:
            u = rec["path"]
            items.append(f'<li><a href="{u}">{html.escape(title_of(u), quote=False)}</a></li>')
    for u in DATA_PATHS:
        items.append(f'<li><a href="{u}">{html.escape(title_of(u), quote=False)}</a></li>')
    return (
        HUB_START
        + '<section id="s87-hub-links"><h2>第87弾の追加ページ（英検利用・共通テスト利用・学部系統別・高3の時期別・地方オンライン・公開データ）</h2>'
        + '<p class="s58-island">英検利用と共通テスト利用、学部系統別の小論文・面接、高3の時期別戦略、'
          "地方からのオンライン受験と公開データ5本を追加しています。</p>"
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + HUB_END
    )


def chiho_block() -> str:
    items = []
    for rec in s87_data_chiho.RECORDS:
        u = rec["path"]
        items.append(f'<li><a href="{u}">{html.escape(title_of(u), quote=False)}</a></li>')
    return (
        CHIHO_START
        + '<section id="s87-chiho-links"><h2>地方からオンラインで難関大を目指す（第87弾）</h2>'
        + '<p class="s58-island">地方から東大・京大・早慶・国公立・MARCH・医学部・離島・進学校の8つの場面別に、'
          "オンラインで対策を組む手順をまとめています。</p>"
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + CHIHO_END
    )


REL = {
    "/study-guides/eigo-gaibu-kentei-nyushi/": [
        ("/eiken-riyou/", "英検利用入試の塾（早慶・GMARCH・関関同立）"),
        ("/data/eiken-2026/", "英検の級・CSEスコア・日程データ"),
    ],
    "/study-guides/eiken-jun1kyu/": [
        ("/eiken-riyou/", "英検利用入試の塾"),
        ("/eiken-riyou/jun1kyu-2kyu/", "英検準1級と2級のどちらを取るか"),
    ],
    "/study-guides/eiken-2kyu/": [
        ("/eiken-riyou/", "英検利用入試の塾"),
        ("/eiken-riyou/jun1kyu-2kyu/", "英検準1級と2級のどちらを取るか"),
    ],
    "/study-guides/kyotsu-riyo-nyushi/": [
        ("/kyotsu-riyou/", "共通テスト利用入試の塾（私大併願の設計）"),
        ("/data/kyotsu-test-2027/", "共通テスト 令和9年度 試験科目・時間・配点データ"),
    ],
    "/terms/kyotsu-riyo/": [
        ("/kyotsu-riyou/", "共通テスト利用入試の塾"),
        ("/data/kyotsu-test-2027/", "共通テスト 令和9年度 試験科目・時間・配点データ"),
    ],
    "/specialty/shoronbun/": [
        ("/shoronbun-gakubu/", "小論文・志望理由書・面接の学部系統別対策10選"),
    ],
    "/study-guides/shibou-riyusho/": [
        ("/shoronbun-gakubu/", "小論文・志望理由書・面接の学部系統別対策10選"),
    ],
    "/study-guides/mensetsu-taisaku/": [
        ("/shoronbun-gakubu/", "小論文・志望理由書・面接の学部系統別対策10選"),
    ],
    "/study-guides/chihou-online-strategy/": [
        ("/chiho-juku/todai-online/", "地方から東大を目指すオンライン戦略"),
        ("/chiho-juku/kyodai-online/", "地方から京大を目指すオンライン戦略"),
    ],
    "/daigaku-juken/ko3-natsu/": [
        ("/daigaku-juken/kou3-natsu-plan/", "高3の夏から受験勉強｜1週間の計画の立て方"),
        ("/daigaku-juken/kou3-natsu-eigo/", "高3の夏からの英語"),
    ],
    "/study-guides/kou3-aki-maniau/": [
        ("/daigaku-juken/kou3-aki-ketsui/", "高3の秋から受験勉強｜志望校と科目の絞り方"),
        ("/daigaku-juken/kou3-aki-kyotsu/", "高3の秋からの共通テスト"),
    ],
    "/pricing/": [
        ("/data/kuroda-pricing/", "黒田塾 料金データ｜月額5プランと単発・年間一括"),
    ],
}


def rel_block(links) -> str:
    a = "".join(
        f'<a href="{href}">{html.escape(label, quote=False)}</a>' for href, label in links
    )
    return (
        REL_START
        + f'<nav class="s87-rel" aria-label="関連する対策ページ"><p><strong>関連する対策ページ：</strong>{a}</p></nav>'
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
    apply("/chiho-juku/", lambda raw: replace_block(raw, CHIHO_START, CHIHO_END, chiho_block()))
    skipped = []
    for path, links in REL.items():
        if path in gen:
            skipped.append(path)
            continue
        apply(path, lambda raw, links=links: replace_block(raw, REL_START, REL_END, rel_block(links)))

    print(f"changed: {changed}" + (f" / skipped(generated): {skipped}" if skipped else ""))
    if args.check:
        print("s87 配線: PASS" if changed == 0 else "s87 配線: 未適用あり")
        return 1 if changed else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
