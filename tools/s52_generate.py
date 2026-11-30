#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第52弾: C03の残り5本、志望校別の数学 `/school/` 5本、C05/C06の学習ガイド5本。

    python3 tools/s52_generate.py            # 生成＋導線
    python3 tools/s52_generate.py --check    # 生成せず、仕様と適用状況を確認

作るページ（15本）:
    C03: /daigaku-juken/{kyotsu-test, shouronbun, sogogata, juku-hiyou, itsukara}/
    C05/C06: /study-guides/{shogakusei-juku-seiseki, chuugakusei-yaruki,
             benkyou-shuukan, fukushuu-dekinai, kobetsu-seiseki-agaranai}/
    志望校別: /school/（ハブ）と todai-bunkei-sugaku・waseda-bunkei-sugaku・
             march-bunkei-sugaku・igakubu-sugaku

作り直すページ:
    * /daigaku-juken/ は配下15本＋志望校別4本の一覧で作り直す（s51 の render）

導線:
    * /site-map/ の大学受験の節に志望校別の数学を足す
    * /study-guides/ のカード一覧に5本を足す
    * /specialty/ に志望校別の数学への案内
    * 既存ページ（共通テスト・小論文・推薦・費用・東大数学・学部別など）から文脈リンク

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
import s51_daigaku_a as DA  # noqa: E402
import s52_common as S52  # noqa: E402
import s52_daigaku_a as D1  # noqa: E402
import s52_daigaku_b as D2  # noqa: E402
import s52_daigaku_c as D3  # noqa: E402
import s52_guides_a as G1  # noqa: E402
import s52_guides_b as G2  # noqa: E402
import s52_school_a as S1  # noqa: E402
import s52_school_b as S2  # noqa: E402

DAIGAKU_PAGES = [D1.KYOTSU, D1.SHOURONBUN, D2.SOGOGATA, D2.JUKU_HIYOU,
                 D3.ITSUKARA]
SCHOOL_PAGES = [S1.SCHOOL_HUB_SPEC, S1.TODAI, S1.WASEDA, S2.MARCH, S2.IGAKUBU]
GUIDE_PAGES = [G1.SHOGAKUSEI, G1.YARUKI, G1.SHUUKAN, G2.FUKUSHUU, G2.KOBETSU]

# 大学受験ピラーは、配下15本と志望校別4本の一覧で作り直す
DAIGAKU_PILLAR_SPEC = dict(DA.DAIGAKU_PILLAR_SPEC)
DAIGAKU_PILLAR_SPEC["children"] = S52.DAIGAKU_CHILDREN
DAIGAKU_PILLAR_SPEC["index_block"] = S52.daigaku_index_block()

PILLARS = [DAIGAKU_PILLAR_SPEC]
PAGES = DAIGAKU_PAGES + SCHOOL_PAGES + GUIDE_PAGES

S51_START = "<!-- s51:daigaku-site-map:start -->"
S51_END = "<!-- s51:daigaku-site-map:end -->"


def _lis(items) -> str:
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def s51_section() -> str:
    school = "".join(
        f'<li><a href="{u}">{label}</a></li>' for u, label in S52.SCHOOL_CHILDREN)
    return (S51_START
            + "<section><h2>大学受験（塾・受験の進め方）</h2><ul>"
            '<li><a href="/daigaku-juken/">大学受験の塾と学習設計（ピラー）</a></li>'
            + _lis(S52.DAIGAKU_CHILDREN) + _lis(S52.DAIGAKU_EXISTING)
            + "</ul><h3>志望校別の数学</h3><ul>"
            '<li><a href="/school/">志望校別の数学の一覧</a></li>'
            + school
            + "</ul></section>" + S51_END)


