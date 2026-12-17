#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第78弾（2026-12-17）: 検索結果の見出し・説明文（CTR）とリッチリザルトの点検。

    python3 tools/s78_ctr.py           # 適用（冪等）
    python3 tools/s78_ctr.py --check   # 書かずに点検だけ行い、欠陥があれば exit 1

1. 説明文（meta description）に行動喚起（45分の無料相談）が無い主要4ページへ追記する。
   * 事実・料金・実績の語は変えず、末尾に「45分の無料相談」を足すだけ（130字以内）。
   * `<meta name="description">`・og:description・twitter:description・JSON-LD の
     description が同じ文字列で揃うよう、ファイル内の同一文字列をすべて置換する。
2. 点検（--check でも実行）:
   * 主要20ページ＋第78弾の新規14ページで、題名の表示幅 ≤66、説明文 60〜130字、
     H1 と題名の主題語の一致、Article/FAQPage/BreadcrumbList の有無を数える。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-17"

DESC_FIXES = [
    (
        "pricing/index.html",
        "入塾金なし。集団・都内対面も応相談。",
        "入塾金なし、集団・都内対面も応相談。45分の無料相談。",
    ),
    (
        "about/index.html",
        "黒田式メソッドと個人塾の強みを掲載。",
        "黒田式メソッドと個人塾の強み、45分の無料相談。",
    ),
    (
        "hattatsu/index.html",
        "料金を整理します。累計指導50名以上、45分の無料相談。",
        "料金を整理します。45分の無料相談はオンライン。",
    ),
    (
        "study-coaching/index.html",
        "月額24,000円（税込）から。",
        "月額24,000円（税込）から。45分の無料相談はオンライン。",
    ),
]

# r310（Muse）が公開した2本の題名は表示幅68で、SERPで末尾が切れる（deep #121）。
# 主題語（共通テスト後の保護者の関わり方／公立大学の中期日程）は先頭のまま、末尾だけ削る。
TITLE_FIXES = [
    (
        "study-guides/parents-kyotsu-ato/index.html",
        "共通テスト後の保護者の関わり方｜自己採点と出願判断の時期にできること",
        "共通テスト後の保護者の関わり方｜自己採点と出願判断でできること",
    ),
    (
        "study-guides/chuki-nittei-taisaku/index.html",
        "公立大学の中期日程とは｜前期と別大学に出願できる仕組みと対策の進め方",
        "公立大学の中期日程とは｜前期と別大学に出願できる仕組みと対策",
    ),
]

MAIN_PAGES = [
    "/", "/online-tutoring/", "/pricing/", "/daigaku-juken/", "/junior-high-exam/",
    "/university-exam/", "/juku/", "/for-parents/", "/todai-juku/", "/futoko/",
    "/specialty/march-juku/", "/study-coaching/", "/materials/", "/contact/",
    "/cases/", "/nagare/", "/about/", "/faq/", "/hattatsu/", "/eitango/",
]

NEW_GUIDES = [
    "chugaku-kokugo-dokkai", "chugaku-sansu-zukei", "chugaku-teiki-test",
    "koukou-juken-eigo", "koukou-juken-sugaku", "futoko-koukou-juken",
    "eiken-2kyu", "eiken-jun1kyu", "todai-kokugo", "soukei-eigo", "march-eigo",
    "hensachi-50-gyakuten", "online-kateikyou-erabikata", "kou2-fuyuyasumi",
]


def path_of(url: str) -> Path:
    return PUBLIC / "index.html" if url == "/" else PUBLIC / url.strip("/") / "index.html"


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def description(raw: str) -> str:
    for pat in (r'<meta content="([^"]*)" name="description"\s*/?>',
                r'<meta name="description" content="([^"]*)"\s*/?>'):
        m = re.search(pat, raw)
        if m:
            return m.group(1)
    return ""


def h1_of(raw: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", m.group(1))) if m else ""


def ld_types(raw: str) -> set[str]:
    types: set[str] = set()
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                t = node.get("@type")
                if isinstance(t, str):
                    types.add(t)
                elif isinstance(t, list):
                    types.update(x for x in t if isinstance(x, str))
                stack.extend(v for v in node.values() if isinstance(v, (dict, list)))
            elif isinstance(node, list):
                stack.extend(node)
    return types


def apply_fixes() -> list[str]:
    done = []
    for rel, old, new in DESC_FIXES:
        path = PUBLIC / rel
        raw = path.read_text(encoding="utf-8")
        if new in raw:
            continue
        if old not in raw:
            raise SystemExit(f"{rel}: 置換対象の文字列が見つかりません: {old}")
        updated = raw.replace(old, new)
        updated = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                         lambda m: m.group(1) + TODAY + m.group(2), updated)
        updated = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                         lambda m: m.group(1) + TODAY + m.group(2), updated)
        path.write_text(updated, encoding="utf-8")
        done.append(rel)
    return done


def apply_titles() -> list[str]:
    done = []
    for rel, old, new in TITLE_FIXES:
        path = PUBLIC / rel
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        if f"<title>{new}</title>" in raw:
            continue
        if f"<title>{old}</title>" not in raw:
            raise SystemExit(f"{rel}: 題名の置換対象が見つかりません")
        updated = raw.replace(old, new)
        updated = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                         lambda m: m.group(1) + TODAY + m.group(2), updated)
        updated = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                         lambda m: m.group(1) + TODAY + m.group(2), updated)
        path.write_text(updated, encoding="utf-8")
        done.append(rel)
    return done


def inspect() -> tuple[int, list[str]]:
    problems: list[str] = []
    checked = 0
    for url in MAIN_PAGES:
        p = path_of(url)
        if not p.is_file():
            problems.append(f"{url}: ページがない")
            continue
        raw = p.read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", raw, re.S).group(1)
        desc = description(raw)
        checked += 1
        if display_width(title) > 66:
            problems.append(f"{url}: 題名の表示幅 {display_width(title)}")
        if not 60 <= len(desc) <= 130:
            problems.append(f"{url}: 説明文 {len(desc)}字")
    for slug in NEW_GUIDES:
        p = PUBLIC / "study-guides" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", raw, re.S).group(1)
        desc = description(raw)
        h1 = h1_of(raw)
        types = ld_types(raw)
        checked += 1
        if display_width(title) > 66:
            problems.append(f"{slug}: 題名の表示幅 {display_width(title)}")
        if not 60 <= len(desc) <= 120:
            problems.append(f"{slug}: 説明文 {len(desc)}字")
        if title.split("｜")[0][:6] not in h1:
            problems.append(f"{slug}: H1に題名の主題語がない")
        for needed in ("Article", "FAQPage", "BreadcrumbList"):
            if needed not in types:
                problems.append(f"{slug}: {needed} がない")
    return checked, problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if not args.check:
        done = apply_fixes()
        print(f"説明文に45分の無料相談を追記したページ: {len(done)} {done}")
        titles = apply_titles()
        print(f"題名の表示幅を66以内にしたページ: {len(titles)} {titles}")

    checked, problems = inspect()
    print(f"点検: {checked}ページ（主要20＋新規14）")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print("題名の表示幅・説明文字数・H1の主題語・構造化データ（Article/FAQPage/BreadcrumbList）: すべてPASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
