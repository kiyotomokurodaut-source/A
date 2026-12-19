#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第58弾: Answer Island と対応科目表記の点検。

    python3 tools/s58_audit.py

点検するページ:
    /suisen/ と /suisen/<大学>/ の10ページ（第58弾で新設）
    /specialty/suisen/ ・ /specialty/sogogata/（主要な推薦ピラー）

1) Answer Island
   本文の節（`<section id="sec-N">` と、ピラーの本文H2）の直後に、
   `<p class="s58-island">` が1つあり、文字数が40〜60字であること。
   CTA・記事一覧・パンくず・FAQ見出し・まとめ見出しは、答えを書く節ではないため
   対象外として別に数える。

2) 対応科目の表記
   「理科は指導対象外です」と無条件に書いた文が残っていないこと
   （正しくは「大学二次試験レベルの理科は指導対象外です」）。

FAIL が1件でもあれば終了コード1。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

sys.path.insert(0, str(ROOT / "tools"))
from s58_common import UNIVS, UNIV_PATH  # noqa: E402

PAGES = ["/suisen/"] + [UNIV_PATH[s] for s, *_ in UNIVS]
PILLARS = ["/specialty/suisen/", "/specialty/sogogata/"]

# ピラーで Island を置かない見出し（CTA・記事一覧・ナビゲーション）
PILLAR_SKIP = (
    "の対策を、現在地から組み直す", "一手を決める", "評定・校内選考・時期・費用から探す",
    "あわせて読む学習ガイド", "あわせて確認したい専門対策",
    "大学別の推薦・総合型対策（10大学）",
)

# CTA・リンク集・用語辞典への導線（答えを書く節ではない）
NAV_SKIP = (
    "LINEで相談する", "大学別の推薦・総合型対策（", "受験用語辞典", "大学群別の対策塾",
    "専用ガイドで演習記録から直す",
)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def check_page(url: str, pillar: bool) -> tuple[list[str], int, int]:
    p = PUBLIC / url.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    m = re.search(r"<main.*?</main>", raw, re.S)
    if not m:
        return [f"{url}: <main> なし"], 0, 0
    main = m.group(0)
    problems: list[str] = []
    ok = 0
    skipped = 0
    for hm in re.finditer(r"<h2[^>]*>(.*?)</h2>", main, re.S):
        title = strip_tags(hm.group(1))
        tag = hm.group(0)
        if 'class="s48-line-title"' in tag:
            skipped += 1
            continue
        if any(k in title for k in NAV_SKIP):
            skipped += 1
            continue
        if pillar and any(k in title for k in PILLAR_SKIP):
            skipped += 1
            continue
        if not pillar and ("よくある質問" in title or title == "まとめ"
                           or "このページの作成者" in title
                           or "記事一覧" in title or "10大学" in title):
            skipped += 1
            continue
        tail = main[hm.end():hm.end() + 200]
        im = re.match(r'\s*<p class="s58-island"[^>]*>(.*?)</p>', tail, re.S)
        if not im:
            problems.append(f"{url}: 「{title}」の直下に Island がない")
            continue
        n = len(strip_tags(im.group(1)))
        if not 40 <= n <= 60:
            problems.append(f"{url}: 「{title}」の Island が{n}字")
            continue
        ok += 1
    return problems, ok, skipped


def check_subject_wording() -> list[str]:
    """無条件の「理科は指導対象外です」が残っていないか（2次レベルの限定は可）。"""
    bad = []
    needle = "理科は指導対象外です"
    for f in sorted(PUBLIC.rglob("*.html")):
        s = f.read_text(encoding="utf-8")
        i = 0
        while True:
            j = s.find(needle, i)
            if j < 0:
                break
            before = s[max(0, j - 16):j]
            if "大学二次試験レベル" not in before and "二次レベル" not in before:
                bad.append(f"{f.relative_to(PUBLIC)}: ...{s[max(0, j - 30):j + 14]}")
                break
            i = j + len(needle)
    return bad


def main() -> int:
    problems: list[str] = []
    for url in PAGES:
        p, ok, skipped = check_page(url, pillar=False)
        problems += p
        print(f"{url:<30} Island {ok:>2}件（対象外のH2 {skipped}件）")
    for url in PILLARS:
        p, ok, skipped = check_page(url, pillar=True)
        problems += p
        print(f"{url:<30} Island {ok:>2}件（対象外のH2 {skipped}件）")

    subject = check_subject_wording()
    problems += subject
    print(f"対応科目の表記: 無条件の「理科は指導対象外」 {len(subject)}件")

    if problems:
        print("\n".join(problems))
        print(f"FAIL {len(problems)}件")
        return 1
    print("Answer Island・対応科目の表記: PASS（FAIL 0）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
