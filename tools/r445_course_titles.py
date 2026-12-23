#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r445: /online-juku/ の大学・大学群11ページを「合格コース」型タイトルに変更
（本人の2026-12-23 17:14指示「MARCH合格コースみたいな感じにしないと客がこない」）。

- 対象は /online-juku/ の大学・大学群11ページのみ。
  /specialty/ 側は r432 の型（個別=「対策なら黒田塾」、群=「完全対策なら黒田塾」）のまま対象外。
- title は「○○合格コース」を前半に置き、後段に提供形態
  （オンライン個別指導・黒田塾）を付ける。他社の固有表現（「逆算合格コース」等）は使わない。
- H1 も先頭を「○○合格コース。」に揃える（引用ブロック等、H1文字列の出現箇所は一括置換）。
- description（meta / og / JSON-LD 内の同一文字列）もコース型に差し替える。
  料金は /pricing/ の確定額と矛盾させない（言及する場合は 面談のみ月額20,000円〜 の範囲）。
  医学部は「二次試験の理科は除きます」、東京科学大学も理科除外の注記を維持する。
- 「必ず合格」「合格保証」等の保証文言は入れない。
- title は build の制約 12〜42字、description は 60〜130字。冪等。

    python3 tools/r445_course_titles.py [--dry-run]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ONLINE = PUBLIC / "online-juku"

TITLE_MIN, TITLE_MAX = 12, 42
DESC_MIN, DESC_MAX = 60, 130

# slug -> (新title, 新H1, 新description)
TARGETS = {
    "todai": (
        "東京大学合格コース｜オンライン個別指導・黒田塾",
        "東京大学合格コース。東大卒の代表が、答案と週次計画を直接見るオンライン個別指導。",
        "東京大学合格コース（オンライン個別指導）。東大文科二類に入学し教育学部を卒業した代表が全回担当し、科目の時間配分・答案添削・週次計画を設計します。入塾金なし、45分の無料相談。",
    ),
    "kyodai": (
        "京都大学合格コース｜オンライン個別指導・黒田塾",
        "京都大学合格コース。学部ごとの配点と記述答案から、頼む範囲を1つに絞るオンライン個別指導。",
        "京都大学合格コース（オンライン個別指導）。東大文科二類入学・教育学部卒の塾長が全回担当し、学部ごとの配点から科目の時間配分と記述答案の添削を設計します。入塾金なし、45分の無料相談。",
    ),
    "ichibashi-titech": (
        "一橋大学・東京科学大学合格コース｜オンライン個別指導・黒田塾",
        "一橋大学・東京科学大学合格コース。記述と数学の答案から、伸ばす順番を決めるオンライン個別指導。",
        "一橋大学・東京科学大学合格コース（オンライン個別指導）。東大教育学部卒の塾長が、一橋の記述対策と東京科学大の英語・数学を担当します。東京科学大の二次試験の理科は除きます。45分の無料相談。",
    ),
    "sokei": (
        "早慶合格コース｜オンライン個別指導・黒田塾",
        "早慶合格コース。学部ごとの配点で選ぶ、オンライン個別指導。",
        "早慶合格コース（オンライン個別指導）。早稲田・慶應の合格実績があり、東大教育学部卒の代表が全回担当。学部ごとの配点から計画と答案添削を設計します。入塾金なし・月額20,000円〜、45分の無料相談。",
    ),
    "march": (
        "MARCH合格コース｜オンライン個別指導・黒田塾",
        "MARCH合格コース。5大学の形式差から、頼む範囲を決めるオンライン個別指導。",
        "MARCH合格コース（オンライン個別指導）。明治・青山学院・立教・中央・法政の配点から頼む範囲を1つに絞り、東大文科二類入学・教育学部卒の代表が答案添削まで全回担当。入塾金なし、45分の無料相談。",
    ),
    "kankandoritsu": (
        "関関同立合格コース｜オンライン個別指導・黒田塾",
        "関関同立合格コース。4大学で違う方式と配点から、受ける科目と順番を決めるオンライン個別指導。",
        "関関同立合格コース（オンライン個別指導）。関西・関西学院・同志社・立命館の方式と配点の違いに合わせて、東大教育学部卒の塾長が計画と答案添削を全回担当します。入塾金なし、45分の無料相談。",
    ),
    "nittokomasen": (
        "日東駒専合格コース｜オンライン個別指導・黒田塾",
        "日東駒専合格コース。4大学の方式と配点を確認し、英語と選択科目を仕上げるオンライン個別指導。",
        "日東駒専合格コース（オンライン個別指導）。日本・東洋・駒澤・専修の学部ごとの方式と配点に合わせて、東大教育学部卒の塾長が英語・国語・選択科目の計画と答案添削を全回担当します。45分の無料相談。",
    ),
    "seiseimeigaku": (
        "成成明学獨國武合格コース｜オンライン個別指導・黒田塾",
        "成成明学獨國武合格コース。6大学の科目と配点の違いから、受ける科目をしぼるオンライン個別指導。",
        "成成明学獨國武合格コース（オンライン個別指導）。成蹊・成城・明治学院・獨協・國學院・武蔵の科目・配点の違いに合わせて、東大教育学部卒の塾長が計画と答案添削を担当します。45分の無料相談。",
    ),
    "kyutei": (
        "旧帝大合格コース｜オンライン個別指導・黒田塾",
        "旧帝大合格コース。大学ごとに違う配点と二次試験の形式から、計画を組み直すオンライン個別指導。",
        "旧帝大合格コース（オンライン個別指導）。東大教育学部卒の塾長が全回担当し、北海道・東北・名古屋・大阪・九州の大学ごとの配点と二次試験の記述答案から科目の時間配分を決めます。入塾金なし、45分の無料相談。",
    ),
    "igakubu": (
        "医学部合格コース｜オンライン個別指導・黒田塾（二次試験の理科は除きます）",
        "医学部合格コース。英語・数学・面接と計画を担当し、二次試験の理科は学校・予備校と分担するオンライン個別指導。",
        "医学部合格コース（オンライン個別指導）。英語・数学・国語・小論文・面接・共通テストに対応し、東大教育学部卒の塾長が全回担当します。ただし、二次試験の理科は除きます。45分の無料相談。",
    ),
    "kokkoritsu": (
        "国公立大学合格コース｜オンライン個別指導・黒田塾",
        "国公立大学合格コース。共通テストと二次試験の配点から、科目の時間配分を決めるオンライン個別指導。",
        "国公立大学合格コース（オンライン個別指導）。共通テストと二次試験の配点比率を大学・学部ごとに確認し、東大教育学部卒の塾長が記述答案と週の計画を全回担当します。入塾金なし、45分の無料相談。",
    ),
}


