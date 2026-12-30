#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第77弾（2026-12-17）: 共通テスト記事の大幅拡充（16本）とクラスタの内部リンク強化。

    python3 tools/s77_kyotsu_expand.py            # 生成＋クラスタ配線
    python3 tools/s77_kyotsu_expand.py --check    # 書かずに題名幅・説明文・Island を点検
    python3 tools/s77_kyotsu_expand.py --finalize # 他ツール実行後に更新日を 2026-12-17 へ戻す

作る記事（既存28本と重ならない切り口）:
  情報I プログラミング / 情報I データの分析 / 国語 第3問 実用的な文章 / 現代文 /
  古文 直前 / 漢文 直前 / 日本史探究 資料 / 世界史探究 資料 / 地理探究 統計・地図 /
  公共・政治経済 / 公共・倫理 / 理科基礎の選択 / 8割の設計 / 85%・9割の設計 /
  共テリサーチと足切り / 追試験・再試験

守る決まり:
* 数値は大学入試センターの公表値と、2026年度本試験の各予備校の公表フレームだけを使う。
  予想と編集判断は「黒田塾の整理」と明記し、的中を保証しない。
* 本文の各 H2 の直後に Answer Island（<p class="s58-island">・40〜60字）を置く。
* 料金・受講形態は /pricing/（#formats）を正本とし、無料相談は「45分」で書く。
* 生成後は d118_trust → line_cro_r27 → line_cro_r28 → related_links_r31 →
  guides_itemlist_r31 → ga4_r28 → build.py の順に通す（README の手順と同じ）。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import site_entity_r24 as E  # noqa: E402

from s77_articles_a import ARTICLES_A  # noqa: E402
from s77_articles_b import ARTICLES_B  # noqa: E402

SITE = E.SITE
TODAY = "2026-12-17"
TEMPLATE = PUBLIC / "study-guides/kyotsu-6weeks-student/index.html"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"
HUB = "/specialty/kyotsu-test/"
GUIDE_INDEX = "/study-guides/"
START = "<!-- s77:guides-cards:start -->"
END = "<!-- s77:guides-cards:end -->"
HUB_START = "<!-- s77:hub-links:start -->"
HUB_END = "<!-- s77:hub-links:end -->"

ARTICLES = ARTICLES_A + ARTICLES_B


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


def sources_html(items: list[tuple[str, str]]) -> str:
    links = "".join(
        f'<li><a href="{href}" rel="noopener" target="_blank">{esc(label)}</a></li>'
        for href, label in items
    )
    return (
        "<h3>参考（公的な一次情報）</h3><p>数値と日程は、次の公表資料で確認できます。"
        f"本文と設問の転載は行わず、参照先を示します。</p><ul>{links}</ul>"
    )


