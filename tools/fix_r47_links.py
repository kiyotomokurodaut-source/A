#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第47弾: 統合後の正規ページに残った、本番だけにある被リンク先をローカルの実在ページへつなぐ。

    python3 tools/fix_r47_links.py            # 差し替え
    python3 tools/fix_r47_links.py --check    # 差し替えずに残件だけ表示

対象（origin/main のページが参照しているが、ローカルに無いURL）:

    /study-guides/sokei-passing-score/      → /specialty/soukei-gokakusaiteiten/（第47弾で新設）
    /study-guides/kyutei-ashikiri/          → /specialty/ashikiri/（第47弾で新設）
    /study-guides/chihou-kokkouritsu-border/ → 同ページ内の #sec-3（何割必要かの節）
    /study-guides/waseda-seikei/            → /specialty/waseda-seikei/
    /study-guides/keio-keizai-a/            → /specialty/keio-keizai/
    /specialty/kyutei/                      → /specialty/kyutei-juku/（重複ページのため使わない）

あわせて、/site-map/ に推薦系4ページの行を足す（アンカーの都合で第47弾の生成時に
入らなかったもの）。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

CANON = ["sokei-juku", "kyutei-juku", "chihou-kokkouritsu-juku"]

REPLACE = [
    ('href="/specialty/chihou-kokuritsu/', 'href="/specialty/chihou-kokkouritsu-juku/'),
    ('href="/specialty/kyuteidai/', 'href="/specialty/kyutei-juku/'),
    ('href="/specialty/soukei-juku/', 'href="/specialty/sokei-juku/'),
    ('href="/study-guides/sokei-passing-score/"',
     'href="/specialty/soukei-gokakusaiteiten/"'),
    ('href="/study-guides/kyutei-ashikiri/"',
     'href="/specialty/ashikiri/"'),
    ('href="/study-guides/waseda-seikei/"',
     'href="/specialty/waseda-seikei/"'),
    ('href="/study-guides/keio-keizai-a/"',
     'href="/specialty/keio-keizai/"'),
]

SITEMAP_ROWS = [
    ("/study-guides/suisen-hyotei-heikin/", [
        ("/study-guides/shiteikou-hyotei-tarinai/", "指定校推薦の評定が足りないとき"),
        ("/study-guides/koubo-suisen-taisaku/", "公募推薦の対策"),
        ("/study-guides/shibou-riyusho-reibun/", "志望理由書の例文"),
        ("/study-guides/koukou-mensetsu/", "高校受験の面接対策"),
    ]),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    pages = [PUBLIC / "specialty" / c / "index.html" for c in CANON]
    changed = {}

    for p in pages:
        raw = p.read_text(encoding="utf-8")
        new = raw
        for old, rep in REPLACE:
            new = new.replace(old, rep)

        # 旧帝大の重複ページ（/specialty/kyutei/）へのリンク
        if p.name == "index.html" and "kyutei-juku" in str(p):
            new = new.replace('<a href="/specialty/kyutei/">旧帝大対策の全体像</a>', "")
        new = new.replace('<a href="/specialty/kyutei/">旧帝大対策の全体像</a>',
                          '<a href="/specialty/kyutei-juku/">旧帝大対策の塾</a>')

        # 地方国公立の「何割必要か」は、同じページの節へ
        new = new.replace(
            '<a href="/study-guides/chihou-kokkouritsu-border/">地方国公立の共通テストは何割必要か</a>',
            '<a href="/specialty/chihou-kokkouritsu-juku/#sec-3">共通テストで何割必要かの考え方</a>')

        if new != raw:
            changed[str(p.relative_to(ROOT))] = new
            print(("検出" if args.check else "更新") + f": {p.relative_to(ROOT)}")

    sm = PUBLIC / "site-map" / "index.html"
    raw = sm.read_text(encoding="utf-8")
    new = raw
    for anchor_url, rows in SITEMAP_ROWS:
        anchor = f'<li><a href="{anchor_url}">'
        if anchor not in new:
            print(f"  site-map anchor なし: {anchor_url}")
            continue
        i = new.find(anchor)
        end = new.find("</li>", i) + len("</li>")
        block = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in rows
                        if f'<a href="{u}">' not in new)
        if block:
            new = new[:end] + block + new[end:]
    if new != raw:
        changed[str(sm.relative_to(ROOT))] = new
        print(("検出" if args.check else "更新") + f": {sm.relative_to(ROOT)}")

    if not args.check:
        for rel, text in changed.items():
            (ROOT / rel).write_text(text, encoding="utf-8")

    # 残件の確認
    left = []
    for p in pages:
        raw = p.read_text(encoding="utf-8")
        for u in ("/specialty/kyutei/", "/study-guides/sokei-passing-score/",
                  "/study-guides/kyutei-ashikiri/", "/study-guides/chihou-kokkouritsu-border/",
                  "/study-guides/waseda-seikei/", "/study-guides/keio-keizai-a/"):
            if f'href="{u}"' in raw:
                left.append(f"{p.name}: {u}")
    print("残件:", left if left else "なし")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
