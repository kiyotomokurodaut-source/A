#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r229: 無料教材ロードマップ /materials/roadmap/ を新規作成する。

/materials/terms/ を雛形に、head（title/description/canonical/OG/JSON-LD）を
差し替え、本文を原稿（~/workspace/legit-outreach/free-materials-roadmap-2026-12-12.md）
の内容で組み立てる。あわせて /materials/ ハブへ内部リンクを1本追加する。
再実行しても二重追加しない（冪等）。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SRC = PUBLIC / "materials" / "terms" / "index.html"
DST_DIR = PUBLIC / "materials" / "roadmap"
DST = DST_DIR / "index.html"
HUB = PUBLIC / "materials" / "index.html"

URL = "https://kurodaschool.jp/materials/roadmap/"
TITLE = "黒田塾の無料教材ロードマップ｜300超の無料教材を「何から・どの順で」使うか"
DESC = (
    "黒田塾が無料公開する300超の教材を、目的別に「何から・どの順で」使うかを示す"
    "ロードマップ。学び直し、共通テスト対策、科目別・単元集中の3ルートと、"
    "基礎から模試までの進め方を整理しました。"
)
DATE = "2026-12-12"
DRIVE = "https://drive.google.com/drive/folders/1bJLOHOos6xXp3Iaxh91aQ3URjTq0ez-H"

FAQ = [
    (
        "無料教材はすべて無料ですか？",
        "はい。このページで案内している教材は、すべて無料でダウンロードできます。"
        "有料の教材プラン（科目別のPDF一式）とは別に公開している無料分です。",
    ),
    (
        "何から始めればいいか分かりません。",
        "まず学び直し診断や基礎の教材で現在地を確認し、基礎、演習、模試の順に進めるのが基本です。"
        "学年や志望校によって順番は変わるので、迷う場合はロードマップのルートA〜Cから"
        "今の状況に近いものを選んでください。",
    ),
    (
        "教材の使い方を個別に相談できますか？",
        "公式LINEで無料相談（45分・オンライン）をしています。学年・志望校・今の状況を"
        "送っていただければ、どの教材からどう進めるかを一緒に整理します。"
        "相談だけでも歓迎です。無理な勧誘はしません。",
    ),
]

R27 = (
    '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
    '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
    '<h2 class="r27-heading" id="r27-cta-title">無料相談（45分）で、次の7日を決める</h2>'
    '<p class="r27-lead">志望校と現在の答案から、次に優先することを決めます。相談だけでも歓迎します。</p>'
    '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
    '<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>'
    '<li>学年・志望校・模試の結果を送るだけで、学習の優先順位を整理</li></ul>'
    '<div class="r27-actions"><a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?'
    "%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%82%92%E5%B8%8C%E6%9C%9B%E3%81%97%E3%81%BE%E3%81%99%E3%80%82"
    "%E5%AD%A6%E5%B9%B4%E3%81%A8%E5%BF%97%E6%9C%9B%E6%A0%A1%E3%82%92%E9%80%81%E3%82%8B%E3%81%AE%E3%81%A7%E3%80%81"
    "%E5%AD%A6%E7%BF%92%E6%96%B9%E9%87%9D%E3%82%92%E6%95%B4%E7%90%86%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82"
    '%EF%BC%BB%E3%82%B5%E3%82%A4%E3%83%88%3A/materials/roadmap/%EF%BC%BD" target="_blank" rel="noopener" '
    'data-line-cta="mid-materials" data-cta-variant="a">LINEで無料相談する（登録1分）</a>'
    '<a class="r27-alt" href="/contact/?topic=materials&amp;source=r27#consultation-form" rel="nofollow">'
    "相談文を作ってLINEで送る（通話なし）</a></div>"
    '<p class="r27-fact">無料・45分／オンライン（通話が苦手ならテキストのみでも可）／'
    "継続受講は月額24,000円〜（税込・月4セット）</p></section><!-- r27:cro-mid:end -->"
)