def mid_cta_html(art: dict, lead: str) -> str:
    msg = (
        f'「{art["short"]}」の記事を読みました。学年・志望校・いまの得点を送るので、'
        "共通テストの科目配分と優先順位を相談したいです。"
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
    for raw in sec.get("raw", []):
        chunk.append(raw)
    for h3, p in sec.get("h3", []):
        chunk.append(f"<h3>{esc(h3)}</h3><p>{esc(p)}</p>")
    if sec.get("table"):
        chunk.append(table_html(sec["table"]))
    for p in sec.get("after", []):
        if p:
            chunk.append(f"<p>{esc(p)}</p>")
    if sec.get("bullets"):
        chunk.append("<ul>" + "".join(f"<li>{esc(b)}</li>" for b in sec["bullets"]) + "</ul>")
    if sec.get("bullets_raw"):
        chunk.append("<ul>" + "".join(f"<li>{b}</li>" for b in sec["bullets_raw"]) + "</ul>")
    if sec.get("sources"):
        chunk.append(sources_html(sec["sources"]))
    if sec.get("cta"):
        chunk.append(mid_cta_html(art, sec["cta"]))
    chunk.append("</section>")
    return "\n".join(chunk)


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
    related = "".join(
        f'<a href="{href}">{esc(label)}</a>' for href, label in art["related"]
    )
    related_items = "".join(
        f'<li><a href="{href}">{esc(label)}</a><span class="r31-theme">（共通テスト）</span></li>'
        for href, label in art["related"] if href.startswith("/study-guides/")
    )
    y, m, d = TODAY[:4], int(TODAY[5:7]), int(TODAY[8:10])
    return f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">{esc(art['short'])}</li></ol></nav>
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
<p class="s77-hub">共通テスト全体の科目配分と出願の判断は<a href="{HUB}">共通テスト対策の総合ガイド</a>、受講形態と料金は<a href="/pricing/">料金・プラン</a>にまとめています。</p>
</section>
<!-- r31:related-guides:end -->
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などです。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>共通テストの科目配分を、志望校の配点から組み直す</h2><p>黒田塾では、2027年度の共通テスト予想問題（黒田塾模試 第5回）を本番と同じ配点・大問構成で作成しました。45分の無料受験戦略診断（オンライン）では、答案の失点分類と時間配分を診断し、残り期間で優先する単元を決めます。通話が苦手な場合はテキストのみでも構いません。無理な勧誘はいたしません。料金と受講形態は<a href="/pricing/">料金・プラン</a>（受講形態は#formats）にまとめています。</p><a class="btn btn-line" data-line-cta="study-guides/{art['slug']}-line-2" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/">無料受験戦略診断の申し込み方法を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>{related}<a href="{HUB}">共通テスト対策</a><a href="/pricing/">料金・プラン</a></nav>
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
    # Markdown alternate は自ページの .md を指す（テンプレートの取り違えを直す）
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
# 配線（学習ガイド一覧のカード・共通テストハブのリンク節）
# --------------------------------------------------------------------------- #
EXTRA_CARDS = [
    ("moshi-de-tsukaenai", "模試で解けない理由｜定着の3段階", "解けなかった問題を、理解・再現・適用で仕分ける。", "planning"),
    ("futoko-benkyo-saikai", "不登校の勉強の遅れを取り戻す進め方", "抜けた単元の戻し方と、再開の最初の2週間。", "support"),
]


def cards_block() -> str:
    cards = "\n".join(
        f'<article class="r17-guide-card" data-r17-card data-category="kyotsu">'
        f'<h3><a href="/study-guides/{a["slug"]}/">{esc(a["card_title"])}</a></h3>'
        f'<p>{esc(a["card_text"])}</p></article>'
        for a in ARTICLES
    )
    extra = "\n".join(
        f'<article class="r17-guide-card" data-r17-card data-category="{cat}">'
        f'<h3><a href="/study-guides/{slug}/">{esc(title)}</a></h3><p>{esc(text)}</p></article>'
        for slug, title, text, cat in EXTRA_CARDS
    )
    return f"{START}\n{cards}\n{extra}\n{END}"


def wire_guides_index() -> str:
    path = PUBLIC / "study-guides" / "index.html"
    raw = path.read_text(encoding="utf-8")
    chunk = cards_block()
    if START in raw:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), chunk, raw, flags=re.S)
    else:
        anchor = '<!-- r53:suisen-cards:start -->'
        pos = raw.find(anchor)
        if pos == -1:
            raise SystemExit("学習ガイド一覧のカード挿入点が見つかりません")
        new = raw[:pos] + chunk + "\n" + raw[pos:]
    if new != raw:
        path.write_text(new, encoding="utf-8")
        return "学習ガイド一覧にカード16本を追加"
    return "学習ガイド一覧: 変更なし"


EXISTING_LABELS = {
    "joho-1-taisaku": "共通テスト情報Iの対策",
    "joho-1-chokuzen": "共通テスト情報Iの直前対策",
    "kyotsu-kokugo": "共通テスト国語の時間配分",
    "kyotsu-shakai": "共通テスト社会（地歴公民）の対策",
    "kyotsu-rika": "共通テスト理科の対策",
    "kyotsu-self-scoring": "自己採点後の出願判断",
    "kyotsu-zenjitsu-tojitsu": "前日・当日の過ごし方",
}


def label_of(slug: str) -> str:
    for a in ARTICLES:
        if a["slug"] == slug:
            return a["short"]
    return EXISTING_LABELS.get(slug, slug)


