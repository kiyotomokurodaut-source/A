#!/usr/bin/env python3
# r514: 地域オンライン系ページ（/area/ の薄い6ページ）の加筆強化
# - 実質節を1節追加（通塾時間ゼロの使い方・週の組み立て方・高校/中学受験の制度留保）
# - FAQを3問追加し、FAQPage JSON-LDと可視部を同期
# 冪等: sec-r514 が既にあればそのページはスキップする。
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

PAGES = [
    {
        "slug": "niigata",
        "region": "新潟",
        "pref": "新潟県",
        "hook": "県が南北に長く、冬は雪で移動の予定が読みにくい時期もあります。",
    },
    {
        "slug": "okayama",
        "region": "岡山",
        "pref": "岡山県",
        "hook": "岡山市と倉敷市に進学先が分かれ、居住地によっては通学だけでも時間がかかります。",
    },
    {
        "slug": "shizuoka",
        "region": "静岡",
        "pref": "静岡県",
        "hook": "県が東西に長く、東部・中部・西部で通学の距離感が大きく変わります。",
    },
    {
        "slug": "utsunomiya",
        "region": "宇都宮",
        "pref": "栃木県",
        "hook": "首都圏の学校や塾へ通う選択肢もありますが、往復の移動は平日の夜の負担になります。",
    },
    {
        "slug": "kitakyushu",
        "region": "北九州",
        "pref": "福岡県",
        "hook": "市域が広く、区によって通学にかかる時間が大きく変わります。",
    },
    {
        "slug": "kanazawa",
        "region": "金沢",
        "pref": "石川県",
        "hook": "冬は天候で移動が不安定になりやすく、通塾の予定が崩れやすい時期があります。",
    },
]

SECTION_TMPL = """<section id="sec-r514"><h2>{region}からオンライン受講を続けるための、週の組み立て方</h2><p>オンライン受講でいちばん大きいのは、移動時間そのものがなくなることです。{hook}空いた時間は、そのまま演習と復習に回せます。黒田塾では、授業の前後に何をするかまで含めて週単位の計画を組み、面談で進み具合を確認します。平日は学校と部活の後の短い枠で復習を回し、週末にまとまった演習を置く、といった配分を一人ひとりの生活リズムに合わせて決めます。</p><ul><li>授業と面談の固定枠を先に置き、学校行事の繁忙期は面談で配分を組み替える</li><li>移動ゼロで生まれた時間は、新しい教材ではなく解き直しと復習に充てる</li><li>答案は撮影して共有し、添削で返ってきた指摘を次の週の計画に反映する</li></ul><p>この進め方は大学受験だけでなく、高校受験・中学受験でも同じです。ただし、公立高校入試の選抜方法や調査書（内申書）の扱い、公立中高一貫校の適性検査の内容は都道府県によって異なります。{pref}の志望校についても、募集要項と自治体の案内で最新の制度を確認したうえで、科目の配分と時期の計画を組みます。</p></section>"""

FAQ_TMPL = [
    (
        "{region}から、高校受験や中学受験でも利用できますか？",
        "利用できます。黒田塾は中学受験・高校受験・大学受験に対応し、{region}からもオンラインで、週の計画・授業・答案添削を同じ進め方で受講できます。公立高校入試の選抜方法や調査書の扱いは都道府県により異なるため、志望校の募集要項と自治体の案内で確認したうえで計画を組みます。なお、小中高生の無料面談は保護者の方の同席をお願いしています。",
    ),
    (
        "オンライン授業を受けるには何が必要ですか？",
        "ビデオ通話ができる端末（パソコン・タブレット・スマートフォンのいずれか）と通信環境、答案を撮影して共有できる環境があれば受講できます。使う教材は手元のものから始め、必要な場合は面談で相談しながら決めます。",
    ),
    (
        "部活や学校行事と両立できますか？",
        "できます。授業と面談は予約制で、学校・部活の予定を前提に週の計画を組みます。大会や定期テストなどで忙しい時期は、面談で演習量の配分を組み替えます。",
    ),
]


def q_obj(q, a):
    return {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}


def process(page):
    path = os.path.join(ROOT, "area", page["slug"], "index.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()
    if 'id="sec-r514"' in html:
        print(f"SKIP {page['slug']} (already enriched)")
        return False
    region, pref, hook = page["region"], page["pref"], page["hook"]

    # 1) TOC entry
    toc_old = '<li><a href="#faq">よくある質問</a></li>'
    assert html.count(toc_old) == 1, f"toc anchor {page['slug']}"
    toc_new = (
        f'<li><a href="#sec-r514">{region}からオンライン受講を続けるための、週の組み立て方</a></li>'
        + toc_old
    )
    html = html.replace(toc_old, toc_new, 1)

    # 2) New section before FAQ section
    faq_sec = '<section id="faq">'
    assert html.count(faq_sec) == 1, f"faq section {page['slug']}"
    section = SECTION_TMPL.format(region=region, pref=pref, hook=hook)
    html = html.replace(faq_sec, section + faq_sec, 1)

    faqs = [(q.format(region=region), a.format(region=region)) for q, a in FAQ_TMPL]

    # 3) Visible FAQ items
    vis_anchor = '</details></section><div class="cta-box">'
    assert html.count(vis_anchor) == 1, f"visible faq anchor {page['slug']}"
    vis_new = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs
    )
    html = html.replace(
        vis_anchor, "</details>" + vis_new + '</section><div class="cta-box">', 1
    )

    # 4) FAQPage JSON-LD: append questions to mainEntity of the FAQPage object
    fp = html.find('"@type":"FAQPage"')
    assert fp != -1, f"faqpage ld {page['slug']}"
    end_anchor = ']},{"@type":"WebSite"'
    ei = html.find(end_anchor, fp)
    assert ei != -1, f"faqpage ld end {page['slug']}"
    addition = "," + ",".join(
        json.dumps(q_obj(q, a), ensure_ascii=False, separators=(",", ":")) for q, a in faqs
    )
    html = html[:ei] + addition + html[ei:]

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"OK {page['slug']}: +1 section, +{len(faqs)} FAQ")
    return True


def main():
    changed = 0
    for page in PAGES:
        if process(page):
            changed += 1
    print(f"changed pages: {changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