# 既存ページ → 新ページ（文脈リンク）
XLINKS = {
    "/study-guides/seiseki-agaranai/": (
        '<p>小学生の場合の見分け方は'
        '<a href="/study-guides/shogakusei-juku-seiseki/">小学生の塾の成績が'
        "上がらないとき</a>、個別指導で上がらない場合の点検は"
        '<a href="/study-guides/kobetsu-seiseki-agaranai/">個別指導で成績が'
        "上がらないとき</a>で扱っています。</p>"),
    "/study-guides/homework-priorities/": (
        '<p>解き直しの型は'
        '<a href="/study-guides/fukushuu-dekinai/">復習ができない子</a>、'
        "毎日の型は"
        '<a href="/study-guides/benkyou-shuukan/">勉強の習慣がつかないとき</a>'
        "にまとめています。</p>"),
    "/study-guides/yaruki-tatenaoshi/": (
        '<p>中学生の生活（部活・スマホ・睡眠）から立て直す場合は'
        '<a href="/study-guides/chuugakusei-yaruki/">中学生の勉強のやる気が'
        "出ないとき</a>を参照してください。</p>"),
    "/study-guides/juku-yametai/": (
        '<p>個別指導で上がらないまま、辞めるか迷っている場合は'
        '<a href="/study-guides/kobetsu-seiseki-agaranai/">個別指導で成績が'
        "上がらないとき</a>が、5つの数字での点検と判断の順番を扱っています。</p>"),
    "/study-guides/shoronbun-kakikata/": (
        '<p>時間配分と練習量の設計は'
        '<a href="/daigaku-juken/shouronbun/">大学受験の小論文対策</a>で'
        "扱っています。</p>"),
    "/specialty/kyotsu-test/": (
        '<p>科目の優先順位と1年のカレンダーは'
        '<a href="/daigaku-juken/kyotsu-test/">共通テスト対策の年間設計</a>に'
        "まとめています。</p>"),
    "/study-guides/suisen-itsukara/": (
        '<p>書類・面接・小論文を出願から逆算する順番は'
        '<a href="/daigaku-juken/sogogata/">総合型選抜の対策</a>で'
        "扱っています。</p>"),
    "/study-guides/sogogata-ippan-ryoritsu/": (
        '<p>書類3種類と面接の準備は'
        '<a href="/daigaku-juken/sogogata/">総合型選抜の対策</a>に'
        "まとめています。</p>"),
    "/study-guides/juku-hiyo-souba/": (
        '<p>大学受験の12・24・36か月の総額は'
        '<a href="/daigaku-juken/juku-hiyou/">大学受験の塾の費用</a>で'
        "計算しています。</p>"),
    "/study-guides/gakuhi/": (
        '<p>塾の費用だけを年間の総額で見る場合は'
        '<a href="/daigaku-juken/juku-hiyou/">大学受験の塾の費用</a>を'
        "参照してください。</p>"),
    "/study-guides/juku-itsukara/": (
        '<p>予備校（集団）の開始時期は'
        '<a href="/daigaku-juken/itsukara/">大学受験の予備校はいつから</a>で、'
        "進度と季節講習から判断する形を扱っています。</p>"),
    "/study-guides/yobiko-vs-kojinjuku/": (
        '<p>予備校に入る時期の判断は'
        '<a href="/daigaku-juken/itsukara/">大学受験の予備校はいつから</a>に'
        "まとめています。</p>"),
    "/study-guides/todai-bunkei-math-strategy/": (
        '<p>50年・200問の出題分野から優先単元を決める手順は'
        '<a href="/school/todai-bunkei-sugaku/">東大文系数学の対策</a>で'
        "扱っています。</p>"),
    "/data/todai-bunkei-math-50years/": (
        '<p>このデータを使った対策の組み立ては'
        '<a href="/school/todai-bunkei-sugaku/">東大文系数学の対策</a>に'
        "まとめています。</p>"),
    "/specialty/todai-bunkei/": (
        '<p>数学だけを50年分の出題分野から組み立てる場合は'
        '<a href="/school/todai-bunkei-sugaku/">東大文系数学の対策</a>を'
        "参照してください。</p>"),
    "/specialty/waseda/": (
        '<p>文系数学の学部別の方式と併願設計は'
        '<a href="/school/waseda-bunkei-sugaku/">早稲田の文系数学の対策</a>で'
        "扱っています。</p>"),
    "/specialty/march/": (
        '<p>5大学の方式を並べた数学の対策は'
        '<a href="/school/march-bunkei-sugaku/">MARCHの文系数学の対策</a>に'
        "まとめています。</p>"),
    "/specialty/igakubu-juku/": (
        '<p>数学の完答を狙わない設計と時間配分は'
        '<a href="/school/igakubu-sugaku/">医学部の数学の対策</a>で'
        "扱っています。</p>"),
    "/study-guides/careless-mistake/": (
        '<p>解き直しの型（印の3種類と3層）は'
        '<a href="/study-guides/fukushuu-dekinai/">復習ができない子</a>に'
        "まとめています。</p>"),
    "/study-guides/eitango-teichaku/": (
        '<p>単語の復習をどの間隔で回すかは'
        '<a href="/study-guides/fukushuu-dekinai/">復習ができない子</a>で'
        "扱っています。</p>"),
    "/study-guides/taicho-suimin-mental/": (
        '<p>生活から立て直す順番は'
        '<a href="/study-guides/chuugakusei-yaruki/">中学生の勉強のやる気が'
        "出ないとき</a>、毎日の型は"
        '<a href="/study-guides/benkyou-shuukan/">勉強の習慣がつかないとき</a>'
        "にまとめています。</p>"),
    "/study-guides/weekly-study-plan/": (
        '<p>計画を続けるための記録と見直しは'
        '<a href="/study-guides/benkyou-shuukan/">勉強の習慣がつかないとき</a>'
        "で扱っています。</p>"),
    "/nantonaku/tsutaekata/": (
        '<p>やる気が出ないまま辞めたいと言われた場合は'
        '<a href="/study-guides/chuugakusei-yaruki/">中学生の勉強のやる気が'
        "出ないとき</a>を先に読んでください。</p>"),
    "/study-guides/choosing-a-juku/": (
        '<p>個別指導で上がらないときの点検は'
        '<a href="/study-guides/kobetsu-seiseki-agaranai/">個別指導で成績が'
        "上がらないとき</a>にまとめています。</p>"),
    "/study-guides/juku-tsuiteikenai/": (
        '<p>個別指導で上がらない場合の5つの数字は'
        '<a href="/study-guides/kobetsu-seiseki-agaranai/">個別指導で成績が'
        "上がらないとき</a>で扱っています。</p>"),
    "/study-guides/kobetsu-vs-shudan/": (
        '<p>個別指導で上がらないときの5つの数字は'
        '<a href="/study-guides/kobetsu-seiseki-agaranai/">個別指導で成績が'
        "上がらないとき</a>にまとめています。</p>"),
}