def hub_block() -> str:
    def group(title: str, slugs: list[str]) -> str:
        items = "".join(
            f'<li><a href="/study-guides/{s}/">{esc(label_of(s))}</a></li>' for s in slugs
        )
        return f"<h3>{esc(title)}</h3><ul>{items}</ul>"

    groups = [
        ("情報I（新科目）", ["kyotsu-joho-programming", "kyotsu-joho-data", "joho-1-taisaku", "joho-1-chokuzen"]),
        ("国語（現代文・古文・漢文・実用的な文章）", ["kyotsu-gendaibun", "kyotsu-kokugo-jitsuyo",
                                                "kyotsu-kobun-chokuzen", "kyotsu-kanbun-chokuzen", "kyotsu-kokugo"]),
        ("地歴（日本史探究・世界史探究・地理探究）", ["kyotsu-nihonshi-shiryo", "kyotsu-sekaishi-shiryo",
                                              "kyotsu-chiri-tokei", "kyotsu-shakai"]),
        ("公民（公共・政治経済・倫理）", ["kyotsu-koukyo-seikei", "kyotsu-koukyo-rinri"]),
        ("理科（基礎4科目の選択）", ["kyotsu-rika-kiso", "kyotsu-rika"]),
        ("目標点別の設計（8割・85%・9割）", ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"]),
        ("出願・本番（リサーチ・追試験）", ["kyotsu-research-shussan", "kyotsu-tsuishiken",
                                    "kyotsu-self-scoring", "kyotsu-zenjitsu-tojitsu"]),
    ]
    inner = "\n".join(group(t, s) for t, s in groups)
    return (
        f"{HUB_START}\n<section id=\"s77-kyotsu-guides\"><h2>科目別・場面別の対策ガイド（第77弾で16本を追加）</h2>\n"
        "<p>2027年度の共通テストは7教科21科目です。科目ごとの配点と時間配分、目標点の作り方、"
        "出願と本番の手続きまで、無料の学習ガイドで確認できます。"
        "黒田塾の指導範囲は英語・数学・国語・社会・小論文・面接と、理科の基礎科目です（<a href=\"/pricing/\">料金・プラン</a>）。</p>\n"
        f"{inner}\n</section>\n{HUB_END}"
    )


def wire_hub() -> str:
    path = PUBLIC / HUB.strip("/") / "index.html"
    raw = path.read_text(encoding="utf-8")
    chunk = hub_block()
    if HUB_START in raw:
        new = re.sub(re.escape(HUB_START) + r".*?" + re.escape(HUB_END), chunk, raw, flags=re.S)
    else:
        anchor = '<h2>あわせて読む学習ガイド（無料）</h2>'
        pos = raw.find(anchor)
        if pos == -1:
            raise SystemExit("共通テストハブの挿入点が見つかりません")
        new = raw[:pos] + chunk + "\n" + raw[pos:]
    if new != raw:
        path.write_text(new, encoding="utf-8")
        return "共通テストハブに科目別ガイド節を追加"
    return "共通テストハブ: 変更なし"


# --------------------------------------------------------------------------- #
def validate() -> list[str]:
    problems: list[str] = []
    for art in ARTICLES:
        t, d = len(art["title"]), len(art["description"])
        w = display_width(art["title"])
        if not 15 <= t <= 65:
            problems.append(f"{art['slug']}: title {t}字")
        if w > 66:
            problems.append(f"{art['slug']}: title 表示幅 {w}（66超）")
        if not 50 <= d <= 120:
            problems.append(f"{art['slug']}: description {d}字")
        if len(art["h1"]) > 60:
            problems.append(f"{art['slug']}: h1 {len(art['h1'])}字")
        h2s = [s["h2"] for s in art["sections"]]
        if len(h2s) != len(set(h2s)):
            problems.append(f"{art['slug']}: H2が重複")
        if len(h2s) < 5:
            problems.append(f"{art['slug']}: H2が{len(h2s)}個")
        for sec in art["sections"]:
            n = len(strip_tags(sec["island"]))
            if not 40 <= n <= 60:
                problems.append(f"{art['slug']}: Island {n}字「{sec['island'][:18]}…」")
        if len(art["faq"]) < 4:
            problems.append(f"{art['slug']}: FAQが{len(art['faq'])}問")
        for q, a in art["faq"]:
            if len(a) < 40:
                problems.append(f"{art['slug']}: FAQ回答が短い「{q}」")
        # H1 と題名の主題語の一致（deep #123 と同趣旨）
        if art["h1"][:6] not in art["title"] and art["title"].split("｜")[0][:6] not in art["h1"]:
            problems.append(f"{art['slug']}: H1と題名の語が離れている")
    return problems


DONOR = PUBLIC / "study-guides/kyotsu-kokugo/index.html"
DONOR_SLUG = "kyotsu-kokugo"
DONOR_TITLE = "共通テスト国語の時間配分【大問別の目安表】90分の解く順"
DONOR_SHORT = "共通テスト国語の時間配分"


def _block(raw: str, start: str, end: str) -> str:
    m = re.search(re.escape(start) + r".*?" + re.escape(end), raw, re.S)
    return m.group(0) if m else ""


def decorate(_unused: dict | None = None) -> list[str]:
    """公開済みの同型ページ（kyotsu-kokugo）から CRO・信頼の枠を写して差し込む。

    d118_trust / line_cro_r27 / line_cro_r28 を全体に流すと、生成元の古い文面
    （無料相談30分など）で 700 ページ近くを巻き戻すため、新規ページにだけ
    公開中の文面（45分・#consultation-form）を移植する。
    """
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



# 既存の共通テスト記事 → 新規記事への文脈リンク（第77弾）。
# related_links_r31 を全体に流すと 130ページ超の関連リンクが組み替わり、
# 依頼の範囲を超えて多数のページの文面と日付が動くため、28本への追記に絞る。
XLINK = {
    "kyotsu-english-reading-order": ["kyotsu-9wari-senryaku", "kyotsu-8wari-senryaku"],
    "kyotsu-english-time": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-listening": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-kokugo": ["kyotsu-kokugo-jitsuyo", "kyotsu-gendaibun", "kyotsu-kobun-chokuzen",
                      "kyotsu-kanbun-chokuzen"],
    "kyotsu-math-1a": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-math-2bc": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-math-time": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-rika": ["kyotsu-rika-kiso", "kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-shakai": ["kyotsu-nihonshi-shiryo", "kyotsu-sekaishi-shiryo",
                      "kyotsu-chiri-tokei", "kyotsu-koukyo-seikei", "kyotsu-koukyo-rinri"],
    "kyotsu-2027-yoso": ["kyotsu-joho-programming", "kyotsu-joho-data", "kyotsu-8wari-senryaku",
                        "kyotsu-rika-kiso"],
    "kyotsu-kakomon": ["kyotsu-gendaibun", "kyotsu-8wari-senryaku", "kyotsu-kokugo-jitsuyo"],
    "kyotsu-winter-break": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-test-last-week": ["kyotsu-9wari-senryaku", "kyotsu-tsuishiken"],
    "kyotsu-test-final-stage": ["kyotsu-9wari-senryaku", "kyotsu-tsuishiken"],
    "kyotsu-1month-left": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-6weeks-student": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku"],
    "kyotsu-2027-last-month-subjects": ["kyotsu-8wari-senryaku", "kyotsu-9wari-senryaku",
                                       "kyotsu-koukyo-rinri", "kyotsu-rika-kiso"],
    "kyotsu-mark-sheet": ["kyotsu-9wari-senryaku"],
    "kyotsu-self-scoring": ["kyotsu-research-shussan"],
    "kyotsu-taicho-furyo": ["kyotsu-tsuishiken"],
    "kyotsu-tojitsu-trouble": ["kyotsu-tsuishiken"],
    "kyotsu-kyukei-jikan": ["kyotsu-9wari-senryaku"],
    "kyotsu-day2-kirikae": ["kyotsu-9wari-senryaku"],
    "kyotsu-riyo-nyushi": ["kyotsu-research-shussan"],
    "kyotsu-juku-hitsuyo": ["kyotsu-8wari-senryaku"],
    "kyotsu-zenjitsu-tojitsu": ["kyotsu-tsuishiken"],
    "kyotsu-after-switch": ["kyotsu-research-shussan"],
    "kyotsu-chokuzen-kyozai": ["kyotsu-gendaibun", "kyotsu-9wari-senryaku"],
    "joho-1-taisaku": ["kyotsu-joho-programming", "kyotsu-joho-data"],
    "joho-1-chokuzen": ["kyotsu-joho-programming", "kyotsu-joho-data"],
    "parents-kyotsu-6-weeks": ["kyotsu-8wari-senryaku", "kyotsu-research-shussan"],
    "parents-kyotsu-exam-day": ["kyotsu-tsuishiken"],
}
XSTART = "<!-- s77:xlink:start -->"
XEND = "<!-- s77:xlink:end -->"


