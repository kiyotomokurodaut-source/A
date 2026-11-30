#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第53弾: P5形態比較 `/hikaku/` 9本と C05/C06 の学習ガイド3本。

    python3 tools/s53_generate.py            # 生成＋導線
    python3 tools/s53_generate.py --check    # 生成せず、仕様と適用状況を確認

作るページ（12本）:
    /hikaku/（ピラー）と、online-demerit・kateikyoshi-juku・online-ryoukin・
    erabikata-chugakusei・taiken-jugyo・kobetsu-getsu-souba・yasui-online・joseikin
    /study-guides/{chuugakusei-juku-seiseki, juku-ittemo-nobinai, tenjuku-timing}/

導線:
    * /site-map/ に「塾の形態比較・費用」の節を足す
    * /study-guides/ にカード3本と案内を足す
    * 既存ページ（比較・費用・成績・転塾）から文脈リンクを張り、被リンクを確保する

何度実行しても同じ結果になる（マーカー間を差し替える）。ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
import s51_common as S51  # noqa: E402
import s53_common as S53  # noqa: E402
import s53_guides_a as G1  # noqa: E402
import s53_guides_b as G2  # noqa: E402
import s53_hikaku_a as H1  # noqa: E402
import s53_hikaku_b as H2  # noqa: E402
import s53_hikaku_c as H3  # noqa: E402

PILLARS = [H1.HIKAKU_PILLAR_SPEC]
HIKAKU_PAGES = [H1.ONLINE_DEMERIT, H1.KATEIKYOSHI, H2.ONLINE_RYOKIN,
                H2.ERABIKATA, H2.TAIKEN, H3.KOBETSU_GETSU, H3.YASUI,
                H3.JOSEIKIN]
GUIDE_PAGES = [G1.CHUUGAKUSEI_SEISEKI, G1.ITTEMO, G2.TENJUKU]
PAGES = HIKAKU_PAGES + GUIDE_PAGES

MAP_START = "<!-- s53:hikaku-site-map:start -->"
MAP_END = "<!-- s53:hikaku-site-map:end -->"


def site_map_section() -> str:
    rows = "".join(f'<li><a href="{u}">{label}</a></li>'
                   for u, label in S53.HIKAKU_CHILDREN)
    return (MAP_START
            + "<section><h2>塾の形態比較・費用（個別・集団・オンライン・家庭教師）</h2><ul>"
            '<li><a href="/hikaku/">塾の形態比較（ピラー）</a></li>'
            + rows
            + "</ul></section>" + MAP_END)


