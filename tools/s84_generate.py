#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第84弾: 全塾クエリ網羅・AIO大拡張のページ生成（s81_common 規約に準拠）。

    python3 tools/s84_generate.py            # 生成
    python3 tools/s84_generate.py --check    # 生成せず点検（未適用があれば exit 1）

4カテゴリ（計 105 ページ）:
  A. /online-juku/ オンライン塾の大学群・目的・科目別ピラー（24）
  B. /juku/ 学年別・時期別・偏差値別・悩み別の「塾」ページ
  C. /hikaku/ 形態比較・費用・選び方
  D. /area/ 主要都市圏・都内対面の案内

規約:
  * 1節ごとに Answer Island（<p class="s58-island">・40〜60字）。
  * FAQ 6問（FAQPage JSON-LD と画面表示を s81_common が同期）。
  * 中盤LINEカード（oaMessage プリフィル）は s81_common.mid_cta が自動で入れる。
  * 料金は /pricing/ を正本（月額24,000円〜104,990円・税込・月4セット・入塾金なし）。
  * 確認済み事実（黒田清友、東大文科二類入学・2026年3月教育学部卒業、指導実績50人以上、
    合格実績＝東大・早稲田・慶應・明治・法政・南山中学・医学部・外国語大学など）だけを書く。
  * 究進塾・東大伴走・SHIOK・ゴウカライズには言及しない。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s81_common as C  # noqa: E402
from s81_common import (  # noqa: E402
    PUBLIC, SITE, TODAY, TODAY_JP, PRICING_LINE, TRIAL_LINE,
    esc, strip_tags, display_width,
)

import s84_data_online  # noqa: E402
import s84_data_juku  # noqa: E402
import s84_data_hikaku  # noqa: E402
import s84_data_area  # noqa: E402

NG_WORDS = ("究進塾", "東大伴走", "SHIOK", "ゴウカライズ")

SHRINK = [
    ("を軸にした計画と答案添削を一人で担当します。", "の計画と答案添削を担当します。"),
    ("を軸にしたオンライン個別指導を受けられます。", "のオンライン個別指導を受けられます。"),
    ("を先に確認すると失敗を避けられます。", "を先に確認します。"),
    ("の観点で比べると決めやすくなります。", "の観点で比べます。"),
    ("を順番に固めるのが基本になります。", "を順番に固めます。"),
    ("を含めた計画と答案添削を一人の塾長が担当します。", "を含めて計画と添削を担当します。"),
    ("を放置すると同じ失点が続きやすくなります。", "を放置すると失点が続きます。"),
    ("で計画を確認できます。", "です。"),
    ("で進め方を確かめられます。", "です。"),
    ("を公式情報で確認してください。", "を確認してください。"),
    ("確認してください。", "確認します。"),
    ("できやすくなります。", "できます。"),
    ("なりやすくなります。", "なります。"),
    ("ことが大切になります。", "ことが大切です。"),
    ("ことが基本になります。", "のが基本です。"),
    ("で選ぶと失敗しにくくなります。", "で選びます。"),
]


def island_fix(text: str) -> str:
    text = re.sub(r"\s+", "", text)
    n = len(strip_tags(text))
    if 40 <= n <= 60:
        return text
    if n > 60:
        cand = text
        for a, b in SHRINK:
            cand = cand.replace(a, b)
            if 40 <= len(strip_tags(cand)) <= 60:
                return cand
        # 末尾の一文を落として調整する
        parts = [p for p in cand.split("。") if p]
        while len(parts) > 1:
            parts.pop()
            c2 = "。".join(parts) + "。"
            if 40 <= len(strip_tags(c2)) <= 60:
                return c2
        raise SystemExit(f"island が60字を超えます（{n}）: {text}")
    for suf in ("無料相談は45分です。", "確認してください。", "ことが大切です。", "のが基本です。"):
        cand = text.rstrip("。") + "。" + suf
        if 40 <= len(strip_tags(cand)) <= 60:
            return cand
    raise SystemExit(f"island が40字に届きません（{n}）: {text}")