def wire_existing() -> str:
    new_labels = {a["slug"]: a["short"] for a in ARTICLES}
    changed = 0
    for slug, targets in XLINK.items():
        path = PUBLIC / "study-guides" / slug / "index.html"
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        items = "".join(
            f'<li><a href="/study-guides/{t}/">{esc(new_labels[t])}</a></li>'
            for t in targets if t in new_labels
        )
        chunk = (f'{XSTART}<p class="s77-xlink"><strong>第77弾で追加した共通テストのガイド：</strong>'
                 f'科目別の配点と時間配分、目標点の設計までを次の記事で扱っています。</p>'
                 f'<ul class="s77-xlink-list">{items}</ul>{XEND}')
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
        new = re.sub(r'(更新日：<time datetime=")([0-9-]{10})(">)[0-9]{4}年[0-9]{1,2}月[0-9]{1,2}日',
                     lambda m: m.group(1) + TODAY + m.group(3) + "2026年12月17日", new)
        if new == raw:
            continue
        path.write_text(new, encoding="utf-8")
        changed += 1
    return f"既存の共通テスト記事に新規ガイドへのリンクを追加: {changed}ページ"




def slim_guides_index() -> str:
    """学習ガイド一覧の重複した長い紹介文を、最初の1文に縮める。

    第77弾で16本のカードを足すと、一覧ページのモバイル重量が220KBを超える
    （deep #110）。タイトルとリンクは残し、80字を超える紹介文だけを最初の
    1文（20〜70字）に置き換えて軽くする。何度実行しても同じ結果になる。
    """
    path = PUBLIC / "study-guides" / "index.html"
    raw = path.read_text(encoding="utf-8")
    changed = 0

    def trim(m: re.Match) -> str:
        nonlocal changed
        body = m.group(1)
        if len(body) <= 80:
            return m.group(0)
        first = body.split("。")[0] + "。"
        if not 20 <= len(first) <= 70:
            return m.group(0)
        changed += 1
        return f"<p>{first}</p>"

    def trim_article(m: re.Match) -> str:
        return re.sub(r"<p>(.*?)</p>", trim, m.group(0), count=1, flags=re.S)

    new = re.sub(r'<article class="r17-guide-card".*?</article>', trim_article, raw, flags=re.S)
    if new != raw:
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        path.write_text(new, encoding="utf-8")
    return f"学習ガイド一覧の紹介文を短縮: {changed}件"