MAIN = """<main id="main-content" class="wrap policy-page"><nav class="breadcrumb" aria-label="パンくず"><a href="/">黒田塾</a><span>/</span><a href="/materials/">教材プラン</a><span>/</span><span aria-current="page">無料教材ロードマップ</span></nav><p class="eyebrow">KURODA SCHOOL / FREE MATERIALS</p><h1>無料教材ロードマップ</h1><p class="small muted">2026年12月12日公開</p><div class="summary-box"><p>黒田塾の無料教材は300を超えました。進め方の基本は「現在地の確認 → 基礎 → 演習 → 模試」の順です。このページでは、学び直し・共通テスト対策・単元集中の目的別に、どの教材からどう進めるかをロードマップとして整理しています。</p></div><section class="policy-section"><h2>はじめに</h2><p>黒田塾では、中学の学び直しから共通テスト・二次試験対策まで、300を超える教材を無料で公開しています。数が多いぶん「どれから始めればいいか分からない」という声をいただくため、目的別の進め方をロードマップにまとめました。</p><p>教材はすべて、こちらのフォルダからダウンロードできます。</p><p><a class="button navy" href="__DRIVE__" target="_blank" rel="noopener">無料教材のフォルダを開く ↗</a></p></section><section class="policy-section"><h2>使い方の原則（全ルート共通）</h2><ol><li><strong>現在地を知る</strong>：いきなり難しい教材に手を付けず、まず「学び直し診断」や基礎教材で抜けている範囲を確認する</li><li><strong>基礎→演習の順で進める</strong>：解説を読む教材のあとに、同じ単元の演習（100題シリーズなど）で手を動かす</li><li><strong>仕上げは模試形式で</strong>：共通テスト対策は「徹底予想模試2027」シリーズで本番形式に慣れてから本番へ</li></ol></section><section class="policy-section"><h2>ルートA：学び直し（中学校の内容に不安がある人・社会人の学び直し）</h2><ol><li>小学国語 学び直し大全／中学国語 学び直し大全（読む力の土台）</li><li>中学英語 学び直し全範囲（高校英語への橋渡しに「中学英語総点検」）</li><li>数学の学び直し 中学数学から数学Ⅲ・Cまで</li><li>中学理科 学び直し徹底講義／中学社会 学び直し大全</li><li>仕上げに「英語学び直し診断（ER02 あなたはどこから戻る）」で現在地を再確認</li></ol></section><section class="policy-section"><h2>ルートB：共通テスト対策（高2・高3・浪人生）</h2><p>進め方は全科目共通です。<strong>基礎の速復習 →「理解する共通テスト」シリーズ →「徹底予想模試2027」→ 直前は「直前高速マスター」</strong>。</p><ul><li>英語：共通テスト 初めの基礎速復習（単語・文法・解釈・長文）→ 長文演習</li><li>数学：「なぜと流れが覚えられる共通テスト数学」シリーズ → ゼロから共通テスト数学 完全自学教材 2027</li><li>国語：「理解する共通テスト 古文」「理解する共通テスト 漢文」、現代文は要素分解の演習から</li><li>社会：「理解する共通テスト 日本史／世界史／地理／政経／倫理」→ 各科目の予想模試</li><li>理科：科目別の「完全攻略」シリーズで単元を埋めてから予想模試へ</li><li>情報Ⅰ：コンピュータの仕組み・論理演算などの「完全攻略」シリーズ → 計算演習100題・300問シリーズ</li></ul></section><section class="policy-section"><h2>ルートC：科目別・単元集中（苦手単元だけを潰したい人）</h2><p>理科と情報Ⅰは単元ごとの「完全攻略」シリーズが揃っています。苦手な単元だけを選んで進められます。</p><ul><li>物理：ゼロから始める物理のための数学 → 力の図示100題・運動方程式100題</li><li>化学：ゼロから始める化学の計算 → 結晶格子の計算100題・気体の状態方程式完全攻略</li><li>生物：細胞と細胞小器官 → 酵素反応とグラフ完全攻略 → 光合成・呼吸</li><li>地学：地球内部構造・プレートテクトニクス → 地震波と震源計算100題</li><li>情報Ⅰ：2進数・10進数・16進数計算300問 → 論理演算・真理値表100題 → ネットワーク完全攻略</li></ul></section><section class="policy-section"><h2>迷ったら</h2><p>「自分の場合はどれから始めるべきか」は、学年・志望校・今の成績によって変わります。公式LINEで無料相談（45分・オンライン）をしていますので、ロードマップの使い方ごと相談してください。相談だけでも歓迎です。無理な勧誘はしません。</p><p>公式LINE：<a href="https://lin.ee/ZMVkeM9" target="_blank" rel="noopener">友だち追加はこちら</a>（アカウント @670gzfpd）</p></section><section class="policy-section" id="faq"><h2>よくある質問</h2>__FAQ__</section>
__R27__
</main>"""


