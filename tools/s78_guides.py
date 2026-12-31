#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第78弾（2026-12-17）: 共通テスト以外の検索流入軸の記事14本と、クラスタの内部リンク。

    python3 tools/s78_guides.py            # 生成＋配線（既存ページへのリンク追記）
    python3 tools/s78_guides.py --check    # 書かずに題名幅・説明文・Island・H2の？（監査#26）を点検
    python3 tools/s78_guides.py --finalize # 他ツール実行後に更新日を 2026-12-17 へ戻す

作る記事:
  中学受験国語の読解 / 中学受験算数の図形 / 中学の定期テスト / 高校受験英語 /
  高校受験数学 / 不登校からの高校受験 / 英検2級 / 英検準1級 / 東大国語 /
  早慶英語 / MARCH英語 / 偏差値50からの逆転 / オンライン家庭教師の選び方 / 高2の冬休み

守る決まり:
* 数値は公表資料の範囲だけを使い、判断は「黒田塾の整理」と明記する。
* 各H2の直後に Answer Island（<p class="s58-island">・40〜60字）を置く。
* 無料相談は45分。料金・受講形態の正本は /pricing/（#formats）。
* 生成後は guides_itemlist_r31.py → build.py の順に通す。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

from s78_articles_a import ARTICLES_A  # noqa: E402
from s78_articles_b import ARTICLES_B  # noqa: E402
from s78_articles_c import ARTICLES_C  # noqa: E402
from s78_articles_d import ARTICLES_D  # noqa: E402
from s78_articles_e import ARTICLES_E  # noqa: E402

SITE = "https://kurodaschool.jp"
TODAY = "2026-12-17"
TEMPLATE = PUBLIC / "study-guides/kyotsu-6weeks-student/index.html"
DONOR = PUBLIC / "study-guides/kyotsu-kokugo/index.html"
DONOR_SLUG = "kyotsu-kokugo"
DONOR_TITLE = "共通テスト国語の時間配分【大問別の目安表】90分の解く順"
DONOR_SHORT = "共通テスト国語の時間配分"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"
GUIDE_INDEX = "/study-guides/"
START = "<!-- s78:guides-list:start -->"
END = "<!-- s78:guides-list:end -->"
HUB_START = "<!-- s78:hub:start -->"
HUB_END = "<!-- s78:hub:end -->"
XSTART = "<!-- s78:xlink:start -->"
XEND = "<!-- s78:xlink:end -->"

ARTICLES = ARTICLES_A + ARTICLES_B + ARTICLES_C + ARTICLES_D + ARTICLES_E
BY_SLUG = {a["slug"]: a for a in ARTICLES}

# 記事末尾の相談導線（見出しと本文）。無料相談は45分で統一する。
CTA = {
    "chugaku-kokugo-dokkai": (
        "国語の答案を、根拠から直す",
        "黒田塾では45分の無料相談（オンライン）で、お子さんの答案を見ながら、"
        "線の引き方と選択肢の切り方を確認します。通話が苦手な場合はテキストのみでも構いません。"
        "料金と受講形態は料金・プランにまとめています。",
    ),
    "chugaku-sansu-zukei": (
        "図形の型を、1問ずつ確かめる",
        "黒田塾では45分の無料相談（オンライン）で、解けなかった図形の問題を持ち寄っていただき、"
        "相似・面積比・体積比のどの型で解くかを一緒に確かめます。無理な勧誘はいたしません。",
    ),
    "chugaku-teiki-test": (
        "2週間の計画を、一緒に作る",
        "黒田塾では45分の無料相談（オンライン）で、お子さんのテスト範囲と苦手科目を伺い、"
        "テスト2週間の計画を一緒に作ります。部活や習い事の予定も含めて組みます。",
    ),
    "koukou-juken-eigo": (
        "英語の伸びる順番を、得点から決める",
        "黒田塾では45分の無料相談（オンライン）で、いまの得点と志望校の配点から、"
        "単語・文法・長文・英作文のどこから手をつけるかを決めます。テキストのみの相談も可能です。",
    ),
    "koukou-juken-sugaku": (
        "大問ごとの得点を、一緒に確かめる",
        "黒田塾では45分の無料相談（オンライン）で、過去問の答案を見ながら、"
        "どの大問で点を取るか、時間をどう配分するかを決めます。無理な勧誘はいたしません。",
    ),
    "futoko-koukou-juken": (
        "出願先と勉強の順番を、制度から整理する",
        "黒田塾では45分の無料相談（オンライン）で、評定・出席日数・出願資格の確認状況を伺い、"
        "9月から間に合わせる勉強の順番を整理します。相談はテキストのみでも構いません。",
    ),
    "eiken-2kyu": (
        "英検の対策を、技能ごとに組み直す",
        "黒田塾では45分の無料相談（オンライン）で、いまの英検の得点と受験日から、"
        "単語・長文・ライティング・面接の順番を決めます。英検と大学受験の両立も相談できます。",
    ),
    "eiken-jun1kyu": (
        "語彙の壁を、越える順番を作る",
        "黒田塾では45分の無料相談（オンライン）で、2級の定着度と受験日を伺い、"
        "準1級の語彙・長文・ライティングの順番を決めます。社会人の方は平日夜の相談も可能です。",
    ),
    "todai-kokugo": (
        "東大国語の答案を、要素で見直す",
        "黒田塾では45分の無料相談（オンライン）で、書いた答案を見ながら、"
        "要素の抜けと時間配分を確認します。現代文・古文・漢文の順番も一緒に決めます。",
    ),
    "soukei-eigo": (
        "志望学部の配点から、英語の順番を決める",
        "黒田塾では45分の無料相談（オンライン）で、志望学部の配点と現在の得点を伺い、"
        "長文・語彙・和訳・英作文の優先順位を決めます。無理な勧誘はいたしません。",
    ),
    "march-eigo": (
        "長文が安定する読み方を、一緒に確かめる",
        "黒田塾では45分の無料相談（オンライン）で、過去問の答案を見ながら、"
        "設問の読み方と時間配分を確認します。併願校の配点の整理も相談できます。",
    ),
    "hensachi-50-gyakuten": (
        "捨てる単元と伸ばす単元を、得点から仕分ける",
        "黒田塾では45分の無料相談（オンライン）で、模試の単元別の得点を伺い、"
        "3ヶ月の計画と優先する単元を決めます。テキストのみの相談も可能です。",
    ),
    "online-kateikyou-erabikata": (
        "比較の軸を、一緒に決める",
        "黒田塾は、東大教育学部卒の黒田清友が全回を担当する個人塾です。45分の無料相談（オンライン）で、"
        "いまの状況と必要な支援を伺い、他社との比較の軸も含めて整理します。勧誘はしません。",
    ),
    "kou2-fuyuyasumi": (
        "冬休みの計画を、1日単位で作る",
        "黒田塾では45分の無料相談（オンライン）で、志望校と現在の得点を伺い、"
        "冬休みの1日の時間割と1月からの計画を作ります。無理な勧誘はいたしません。",
    ),
}
for _a in ARTICLES:
    _h2, _text = CTA[_a["slug"]]
    _a["cta_h2"] = _h2
    _a["cta_text"] = _text


