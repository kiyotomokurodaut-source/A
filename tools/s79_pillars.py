#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第79弾（2026-12-17）: 「オンライン塾 × 大学」の勝負ページを検索語に合わせて組み直す。

    python3 tools/s79_pillars.py           # 適用（冪等）
    python3 tools/s79_pillars.py --check   # 書かずに点検だけ行い、未適用があれば exit 1

## 方針（実測 2026-12-17 に基づく）
Google の「オンライン塾 東大」「東大 オンライン塾」で 31位以下、「オンライン塾 早慶」で 21位以下、
「オンライン塾 MARCH」「オンライン塾 おすすめ 大学受験」で 11位以下だった（「MARCH 塾 どこがいい」
だけは 8位前後で、AI概要にも黒田塾が引用されていた）。原因は、どのページも題名・H1が
「◯◯に強い塾・黒田塾」型で、検索語の語順「オンライン塾 ＋ 大学名」が先頭に来ていないこと。

そこで 1つの検索語につき 1つの勝負ページを決め、題名・説明文・H1・H2・本文の直答・比較表・
FAQ・構造化データを同じ語順に揃える。URL は変えない（773 URL・Muse同期・既存リンクを壊さない）。

* オンライン塾 東大 / 東大 オンライン塾        → /todai-juku/
* オンライン塾 早慶 / 早慶 塾 どこがいい       → /specialty/sokei-juku/
* オンライン塾 MARCH / オンライン塾でMARCH     → /specialty/march-juku/
* MARCH 塾 どこがいい（既存8位を守る）         → /specialty/march/
* オンライン塾 大学受験 おすすめ               → /daigaku-juken/
* 不登校 オンライン塾                          → /futoko/
* 社会人 英語 オンライン塾                     → /study-guides/otona-eigo-manabinaoshi/
* 東大・早慶・MARCH の総合                     → /（トップ）
* オンライン塾 の総合（選び方と料金）           → /online-tutoring/
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-17"
TODAY_JP = "2026年12月17日"

PILLARS = ["/todai-juku/", "/specialty/sokei-juku/", "/specialty/march-juku/", "/specialty/march/",
           "/daigaku-juken/", "/futoko/", "/study-guides/otona-eigo-manabinaoshi/"]
HUBS = ["/", "/online-tutoring/"]


def path_of(url: str) -> Path:
    return PUBLIC / "index.html" if url == "/" else PUBLIC / url.strip("/") / "index.html"


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def description_of(raw: str) -> str:
    for pat in (r'<meta content="([^"]*)" name="description"\s*/?>',
                r'<meta name="description" content="([^"]*)"\s*/?>'):
        m = re.search(pat, raw)
        if m:
            return m.group(1)
    return ""