# 新ページの被リンクを確保するための追加（ピラー以外の入口）
INBOUND: list[tuple[str, str]] = []

SPECIALTY_BLOCK = (
    '<!-- s52:school-link:start -->'
    '<p class="s49-guides-note">数学を1科目に絞った志望校別の対策（東大文系・'
    "早稲田・MARCH・医学部）は"
    '<a href="/school/">志望校別の数学</a>にまとめています。'
    "国語・英語・社会を含めた対策は、このページの一覧から選んでください。</p>"
    "<!-- s52:school-link:end -->")

GUIDE_CARDS = (
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">成績・習慣</span>'
    '<h3><a href="/study-guides/shogakusei-juku-seiseki/">'
    "小学生の塾の成績が上がらないとき｜黒田塾</a></h3>"
    "<p>学校か塾か、土台の3つ、宿題の点検。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">成績・習慣</span>'
    '<h3><a href="/study-guides/chuugakusei-yaruki/">'
    "中学生の勉強のやる気が出ないとき｜黒田塾</a></h3>"
    "<p>睡眠・部活・スマホと、5分の始め方。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="planning">'
    '<span class="r17-category">計画・復習</span>'
    '<h3><a href="/study-guides/benkyou-shuukan/">'
    "勉強の習慣がつかないとき｜黒田塾</a></h3>"
    "<p>きっかけと記録で作る、1日の固定点。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="planning">'
    '<span class="r17-category">計画・復習</span>'
    '<h3><a href="/study-guides/fukushuu-dekinai/">'
    "復習ができない子｜黒田塾</a></h3>"
    "<p>印の3種類と、解き直しの3層。</p></article>"
    '<article class="r17-guide-card" data-r17-card data-category="choice">'
    '<span class="r17-category">塾選び</span>'
    '<h3><a href="/study-guides/kobetsu-seiseki-agaranai/">'
    "個別指導で成績が上がらないとき｜黒田塾</a></h3>"
    "<p>5つの数字での点検と、続ける・変える・やめる。</p></article>")