# --------------------------------------------------------------------------- #
# 共通ノード（トップの @graph から読む。全ページで同じ実体を使う）
# --------------------------------------------------------------------------- #
def entity_nodes() -> dict[str, dict]:
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        data = json.loads(block)
        found = {}
        for node in data.get("@graph", []):
            if node.get("@type") in ("WebSite", "EducationalOrganization", "Person"):
                found[node["@type"]] = node
        if len(found) == 3:
            return found
    raise SystemExit("トップページから共通ノードを読めませんでした")


NODES = entity_nodes()


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def title_of(slug: str) -> str:
    """既存ガイドの題名（「｜」の前）をページから読む。"""
    path = PUBLIC / "study-guides" / slug / "index.html"
    m = re.search(r"<title>(.*?)</title>", path.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1)).split("｜")[0].strip()


def label_of(slug: str) -> str:
    if slug in BY_SLUG:
        return BY_SLUG[slug]["short"]
    return title_of(slug)


def table_html(spec: dict) -> str:
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in spec["head"])
    body = "".join(
        "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>"
        for row in spec["rows"]
    )
    cap = f"<caption>{esc(spec['caption'])}</caption>" if spec.get("caption") else ""
    return (
        '<div class="table-scroll"><table class="guide-table">'
        f"{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def mid_cta_html(art: dict, lead: str) -> str:
    msg = (
        f"「{art['short']}」の記事を読みました。学年・志望校・いまの得点を送るので、"
        "何から手をつけるか相談したいです。"
    )
    href = OA_BASE + quote(msg, safe="")
    return (
        f'<p class="r28-table-cta">{esc(lead)} '
        f'<a href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{art["slug"]}">LINEで相談する</a> '
        '<span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p>'
    )


def section_html(art: dict, i: int, sec: dict) -> str:
    chunk = [f'<section id="sec-{i}"><h2>{esc(sec["h2"])}</h2>']
    chunk.append(f'<p class="s58-island">{esc(sec["island"])}</p>')
    for p in sec.get("paras", []):
        if p:
            chunk.append(f"<p>{esc(p)}</p>")
    for h3, p in sec.get("h3", []):
        chunk.append(f"<h3>{esc(h3)}</h3><p>{esc(p)}</p>")
    if sec.get("table"):
        chunk.append(table_html(sec["table"]))
    for p in sec.get("after", []):
        if p:
            chunk.append(f"<p>{esc(p)}</p>")
    if sec.get("bullets"):
        chunk.append("<ul>" + "".join(f"<li>{esc(b)}</li>" for b in sec["bullets"]) + "</ul>")
    if sec.get("cta"):
        chunk.append(mid_cta_html(art, sec["cta"]))
    chunk.append("</section>")
    return "\n".join(chunk)


def related_of(slug: str) -> list[str]:
    return RELATED.get(slug, [])


HUB_OF = {
    "chugaku-kokugo-dokkai": ("/junior-high-exam/", "中学受験の指導内容"),
    "chugaku-sansu-zukei": ("/junior-high-exam/", "中学受験の指導内容"),
    "chugaku-teiki-test": ("/online-tutoring/", "中学・高校生のオンライン指導"),
    "koukou-juken-eigo": ("/online-tutoring/", "中学・高校生のオンライン指導"),
    "koukou-juken-sugaku": ("/online-tutoring/", "中学・高校生のオンライン指導"),
    "futoko-koukou-juken": ("/futoko/", "不登校からの受験の相談"),
    "eiken-2kyu": ("/university-exam/", "大学受験の指導内容"),
    "eiken-jun1kyu": ("/university-exam/", "大学受験の指導内容"),
    "todai-kokugo": ("/todai-juku/", "東大対策の指導内容"),
    "soukei-eigo": ("/university-exam/", "大学受験の指導内容"),
    "march-eigo": ("/specialty/march-juku/", "MARCH対策"),
    "hensachi-50-gyakuten": ("/study-coaching/", "学習管理（受験コーチング）"),
    "online-kateikyou-erabikata": ("/juku/", "塾・家庭教師の形態比較"),
    "kou2-fuyuyasumi": ("/university-exam/", "大学受験の指導内容"),
}


def article_body(art: dict) -> str:
    summary = "".join(f"<li>{esc(s)}</li>" for s in art["summary"])
    toc = "".join(
        f'<li><a href="#sec-{i}">{esc(sec["h2"])}</a></li>'
        for i, sec in enumerate(art["sections"], start=1)
    )
    body = "\n".join(
        section_html(art, i, sec) for i, sec in enumerate(art["sections"], start=1)
    )
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in art["faq"])
    slugs = related_of(art["slug"])
    related = "".join(
        f'<a href="/study-guides/{s}/">{esc(label_of(s))}</a>' for s in slugs
    )
    related_items = "".join(
        f'<li><a href="/study-guides/{s}/">{esc(label_of(s))}</a></li>' for s in slugs
    )
    hub_path, hub_label = HUB_OF[art["slug"]]
    hub_line = f'学年と科目の指導内容は<a href="{hub_path}">{hub_label}</a>、'
    y, m, d = TODAY[:4], int(TODAY[5:7]), int(TODAY[8:10])
    return f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="{GUIDE_INDEX}">学習ガイド</a></li><li aria-current="page">{esc(art['short'])}</li></ol></nav>
