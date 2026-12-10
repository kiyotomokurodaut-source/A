#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第70弾（2026-12-11）: 検索結果・AI回答での「見え方」の欠陥を0にする。

    python3 tools/s70_serp_polish.py           # 適用（冪等）
    python3 tools/s70_serp_polish.py --check   # 書かずに適用状況だけ確認（未適用があれば exit 1）

直すのは3種類の「欠陥」だけで、語の入れ替えや本文の書き換えはしない。

1. aio #80（主要集客ページの説明文に行動喚起がない）が `/online-tutoring/` の1ページだけ残っていた。
   d122 が説明文を小中高向けに書き換えた際、末尾が「体験授業は1時間3,000円です。」で終わり、
   相談への動き（無料相談45分）が抜けていた。事実（学年・全回担当・入塾金なし・授業のみ月額30,000円）は
   d122 のままに、末尾だけ「45分の無料相談で次の7日を決めます。」に置き換える（120字以内）。
2. deep #122: `/specialty/keio-suisen/` の説明文が122字で、SERPで切れる。意味を変えずに120字以内へ。
3. deep #121: 題名の表示幅が66を超え、SERPで末尾（「｜黒田塾」など）が切れる4ページを66以内に収める。
   先頭の主題語（塾がない・田舎／共通テスト あと1ヶ月／駅名＋大学受験）は動かさない。

title を変える4ページは、<title> と og:title・twitter:title・JSON-LD の name を同じ文字列で揃える
（第66弾で見つかった「head と JSON-LD の食い違い」を再発させないため、ファイル内の同一文字列を全て置換する）。
本文・H1・料金・合格実績・方針・更新日（last-modified / dateModified）は触っていない。

適用順: Muse 側の生成ツール（r80_pages・r50_guides・r103_kyotsu_final_cluster・d122_online_juku など）が
題名・説明文を書き戻すことがあるため、このスクリプトはそれらより後に実行する。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

# ---------------------------------------------------------------- 1. 説明文（行動喚起）
ONT_OLD = (
    "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と学校の補習を、"
    "東大卒の塾長が1対1で全回担当します。入塾金なし、授業のみ月額30,000円（税込・週1回）から。"
    "体験授業は1時間3,000円です。"
)
ONT_NEW = (
    "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と学校の補習を、"
    "東大卒の塾長が1対1で全回担当します。入塾金なし、授業のみ月額30,000円（税込・週1回）から。"
    "45分の無料相談で次の7日を決めます。"
)

# ---------------------------------------------------------------- 2. 説明文（120字以内）
KEIO_OLD = (
    "慶應義塾大学の総合型選抜は、法学部のFIT入試、総合政策・環境情報学部（SFC）のAO入試、"
    "文学部の自主応募制による推薦入試など、学部ごとに名称と選考が異なります。"
    "黒田塾は、方式に合わせた書類・論述・面接対策を代表が一人で担当する個別指導です。"
)
KEIO_NEW = (
    "慶應義塾大学の総合型選抜は、法学部のFIT入試、総合政策・環境情報学部（SFC）のAO入試、"
    "文学部の自主応募制による推薦入試など、学部ごとに名称と選考が異なります。"
    "黒田塾は方式に合わせた書類・論述・面接対策を代表が一人で担当します。"
)

# ---------------------------------------------------------------- 3. 題名（表示幅 ≤66）
TITLES = [
    (
        "chiho-juku/index.html",
        "近くに塾がない・田舎で塾が少ない人のオンライン塾｜東大卒が全回担当｜黒田塾",  # 74
        "近くに塾がない・田舎の人のオンライン塾｜東大卒が全回担当｜黒田塾",  # 64
    ),
    (
        "study-guides/kyotsu-1month-left/index.html",
        "共通テスト あと1ヶ月 やること｜優先順位と「やめること」の決め方｜黒田塾",  # 71
        "共通テスト あと1ヶ月｜やることと「やめること」の決め方｜黒田塾",  # 62
    ),
    (
        "specialty/ochanomizu-eki/index.html",
        "御茶ノ水駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",  # 68
        "御茶ノ水駅周辺の大学受験に強い黒田塾｜東大卒のオンライン指導",  # 60
    ),
    (
        "specialty/edogawabashi/index.html",
        "江戸川橋駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",  # 68
        "江戸川橋駅周辺の大学受験に強い黒田塾｜東大卒のオンライン指導",  # 60
    ),
]

