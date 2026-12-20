#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第90弾: 新設59ページ＋公開データ4ページのハブ配線と文脈リンク（冪等・--check あり）。

    python3 tools/s90_wire.py            # 適用
    python3 tools/s90_wire.py --check    # 未適用の確認のみ

1) /site-map/ に第90弾の追加ページ一覧（s90:hub-links）を入れる。
2) 既存の関連ページに、新しいハブ・データへの文脈リンク（s90:rel）を入れる。
s84〜s90 の生成ページは --check（生成物との完全一致）を守るため対象外。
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

import s90_generate as SG  # noqa: E402

HUB_START = "<!-- s90:hub-links:start -->"
HUB_END = "<!-- s90:hub-links:end -->"
REL_START = "<!-- s90:rel:start -->"
REL_END = "<!-- s90:rel:end -->"

DATA_PATHS = [
    ("/data/kansai-2027/", "関西大学 令和9年度 一般選抜 日程・方式・科目型データ"),
    ("/data/kwansei-2027/", "関西学院大学 令和9年度 一般選抜 日程・方式・共テ利用データ"),
    ("/data/doshisha-2027/", "同志社大学 令和9年度 一般選抜 配点・日程データ"),
    ("/data/ritsumeikan-2027/", "立命館大学 令和9年度 一般選抜 配点・方式データ"),
]


def generated_paths() -> set[str]:
    out: set[str] = set()
    for name in ("s84_facts_qa.json", "s85_facts_qa.json", "s86_facts_qa.json",
                 "s87_facts_qa.json", "s88_facts_qa.json", "s89_facts_qa.json", "s90_facts_qa.json"):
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
        + '<section id="s90-hub-links"><h2>第90弾の追加ページ（共通テスト大問別、産近甲龍、受験本番の過ごし方、社会人の再受験スケジュール、合格発表から入学手続き、関関同立4大学データ）</h2>'
        + '<p class="s58-island">共通テストの大問別の解き方、産近甲龍の科目別・大学別対策、受験本番の過ごし方、'
          "社会人・子育てしながらの再受験のスケジュール設計、合格発表から入学手続きまでの流れ、"
          "関関同立4大学（関西大学・関西学院大学・同志社大学・立命館大学）の令和9年度一般選抜データを追加しています。</p>"
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + HUB_END
    )


REL = {
    "/kyotsu/": [
        ("/kyotsu-daimon/", "共通テスト大問別の解き方"),
        ("/kyotsu-daimon/eigo-choubun/", "英語リーディングの長文"),
    ],
    "/study-guides/kyotsu-english-time/": [
        ("/kyotsu-daimon/eigo-choubun/", "共通テスト英語の長文読解"),
    ],
    "/study-guides/kyotsu-math-time/": [
        ("/kyotsu-daimon/math-baai/", "共通テスト数学の確率"),
        ("/kyotsu-daimon/", "共通テスト大問別の解き方"),
    ],
    "/study-guides/kyotsu-kokugo/": [
        ("/kyotsu-daimon/", "共通テスト大問別の解き方"),
    ],
    "/specialty/nitto-komasen/": [
        ("/sankinkoryu-taisaku/", "産近甲龍の入試対策"),
    ],
    "/specialty/konan/": [
        ("/sankinkoryu-taisaku/konan/", "甲南大学の入試対策"),
        ("/data/kwansei-2027/", "関西学院大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/ryukoku/": [
        ("/sankinkoryu-taisaku/ryukoku/", "龍谷大学の入試対策"),
        ("/data/doshisha-2027/", "同志社大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/kyoto-sangyo/": [
        ("/sankinkoryu-taisaku/kyoto-sangyo/", "京都産業大学の入試対策"),
        ("/data/ritsumeikan-2027/", "立命館大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/kansai/": [
        ("/data/kansai-2027/", "関西大学 令和9年度 一般選抜データ"),
        ("/specialty/kankandoritsu/", "関関同立の対策"),
    ],
    "/specialty/kwansei-gakuin/": [
        ("/data/kwansei-2027/", "関西学院大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/doshisha/": [
        ("/data/doshisha-2027/", "同志社大学 令和9年度 一般選抜データ"),
    ],
    "/specialty/ritsumeikan/": [
        ("/data/ritsumeikan-2027/", "立命館大学 令和9年度 一般選抜データ"),
    ],
    "/juku/chokuzen/": [
        ("/honban/", "大学受験本番の過ごし方"),
        ("/honban/mochimono/", "当日の持ち物リスト"),
    ],
    "/study-guides/taicho-suimin-mental/": [
        ("/honban/suimin/", "受験前日の睡眠"),
        ("/honban/kinchou/", "本番の緊張"),
    ],
    "/for-parents/": [
        ("/honban/oya-kotoba/", "本番前の親の声かけ"),
        ("/honban/", "大学受験本番の過ごし方"),
    ],
    "/study-guides/shakaijin-nyushi/": [
        ("/saijuken-schedule/", "社会人・子育てしながらの再受験"),
        ("/saijuken-schedule/shigoto-plan/", "働きながらの年間計画"),
    ],
    "/study-guides/saijuken-juku/": [
        ("/saijuken-schedule/", "社会人・子育てしながらの再受験"),
        ("/saijuken-schedule/shigoto-10jikan/", "週10時間の作り方"),
    ],
    "/terms/nyuugaku-tetsuzuki/": [
        ("/goukaku-tetsuzuki/", "合格発表から入学手続きまで"),
        ("/goukaku-tetsuzuki/tetsuzuki-nagare/", "入学手続きの流れ"),
    ],
    "/study-guides/gokaku-go-nyugaku-mae/": [
        ("/goukaku-tetsuzuki/", "合格発表から入学手続きまで"),
        ("/goukaku-tetsuzuki/hitorigurashi/", "合格後の一人暮らし準備"),
    ],
    "/data/": [
        ("/data/kansai-2027/", "関西大学 令和9年度 一般選抜データ"),
        ("/data/kwansei-2027/", "関西学院大学 令和9年度 一般選抜データ"),
        ("/data/doshisha-2027/", "同志社大学 令和9年度 一般選抜データ"),
        ("/data/ritsumeikan-2027/", "立命館大学 令和9年度 一般選抜データ"),
    ],
}


def rel_block(links) -> str:
    a = "".join(
        f'<a href="{href}">{html.escape(label, quote=False)}</a>' for href, label in links
    )
    return (
        REL_START
        + f'<nav class="s90-rel" aria-label="関連する対策ページ"><p><strong>関連する対策ページ：</strong>{a}</p></nav>'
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
        print("s90 配線: PASS" if changed == 0 else "s90 配線: 未適用あり")
        return 1 if changed else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