<h1>{esc(art['h1'])}</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{y}年{m}月{d}日</time> ｜ 更新日：<time datetime="{TODAY}">{y}年{m}月{d}日</time></p>
<p class="intro">{esc(art['intro'])}</p><div class="summary-box"><strong>この記事の要点</strong><ul>{summary}</ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc}</ol></nav>
{body}
<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<!-- r31:related-guides:start -->
<section class="r31-related" id="related-guides" aria-labelledby="related-guides-title">
<h2 id="related-guides-title">あわせて読みたい学習ガイド</h2>
<p>この記事と近いテーマの記事です。読み終えたら、次に必要な1本だけ選んでください。</p>
<ul class="r31-related-list">{related_items}</ul>
<p class="s77-hub">{hub_line}受講形態と料金は<a href="/pricing/">料金・プラン</a>にまとめています。</p>
</section>
<!-- r31:related-guides:end -->
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などです。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>{esc(art['cta_h2'])}</h2><p>{esc(art['cta_text'])}</p><a class="btn btn-line" data-line-cta="study-guides/{art['slug']}-line-2" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/">45分の無料相談の申し込み方法を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="{GUIDE_INDEX}">学習ガイド一覧</a>{related}<a href="/pricing/">料金・プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p></main>"""


def ld_json(art: dict) -> str:
    url = f"{SITE}/study-guides/{art['slug']}/"
    faq = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in art["faq"]
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": art["title"],
            "description": art["description"],
            "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
            "mainEntity": {"@id": f"{url}#article"},
            "dateModified": TODAY,
            "publishingPrinciples": f"{SITE}/about/#editorial-policy",
            "reviewedBy": {"@id": f"{SITE}/#teacher"},
        },
        {
            "@type": "Article",
            "image": f"{SITE}/og/study-guides.png",
            "@id": f"{url}#article",
            "headline": art["title"],
            "description": art["description"],
            "inLanguage": "ja",
            "mainEntityOfPage": {"@id": f"{url}#webpage"},
            "author": {"@id": f"{SITE}/#teacher"},
            "publisher": {"@id": f"{SITE}/#organization"},
            "isAccessibleForFree": True,
            "datePublished": TODAY,
            "dateModified": TODAY,
            "keywords": art["keywords"],
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "学習ガイド", "item": f"{SITE}/study-guides/"},
                {"@type": "ListItem", "position": 3, "name": art["short"], "item": url},
            ],
        },
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq},
        NODES["WebSite"],
        NODES["EducationalOrganization"],
        NODES["Person"],
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))


