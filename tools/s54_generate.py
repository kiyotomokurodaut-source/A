#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第54弾: C14 学習計画 `/plan/` 7本と、C15/C17 の学習ガイド8本。

    python3 tools/s54_generate.py            # 生成＋導線
    python3 tools/s54_generate.py --check    # 生成せず、仕様だけ確認

作るページ（15本）:
    /plan/（ピラー）と keikakuhyou・1week-chuugakusei・moshi-fukushuu・
    hensachi-ageru・kiroku・kakomon-nannen
    /study-guides/{futoko-daigaku-juken, juku-ikenai-online,
    tsushinsei-daigaku-juken, juku-awanai-ko, juken-oya-dekirukoto,
    moshi-kekka-mikata, kodomo-yaruki-koekake, juku-dai-takai-tomobataraki}

導線:
    * /site-map/ に「受験の学習計画・記録」と「不登校・通信制・保護者」の節
    * /study-guides/ のカード一覧に8本と案内
    * 既存ページから文脈リンク（被リンク3〜5本を確保）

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
import s54_common as S54  # noqa: E402
import s54_guides_a as G1  # noqa: E402
import s54_guides_b as G2  # noqa: E402
import s54_guides_c as G3  # noqa: E402
import s54_plan_a as P1  # noqa: E402
import s54_plan_b as P2  # noqa: E402
import s54_plan_c as P3  # noqa: E402

PILLARS = [P1.PLAN_PILLAR_SPEC]
PLAN_PAGES = [P1.KEIKAKUHYOU, P1.ONEWEEK, P2.MOSHI_FUKUSHUU, P2.HENSACHI,
              P2.KIROKU, P3.KAKOMON_NANNEN]
GUIDE_PAGES = [G1.FUTOKO_DAIGAKU, G1.JUKU_IKENAI, G1.TSUSHINSEI,
               G2.AWANAI_KO, G2.OYA_DEKIRUKOTO, G2.MOSHI_KEKKA,
               G3.KOEKAKE, G3.JUKU_DAI]
PAGES = PLAN_PAGES + GUIDE_PAGES

PLAN_MAP_START = "<!-- s54:plan-site-map:start -->"
PLAN_MAP_END = "<!-- s54:plan-site-map:end -->"
GUIDE_MAP_START = "<!-- s54:guide-site-map:start -->"
GUIDE_MAP_END = "<!-- s54:guide-site-map:end -->"


def _lis(items) -> str:
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def plan_section() -> str:
    return (PLAN_MAP_START
            + "<section><h2>受験の学習計画・模試の復習・記録</h2><ul>"
            '<li><a href="/plan/">受験の学習計画（ピラー）</a></li>'
            + _lis(S54.PLAN_CHILDREN) + _lis(S54.PLAN_EXISTING)
            + "</ul></section>" + PLAN_MAP_END)


def guide_section() -> str:
    rows = "".join(f'<li><a href="{u}">{label}</a></li>'
                   for u, label, _d in S54.GUIDES_CHILDREN)
    return (GUIDE_MAP_START
            + "<section><h2>不登校・通信制・保護者の学習ガイド</h2><ul>"
            + rows + "</ul></section>" + GUIDE_MAP_END)


def wire_site_map() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    notes = []
    for start, end, block in ((PLAN_MAP_START, PLAN_MAP_END, plan_section()),
                              (GUIDE_MAP_START, GUIDE_MAP_END, guide_section())):
        if start in raw:
            head, rest = raw.split(start, 1)
            _, tail = rest.split(end, 1)
            raw = head + block + tail
        else:
            anchor = "<!-- s53:hikaku-site-map:end -->"
            if anchor not in raw:
                raise SystemExit("site-map: s53 marker not found")
            raw = raw.replace(anchor, anchor + block, 1)
        notes.append("site-map: 学習計画・不登校の節を追加")
    p.write_text(raw, encoding="utf-8")
    return notes


