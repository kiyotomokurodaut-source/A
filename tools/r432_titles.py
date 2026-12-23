#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r432: タイトル型の確定（本人の2026-12-23 13:17指示）。

- 個別大学ページ: 「（大学名）対策なら黒田塾」
  （r431 で「完全対策なら」型にした /specialty/ の大学本体ページ185件が対象。
   主要ページは r431 で付けた要点を「｜要点」として後ろに残す）
- 大学群ページ: 「（群名）完全対策なら黒田塾」を維持・統一
  （産近甲龍 sankinkoryu・東京一科 tokyo-ichi-juku は r431 未実施のため今回揃える）
- 医科系の単科大学（r431 で対象外だった6件）も個別大学として今回揃える:
  boei-ika / jichi-ika / jikei-igaku / sangyo-ika / tokyo-ika / showa-igaku
- /online-juku/ の大学・大学群11ページも同じ型に揃える
  （個別=対策なら、群=完全対策なら。/specialty/ 側と完全重複する場合は
   後段の要点で差をつける）。写真の march は H1 の先頭も型に合わせる。
- title は build の制約 12〜42字。主要ページ以外で 12字に届かない場合は
  「｜東大卒塾長が直接指導」を付ける（サイト内の従来表現・事実の範囲）。
- meta description は変更しない。冪等。

    python3 tools/r432_titles.py [--dry-run]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SPECIALTY = PUBLIC / "specialty"
ONLINE = PUBLIC / "online-juku"

TITLE_MIN, TITLE_MAX = 12, 42

# 大学群ページ（完全対策なら を維持・統一）
GROUPS = {
    "march": "MARCH",
    "kankandoritsu": "関関同立",
    "kyutei": "旧帝大",
    "sokei": "早慶",
    "seisei-meigaku": "成成明学獨國武",
    "nitto-komasen": "日東駒専",
    "daitoa-teikoku": "大東亜帝国",
    "kinoka-senko": "金岡千広",
    "joshi": "女子大",
    "igakubu-juku": "医学部",
    "kokkouritsu": "国公立大学",
    "sankinkoryu": "産近甲龍",        # r431 未実施 → 今回揃える
    "tokyo-ichi-juku": "東京一科",    # r431 対象外（塾ページ扱い）→ 群ハブとして今回揃える
}

# r431 で「完全対策なら」型にした個別大学のうち、要点を残す主要ページ
TIER_A_POINTS = {
    "todai": "配点の逆算と科目の優先順位",
    "kyodai": "学部別の配点と記述で決める",
    "waseda": "学部の配点と方式の選び方",
    "keio": "小論文と学部別の配点",
    "meiji": "英語の比重と学部別の配点",
    "rikkyo": "英語スコアと2科目の仕上げ",
    "aoyama-gakuin": "2つの日程の違いと配点",
    "chuo": "配点は学部と方式で決まる",
    "hosei": "A方式・T日程と外部試験",
    "gakushuin": "3方式の違いと科目の配点",
    "sophia": "英語配点100〜200点とTEAP",
    "doshisha": "文系500点・英語200点",
    "ritsumeikan": "全学統一320点の配点",
    "kansai": "450点中の英語配点で決める",
    "kwansei-gakuin": "傾斜と均等、2つの配点型",
    "chiba": "二次900点・全1,375点の配点",
    "tsukuba": "2方式で違う配点の読み方",
    "hitotsubashi": "二次700〜820点の配点",
    "hokudai": "文系315点・個別450点",
    "tohoku": "文系4学部で違う配点",
}

# 医科系単科大学（個別大学として今回追加）
MEDICAL_UNIV = {
    "boei-ika": "防衛医科大学校",
    "jichi-ika": "自治医科大学",
    "jikei-igaku": "東京慈恵会医科大学",
    "sangyo-ika": "産業医科大学",
    "tokyo-ika": "東京医科大学",
    "showa-igaku": "昭和医科大学",
}

SHORT_SUFFIX = "東大卒塾長が直接指導"


def read_title(base: Path, slug: str) -> str:
    t = (base / slug / "index.html").read_text(encoding="utf-8")
    m = re.search(r"<title>([^<]*)</title>", t)
    assert m, slug
    return m.group(1)


def build_specialty_targets() -> dict[str, str]:
    """slug -> 新title（/specialty/）"""
    targets: dict[str, str] = {}
    # r431 で「完全対策なら」型になっているページを走査して振り分ける
    for d in sorted(SPECIALTY.iterdir()):
        if not d.is_dir():
            continue
        slug = d.name
        title = read_title(SPECIALTY, slug)
        m = re.match(r"^(.+?)完全対策なら黒田塾", title)
        if not m:
            continue
        name = m.group(1)
        if slug in GROUPS:
            assert name == GROUPS[slug], (slug, name)
            targets[slug] = title  # 群は現行（完全対策なら）を維持
            continue
        # 個別大学: 完全対策なら → 対策なら
        new = f"{name}対策なら黒田塾"
        if slug in TIER_A_POINTS:
            new += f"｜{TIER_A_POINTS[slug]}"
        elif len(new) < TITLE_MIN:
            new += f"｜{SHORT_SUFFIX}"
        targets[slug] = new
    # 群で r431 未実施の2件を揃える
    targets["sankinkoryu"] = "産近甲龍完全対策なら黒田塾"
    targets["tokyo-ichi-juku"] = "東京一科完全対策なら黒田塾"
    # 医科系単科大学
    for slug, name in MEDICAL_UNIV.items():
        targets[slug] = f"{name}対策なら黒田塾"
    return targets


