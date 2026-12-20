#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第83弾: 早慶SEOクラスターの配線（ピラー強化・ハブ・学部・関連ページ）。

    python3 tools/s83_wire.py            # 適用
    python3 tools/s83_wire.py --check    # 未適用の確認のみ（変更なし）

内容:
  A. 早慶ピラー /online-juku/sokei/ の題名・説明文・H1を「早慶塾」「早慶専門」に寄せ、
     科目別12ページへの節・FAQ2問を追加する。
  B. ハブ（/specialty/・/specialty/zenkoku-gakubu/・/online-juku/・/online-tutoring/・
     /pricing/・/study-guides/）から科目別ページへリンクする。
  C. 早慶の学部別ページ22本から、対応する科目別ページへ双方向リンクする。
  D. 関連ページ（早稲田・慶應ハブ、英語・小論文・数学・地歴の関連ページ、学習ガイド）に
     文脈リンクを1本ずつ追加する。

すべて冪等（`<!-- s83:...:start -->` マーカーで判定）。既存の文面・見出しは削らない。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SOKEI_URL = "/online-juku/sokei/"

SUBJECT_LINKS = [
    ("sokei-eigo", "早慶英語の塾"),
    ("keio-eigo", "慶應英語の塾"),
    ("sokei-gendaibun", "早慶現代文の塾"),
    ("sokei-kobun", "早慶古文・漢文の塾"),
    ("waseda-kokugo", "早稲田国語の塾"),
    ("sokei-shoronbun", "早慶小論文の塾"),
    ("sokei-nihonshi", "早慶日本史の塾"),
    ("sokei-sekaishi", "早慶世界史の塾"),
    ("sokei-seikei", "早慶政治経済の塾"),
    ("sokei-bunkei-sugaku", "早慶文系数学の塾"),
    ("sokei-rikou-sugaku", "早慶理系数学の塾"),
    ("sokei-eiken", "早慶の英検・英語外部試験利用の塾"),
]
LABEL = dict(SUBJECT_LINKS)
LABEL["waseda-eigo"] = "早稲田大学英語専門対策"
LABEL["keio-shoronbun"] = "慶應義塾大学小論文専門対策"


def P(rel: str) -> Path:
    return PUBLIC / rel.strip("/") / "index.html"


def read(rel: str) -> str:
    return P(rel).read_text(encoding="utf-8")


def write(rel: str, s: str) -> None:
    P(rel).write_text(s, encoding="utf-8")


def anchor_item(slug: str) -> str:
    return f'<a href="/specialty/{slug}/">{LABEL[slug]}</a>'


def anchor_list(slugs: list[str]) -> str:
    return "・".join(anchor_item(s) for s in slugs)


def insert_before_main_close(raw: str, block: str) -> str:
    i = raw.rfind("</main>")
    if i < 0:
        raise SystemExit("</main> が見つかりません")
    return raw[:i] + block + raw[i:]


# --------------------------------------------------------------------------- #
# A. 早慶ピラー /online-juku/sokei/
# --------------------------------------------------------------------------- #
OLD_TITLE = "オンライン塾で早慶を目指す｜早慶合格実績・東大卒が全回担当｜黒田塾"
NEW_TITLE = "オンライン塾で早慶を目指す｜早慶塾・早慶専門の個別指導｜黒田塾"
OLD_DESC_A = ("オンライン塾で早慶を目指すなら黒田塾。早稲田・慶應の合格実績があり、東大教育学部卒の代表が全回担当。"
              "学部ごとの配点から頼む範囲を決め、答案添削まで設計します。入塾金なし、45分の無料相談。")
OLD_DESC_B = ("早慶対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン塾の個別指導で、"
              "早稲田・慶應の学部と方式ごとの違いに合わせて計画と答案添削を設計します。入塾金なし・費用は月額のみ。45分の無料相談あり。")
NEW_DESC = ("早慶塾・早慶専門のオンライン個別指導なら黒田塾。早稲田・慶應の合格実績があり、東大教育学部卒の代表が全回担当。"
            "学部ごとの配点から頼む範囲を決め、答案添削まで設計します。入塾金なし、45分の無料相談。")
OLD_H1 = "オンライン塾で早慶を目指す。学部ごとの配点から、頼む範囲を1つに絞る。"
NEW_H1 = "早慶塾・早慶専門のオンライン塾。学部ごとの配点から、早慶の頼む範囲を1つに絞る。"
OLD_BYLINE = "公開日：2026年11月29日｜更新日：2026年12月17日"
NEW_BYLINE = "公開日：2026年11月29日｜更新日：2026年12月20日"

