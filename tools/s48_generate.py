#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第48弾: 「なんとなく塾に通う」14ページと /about/naming/ を生成し、導線を配線する。

    python3 tools/s48_generate.py            # 生成＋導線
    python3 tools/s48_generate.py --check    # 生成せず、前提と適用状況だけ確認

作るページ:
    /nantonaku/                       ピラー（4類型・10点判断）
    /nantonaku/seiseki/ ほか12本
    /about/naming/                    同名塾の判別（C18）

導線:
    * /site-map/ に「なんとなく塾に通う」の節と、/about/naming/ の行
    * /about/ の #naming 節から /about/naming/ へ
    * トップの学習ガイド導線に /nantonaku/ を1本
    * /study-guides/ の冒頭に /nantonaku/ への案内
    * 既存6ページのFAQ直前に、文脈リンクを1段落

何度実行しても同じ結果になる（マーカーがあれば何もしない）。ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s48_common as C  # noqa: E402
import s48_naming as N  # noqa: E402
import s48_nantonaku_a as A  # noqa: E402
import s48_nantonaku_b as B  # noqa: E402
import s48_nantonaku_c as D  # noqa: E402
import s48_nantonaku_d as E  # noqa: E402

PAGES = [A.PILLAR, A.SEISEKI, A.YAMERU, A.TSUTAEKATA,
         B.MOTTAINAI, B.SHU1,
         D.IMI, D.CHUUGAKUSEI, D.KAERU,
         E.HIYOU, E.YAMEDOKI, E.MOKUTEKI, E.TORIAEZU, E.NANTONAKU_SELF,
         N.NAMING]

SITEMAP_SECTION = (
    "<!-- s48:site-map:start -->"
    "<section><h2>なんとなく塾に通う（塾の見直し）</h2><ul>"
    '<li><a href="/nantonaku/">塾に「なんとなく」通う意味（4類型と判断表）</a></li>'
    + "".join(f'<li><a href="{u}">{label}</a></li>'
              for u, label in A.CHILDREN)
    + "</ul></section><!-- s48:site-map:end -->"
)

ABOUT_LINK = (
    '<!-- s48:about-naming:start -->'
    '<p>どの「黒田塾」かを見分ける4つの項目と、水戸市・行政書士講座・福岡市・'
    '大阪市の同名塾との違いは、'
    '<a href="/about/naming/">同名の塾・法人の見分け方</a>にまとめています。'
    "</p><!-- s48:about-naming:end -->"
)

HOME_LINK = ('<a href="/nantonaku/"><span>塾選び</span>なんとなく通う塾を見直す'
             '<span aria-hidden="true">↗</span></a>')

GUIDES_NOTE = (
    '<!-- s48:guides-note:start -->'
    '<p class="s48-guides-note">塾を続けるか辞めるか、目的が分からないときは'
    '<a href="/nantonaku/">なんとなく塾に通う</a>に、4類型の診断と10点満点の'
    "判断表をまとめています。</p><!-- s48:guides-note:end -->"
)

XLINKS = {
    "/study-guides/juku-yameru-timing/":
        '<p>辞めるかどうかを「なんとなく」で決めないために、'
        '<a href="/nantonaku/yameru-timing/">目的・演習・答案の3点で見るタイミング判断</a>と、'
        '<a href="/nantonaku/">なんとなく塾に通う意味（4類型）</a>もあわせて読んでください。</p>',
    "/study-guides/juku-yametai-tsutaekata/":
        '<p>伝える順番と、子どもから親・親から子ども・保護者から塾への3方向の例は、'
        '<a href="/nantonaku/tsutaekata/">塾を辞める伝え方</a>にまとめています。</p>',
    "/study-guides/juku-iminashi/":
        '<p>通っているのに成果が見えない場合は、'
        '<a href="/nantonaku/seiseki/">塾に行っているのに成績が上がらない3つの点検</a>と、'
        '<a href="/nantonaku/">なんとなく塾に通う意味</a>で原因を分けてください。</p>',
    "/study-guides/juku-awanai-sign/":
        '<p>合わないと感じたときに、塾を辞める前に変えられるものは'
        '<a href="/nantonaku/kaeru/">塾を変えるべきタイミング</a>に整理しています。</p>',
    "/study-guides/juku-hiyo-souba/":
        '<p>月謝を指導時間で割った単価と、12か月の総額の計算は'
        '<a href="/nantonaku/hiyoutaikouka/">塾の費用対効果の計算</a>にまとめています。</p>',
    "/study-guides/juku-yametai/":
        '<p>塾を辞めたい中学生・高校生本人向けの確かめ方は'
        '<a href="/nantonaku/nantonaku/">なんとなく塾に通っている人へ</a>にあります。</p>',
    "/juku/":
        '<p>通う目的が決まらないまま塾を選びそうな場合は、'
        '<a href="/nantonaku/mokuteki/">塾に通う目的がないとき</a>と'
        '<a href="/nantonaku/toriaezu/">とりあえず塾に入る前に確かめる5つ</a>を先に読んでください。</p>',
}


