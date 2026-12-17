#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第80弾（2026-12-17）: 勝負ページ（東大・早慶・MARCH）の一次情報とFAQを補強する。

    python3 tools/s80_pillars.py           # 適用（冪等）
    python3 tools/s80_pillars.py --check   # 書かずに未適用だけ数える（exit 1）

1. `/todai-juku/` の「東大文系数学の出題データ」節に、50年分データ（1977〜2026年・200問）の
   具体的な傾向（主分野の順位・直近10年・年代別・大問番号別）と年代別の表を加える。
   数値は `/data/todai-bunkei-math-50years/` に掲載している値だけで、新しい数値は作らない。
2. 4つの勝負ページ（`/todai-juku/` `/specialty/sokei-juku/` `/specialty/march-juku/` `/specialty/march/`）の
   表に `data-cite`（出典と時点）を付け、ページ内に時点の注記を1つ置く。
3. 未収録だった必須FAQ（東大生講師と東大卒のプロ講師／地方在住／浪人・宅浪／1科目だけ）を、
   画面の `<details class="answer-box">` と FAQPage JSON-LD の同じ位置に足す（s59 の順序照合に合わせる）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

PILLARS = ["/todai-juku/", "/specialty/sokei-juku/", "/specialty/march-juku/", "/specialty/march/"]
AS_OF = "2026年12月時点"

CITE_NOTE = (
    '<!-- s80:cite-note --><p class="fine-print">このページの数値（配点・募集人員・日程・料金）は、'
    '各大学が公開する学生募集要項と黒田塾の公開料金をもとに、' + AS_OF +
    'で確認したものです。翌年度の要項が公表された場合は、そちらを優先してください。</p>'
)


def cite_for(caption: str, url: str) -> str:
    c = caption or ""
    if "料金" in c or "費用" in c or "税込" in c:
        return f"黒田塾の公開料金（{AS_OF}・税込・月4セット）"
    if any(k in c for k in ("配点", "募集", "日程", "時間割", "入試", "選抜", "試験")):
        return f"各大学の学生募集要項（2027年度・{AS_OF}）"
    return f"黒田塾の整理（{AS_OF}）"


def page_path(url: str) -> Path:
    return PUBLIC / "index.html" if url == "/" else PUBLIC / url.strip("/") / "index.html"


def add_data_cite(html: str, url: str) -> tuple[str, int]:
    n = 0

    def repl(m: re.Match[str]) -> str:
        nonlocal n
        tag = m.group(0)
        if "data-cite=" in tag:
            return tag
        block = html[m.start():m.start() + 900]
        cap = re.search(r"<caption[^>]*>(.*?)</caption>", block, re.S)
        caption = re.sub(r"<[^>]+>", "", cap.group(1)) if cap else ""
        val = cite_for(caption, url)
        n += 1
        return tag[:-1] + f' data-cite="{val}">'

    return re.sub(r"<table\b[^>]*>", repl, html), n


def add_cite_note(html: str) -> tuple[str, int]:
    if "s80:cite-note" in html:
        return html, 0
    m = re.search(r'</table></div>', html)
    if not m:
        return html, 0
    return html[:m.end()] + CITE_NOTE + html[m.end():], 1


