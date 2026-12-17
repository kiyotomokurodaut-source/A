#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第80弾（2026-12-17）: 技術監査で見つかった欠陥を直す（冪等）。

    python3 tools/s80_tech_fix.py           # 適用
    python3 tools/s80_tech_fix.py --check   # 書かずに未適用だけ数える（exit 1）

直すもの
  1. 空セル
     a. 見出し行（1行目）の空 <th> → 「項目」
     b. 1列目の空セルで、上の行の同じ列が埋まっているもの → 上のセルに rowspan を付けて統合
     c. 「合計」行の空セル → 「—」（その行に当てはまらない欄）
     d. 記入式の表（本文が「空欄を埋め」「記入」と案内している表）の空セル → 「（　）」
  2. 題名の主語（｜より前）が同じページ組の差別化。
     勝負ページは触らず、別名ページ（-juku 等）の主語に略称を足して検索語を分ける。
  3. /about/ の編集方針に、一次情報の時点・指導対象外・利益相反を追記。
  4. build.py の robots.txt にクエリパラメータの Disallow（utm_/source/topic）を追加。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

TABLE_RE = re.compile(r"<table\b[^>]*>.*?</table>", re.S | re.I)
ROW_RE = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S | re.I)
CELL_RE = re.compile(r"<(td|th)((?:\s[^>]*)?)>(.*?)</\1>", re.S | re.I)

FILL = "（　）"
NA = "—"
CORNER = "項目"


def text_of(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html).replace("&nbsp;", " ").replace("\u3000", " ").strip()


def col_span(attrs: str) -> int:
    m = re.search(r'colspan="(\d+)"', attrs)
    return int(m.group(1)) if m else 1


def is_empty(body: str) -> bool:
    if re.search(r"<(img|picture|svg|br)\b", body, re.I):
        return False
    return not text_of(body)


def worksheet_table(table_html: str, context: str = "") -> bool:
    """記入式（空欄を埋める・書き写す）表かどうか。表の直前の本文も見る。"""
    blob = context + table_html
    return any(k in blob for k in ("空欄を埋め", "記入", "書き写して"))


def fix_table(table_html: str, context: str = "") -> tuple[str, int]:
    """1つの表の空セルを直す。戻り値: (新しい表, 直したセル数)。"""
    if "<table" in table_html[table_html.lower().find("<table") + 6:].lower():
        return table_html, 0  # 入れ子の表は触らない

    rows = []
    for rm in ROW_RE.finditer(table_html):
        cells = []
        for cm in CELL_RE.finditer(rm.group(0)):
            cells.append({
                "tag": cm.group(1).lower(),
                "attrs": cm.group(2),
                "body": cm.group(3),
                "start": rm.start() + cm.start(),
                "end": rm.start() + cm.end(),
            })
        # 行内の位置（colspan を考慮した開始列）
        col = 0
        for c in cells:
            c["col"] = col
            col += col_span(c["attrs"])
        rows.append({"start": rm.start(), "end": rm.end(), "html": rm.group(0), "cells": cells})

    if not rows:
        return table_html, 0

    edits: list[tuple[int, int, str]] = []
    fixed = 0
    ws = worksheet_table(table_html, context)
    anchor: dict | None = None  # 1列目の縦結合の起点セル

    for ri, row in enumerate(rows):
        is_header = (ri == 0)
        first_text = text_of(row["cells"][0]["body"]) if row["cells"] else ""
        is_total = first_text.startswith("合計")

        # a. 見出し行の空セル（左上の角）
        if is_header:
            for c in row["cells"]:
                if c["col"] == 0 and is_empty(c["body"]):
                    edits.append((c["start"], c["end"],
                                  f'<{c["tag"]}{c["attrs"]}>{CORNER}</{c["tag"]}>'))
                    fixed += 1
                    c["body"] = CORNER
            continue

        for c in row["cells"]:
            if not is_empty(c["body"]):
                if c["col"] == 0:
                    anchor = c
                continue
            # b. 1列目の縦結合（上の行と同じ群）
            if c["col"] == 0 and anchor is not None:
                span = 2
                m = re.search(r'rowspan="(\d+)"', anchor["attrs"])
                if m:
                    span = int(m.group(1)) + 1
                    new_attrs = re.sub(r'rowspan="\d+"', f'rowspan="{span}"', anchor["attrs"])
                else:
                    new_attrs = f'{anchor["attrs"]} rowspan="{span}"'
                edits.append((anchor["start"], anchor["end"],
                              f'<{anchor["tag"]}{new_attrs}>{anchor["body"]}</{anchor["tag"]}>'))
                edits.append((c["start"], c["end"], ""))
                anchor["attrs"] = new_attrs
                fixed += 1
                continue
            # c. 合計行の空セル / d. 記入式の表の空欄
            fill = NA if is_total or not ws else FILL
            edits.append((c["start"], c["end"], f'<{c["tag"]}{c["attrs"]}>{fill}</{c["tag"]}>'))
            fixed += 1
            c["body"] = fill

    if not edits:
        return table_html, 0
    # 位置の後ろから当てる（rowspan の編集が同じセルに2回来る場合は最後のものが勝つ）
    merged: dict[int, tuple[int, str]] = {}
    for s, e, new in edits:
        merged[s] = (e, new)
    out = table_html
    for s in sorted(merged, reverse=True):
        e, new = merged[s]
        out = out[:s] + new + out[e:]
    return out, fixed