# 既存ページ → 新ページ（文脈リンク）
XLINKS = {
    "/study-guides/kobetsu-vs-shudan/": (
        "<p>4形態（個別・集団・オンライン・家庭教師）を同じ5つの軸で並べた表と、"
        "任せる範囲からの絞り方は"
        '<a href="/hikaku/">塾の形態比較</a>にまとめています。</p>'),
    "/study-guides/online-vs-taimen/": (
        "<p>オンラインのデメリットを5つの領域に分け、契約前に確かめる7項目は"
        '<a href="/hikaku/online-demerit/">オンライン塾のデメリット</a>で'
        "扱っています。</p>"),
    "/study-guides/yobiko-vs-kojinjuku/": (
        "<p>家庭教師と塾を、費用の作り方と受験情報の持ち方で比べたものは"
        '<a href="/hikaku/kateikyoshi-juku/">家庭教師と塾の比較</a>に'
        "まとめています。</p>"),
    "/study-guides/choosing-a-juku/": (
        "<p>体験授業で聞く12の質問と、面談の服装・断り方の例文は"
        '<a href="/hikaku/taiken-jugyo/">体験授業で聞くこと</a>、'
        "中学生の選び方は"
        '<a href="/hikaku/erabikata-chugakusei/">中学生の塾の選び方</a>に'
        "まとめています。</p>"),
    "/study-guides/online-tutoring-fees/": (
        "<p>学年・回数・期間から初年度の総額を出す計算と、形態別に同じ条件で"
        "並べる表は"
        '<a href="/hikaku/online-ryoukin/">オンライン個別指導の料金</a>で'
        "扱っています。</p>"),
    "/study-guides/private-tutoring-fees/": (
        "<p>月謝を5つの項目に分けた内訳と、1回あたりへの換算は"
        '<a href="/hikaku/kobetsu-getsu-souba/">個別指導塾の月額相場</a>に'
        "まとめています。</p>"),
    "/study-guides/juku-hiyo-souba/": (
        "<p>文部科学省の学習塾費を月あたりに直す計算と、月謝の内訳5項目は"
        '<a href="/hikaku/kobetsu-getsu-souba/">個別指導塾の月額相場</a>で'
        "扱っています。</p>"),
    "/study-guides/koukou-juku-hiyo/": (
        "<p>中学生の月謝を自分で積む計算と、1回あたりに換算して比べる方法は"
        '<a href="/hikaku/kobetsu-getsu-souba/">個別指導塾の月額相場</a>に'
        "まとめています。</p>"),
    "/study-guides/online-tutoring-vs-agency/": (
        "<p>オンラインの料金を、形態別に同じ条件で並べる表は"
        '<a href="/hikaku/online-ryoukin/">オンライン個別指導の料金</a>で'
        "扱っています。</p>"),
    "/study-guides/gakuhi/": (
        "<p>塾代に使える制度の種類と、自治体の窓口で確かめる手順は"
        '<a href="/hikaku/joseikin/">塾の助成金と兄弟割引</a>に'
        "まとめています。</p>"),
    "/chugaku-juken/juku-yasui/": (
        "<p>費用を抑える7つの順番と、削ってはいけない3つは"
        '<a href="/hikaku/yasui-online/">安いオンライン塾と費用を抑える順番</a>'
        "で扱っています。</p>"),
    "/study-guides/seiseki-agaranai/": (
        "<p>塾に通っている前提で、効果を5つの数字で測る方法は"
        '<a href="/study-guides/juku-ittemo-nobinai/">塾に行っても成績が上がらないとき</a>に'
        "まとめています。</p>"),
    "/study-guides/juku-iminashi/": (
        "<p>効果が出ているかを数字で確かめ、形を変える順番は"
        '<a href="/study-guides/juku-ittemo-nobinai/">塾に行っても成績が上がらないとき</a>'
        "で扱っています。</p>"),
    "/study-guides/kobetsu-seiseki-agaranai/": (
        "<p>個別指導で効果が出ないとき、5つの数字で測る手順は"
        '<a href="/study-guides/juku-ittemo-nobinai/">塾に行っても成績が上がらないとき</a>、'
        "中学生の見直しは"
        '<a href="/study-guides/chuugakusei-juku-seiseki/">中学生の塾の成績が上がらないとき</a>'
        "にまとめています。</p>"),
    "/study-guides/shogakusei-juku-seiseki/": (
        "<p>中学生の場合の見分け方（定期テスト・実力テスト・内申）は"
        '<a href="/study-guides/chuugakusei-juku-seiseki/">中学生で塾の成績が上がらないとき</a>'
        "にまとめています。</p>"),
    "/study-guides/teiki-test-juken-ryoritsu/": (
        "<p>内申とテストの関係から5教科の配分を見直す手順は"
        '<a href="/study-guides/chuugakusei-juku-seiseki/">中学生の塾の成績が上がらないとき</a>'
        "で扱っています。</p>"),
    "/study-guides/koukou-naishin/": (
        "<p>内申が動かないときに、塾のテスト対策とのずれを確かめる手順は"
        '<a href="/study-guides/chuugakusei-juku-seiseki/">中学生の塾の成績が上がらないとき</a>'
        "にまとめています。</p>"),
    "/study-guides/tenjuku-demerit/": (
        "<p>いつ移るか（学期の区切りと費用の二重）は"
        '<a href="/study-guides/tenjuku-timing/">転塾のタイミング</a>で'
        "扱っています。</p>"),
    "/study-guides/juku-yameru-timing/": (
        "<p>辞めるのではなく移る場合の時期と手順は"
        '<a href="/study-guides/tenjuku-timing/">転塾のタイミング</a>に'
        "まとめています。</p>"),
    "/study-guides/juku-awanai-sign/": (
        "<p>サインが2つ以上続いたときに、いつ移るかの判断は"
        '<a href="/study-guides/tenjuku-timing/">転塾のタイミング</a>で'
        "扱っています。</p>"),
    "/study-guides/juku-yametai-tsutaekata/": (
        "<p>移る時期と、転塾先に渡す情報は"
        '<a href="/study-guides/tenjuku-timing/">転塾のタイミング</a>に'
        "まとめています。</p>"),
    "/nantonaku/kaeru/": (
        "<p>学期の区切りと費用の二重を避ける時期は"
        '<a href="/study-guides/tenjuku-timing/">転塾のタイミング</a>で'
        "扱っています。</p>"),
    "/juku/": (
        '<p class="s49-guides-note">個別指導・集団・オンライン・家庭教師の'
        "4形態を同じ軸で並べた比較は"
        '<a href="/hikaku/">塾の形態比較</a>、費用の総額の出し方は'
        '<a href="/hikaku/online-ryoukin/">オンライン個別指導の料金</a>に'
        "まとめています。</p>"),
}