def common_end_sections(rec: dict, cat_label: str) -> list[dict]:
    name = rec["name"]
    ik = rec["ik"]
    igaku_note = rec.get("igaku_note")
    pricing = {
        "h2": f"{name}の塾の料金と45分の無料相談",
        "island": island_fix(f"{name}の塾は月額24,000円から・入塾金なし。45分の無料相談で進め方を確かめられます。"),
        "paras": [
            f"黒田塾の料金は{PRICING_LINE}です。入塾金はなく、志望校や住む場所によって料金は変わりません。{TRIAL_LINE}",
            "45分の無料相談では、志望校、学年、いまの成績、答案をうかがい、次の7日で優先することを1つに絞ります。"
            "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。",
        ],
        "links": [
            ("/pricing/", "料金・プランの詳細"),
            ("/contact/", "45分の無料相談の申し込み方法"),
        ],
    }
    bullets = [
        "募集要項・制度・日程は年度ごとに変わります。志望校・自治体の公式情報を正本として確認してください。",
        "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接と学習計画です。"
        "大学二次試験レベルの理科は指導対象外のため、理科は学校・予備校と分担を前提にご相談ください。",
        f"料金は{PRICING_LINE}です。入塾金はありません。{TRIAL_LINE}",
        "合格・成績向上を保証するものではありません。学習計画の作成と答案の添削を通じて、目標までの道筋を一緒に作ります。",
    ]
    if igaku_note:
        bullets.insert(0, igaku_note)
    check = {
        "h2": f"{name}の塾を選ぶときの確認事項",
        "island": island_fix(f"{name}の塾を選ぶ前に、募集要項の年度と指導範囲・料金を公式情報で確認してください。"),
        "bullets": bullets,
    }
    return [pricing, check]


def common_faq(rec: dict) -> list[tuple[str, str]]:
    name = rec["name"]
    return list(rec["faq"]) + [
        (f"{name}の塾はどこがいいですか？",
         f"答案の添削が毎回同じ担当者に返り、{name}の配点と形式から学習計画を決められる塾を選びます。"
         "黒田塾は東京大学教育学部卒の黒田清友が全回を担当し、45分の無料相談を受け付けています。"),
        (f"{name}の塾の費用はいくらですか？",
         f"黒田塾の継続受講は{PRICING_LINE}の5プランで、入塾金はありません。"
         "単発の答案添削は1答案3,000円、スポット相談は60分12,000円から利用できます。"),
        (f"オンラインでも{name}の対策はできますか？",
         "できます。黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。"
         "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。"),
    ]


def common_summary(rec: dict) -> list[str]:
    name = rec["name"]
    return [
        f"{name}の塾選びは、「{rec['ik']}」の観点で比べると決めやすい",
        f"確認点: {rec['points'][0][0]}",
        "黒田塾は東大教育学部卒の塾長一人が、計画・授業・答案添削を全回担当する",
        "料金は月額24,000円〜・入塾金なし。45分の無料相談で進め方を確認できる",
    ]