SEP = "|||"  # 1ファイル内の複数の置換をまとめて扱うための区切り（HTMLに出現しない）

# d122_online_juku.py は /online-tutoring/ の説明文を HUB_DESC で持ち、定義と違えば書き戻す。
# 説明文の正本をこのスクリプトに寄せるため、生成元の定数も同じ末尾に揃える（d122 --check を緑に保つ）。
D122_TOOL = ROOT / "tools" / "d122_online_juku.py"
D122_OLD_TAIL = "体験授業は1時間3,000円です。"
D122_NEW_TAIL = "45分の無料相談で次の7日を決めます。"


def display_width(text: str) -> int:
    """SERPでの表示幅（全角=2・半角=1）。deep_audit_r32 と同じ定義。"""
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def build_jobs() -> list[tuple[str, list[tuple[str, str, str]]]]:
    jobs: list[tuple[str, list[tuple[str, str, str]]]] = [
        ("online-tutoring/index.html", [(ONT_OLD, ONT_NEW, "説明文に無料相談45分")]),
        ("specialty/keio-suisen/index.html", [(KEIO_OLD, KEIO_NEW, "説明文を120字以内")]),
    ]
    for rel, old, new in TITLES:
        jobs.append((rel, [(old, new, "題名の表示幅")]))
    return jobs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    pending: list[str] = []
    applied: list[str] = []
    missing: list[str] = []
    problems: list[str] = []

    # 置換後の文字列が監査の基準を満たすかを先に確かめる（満たさないまま書かない）
    if len(ONT_NEW) > 120:
        problems.append(f"/online-tutoring/ 説明文が{len(ONT_NEW)}字（120字以内にする）")
    if len(KEIO_NEW) > 120:
        problems.append(f"/specialty/keio-suisen/ 説明文が{len(KEIO_NEW)}字（120字以内にする）")
    for rel, old, new in TITLES:
        if display_width(new) > 66:
            problems.append(f"/{rel.replace('index.html', '')} の題名幅{display_width(new)}（66以内）")
    if problems:
        for p in problems:
            print(f"NG: {p}")
        return 2

    # 生成元（d122）の定数も同じ説明文に揃える
    if D122_TOOL.exists():
        src = D122_TOOL.read_text(encoding="utf-8")
        if D122_OLD_TAIL in src:
            (pending if args.check else applied).append("tools/d122_online_juku.py: HUB_DESC の末尾")
            if not args.check:
                D122_TOOL.write_text(src.replace(D122_OLD_TAIL, D122_NEW_TAIL), encoding="utf-8")
        elif D122_NEW_TAIL not in src:
            pending.append("tools/d122_online_juku.py: HUB_DESC の末尾（対象文字列が見つからない）")

    for rel, edits in build_jobs():
        path = PUBLIC / rel
        if not path.exists():
            missing.append(rel)
            continue
        html = path.read_text(encoding="utf-8")
        original = html
        for old, new, label in edits:
            n = html.count(old)
            if n == 0:
                if new in html:
                    continue  # 適用済み
                pending.append(f"{rel}: {label}（対象文字列が見つからない）")
                continue
            html = html.replace(old, new)
            (pending if args.check else applied).append(f"{rel}: {label} x{n}")
        if html != original and not args.check:
            path.write_text(html, encoding="utf-8")

    for row in applied:
        print(f"  {row}")
    for row in pending:
        print(f"  未適用 {row}")
    for row in missing:
        print(f"  ページなし {row}")

    if args.check:
        print(f"s70 serp-polish: 未適用 {len(pending)}件 / ページなし {len(missing)}件")
        return 1 if (pending or missing) else 0
    print(f"s70 serp-polish: 適用 {len(applied)}件 / 未適用 {len(pending)}件")
    return 1 if pending or missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
