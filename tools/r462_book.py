#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r462: 著書紹介ページ /book/ を新規作成する。

/materials/terms/ を雛形に head（title/description/canonical/OG/JSON-LD）を
差し替え、本文は発売告知文の正本（01-site-copy.md の A 完成日用）をベースに
予約受付中＋Amazonリンクを加えて組み立てる。Book の JSON-LD を @graph に追加。
あわせてトップページと /about/（講師紹介）へ内部リンクを各1本追加する。
書影は ~/workspace/book-promo-2026-12-24/cover.jpg を public/book/cover.jpg に配置。
再実行しても二重追加しない（冪等）。
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SRC = PUBLIC / "materials" / "terms" / "index.html"
DST_DIR = PUBLIC / "book"
DST = DST_DIR / "index.html"
COVER_SRC = Path.home() / "workspace/book-promo-2026-12-24/cover.jpg"
HOME = PUBLIC / "index.html"
ABOUT = PUBLIC / "about" / "index.html"

URL = "https://kurodaschool.jp/book/"
AMAZON = "https://www.amazon.co.jp/dp/4911064501"
DATE = "2026-12-24"
TITLE = "ChatGPT・Claudeに思考の主導権を奪われないために｜黒田清友の著書"
DESC = (
    "黒田清友（東京大学教育学部卒・黒田塾代表）の著書『ChatGPT・Claudeに思考の主導権を"
    "奪われないために ―自分で考える力を育てるメソッド』（ロギカ書房）の紹介。"
    "2027年1月16日発売・予約受付中。定価は本体2,200円＋税。"
)

MAIN = """<main id="main-content" class="wrap policy-page"><nav class="breadcrumb" aria-label="パンくず"><a href="/">黒田塾</a><span>/</span><span aria-current="page">著書紹介</span></nav><p class="eyebrow">KURODA SCHOOL / BOOK</p><h1>著書『ChatGPT・Claudeに思考の主導権を奪われないために』が完成しました</h1><p class="small muted">2026年12月24日公開</p><div class="summary-box"><p>黒田塾代表・黒田清友の著書『ChatGPT・Claudeに思考の主導権を奪われないために ―自分で考える力を育てるメソッド』（ロギカ書房）が、2026年12月25日に完成しました。発売は2027年1月16日で、Amazonで予約を受け付けています。</p></div><p><img src="/book/cover.jpg" alt="著書『ChatGPT・Claudeに思考の主導権を奪われないために ―自分で考える力を育てるメソッド』（ロギカ書房）の表紙" width="1080" height="1500" style="max-width:320px;width:100%;height:auto"></p><section class="policy-section"><h2>本書について</h2><p>生成AIが答えを一瞬で出す時代に、考えることまでAIに渡してしまわないためにはどうすればいいか。日々の指導の中で生徒たちと向き合ってきた「学ぶ側の思考の守り方」を、一冊にまとめました。</p><p>本書は、中学校・高校の教師と、教科学習を支える塾講師を主な読者として、生徒がAIの助けを借りながら、根拠を確かめ、自分で判断する力を育てるための指導方法を解説しています。中心となる手順は「並走六手」です。まず自分の考えや分からない箇所を短く外へ出す（出す）。AIや教師の助けを借りて整理し（整える）、別の見方と比較し（ぶつける）、資料や解答で確かめる（確かめる）。そのうえで自分が採用する考えを選び（選ぶ）、最後に支援を外して説明や解答を試す（戻す）。この六つの手順を、生徒の状態に合わせてどう増減させるかを、五教科の課題例とともに示します。</p></section><section class="policy-section"><h2>目次</h2><ol><li>第1章 提出物から学習を見る</li><li>第2章 AIの前に考えを残す</li><li>第3章 AIと並走する六つの手順</li><li>第4章 支援を増やし減らす</li><li>第5章 五教科の課題と指導</li><li>第6章 翌日に残る復習を設計する</li><li>第7章 宿題と評価を組み直す</li><li>第8章 教室と家庭へ導入する</li><li>第9章 判断を生徒へ移していく</li><li>第10章 30日間で一つの実践を作る</li></ol><p>巻末に、配布シート、目的別のAI指示文、よくある質問、研究ノート、参考文献を収めています。</p></section><section class="policy-section"><h2>書誌情報と予約</h2><div class="table-scroll"><table class="guide-table"><tbody><tr><th scope="row">書名</th><td>ChatGPT・Claudeに思考の主導権を奪われないために ―自分で考える力を育てるメソッド</td></tr><tr><th scope="row">著者</th><td>黒田清友（黒田塾主宰）</td></tr><tr><th scope="row">出版社</th><td>ロギカ書房</td></tr><tr><th scope="row">発売日</th><td>2027年1月16日（予約受付中）</td></tr><tr><th scope="row">定価</th><td>本体2,200円＋税</td></tr><tr><th scope="row">判型・頁数</th><td>A5判・176頁</td></tr><tr><th scope="row">ISBN</th><td>978-4-911064-50-4</td></tr></tbody></table></div><p><a class="button navy" href="__AMAZON__" target="_blank" rel="noopener">Amazonで予約する ↗</a></p><p>出版社（ロギカ書房）の書籍ページでも内容を確認できます：<a href="https://logicashobo.co.jp/book/chatgpt%e3%83%bbclaude%e3%81%ab%e6%80%9d%e8%80%83%e3%81%ae%e4%b8%bb%e5%b0%8e%e6%a8%a9%e3%82%92%e5%a5%aa%e3%82%8f%e3%82%8c%e3%81%aa%e3%81%84%e3%81%9f%e3%82%81%e3%81%ab-%e8%87%aa%e5%88%86%e3%81%a7/" target="_blank" rel="noopener">ロギカ書房の書籍紹介ページ</a></p></section><section class="policy-section"><h2>著者について</h2><p>黒田清友（くろだ きよとも）。東京大学文科二類に現役合格し、東京大学教育学部を2026年3月に卒業。黒田塾の代表として、中学受験から大学受験までの教科指導や学習管理を一人で担当しています。経歴と指導実績は<a href="/about/">講師紹介</a>にまとめています。</p><p>本書のテーマでもある「自分の頭で考える学び方」は、無料面談でもお話ししています。まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p></section></main>"""


