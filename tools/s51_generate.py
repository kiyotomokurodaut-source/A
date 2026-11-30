#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第51弾: C02高校受験の後半6本、C03大学受験ピラー＋前半10本を生成し、導線を配る。

    python3 tools/s51_generate.py            # 生成＋導線
    python3 tools/s51_generate.py --check    # 生成せず、仕様と適用状況を確認

作るページ（17本）:
    C02: /koko-juken/{shouronbun, futoko, chu2, chu1, suberidome, yametai}/
    C03: /daigaku-juken/（ピラー）と配下10本

ピラーの作り直し:
    * /koko-juken/ は配下14本の一覧で作り直す
    * /daigaku-juken/ は配下10本の一覧つきで新設

導線:
    * /site-map/ の高校受験の節を14本に作り直し、大学受験の節を足す
    * トップの学習ガイド導線に大学受験を1本
    * /study-guides/ の冒頭に大学受験の案内
    * 既存ページ（大学受験の塾選び・独学・秋から・予備校・個別・成績・
      学習計画・小論文・サービスページ）のFAQ直前に文脈リンク

何度実行しても同じ結果になる（マーカー間を差し替える）。ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s48_common as C  # noqa: E402
import s50_koko_a as KA  # noqa: E402
import s51_common as S51  # noqa: E402
import s51_daigaku_a as DA  # noqa: E402
import s51_daigaku_b as DB  # noqa: E402
import s51_daigaku_c as DC  # noqa: E402
import s51_daigaku_d as DD  # noqa: E402
import s51_koko_d as KD  # noqa: E402
import s51_koko_e as KE  # noqa: E402

KOKO_PAGES = [KD.SHOURONBUN, KD.FUTOKO, KD.CHU2,
              KE.CHU1, KE.SUBERIDOME, KE.YAMETAI]

DAIGAKU_PAGES = [DA.SANKOSHO_ROUTE, DA.RONIN,
                 DB.DOKUGAKU, DB.KO3_NATSU, DB.SEISEKI_AGARANAI,
                 DC.ONLINE, DC.KOBETSU, DC.KEIKAKU,
                 DD.TENSAKU, DD.IMINASI]

# 高校受験ピラーは、後半6本を足した14本の一覧で作り直す
KOKO_PILLAR_SPEC = dict(KA.KOKO_PILLAR_SPEC)
KOKO_PILLAR_SPEC["children"] = S51.KOKO_CHILDREN
KOKO_PILLAR_SPEC["index_block"] = S51.koko_index_block()

PILLARS = [KOKO_PILLAR_SPEC, DA.DAIGAKU_PILLAR_SPEC]
PAGES = KOKO_PAGES + DAIGAKU_PAGES

S50_START = "<!-- s50:koko-site-map:start -->"
S50_END = "<!-- s50:koko-site-map:end -->"
S51_START = "<!-- s51:daigaku-site-map:start -->"
S51_END = "<!-- s51:daigaku-site-map:end -->"


def _lis(items) -> str:
    return "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)


def s50_section() -> str:
    return (S50_START
            + "<section><h2>高校受験（塾・受験の進め方）</h2><ul>"
            '<li><a href="/koko-juken/">高校受験の3年間の設計（ピラー）</a></li>'
            + _lis(S51.KOKO_CHILDREN) + _lis(S51.KOKO_EXISTING)
            + "</ul></section>" + S50_END)


def s51_section() -> str:
    return (S51_START
            + "<section><h2>大学受験（塾・受験の進め方）</h2><ul>"
            '<li><a href="/daigaku-juken/">大学受験の塾と学習設計（ピラー）</a></li>'
            + _lis(S51.DAIGAKU_CHILDREN) + _lis(S51.DAIGAKU_EXISTING)
            + "</ul></section>" + S51_END)


HOME_LINK = ('<a href="/daigaku-juken/"><span>大学受験</span>'
             '志望校から逆算する学習設計<span aria-hidden="true">↗</span></a>')

GUIDES_NOTE = (
    '<!-- s51:guides-note:start -->'
    '<p class="s49-guides-note">大学受験の3層（方式・科目・時間）と、'
    '塾4形態・週の型は<a href="/daigaku-juken/">大学受験の塾と学習設計</a>に'
    "まとめています。</p><!-- s51:guides-note:end -->"
)