def rewrite_block(raw: str, start: str, end: str, block: str) -> tuple[str, bool]:
    if start in raw and end in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        return head + block + tail, True
    return raw, False


def wire_site_map() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if MAP_START in raw:
        raw, _ = rewrite_block(raw, MAP_START, MAP_END, site_map_section())
    else:
        anchor = "<!-- s48:site-map:end -->"
        if anchor not in raw:
            raise SystemExit("site-map: s48 marker not found")
        raw = raw.replace(anchor, anchor + site_map_section(), 1)
    p.write_text(raw, encoding="utf-8")
    return ["site-map: 塾の形態比較・費用の節を追加"]


GUIDE_CARDS = (
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">成績・習慣</span>'
    '<h3><a href="/study-guides/chuugakusei-juku-seiseki/">'
    "中学生の塾の成績が上がらないとき｜黒田塾</a></h3>"
    "<p>定期テスト・内申・5教科の配分から見直す。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">成績・習慣</span>'
    '<h3><a href="/study-guides/juku-ittemo-nobinai/">'
    "塾に行っても成績が上がらないとき｜黒田塾</a></h3>"
    "<p>効果を測る5つの数字と、変える前の順番。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="choice">'
    '<span class="r17-category">塾選び</span>'
    '<h3><a href="/study-guides/tenjuku-timing/">'
    "転塾のタイミング｜黒田塾</a></h3>"
    "<p>5つのサイン、学期の区切り、費用の二重を避ける。</p></article>")


def wire_guides_index() -> list[str]:
    notes = []
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s53:guides-note:start" not in raw:
        anchor = "<!-- s52:guides-note:end -->"
        if anchor not in raw:
            raise SystemExit("study-guides: s52 note not found")
        raw = raw.replace(anchor, anchor + S53.guides_note(), 1)
        notes.append("study-guides: 形態比較と成績の案内を追加")
    if "chuugakusei-juku-seiseki" not in raw:
        anchor = '<div class="r17-guides">'
        if anchor not in raw:
            raise SystemExit("study-guides: guide list not found")
        raw = raw.replace(anchor, anchor + GUIDE_CARDS, 1)
        notes.append("study-guides: カード3本を追加")
    p.write_text(raw, encoding="utf-8")
    return notes


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{url}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s53:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<!-- r31:hub-guides:start -->',
                                   '<!-- r31:related-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s53:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def _norm_spec(spec: dict) -> dict:
    """`sections` を1本のHTML文字列にそろえる。

    ページ定義では `+ tbl(...)` のあとに文字列を続ける形を取っているが、
    閉じ括弧のあとにカンマが付くとタプルになる。要素はすべて元の順で
    連続した断片なので、順に連結すれば同じHTMLになる（内容は変えない）。
    """
    if isinstance(spec.get("sections"), (tuple, list)):
        spec["sections"] = "".join(spec["sections"])
    return spec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PILLARS + PAGES:
        _norm_spec(spec)

    for spec in PILLARS + PAGES:
        S49.check_spec(spec)

    if args.check:
        print(f"s53: 仕様 {len(PAGES) + len(PILLARS)}件 OK")
        for spec in PILLARS + PAGES:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in PILLARS + PAGES:
        html = S51.render(spec)
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        problems = S49.audit(spec, html)
        chars = len(S49.body_text(html))
        links = len(S49.internal_links(html))
        qa = len(spec["qa"])
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<44} 本文{chars:>5}字 FAQ{qa:>2} リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    for note in (wire_site_map() + wire_guides_index() + wire_xlinks()):
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s53: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