# /online-juku/ の11ページ（slug -> 新title）
ONLINE_TARGETS = {
    "march": "MARCH完全対策なら黒田塾｜オンライン塾で5大学の配点から決める",
    "todai": "東京大学対策なら黒田塾｜オンライン塾で東大を目指す",
    "kyodai": "京都大学対策なら黒田塾｜オンライン塾で京大を目指す",
    "sokei": "早慶完全対策なら黒田塾｜オンライン塾で学部別の配点で選ぶ",
    "kankandoritsu": "関関同立完全対策なら黒田塾｜オンライン塾で4大学の方式と配点",
    "kyutei": "旧帝大完全対策なら黒田塾｜オンライン塾で大学ごとの配点と二次",
    "nittokomasen": "日東駒専完全対策なら黒田塾｜オンライン塾で4大学の方式と配点",
    "seiseimeigaku": "成成明学獨國武完全対策なら黒田塾｜オンライン塾で6大学の科目と配点",
    "kokkoritsu": "国公立大学完全対策なら黒田塾｜オンライン塾で共通テストと二次の計画",
    "igakubu": "医学部完全対策なら黒田塾｜オンライン塾・二次試験の理科は除きます",
    "ichibashi-titech": "一橋大学・東京科学大学対策なら黒田塾｜オンライン塾で記述と数学",
}


def apply(base: Path, slug: str, new_title: str, changes: list, dry: bool) -> None:
    old_title = read_title(base, slug)
    if old_title == new_title:
        print(f"skip (already): {base.name}/{slug}")
        return
    assert TITLE_MIN <= len(new_title) <= TITLE_MAX, (slug, len(new_title), new_title)
    assert "必ず合格" not in new_title and "合格保証" not in new_title
    changes.append((f"{base.name}/{slug}", old_title, new_title))
    if not dry:
        p = base / slug / "index.html"
        t = p.read_text(encoding="utf-8")
        assert old_title in t, slug
        t = t.replace(old_title, new_title)
        p.write_text(t, encoding="utf-8")


def main() -> None:
    dry = "--dry-run" in sys.argv
    changes: list[tuple[str, str, str]] = []

    spec = build_specialty_targets()
    print(f"specialty targets: {len(spec)}")
    # サイト全体の既存タイトル（重複検査用）
    all_titles: dict[str, str] = {}
    for f in PUBLIC.rglob("*.html"):
        t = f.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>([^<]*)</title>", t)
        if m:
            all_titles[m.group(1)] = str(f.relative_to(PUBLIC))

    new_titles: dict[str, str] = {}
    for slug, new in sorted(spec.items()):
        if new in new_titles:
            raise AssertionError(f"dup new title: {new}")
        new_titles[new] = f"specialty/{slug}"
        if new in all_titles and all_titles[new] != f"specialty/{slug}/index.html":
            raise AssertionError(f"collision: {new} vs {all_titles[new]}")
    for slug, new in sorted(ONLINE_TARGETS.items()):
        if new in new_titles:
            raise AssertionError(f"dup new title: {new}")
        new_titles[new] = f"online-juku/{slug}"
        if new in all_titles and all_titles[new] != f"online-juku/{slug}/index.html":
            raise AssertionError(f"collision: {new} vs {all_titles[new]}")

    for slug, new in sorted(spec.items()):
        apply(SPECIALTY, slug, new, changes, dry)
    for slug, new in sorted(ONLINE_TARGETS.items()):
        apply(ONLINE, slug, new, changes, dry)

    # 写真の march は H1 先頭も型に合わせる
    if not dry:
        p = ONLINE / "march" / "index.html"
        t = p.read_text(encoding="utf-8")
        old_h1 = "オンライン塾でMARCHを目指す。5大学の形式差から、頼む範囲を決める。"
        new_h1 = "MARCH完全対策なら黒田塾。5大学の形式差から、頼む範囲を決める。"
        if old_h1 in t:
            t = t.replace(old_h1, new_h1)
            p.write_text(t, encoding="utf-8")
            changes.append(("online-juku/march (H1)", old_h1, new_h1))

    print(f"changes: {len(changes)}")
    for slug, old, new in changes:
        print(f"{slug} :: {old} -> {new}")


if __name__ == "__main__":
    main()
