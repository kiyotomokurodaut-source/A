#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r48（2026-11-29）: 学習ガイド生成の共通ビルダー。

tools/kyotsu_r33.py の組み立て（テンプレートは kyotsu-6weeks-student、
「信頼と相談の型」・FAQ＋FAQPage JSON-LD・LINE CTA）を土台に、CTAボックスを
記事ごとの cta_title / cta_body で差し替えられる形にしたもの。
r48_guides.py / r49_guides.py / r50_guides.py が ARTICLES を渡して使う。
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import site_entity_r24 as E  # noqa: E402

SITE = E.SITE
TEMPLATE = PUBLIC / "study-guides/kyotsu-6weeks-student/index.html"
TODAY = "2026-11-29"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"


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


def table_html(spec: dict) -> str:
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in spec["head"])
    body = "".join(
        "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>"
        for row in spec["rows"]
    )
    return (
        '<div class="table-scroll"><table class="guide-table">'
        f"<caption>{esc(spec['caption'])}</caption>"
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def mid_cta_html(art: dict, lead: str) -> str:
    href = OA_BASE + quote(art["cta_msg"], safe="")
    return (
        f'<p class="r28-table-cta">{esc(lead)} '
        f'<a href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{art["slug"]}">LINEで相談する</a> '
        '<span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p>'
    )


def article_body(art: dict) -> str:
    summary = "".join(f"<li>{esc(s)}</li>" for s in art["summary"])
    toc = []
    parts = []
    for i, sec in enumerate(art["sections"], start=1):
        sid = f"sec-{i}"
        toc.append(f'<li><a href="#{sid}">{esc(sec["h2"])}</a></li>')
        chunk = [f'<section id="{sid}"><h2>{esc(sec["h2"])}</h2>']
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
            chunk.append(
                "<ul>" + "".join(f"<li>{esc(b)}</li>" for b in sec["bullets"]) + "</ul>"
            )
        if sec.get("cta"):
            chunk.append(mid_cta_html(art, sec["cta"]))
        chunk.append("</section>")
        parts.append("\n".join(chunk))

    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in art["faq"])
    related = "".join(
        f'<a href="{href}">{esc(label)}</a>' for href, label in art["related"]
    )
    return f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">{esc(art['short'])}</li></ol></nav>
<h1>{esc(art['h1'])}</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time></p>
<p class="intro">{esc(art['intro'])}</p><div class="summary-box"><strong>この記事の要点</strong><ul>{summary}</ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{''.join(toc)}</ol></nav>
{chr(10).join(parts)}
<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<section id="related-specialty"><h2>関連する学習ガイド</h2><p>この記事の内容とあわせて、次のガイドも参考にしてください。</p><nav class="jump-links">{related}</nav></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・難関中学・外国語大学など多数です。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>{esc(art['cta_title'])}</h2><p>{esc(art['cta_body'])}</p><a class="btn btn-line" data-line-cta="study-guides/{art['slug']}-line-2" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/">無料受験戦略診断の申し込み方法を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>{related}<a href="/pricing/">料金・プラン</a></nav>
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
    head = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                  f'<meta content="{TODAY}" name="last-modified"/>', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: f'<script type="application/ld+json">{ld_json(art)}</script>',
                  head, count=1, flags=re.S)

    footer = template[template.find("<footer>"):]
    cut = footer.find('<a class="r27-sticky"')
    if cut > 0:
        footer = footer[:cut]
    footer = footer.replace("</body></html>", "").rstrip()
    return head + article_body(art) + footer + "</body></html>\n"


def validate(art: dict) -> list[str]:
    problems = []
    t, d = len(art["title"]), len(art["description"])
    w = display_width(art["title"])
    if not 12 <= t <= 40:
        problems.append(f"{art['slug']}: title {t}字（制限 12-40）")
    if w > 66:
        problems.append(f"{art['slug']}: title 表示幅 {w}（66超）")
    if not 60 <= d <= 130:
        problems.append(f"{art['slug']}: description {d}字（制限 60-130）")
    h2s = [s["h2"] for s in art["sections"]]
    if len(h2s) != len(set(h2s)):
        problems.append(f"{art['slug']}: H2が重複")
    if len(h2s) < 5:
        problems.append(f"{art['slug']}: H2が{len(h2s)}個")
    return problems


def run(articles: list[dict], check_only: bool) -> int:
    problems: list[str] = []
    for art in articles:
        problems += validate(art)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if check_only:
        print(f"{len(articles)}本の題名・説明文・見出しを点検（生成なし）")
        return 0
    template = TEMPLATE.read_text(encoding="utf-8")
    for art in articles:
        out = PUBLIC / "study-guides" / art["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_page(art, template), encoding="utf-8")
        print("wrote", out / "index.html")
    return 0
