#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r169: 「塾 オンライン」系ヘッドクエリ対策として /online-tutoring/ を強化する（未公開キュー）。

- 冒頭に「オンライン塾とは」の定義節（Answer Island）を新設し、目次へ追加。
- FAQを3問追加し、head内のFAQPage JSON-LDへ手動同期（faq_schema_r28.py は /faq/ 専用のため）。
- section-3 の「無料相談はオンラインで30分程度」を正本の45分へ修正（r134統一の残存）。
- byline の更新日を 2026-12-08 へ。
冪等：既に適用済みなら何もしない。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "public/online-tutoring/index.html"
DATE = "2026-12-08"

NEW_FAQS = [
    (
        "オンライン塾だけで、大学受験の対策はできますか？",
        "できます。ただし、授業を受けるだけでは足りず、週の学習計画と答案の添削が回っていることが条件です。黒田塾では、90分の個別授業と週1回の面談を組み合わせ、共通テスト・二次試験の演習答案は撮影して共有し、添削して返します。教室の自習室や対面の行事はオンラインにはないため、自宅で学習時間を確保できるかどうかが向き不向きを分けます。",
    ),
    (
        "オンライン塾の料金は、どのくらいかかりますか？",
        "形態によって幅が大きく、1対1の個別指導は集団授業より高くなる傾向があります。黒田塾は月額5プランで、面談のみ月額24,000円、授業のみ（週1回）月額30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円（いずれも税込・月4セット）です。入塾金はありません。比較するときは、月額のほかに教材費・季節講習費・サービス手数料の有無までそろえて確認してください。料金の正本は料金ページです。",
    ),
    (
        "まずは相談だけでも大丈夫ですか？",
        "大丈夫です。相談だけでも歓迎で、無理な勧誘はしません。無料相談（45分）では、学年・志望校・現在の学習状況をうかがい、次の7日で何をするかを一緒に決めます。公式LINEへの返信は原則24時間以内です。受講するかどうかは、相談の内容を持ち帰ってから決めていただいて構いません。",
    ),
]

SECTION = """<section id="online-juku-toha"><h2>オンライン塾とは｜教室に通わず、授業・計画・添削までをオンラインで受ける塾</h2><p class="s58-island">オンライン塾は、ビデオ通話の授業に加え、学習計画の点検と答案の添削までをオンラインで完結させる塾です。</p><p>「塾 オンライン」で探す方の多くは、近くに志望校対策ができる塾がない、通塾の時間を演習に回したい、部活や学校行事で決まった曜日・時間に通えない、といった事情を抱えています。オンライン塾は教室を持たない分、全国どこからでも受講でき、授業の曜日・時間を生活リズムに合わせて組めます。一方で、教室の自習室や対面の緊張感はないため、家で机に向かう時間を自分で確保できるかどうかが、成果を分ける条件になります。</p><p>形態は大きく3つに分かれます。映像授業を見て自分で進める配信型、登録した指導者から選ぶマッチング型、そして担当が固定され、授業の外側の計画と添削まで同じ人物が持つ個別指導型です。比べるときは、料金の金額より先に、①担当が変わらないか、②週の計画を誰が点検するか、③記述や小論文の添削が含まれるか、の3点をそろえて確認してください。詳しい比べ方は<a href="/study-guides/choosing-a-juku/">塾の選び方のガイド</a>、オンライン形式の弱点は<a href="/study-guides/online-juku-demerit/">オンライン塾のデメリット</a>、費用の内訳は<a href="/study-guides/online-tutoring-fees/">オンライン個別指導の費用</a>にまとめています。</p><p>黒田塾は個別指導型のオンライン専業で、東大教育学部卒の代表・黒田清友が全員の授業・面談・添削を一人で担当します。累計の指導人数は50人以上で、合格実績は東大・慶應・医学部・難関中学などです。継続受講は月額24,000円から（税込・月4セット）で入塾金はなく、料金の正本は<a href="/pricing/">料金ページ</a>です。教室・校舎はないため、対面の授業や自習室の利用はできません。その代わり、答案は撮影して共有し、指摘は文章で残すため、授業の外で何を直すかが記録として残ります。</p></section>"""

TOC_ITEM = '<li><a href="#online-juku-toha">オンライン塾とは（授業・計画・添削までをオンラインで受ける塾）</a></li>'


def main() -> int:
    raw = PAGE.read_text(encoding="utf-8")
    changed = []

    # 1. 定義節の新設（目次の直後、section-1 の前）
    if 'id="online-juku-toha"' not in raw:
        anchor = '<section id="section-1">'
        assert anchor in raw, "section-1 anchor not found"
        raw = raw.replace(anchor, SECTION + anchor, 1)
        toc_anchor = '<li><a href="#section-1">'
        assert toc_anchor in raw, "toc anchor not found"
        raw = raw.replace(toc_anchor, TOC_ITEM + toc_anchor, 1)
        changed.append("definition section + toc")

    # 2. 無料相談の時間表記を正本45分へ
    old = "無料相談はオンラインで30分程度です"
    if old in raw:
        raw = raw.replace(old, "無料相談はオンラインで45分です")
        changed.append("consultation 30min -> 45min")

    # 3. 更新日
    old_date = '<time datetime="2026-12-01">2026年12月1日</time>'
    if old_date in raw:
        raw = raw.replace(old_date, f'<time datetime="{DATE}">2026年12月8日</time>')
        changed.append("byline date")

    # 4. FAQ 追加（画面）と JSON-LD 同期
    if NEW_FAQS[0][0] not in raw:
        details = "".join(
            f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
            for q, a in NEW_FAQS
        )
        faq_close = "</details></section>"
        idx = raw.rfind(faq_close)
        assert idx != -1, "faq section close not found"
        raw = raw[: idx + len("</details>")] + details + raw[idx + len("</details>") :]
        changed.append("visible faq +3")

    # JSON-LD: このページの FAQPage スクリプトを探して mainEntity を画面と同期
    m = re.search(
        r'<script type="application/ld\+json">(\{"@context":"https://schema\.org","@type":"FAQPage".*?\})</script>',
        raw,
        flags=re.S,
    )
    assert m, "FAQPage JSON-LD not found"
    data = json.loads(m.group(1))
    names = [e["name"] for e in data["mainEntity"]]
    added = False
    for q, a in NEW_FAQS:
        if q not in names:
            data["mainEntity"].append(
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
            )
            added = True
    if added:
        new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        raw = raw[: m.start(1)] + new_json + raw[m.end(1) :]
        changed.append("json-ld faq sync")

    if changed:
        PAGE.write_text(raw, encoding="utf-8")
        print("applied:", ", ".join(changed))
    else:
        print("nothing to do")
    return 0


if __name__ == "__main__":
    sys.exit(main())