def build_page() -> None:
    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 130, len(DESC)
    src = SRC.read_text(encoding="utf-8")
    head, rest = src.split("<body>", 1)
    _pre_main, post_main = rest.split("</main>", 1)
    body_open = "<body>" + rest.split("<main", 1)[0]

    # --- head の文字列差し替え（head 内の /materials/terms/ は全て roadmap が正） ---
    old_title = "教材の購入条件とご注意｜黒田塾"
    old_desc = (
        "黒田塾の科目別PDF教材プランについて、支払い方法、納品の形と時期、キャンセルの扱い、"
        "改訂版の提供、友だち割の適用条件、購入後のサポート範囲を定めた購入条件のページです。"
    )
    head = head.replace(old_title, TITLE)
    head = head.replace(old_desc, DESC)
    head = head.replace("https://kurodaschool.jp/materials/terms/", URL)
    head = head.replace("/materials/terms/index.md", "/materials/roadmap/index.md")
    head = head.replace('content="教材の購入条件"', 'content="無料教材ロードマップ"')
    head = head.replace(
        '<meta name="last-modified" content="2026-11-27">',
        f'<meta name="last-modified" content="{DATE}">',
    )

    # --- JSON-LD の構造編集 ---
    m = re.search(
        r'<script type="application/ld\+json">(.*?)</script>', head, re.S
    )
    assert m, "ld+json not found"
    graph = json.loads(m.group(1))
    nodes = graph["@graph"]
    for node in nodes:
        t = node.get("@type")
        if t == "WebPage":
            node["name"] = TITLE
            node["description"] = DESC
            node["dateModified"] = DATE
        elif t == "BreadcrumbList":
            for item in node["itemListElement"]:
                if item.get("position") == 3:
                    item["name"] = "無料教材ロードマップ"
    nodes.append(
        {
            "@type": "FAQPage",
            "@id": URL + "#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in FAQ
            ],
        }
    )
    new_json = json.dumps(graph, ensure_ascii=False, separators=(",", ":"))
    head = head[: m.start(1)] + new_json + head[m.end(1) :]

    faq_html = "".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ
    )
    main = MAIN.replace("__DRIVE__", DRIVE).replace("__FAQ__", faq_html).replace(
        "__R27__", R27
    )
    DST_DIR.mkdir(parents=True, exist_ok=True)
    DST.write_text(head + body_open + main + "</main>" + post_main, encoding="utf-8")
    print("wrote", DST)


def hub_link() -> None:
    hub = HUB.read_text(encoding="utf-8")
    if "/materials/roadmap/" in hub:
        print("hub link already present")
        return
    anchor = '</section><section class="section wrap narrow" id="faq">'
    assert anchor in hub, "hub anchor not found"
    section = (
        '</section><section class="r226-section" id="r229-roadmap-link">'
        "<h2>無料教材ロードマップ：300超の無料教材を「何から・どの順で」使うか</h2>"
        "<p>無料で公開している教材は300を超えました。学び直し・共通テスト対策・単元集中の"
        "目的別に、進める順番を1ページに整理しています。"
        '<a href="/materials/roadmap/">無料教材ロードマップを見る</a></p></section>'
        '<section class="section wrap narrow" id="faq">'
    )
    HUB.write_text(hub.replace(anchor, section, 1), encoding="utf-8")
    print("hub link added")


if __name__ == "__main__":
    build_page()
    hub_link()