# ---------------------------------------------------------------- 東大文系数学50年分
TODAI_DATA = """<!-- s80:todai-data --><p>50年分を並べると、主分野は図形と方程式49問（24.5%）、微積分42問（21.0%）、確率・場合の数31問（15.5%）の順で、この3分野で全体の61.0%を占めます。ただし直近10年（2017〜2026年・40問）だけを見ると微積分10問が最多で、図形と方程式7問、確率・場合の数9問と、50年全体の順位と入れ替わります。「昔から同じ傾向」と捉えず、直近の列を分けて見てください。</p>
<div class="table-scroll"><table class="guide-table" data-cite="東大文系数学50年の出題データ（1977〜2026年・200問・主分野で集計・2026年12月時点）"><caption>東大文系数学の年代別の主分野（1977〜2026年・200問）</caption><thead><tr><th scope="col">年代</th><th scope="col">問題数</th><th scope="col">1位</th><th scope="col">2位</th><th scope="col">3位</th></tr></thead><tbody><tr><td>1977〜1989年</td><td>52問</td><td>図形と方程式 13問</td><td>微積分 10問</td><td>行列 8問</td></tr><tr><td>1990〜1999年</td><td>40問</td><td>図形と方程式 13問</td><td>微積分 7問</td><td>関数・方程式 4問</td></tr><tr><td>2000〜2010年</td><td>44問</td><td>確率・場合の数 12問</td><td>微積分 11問</td><td>図形と方程式 8問</td></tr><tr><td>2011〜2020年</td><td>40問</td><td>図形と方程式 12問</td><td>整数 8問</td><td>確率・場合の数 8問</td></tr><tr><td>2021〜2026年</td><td>24問</td><td>微積分 7問</td><td>確率・場合の数 6問</td><td>図形と方程式 3問</td></tr></tbody></table></div>
<p>大問番号でも役割が分かれます。第1問は微積分18問（36.0%）が最も多く、立ち上がりの1問に計算量のある関数処理が置かれる形が定番です。第4問は確率・場合の数13問（26.0%）が最多で、場合分けと数え上げの正確さが得点を分けます。文理共通の問題は39問あり、理系の対策がそのまま文系にも効く年度があります。年度・大問番号・分野の一覧と出典は<a href="/data/todai-bunkei-math-50years/">東大文系数学50年の出題データ</a>にまとめています。</p>"""


def add_todai_data(html: str) -> tuple[str, int]:
    if "s80:todai-data" in html:
        return html, 0
    # 「東大文系数学の出題データ」節の末尾（</section> の直前）に入れる
    i = html.find('id="data-link"')
    if i < 0:
        return html, 0
    j = html.find("</section>", i)
    if j < 0:
        return html, 0
    return html[:j] + TODAI_DATA + html[j:], 1


# ---------------------------------------------------------------- FAQ
FAQ = {
    "/todai-juku/": [
        ("東大生講師と東大卒のプロ講師は、どちらがよいですか？",
         "どちらが上とは一概に言えません。東大生講師は合格した経験を近い距離で聞ける一方、指導年数や、計画の管理まで担えるかは人によります。"
         "黒田塾は、東大文科二類に入学し教育学部を2026年3月に卒業した代表が全回を担当し、指導実績は累計50人以上です。"
         "担当が毎回変わることを避けたい場合は、東大卒の講師が全回を担当する形が向いています。"),
        ("地方に住んでいても、東大対策はできますか？",
         "できます。黒田塾はオンライン個別指導で、全国47都道府県から同じ料金・同じ内容で受講できます。"
         "授業はビデオ通話、答案は撮影して共有し、添削は文章の指摘で返します。教室・校舎はないため、通塾の時間はかかりません。"),
        ("浪人・宅浪でも受講できますか？",
         "できます。浪人・宅浪の方は、予備校や自習の予定をそのままにして、週次の計画と答案添削だけを追加する使い方ができます。"
         "面談のみのプラン（月額24,000円・税込・月4セット）から始められ、入塾金はありません。"),
        ("1科目だけ頼めますか？",
         "頼めます。授業のみ（週1回・月額30,000円）で1科目から始められます。計画だけを整えたい場合は面談のみ（月額24,000円）、"
         "答案1通だけなら単発添削（3,000円）で足ります。"),
    ],
    "/specialty/sokei-juku/": [
        ("地方に住んでいても、早慶対策はできますか？",
         "できます。黒田塾はオンライン個別指導で全国47都道府県から受講でき、料金は地域で変わりません。"
         "早慶は学部ごとに配点と形式が違うため、志望学部の募集要項を画面で一緒に確認しながら、受ける科目と配分を決めます。"),
        ("浪人・宅浪でも早慶対策はできますか？",
         "できます。予備校や自習の予定を保ったまま、週次の計画と答案添削だけを追加できます。"
         "面談のみ（月額24,000円・税込）から始められ、入塾金はありません。"),
        ("1科目だけ頼めますか？",
         "頼めます。授業のみ（週1回・月額30,000円）で1科目から始められます。早慶は英語の配点が大きい学部が多いため、"
         "まず英語1科目に絞り、答案の直し方から整える使い方もあります。"),
    ],
    "/specialty/march-juku/": [
        ("地方に住んでいても、MARCH対策はできますか？",
         "できます。オンライン個別指導で全国47都道府県から受講でき、料金は地域や志望校で変わりません。"
         "MARCHは大学・学部ごとに配点が違うため、志望学部の募集要項を見ながら受ける科目を決めます。"),
        ("浪人・宅浪でもMARCH対策はできますか？",
         "できます。自習の予定をそのままに、週次の計画と答案添削だけを追加する形が組みやすいです。"
         "面談のみ（月額24,000円・税込）から始められ、入塾金はありません。"),
    ],
    "/specialty/march/": [
        ("地方に住んでいても、MARCHの塾は利用できますか？",
         "利用できます。黒田塾はオンライン個別指導で全国47都道府県から受講でき、料金は地域で変わりません。"
         "教室への通塾はないため、部活や学校の予定に合わせて時間を決められます。"),
        ("浪人・宅浪でもMARCH対策はできますか？",
         "できます。宅浪の方は生活リズムが崩れやすいため、週1回の面談で計画を組み直し、答案は撮影して添削します。"
         "面談のみ（月額24,000円・税込）から始められます。"),
        ("1科目だけ頼めますか？",
         "頼めます。授業のみ（週1回・月額30,000円）で1科目から始められます。MARCHは英語の配点が大きい大学が多いため、"
         "英語1科目から始めて、必要になった科目を足す使い方ができます。"),
    ],
}