def read_first(pattern: str, t: str, slug: str) -> str:
    m = re.search(pattern, t)
    assert m, (slug, pattern)
    return m.group(1)


def main() -> None:
    dry = "--dry-run" in sys.argv
    changes: list[tuple[str, str, str, str]] = []  # (slug, kind, old, new)

    # サイト全体の既存タイトル（重複検査用）
    all_titles: dict[str, str] = {}
    for f in PUBLIC.rglob("*.html"):
        t = f.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>([^<]*)</title>", t)
        if m:
            all_titles[m.group(1)] = str(f.relative_to(PUBLIC))

    new_titles = [v[0] for v in TARGETS.values()]
    assert len(set(new_titles)) == len(new_titles), "new titles duplicate each other"
    for slug, (new_title, _h1, _desc) in TARGETS.items():
        assert TITLE_MIN <= len(new_title) <= TITLE_MAX, (slug, len(new_title), new_title)
        assert "合格コース" in new_title.split("｜")[0], (slug, new_title)
        assert "必ず合格" not in new_title and "合格保証" not in new_title
        if new_title in all_titles and all_titles[new_title] != f"online-juku/{slug}/index.html":
            raise AssertionError(f"collision: {new_title} vs {all_titles[new_title]}")

    for slug, (new_title, new_h1, new_desc) in TARGETS.items():
        assert DESC_MIN <= len(new_desc) <= DESC_MAX, (slug, len(new_desc), new_desc)
        assert "必ず合格" not in new_desc and "合格保証" not in new_desc
        assert "必ず合格" not in new_h1 and "合格保証" not in new_h1
        p = ONLINE / slug / "index.html"
        t = p.read_text(encoding="utf-8")
        old_title = read_first(r"<title>([^<]*)</title>", t, slug)
        old_h1 = read_first(r"<h1[^>]*>([^<]*)</h1>", t, slug)
        old_meta = read_first(r'<meta content="([^"]*)" name="description"/>', t, slug)
        old_og = read_first(r'<meta content="([^"]*)" property="og:description"/>', t, slug)
        if old_title == new_title and old_h1 == new_h1 and old_meta == new_desc and old_og == new_desc:
            print(f"skip (already): online-juku/{slug}")
            continue
        changes.append((slug, "title", old_title, new_title))
        changes.append((slug, "h1", old_h1, new_h1))
        changes.append((slug, "description(meta)", old_meta, new_desc))
        if old_og != old_meta:
            changes.append((slug, "description(og)", old_og, new_desc))
        if not dry:
            # 出現箇所はすべて一括置換（title/og/JSON-LD、H1/引用ブロック、meta/og/JSON-LD）
            t = t.replace(old_title, new_title)
            t = t.replace(old_h1, new_h1)
            t = t.replace(old_meta, new_desc)
            t = t.replace(old_og, new_desc)
            p.write_text(t, encoding="utf-8")

    print(f"pages changed: {len({c[0] for c in changes})}, replacements: {len(changes)}")
    for slug, kind, old, new in changes:
        print(f"{slug} [{kind}] :: {old} -> {new}")


if __name__ == "__main__":
    main()
