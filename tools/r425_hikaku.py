#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r425: /hikaku/（「塾 比較」受けページ、GSC実測12.8位・2026-12-19）の強化。

* 比較の物差し（総額・担当の固定・共有の形・条件の文書化）で黒田塾の具体値を示す表を追加
* FAQを2問追加（表示とFAQPage JSON-LDを一致させる）
* /for-parents/ の12項目チェックリスト（#r421-checklist）への相互リンクを追加
  （従来 /hikaku/ から /for-parents/ へのリンクは0件だった）

    python3 tools/r425_hikaku.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "public" / "hikaku" / "index.html"

NEW_FAQ = [
    ("塾を比べるとき、月額の安さだけで決めてよいですか？",
     "月額は、回数・時間・含まれる内容の条件がそろっていないと比較できません。比べるときは、"
     "12か月に直した総額（季節講習と教材費を含む）、担当が固定かどうか、進み具合の共有が文章で残るかどうか、"
     "の3点をそろえて確認してください。表示が「月額○円〜」の場合は、最小条件の額になっていないかも見ます。"),
    ("比較サイトのランキングは、そのまま信じてよいですか？",
     "ランキングや「おすすめ」は、掲載の基準に広告や提携が含まれる場合があり、ご家庭の条件"
     "（志望校の形式・必要な科目・総額）に合うかは別問題です。候補を絞る材料にはなりますが、最終的には"
     "各塾の公式の料金ページと、契約前に確認する項目を直接確かめてください。保護者が確認する項目は"
     "「保護者向けの案内」の12項目チェックリストにまとめています。"),
]

SECTION = (
    '<section id="r425-compare"><h2>比べる物差しをそろえる｜総額・担当の固定・共有の形</h2>'
    "<p>塾の比較でずれるのは、月額の数字だけを並べて、回数・時間・担当・共有の条件がそろっていないときです。"
    "下の表は、比べる物差しごとに黒田塾の具体値を明記したものです。他の塾と比べるときは、同じ項目で"
    "答えをもらってから並べてください。</p>"
    '<div class="table-scroll"><table class="guide-table">'
    "<caption>比較の物差しと黒田塾の具体値</caption>"
    '<thead><tr><th scope="col">物差し</th><th scope="col">黒田塾の具体値</th>'
    '<th scope="col">他の塾で確認する点</th></tr></thead><tbody>'
    "<tr><td>月額と総額</td><td>面談のみ20,000円／授業のみ40,000円／面談＋授業 週1回55,000円・週2回90,000円・週3回120,000円"
    "（いずれも税込・月4セット、入塾金なし）。12か月続けた場合の総額と年間一括の額も料金ページに明記</td>"
    "<td>「月額○円〜」の内訳、季節講習と教材費を含む12か月の総額</td></tr>"
    "<tr><td>担当の固定</td><td>代表の黒田清友が、学習計画から答案添削まで全回を一人で担当。担当交代がない</td>"
    "<td>担当が変わる条件と頻度、代講の有無</td></tr>"
    "<tr><td>進み具合の共有</td><td>毎週の面談で決めた課題と添削結果を文章で残して共有し、月1回は推移と次の優先順位をまとめる</td>"
    "<td>共有の頻度と形（口頭のみか、後から読み返せる文章で残るか）</td></tr>"
    "<tr><td>条件の文書化</td><td>振替・退会・休会・返金の詳細条件は、契約前に文書でお渡しする</td>"
    "<td>振替の上限、退会の締切、返金の扱いが文書で示されるか</td></tr>"
    "</tbody></table></div>"
    '<p>保護者の立場で確認する項目は、<a href="/for-parents/#r421-checklist">保護者向けの案内の'
    "「契約前に確認する12項目」</a>に、黒田塾の答えとあわせてまとめています。"
    "形態の違いから入りたい場合は、このページの上の比較表とあわせて読んでください。</p></section>"
)


def main() -> None:
    html = PAGE.read_text(encoding="utf-8")
    if "r425-compare" in html:
        print("already applied")
        return
    # 1) 新セクションを FAQ セクションの直前へ
    anchor = '<section id="faq">'
    assert anchor in html
    html = html.replace(anchor, SECTION + anchor, 1)
    # 2) 表示FAQへ2問追加（faqセクションの末尾）
    faq_start = html.index(anchor)
    faq_end = html.index("</section>", faq_start)
    details = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in NEW_FAQ)
    html = html[:faq_end] + details + html[faq_end:]
    # 3) FAQPage JSON-LD へ同内容を追加
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    graph = json.loads(m.group(1))["@graph"]
    for node in graph:
        if node.get("@type") == "FAQPage":
            existing = {q["name"] for q in node["mainEntity"]}
            for q, a in NEW_FAQ:
                if q not in existing:
                    node["mainEntity"].append(
                        {"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}})
    new_ld = json.dumps({"@context": "https://schema.org", "@graph": graph},
                        ensure_ascii=False, separators=(",", ":"))
    html = html[:m.start(1)] + new_ld + html[m.end(1):]
    PAGE.write_text(html, encoding="utf-8")
    print("hikaku strengthened: section + FAQ x2 + for-parents link")


if __name__ == "__main__":
    main()