PILLAR_SUBJECTS_START = "<!-- s83:sokei-subjects:start -->"
PILLAR_SUBJECTS_END = "<!-- s83:sokei-subjects:end -->"
PILLAR_ISLAND = "早慶の科目別対策は、英語・現代文・古文漢文・小論文・地歴・数学・英検の12分野に分けてまとめています。"
PILLAR_SUBJECTS_BLOCK = (
    PILLAR_SUBJECTS_START
    + '<section id="s83-sokei-subjects"><h2>早慶の科目別対策（英語・国語・小論文・地歴・数学・英検）</h2>'
    + f'<p class="s58-island">{PILLAR_ISLAND}</p>'
    + "<p>早慶は同じ「早慶」でも、学部と科目ごとに出題の形式が違います。志望学部が決まっている場合は、"
      "下の科目別ページから、いまの答案で確かめる順番を決めてください。</p>"
    + '<ul class="r31-related-list">'
    + "".join(f'<li><a href="/specialty/{s}/">{lab}</a></li>' for s, lab in SUBJECT_LINKS)
    + "</ul></section>"
    + PILLAR_SUBJECTS_END
)

PILLAR_FAQ = [
    ("早慶塾と早慶専門塾は、どう違いますか？",
     "「早慶塾」は早慶を目指す塾の呼び方、「早慶専門塾」は早慶対策を看板にした塾の呼び方です。"
     "呼び方より、志望学部の配点と形式に合わせて計画と添削を組めるか、答案を毎回同じ担当者が見るかで選んでください。"
     "黒田塾は東大教育学部卒の代表が全回を担当します。"),
    ("早慶の英語塾は、どう選べばいいですか？",
     "早慶の英語は学部ごとに大問構成も設問形式も違うため、志望学部の過去問に合わせた長文・英作文・要約の添削が毎週返るかを確認します。"
     "慶應義塾大学は学部・方式により小論文や地歴を組み合わせるため、英語以外の科目配分も見られるかが選ぶ基準です。"),
]


def apply_pillar(check: bool) -> int:
    raw = read("online-juku/sokei")
    changed = 0

    for old, new in ((OLD_TITLE, NEW_TITLE), (OLD_DESC_A, NEW_DESC), (OLD_DESC_B, NEW_DESC),
                     (OLD_H1, NEW_H1), (OLD_BYLINE, NEW_BYLINE)):
        if old in raw:
            changed += 1
            if not check:
                raw = raw.replace(old, new)

    if PILLAR_SUBJECTS_START not in raw:
        changed += 1
        if not check:
            anchor = '<section id="faq"><h2>早慶の対策についてよくある質問</h2>'
            if anchor not in raw:
                raise SystemExit("sokei pillar: FAQ のアンカーが見つかりません")
            raw = raw.replace(anchor, PILLAR_SUBJECTS_BLOCK + anchor, 1)

    # FAQ 2問（画面＋FAQPage JSON-LD）
    if "早慶塾と早慶専門塾は、どう違いますか？" not in raw:
        changed += 1
        if not check:
            anchor = "</details></section><section id=\"summary\">"
            if anchor not in raw:
                raise SystemExit("sokei pillar: FAQ の終端が見つかりません")
            add_visible = "".join(
                f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
                for q, a in PILLAR_FAQ
            )
            raw = raw.replace(anchor, "</details>" + add_visible + "</section><section id=\"summary\">", 1)

            def add_ld(m):
                try:
                    data = json.loads(m.group(1))
                except Exception:
                    return m.group(0)
                for node in data.get("@graph", []):
                    if node.get("@type") == "FAQPage":
                        for q, a in PILLAR_FAQ:
                            node.setdefault("mainEntity", []).append({
                                "@type": "Question",
                                "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a},
                            })
                body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                return m.group(0).replace(m.group(1), body, 1)

            raw = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add_ld, raw, count=1, flags=re.S)

    if changed and not check:
        write("online-juku/sokei", raw)
    return changed