GUIDES_NOTE = (
    '<!-- s52:guides-note:start -->'
    '<p class="s49-guides-note">成績が上がらない・やる気が出ない・習慣が'
    "つかない場合は、原因の切り分けを"
    '<a href="/study-guides/shogakusei-juku-seiseki/">小学生</a>・'
    '<a href="/study-guides/chuugakusei-yaruki/">中学生</a>・'
    '<a href="/study-guides/kobetsu-seiseki-agaranai/">個別指導</a>の'
    "3本で扱っています。</p><!-- s52:guides-note:end -->")


def rewrite_block(raw: str, start: str, end: str, block: str) -> tuple[str, bool]:
    if start in raw and end in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        return head + block + tail, True
    return raw, False


def wire_sitemap() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    raw, hit = rewrite_block(raw, S51_START, S51_END, s51_section())
    if not hit:
        raise SystemExit("site-map: s51 markers not found")
    p.write_text(raw, encoding="utf-8")
    return ["site-map: 大学受験の節を15本＋志望校別5本に更新"]


def wire_guides_index() -> list[str]:
    notes = []
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s52:guides-note:start" not in raw:
        anchor = "<!-- s51:guides-note:end -->"
        if anchor not in raw:
            raise SystemExit("study-guides: s51 note not found")
        raw = raw.replace(anchor, anchor + GUIDES_NOTE, 1)
        notes.append("study-guides: C05/C06の案内を追加")
    if "shogakusei-juku-seiseki" not in raw:
        anchor = '<div class="r17-guides">'
        if anchor not in raw:
            raise SystemExit("study-guides: guide list not found")
        raw = raw.replace(anchor, anchor + GUIDE_CARDS, 1)
        notes.append("study-guides: カード5本を追加")
    p.write_text(raw, encoding="utf-8")
    return notes


def wire_specialty() -> list[str]:
    p = PUBLIC / "specialty" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s52:school-link" in raw:
        return []
    anchor = "<h2>試験種別・学年別の専門対策ページ</h2>"
    if anchor not in raw:
        raise SystemExit("specialty: anchor not found")
    raw = raw.replace(anchor, SPECIALTY_BLOCK + anchor, 1)
    p.write_text(raw, encoding="utf-8")
    return ["specialty: 志望校別の数学への案内を追加"]


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s52:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<!-- r31:hub-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s52:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def wire_inbound() -> list[str]:
    notes = []
    for url, block in INBOUND:
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s52:inbound" in raw:
            continue
        anchor = '<section id="faq">'
        if anchor not in raw:
            raise SystemExit(f"{url}: inbound anchor not found")
        raw = raw.replace(anchor, f"<!-- s52:inbound -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"inbound: {url}")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PILLARS + PAGES:
        S49.check_spec(spec)

    if args.check:
        print(f"s52: 仕様 {len(PAGES) + len(PILLARS)}件 OK")
        for spec in PILLARS + PAGES:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in PILLARS + PAGES:
        html = S51.render(spec)  # s49の組み立て（ピラーの記事一覧を差し込む）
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

    for note in (wire_sitemap() + wire_guides_index() + wire_specialty()
                 + wire_xlinks() + wire_inbound()):
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s52: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