def build_page(art: dict, template: str) -> str:
    old_title = re.search(r"<title>(.*?)</title>", template).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', template).group(1)
    old_url = SITE + "/study-guides/kyotsu-6weeks-student/"
    new_url = f"{SITE}/study-guides/{art['slug']}/"

    head = template[: template.find("<main")]
    head = head.replace(old_title, art["title"]).replace(old_desc, art["description"])
    head = head.replace(old_url, new_url)
    head = head.replace("/study-guides/kyotsu-6weeks-student/index.md",
                        f"/study-guides/{art['slug']}/index.md")
    head = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                  f'<meta content="{TODAY}" name="last-modified"/>', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: f'<script type="application/ld+json">{ld_json(art)}</script>',
                  head, count=1, flags=re.S)

    footer = template[template.find("<footer>"):]
    for anchor in ('<div class="r27-sticky-bar"', '<a class="r27-sticky"'):
        cut = footer.find(anchor)
        if cut > 0:
            footer = footer[:cut]
    footer = footer.replace("</body></html>", "").rstrip()
    return head + article_body(art) + footer + "</body></html>\n"


# --------------------------------------------------------------------------- #
# 記事同士・既存ページとのクラスタ（双方向リンク）
# --------------------------------------------------------------------------- #
RELATED = {
    "chugaku-kokugo-dokkai": ["chugaku-sansu-zukei", "chugaku-juken-chokuzen",
                              "chugaku-juku-follow", "chugaku-teiki-test"],
    "chugaku-sansu-zukei": ["chugaku-sansu-miss", "chugaku-kokugo-dokkai",
                            "chugaku-kobetsu-hitsuyo", "chugaku-juken-chokuzen"],
    "chugaku-teiki-test": ["koukou-teiki-test",
                           "chugaku-kokugo-dokkai", "jishu-kanri", "benkyou-shuukan"],
    "koukou-juken-eigo": ["eiken-2kyu", "koukou-juken-sugaku", "koukou-e-hantei",
                          "eitango-teichaku", "english-reading-diagnosis"],
    "koukou-juken-sugaku": ["koukou-juken-eigo", "math-self-solve", "careless-mistake",
                            "koukou-maniawanai"],
    "futoko-koukou-juken": ["futoko-daigaku-juken", "futoko-benkyo-saikai",
                            "juku-ikenai-online", "koukou-juken-eigo"],
    "eiken-2kyu": ["eiken-jun1kyu", "eigo-gaibu-kentei-nyushi", "eitango-teichaku",
                   "koukou-juken-eigo"],
    "eiken-jun1kyu": ["eiken-2kyu", "otona-eigo-manabinaoshi", "eigo-gaibu-kentei-nyushi",
                      "english-reading-diagnosis"],
    "todai-kokugo": ["todai-english-strategy", "kyodai-kokugo", "gendaibun-yomikata",
                     "kokugo-kijutsu-tensaku"],
    "soukei-eigo": ["waseda-seikei", "sokei-exam-guide", "march-eigo",
                    "todai-english-strategy"],
    "march-eigo": ["march-exam-guide", "soukei-eigo", "shiboukou-sageru",
                   "eitango-teichaku"],
    "hensachi-50-gyakuten": ["seiseki-agaranai", "juku-ittemo-nobinai",
                             "moshi-kekka-warui", "kou3-aki-maniau"],
    "online-kateikyou-erabikata": ["online-tutoring-vs-agency", "private-tutoring-fees",
                                   "coaching-vs-private-tutoring", "juku-sagashikata"],
    "kou2-fuyuyasumi": ["winter-kou1", "winter-break-study-plan", "spring-break-shin-kou3",
                        "kou3-nenkan-schedule"],
}