# 既存ページ → 新ページ（文脈リンク）
XLINKS = {
    "/study-guides/juku-itsukara/": (
        '<p>大学受験の全体設計（方式・配点・科目の順番）は'
        '<a href="/daigaku-juken/">大学受験の塾と学習設計</a>にまとめています。'
        "浪人を考える場合は"
        '<a href="/daigaku-juken/ronin/">浪人と予備校の選び方</a>も'
        "あわせて読んでください。</p>"),
    "/study-guides/dokugaku-susumekata/": (
        '<p>独学を1年で回す運用（記録・修了判定・添削の外注）は'
        '<a href="/daigaku-juken/dokugaku/">大学受験を独学で進める自習管理</a>で'
        "扱っています。</p>"),
    "/study-guides/juku-iminashi/": (
        '<p>大学受験に絞った判定（4つの数字と、辞める・変える・残す）は'
        '<a href="/daigaku-juken/iminasi/">大学受験の塾が意味ないと言われるとき</a>'
        "に整理しています。</p>"),
    "/study-guides/kou3-aki-maniau/": (
        '<p>夏（7〜8月）からの設計は'
        '<a href="/daigaku-juken/ko3-natsu/">高3の夏から間に合う条件</a>、'
        "1年の計画の作り方は"
        '<a href="/daigaku-juken/keikaku/">大学受験の学習計画の立て方</a>で'
        "扱っています。</p>"),
    "/study-guides/kobetsu-vs-shudan/": (
        '<p>大学受験での個別指導の選び方（5つの基準と90分の使い方）は'
        '<a href="/daigaku-juken/kobetsu/">大学受験の個別指導の選び方</a>に'
        "まとめています。</p>"),
    "/study-guides/seiseki-agaranai/": (
        '<p>塾に通っているのに上がらない場合の、塾の3機能と4つの数字は'
        '<a href="/daigaku-juken/seiseki-agaranai/">塾に通っても成績が'
        "上がらないとき</a>で扱っています。</p>"),
    "/study-guides/yobiko-vs-kojinjuku/": (
        '<p>浪人1年の組み立てと、自宅浪人の条件は'
        '<a href="/daigaku-juken/ronin/">浪人と予備校の選び方</a>に'
        "まとめています。</p>"),
    "/study-guides/university-study-plan/": (
        '<p>年→月→週→日の4階層と、崩れたときの直し方は'
        '<a href="/daigaku-juken/keikaku/">大学受験の学習計画の立て方</a>で'
        "扱っています。</p>"),
    "/study-guides/shoronbun-kakikata/": (
        '<p>答案の出し方と、返却後の書き直しは'
        '<a href="/daigaku-juken/tensaku/">答案添削の受け方</a>に'
        "まとめています。</p>"),
    "/university-exam/": (
        '<p>志望校から逆算する学習設計と、塾4形態の使い分けは'
        '<a href="/daigaku-juken/">大学受験の塾と学習設計</a>に'
        "まとめています。</p>"),
    "/study-guides/online-vs-taimen/": (
        '<p>大学受験をオンラインで完結させる週の型は'
        '<a href="/daigaku-juken/online/">大学受験をオンラインで完結させる</a>で'
        "扱っています。</p>"),
    "/study-guides/koukou-juku-hiyo/": (
        '<p>中1から始めた場合の35か月・中2からの23か月の総額は'
        '<a href="/koko-juken/chu1/">中1から塾に通う場合の設計</a>と'
        '<a href="/koko-juken/chu2/">中2から塾に通う場合の設計</a>で'
        "計算しています。</p>"),
    "/study-guides/koukou-naishin/": (
        '<p>不登校の状態で内申と調査書を確認する順番は'
        '<a href="/koko-juken/futoko/">不登校から高校受験するとき</a>に'
        "まとめています。</p>"),
    "/study-guides/koukou-mensetsu/": (
        '<p>面接と作文が組み合わさる推薦の対策は'
        '<a href="/koko-juken/shouronbun/">高校受験の小論文の書き方</a>も'
        "あわせて読んでください。</p>"),
}