def add_faq_visible(html: str, pairs: list[tuple[str, str]]) -> tuple[str, list[tuple[str, str]]]:
    todo = [p for p in pairs if f"<summary>{p[0]}</summary>" not in html]
    if not todo:
        return html, []
    m = re.search(r'<section id="faq"[^>]*>.*?</section>', html, re.S)
    if not m:
        return html, []
    block = m.group(0)
    add = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in todo)
    new_block = block[:-len("</section>")] + add + "</section>"
    return html[:m.start()] + new_block + html[m.end():], todo


def _array_end(text: str, start: int) -> int:
    """start（'[' の位置）に対応する ']' の位置を返す。文字列内の括弧は数えない。"""
    depth = 0
    i = start
    in_str = False
    esc = False
    while i < len(text):
        ch = text[i]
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
                    return i
        i += 1
    raise ValueError("mainEntity の配列が閉じていない")


def add_faq_jsonld(html: str, todo: list[tuple[str, str]]) -> tuple[str, int]:
    if not todo:
        return html, 0
    faq_pos = html.find('"@type":"FAQPage"')
    if faq_pos < 0:
        return html, 0
    key = html.find('"mainEntity":[', faq_pos)
    if key < 0:
        return html, 0
    arr_start = html.find("[", key)
    arr_end = _array_end(html, arr_start)
    items = "".join(
        "," + json.dumps({"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": a}},
                         ensure_ascii=False, separators=(",", ":"))
        for q, a in todo
    )
    return html[:arr_end] + items + html[arr_end:], len(todo)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    pending = 0
    for url in PILLARS:
        path = page_path(url)
        html = path.read_text(encoding="utf-8")
        orig = html

        html, n_cite = add_data_cite(html, url)
        html, n_note = add_cite_note(html)
        n_data = 0
        if url == "/todai-juku/":
            html, n_data = add_todai_data(html)
        html, todo = add_faq_visible(html, FAQ[url])
        html, n_json = add_faq_jsonld(html, todo)
        if bool(todo) != bool(n_json):
            print(f"  ! FAQ の画面とJSON-LDが揃わない: {url}")
            pending += 1
            continue
        if html != orig:
            pending += 1
            if args.check:
                print(f"  未適用 {url}: data-cite {n_cite} / 時点注記 {n_note} / 50年データ {n_data} / FAQ {len(todo)}")
            else:
                path.write_text(html, encoding="utf-8")
                print(f"  適用 {url}: data-cite {n_cite} / 時点注記 {n_note} / 50年データ {n_data} / FAQ {len(todo)}")

    if args.check:
        print(f"s80 pillars: 未適用 {pending}ページ")
        return 1 if pending else 0
    print(f"s80 pillars: 適用 {pending}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