# 既存ページ → 新規記事への文脈リンク（各新規記事が4本以上の既存ページからリンクされる）
XLINK = {
    "chugaku-juken-chokuzen": ["chugaku-kokugo-dokkai", "chugaku-sansu-zukei"],
    "chugaku-sho5-maniau": ["chugaku-kokugo-dokkai", "chugaku-sansu-zukei"],
    "chugaku-shou6-aki-nobinai": ["chugaku-kokugo-dokkai", "chugaku-teiki-test"],
    "chugaku-juku-follow": ["chugaku-kokugo-dokkai", "chugaku-teiki-test"],
    "chugaku-sansu-miss": ["chugaku-sansu-zukei", "chugaku-teiki-test"],
    "chugaku-kobetsu-hitsuyo": ["chugaku-sansu-zukei", "chugaku-kokugo-dokkai"],
    "koukou-juken-chokuzen": ["koukou-juken-eigo", "koukou-juken-sugaku"],
    "koukou-juken-online-juku": ["koukou-juken-eigo", "koukou-juken-sugaku",
                                 "futoko-koukou-juken"],
    "koukou-e-hantei": ["koukou-juken-eigo", "hensachi-50-gyakuten"],
    "koukou-maniawanai": ["koukou-juken-sugaku", "kou2-fuyuyasumi"],
    "koukou-teiki-test": ["chugaku-teiki-test", "koukou-juken-eigo"],
    "jishu-kanri": ["chugaku-teiki-test", "kou2-fuyuyasumi"],
    "benkyou-shuukan": ["chugaku-teiki-test", "kou2-fuyuyasumi"],
    "eitango-teichaku": ["eiken-2kyu", "eiken-jun1kyu", "koukou-juken-eigo"],
    "english-reading-diagnosis": ["eiken-jun1kyu", "march-eigo", "soukei-eigo"],
    "eigo-gaibu-kentei-nyushi": ["eiken-2kyu", "eiken-jun1kyu"],
    "futoko-daigaku-juken": ["futoko-koukou-juken", "hensachi-50-gyakuten"],
    "futoko-benkyo-saikai": ["futoko-koukou-juken", "chugaku-teiki-test"],
    "juku-awanai-ko": ["chugaku-kokugo-dokkai", "futoko-koukou-juken"],
    "todai-english-strategy": ["todai-kokugo", "soukei-eigo"],
    "kyodai-kokugo": ["todai-kokugo", "chugaku-kokugo-dokkai"],
    "gendaibun-yomikata": ["todai-kokugo", "chugaku-kokugo-dokkai"],
    "waseda-seikei": ["soukei-eigo", "march-eigo"],
    "sokei-exam-guide": ["soukei-eigo", "march-eigo"],
    "march-exam-guide": ["march-eigo", "soukei-eigo"],
    "march-juku-choosing": ["march-eigo", "online-kateikyou-erabikata"],
    "seiseki-agaranai": ["hensachi-50-gyakuten", "kou2-fuyuyasumi"],
    "juku-ittemo-nobinai": ["hensachi-50-gyakuten", "online-kateikyou-erabikata"],
    "moshi-kekka-warui": ["hensachi-50-gyakuten", "kou2-fuyuyasumi"],
    "kou3-aki-maniau": ["hensachi-50-gyakuten", "kou2-fuyuyasumi"],
    "online-tutoring-vs-agency": ["online-kateikyou-erabikata", "hensachi-50-gyakuten"],
    "coaching-vs-private-tutoring": ["online-kateikyou-erabikata", "hensachi-50-gyakuten"],
    "juku-sagashikata": ["online-kateikyou-erabikata", "chugaku-kokugo-dokkai"],
    "winter-kou1": ["kou2-fuyuyasumi", "chugaku-teiki-test"],
    "winter-break-study-plan": ["kou2-fuyuyasumi", "hensachi-50-gyakuten"],
    "spring-break-shin-kou3": ["kou2-fuyuyasumi", "koukou-juken-eigo"],
    "kou3-nenkan-schedule": ["kou2-fuyuyasumi", "hensachi-50-gyakuten"],
}


def xlink_block(slugs: list[str]) -> str:
    items = "".join(
        f'<li><a href="/study-guides/{s}/">{esc(label_of(s))}</a></li>'
        for s in slugs
        if s in BY_SLUG or (PUBLIC / "study-guides" / s / "index.html").is_file()
    )
    return (
        f'{XSTART}<p class="s77-xlink"><strong>第78弾で追加したガイド：</strong>'
        "学年と科目から、次に読む1本を選べます。</p>"
        f'<ul class="s77-xlink-list">{items}</ul>{XEND}'
    )


def wire_existing() -> str:
    changed = 0
    for slug, targets in XLINK.items():
        path = PUBLIC / "study-guides" / slug / "index.html"
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        chunk = xlink_block(targets)
        if XSTART in raw:
            new = re.sub(re.escape(XSTART) + r".*?" + re.escape(XEND), chunk, raw, flags=re.S)
        else:
            pos = raw.find('<section id="faq">')
            if pos == -1:
                continue
            new = raw[:pos] + chunk + "\n" + raw[pos:]
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        if new == raw:
            continue
        path.write_text(new, encoding="utf-8")
        changed += 1
    return f"既存ガイドに新規記事へのリンク: {changed}ページ"


# --------------------------------------------------------------------------- #
# 学習ガイド一覧（重量を増やさないよう、題名リンクだけの一覧にする）
# --------------------------------------------------------------------------- #
GROUPS = [
    ("中学受験（国語・算数・定期テスト）", ["chugaku-kokugo-dokkai", "chugaku-sansu-zukei",
                                    "chugaku-teiki-test"]),
    ("高校受験（英語・数学）と不登校からの受験", ["koukou-juken-eigo", "koukou-juken-sugaku",
                                       "futoko-koukou-juken"]),
    ("英語の資格・大学別（英検・東大・早慶・MARCH）", ["eiken-2kyu", "eiken-jun1kyu", "todai-kokugo",
                                          "soukei-eigo", "march-eigo"]),
    ("計画と指導の選び方（逆転・家庭教師・高2）", ["hensachi-50-gyakuten", "online-kateikyou-erabikata",
                                        "kou2-fuyuyasumi"]),
]


def list_block() -> str:
    out = [START,
           '<section id="s78-new-guides"><h2>第78弾で追加した学習ガイド（14本）</h2>',
           "<p>中学受験・高校受験・英検・大学別の英語・計画の入口を追加しました。すべて無料で読めます。</p>"]
    for title, slugs in GROUPS:
        items = "".join(
            f'<li><a href="/study-guides/{s}/">{esc(BY_SLUG[s]["card_title"])}</a></li>'
            for s in slugs
        )
        out.append(f"<h3>{esc(title)}</h3><ul>{items}</ul>")
    out.append("</section>")
    out.append(END)
    return "\n".join(out)