def bump_new_pages() -> str:
    changed = 0
    for art in ARTICLES:
        path = PUBLIC / "study-guides" / art["slug"] / "index.html"
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8")
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), raw)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'(更新日：<time datetime=")[0-9-]{10}(">)[0-9]{4}年[0-9]{1,2}月[0-9]{1,2}日',
                     lambda m: m.group(1) + TODAY + m.group(2) + "2026年12月17日", new)
        if new != raw:
            path.write_text(new, encoding="utf-8")
            changed += 1
    return f"更新日を2026-12-17へ戻したページ: {changed}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--finalize", action="store_true")
    ap.add_argument("--only", default="")
    args = ap.parse_args()

    if args.finalize:
        print(bump_new_pages())
        return 0

    problems = validate()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        if args.check:
            return 1
    if args.check:
        print(f"{len(ARTICLES)}本の題名・説明文・H1・Island・FAQを点検（生成なし）")
        return 0

    template = TEMPLATE.read_text(encoding="utf-8")
    wanted = {s.strip() for s in args.only.split(",") if s.strip()}
    targets = [a for a in ARTICLES if not wanted or a["slug"] in wanted]
    for art in targets:
        out = PUBLIC / "study-guides" / art["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_page(art, template), encoding="utf-8")
        print("wrote", out / "index.html")
    if not wanted:
        print("配線:", wire_guides_index())
        print("配線:", wire_hub())
        done = decorate({})
        print(f"CRO・信頼の枠を移植: {len(done)}ページ")
        print("配線:", wire_existing())
        print("軽量化:", slim_guides_index())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