def route(path: Path) -> str:
    rel = path.relative_to(PUBLIC).as_posix()
    if rel == "index.html":
        return "/"
    return "/" + rel[: -len("index.html")] if rel.endswith("/index.html") else "/" + rel


def apply_links() -> list[str]:
    notes: list[str] = []

    # 1) サイトマップ
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s48:site-map:start" not in raw:
        anchor = '<section><h2>無料の学習ガイド</h2>'
        if anchor not in raw:
            raise SystemExit("site-map: anchor not found")
        raw = raw.replace(anchor, SITEMAP_SECTION + anchor, 1)
        # 講師紹介の行の直後に /about/naming/
        raw = raw.replace(
            '<li><a href="/about/">講師紹介</a></li>',
            '<li><a href="/about/">講師紹介</a></li>'
            '<li><a href="/about/naming/">同名の塾・法人の見分け方</a></li>', 1)
        p.write_text(raw, encoding="utf-8")
        notes.append("site-map: 節とnaming行を追加")

    # 2) /about/ の #naming 節
    p = PUBLIC / "about" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s48:about-naming:start" not in raw:
        i = raw.find('<section id="naming">')
        j = raw.find("</section>", i)
        if i < 0 or j < 0:
            raise SystemExit("about: naming section not found")
        raw = raw[:j] + ABOUT_LINK + raw[j:]
        p.write_text(raw, encoding="utf-8")
        notes.append("about: naming節にリンク")

    # 3) トップの学習ガイド導線
    p = PUBLIC / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s48:home-nantonaku" not in raw:
        anchor = '<nav class="guide-links" aria-label="無料学習ガイド">'
        if anchor not in raw:
            raise SystemExit("home: guide-links not found")
        raw = raw.replace(
            anchor,
            '<!-- s48:home-nantonaku -->' + anchor + HOME_LINK, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append("home: 学習ガイド導線に1本")

    # 4) /study-guides/ 冒頭
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s48:guides-note:start" not in raw:
        anchor = '<h2 id="r17-guide-list">'
        if anchor not in raw:
            raise SystemExit("study-guides: anchor not found")
        raw = raw.replace(anchor, GUIDES_NOTE + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append("study-guides: 案内を追加")

    # 5) 既存ページの文脈リンク
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s48:xlink" in raw:
            continue
        anchor = '<section id="faq">'
        if anchor not in raw:
            raise SystemExit(f"{url}: faq anchor not found")
        raw = raw.replace(anchor, f'<!-- s48:xlink -->{block}' + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PAGES:
        C.check_spec(spec)

    if args.check:
        print(f"s48: 仕様 {len(PAGES)}件 OK")
        for spec in PAGES:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in PAGES:
        html = C.render(spec)
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        problems = C.audit(spec, html)
        chars = len(C.body_text(html))
        links = len(C.internal_links(html))
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<32} 本文{chars:>5}字  リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    notes = apply_links()
    for n in notes:
        print("配線:", n)

    bad = [r for r in report if r[3]]
    print(f"s48: {len(PAGES)}ページ生成・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
