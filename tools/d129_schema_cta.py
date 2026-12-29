#!/usr/bin/env python3
"""d129（2026-12-29）: Article の画像・閉じタグ・相談導線・パンくずの穴埋め。

1. Article JSON-LD に image がないページ（約350）に、そのページの og:image を入れる
   （Google の Article 構造化データで推奨されるプロパティ）。
2. </body></html> が抜けているページを閉じる。
3. 公式LINE への導線が1本もないページ（法務ページを除く）に、他ページと同じ
   条件（無料・45分・オンライン、返信は原則24時間以内）の相談の一文を足す。
4. /daigaku-juken/sankosho-route/level-betsu/ に画面上のパンくずを出す
   （JSON-LD の BreadcrumbList と同じ階層）。

使い方:
    python3 tools/d129_schema_cta.py           # 適用
    python3 tools/d129_schema_cta.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
LINE = "https://lin.ee/VKV65IQ"
LEGAL = {"privacy", "legal", "materials/terms"}
CTA_MARK = "<!-- d129:line -->"
BC_MARK = "<!-- d129:bc -->"
LEVEL = "daigaku-juken/sankosho-route/level-betsu"


def og_image(raw: str) -> str:
    m = re.search(r'<meta (?:property="og:image" content="([^"]+)"|content="([^"]+)" property="og:image")', raw)
    return (m.group(1) or m.group(2)) if m else "https://kurodaschool.jp/og-card.png"


def nodes_of(d):
    if isinstance(d, dict):
        g = d.get("@graph")
        return g if isinstance(g, list) else [d]
    return d if isinstance(d, list) else []


def fix_article_image(raw: str) -> str:
    if '"Article"' not in raw:
        return raw
    img = og_image(raw)

    def sub(m: re.Match) -> str:
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        hit = False
        for n in nodes_of(d):
            if isinstance(n, dict) and n.get("@type") in ("Article", "BlogPosting") and not n.get("image"):
                n["image"] = img
                hit = True
        if not hit:
            return m.group(0)
        return ('<script type="application/ld+json">'
                + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>")

    return LD.sub(sub, raw)


def fix_close(raw: str) -> str:
    if "</html>" in raw:
        return raw
    tail = "" if "</body>" in raw else "</body>"
    return raw.rstrip() + "\n" + tail + "</html>\n"


def fix_line(rel: str, raw: str) -> str:
    if rel in LEGAL or CTA_MARK in raw or re.search(r'href="https://(?:lin\.ee/|line\.me/R/ti)|oaMessage', raw):
        return raw
    block = (f'{CTA_MARK}<p class="d129-line">学習の進め方に迷ったら、黒田塾の'
             f'<a href="{LINE}" target="_blank" rel="noopener">公式LINEで無料相談（45分・オンライン）</a>ができます。'
             "相談だけでも歓迎で、無理な勧誘はしません。返信は原則24時間以内です。</p>\n")
    if "</main>" in raw:
        return raw.replace("</main>", block + "</main>", 1)
    if "<footer" in raw:
        return raw.replace("<footer", block + "<footer", 1)
    return raw


def fix_level_bc(rel: str, raw: str) -> str:
    if rel != LEVEL or BC_MARK in raw or 'class="breadcrumbs"' in raw:
        return raw
    m = re.search(r"<main[^>]*>", raw)
    if not m:
        return raw
    bc = (f'{BC_MARK}<nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li>'
          '<li><a href="/daigaku-juken/">大学受験</a></li>'
          '<li><a href="/daigaku-juken/sankosho-route/">大学受験 参考書 ルート</a></li>'
          '<li aria-current="page">志望校別参考書ルート</li></ol></nav>')
    return raw[:m.end()] + bc + raw[m.end():]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    counts = {"image": 0, "close": 0, "line": 0, "bc": 0}
    changed = 0
    for f in sorted(PUBLIC.rglob("index.html")):
        rel = str(f.parent.relative_to(PUBLIC))
        raw = f.read_text(encoding="utf-8")
        if 'name="robots" content="noindex' in raw:
            continue
        new = raw
        for k, fn in (("image", fix_article_image), ("close", fix_close),
                      ("line", lambda s: fix_line(rel, s)), ("bc", lambda s: fix_level_bc(rel, s))):
            nxt = fn(new)
            if nxt != new:
                counts[k] += 1
                new = nxt
        if new != raw:
            changed += 1
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d129 schema_cta: {'未適用' if a.check else '更新'} {changed}ページ {counts}")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
