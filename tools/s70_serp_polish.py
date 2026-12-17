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
# 2026-12-15 統合時: origin 側の r208（12/12）が説明文を「累計指導50名以上」入りの129字版へ
# 書き換えていたため、その文面を起点にする（Museの新しい訴求は残す）。
ONT_OLD = (
    "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と学校の補習を、"
    "東大教育学部卒の塾長が1対1で全回担当します。累計指導50名以上、合格先は東大・慶應・医学部・難関中学など。"
    "入塾金なし、授業のみ月額30,000円（税込・週1回）から。"
)
ONT_NEW = (
    "オンライン塾の選び方と料金。中学受験から大学受験・補習まで、東大文科二類入学・教育学部卒の塾長が全回担当します。"
    "指導実績50人以上、月額24,000円〜（税込）、45分の無料相談はオンラインで。"
)
# 第80弾（2026-12-17）: 第79弾の勝負ページ組み直しで /online-tutoring/ の説明文が現行の文面に
# なったため、ONT_NEW を現行正本に合わせた（45分の無料相談を含む97字）。ONT_OLD は履歴として残す。
# 2026-12-11 時点の旧文面（origin 側で既に r208 版へ置き換わっている場合の保険）
ONT_OLD_R70 = (
    "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と学校の補習を、"
    "東大卒の塾長が1対1で全回担当します。入塾金なし、授業のみ月額30,000円（税込・週1回）から。"
    "体験授業は1時間3,000円です。"
)

# ---------------------------------------------------------------- 2. 説明文（120字以内）
# 2026-12-15 統合時: origin 側の r208（12/12）が題名・説明文を「東大卒」入りへ書き換えていた。
# meta は 126字（東大卒あり）、og/twitter/JSON-LD は 123字（東大卒なし）と食い違っていたため、
# 「東大卒」を残した 118字の1文に揃える。
KEIO_OLD = (
    "慶應義塾大学の総合型選抜は、法学部のFIT入試、総合政策・環境情報学部（SFC）のAO入試、"
    "文学部の自主応募制による推薦入試など、学部ごとに名称と選考が異なります。"
    "黒田塾は、方式に合わせた書類・論述・面接対策を代表が一人で担当する個別指導です。"
)
KEIO_OLD_META = (
    "慶應義塾大学の総合型選抜は、法学部のFIT入試、総合政策・環境情報学部（SFC）のAO入試、"
    "文学部の自主応募制による推薦入試など、学部ごとに名称と選考が異なります。"
    "黒田塾は、方式に合わせた書類・論述・面接対策を東大卒の代表が一人で担当する個別指導です。"
)
KEIO_NEW = (
    "慶應義塾大学の総合型選抜は、法学部のFIT入試、総合政策・環境情報学部（SFC）のAO入試、"
    "文学部の自主応募制による推薦入試など、学部ごとに名称と選考が異なります。"
    "黒田塾は、方式に合わせた書類・論述・面接対策を東大卒の代表が担当します。"
)

# ---------------------------------------------------------------- 3. 題名（表示幅 ≤66）
TITLES = [
    (
        "chiho-juku/index.html",
        "近くに塾がない・田舎で塾が少ない人のオンライン塾｜東大卒が全回担当｜黒田塾",  # 74
        "近くに塾がない・田舎の人のオンライン塾｜東大卒が全回担当｜黒田塾",  # 64
    ),
    # 2026-12-15 統合時: `/study-guides/kyotsu-1month-left/` は origin 側の r233（12/12 23:57）が
    # 「共通テストまで1ヶ月でやること｜優先順位を東大卒が組み立て」（幅57）へ改題済み。
    # Museの新しい見出しを巻き戻さないため、この1件は対象から外した（幅は基準内）。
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
        ("online-tutoring/index.html", [(ONT_OLD_R70, ONT_NEW, "説明文に無料相談45分（旧文面・任意）")]),
        ("specialty/keio-suisen/index.html", [(KEIO_OLD, KEIO_NEW, "説明文を120字以内")]),
        ("specialty/keio-suisen/index.html", [(KEIO_OLD_META, KEIO_NEW, "説明文を120字以内（meta）")]),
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
        if ONT_NEW not in src:
            i = src.index("HUB_DESC = (")
            j = src.index(")\n", i) + 1
            src2 = src[:i] + 'HUB_DESC = ("' + ONT_NEW + '")' + src[j:]
            if args.check:
                pending.append("tools/d122_online_juku.py: HUB_DESC")
            else:
                D122_TOOL.write_text(src2, encoding="utf-8")
                applied.append("tools/d122_online_juku.py: HUB_DESC")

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
                if new in html or "任意" in label:
                    continue  # 適用済み、または別の文面で既に置換済み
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
