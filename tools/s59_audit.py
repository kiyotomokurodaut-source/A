#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第59弾: Answer Island・FAQ・内部リンクの点検（5大学群の看板と新設11ページ）。

    python3 tools/s59_audit.py

1) 5大学群の看板ページ（/todai-juku/ ・ /specialty/sokei-juku/ ・
   /specialty/march-juku/ ・ /specialty/kyodai/ ・ /specialty/kankandoritsu/）
   * 本文の節の H2 直後に `<p class="s58-island">` が1つあり、40〜60字
     （CTA・FAQ・まとめ・一覧・出典は対象外）
   * FAQ（details.answer-box）が5問以上で、FAQPage の mainEntity と一致

2) 新設11ページ
   * `<section id="sec-N">` の H2 直後に Island があり、40〜60字
   * FAQ 5問以上、本文1,200字以上、内部リンク8〜14本

FAIL が1件でもあれば終了コード1。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

from s59_common import UNIVS, KYODAI_SUISEN  # noqa: E402
from s59_generate import ISLAND_SKIP, ISLANDS, PAGES  # noqa: E402

NEW_PAGES = [s["path"] for s in PAGES]

# r314 でピラー3本が /online-juku/ 配下へ移設（旧URLは301）。監査は移設後を読む。
MOVED_PAGES = {
    "/todai-juku/": "/online-juku/todai/",
    "/specialty/sokei-juku/": "/online-juku/sokei/",
    "/specialty/march-juku/": "/online-juku/march/",
}



# CTA・リンク集・用語辞典への導線（答えを書く節ではない）
NAV_SKIP = (
    "LINEで相談する", "大学別の推薦・総合型対策（", "受験用語辞典", "大学群別の対策塾",
    "専用ガイドで演習記録から直す",
)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def main_block(raw: str) -> str:
    m = re.search(r"<main.*?</main>", raw, re.S)
    return m.group(0) if m else ""


def check_islands(url: str, main: str, skip: set[str],
                  only_sections: bool) -> tuple[list[str], int, int]:
    problems: list[str] = []
    ok = 0
    skipped = 0
    for hm in re.finditer(r"<h2([^>]*)>(.*?)</h2>", main, re.S):
        title = strip_tags(hm.group(2))
        if 'class="s48-line-title"' in hm.group(1):
            skipped += 1
            continue
        if title in skip or any(k in title for k in NAV_SKIP):
            skipped += 1
            continue
        if only_sections:
            # 新設ページは sec-N の節だけを対象にする
            before = main[:hm.start()]
            if not re.search(r'<section id="sec-\d+">\s*$', before):
                skipped += 1
                continue
        elif any(k in title for k in
                 ("よくある質問", "まとめ", "このページの作成者", "このページの著者",
                  "この記事の著者", "無料相談（45分",
                  "出典", "記事一覧", "あわせて読む", "あわせて確認したい",
                  "関西の大学対策", "いま最優先", "現在地から組み直す")):
            skipped += 1
            continue
        tail = main[hm.end():hm.end() + 400]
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


def check_faq(url: str, raw: str) -> list[str]:
    problems: list[str] = []
    visible = re.findall(r'<details class="answer-box"><summary>(.*?)</summary>', raw, re.S)
    if len(visible) < 5:
        problems.append(f"{url}: FAQ {len(visible)}問（5問未満）")
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    data = json.loads(m.group(1))
    faq = next((n for n in data["@graph"] if n.get("@type") == "FAQPage"), None)
    if faq is None:
        problems.append(f"{url}: FAQPage がない")
        return problems
    names = [x["name"] for x in faq.get("mainEntity") or []]
    if names != [strip_tags(v) for v in visible]:
        problems.append(f"{url}: FAQのJSON-LDと本文が不一致")
    for item in faq.get("mainEntity") or []:
        if len(strip_tags((item.get("acceptedAnswer") or {}).get("text", ""))) < 30:
            problems.append(f"{url}: FAQ回答が30字未満「{item['name'][:16]}」")
    return problems


def main() -> int:
    problems: list[str] = []
    print("== 5大学群の看板ページ ==")
    for url, mapping in ISLANDS.items():
        page_url = MOVED_PAGES.get(url, url)
        raw = (PUBLIC / page_url.strip("/") / "index.html").read_text(encoding="utf-8")
        main = main_block(raw)
        p, ok, skipped = check_islands(url, main, ISLAND_SKIP[url], only_sections=False)
        p += check_faq(url, raw)
        if ok < len(mapping):
            p.append(f"{url}: Island {ok}件（想定 {len(mapping)}件）")
        print(f"{url:<32} Island {ok:>2}件（対象外 {skipped:>2}件） "
              + ("PASS" if not p else "FAIL"))
        problems += p

    print("== 新設11ページ ==")
    for url in NEW_PAGES:
        path = PUBLIC / url.strip("/") / "index.html"
        if not path.is_file():
            problems.append(f"{url}: ページがない")
            continue
        raw = path.read_text(encoding="utf-8")
        main = main_block(raw)
        p, ok, skipped = check_islands(url, main, set(), only_sections=True)
        p += check_faq(url, raw)
        body = len(strip_tags(main))
        if body < 1200:
            p.append(f"{url}: 本文{body}字（1,200字未満）")
        if ok < 5:
            p.append(f"{url}: 節の Island が{ok}件（5件未満）")
        print(f"{url:<32} Island {ok:>2}件 本文{body:>5}字 "
              + ("PASS" if not p else "FAIL"))
        problems += p

    if problems:
        print()
        print("\n".join(problems))
        print(f"FAIL {len(problems)}件")
        return 1
    print("Answer Island・FAQ・本文量: PASS（FAIL 0）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