# 被リンクが足りない既存ガイド（監査#35・#75）へ、同系統のページから文脈リンクを足す。
# Museの r308 後、kyotsu-tokuten-chousei（2本）と直前ガイド3本（3〜4本）が5本未満だった。
WEAK_LINKS = {
    "kyotsu-2027-yoso": ["kyotsu-tokuten-chousei", "kyotsu-kokugo-chokuzen"],
    "kyotsu-research-shussan": ["kyotsu-tokuten-chousei"],
    "kyotsu-8wari-senryaku": ["kyotsu-tokuten-chousei", "kyotsu-kokugo-chokuzen"],
    "kyotsu-2weeks-left": ["kyotsu-kokugo-chokuzen", "kyotsu-shakai-chokuzen"],
    "kyotsu-chokuzen-kyozai": ["kyotsu-kokugo-chokuzen"],
    "kyotsu-test-final-stage": ["kyotsu-kokugo-chokuzen", "kyotsu-shakai-chokuzen"],
    "shutsugan-tetsuzuki": ["chuki-nittei-taisaku"],
    "kyotsu-after-switch": ["chuki-nittei-taisaku", "parents-kyotsu-ato"],
    "chihou-kokuritsu-exam-guide": ["chuki-nittei-taisaku"],
    "nijishiken-final-stage": ["nijishiken-ensei-junbi"],
    "chihou-online-strategy": ["nijishiken-ensei-junbi"],
    "parents-kyotsu-6-weeks": ["parents-kyotsu-ato"],
    "parents-kyotsu-exam-day": ["parents-kyotsu-ato"],
    "parents-ronin-handan": ["parents-kyotsu-ato"],
    "kyotsu-english-time": ["kyotsu-listening-chokuzen"],
    "kyotsu-test-last-week": ["kyotsu-listening-chokuzen"],
}
WSTART = "<!-- s78:wlink:start -->"
WEND = "<!-- s78:wlink:end -->"


def wlink_block(slugs: list[str]) -> str:
    items = "".join(f'<li><a href="/study-guides/{s}/">{esc(label_of(s))}</a></li>' for s in slugs)
    return (
        f'{WSTART}<p class="s77-xlink"><strong>関連する学習ガイド：</strong>'
        "あわせて読んでおきたい記事です。</p>"
        f'<ul class="s77-xlink-list">{items}</ul>{WEND}'
    )


def wire_weak() -> str:
    changed = 0
    for slug, targets in WEAK_LINKS.items():
        path = PUBLIC / "study-guides" / slug / "index.html"
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        chunk = wlink_block(targets)
        if WSTART in raw:
            new = re.sub(re.escape(WSTART) + r".*?" + re.escape(WEND), chunk, raw, flags=re.S)
        else:
            pos = raw.find('<section id="faq">')
            if pos == -1:
                continue
            new = raw[:pos] + chunk + "\n" + raw[pos:]
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        if new == raw:
            continue
        path.write_text(new, encoding="utf-8")
        changed += 1
    return f"被リンク不足のガイドへ文脈リンク: {changed}ページ"


def wire_index() -> str:
    path = PUBLIC / "study-guides" / "index.html"
    raw = path.read_text(encoding="utf-8")
    chunk = list_block()
    if START in raw:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), chunk, raw, flags=re.S)
    else:
        anchor = "<!-- s77:guides-cards:start -->"
        pos = raw.find(anchor)
        if pos == -1:
            anchor = '<!-- r53:suisen-cards:start -->'
            pos = raw.find(anchor)
        if pos == -1:
            raise SystemExit("学習ガイド一覧の挿入点が見つかりません")
        new = raw[:pos] + chunk + "\n" + raw[pos:]
    if new != raw:
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        path.write_text(new, encoding="utf-8")
        return "学習ガイド一覧に第78弾の一覧を追加"
    return "学習ガイド一覧: 変更なし"


# --------------------------------------------------------------------------- #
# 主要ハブからの導線
# --------------------------------------------------------------------------- #
HUB_LINKS = {
    "junior-high-exam": ("中学受験・中学の勉強ガイド", ["chugaku-kokugo-dokkai", "chugaku-sansu-zukei",
                                              "chugaku-teiki-test"]),
    "university-exam": ("大学受験の科目別・大学別ガイド", ["todai-kokugo", "soukei-eigo", "march-eigo",
                                             "hensachi-50-gyakuten", "eiken-2kyu", "eiken-jun1kyu",
                                             "kou2-fuyuyasumi"]),
    "juku": ("塾・家庭教師を選ぶ前のガイド", ["online-kateikyou-erabikata", "chugaku-kokugo-dokkai",
                                  "chugaku-sansu-zukei"]),
    "for-parents": ("保護者の方が先に読むガイド", ["chugaku-teiki-test", "futoko-koukou-juken",
                                      "kou2-fuyuyasumi"]),
}


def hub_block(title: str, slugs: list[str]) -> str:
    items = "".join(
        f'<li><a href="/study-guides/{s}/">{esc(BY_SLUG[s]["card_title"])}</a></li>' for s in slugs
    )
    return (
        f'{HUB_START}<section id="s78-hub"><h2>{esc(title)}</h2>'
        "<p>第78弾で追加した14本のうち、このページに関係するガイドです。"
        "無料で読めます。</p>"
        f'<ul>{items}</ul></section>{HUB_END}'
    )