GUIDE_CARDS = (
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">計画・復習</span>'
    '<h3><a href="/study-guides/moshi-kekka-mikata/">'
    "模試の結果の見方｜黒田塾</a></h3>"
    "<p>結果票の5つの数字と、判定の読み方。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">保護者・学習支援</span>'
    '<h3><a href="/study-guides/futoko-daigaku-juken/">'
    "不登校から大学受験するとき｜黒田塾</a></h3>"
    "<p>出願資格・調査書・学習の組み方。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="choice">'
    '<span class="r17-category">塾選び</span>'
    '<h3><a href="/study-guides/juku-ikenai-online/">'
    "塾に行けないときのオンライン｜黒田塾</a></h3>"
    "<p>理由別に、オンラインで埋められること。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">保護者・学習支援</span>'
    '<h3><a href="/study-guides/tsushinsei-daigaku-juken/">'
    "通信制高校から大学受験するとき｜黒田塾</a></h3>"
    "<p>単位・レポート・調査書の確認。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="choice">'
    '<span class="r17-category">塾選び</span>'
    '<h3><a href="/study-guides/juku-awanai-ko/">'
    "塾が合わない子のタイプ別の合わせ方｜黒田塾</a></h3>"
    "<p>5類型と、調整と代わりの選び方。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">保護者・学習支援</span>'
    '<h3><a href="/study-guides/juken-oya-dekirukoto/">'
    "受験で親ができること｜黒田塾</a></h3>"
    "<p>できること4つと、親のストレスの分け方。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">保護者・学習支援</span>'
    '<h3><a href="/study-guides/kodomo-yaruki-koekake/">'
    "子どものやる気を引き出す声かけ｜黒田塾</a></h3>"
    "<p>3つの段階と、場面別の言い換え。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="choice">'
    '<span class="r17-category">塾選び</span>'
    '<h3><a href="/study-guides/juku-dai-takai-tomobataraki/">'
    "塾代が高いと感じるとき（共働き）｜黒田塾</a></h3>"
    "<p>月額・年間・年数と、送迎の時間。</p></article>")


def wire_guides_index() -> list[str]:
    notes = []
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s54:guides-note:start" not in raw:
        anchor = "<!-- s53:guides-note:end -->"
        if anchor not in raw:
            raise SystemExit("study-guides: s53 note not found")
        raw = raw.replace(anchor, anchor + S54.guides_note(), 1)
        notes.append("study-guides: 学習計画・不登校・保護者の案内を追加")
    if "moshi-kekka-mikata" not in raw:
        anchor = '<div class="r17-guides">'
        if anchor not in raw:
            raise SystemExit("study-guides: guide list not found")
        raw = raw.replace(anchor, anchor + GUIDE_CARDS, 1)
        notes.append("study-guides: カード8本を追加")
    p.write_text(raw, encoding="utf-8")
    return notes


