#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第61弾・手順1: 制作責任と編集方針（誰が・どうやって・何のために）の全ページ共通表示。

    python3 tools/s61_editorial.py          # 適用
    python3 tools/s61_editorial.py --check  # 適用済みかだけ確認（書かない）

1) 全ページのフッターに、制作・監修／作成方法／目的の3点と
   `/about/#editorial-policy` へのリンクを1か所だけ置く（`s61:edpol` マーカーで冪等）。
2) ページ本体の JSON-LD（Article / WebPage ノード）に
   `publishingPrinciples` と `reviewedBy`（#teacher）を加える。
3) `/assets/ed-pol-s61.css` を読み込む。

Google の「Who / How / Why」に沿って、どのURLでも同じ制作体制が
本文・構造化データの両方から読めるようにするのが目的。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
POLICY = f"{SITE}/about/#editorial-policy"

CSS_HREF = "/assets/ed-pol-s61.css"
CSS = """/* 第61弾: 制作・監修と編集方針（全ページ共通フッター） */
.ed-pol { margin: 18px 0 4px; padding: 12px 14px; border: 1px solid #e2dcc9; border-radius: 6px; background: #fdfcf8; }
.ed-pol p { margin: 0; font-size: 12.5px; line-height: 1.8; color: #4a4638; }
.ed-pol strong { color: #3c3728; }
.ed-pol a { color: #7a6320; text-decoration: underline; }
@media print { .ed-pol { border-color: #bbb; } }
"""

BLOCK = (
    "<!-- s61:edpol:start -->"
    '<div class="ed-pol"><p>'
    "<strong>制作・監修</strong>：黒田塾（塾長 黒田清友・東京大学教育学部卒）"
    "｜<strong>作成方法</strong>：指導現場で見てきたつまずきと、大学・試験主催者が公開する"
    "入試要項・過去問の分析をもとに作成。AIは下書きの補助に使い、公開前に人間が事実確認と監修を行う"
    "｜<strong>目的</strong>：受験生と保護者が、志望校と現在地に合わせて学習の順序を自分で決められるようにするため"
    '｜<a href="/about/#editorial-policy">編集方針と誤りの連絡先</a>'
    "</p></div>"
    "<!-- s61:edpol:end -->"
)

FOOTER_ANCHOR = "<p>黒田塾｜講師：黒田清友（東京大学教育学部卒）</p>"


def add_footer(html: str) -> tuple[str, bool]:
    if "s61:edpol:start" in html:
        return html, False
    if FOOTER_ANCHOR in html:
        html = html.replace(FOOTER_ANCHOR, BLOCK + FOOTER_ANCHOR, 1)
    elif "</footer>" in html:
        html = html.replace("</footer>", BLOCK + "</footer>", 1)
    else:
        return html, False
    if CSS_HREF not in html:
        html = html.replace("</head>", f'<link rel="stylesheet" href="{CSS_HREF}"/></head>', 1)
    return html, True


def add_jsonld(html: str) -> tuple[str, bool]:
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', html, re.S)
    if not m:
        return html, False
    data = json.loads(m.group(2))
    changed = False
    for node in data.get("@graph", []):
        if node.get("@type") not in ("Article", "WebPage"):
            continue
        if not str(node.get("@id", "")).endswith("#webpage"):
            continue
        if node.get("publishingPrinciples") != POLICY:
            node["publishingPrinciples"] = POLICY
            changed = True
        if node.get("reviewedBy") != {"@id": f"{SITE}/#teacher"}:
            node["reviewedBy"] = {"@id": f"{SITE}/#teacher"}
            changed = True
    if not changed:
        return html, False
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(2)] + body + html[m.end(2):], True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="書かずに未適用ページだけ数える")
    args = ap.parse_args()

    pages = sorted(PUBLIC.rglob("index.html"))
    css_path = PUBLIC / "assets" / "ed-pol-s61.css"
    if not args.check and (not css_path.is_file() or css_path.read_text(encoding="utf-8") != CSS):
        css_path.write_text(CSS, encoding="utf-8")

    foot_done = ld_done = 0
    missing_footer: list[str] = []
    for p in pages:
        html = p.read_text(encoding="utf-8")
        before = html
        html, f1 = add_footer(html)
        html, f2 = add_jsonld(html)
        if "s61:edpol:start" not in html:
            missing_footer.append("/" + str(p.parent.relative_to(PUBLIC)) + "/")
        if f1 or f2:
            foot_done += f1
            ld_done += f2
            if not args.check:
                p.write_text(html, encoding="utf-8")
        elif before != html and not args.check:
            p.write_text(html, encoding="utf-8")

    print(f"対象ページ {len(pages)}")
    if args.check:
        print(f"未適用（フッター） {foot_done} / 未適用（JSON-LD） {ld_done}")
        if missing_footer:
            print("フッターに置けなかったページ:", missing_footer)
        return 1 if (foot_done or ld_done or missing_footer) else 0

    print(f"フッターに制作体制を追加 {foot_done}ページ / JSON-LD を更新 {ld_done}ページ")
    if missing_footer:
        print("フッターに置けなかったページ:", missing_footer)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