# --------------------------------------------------------------------------- #
# B. ハブ
# --------------------------------------------------------------------------- #
SPECIALTY_BLOCK = (
    "<!-- s83:sokei-subjects:start -->"
    '<section id="sokei-subjects"><h2>早慶の科目別対策（12分野）</h2>'
    "<p>早慶の英語・現代文・古文漢文・小論文・日本史・世界史・政治経済・文系数学・理系数学・英検外部試験を科目別にまとめました。"
    "志望科目から対策を確認できます。</p>"
    "<p>" + anchor_list([s for s, _ in SUBJECT_LINKS])
    + '／<a href="/online-juku/sokei/">オンライン塾 早慶（早慶対策の全体像）</a></p></section>'
    "<!-- s83:sokei-subjects:end -->"
)


def apply_specialty_hub(check: bool) -> int:
    raw = read("specialty")
    if "s83:sokei-subjects:start" in raw:
        return 0
    if check:
        return 1
    anchor = '<section id="subject-university">'
    if anchor not in raw:
        raise SystemExit("specialty hub: subject-university のアンカーがありません")
    raw = raw.replace(anchor, SPECIALTY_BLOCK + anchor, 1)
    write("specialty", raw)
    return 1


ZENKOKU_BLOCK = (
    "<!-- s83:sokei-subjects:start -->"
    '<section id="s83-sokei-subjects"><h2>早慶（早稲田・慶應）の科目別対策</h2>'
    '<p class="s58-island">早慶（早稲田・慶應）の科目別対策を、英語・国語・小論文・地歴・数学・英検の12分野にまとめています。</p>'
    "<p>早慶は学部ごとに科目・配点・出題形式が違います。大学×学部のページとあわせて、"
    "科目別のページで対策の順番を確認してください。</p>"
    "<ul>" + "".join(f'<li><a href="/specialty/{s}/">{lab}</a></li>' for s, lab in SUBJECT_LINKS) + "</ul>"
    '<p><a href="/online-juku/sokei/">オンライン塾 早慶（早慶対策の全体像）</a></p>'
    "</section><!-- s83:sokei-subjects:end -->"
)


def apply_zenkoku_hub(check: bool) -> int:
    raw = read("specialty/zenkoku-gakubu")
    if "s83:sokei-subjects:start" in raw:
        return 0
    if check:
        return 1
    anchor = '<section id="faq"><h2>よくある質問</h2>'
    if anchor not in raw:
        raise SystemExit("zenkoku-gakubu: faq のアンカーがありません")
    raw = raw.replace(anchor, ZENKOKU_BLOCK + anchor, 1)
    write("specialty/zenkoku-gakubu", raw)
    return 1


ONLINE_JUKU_BLOCK = (
    "<!-- s83:sokei-subjects:start -->"
    '<section id="s83-online-juku-sokei"><h2>早慶の科目別対策（オンライン塾）</h2>'
    "<p>オンライン塾で早慶を目指す場合も、英語・現代文・古文漢文・小論文・地歴・数学・英検の科目別に、"
    "対策の順番を確認できます。</p>"
    "<p>" + anchor_list([s for s, _ in SUBJECT_LINKS])
    + '／<a href="/online-juku/sokei/">オンライン塾 早慶</a></p></section>'
    "<!-- s83:sokei-subjects:end -->"
)


def apply_online_juku_hub(check: bool) -> int:
    raw = read("online-juku")
    if "s83:sokei-subjects:start" in raw:
        return 0
    if check:
        return 1
    anchor = "<!-- s81:online-juku-sections:start -->"
    if anchor not in raw:
        raise SystemExit("online-juku hub: s81 sections のアンカーがありません")
    raw = raw.replace(anchor, ONLINE_JUKU_BLOCK + anchor, 1)
    write("online-juku", raw)
    return 1


def apply_online_tutoring(check: bool) -> int:
    raw = read("online-tutoring")
    if "s83:sokei-subjects:start" in raw:
        return 0
    if check:
        return 1
    anchor = ("大学群別の対策は、<a href=\"/online-juku/todai/\">オンライン塾 東大</a>、"
              "<a href=\"/online-juku/sokei/\">オンライン塾 早慶</a>、"
              "<a href=\"/online-juku/march/\">オンライン塾 MARCH</a>の各ページで整理しています。</p>")
    if anchor not in raw:
        raise SystemExit("online-tutoring: 大学群別のアンカーがありません")
    add = ("<!-- s83:sokei-subjects:start --><p class=\"s83-sokei-inline\">早慶の科目別対策は、"
           + anchor_list(["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku", "sokei-eiken"])
           + "など12分野で整理しています。</p><!-- s83:sokei-subjects:end -->")
    raw = raw.replace(anchor, anchor + add, 1)
    write("online-tutoring", raw)
    return 1