def fix_empty_cells() -> int:
    total = 0
    for path in sorted(PUBLIC.rglob("index.html")):
        html = path.read_text(encoding="utf-8")
        out = html
        n = 0
        for m in reversed(list(TABLE_RE.finditer(html))):
            context = html[max(0, m.start() - 600):m.start()]
            new, k = fix_table(m.group(0), context)
            if k:
                out = out[:m.start()] + new + out[m.end():]
                n += k
        if n:
            path.write_text(out, encoding="utf-8")
            rel = "/" + str(path.parent.relative_to(PUBLIC)) + "/"
            print(f"  空セル: {rel} {n}件")
            total += n
    return total


# --- 2. 題名の主語が同じページ組 ------------------------------------------------
DUP_TITLES = {
    # 勝負ページ（/specialty/kyodai/ 等）はそのまま。別名ページの主語を分ける。
    "specialty/kyodai-juku": ("京都大学に強い塾・黒田塾", "京大（京都大学）の塾・黒田塾"),
    "specialty/kyushu-dai": ("九州大学に強い塾・黒田塾", "九大（九州大学）の塾・黒田塾"),
    "specialty/tohoku-dai": ("東北大学に強い塾・黒田塾", "東北大（東北大学）の塾・黒田塾"),
    "specialty/kankandoritsu-juku": ("関関同立に強い塾・黒田塾", "関関同立の塾・黒田塾"),
    "specialty/kyutei-juku": ("旧帝大に強い塾・黒田塾", "旧帝大の塾・黒田塾"),
}


def fix_dup_titles() -> int:
    n = 0
    for slug, (old_head, new_head) in DUP_TITLES.items():
        path = PUBLIC / slug / "index.html"
        if not path.exists():
            print(f"  ! 見つからない: {slug}")
            continue
        html = path.read_text(encoding="utf-8")
        if f"<title>{new_head}" in html:
            continue
        old_pat = re.compile(re.escape(old_head) + r"(｜[^<]*)</title>")
        m = old_pat.search(html)
        if not m:
            print(f"  ! 題名の形が違う: {slug}")
            continue
        old_title = old_head + m.group(1)
        new_title = new_head + m.group(1)
        # 題名の文字列は og:title / twitter:title / JSON-LD にも入っている
        cnt = html.count(old_title)
        html = html.replace(old_title, new_title)
        path.write_text(html, encoding="utf-8")
        print(f"  題名: /{slug}/ {old_title} → {new_title}（{cnt}箇所）")
        n += 1
    return n


def fix_similar_titles() -> int:
    """別系列で題名が似ている組（2-gram Jaccard 0.71以上）を分ける。"""
    n = 0
    for slug, (old_title, new_title) in TITLE_REPL.items():
        path = PUBLIC / slug / "index.html"
        if not path.exists():
            print(f"  ! 見つからない: {slug}")
            continue
        html = path.read_text(encoding="utf-8")
        if new_title in html and old_title not in html:
            continue
        if old_title not in html:
            print(f"  ! 題名が違う: {slug}")
            continue
        path.write_text(html.replace(old_title, new_title), encoding="utf-8")
        print(f"  題名（類似）: /{slug}/ {old_title} → {new_title}")
        n += 1
    return n


TITLE_REPL = {
    # 中学受験版と高校受験版が 0.79 で並んでいた（同じ「東大卒の塾長が教える…理由」の型）。
    # 検索語（塾が意味ない・中学受験／高校受験）は両方に残したまま、語順と見方を分ける。
    "chugaku-juken/iminasi": (
        "東大卒の塾長が教える中学受験の塾が意味ないと言われる理由",
        "中学受験の塾が意味ないと言われる理由｜東大卒の塾長が確かめる5点",
    ),
    "koko-juken/iminasi": (
        "東大卒の塾長が教える高校受験の塾が意味ないと言われる理由",
        "高校受験の塾が意味ないと感じたら｜内申に効く見方を東大卒が解説",
    ),
}