# 既存ページ → 新ページ（文脈リンク）
XLINKS = {
    "/koko-juken/futoko/": (
        "<p>大学受験の段階で、出願資格・調査書・推薦の校内選考を確かめる手順は"
        '<a href="/study-guides/futoko-daigaku-juken/">不登校から大学受験するとき</a>'
        "にまとめています。</p>"),
    "/specialty/futoukou-tsushin/": (
        "<p>通信制の単位数・レポート・調査書の確認手順は"
        '<a href="/study-guides/tsushinsei-daigaku-juken/">通信制高校から大学受験するとき</a>'
        "で扱っています。</p>"),
    "/specialty/tsushin-kou/": (
        "<p>卒業要件の単位と、推薦の校内選考の確認手順は"
        '<a href="/study-guides/tsushinsei-daigaku-juken/">通信制高校から大学受験するとき</a>'
        "にまとめています。</p>"),
    "/hikaku/online-demerit/": (
        "<p>「塾に行けない」理由を5つに分け、オンラインで埋められる範囲を整理したものは"
        '<a href="/study-guides/juku-ikenai-online/">塾に行けないときのオンライン</a>'
        "にあります。</p>"),
    "/koko-juken/online/": (
        "<p>通えない理由から形態を選ぶ手順は"
        '<a href="/study-guides/juku-ikenai-online/">塾に行けないときのオンライン</a>'
        "で扱っています。</p>"),
    "/daigaku-juken/online/": (
        "<p>塾に通えない事情がある場合の、理由別の整理は"
        '<a href="/study-guides/juku-ikenai-online/">塾に行けないときのオンライン</a>'
        "にまとめています。</p>"),
    "/study-guides/juku-awanai-sign/": (
        "<p>サインが出たあと、タイプ別にどう合わせるかは"
        '<a href="/study-guides/juku-awanai-ko/">塾が合わない子のタイプ別の合わせ方</a>'
        "で扱っています。</p>"),
    "/study-guides/tenjuku-demerit/": (
        "<p>移る前に、タイプを確かめて調整する手順は"
        '<a href="/study-guides/juku-awanai-ko/">塾が合わない子のタイプ別の合わせ方</a>'
        "にまとめています。</p>"),
    "/study-guides/juku-tsuiteikenai/": (
        "<p>合わない原因がタイプにある場合の調整は"
        '<a href="/study-guides/juku-awanai-ko/">塾が合わない子のタイプ別の合わせ方</a>'
        "で扱っています。</p>"),
    "/for-parents/": (
        '<p class="s49-guides-note">受験期に親ができることの整理は'
        '<a href="/study-guides/juken-oya-dekirukoto/">受験で親ができること</a>、'
        "声かけの型は"
        '<a href="/study-guides/kodomo-yaruki-koekake/">子どものやる気を引き出す声かけ</a>'
        "にまとめています。</p>"),
    "/study-guides/parents-koekake/": (
        "<p>やる気の段階別の声かけと、学年による違いは"
        '<a href="/study-guides/kodomo-yaruki-koekake/">子どものやる気を引き出す声かけ</a>、'
        "親ができることの整理は"
        '<a href="/study-guides/juken-oya-dekirukoto/">受験で親ができること</a>に'
        "まとめています。</p>"),
    "/study-guides/parents-university-exam/": (
        "<p>親ができることを4つに絞り、分担とストレスの分け方をまとめたものは"
        '<a href="/study-guides/juken-oya-dekirukoto/">受験で親ができること</a>に'
        "あります。</p>"),
    "/study-guides/mock-exam-review/": (
        "<p>結果票の5つの数字の読み方は"
        '<a href="/study-guides/moshi-kekka-mikata/">模試の結果の見方</a>、'
        "復習を1週間で回す日程は"
        '<a href="/plan/moshi-fukushuu/">模試の復習の方法</a>にまとめています。</p>'),
    "/study-guides/parents-mock-exam-bad-result/": (
        "<p>結果票をどの順で読むかは"
        '<a href="/study-guides/moshi-kekka-mikata/">模試の結果の見方</a>に'
        "まとめています。</p>"),
    "/study-guides/chuugakusei-yaruki/": (
        "<p>家での声かけの型と、学年別の違いは"
        '<a href="/study-guides/kodomo-yaruki-koekake/">子どものやる気を引き出す声かけ</a>'
        "で扱っています。</p>"),
    "/hikaku/kobetsu-getsu-souba/": (
        "<p>共働きで送迎の時間も含めて費用を見直す場合は"
        '<a href="/study-guides/juku-dai-takai-tomobataraki/">塾代が高いと感じたとき</a>'
        "にまとめています。</p>"),
    "/study-guides/juku-hiyo-souba/": (
        "<p>送迎の時間をコストとして数え、家計の線を決める手順は"
        '<a href="/study-guides/juku-dai-takai-tomobataraki/">塾代が高いと感じたとき</a>'
        "で扱っています。</p>"),
    "/study-guides/weekly-study-plan/": (
        "<p>計画表を3枚に分ける作り方と、記入の7手順は"
        '<a href="/plan/keikakuhyou/">受験の計画表の作り方</a>、'
        "学習計画の全体は"
        '<a href="/plan/">受験の学習計画</a>にまとめています。</p>'),
    "/study-guides/mock-e-hantei-recovery/": (
        "<p>結果票の数字を、次の計画に戻す手順は"
        '<a href="/study-guides/moshi-kekka-mikata/">模試の結果の見方</a>に'
        "まとめています。</p>"),
    "/chugaku-juken/kakomon/": (
        "<p>過去問を何年分、何周するかの目安は"
        '<a href="/plan/kakomon-nannen/">過去問は何年分やるか</a>で'
        "扱っています。</p>"),
}


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{url}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s54:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<details class="mobile-menu wrap">' if False else
                                   '<!-- r31:hub-guides:start -->',
                                   '<!-- r31:related-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s54:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def _norm_spec(spec: dict) -> dict:
    """`sections` を1本のHTML文字列にそろえる。

    ページ定義では `+ tbl(...),` のあとに文字列を続けているため、閉じ括弧の
    あとのカンマでタプルになることがある。要素はすべて元の順の断片なので、
    順に連結すれば同じHTMLになる（内容は変ない）。
    """
    if isinstance(spec.get("sections"), (tuple, list)):
        spec["sections"] = "".join(spec["sections"])
    spec.setdefault("faq_heading", f"{spec['crumb']}についてよくある質問")
    return spec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PILLARS + PAGES:
        _norm_spec(spec)
        S49.check_spec(spec)

    if args.check:
        print(f"s54: 仕様 {len(PILLARS) + len(PAGES)}件 OK")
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
        print(f"{spec['path']:<48} 本文{chars:>5}字 FAQ{qa:>2} リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    for note in (wire_site_map() + wire_guides_index() + wire_xlinks()):
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s54: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