# --------------------------------------------------------------------------- #
# カテゴリA: /online-juku/ ピラー
# --------------------------------------------------------------------------- #
def build_online(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    name, ik = rec["name"], rec["ik"]
    sections = [
        {
            "h2": f"{name}の塾を探す前に、最初に決めること",
            "island": island_fix(f"{name}の塾選びは、「{ik}」の観点で比べると決めやすくなります。"),
            "paras": [rec["intro"], rec["lead"]],
        },
        {
            "h2": f"{name}の塾を選ぶときの確認点",
            "island": island_fix(f"{name}の塾では、「{ik}」を先に確認すると失敗を避けられます。"),
            "paras": [
                "塾は「授業の形式」より「どこまで任せるか」で比べます。次の3点を、無料相談や体験授業で確かめてください。",
            ],
            "h3": list(rec["points"]),
        },
        {
            "h2": f"{name}の対策で押さえる順番",
            "island": island_fix(f"{name}の対策は、「{ik}」を順番に固めるのが基本になります。"),
            "paras": [
                f"{name}の学習は、いきなり演習量を増やすのではなく、確認する順番を決めてから進めます。"
                "次の3つを週の計画に置いてください。",
            ],
            "h3": list(rec["steps"]),
            "table": {
                "caption": rec["table"][0], "head": rec["table"][1], "rows": rec["table"][2],
            },
        },
        {
            "h2": f"黒田塾で{name}の対策を受けるときの進め方",
            "island": island_fix(f"黒田塾では{name}向けに、「{ik}」を軸にした計画と答案添削を一人で担当します。"),
            "paras": [
                "黒田塾は、東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業した黒田清友が"
                "全回を一人で担当するオンライン個別指導塾です。指導実績は累計50人以上、合格実績は"
                "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・外国語大学などがあります"
                "（合格を保証するものではありません）。",
                "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
                "授業はビデオ通話で行い、答案は撮影して共有して添削します。通話が難しい時期はテキストでも進められます。",
                f"学習計画・面談・答案添削を同じ担当者が見るため、{name}の科目配分と進み具合を週単位で調整できます。",
            ],
            "bullets": [
                "東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業",
                "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中学・医学部・外国語大学など",
                "教室を持たない完全オンラインで、全国47都道府県から受講できる",
                "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
            ],
        },
        {
            "h2": f"{name}でよくあるつまずきと直し方",
            "island": island_fix(f"{name}の勉強では、「{ik}」を確認しないと同じ失点が続きやすくなります。"),
            "paras": [
                "うまく進まないときは、勉強量を増やす前に、失点の理由と計画のずれを確認します。"
                "次の3つに当てはまる場合は、週の計画を組み直します。",
            ],
            "h3": list(rec["pitfalls"]),
        },
    ]
    sections += common_end_sections(rec, "online-juku")
    related = []
    for href, label in rec["related"]:
        related.append((href, label))
    related += siblings
    related += [
        ("/online-juku/", "オンライン塾（大学群・目的別トップ）"),
        ("/online-tutoring/", "オンライン塾の受講案内"),
        ("/pricing/", "料金・プラン"),
    ]
    cite_items = [
        ("definition", f"定義：{name}の塾選びは、「{ik}」の観点で比べる。"),
        ("data", "データ：月額24,000円（面談のみ）／30,000円（授業のみ・週1回）／"
                 "54,990円〜104,990円（面談＋授業・週1〜3回）。税込・月4セット・入塾金なし。"),
        ("procedure", f"手順：{rec['steps'][0][0]} → {rec['steps'][1][0]} → 答案を添削して書き直す。"),
        ("comparison", f"比較：{rec['points'][0][0]}。{rec['points'][1][0]}。"),
        ("claim", "主張：東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が、"
                  "面談・授業・答案添削を全回一人で担当する。"),
    ]
    cite_html = (
        "<!-- s84:cite:start -->"
        '<section id="s84-cite"><h2>このページの要点（引用・出典ラベル）</h2>'
        f'<p class="s58-island">{esc(island_fix(f"{name}の要点は、「{ik}」と料金・進め方の3つにまとめられます。"))}</p>'
        '<ul class="s84-cite-list">'
        + "".join(f'<li data-cite="{kind}">{esc(text)}</li>' for kind, text in cite_items)
        + "</ul></section><!-- s84:cite:end -->"
    )
    return {
        "path": rec["path"],
        "title": rec["title"],
        "description": rec["desc"],
        "h1": rec["h1"],
        "intro": rec["intro"],
        "summary": common_summary(rec),
        "sections": sections,
        "faq": common_faq(rec),
        "after_faq": cite_html,
        "cta_h2": f"{name}の対策を、現在地から組み直す。",
        "cta_text": "45分の無料相談（オンライン）で、志望校、いまの成績、次の7日を整理します。"
                    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。",
        "related": related,
        "crumbs": [("黒田塾", "/"), ("オンライン塾（大学群・目的別）", "/online-juku/"),
                   (rec["title"].split("｜")[0], rec["path"])],
        "og_image": rec["og_image"],
        "keywords": rec["keywords"],
    }


# --------------------------------------------------------------------------- #
# カテゴリB: /juku/
# --------------------------------------------------------------------------- #
def build_juku(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    name, ik = rec["name"], rec["ik"]
    sections = [
        {
            "h2": f"{name}の塾、いつから・どこで始めるか",
            "island": island_fix(f"{name}の塾は、「{ik}」の観点で比べます。"),
            "paras": [rec["intro"], rec["lead"]],
        },
        {
            "h2": f"{name}で塾を選ぶときの確認点",
            "island": island_fix(f"{name}で塾を選ぶときは、「{ik}」を先に確認すると失敗を避けられます。"),
            "paras": [
                "「個別か集団か」「オンラインか対面か」だけで決めず、次の3点を相談や体験授業で確かめてください。",
            ],
            "h3": list(rec["points"]),
        },
        {
            "h2": f"{name}の学習で押さえる順番",
            "island": island_fix(f"{name}の学習は、「{ik}」を順番に固めるのが基本になります。"),
            "paras": [
                f"{name}で結果を出すには、やることを増やすより、順番を決めて同じ内容を繰り返すほうが近道です。"
                "次の3つを週の計画に置いてください。",
            ],
            "h3": list(rec["steps"]),
            "table": {
                "caption": rec["table"][0], "head": rec["table"][1], "rows": rec["table"][2],
            },
        },
        {
            "h2": f"黒田塾で{name}の対策を受けるときの進め方",
            "island": island_fix(f"黒田塾では{name}向けに、「{ik}」を軸にした計画と答案添削を一人で担当します。"),
            "paras": [
                "黒田塾は、東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業した黒田清友が"
                "全回を一人で担当するオンライン個別指導塾です。指導実績は累計50人以上、合格実績は"
                "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・外国語大学などがあります"
                "（合格を保証するものではありません）。",
                "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
                "授業はビデオ通話で行い、答案は撮影して共有して添削します。通話が難しい時期はテキストでも進められます。",
                f"学習計画・面談・答案添削を同じ担当者が見るため、{name}の勉強の順番と進み具合を週単位で調整できます。",
            ],
            "bullets": [
                "東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業",
                "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中学・医学部・外国語大学など",
                "教室を持たない完全オンラインで、全国47都道府県から受講できる",
                "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
            ],
        },
        {
            "h2": f"{name}でありがちなつまずきと直し方",
            "island": island_fix(f"{name}の勉強では、「{ik}」を確認しないと同じ失点が続きやすくなります。"),
            "paras": [
                "うまく進まないときは、勉強量を増やす前に、失点の理由と計画のずれを確認します。"
                "次の3つに当てはまる場合は、週の計画を組み直します。",
            ],
            "h3": list(rec["pitfalls"]),
        },
    ]
    sections += common_end_sections(rec, "juku")
    related = list(rec["related"]) + siblings + [
        ("/juku/", "塾の選び方（学年別・時期別・悩み別トップ）"),
        ("/hikaku/", "塾の形態比較・費用"),
        ("/pricing/", "料金・プラン"),
    ]
    return {
        "path": rec["path"],
        "title": rec["title"],
        "description": rec["desc"],
        "h1": rec["h1"],
        "intro": rec["intro"],
        "summary": common_summary(rec),
        "sections": sections,
        "faq": common_faq(rec),
        "cta_h2": f"{name}の勉強を、現在地から組み直す。",
        "cta_text": "45分の無料相談（オンライン）で、学年・志望校・いまの成績と次の7日を整理します。"
                    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。",
        "related": related,
        "crumbs": [("黒田塾", "/"), ("塾の選び方", "/juku/"),
                   (rec["title"].split("｜")[0], rec["path"])],
        "og_image": rec["og_image"],
        "keywords": rec["keywords"],
    }


# --------------------------------------------------------------------------- #
# カテゴリC: /hikaku/
# --------------------------------------------------------------------------- #
def build_hikaku(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    name, ik = rec["name"], rec["ik"]
    sections = [
        {
            "h2": f"{name}の比較で最初に見る軸",
            "island": island_fix(f"{name}の比較は、「{ik}」の軸で整理します。"),
            "paras": [rec["intro"], rec["lead"]],
        },
        {
            "h2": f"{name}の違いを分ける確認点",
            "island": island_fix(f"{name}の違いは、「{ik}」で確かめます。"),
            "paras": [
                "名前や1回あたりの料金だけで比べず、次の3点を同じ表に書き出してから判断してください。",
            ],
            "h3": list(rec["points"]),
        },
        {
            "h2": f"{name}で失敗しない選び方",
            "island": island_fix(f"{name}は、「{ik}」を順番に確認して選びます。"),
            "paras": [
                f"{name}を比べたあとは、体験授業や無料相談で実際の進め方を確かめます。"
                "次の3つを順番に確認してください。",
            ],
            "h3": list(rec["steps"]),
            "table": {
                "caption": rec["table"][0], "head": rec["table"][1], "rows": rec["table"][2],
            },
        },
        {
            "h2": f"黒田塾は{name}のどちらに当たるか",
            "island": island_fix(f"黒田塾は{name}で、「{ik}」を大切にする人に向いています。"),
            "paras": [
                "黒田塾は、東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業した黒田清友が"
                "全回を一人で担当するオンライン個別指導塾です。1対1の授業・週の学習計画・答案添削を"
                "同じ担当者が見ます。",
                "教室を持たない完全オンラインが標準で、全国47都道府県から受講できます。"
                "オンライン集団授業と東京都内での対面授業・出講も応相談で対応します。",
                f"料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回・税込・月4セット）の5プランで、入塾金はありません。",
            ],
            "bullets": [
                "1対1の個別指導と週の計画・答案添削を同じ塾長が全回担当",
                "東大教育学部卒・指導実績累計50人以上（合格実績は東大・早慶・MARCH・南山中学・医学部など）",
                "月額24,000円〜・入塾金なし・全国47都道府県から受講可",
                "45分の無料相談だけでも利用できる",
            ],
        },
        {
            "h2": f"{name}でありがちな誤解と注意点",
            "island": island_fix(f"{name}では、「{ik}」を確認せずに決めると負担が増えます。"),
            "paras": [
                "比較のときに見落としやすい点を先に確認しておくと、契約後のずれを避けられます。",
            ],
            "h3": list(rec["pitfalls"]),
        },
    ]
    sections += common_end_sections(rec, "hikaku")
    related = list(rec["related"]) + siblings + [
        ("/hikaku/", "塾の形態比較・費用トップ"),
        ("/online-tutoring/", "オンライン塾の受講案内"),
        ("/pricing/", "料金・プラン"),
    ]
    return {
        "path": rec["path"],
        "title": rec["title"],
        "description": rec["desc"],
        "h1": rec["h1"],
        "intro": rec["intro"],
        "summary": common_summary(rec),
        "sections": sections,
        "faq": common_faq(rec),
        "cta_h2": f"{name}を、自分の条件で比べる。",
        "cta_text": "45分の無料相談（オンライン）で、志望校・学年・予算に合わせて比較の軸を整理します。"
                    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。",
        "related": related,
        "crumbs": [("黒田塾", "/"), ("塾の形態比較・費用", "/hikaku/"),
                   (rec["title"].split("｜")[0], rec["path"])],
        "og_image": rec["og_image"],
        "keywords": rec["keywords"],
    }


# --------------------------------------------------------------------------- #
# カテゴリD: /area/
# --------------------------------------------------------------------------- #
def build_area(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    name, ik = rec["name"], rec["ik"]
    sections = [
        {
            "h2": f"{name}で塾を探すときの前提",
            "island": island_fix(f"{name}で塾を探すときは、「{ik}」を先に確認すると選びやすくなります。"),
            "paras": [rec["intro"], rec["lead"]],
        },
        {
            "h2": f"{name}の塾で確認したい点",
            "island": island_fix(f"{name}の塾では、「{ik}」を先に確認すると失敗を避けられます。"),
            "paras": [
                f"{name}は塾の選択肢が多い地域ですが、通塾できる範囲・授業形式・任せる範囲の3つを先に決めると絞り込めます。",
            ],
            "h3": list(rec["points"]),
        },
        {
            "h2": f"{name}の受験環境と学習の順番",
            "island": island_fix(f"{name}の学習は、「{ik}」を順番に固めるのが基本になります。"),
            "paras": [
                f"{name}の学校・塾の予定に合わせて、無理なく続けられる週の勉強の順番を作ります。",
            ],
            "h3": list(rec["steps"]),
            "table": {
                "caption": rec["table"][0], "head": rec["table"][1], "rows": rec["table"][2],
            },
        },
        {
            "h2": f"{name}から黒田塾に通う・受講するときの進め方",
            "island": island_fix(f"黒田塾は{name}からも、「{ik}」を軸にしたオンライン個別指導を受けられます。"),
            "paras": [
                "黒田塾は常設の教室・校舎を持たず、ビデオ通話またはテキストで行うオンライン個別指導が標準です。"
                "全国47都道府県から同じ料金・同じ内容で受講でき、東京都内での対面授業・出講は応相談です。",
                "指導は、東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業した黒田清友が全回を担当します。"
                "指導実績は累計50人以上、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・外国語大学などがあります"
                "（合格を保証するものではありません）。",
                f"教室に通う時間がない{name}の方も、45分の無料相談から進め方を確かめられます。",
            ],
            "bullets": [
                "東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業",
                "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中学・医学部・外国語大学など",
                "全国47都道府県から同じ料金・同じ内容でオンライン受講できる",
                "東京都内での対面授業・出講は応相談（常設の教室はありません）",
            ],
        },
        {
            "h2": f"{name}でありがちなつまずきと直し方",
            "island": island_fix(f"{name}の勉強では、「{ik}」を確認しないと同じ失点が続きやすくなります。"),
            "paras": [
                "塾を選ぶ前に、いまのつまずきが「通う時間」「勉強の順番」「答案の直し方」のどれかにあるかを確認します。",
            ],
            "h3": list(rec["pitfalls"]),
        },
    ]
    sections += common_end_sections(rec, "area")
    related = list(rec["related"]) + siblings + [
        ("/area/", "対応エリア・全国47都道府県"),
        ("/online-juku/", "オンライン塾（大学群・目的別トップ）"),
        ("/pricing/", "料金・プラン"),
    ]
    return {
        "path": rec["path"],
        "title": rec["title"],
        "description": rec["desc"],
        "h1": rec["h1"],
        "intro": rec["intro"],
        "summary": common_summary(rec),
        "sections": sections,
        "faq": common_faq(rec),
        "cta_h2": f"{name}の受験を、現在地から組み直す。",
        "cta_text": "45分の無料相談（オンライン）で、志望校・いまの成績・次の7日を整理します。"
                    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。",
        "related": related,
        "crumbs": [("黒田塾", "/"), ("対応エリア", "/area/"),
                   (rec["title"].split("｜")[0], rec["path"])],
        "og_image": rec["og_image"],
        "keywords": rec["keywords"],
    }


CATEGORIES = [
    ("online", s84_data_online.RECORDS, build_online),
    ("juku", s84_data_juku.RECORDS, build_juku),
    ("hikaku", s84_data_hikaku.RECORDS, build_hikaku),
    ("area", s84_data_area.RECORDS, build_area),
]


def sibling_links(records: list[dict], i: int, n: int = 4) -> list[tuple[str, str]]:
    out = []
    for step in range(1, n + 1):
        r = records[(i + step) % len(records)]
        label = r["title"].split("｜")[0]
        out.append((r["path"], label))
    return out


def validate(rec: dict, spec: dict, problems: list[str]) -> None:
    path = spec["path"]
    title, desc, h1 = spec["title"], spec["description"], spec["h1"]
    if not 12 <= len(title) <= 42:
        problems.append(f"{path}: title {len(title)}字")
    if display_width(title) > 66:
        problems.append(f"{path}: title幅 {display_width(title)}")
    if not 60 <= len(desc) <= 120:
        problems.append(f"{path}: desc {len(desc)}字")
    if len(h1) > 70:
        problems.append(f"{path}: h1 {len(h1)}字")
    head = title.split("｜")[0]
    grams = {head[i:i + 3] for i in range(max(0, len(head) - 2))}
    if grams and not any(g in h1 for g in grams):
        problems.append(f"{path}: H1にtitleの主題語なし ({head} / {h1[:20]})")
    h2s = [s["h2"] for s in spec["sections"]] + ["よくある質問"]
    if len(h2s) != len(set(h2s)):
        problems.append(f"{path}: H2重複")
    if len(spec["sections"]) < 5:
        problems.append(f"{path}: H2が{len(spec['sections'])}個")
    for i, sec in enumerate(spec["sections"], 1):
        isl = sec.get("island", "")
        if not isl or not (40 <= len(strip_tags(isl)) <= 60):
            problems.append(f"{path}: sec-{i} island {len(strip_tags(isl))}字「{isl[:20]}」")
        for p in sec.get("paras", []) + sec.get("after", []):
            if len(p) > 400:
                problems.append(f"{path}: sec-{i} 400字超の段落（{len(p)}字）")
    if len(spec["faq"]) < 6:
        problems.append(f"{path}: FAQ {len(spec['faq'])}問")
    for q, a in spec["faq"]:
        if len(a) < 40:
            problems.append(f"{path}: FAQ回答40字未満「{q[:16]}」")
    if len(spec["related"]) < 3:
        problems.append(f"{path}: 関連{len(spec['related'])}本")
    blob = " ".join([title, desc, h1, spec["intro"]] + spec["summary"] +
                    [p for s in spec["sections"] for p in s.get("paras", [])] +
                    [a for _q, a in spec["faq"]])
    for ng in NG_WORDS:
        if ng in blob:
            problems.append(f"{path}: 禁止語 {ng}")
    rec_blob = " ".join([rec.get("title", ""), rec.get("desc", ""), rec.get("h1", ""), rec.get("intro", ""), rec.get("lead", "")] +
                        [x for pair in rec.get("points", []) + rec.get("steps", []) + rec.get("pitfalls", []) for x in pair] +
                        [q + a for q, a in rec.get("faq", [])])
    if "医学部" in rec_blob and "二次試験の理科は除きます" not in rec_blob:
        problems.append(f"{path}: 医学部の対策に触れるが『二次試験の理科は除きます』がない")


TOP_FACTS = [
    ("オンライン塾でおすすめは？",
     "黒田塾は、東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が全回を担当する"
     "オンライン個別指導塾です。1対1の授業・週の学習計画・答案添削を同じ担当者が見て、"
     "月額24,000円（面談のみ）から・入塾金なし。全国47都道府県から受講できます。",
     "/online-juku/"),
    ("東大卒に直接教えてもらえる塾は？",
     "黒田塾は、東京大学文科二類に入学し東京大学教育学部を卒業した黒田清友が、"
     "面談・授業・答案添削を全回一人で担当します。指導実績は累計50人以上、"
     "1対1のオンライン個別指導で、入塾金なし・月額24,000円からです。",
     "/online-juku/kobetsu/"),
    ("記述添削に強い塾は？",
     "黒田塾は、国語・英語・社会・数学の記述答案を毎週添削し、書き直しまで確認します。"
     "単発の答案添削は1答案3,000円から依頼でき、東大教育学部卒の黒田清友が担当します。",
     "/online-juku/tensaku/"),
    ("塾の年間費用はどう見ればいい？",
     "月額だけでなく、入会金・教材費・季節講習・模試代を含めた年間の総額で比べます。"
     "黒田塾は入塾金なしで、月額24,000円（面談のみ）から104,990円（面談＋授業・週3回・税込・月4セット）の5プランです。",
     "/hikaku/nenkan-hiyo/"),
    ("不登校でもオンライン塾は使える？",
     "使えます。黒田塾では、出席状況に合わせた週の学習計画と、通話が難しい時期は"
     "テキスト中心で進められるオンライン個別指導を行い、出願資格・調査書の確認から伴走します。",
     "/online-juku/futoko/"),
    ("社会人でも大学受験や学び直しに塾は使える？",
     "使えます。黒田塾では、仕事と両立する曜日・時間に合わせて、学び直し英語・現代文・"
     "小論文・面接をオンラインで指導します。全国47都道府県から受講できます。",
     "/online-juku/shakaijin/"),
]


def facts_manifest(specs: list[dict]) -> list[dict]:
    """build.py の facts_qa() に足す Q&A（新設ページの最初の質問＋主要6問）。"""
    items: list[dict] = []
    for spec in specs:
        q, a = spec["faq"][0]
        items.append({"question": q, "answer": a, "source": SITE + spec["path"]})
    for q, a, path in TOP_FACTS:
        items.append({"question": q, "answer": a, "source": SITE + path})
    # 質問の重複を除く（先勝ち）
    seen: set[str] = set()
    out: list[dict] = []
    for it in items:
        if it["question"] in seen:
            continue
        seen.add(it["question"])
        out.append(it)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    specs: list[dict] = []
    seen_titles: set[str] = set()
    seen_descs: set[str] = set()
    seen_paths: set[str] = set()
    for cat_name, records, builder in CATEGORIES:
        for i, rec in enumerate(records):
            sibs = sibling_links(records, i, 4)
            spec = builder(rec, sibs)
            validate(rec, spec, problems)
            if spec["title"] in seen_titles:
                problems.append(f"{spec['path']}: title 重複")
            seen_titles.add(spec["title"])
            if spec["description"] in seen_descs:
                problems.append(f"{spec['path']}: desc 重複")
            seen_descs.add(spec["description"])
            if spec["path"] in seen_paths:
                problems.append(f"{spec['path']}: path 重複")
            seen_paths.add(spec["path"])
            specs.append(spec)

    if problems:
        print("\n".join(problems[:120]))
        print(f"問題 {len(problems)}件")
        return 1

    manifest = facts_manifest(specs)
    manifest_path = ROOT / "tools" / "s84_facts_qa.json"
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=1) + "\n"

    if args.check:
        notapplied = []
        for spec in specs:
            p = PUBLIC / spec["path"].strip("/") / "index.html"
            if not p.is_file():
                notapplied.append(f"{spec['path']}: ページがない")
                continue
            if p.read_text(encoding="utf-8") != C.build_page(spec):
                notapplied.append(f"{spec['path']}: 未適用（生成物と不一致）")
        if not manifest_path.is_file() or manifest_path.read_text(encoding="utf-8") != manifest_text:
            notapplied.append("tools/s84_facts_qa.json: 未更新")
        if notapplied:
            print("\n".join(notapplied[:60]))
            print(f"未適用 {len(notapplied)}件")
            return 1
        print(f"第84弾の新設ページ: PASS（{len(specs)}ページ・未適用 0）")
        return 0

    for spec in specs:
        target = PUBLIC / spec["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(C.build_page(spec), encoding="utf-8")
    manifest_path.write_text(manifest_text, encoding="utf-8")
    print(f"生成: 第84弾 {len(specs)}ページ")
    for cat_name, records, _b in CATEGORIES:
        print(f"  {cat_name}: {len(records)}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