# --- 3. /about/ の編集方針 ------------------------------------------------------
ABOUT_ROWS = """<tr><th scope="row">一次情報と時点</th><td>入試の配点・日程・募集人員は、各大学が公開する学生募集要項を正本として書き、ページ内に「2027年度募集要項（2026年12月時点）」のように年度と時点を添えます。公開データ（東大文系数学50年分など）は、年度・大問番号・分野を資料2種以上で照合できた出題だけを載せ、照合できないものは載せていません。</td></tr><tr><th scope="row">指導対象外</th><td>理科は、中学受験・高校受験と、大学受験の基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）までを対象とします。大学二次試験レベルの物理・化学・生物・地学は指導対象外です。</td></tr><tr><th scope="row">利益相反</th><td>黒田塾模試などの教材は、BOOTHで黒田塾が自社販売しています。当サイトで紹介する場合も、販売者としての立場であることを隠しません。外部サービスの紹介で報酬を受け取る場合は、その旨を該当箇所に明記します。</td></tr>"""


def fix_about() -> int:
    path = PUBLIC / "about" / "index.html"
    html = path.read_text(encoding="utf-8")
    if "一次情報と時点" in html:
        return 0
    anchor = '<tr><th scope="row">更新と訂正</th>'
    if anchor not in html:
        print("  ! /about/ の編集方針テーブルの形が違う")
        return 0
    html = html.replace(anchor, ABOUT_ROWS + anchor, 1)
    path.write_text(html, encoding="utf-8")
    print("  /about/: 編集方針に一次情報の時点・指導対象外・利益相反を追記")
    return 1


# --- 4. robots.txt のクエリパラメータ -------------------------------------------
ROBOTS_OLD = '''        "Disallow: /*?*sheet=",
        "",
    ]'''
ROBOTS_NEW = '''        "Disallow: /*?*sheet=",
        "# 計測用・社内用のパラメータ（utm_* と、相談フォームのプリセット）は",
        "# 同じ内容のURLを増やすだけなので、クロールさせない。",
        "Disallow: /*?*utm_",
        "Disallow: /*?*source=",
        "Disallow: /*?*topic=",
        "",
    ]'''


def fix_robots() -> int:
    bp = ROOT / "build.py"
    src = bp.read_text(encoding="utf-8")
    if "Disallow: /*?*utm_" in src:
        return 0
    if ROBOTS_OLD not in src:
        print("  ! build.py の write_robots の形が違う")
        return 0
    bp.write_text(src.replace(ROBOTS_OLD, ROBOTS_NEW, 1), encoding="utf-8")
    print("  build.py: robots.txt に utm_/source/topic の Disallow を追加")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="書かずに未適用を数える")
    ap.add_argument("--only", choices=["cells", "titles", "about", "robots"])
    args = ap.parse_args()

    if args.check:
        # 点検だけ行う（書かない）: 一時コピーで試す
        import tempfile
        tmp = Path(tempfile.mkdtemp())
        errors = 0
        for path in PUBLIC.rglob("index.html"):
            html = path.read_text(encoding="utf-8")
            for m in TABLE_RE.finditer(html):
                _, k = fix_table(m.group(0), html[max(0, m.start() - 600):m.start()])
                if k:
                    rel = "/" + str(path.parent.relative_to(PUBLIC)) + "/"
                    print(f"  未適用（空セル）: {rel} {k}件")
                    errors += 1
                    break
        for slug, (old_head, _) in DUP_TITLES.items():
            path = PUBLIC / slug / "index.html"
            if path.exists() and f'<title>{old_head}' in path.read_text(encoding="utf-8"):
                print(f"  未適用（題名）: /{slug}/")
                errors += 1
        if "一次情報と時点" not in (PUBLIC / "about" / "index.html").read_text(encoding="utf-8"):
            print("  未適用（/about/ 編集方針）")
            errors += 1
        if "Disallow: /*?*utm_" not in (ROOT / "build.py").read_text(encoding="utf-8"):
            print("  未適用（robots.txt）")
            errors += 1
        del tmp
        print(f"未適用 {errors}件")
        return 1 if errors else 0

    print("== 第80弾 技術修正 ==")
    total = 0
    if args.only in (None, "cells"):
        total += fix_empty_cells()
    if args.only in (None, "titles"):
        total += fix_dup_titles()
        total += fix_similar_titles()
    if args.only in (None, "about"):
        total += fix_about()
    if args.only in (None, "robots"):
        total += fix_robots()
    print(f"適用 {total}件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
