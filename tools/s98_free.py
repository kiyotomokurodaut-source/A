#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: 無料教材「黒田塾 学び直し教室」の宣伝導線と、本家オーダーメイド教材の明記。冪等。

  * 指定ページの本文に <section id="s98-free-materials"> を追加
      /, /materials/, /pricing/, /study-guides/, /futoko/, /chugaku-juken/, /moshi/
  * 全ページの共通フッターに「無料教材（学び直し教室）」リンクを1本追加

使い方:
    python3 tools/s98_free.py [--check]
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

FREE_URL = "https://kuroda-manabinaoshi-free.kghf5vw5p5.chatgpt.site/"
MARK = "<!-- s98:free-materials -->"
FOOT_MARK = "<!-- s98:free-footer -->"

BLOCK = (
    f'{MARK}<section class="s98-free" id="s98-free-materials">'
    "<h2>無料教材「黒田塾 学び直し教室」</h2>"
    f'<p>小中の学び直し、高校受験演習（公立・私立）、高校の授業・大学受験の基礎に使える無料プリントを、'
    f'<a href="{FREE_URL}" target="_blank" rel="noopener">黒田塾 学び直し教室（無料プリント配布）</a>で公開しています。</p>'
    "<p>無料教材（学び直し教室）で基礎・演習を公開しており、本家（黒田塾）では一人ひとりの志望校・学力・弱点に合わせた"
    "オーダーメイド教材をさらに高いクオリティで制作して指導します。</p>"
    '<p><a href="/materials/">教材プランを見る</a>・<a href="/pricing/">料金</a>・'
    '<a href="/contact/?topic=free-materials&amp;source=site#consultation-flow" rel="nofollow">45分の無料相談</a></p>'
    "</section>"
)

PAGES = [
    "/", "/materials/", "/pricing/", "/study-guides/", "/futoko/", "/chugaku-juken/", "/moshi/",
]

FOOT_LINK = (
    f'{FOOT_MARK}<p class="footer-group"><strong>無料教材</strong></p>'
    f'<nav aria-label="無料教材" class="footer-links"><a href="{FREE_URL}" target="_blank" rel="noopener">'
    "黒田塾 学び直し教室（無料プリント）</a></nav>"
)


def p_of(url: str) -> Path:
    return (PUBLIC / "index.html") if url == "/" else (PUBLIC / url.strip("/") / "index.html")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    for url in PAGES:
        p = p_of(url)
        raw = p.read_text(encoding="utf-8")
        if MARK in raw:
            continue
        i = raw.find("</main>")
        if i < 0:
            continue
        new = raw[:i] + BLOCK + raw[i:]
        changed.append("main:" + url)
        if not args.check:
            p.write_text(new, encoding="utf-8")
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        if FOOT_MARK in raw:
            continue
        if "<!-- d121:footer -->" in raw:
            new = raw.replace("<!-- d121:footer -->", FOOT_LINK + "<!-- d121:footer -->", 1)
        elif "</footer>" in raw:
            new = raw.replace("</footer>", FOOT_LINK + "</footer>", 1)
        else:
            continue
        if new != raw:
            changed.append("footer:" + str(p.relative_to(PUBLIC)))
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"s98_free: changed {len(changed)} files")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