INBOUND = [
    ("/koko-juken/heigan/",
     '<p>滑り止め校の選び方（合格しても通う学校か、入学金の期限）は'
     '<a href="/koko-juken/suberidome/">滑り止め校の選び方</a>で'
     "扱っています。</p>"),
    ("/koko-juken/shibouko/",
     '<p>合格したら通う学校としての滑り止めの選び方は'
     '<a href="/koko-juken/suberidome/">滑り止め校の選び方</a>に'
     "まとめています。</p>"),
    ("/koko-juken/iminasi/",
     '<p>「辞めたい」と言われたときの判断と伝え方は'
     '<a href="/koko-juken/yametai/">中学生が塾を辞めたいと言ったとき</a>で'
     "扱っています。</p>"),
    ("/koko-juken/chu2/",
     '<p>中2で辞めたいと言われた場合の判断は'
     '<a href="/koko-juken/yametai/">中学生が塾を辞めたいと言ったとき</a>を'
     "参照してください。</p>"),
    ("/koko-juken/online/",
     '<p>学校に通いにくい状態での受験の進め方は'
     '<a href="/koko-juken/futoko/">不登校から高校受験するとき</a>に'
     "まとめています。</p>"),
    ("/koko-juken/juku-itsukara/",
     '<p>学校に通えていない期間がある場合の確認事項は'
     '<a href="/koko-juken/futoko/">不登校から高校受験するとき</a>を'
     "参照してください。</p>"),
]

def rewrite_block(raw: str, start: str, end: str, block: str) -> tuple[str, bool]:
    if start in raw and end in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        return head + block + tail, True
    return raw, False


def wire_sitemap() -> list[str]:
    notes = []
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    raw, hit = rewrite_block(raw, S50_START, S50_END, s50_section())
    if hit:
        notes.append("site-map: 高校受験の節を14本に更新")
    if S51_START not in raw:
        anchor = "<section><h2>無料の学習ガイド</h2>"
        if anchor not in raw:
            raise SystemExit("site-map: anchor not found")
        raw = raw.replace(anchor, s51_section() + anchor, 1)
        notes.append("site-map: 大学受験の節を追加")
    else:
        raw, _ = rewrite_block(raw, S51_START, S51_END, s51_section())
    p.write_text(raw, encoding="utf-8")
    return notes


def wire_home() -> list[str]:
    p = PUBLIC / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s51:home-daigaku" in raw:
        return []
    marker = "<!-- s50:home-koko -->"
    if marker in raw:
        end = raw.find("</a>", raw.find(marker)) + len("</a>")
        raw = raw[:end] + "<!-- s51:home-daigaku -->" + HOME_LINK + raw[end:]
        p.write_text(raw, encoding="utf-8")
        return ["home: 学習ガイド導線に大学受験を1本（高校受験の隣）"]
    anchor = '<nav class="guide-links" aria-label="無料学習ガイド">'
    if anchor not in raw:
        raise SystemExit("home: guide-links not found")
    raw = raw.replace(anchor, anchor + "<!-- s51:home-daigaku -->" + HOME_LINK, 1)
    p.write_text(raw, encoding="utf-8")
    return ["home: 学習ガイド導線に大学受験を1本"]


def wire_guides() -> list[str]:
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s51:guides-note:start" in raw:
        return []
    anchor = "<!-- s50:guides-note:end -->"
    if anchor not in raw:
        raise SystemExit("study-guides: s50 note not found")
    raw = raw.replace(anchor, anchor + GUIDES_NOTE, 1)
    p.write_text(raw, encoding="utf-8")
    return ["study-guides: 大学受験の案内を追加"]


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s51:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   'id="related-guides"',
                                   'id="hub-guides"',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s51:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def wire_inbound() -> list[str]:
    """被リンク3本未満になりそうなページに、文脈リンクを1本ずつ足す。"""
    notes = []
    for url, block in INBOUND:
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "s51:inbound" in raw:
            continue
        anchor = '<section id="faq">'
        if anchor not in raw:
            raise SystemExit(f"{url}: inbound anchor not found")
        raw = raw.replace(anchor, f"<!-- s51:inbound -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"inbound: {url}")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PILLARS + PAGES:
        C.check_spec(spec)

    if args.check:
        print(f"s51: 仕様 {len(PAGES) + len(PILLARS)}件 OK")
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
        problems = C.audit(spec, html)
        chars = len(C.body_text(html))
        links = len(C.internal_links(html))
        qa = len(spec["qa"])
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<34} 本文{chars:>5}字 FAQ{qa:>2} リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    for note in (wire_sitemap() + wire_home() + wire_guides()
                 + wire_xlinks() + wire_inbound()):
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s51: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