PRICING_BLOCK = (
    "<!-- s83:sokei-subjects:start -->"
    '<section id="s83-pricing-sokei"><h2>早慶の科目別対策と料金</h2>'
    "<p>早慶の科目別対策は、"
    + anchor_list(["sokei-eigo", "sokei-shoronbun", "sokei-nihonshi", "sokei-sekaishi", "sokei-bunkei-sugaku", "sokei-rikou-sugaku"])
    + "など12分野で確認できます。早慶の対策全体は"
    '<a href="/online-juku/sokei/">オンライン塾 早慶</a>にまとめています。'
    "料金は志望校で変わらず、入塾金はありません。</p></section>"
    "<!-- s83:sokei-subjects:end -->"
)


def apply_pricing(check: bool) -> int:
    raw = read("pricing")
    if "s83:sokei-subjects:start" in raw:
        return 0
    if check:
        return 1
    anchor = '<section class="r21-section" id="r21-related-entry">'
    if anchor not in raw:
        raise SystemExit("pricing: r21-related-entry のアンカーがありません")
    raw = raw.replace(anchor, PRICING_BLOCK + anchor, 1)
    write("pricing", raw)
    return 1


GUIDES_HUB_BLOCK = (
    "<!-- s83:sokei-subjects:start -->"
    '<p class="s83-sokei-inline">早慶の科目別対策は、'
    + anchor_list(["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku", "sokei-nihonshi", "sokei-sekaishi"])
    + "、早慶全体は" + f'<a href="{SOKEI_URL}">オンライン塾 早慶</a>' + "をご覧ください。</p>"
    "<!-- s83:sokei-subjects:end -->"
)


def apply_guides_hub(check: bool) -> int:
    raw = read("study-guides")
    if "s83:sokei-subjects:start" in raw:
        return 0
    if check:
        return 1
    raw = insert_before_main_close(raw, GUIDES_HUB_BLOCK)
    write("study-guides", raw)
    return 1


# --------------------------------------------------------------------------- #
# C. 早慶の学部別ページ22本 → 科目別ページ（双方向リンク）
# --------------------------------------------------------------------------- #
FAC_SUBJECTS = {
    "waseda-seikei": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-seikei",
                      "sokei-bunkei-sugaku", "sokei-shoronbun", "sokei-eiken"],
    "waseda-hogaku": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-kobun",
                      "sokei-nihonshi", "sokei-sekaishi", "sokei-seikei", "sokei-shoronbun"],
    "waseda-shogaku": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-kobun",
                       "sokei-nihonshi", "sokei-sekaishi", "sokei-seikei", "sokei-bunkei-sugaku"],
    "waseda-kokusai-kyoyo": ["sokei-eigo", "keio-eigo", "sokei-eiken", "sokei-shoronbun", "waseda-kokugo"],
    "waseda-bungaku": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-kobun",
                       "sokei-nihonshi", "sokei-sekaishi"],
    "waseda-bunka-koso": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-kobun",
                          "sokei-nihonshi", "sokei-sekaishi"],
    "waseda-shakai-kagaku": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-seikei",
                             "sokei-bunkei-sugaku", "sokei-shoronbun"],
    "waseda-kyoiku": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-kobun",
                      "sokei-nihonshi", "sokei-sekaishi", "sokei-shoronbun"],
    "waseda-ningen-kagaku": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-bunkei-sugaku"],
    "waseda-sports": ["sokei-eigo", "waseda-kokugo", "sokei-gendaibun", "sokei-shoronbun"],
    "waseda-rikou": ["sokei-rikou-sugaku", "sokei-eigo", "sokei-eiken"],
    "keio-keizai": ["keio-eigo", "sokei-eigo", "sokei-bunkei-sugaku", "sokei-nihonshi",
                    "sokei-sekaishi", "sokei-shoronbun"],
    "keio-hogaku": ["keio-eigo", "sokei-eigo", "sokei-nihonshi", "sokei-sekaishi", "sokei-shoronbun"],
    "keio-shogaku": ["keio-eigo", "sokei-eigo", "sokei-bunkei-sugaku", "sokei-nihonshi",
                     "sokei-sekaishi", "sokei-shoronbun"],
    "keio-bungaku": ["keio-eigo", "sokei-eigo", "sokei-nihonshi", "sokei-sekaishi",
                     "sokei-shoronbun", "sokei-eiken"],
    "keio-sfc": ["keio-eigo", "sokei-eigo", "sokei-bunkei-sugaku", "sokei-shoronbun"],
    "keio-rikou": ["sokei-rikou-sugaku", "sokei-eigo"],
    "keio-kango": ["keio-eigo", "sokei-eigo", "sokei-bunkei-sugaku", "sokei-shoronbun"],
    "keio-yakugaku": ["sokei-rikou-sugaku", "sokei-eigo"],
    "keio-igaku": ["sokei-rikou-sugaku", "sokei-eigo"],
    "waseda-eigo": ["sokei-eigo", "keio-eigo", "sokei-eiken", "sokei-gendaibun",
                    "sokei-kobun", "sokei-shoronbun"],
    "keio-shoronbun": ["sokei-shoronbun", "keio-eigo", "sokei-eigo", "sokei-gendaibun",
                       "sokei-nihonshi", "sokei-sekaishi"],
}


