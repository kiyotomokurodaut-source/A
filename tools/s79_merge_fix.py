#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第79弾の統合メモ: origin/main（Muse r312 の新規10本）を取り込んだときに残った監査の指摘を直す。

    python3 tools/s79_merge_fix.py           # 適用（冪等）
    python3 tools/s79_merge_fix.py --check   # 未適用・残存だけ表示

直すもの（いずれも Muse の本文・見出しの意味は変えない）:
1. 同じ H2 が1ページに2回（`<div class="cta-box">` と `r27-cta` の見出しが同一）。
   → 2つ目（r27 の CTA）に「無料相談（45分）：」を付けて重複を解消（deep #124）。
2. `/study-guides/moshi-erabikata/` の H1 が題名の主題語（受ける模試の選び方）を含まない。
   → H1 の頭に題名と同じ語を置く（deep #123）。
3. Muse の新規ガイドは被リンクが3〜4本で、#75（5本以上）と #120（main 内2本以上）に届かない。
   → 新規ガイド同士を「あわせて読むガイド」で相互に結び、各ページ6本以上にする。
4. `/study-guides/` が 221KB で deep #110（220KB）を超える。
   → カードの紹介文を最初の1文（44字まで）に短縮する。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-17"

NEW = [
    "opencampus-tsukaikata",
    "shakaijin-nyushi",
    "bunri-sentaku",
    "boshu-yoko-yomikata",
    "tsushinsei-shiteikou",
    "futoko-mensetsu-tsutaekata",
    "math-sankaku-kansu",
    "eigo-bunpo-yarinaoshi",
    "moshi-erabikata",
    "juken-hiyo-zentaizo",
]

CTA_PREFIX = "無料相談（45分）："


def path_of(slug: str) -> Path:
    return PUBLIC / "study-guides" / slug / "index.html"


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def fix_dup_h2(raw: str) -> str:
    body_h2 = re.findall(r"<h2>(.*?)</h2>", raw, re.S)
    r27 = re.search(r'(<h2 class="r27-heading"[^>]*>)(.*?)(</h2>)', raw, re.S)
    if not r27:
        return raw
    text = strip_tags(r27.group(2))
    if not text.startswith(CTA_PREFIX) and any(strip_tags(t) == text for t in body_h2):
        return raw[: r27.start(2)] + CTA_PREFIX + r27.group(2) + raw[r27.end(2):]
    return raw


def fix_h1(slug: str, raw: str) -> str:
    if slug != "moshi-erabikata":
        return raw
    title = re.search(r"<title>(.*?)</title>", raw, re.S).group(1).split("｜")[0]
    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    if not m:
        return raw
    h1 = m.group(1)
    grams = {title[i:i + 3] for i in range(len(title) - 2)}
    if any(g in strip_tags(h1) for g in grams):
        return raw
    return raw[: m.start(1)] + title + "。" + h1 + raw[m.end(1):]


def sibling_block(slug: str, titles: dict[str, str]) -> str:
    i = NEW.index(slug) if slug in NEW else 0
    others = [NEW[(i + k) % len(NEW)] for k in range(1, 5) if NEW[(i + k) % len(NEW)] != slug]
    items = "".join(f'<li><a href="/study-guides/{o}/">{titles[o]}</a></li>' for o in others)
    return ('<!-- s79:related:start --><nav class="s79-related" aria-label="あわせて読むガイド">'
            "<h2>あわせて読むガイド</h2>"
            f"<ul>{items}</ul></nav><!-- s79:related:end -->")


def add_related(raw: str, slug: str, titles: dict[str, str]) -> str:
    block = sibling_block(slug, titles)
    cur = re.search(r"<!-- s79:related:start -->.*?<!-- s79:related:end -->", raw, re.S)
    if cur:
        if cur.group(0) == block:
            return raw
        return raw.replace(cur.group(0), block, 1)
    if "</main>" not in raw:
        return raw
    return raw.replace("</main>", block + "</main>", 1)


def trim_hub(raw: str) -> str:
    def repl(m: re.Match) -> str:
        text = m.group(2)
        if "<" in text or len(text) <= 30:
            return m.group(0)
        cut = text
        for sep in ("。", "！", "？"):
            if sep in text:
                cand = text.split(sep)[0] + sep
                if len(cand) <= 30:
                    cut = cand
                break
        if len(cut) > 30:
            cut = text[:29] + "…"
        return m.group(1) + cut + m.group(3)

    return re.sub(r'(<article class="r17-guide-card"[^>]*><h3>.*?</h3><p>)(.*?)(</p></article>)',
                  repl, raw, flags=re.S)


def touch_date(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'(<meta name="last-modified" content=")\d{4}-\d{2}-\d{2}(")',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    return raw


def apply(dry_run: bool) -> list[str]:
    titles: dict[str, str] = {}
    for slug in NEW:
        p = path_of(slug)
        if p.is_file():
            titles[slug] = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"),
                                     re.S).group(1).split("｜")[0]
    changed: list[str] = []
    for slug in NEW:
        p = path_of(slug)
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8")
        new = fix_dup_h2(raw)
        new = fix_h1(slug, new)
        new = add_related(new, slug, titles)
        if new != raw:
            new = touch_date(new)
            if not dry_run:
                p.write_text(new, encoding="utf-8")
            changed.append(f"/study-guides/{slug}/")
    hub = PUBLIC / "study-guides" / "index.html"
    raw = hub.read_text(encoding="utf-8")
    new = trim_hub(raw)
    if new != raw:
        new = touch_date(new)
        if not dry_run:
            hub.write_text(new, encoding="utf-8")
        changed.append("/study-guides/")
    return changed


def remaining() -> list[str]:
    left: list[str] = []
    for slug in NEW:
        p = path_of(slug)
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8")
        if 'class="s79-related"' not in raw:
            left.append(f"/study-guides/{slug}/: 関連ガイドがない")
        if fix_dup_h2(raw) != raw:
            left.append(f"/study-guides/{slug}/: H2が重複")
        if fix_h1(slug, raw) != raw:
            left.append(f"/study-guides/{slug}/: H1に題名の主題語がない")
    hub = PUBLIC / "study-guides" / "index.html"
    raw = hub.read_text(encoding="utf-8")
    if trim_hub(raw) != raw:
        left.append("/study-guides/: 紹介文が未圧縮")
    return left


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        left = remaining()
        if left:
            print(f"未適用 {len(left)}件")
            for x in left:
                print("  -", x)
            return 1
        print("第79弾 統合修正: PASS（未適用 0）")
        return 0
    changed = apply(dry_run=False)
    print(f"更新: {len(changed)}ページ {changed}")
    left = remaining()
    print(f"残り: {len(left)}")
    return 0 if not left else 1


if __name__ == "__main__":
    sys.exit(main())