def build_page() -> None:
    assert 12 <= len(TITLE) <= 42, len(TITLE)
    assert 60 <= len(DESC) <= 130, len(DESC)
    src = SRC.read_text(encoding="utf-8")
    head, rest = src.split("<body>", 1)
    _pre_main, post_main = rest.split("</main>", 1)
    body_open = "<body>" + rest.split("<main", 1)[0]

    old_title = "教材の購入条件とご注意｜黒田塾"
    old_desc = (
        "黒田塾の科目別PDF教材プランについて、支払い方法、納品の形と時期、キャンセルの扱い、"
        "改訂版の提供、友だち割の適用条件、購入後のサポート範囲を定めた購入条件のページです。"
    )
    head = head.replace(old_title, TITLE)
    head = head.replace(old_desc, DESC)
    head = head.replace("https://kurodaschool.jp/materials/terms/", URL)
    head = head.replace("/materials/terms/index.md", "/book/index.md")
    head = head.replace(
        '<meta property="og:image" content="https://kurodaschool.jp/og-card.png">',
        '<meta property="og:image" content="https://kurodaschool.jp/book/cover.jpg">',
    )
    head = head.replace(
        '<meta name="twitter:image" content="https://kurodaschool.jp/og-card.png">',
        '<meta name="twitter:image" content="https://kurodaschool.jp/book/cover.jpg">',
    )
    head = head.replace('content="教材の購入条件"', 'content="著書の表紙"')
    head = re.sub(
        r'<meta name="last-modified" content="[^"]+">',
        f'<meta name="last-modified" content="{DATE}">',
        head,
    )

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    assert m, "ld+json not found"
    graph = json.loads(m.group(1))
    nodes = graph["@graph"]
    for node in nodes:
        t = node.get("@type")
        if t == "WebPage":
            node["name"] = TITLE
            node["description"] = DESC
            node["dateModified"] = DATE
            node["datePublished"] = DATE
            node["about"] = {"@id": URL + "#book"}
        elif t == "BreadcrumbList":
            node["itemListElement"] = [
                {"@type": "ListItem", "position": 1, "name": "黒田塾",
                 "item": "https://kurodaschool.jp/"},
                {"@type": "ListItem", "position": 2, "name": "著書紹介", "item": URL},
            ]
    nodes.append(
        {
            "@type": "Book",
            "@id": URL + "#book",
            "name": "ChatGPT・Claudeに思考の主導権を奪われないために ―自分で考える力を育てるメソッド",
            "author": {"@id": "https://kurodaschool.jp/#teacher"},
            "publisher": {"@type": "Organization", "name": "ロギカ書房"},
            "datePublished": "2027-01-16",
            "isbn": "978-4-911064-50-4",
            "inLanguage": "ja",
            "numberOfPages": 176,
            "bookFormat": "https://schema.org/Paperback",
            "image": "https://kurodaschool.jp/book/cover.jpg",
            "url": URL,
            "offers": {
                "@type": "Offer",
                "url": AMAZON,
                "price": 2420,
                "priceCurrency": "JPY",
                "availability": "https://schema.org/PreOrder",
            },
        }
    )
    new_json = json.dumps(graph, ensure_ascii=False, separators=(",", ":"))
    head = head[: m.start(1)] + new_json + head[m.end(1):]

    DST_DIR.mkdir(parents=True, exist_ok=True)
    DST.write_text(head + body_open + MAIN.replace("__AMAZON__", AMAZON) + post_main,
                   encoding="utf-8")
    shutil.copyfile(COVER_SRC, DST_DIR / "cover.jpg")
    print("wrote", DST, "+ cover.jpg")


def home_link() -> None:
    s = HOME.read_text(encoding="utf-8")
    if 'id="r462-book"' in s:
        print("home link already present")
        return
    anchor = "<!-- s98:free-materials -->"
    assert anchor in s, "home anchor not found"
    section = (
        '<section id="r462-book"><h2>著書が完成しました</h2>'
        "<p>代表・黒田清友の著書『ChatGPT・Claudeに思考の主導権を奪われないために "
        "―自分で考える力を育てるメソッド』（ロギカ書房）が完成しました。"
        "2027年1月16日発売、Amazonで予約を受け付けています。</p>"
        '<p><a href="/book/">著書の紹介を見る</a></p></section>'
    )
    HOME.write_text(s.replace(anchor, section + anchor, 1), encoding="utf-8")
    print("home link added")


def about_link() -> None:
    s = ABOUT.read_text(encoding="utf-8")
    if 'href="/book/"' in s:
        print("about link already present")
        return
    anchor = ('放送日は変更になる場合があります）</td>'
              '<td><a href="/press/">掲載・出演の一覧</a></td></tr>')
    assert anchor in s, "about anchor not found"
    row = ('<tr><td>2027年1月16日</td>'
           "<td>著書『ChatGPT・Claudeに思考の主導権を奪われないために』（ロギカ書房）発売</td>"
           '<td><a href="/book/">著書紹介</a></td></tr>')
    ABOUT.write_text(s.replace(anchor, anchor + row, 1), encoding="utf-8")
    print("about link added")


if __name__ == "__main__":
    build_page()
    home_link()
    about_link()