def faculty_block(slugs: list[str]) -> str:
    return (
        "<!-- s83:faculty-subjects:start -->"
        '<section id="s83-subject"><h2>早慶の科目別対策</h2>'
        "<p>早慶の対策を科目別に確認したい場合は、次のページもご覧ください。"
        + anchor_list(slugs)
        + f'・<a href="{SOKEI_URL}">オンライン塾 早慶（早慶対策の全体像）</a></p></section>'
        "<!-- s83:faculty-subjects:end -->"
    )


def apply_faculty(check: bool) -> int:
    changed = 0
    for slug, subs in FAC_SUBJECTS.items():
        rel = f"specialty/{slug}"
        if not P(rel).is_file():
            raise SystemExit(f"faculty page missing: {rel}")
        raw = read(rel)
        if "s83:faculty-subjects:start" in raw:
            continue
        changed += 1
        if check:
            continue
        anchor = "<!-- s79:xlink:start -->"
        if anchor not in raw:
            raise SystemExit(f"{rel}: s79:xlink アンカーなし")
        raw = raw.replace(anchor, faculty_block(subs) + anchor, 1)
        write(rel, raw)
    return changed


# --------------------------------------------------------------------------- #
# D. 関連ページ → 科目別ページ（文脈リンク）
# --------------------------------------------------------------------------- #
RELATED: dict[str, tuple[str, list[str]]] = {
    "specialty/waseda": ("早慶の科目別対策は、", [s for s, _ in SUBJECT_LINKS]),
    "specialty/keio": ("早慶の科目別対策は、", [s for s, _ in SUBJECT_LINKS]),
    "specialty/soukei-gokakusaiteiten": ("合格最低点とあわせて確認したい科目別対策は、",
                                          ["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku"]),
    "specialty/eigo": ("早慶の英語の科目別対策は、", ["sokei-eigo", "keio-eigo", "waseda-eigo", "sokei-eiken"]),
    "specialty/sugaku": ("早慶の数学の科目別対策は、", ["sokei-bunkei-sugaku", "sokei-rikou-sugaku"]),
    "specialty/shoronbun": ("早慶の小論文の科目別対策は、", ["sokei-shoronbun", "keio-shoronbun"]),
    "school/keio-eigo": ("慶應英語の塾の対策は、", ["keio-eigo", "sokei-eigo", "sokei-eiken"]),
    "school/waseda-bunkei-sugaku": ("早慶の文系数学の対策は、", ["sokei-bunkei-sugaku", "sokei-eigo"]),
    "school/igakubu-sugaku": ("早慶の理系数学の対策は、", ["sokei-rikou-sugaku", "sokei-eigo"]),
    "study-guides/soukei-eigo": ("早慶英語の塾の対策は、", ["sokei-eigo", "keio-eigo", "waseda-eigo", "sokei-eiken"]),
    "study-guides/sokei-exam-guide": ("早慶の科目別対策は、",
                                       ["sokei-eigo", "sokei-gendaibun", "sokei-kobun", "sokei-shoronbun",
                                        "sokei-nihonshi", "sokei-sekaishi", "sokei-seikei",
                                        "sokei-bunkei-sugaku", "sokei-rikou-sugaku", "sokei-eiken"]),
    "study-guides/sokei-juku-choosing": ("早慶の科目別対策は、",
                                          ["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku"]),
    "study-guides/sokei-passing-score": ("早慶の科目別対策は、",
                                          ["sokei-eigo", "sokei-bunkei-sugaku", "sokei-shoronbun"]),
    "study-guides/sokei-march-heigan": ("早慶の科目別対策は、",
                                         ["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku"]),
    "study-guides/keio-law": ("慶應の英語・小論文の科目別対策は、",
                               ["keio-eigo", "sokei-shoronbun", "sokei-nihonshi", "sokei-sekaishi"]),
    "study-guides/keio-keizai-a": ("慶應経済A方式の科目別対策は、", ["keio-eigo", "sokei-bunkei-sugaku"]),
    "study-guides/keio-sho-a": ("慶應商学A方式の科目別対策は、", ["keio-eigo", "sokei-bunkei-sugaku"]),
    "study-guides/waseda-seikei": ("早稲田政経の科目別対策は、", ["sokei-eigo", "sokei-seikei", "sokei-gendaibun"]),
    "study-guides/waseda-sho-math": ("早慶の文系数学の対策は、", ["sokei-bunkei-sugaku", "sokei-eigo"]),
    "study-guides/eigo-gaibu-kentei-nyushi": ("早慶の英語外部試験利用の対策は、", ["sokei-eiken", "sokei-eigo"]),
    "study-guides/eiken-2kyu": ("早慶の英検利用の対策は、", ["sokei-eiken", "sokei-eigo"]),
    "study-guides/eiken-jun1kyu": ("早慶の英検利用の対策は、", ["sokei-eiken", "sokei-eigo"]),
    "study-guides/gendaibun-yomikata": ("早慶の現代文の対策は、", ["sokei-gendaibun", "waseda-kokugo"]),
    "study-guides/kobun-tango-bunpo": ("早慶の古文・漢文の対策は、", ["sokei-kobun", "waseda-kokugo"]),
    "study-guides/nihonshi-nagare": ("早慶の日本史の対策は、", ["sokei-nihonshi", "waseda-kokugo"]),
    "study-guides/sekaishi-yoko": ("早慶の世界史の対策は、", ["sokei-sekaishi"]),
    "study-guides/kyotsu-koukyo-seikei": ("早慶の政治経済の対策は、", ["sokei-seikei"]),
    "study-guides/shoronbun-kakikata": ("早慶の小論文の対策は、", ["sokei-shoronbun", "keio-shoronbun"]),
    "online-juku/todai": ("早慶の科目別対策は、", ["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku"]),
    "online-juku/march": ("早慶の科目別対策は、", ["sokei-eigo", "sokei-shoronbun", "sokei-bunkei-sugaku"]),
}


