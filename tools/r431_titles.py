#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r431: /specialty/ 大学別ページ・大学群ページの title を
「（大学名）完全対策なら黒田塾」型へ変更する（本人の追加指示）。

- 基本形: 「○○完全対策なら黒田塾」
- r430 で title を書き換えた主要20ページのみ、長さに余裕があるため
  r430 title の要点を「｜要点」として後ろに残す（「完全対策なら黒田塾」は崩さない）。
- 対象は大学本体ページと大学群の本体ページのみ。学部別ページ・科目別ページ・
  推薦ページ・都道府県ページ・地域ページ・「塾」ページ群（*-juku / *-online-juku）は対象外。
  例外: igakubu-juku は r429 で医学部の受けページとして扱ったため対象に含める。
- meta description は変更しない。
- 冪等。再実行時は新 title が既に設定されていればスキップする。

    python3 tools/r431_titles.py [--dry-run]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SPECIALTY = PUBLIC / "specialty"

UNIV_PAT = re.compile(r"^[^\s｜・、]+(大学|大学校|医科大学|歯科大学|薬科大学|医科大学校)$")
PAT_B = re.compile(r"^([^\s｜・、]+(?:大学|大学校|医科大学|歯科大学|薬科大学))の?対策$")


def first_seg(title: str) -> str:
    return title.split("｜")[0] if "｜" in title else title


def strip_suffix(seg: str) -> str:
    s = seg
    for suf in ["の受験対策", "の塾・黒田塾", "の塾", "対策の塾"]:
        if s.endswith(suf):
            s = s[: -len(suf)]
    return s


def read_title(slug: str) -> str:
    t = (SPECIALTY / slug / "index.html").read_text(encoding="utf-8")
    m = re.search(r"<title>([^<]*)</title>", t)
    assert m, slug
    return m.group(1)


# --- 対象の組み立て ------------------------------------------------------- #

def build_targets() -> dict[str, str]:
    """slug -> 表示名（大学名 / 群名）"""
    targets: dict[str, str] = {}
    for d in sorted(SPECIALTY.iterdir()):
        if not d.is_dir():
            continue
        slug = d.name
        title = read_title(slug)
        seg = first_seg(title)
        # パターンA: 第1セグメントが大学名（＋「の受験対策」「の塾」）
        base = strip_suffix(seg)
        if UNIV_PAT.match(base) and "学部" not in seg and "推薦" not in seg:
            targets[slug] = base
            continue
        # パターンB: 第1セグメントが「大学名＋対策」
        m = PAT_B.match(seg)
        if m and "学部" not in seg:
            targets[slug] = m.group(1)
            continue
        # パターンC: 変換済み（再実行時の冪等判定用）
        m = re.match(r"^(.+?)完全対策なら黒田塾", seg)
        if m and "学部" not in seg and "推薦" not in seg:
            targets[slug] = m.group(1)
            continue
    # 個別指定（タイトル形式が特殊な大学本体ページ）
    targets.update({
        "kokugakuin": "國學院大學",                      # 「國學院大學 学部の判断｜…」
        "icu": "ICU",                                     # 「ICUの方式｜…」（H1もICU表記）
        "kobe-gaidai": "神戸市外大",                       # 「神戸市外大｜…」（正式名ページと重複回避）
        "kanagawa-kenritsu-hoken-fukushi-daigaku": "神奈川県立保健福祉大学",  # 「…大学 配点データ」
        "shizuoka-bunka-geijutsu-daigaku": "静岡文化芸術大学",                # 「…大学 配点データ」
    })
    # 大学群の本体ページ
    targets.update({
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
    })
    return targets


# r430 で書き換えた主要20ページは要点を後ろに残す。
# sokei は基本形が11字で build の下限（12字）に届かないため要点を付ける。
TIER_A_POINTS = {
    "sokei": "学部別の配点と方式",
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


def main() -> None:
    dry = "--dry-run" in sys.argv
    targets = build_targets()
    print(f"targets: {len(targets)}")

    # サイト全体の既存タイトル（重複検査用）
    all_titles: dict[str, str] = {}
    for f in PUBLIC.rglob("*.html"):
        t = f.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>([^<]*)</title>", t)
        if m:
            all_titles[m.group(1)] = str(f.relative_to(PUBLIC))

    changes: list[tuple[str, str, str]] = []
    new_titles: dict[str, str] = {}
    for slug, name in sorted(targets.items()):
        new_title = f"{name}完全対策なら黒田塾"
        if slug in TIER_A_POINTS:
            new_title += f"｜{TIER_A_POINTS[slug]}"
        assert len(new_title) <= 32, (slug, len(new_title), new_title)
        assert "必ず合格" not in new_title and "合格保証" not in new_title
        if new_title in new_titles:
            raise AssertionError(f"dup new title: {new_title} ({new_titles[new_title]}, {slug})")
        new_titles[new_title] = slug
        if new_title in all_titles and not all_titles[new_title].startswith(
            f"specialty/{slug}/"
        ):
            raise AssertionError(
                f"title collision with other page: {new_title} vs {all_titles[new_title]}"
            )
        old_title = read_title(slug)
        if old_title == new_title:
            print(f"skip (already): {slug}")
            continue
        changes.append((slug, old_title, new_title))
        if not dry:
            p = SPECIALTY / slug / "index.html"
            t = p.read_text(encoding="utf-8")
            assert old_title in t, slug
            t = t.replace(old_title, new_title)
            p.write_text(t, encoding="utf-8")

    print(f"changes: {len(changes)}")
    for slug, old, new in changes:
        print(f"{slug} :: {old} -> {new}")


if __name__ == "__main__":
    main()
