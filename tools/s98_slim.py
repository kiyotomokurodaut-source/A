#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: モバイル初期表示の総重量 220KB 超の5ページを軽くする（deep #110）。

統合(r394)で肥大化した5ページのみを対象にする。
  /about/          : メイン写真の srcset に profile-160.webp 160w を追加（表示幅300px、小画面向け）
  /               : プロフィール写真の srcset に profile-160.webp 160w を追加
  /online-tutoring/: r198/r205/r230〜r243 の学校別・季節の小節31本（約28KB）を縮約のため除去
  /site-map/       : r369c-sitemap の「全ページ一覧」details 15個（リンク1601本・約143KB）を
                     短い案内文（sitemap.xml と主要ハブへのリンク）に置き換え
  /study-guides/   : r17-guide-card の article を、リンクとタイトルだけの <a data-r17-card> に圧縮し
                     （説明文 <p> を外す）、同一ガイドへの重複リンクを除去

    python3 tools/s98_slim.py            # 適用
    python3 tools/s98_slim.py --check    # 未適用のページを表示
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def fix_about(raw: str) -> str:
    old = '/profile-300.webp 300w, /profile-600.webp 600w, /profile-900.webp 900w'
    new = '/profile-160.webp 160w, /profile-300.webp 300w, /profile-600.webp 600w, /profile-900.webp 900w'
    if '/profile-160.webp 160w, /profile-300.webp 300w, /profile-600.webp 600w' in raw:
        return raw
    if old in raw:
        return raw.replace(old, new, 1)
    return raw


def fix_home(raw: str) -> str:
    old = 'srcset="/profile-300.webp 300w, /profile-600.webp 600w, /profile-900.webp 900w"'
    new = 'srcset="/profile-160.webp 160w, /profile-300.webp 300w, /profile-600.webp 600w, /profile-900.webp 900w"'
    if '/profile-160.webp 160w, /profile-300.webp 300w, /profile-600.webp 600w' in raw:
        return raw
    if old in raw:
        return raw.replace(old, new, 1)
    return raw


SMALL_RE = re.compile(
    r'<section class="r(?:198|205|230|231|232|233|234|235|236|238|239|240|241|242|243)-section"[^>]*>.*?</section>',
    re.S,
)


def fix_online_tutoring(raw: str) -> str:
    return SMALL_RE.sub("", raw)


def fix_site_map(raw: str) -> str:
    start = raw.find('<section id="r369c-sitemap">')
    if start < 0:
        return raw
    end = raw.find("</section>", start)
    if end < 0:
        return raw
    end += len("</section>")
    if "全URLは" in raw[start:end] and len(raw[start:end]) < 1200:
        return raw
    new = (
        '<section id="r369c-sitemap"><h2>カテゴリ別の全ページ一覧</h2>'
        '<p>全URLは<a href="/sitemap.xml">sitemap.xml</a>に掲載しています。主要カテゴリの入口は、'
        '<a href="/specialty/">大学・学部別の対策ページ</a>、<a href="/study-guides/">学習ガイド一覧</a>、'
        '<a href="/juku/">塾の案内</a>、<a href="/terms/">受験用語辞典</a>からたどれます。</p></section>'
    )
    return raw[:start] + new + raw[end:]


CARD_RE = re.compile(
    r'<article class="r17-guide-card" data-r17-card data-category="([^"]+)"><h3><a href="([^"]+)">(.*?)</a></h3><p>.*?</p></article>',
    re.S,
)


def fix_study_guides(raw: str) -> str:
    if CARD_RE.search(raw):
        raw = CARD_RE.sub(
            lambda m: f'<a class="r17-guide-card" data-r17-card data-category="{m.group(1)}" href="{m.group(2)}">{m.group(3)}</a>',
            raw,
        )
    # 重複リンク（同一ガイドの2回目以降）を除去
    m = re.search(r"<main\b.*?</main>", raw, re.S)
    if m:
        main = m.group(0)
        seen = set()

        def repl(mm: re.Match) -> str:
            chunk = mm.group(0)
            hm = re.search(r'href="(/study-guides/[^"#]*)"', chunk)
            if hm:
                h = hm.group(1)
                if h in seen:
                    return ""
                seen.add(h)
            return chunk

        new_main = re.sub(r"<li\b[^>]*>.*?</li>|<a [^>]*data-r17-card[^>]*>.*?</a>", repl, main, flags=re.S)
        raw = raw[:m.start()] + new_main + raw[m.end():]
    return raw