def related_block(lead: str, slugs: list[str]) -> str:
    extra = ""
    if slugs != [s for s, _ in SUBJECT_LINKS]:
        extra = f'、早慶全体は<a href="{SOKEI_URL}">オンライン塾 早慶</a>'
    return ("<!-- s83:related:start --><p class=\"s83-related\">" + lead
            + anchor_list(slugs) + extra + "もご覧ください。</p><!-- s83:related:end -->")


def apply_related(check: bool) -> int:
    changed = 0
    missing = []
    for rel, (lead, slugs) in RELATED.items():
        if not P(rel).is_file():
            missing.append(rel)
            continue
        raw = read(rel)
        if "s83:related:start" in raw:
            continue
        changed += 1
        if check:
            continue
        raw = insert_before_main_close(raw, related_block(lead, slugs))
        write(rel, raw)
    if missing:
        raise SystemExit("related page missing: " + ", ".join(missing))
    return changed


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    counts = {
        "pillar": apply_pillar(args.check),
        "specialty_hub": apply_specialty_hub(args.check),
        "zenkoku_hub": apply_zenkoku_hub(args.check),
        "online_juku_hub": apply_online_juku_hub(args.check),
        "online_tutoring": apply_online_tutoring(args.check),
        "pricing": apply_pricing(args.check),
        "guides_hub": apply_guides_hub(args.check),
        "faculty": apply_faculty(args.check),
        "related": apply_related(args.check),
    }
    print(counts)
    total = sum(counts.values())
    if args.check:
        print("未適用" if total else "第83弾の配線: PASS（未適用 0）")
        return 1 if total else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