def wire_hubs() -> str:
    changed = 0
    # HUB_LINKS から外したページに古いブロックが残っていたら取り除く（重量の戻し）。
    for path in sorted(PUBLIC.glob("*/index.html")):
        slug = path.parent.name
        if slug in HUB_LINKS:
            continue
        raw = path.read_text(encoding="utf-8")
        if HUB_START not in raw:
            continue
        new = re.sub(r"\n?" + re.escape(HUB_START) + r".*?" + re.escape(HUB_END) + r"\n?",
                     "", raw, flags=re.S)
        path.write_text(new, encoding="utf-8")
        changed += 1
    for slug, (title, targets) in HUB_LINKS.items():
        path = PUBLIC / slug / "index.html"
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        chunk = hub_block(title, targets)
        if HUB_START in raw:
            new = re.sub(re.escape(HUB_START) + r".*?" + re.escape(HUB_END), chunk, raw, flags=re.S)
        else:
            pos = raw.find('<nav aria-label="関連ページ"')
            if pos == -1:
                pos = raw.find("<footer>")
            if pos == -1:
                continue
            new = raw[:pos] + chunk + "\n" + raw[pos:]
        if new == raw:
            continue
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        path.write_text(new, encoding="utf-8")
        changed += 1
    return f"主要ハブに新規ガイドの導線: {changed}ページ"


# --------------------------------------------------------------------------- #
# CRO・信頼の枠（公開済みの同型ページから写して差し込む）
# --------------------------------------------------------------------------- #
def _block(raw: str, start: str, end: str) -> str:
    m = re.search(re.escape(start) + r".*?" + re.escape(end), raw, re.S)
    return m.group(0) if m else ""


def decorate() -> list[str]:
    donor = DONOR.read_text(encoding="utf-8")
    raw_trust = re.search(r'<div class="summary-box d118-trust">.*?</div>', donor, re.S).group(0)
    raw_anx = _block(donor, "<!-- r28:anx:start -->", "<!-- r28:anx:end -->")
    raw_mid = _block(donor, "<!-- r27:cro-mid:start -->", "<!-- r27:cro-mid:end -->")
    raw_way = _block(donor, '<section id="kuroda-way">', "</section>")
    raw_way = re.sub(r'<!-- s71:pillar -->.*?</p>', "", raw_way, flags=re.S)
    raw_sticky = _block(donor, '<div class="r27-sticky-bar">', "</div>")
    raw_cta = _block(donor, "<!-- r28:table-cta:start -->", "<!-- r28:table-cta:end -->")

    def swap(text: str, art: dict) -> str:
        return (text.replace(quote(DONOR_TITLE, safe=""), quote(art["title"], safe=""))
                    .replace(quote(DONOR_SHORT, safe=""), quote(art["short"], safe=""))
                    .replace(DONOR_TITLE, art["title"])
                    .replace(DONOR_SLUG, art["slug"])
                    .replace(DONOR_SHORT, art["short"]))

    notes: list[str] = []
    for art in ARTICLES:
        path = PUBLIC / "study-guides" / art["slug"] / "index.html"
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        new = raw
        if "d118:trust" not in new:
            new = new.replace('<section id="sec-1">',
                              '<section id="sec-1">' + swap(raw_trust, art), 1)
        if "r28:table-cta:start" not in new:
            new = new.replace("</table></div>", "</table></div>\n" + swap(raw_cta, art))
        if "r28:anx:start" not in new:
            chunk = "\n".join([swap(raw_anx, art), swap(raw_mid, art), swap(raw_way, art)])
            new = new.replace('<section id="faq">', chunk + "\n" + '<section id="faq">', 1)
        if 'class="r27-sticky"' not in new:
            new = new.replace("</body></html>", swap(raw_sticky, art) + "</body></html>", 1)
        if new != raw:
            path.write_text(new, encoding="utf-8")
            notes.append(art["slug"])
    return notes


# --------------------------------------------------------------------------- #
# --------------------------------------------------------------------------- #
# 一覧ページの軽量化（deep #110）
# --------------------------------------------------------------------------- #
def slim_cards() -> str:
    """学習ガイド一覧の紹介文を短くして、モバイルの初期重量を 220KB 未満に保つ。

    第78弾で一覧に14本の導線を足すと 220KB を超えるため、
    (1) カードの紹介文は80字超を最初の1文（20〜50字）に、
    (2) カード以外の長い紹介文は84字以上を最初の1文（20〜60字）に縮める。
    題名・リンク・分類は残す。何度実行しても同じ結果になる。
    """
    path = PUBLIC / "study-guides" / "index.html"
    raw = path.read_text(encoding="utf-8")
    card_change = 0
    blurb_change = 0

    def first_sentence(body: str, limit: int) -> str | None:
        first = body.split("。")[0] + "。"
        return first if 20 <= len(first) <= limit else None

    def trim_card(m: re.Match) -> str:
        nonlocal card_change

        def inner(p: re.Match) -> str:
            nonlocal card_change
            body = p.group(1)
            if len(body) <= 60:
                return p.group(0)
            first = first_sentence(body, 45)
            if not first:
                return p.group(0)
            card_change += 1
            return f"<p>{first}</p>"

        return re.sub(r"<p>(.*?)</p>", inner, m.group(0), count=1, flags=re.S)

    new = re.sub(r'<article class="r17-guide-card".*?</article>', trim_card, raw, flags=re.S)

    # カード以外（リンク集の紹介文）は、カードを飛ばしながら長い <p> だけを縮める。
    head_end = new.find("<main")
    main_end = new.find("<footer>")
    if head_end != -1 and main_end != -1:
        head, main, tail = new[:head_end], new[head_end:main_end], new[main_end:]

        def combined(m: re.Match) -> str:
            nonlocal blurb_change
            if m.group(1):
                return m.group(1)
            body = m.group(2)
            first = first_sentence(body, 60)
            if not first:
                return m.group(0)
            blurb_change += 1
            return f"<p>{first}</p>"

        main = re.sub(r'(<article class="r17-guide-card".*?</article>)|<p>([^<]{84,})</p>',
                      combined, main, flags=re.S)
        new = head + main + tail

    if new != raw:
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        path.write_text(new, encoding="utf-8")
    return f"一覧の紹介文を短縮: カード{card_change}件・リンク集{blurb_change}件"