def h1_of(raw: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", m.group(1))) if m else ""


# ------------------------------------------------------------------ 共通パーツ
def cmp_table(caption: str, rows: list[list[str]]) -> str:
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return ('<div class="table-scroll"><table class="guide-table">'
            f"<caption>{caption}</caption>"
            "<thead><tr><th>塾の型</th><th>向いている人</th><th>黒田塾との使い分け</th></tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


COMMON_ROWS = [
    ["集団塾・予備校", "大人数の講義を通しで受け、模試で位置を測りたい", "併用できます。計画と答案の確認だけを黒田塾に寄せる形"],
    ["映像授業", "自分のペースで、費用を抑えて進めたい", "併用できます。演習の確認と添削を外に出す形"],
    ["個別指導塾（対面）", "通える範囲に教室があり、対面で見てほしい", "全国どこからでも受けたい場合はオンラインの個別指導"],
    ["学習管理・コーチング型", "毎日の進捗を誰かに見てほしい", "同じ型に、答案添削と過去問の設計まで含めた形"],
    ["黒田塾（オンライン個別）", "答案を毎回同じ担当者に見てほしい", "月額24,000円〜・入塾金なし・45分の無料相談"],
]

PRICE_LINE = ("料金は継続受講が月額24,000円（面談のみ）〜104,990円（面談＋授業・週3回、税込・月4セット）で、"
              "入塾金はありません。単発の添削（1答案3,000円）とスポット相談（60分12,000円）だけでも利用できます。")


def query_block(sec_id: str, h2_main: str, island: str, conclusion: str, table_caption: str,
                points: list[str], fit: str, unfit: str, h2_price: str, price_island: str,
                price_text: str, links: str) -> str:
    li = "".join(f"<li>{p}</li>" for p in points)
    return (
        f'<!-- s79:query:start --><section id="{sec_id}">'
        f"<h2>{h2_main}</h2>"
        f'<p class="s58-island">{island}</p>'
        f"<p><strong>結論：</strong>{conclusion}</p>"
        + cmp_table(table_caption, COMMON_ROWS) +
        "<h3>どこがいいかを決める5つの確認点</h3><ol>" + li + "</ol>"
        "<h3>黒田塾が向く人・向かない人</h3>"
        f"<ul><li>向く人：{fit}</li><li>向かない人：{unfit}</li></ul>"
        f"<h2>{h2_price}</h2>"
        f'<p class="s58-island">{price_island}</p>'
        f"<p>{price_text}</p>"
        f"<p>{links}</p>"
        "</section><!-- s79:query:end -->"
    )


# ------------------------------------------------------------------ 各ページ
PAGES: dict[str, dict] = {
    "/todai-juku/": {
        "title": "オンライン塾で東大を目指す｜東大卒が答案と週次計画を見る｜黒田塾",
        "desc": "オンライン塾で東大を目指すなら黒田塾。東大文科二類に入学し教育学部を卒業した代表が全回担当し、"
                "科目の時間配分・答案添削・週次計画を設計します。入塾金なし、45分の無料相談。",
        "h1": "オンライン塾で東大を目指す。東大卒の代表が、答案と週次計画を直接見る。",
        "block": query_block(
            "s79-query",
            "オンライン塾で東大を目指すとき、どこがいいかを決める",
            "オンライン塾で東大を目指すなら、答案の添削と科目配分を同じ担当者が見られるかを先に確かめます。",
            "オンライン塾で東大を目指す場合、講義の量より「書いた答案が誰に返るか」「科目の時間配分を誰が決めるか」で選びます。"
            "黒田塾は、東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が全回を担当し、週の計画と答案添削を一人で見ます。",
            "オンライン塾の型と、東大志望での向き不向き",
            ["答案の添削が毎回同じ担当者に返るか（講師の交代で指摘が変わらないか）",
             "英語・数学・国語・社会の時間配分を、一つの計画で決められるか",
             "共通テストと二次試験の切り替え時期を、志望科類の配点から決められるか",
             "過去問の年度管理と、解き直しの記録が残るか",
             "料金が月額で読めるか（入塾金・教材費・季節講習の別建てがないか）"],
            "学校や予備校の授業はあるが、書いた答案を見る人がいない。独学の計画が崩れやすい。近くに東大対策の教室がない。",
            "大人数の講義を最初から最後まで通しで受けたい。校舎の自習室や毎日の声かけだけを求めている。",
            "オンライン塾で東大を受ける場合の費用",
            "東大を目指す場合の費用は、月額・回数・添削・入塾金に分けて並べると比べられます。",
            PRICE_LINE,
            '<a href="/data/todai-bunkei-math-50years/">東大文系数学50年分の出題データ</a>・'
            '<a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=todai&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/specialty/sokei-juku/">オンライン塾 早慶</a>・<a href="/specialty/march-juku/">オンライン塾 MARCH</a>',
        ),
        "faq": ("オンライン塾で東大対策はできますか？",
                "できます。黒田塾は、東大文科二類に入学し教育学部を2026年3月に卒業した代表が全回を担当し、"
                "答案の添削と週の計画をオンラインで返します。通塾は必要なく、全国どこからでも受けられます。",
                "s75-intent"),
    },
    "/specialty/sokei-juku/": {
        "title": "オンライン塾で早慶を目指す｜早慶合格実績・東大卒が全回担当｜黒田塾",
        "desc": "オンライン塾で早慶を目指すなら黒田塾。早稲田・慶應の合格実績があり、東大教育学部卒の代表が全回担当。"
                "学部ごとの配点から頼む範囲を決め、答案添削まで設計します。入塾金なし、45分の無料相談。",
        "h1": "オンライン塾で早慶を目指す。学部ごとの配点から、頼む範囲を1つに絞る。",
        "block": query_block(
            "s79-query",
            "オンライン塾で早慶を目指すとき、どこがいいかを決める",
            "オンライン塾で早慶を目指すなら、志望学部の配点と方式を先に決め、頼む範囲を1つに絞れるかで選びます。",
            "早慶は同じ「早慶」でも学部ごとに科目・配点・方式が違います。オンライン塾を選ぶときは、"
            "「どの学部の、どの方式に合わせて計画を組めるか」を先に確かめてください。黒田塾は、東大文科二類に入学し"
            "教育学部を卒業した代表が、志望学部の配点から計画と答案添削までを全回担当します。",
            "オンライン塾の型と、早慶志望での向き不向き",
            ["志望学部の配点と方式（一般・共通テスト利用）を、最初に確定できるか",
             "英語の配点が高い学部で、長文と英作文の添削が返るか",
             "小論文・論述のある学部で、書いた答案を毎回同じ担当者が見るか",
             "過去問を学部別に、年度と大問を分けて記録できるか",
             "料金が月額で読めるか（入塾金・季節講習の別建てがないか）"],
            "早稲田・慶應の志望学部は決まっているが、答案を見る人がいない。予備校の授業との両立で計画が崩れやすい。",
            "学部をまだ決めておらず、まず大人数の講義で全体像をつかみたい。",
            "オンライン塾で早慶を受ける場合の費用",
            "早慶を目指す場合の費用は、月額・回数・添削・入塾金に分けて並べると比べられます。",
            PRICE_LINE,
            '<a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=sokei&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/todai-juku/">オンライン塾 東大</a>・<a href="/specialty/march-juku/">オンライン塾 MARCH</a>',
        ),
        "faq": ("オンライン塾で早慶対策はできますか？",
                "できます。黒田塾は早稲田大学・慶應義塾大学の合格実績があり、東大教育学部卒の代表が全回担当します。"
                "志望学部の配点と方式を確認したうえで、英語・国語・社会の配分と答案添削をオンラインで設計します。",
                "byline"),
    },
    "/specialty/march-juku/": {
        "title": "オンライン塾でMARCHを目指す｜5大学の配点で頼む範囲を決める｜黒田塾",
        "desc": "オンライン塾でMARCH（マーチ）を目指すなら黒田塾。明治・青山学院・立教・中央・法政の配点から"
                "頼む範囲を1つに絞り、東大文科二類入学・教育学部卒の代表が答案添削まで全回担当。入塾金なし、45分の無料相談。",
        "h1": "オンライン塾でMARCH（マーチ）を目指す。5大学の形式差から、頼む範囲を決める。",
        "block": query_block(
            "s79-query",
            "オンライン塾でMARCHを目指すとき、どこがいいかを決める",
            "オンライン塾でMARCHを目指すなら、5大学の配点と方式の違いから、塾に頼む範囲を1つに絞れるかで選びます。",
            "MARCHは5大学・学部ごとに科目と配点が違うため、塾選びは「全部を任せるか」ではなく「どこを任せるか」で決めます。"
            "黒田塾は、東大文科二類に入学し教育学部を卒業した代表が、併願設計から答案添削までを全回担当します。",
            "オンライン塾の型と、MARCH志望での向き不向き",
            ["併願する5大学の配点と日程を、一つの表にできるか",
             "英語の配点が高い大学で、長文と英作文の添削が返るか",
             "共通テスト利用方式と一般選抜の比重を、いつ決めるか",
             "過去問を大学・学部別に、直す順番まで決められるか",
             "料金が月額で読めるか（入塾金・季節講習の別建てがないか）"],
            "5大学のどれを第一志望にするか決まっていて、基礎から標準問題の取りこぼしを直したい。",
            "まず大人数の講義で通史を一気に終わらせたい。毎日の声かけだけを求めている。",
            "オンライン塾でMARCHを受ける場合の費用",
            "MARCHを目指す費用は、月額・回数・添削・入塾金に分けて並べると比べやすいです。",
            PRICE_LINE,
            '<a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=march&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/specialty/march/">MARCH5大学の専門対策</a>・'
            '<a href="/todai-juku/">オンライン塾 東大</a>・<a href="/specialty/sokei-juku/">オンライン塾 早慶</a>',
        ),
        "faq": ("オンライン塾でMARCH対策はできますか？",
                "できます。黒田塾は明治大学・法政大学などの合格実績があり、東大教育学部卒の代表が全回担当します。"
                "5大学の配点を並べたうえで、英語・国語・社会の配分と答案添削をオンラインで設計します。",
                "s75-intent"),
    },
    "/specialty/march/": {
        "title": "MARCH塾はどこがいい？併願5大学の配点で選ぶ｜黒田塾",
        "desc": "MARCH塾はどこがいいかを、併願する5大学の配点と方式から決めます。明治・青山学院・立教・中央・法政の"
                "出題傾向と、塾に頼む範囲・費用を東大教育学部卒の代表が整理。入塾金なし、45分の無料相談。",
        "h1": "MARCH塾はどこがいいか。併願する5大学の配点から選ぶ。",
        "block": query_block(
            "s79-query",
            "MARCH塾はどこがいいか。5つの確認点で決める",
            "MARCH塾はどこがいいかは、併願する5大学の配点と、塾に頼む範囲を1つに絞れるかで決まります。",
            "「MARCHに強い」と名乗る塾は多く、合格者数の母数も数え方も違います。比較するときは実績の数字より、"
            "①併願5大学の配点を一つの計画にできるか②答案が誰に返るか③費用が月額で読めるか、の3点を先に見てください。",
            "MARCH塾の型と、向き不向き",
            ["併願5大学の配点と日程を、一つの表にできるか",
             "答案の添削が毎回同じ担当者に返るか",
             "共通テスト利用方式と一般選抜の比重を、いつ決めるか",
             "過去問の年度管理と解き直しの順番まで決められるか",
             "合格者数の母数（現役／既卒、延べ人数か実人数か）を確認できるか"],
            "5大学の併願が多く、計画と答案をまとめて見てほしい。",
            "合格者数の規模だけで塾を決めたい。",
            "MARCH塾の費用は、月額で読めるか",
            "MARCH塾の費用は、月額・回数・添削・入塾金に分けて並べると比べられます。",
            PRICE_LINE,
            '<a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=march&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/specialty/march-juku/">オンライン塾でMARCHを目指す</a>',
        ),
        "faq": ("MARCH塾はどこがいいですか？",
                "併願する5大学の配点を一つの計画にまとめられ、答案の添削が毎回同じ担当者に返り、費用が月額で読める塾です。"
                "黒田塾は東大文科二類入学・教育学部卒の代表が全回担当し、月額24,000円から入塾金なしで受講できます。",
                "s59-list"),
    },
    "/daigaku-juken/": {
        "title": "大学受験のオンライン塾｜おすすめの選び方と料金比較｜黒田塾",
        "desc": "大学受験のオンライン塾は、任せる範囲で選びます。集団・映像・個別・コーチングの4形態を比べ、"
                "東大文科二類入学・教育学部卒の代表が全回担当する黒田塾の料金と進め方を整理。入塾金なし、45分の無料相談。",
        "h1": "大学受験のオンライン塾は、おすすめの前に「任せる範囲」で選ぶ。",
        "block": query_block(
            "s79-query",
            "大学受験のオンライン塾は、どこがいいかを決める",
            "大学受験のオンライン塾は、授業・計画・添削のどこを任せるかを決めると、候補が2〜3に絞られます。",
            "大学受験のオンライン塾は、①授業を任せるのか②計画と進捗を任せるのか③答案の添削を任せるのかで、"
            "選ぶべき塾が変わります。黒田塾は3つを同じ担当者が見る形で、月額24,000円（面談のみ）から始められます。",
            "大学受験のオンライン塾の型と向き不向き",
            ["任せたいのは授業か、計画か、添削か（1つに決める）",
             "志望校の配点から、科目の時間配分を決められるか",
             "答案の添削が毎回同じ担当者に返るか",
             "入塾金・教材費・季節講習を含めた総額が読めるか",
             "無料の相談で、次にやることを1つに絞ってもらえるか"],
            "授業はあるが計画と添削が足りない。地方で対面の選択肢が少ない。",
            "有名講師の講義を大量に受けたい。",
            "大学受験のオンライン塾の費用",
            "オンライン塾の費用は、月額と総額に分けて並べると判断しやすくなります。",
            PRICE_LINE,
            '<a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=daigaku&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/todai-juku/">オンライン塾 東大</a>・<a href="/specialty/sokei-juku/">オンライン塾 早慶</a>・'
            '<a href="/specialty/march-juku/">オンライン塾 MARCH</a>',
        ),
        "faq": ("大学受験のオンライン塾はどこがいいですか？",
                "授業・計画・添削のどこを任せるかを先に決めると、候補は2〜3に絞られます。黒田塾は3つを同じ担当者が見る形で、"
                "東大文科二類入学・教育学部卒の代表が全回担当し、月額24,000円（税込・月4セット）から受講できます。",
                "s75-intent"),
    },
    "/futoko/": {
        "title": "不登校の子のオンライン塾｜自宅から学習を再開する支援｜黒田塾",
        "desc": "不登校の子のオンライン塾なら黒田塾。小・中・高校生の勉強と大学進学を、東大文科二類入学・教育学部卒の"
                "塾長が1対1で担当。通話が難しい時期はテキストだけでも進められます。指導実績50人以上、45分の無料相談。",
        "h1": "不登校の子のオンライン塾は、自宅から学習を再開できるかで選ぶ。",
        "block": (
            '<!-- s79:query:start --><section id="s79-query">'
            "<h2>不登校の子のオンライン塾を選ぶとき、確認する3点</h2>"
            '<p class="s58-island">不登校の子のオンライン塾は、通話が難しくても続けられる形かどうかを先に確かめます。</p>'
            "<p><strong>結論：</strong>不登校の子のオンライン塾は、①登校の状況に合わせて週の量を調整できるか"
            "②通話が難しい日にテキストだけで進められるか③学校との手続き（出席扱い・単位・調査書）を理解しているか、"
            "の3点で選びます。黒田塾は、東大文科二類に入学し教育学部を卒業した代表が全回を担当し、"
            "話せない時期は答案の写真と文章だけで進められます。</p>"
            "<ul><li>週の回数と1回の長さを、体調に合わせて変えられます</li>"
            "<li>ビデオ通話が難しい日は、テキストと答案の写真だけで進めます</li>"
            "<li>出席扱い・単位・調査書の条件は、学校と自治体の案内を確認したうえで一緒に整理します</li></ul>"
            "<h2>不登校の子がオンライン塾を使う場合の費用</h2>"
            f"<p>{PRICE_LINE}</p>"
            '<p><a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=futoko&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/hattatsu/">発達障害・グレーゾーンの学習支援</a></p>'
            "</section><!-- s79:query:end -->"
        ),
        "faq": ("不登校でもオンライン塾を利用できますか？",
                "利用できます。黒田塾は教室を持たないオンライン専業で、通話が難しい時期は答案の写真と文章のやり取りだけで"
                "進められます。出席扱い・単位・調査書の条件は学校と自治体の案内によって異なるため、面談で一緒に確認します。",
                "s75-intent"),
    },
    "/study-guides/otona-eigo-manabinaoshi/": {
        "title": "社会人の英語学び直し｜オンライン塾で独学を組み直す｜黒田塾",
        "desc": "社会人の英語学び直しは、独学の計画をオンライン塾で組み直すと続きます。中学英語の戻る範囲と週の固定枠を決め、"
                "東大文科二類入学・教育学部卒の塾長が答案と計画を確認。45分の無料相談、月額24,000円から。",
        "h1": "社会人の英語学び直しは、独学の組み直しをオンライン塾で支える。",
        "block": (
            '<!-- s79:query:start --><section id="s79-query">'
            "<h2>社会人がオンライン塾で英語を学び直すとき、確認する3点</h2>"
            '<p class="s58-island">社会人の英語学び直しは、戻る範囲を絞れるかと、週の固定枠を作れるかで続き方が変わります。</p>'
            "<p><strong>結論：</strong>社会人がオンライン塾で英語を学び直す場合、①中学英語のどこまで戻るかを絞れるか"
            "②仕事と両立できる時間帯に面談・授業を置けるか③目的（仕事・TOEIC・英検）に合わせて教材を選べるか、"
            "の3点を確認します。黒田塾は、東大文科二類に入学し教育学部を卒業した代表が全回を担当します。</p>"
            "<ul><li>平日夜・土日の枠から、続けられる時間を先に決めます</li>"
            "<li>中学英語の文法と基本語彙まで戻り、必要な範囲だけ復習します</li>"
            "<li>通話が難しい週は、テキストと答案の写真だけで進められます</li></ul>"
            "<h2>社会人がオンライン塾で英語を学び直す場合の費用</h2>"
            f"<p>{PRICE_LINE}</p>"
            '<p><a href="/pricing/">料金の5プラン</a>・'
            '<a href="/contact/?topic=otona-eigo&amp;source=s79#consultation-flow" rel="nofollow">45分の無料相談</a>・'
            '<a href="/english-support/">英語長文の読み方から直す</a></p>'
            "</section><!-- s79:query:end -->"
        ),
        "faq": ("社会人がオンライン塾で英語を学び直せますか？",
                "学び直せます。黒田塾は社会人の英語学び直しに対応し、中学英語の文法と基本語彙まで戻る範囲を絞って、"
                "仕事と両立できる週の固定枠を決めます。通話が難しい週はテキストだけで進められます。",
                "s75-intent"),
    },
}

HUB_TITLES = {
    "/": {
        "title": "東大・早慶・MARCH対策のオンライン塾｜東大卒が全回担当｜黒田塾",
        "desc": "東大・早慶・MARCH対策のオンライン塾、黒田塾。東大文科二類に入学し教育学部を卒業した代表が全回担当し、"
                "指導実績50人以上。入塾金なし・月額24,000円から、45分の無料相談はオンラインで。",
    },
    "/online-tutoring/": {
        "title": "オンライン塾の選び方と料金｜東大卒が全回担当・全国対応｜黒田塾",
        "desc": "オンライン塾の選び方と料金。中学受験から大学受験・補習まで、東大文科二類入学・教育学部卒の塾長が全回担当します。"
                "指導実績50人以上、月額24,000円〜（税込）、45分の無料相談はオンラインで。",
    },
}

JUMP_NAV = (
    '<!-- s79:jump:start --><nav aria-label="大学別のオンライン塾" class="jump-links s79-jump">'
    '<p><strong>大学別に読む：</strong>'
    '<a href="/todai-juku/">オンライン塾 東大</a>'
    '<a href="/specialty/sokei-juku/">オンライン塾 早慶</a>'
    '<a href="/specialty/march-juku/">オンライン塾 MARCH</a>'
    '<a href="/daigaku-juken/">大学受験のオンライン塾 おすすめ</a>'
    '<a href="/chugaku-juken/online/">中学受験 オンライン塾</a>'
    '<a href="/futoko/">不登校 オンライン塾</a>'
    "</p></nav><!-- s79:jump:end -->"
)

# 「検索語から探す」表をハブ（/specialty/）に置く。アンカーは検索語そのもの。
SEARCH_TERMS = [
    ("オンライン塾 東大", "/todai-juku/", "東大文科二類出身の代表が全回担当。答案と週次計画を直接見る"),
    ("オンライン塾 早慶", "/specialty/sokei-juku/", "学部・方式ごとの配点から、頼む範囲を1つに絞る"),
    ("オンライン塾 MARCH", "/specialty/march-juku/", "5大学の配点から、塾に頼む範囲を決める"),
    ("MARCH 塾 どこがいい", "/specialty/march/", "塾選びの5つの確認点と、費用の見方"),
    ("大学受験のオンライン塾 おすすめ", "/daigaku-juken/", "集団・映像・個別・コーチングの4形態を比べる"),
    ("オンライン塾の選び方と料金", "/online-tutoring/", "受講形態・料金・45分の無料相談"),
    ("不登校 オンライン塾", "/futoko/", "自宅から学習を再開する支援と、確認する3点"),
    ("社会人 英語 オンライン塾", "/study-guides/otona-eigo-manabinaoshi/", "独学の組み直しと、週の固定枠の作り方"),
    ("中学受験 オンライン塾", "/chugaku-juken/online/", "週の設計と、答案の戻り方で選ぶ"),
]


def search_term_block() -> str:
    rows = "".join(f'<tr><td><a href="{u}">{t}</a></td><td>{note}</td></tr>' for t, u, note in SEARCH_TERMS)
    return (
        '<!-- s79:terms:start --><section id="s79-terms"><h2>検索語から探す（大学別のオンライン塾）</h2>'
        "<p>よく検索される言葉から、読むページを選べます。同じ語で複数のページが競合しないよう、"
        "語ごとに1ページへ集約しています。</p>"
        '<div class="table-scroll"><table class="guide-table"><caption>検索語と読むページ</caption>'
        "<thead><tr><th>検索語</th><th>その語で読むページの内容</th></tr></thead>"
        f"<tbody>{rows}</tbody></table></div></section><!-- s79:terms:end -->"
    )


def _faq_array_bounds(raw: str, anchor: int) -> tuple[int, int] | None:
    """`"mainEntity":[` の直後（anchor）から、対応する `]` の位置までを返す。"""
    depth = 0
    i = anchor
    in_str = False
    esc = False
    while i < len(raw):
        ch = raw[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
                if depth == 0:
                    return anchor, i
        i += 1
    return None


def _split_top_level(body: str) -> list[str]:
    items, depth, cur, in_str, esc = [], 0, [], False, False
    for ch in body:
        if in_str:
            cur.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
            cur.append(ch)
        elif ch in "{[":
            depth += 1
            cur.append(ch)
        elif ch in "}]":
            depth -= 1
            cur.append(ch)
        elif ch == "," and depth == 0:
            items.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        items.append("".join(cur))
    return items


def _apply_faq(raw: str, q: str, a: str) -> bool:
    """画面（details）と FAQPage（mainEntity）へ、同じ位置に質問を1件足す。"""
    import json as _json
    details = f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
    item = _json.dumps({"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}},
                       ensure_ascii=False, separators=(",", ":"))
    changed = False

    # 既存の重複・位置ずれをならす
    m = re.search(r'<details class="answer-box"><summary>' + re.escape(q) + r"</summary>.*?</details>",
                  raw, re.S)
    if m:
        raw = raw.replace(m.group(0), "", 1)
        changed = True
    mi = re.search(r'"mainEntity":\[', raw)
    if not mi:
        raise SystemExit("FAQPage の mainEntity が見つかりません")
    bounds = _faq_array_bounds(raw, mi.end() - 1)
    if bounds:
        left, right = bounds
        body = raw[left + 1:right]
        items = [x for x in _split_top_level(body) if x.strip()]
        kept = [x for x in items if q not in x]
        if len(kept) != len(items):
            raw = raw[:left + 1] + ",".join(kept) + raw[right:]
            changed = True

    # 画面: FAQ セクションの末尾に足す
    fs = raw.find('<section id="faq">')
    if fs < 0:
        raise SystemExit("FAQセクションが見つかりません")
    fe = raw.find("</section>", fs)
    raw = raw[:fe] + details + raw[fe:]
    changed = True

    # 画面の並びでの位置を取り、JSON-LD も同じ位置に入れる
    visible = re.findall(r'<details class="answer-box"><summary>(.*?)</summary>', raw, re.S)
    idx = [i for i, v in enumerate(visible) if re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", v)) == q]
    pos = idx[0] if idx else len(visible) - 1

    mi = re.search(r'"mainEntity":\[', raw)
    bounds = _faq_array_bounds(raw, mi.end() - 1)
    if not bounds:
        raise SystemExit("FAQPage の mainEntity の終端が見つかりません")
    left, right = bounds
    items = [x for x in _split_top_level(raw[left + 1:right]) if x.strip()]
    pos = min(pos, len(items))
    items.insert(pos, item)
    raw = raw[:left + 1] + ",".join(items) + raw[right:]
    _apply_faq.raw = raw  # type: ignore[attr-defined]
    return changed


def set_meta(raw: str, old: str, new: str) -> str:
    return raw.replace(old, new)


def touch_date(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'(<meta name="last-modified" content=")\d{4}-\d{2}-\d{2}(")',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r"更新日：<time datetime=\"\d{4}-\d{2}-\d{2}\">[^<]*</time>",
                 f'更新日：<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r"更新日：\d{4}年\d{1,2}月\d{1,2}日", f"更新日：{TODAY_JP}", raw)
    return raw


def apply_page(url: str, spec: dict) -> bool:
    p = path_of(url)
    raw = p.read_text(encoding="utf-8")
    changed = False

    old_title = re.search(r"<title>(.*?)</title>", raw, re.S).group(1)
    if old_title != spec["title"]:
        raw = set_meta(raw, old_title, spec["title"])
        changed = True

    old_desc = description_of(raw)
    if old_desc and old_desc != spec["desc"]:
        raw = set_meta(raw, old_desc, spec["desc"])
        changed = True

    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    if m:
        new_h1_html = spec["h1"]
        if m.group(1) != new_h1_html:
            raw = raw[:m.start(1)] + new_h1_html + raw[m.end(1):]
            changed = True

    if 'id="s79-query"' in raw:
        cur = re.search(r"<!-- s79:query:start -->.*?<!-- s79:query:end -->", raw, re.S)
        if cur and cur.group(0) != spec["block"]:
            raw = raw.replace(cur.group(0), spec["block"], 1)
            changed = True
    else:
        anchor_id = spec.get("faq", (None, None, ""))[2]
        block = spec["block"]
        if anchor_id == "byline":
            bm = re.search(r'<p class="byline">.*?</p>', raw, re.S)
            if not bm:
                raise SystemExit(f"{url}: byline が見つかりません")
            raw = raw[: bm.end()] + block + raw[bm.end():]
        else:
            marker = f'<section id="{anchor_id}">'
            if marker in raw:
                raw = raw.replace(marker, block + marker, 1)
            else:
                bm = re.search(r'<p class="byline">.*?</p>', raw, re.S)
                if not bm:
                    raise SystemExit(f"{url}: 挿入位置が見つかりません")
                raw = raw[: bm.end()] + block + raw[bm.end():]
        changed = True

    # FAQ（画面＋FAQPage JSON-LD）
    faq = spec.get("faq")
    if faq:
        q, a, _ = faq
        changed = _apply_faq(raw, q, a) or changed
        raw = _apply_faq.raw  # type: ignore[attr-defined]
    if changed:
        raw = touch_date(raw)
        p.write_text(raw, encoding="utf-8")
    return changed


# /online-tutoring/ は growth-r21（5.4KB）のうち r21-section / r21-inline-links しか使っていない。
# 第79弾で大学別ジャンプを足したぶん、モバイル初期表示が 220KB を超えたため、
# 第75弾で作った r21-lite（459B・同じ3規則）に差し替える（deep #110）。
CSS_SWAPS = {
    "/online-tutoring/": ("/assets/growth-r21-360509ff81fc.css", "/assets/r21-lite-r75-5a6a890576b5.css"),
}


def apply_hubs() -> list[str]:
    done = []
    for url, spec in HUB_TITLES.items():
        p = path_of(url)
        raw = p.read_text(encoding="utf-8")
        changed = False
        old_title = re.search(r"<title>(.*?)</title>", raw, re.S).group(1)
        if old_title != spec["title"]:
            raw = set_meta(raw, old_title, spec["title"])
            changed = True
        old_desc = description_of(raw)
        if old_desc and old_desc != spec["desc"]:
            raw = set_meta(raw, old_desc, spec["desc"])
            changed = True
        swap = CSS_SWAPS.get(url)
        if swap and swap[0] in raw:
            raw = raw.replace(swap[0], swap[1], 1)
            changed = True
        if '<!-- s79:jump:start -->' not in raw:
            if "</main>" in raw:
                raw = raw.replace("</main>", JUMP_NAV + "</main>", 1)
                changed = True
        if changed:
            raw = touch_date(raw)
            p.write_text(raw, encoding="utf-8")
            done.append(url)
    return done


def apply_specialty_hub() -> bool:
    p = PUBLIC / "specialty" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if 'id="s79-terms"' in raw:
        return False
    anchor = "<!-- s59:specialty-list:end -->"
    if anchor not in raw:
        raise SystemExit("/specialty/: 挿入位置（s59:specialty-list:end）が見つかりません")
    raw = raw.replace(anchor, anchor + search_term_block(), 1)
    raw = touch_date(raw)
    p.write_text(raw, encoding="utf-8")
    return True


def context_links() -> list[str]:
    """大学群の下層ページから勝負ページへ、検索語のアンカーで1本ずつ送る。"""
    groups = {
        "/todai-juku/": (r"todai", "オンライン塾 東大", "東大を目指す場合の塾の選び方は"),
        "/specialty/sokei-juku/": (r"soukei|waseda|keio", "オンライン塾 早慶", "早慶を目指す場合の塾の選び方は"),
        "/specialty/march-juku/": (r"march|meiji|aoyama|rikkyo|chuo|hosei", "オンライン塾 MARCH",
                                   "MARCHを目指す場合の塾の選び方は"),
    }
    done = []
    for target, (pat, label, lead) in groups.items():
        for f in sorted(PUBLIC.rglob("index.html")):
            rel = "/" + str(f.parent.relative_to(PUBLIC)) + "/" if f.parent != PUBLIC else "/"
            if rel in PILLARS or rel == "/":
                continue
            slug = rel.strip("/")
            if not re.search(pat, slug):
                continue
            raw = f.read_text(encoding="utf-8")
            if 'class="s79-xlink"' in raw or "</main>" not in raw:
                continue
            line = (f'<!-- s79:xlink:start --><p class="s79-xlink">{lead}'
                    f'<a href="{target}">{label}</a>にまとめています。</p><!-- s79:xlink:end -->')
            raw = raw.replace("</main>", line + "</main>", 1)
            f.write_text(raw, encoding="utf-8")
            done.append(rel)
    return done


def inspect() -> list[str]:
    problems: list[str] = []
    for url, spec in {**PILLARS_SPECS(), **HUB_TITLES}.items():
        p = path_of(url)
        if not p.is_file():
            problems.append(f"{url}: ページがない")
            continue
        raw = p.read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", raw, re.S).group(1)
        if title != spec["title"]:
            problems.append(f"{url}: 題名が未適用")
        if display_width(title) > 66:
            problems.append(f"{url}: 題名の表示幅 {display_width(title)}")
        desc = description_of(raw)
        if desc != spec["desc"]:
            problems.append(f"{url}: 説明文が未適用")
        if not 50 <= len(desc) <= 120:
            problems.append(f"{url}: 説明文 {len(desc)}字")
        if url not in HUB_TITLES and 'id="s79-query"' not in raw:
            problems.append(f"{url}: 直答・比較表の節がない")
        head = title.split("｜")[0]
        grams = {head[i:i + 3] for i in range(len(head) - 2)}
        if not any(g in h1_of(raw) for g in grams):
            problems.append(f"{url}: H1に題名の主題語がない")
    sp = (PUBLIC / "specialty" / "index.html").read_text(encoding="utf-8")
    if 'id="s79-terms"' not in sp:
        problems.append("/specialty/: 検索語表がない")
    for url in ("/", "/online-tutoring/"):
        if '<!-- s79:jump:start -->' not in path_of(url).read_text(encoding="utf-8"):
            problems.append(f"{url}: 大学別ジャンプがない")
    return problems


def PILLARS_SPECS() -> dict:
    return PAGES


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if args.check:
        problems = inspect()
        if problems:
            print(f"未適用・不備 {len(problems)}件")
            for x in problems:
                print("  -", x)
            return 1
        print("第79弾の勝負ページ: PASS（未適用 0）")
        return 0

    changed = [u for u, spec in PAGES.items() if apply_page(u, spec)]
    hubs = apply_hubs()
    sp = apply_specialty_hub()
    links = context_links()
    print(f"勝負ページ更新: {len(changed)} {changed}")
    print(f"ハブ更新: {len(hubs)} {hubs}")
    print(f"/specialty/ 検索語表: {'追加' if sp else '既存'}")
    print(f"文脈リンク追加: {len(links)}ページ")
    problems = inspect()
    if problems:
        print(f"点検: 不備 {len(problems)}件")
        for x in problems:
            print("  -", x)
        return 1
    print("点検: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