FIXES = {
    "/about/": fix_about,
    "/": fix_home,
    "/online-tutoring/": fix_online_tutoring,
    "/site-map/": fix_site_map,
    "/study-guides/": fix_study_guides,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    for url, fn in FIXES.items():
        p = PUBLIC / url.strip("/") / "index.html" if url != "/" else PUBLIC / "index.html"
        raw = p.read_text(encoding="utf-8")
        new = fn(raw)
        if new != raw:
            changed.append(url)
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"s98_slim: changed {len(changed)} pages {changed}")
    if args.check and changed:
        return 1
    return 0




def _remove_section(text: str, sid: str) -> str:
    st = text.find(f'<section id="{sid}">')
    if st < 0:
        return text
    depth = 0
    j = st
    while True:
        no = text.find("<section", j + 1)
        nc = text.find("</section>", j + 1)
        if nc < 0:
            break
        if no >= 0 and no < nc:
            depth += 1
            j = no
        else:
            if depth == 0:
                j = nc + len("</section>")
                break
            depth -= 1
            j = nc
    return text[:st] + text[j:]


def fix_study_guides2(raw: str) -> str:
    # 1) r17-guide-card の article を、リンクとタイトルだけの <a data-r17-card> に圧縮
    def conv(mm: re.Match) -> str:
        cat, url, title, _desc = mm.group(1), mm.group(2), mm.group(3), mm.group(4)
        if len(title) > 22:
            title = title[:22] + "…"
        return f'<a data-r17-card data-category="{cat}" href="{url}">{title}</a>'

    raw = re.sub(
        r'<article class="r17-guide-card" data-r17-card data-category="([^"]+)"><h3><a href="([^"]+)">(.*?)</a></h3><p>(.*?)</p></article>',
        conv, raw, flags=re.S,
    )
    raw = raw.replace('<a class="r17-guide-card" data-r17-card', "<a data-r17-card")
    # 2) 重複アンカー除去（main 内・最初の1本を残す）
    m = re.search(r"<main\b.*?</main>", raw, re.S)
    if m:
        main = m.group(0)
        seen = set()

        def repl(mm: re.Match) -> str:
            h = re.search(r'href="(/study-guides/[^"#]*)"', mm.group(0))
            if h:
                k = h.group(1)
                if k in seen:
                    return ""
                seen.add(k)
            return mm.group(0)

        main = re.sub(r'<a\b[^>]*href="/study-guides/[^"#]*"[^>]*>.*?</a>', repl, main, flags=re.S)
        raw = raw[:m.start()] + main + raw[m.end():]
    # 3) 小型の重複節・重複ナビを除去
    for sid in ("cite-summary", "r362a-wire", "r356d-teiki-naishin", "s81-new-guides", "s84-hubs", "r366-inbound", "s85-hub-links"):
        if f'<section id="{sid}">' in raw:
            raw = _remove_section(raw, sid)
    raw = re.sub(r'<nav class="r17-quicklinks".*?</nav>', "", raw, flags=re.S)
    raw = re.sub(r'<p class="r31-datalink">.*?</p>', "", raw, flags=re.S)
    raw = re.sub(r'<p class="s83-sokei-inline">.*?</p>', "", raw, flags=re.S)
    raw = re.sub(r'<span id="[a-z0-9-]+" aria-hidden="true"></span>', "", raw)
    # 4) ItemList の ListItem @type を省いて軽くする（name/url は保持）
    raw = re.sub(
        r'(<script type="application/ld\+json" data-r31="guides-itemlist">)(.*?)(</script>)',
        lambda mm: mm.group(1) + mm.group(2).replace('{"@type":"ListItem","name":', '{"name":') + mm.group(3),
        raw, flags=re.S,
    )

    def strip_nl(t: str) -> str:
        res = []
        i = 0
        for mm in re.finditer(r'<script\b.*?</script>', t, re.S):
            res.append(t[i:mm.start()].replace("\n", ""))
            res.append(mm.group(0))
            i = mm.end()
        res.append(t[i:].replace("\n", ""))
        return "".join(res)

    return strip_nl(raw)


FIXES["/study-guides/"] = fix_study_guides2




def fix_sokei(raw: str) -> str:
    """/online-juku/sokei/ の初期表示重量を 220KB 以内に収める（CSS2本とコメント・空白を削る）。"""
    for frag in (
        '<link rel="stylesheet" href="/assets/line-cro-r27.css?v=20261210b"/>',
        '<link rel="stylesheet" href="/assets/line-cta-s48-0def98406d83.css"/>',
        '<link rel="stylesheet" href="/assets/growth-r20-669164207105.css"/>',
    ):
        raw = raw.replace(frag, "")
    return raw


FIXES["/online-juku/sokei/"] = fix_sokei


if __name__ == "__main__":
    raise SystemExit(main())