def validate() -> list[str]:
    problems: list[str] = []
    slugs = [a["slug"] for a in ARTICLES]
    if len(slugs) != len(set(slugs)):
        problems.append("slugが重複しています")
    for art in ARTICLES:
        t, d = len(art["title"]), len(art["description"])
        w = display_width(art["title"])
        if not 12 <= t <= 40:
            problems.append(f"{art['slug']}: title {t}字（12〜40）")
        if w > 66:
            problems.append(f"{art['slug']}: title 表示幅 {w}（66超）")
        if not 60 <= d <= 120:
            problems.append(f"{art['slug']}: description {d}字（60〜120）")
        if len(art["h1"]) > 60:
            problems.append(f"{art['slug']}: h1 {len(art['h1'])}字")
        if not art.get("cta_h2") or not art.get("cta_text"):
            problems.append(f"{art['slug']}: cta_h2/cta_text がない")
        h2s = [s["h2"] for s in art["sections"]]
        if len(h2s) != len(set(h2s)):
            problems.append(f"{art['slug']}: H2が重複")
        if len(h2s) < 5:
            problems.append(f"{art['slug']}: H2が{len(h2s)}個")
        if not any(("？" in h or "?" in h) for h in h2s):
            problems.append(f"{art['slug']}: 質問形式のH2がない（監査#26）")
        for sec in art["sections"]:
            n = len(strip_tags(sec["island"]))
            if not 40 <= n <= 60:
                problems.append(f"{art['slug']}: Island {n}字「{sec['island'][:18]}…」")
        if len(art["faq"]) < 4:
            problems.append(f"{art['slug']}: FAQが{len(art['faq'])}問")
        for q, a in art["faq"]:
            if len(a) < 40:
                problems.append(f"{art['slug']}: FAQ回答が短い「{q}」")
        if art["h1"][:6] not in art["title"] and art["title"].split("｜")[0][:6] not in art["h1"]:
            problems.append(f"{art['slug']}: H1と題名の語が離れている")
        rel = [s for s in related_of(art["slug"])]
        if len(rel) < 3:
            problems.append(f"{art['slug']}: 関連リンクが{len(rel)}本（3本以上）")
        for s in rel:
            if not (PUBLIC / "study-guides" / s / "index.html").is_file() and s not in BY_SLUG:
                problems.append(f"{art['slug']}: 関連先 {s} が存在しない")
    for slug, targets in XLINK.items():
        if not (PUBLIC / "study-guides" / slug / "index.html").is_file():
            problems.append(f"XLINK: {slug} が存在しない")
        for t in targets:
            if t not in BY_SLUG and not (PUBLIC / "study-guides" / t / "index.html").is_file():
                problems.append(f"XLINK: {slug} → {t} が存在しない")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--finalize", action="store_true")
    args = ap.parse_args()

    if args.finalize:
        n = 0
        for art in ARTICLES:
            path = PUBLIC / "study-guides" / art["slug"] / "index.html"
            raw = path.read_text(encoding="utf-8")
            new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                         lambda m: m.group(1) + TODAY + m.group(2), raw)
            new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                         lambda m: m.group(1) + TODAY + m.group(2), new)
            if new != raw:
                path.write_text(new, encoding="utf-8")
                n += 1
        print(f"更新日を{TODAY}へ戻したページ: {n}")
        return 0

    problems = validate()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        if args.check:
            return 1
    if args.check:
        print(f"{len(ARTICLES)}本の題名・説明文・H1・Island・FAQ・関連リンクを点検（生成なし）")
        return 0

    template = TEMPLATE.read_text(encoding="utf-8")
    for art in ARTICLES:
        out = PUBLIC / "study-guides" / art["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_page(art, template), encoding="utf-8")
        print("wrote", out / "index.html")
    print("配線:", wire_index())
    print("配線:", wire_existing())
    print("配線:", wire_weak())
    print("配線:", wire_hubs())
    done = decorate()
    print(f"CRO・信頼の枠を移植: {len(done)}ページ")
    print("軽量化:", slim_cards())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
