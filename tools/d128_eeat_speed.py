#!/usr/bin/env python3
"""d128（2026-12-29）: 執筆者表示・音声読み上げ指定・表示速度の小さな穴を埋める。

1. 学習ガイドのうち、画面に執筆者・公開日・更新日が出ていない約70本に、
   ほかのガイドと同じ形の署名行（class="byline"）を H1 の直後に出す。
   日付は各ページの Article JSON-LD の datePublished / dateModified をそのまま使う。
2. SpeakableSpecification がないページに、WebPage（なければ Article）ノードの
   speakable として h1 を指定する（他ページと同じ形。新しい文言は足さない）。
3. GTM（www.googletagmanager.com）への preconnect / dns-prefetch がないページに足す。
4. growth-r20 の CSS を読み込みながら、その CSS のクラスを1つも使っていないページから
   読み込みを外す（このCSSはクラス指定だけで、JSからも参照されない）。

使い方:
    python3 tools/d128_eeat_speed.py           # 適用
    python3 tools/d128_eeat_speed.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
GTM = "https://www.googletagmanager.com"
GROWTH = re.compile(r'<link[^>]*href="/assets/growth-r20-[0-9a-f]+\.css"[^>]*/?>')


def ja(d: str) -> str:
    y, m, dd = d.split("-")
    return f"{int(y)}年{int(m)}月{int(dd)}日"


def nodes_of(d):
    if isinstance(d, dict):
        g = d.get("@graph")
        return g if isinstance(g, list) else [d]
    return d if isinstance(d, list) else []


def article_dates(raw: str) -> tuple[str, str] | None:
    for js in LD.findall(raw):
        try:
            d = json.loads(js)
        except ValueError:
            continue
        for n in nodes_of(d):
            if isinstance(n, dict) and n.get("@type") in ("Article", "BlogPosting") \
                    and n.get("datePublished") and n.get("dateModified"):
                return n["datePublished"][:10], n["dateModified"][:10]
    return None


def fix_byline(rel: str, raw: str) -> str:
    if not rel.startswith("study-guides/") or rel.count("/") != 1:
        return raw
    if 'class="byline"' in raw or raw.count("</h1>") != 1:
        return raw
    dates = article_dates(raw)
    if not dates:
        return raw
    pub, mod = dates
    line = (f'<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）'
            f'｜公開日：<time datetime="{pub}">{ja(pub)}</time> ｜ 更新日：<time datetime="{mod}">{ja(mod)}</time></p>')
    return raw.replace("</h1>", "</h1>" + line, 1)


def fix_speakable(raw: str) -> str:
    if '"SpeakableSpecification"' in raw or "<h1" not in raw:
        return raw
    done = False

    def sub(m: re.Match) -> str:
        nonlocal done
        if done:
            return m.group(0)
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        target = None
        for want in ("WebPage", "Article"):
            for n in nodes_of(d):
                t = n.get("@type") if isinstance(n, dict) else None
                if t == want or (isinstance(t, list) and want in t):
                    target = n
                    break
            if target:
                break
        if not target:
            return m.group(0)
        target["speakable"] = {"@type": "SpeakableSpecification", "cssSelector": ["h1"]}
        done = True
        return ('<script type="application/ld+json">'
                + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>")

    return LD.sub(sub, raw)


def fix_gtm(raw: str) -> str:
    if GTM not in raw or "</head>" not in raw:
        return raw
    head = raw.split("</head>", 1)[0]
    if f'rel="preconnect" href="{GTM}"' in head or f'href="{GTM}" rel="preconnect"' in head:
        return raw
    m = re.search(r'<link[^>]*rel="stylesheet"[^>]*>', head)
    if not m:
        return raw
    tag = f'<link rel="preconnect" href="{GTM}"/><link rel="dns-prefetch" href="{GTM}"/>'
    return raw[:m.start()] + tag + raw[m.start():]


def growth_classes() -> set[str]:
    for f in (PUBLIC / "assets").glob("growth-r20-*.css"):
        css = re.sub(r"/\*.*?\*/", "", f.read_text(encoding="utf-8"), flags=re.S)
        return set(re.findall(r"\.([A-Za-z][\w-]+)", css)) - {"btn"}
    return set()


def fix_growth(raw: str, classes: set[str]) -> str:
    if not classes or not GROWTH.search(raw):
        return raw
    used = {c for v in re.findall(r'class="([^"]*)"', raw) for c in v.split()}
    if classes & used:
        return raw
    return GROWTH.sub("", raw)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    classes = growth_classes()
    counts = {"byline": 0, "speakable": 0, "gtm": 0, "growth": 0}
    changed = 0
    for f in sorted(PUBLIC.rglob("index.html")):
        rel = str(f.parent.relative_to(PUBLIC))
        raw = f.read_text(encoding="utf-8")
        if 'name="robots" content="noindex' in raw:
            continue
        new = raw
        for k, fn in (("byline", lambda s: fix_byline(rel, s)), ("speakable", fix_speakable),
                      ("gtm", fix_gtm), ("growth", lambda s: fix_growth(s, classes))):
            nxt = fn(new)
            if nxt != new:
                counts[k] += 1
                new = nxt
        if new != raw:
            changed += 1
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d128 eeat_speed: {'未適用' if a.check else '更新'} {changed}ページ {counts}")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
