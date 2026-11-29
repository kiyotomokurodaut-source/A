#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第46弾: 検索ワード台帳の即ページ化30件のうち前半15ページを組み立てる共通部品。

r37_pages.py（第15弾）の組み立て関数を再利用する。テンプレートの <head> にある
共通ノード（WebSite / EducationalOrganization / Person、CSS・JS・GA4）はそのまま使い、
ページ固有の WebPage / Article / FAQPage / BreadcrumbList / Service だけを差し替える。

本文は「仕様（dict）」で受け取り、次の順で <main> を組み立てる。

    h1 → 執筆者・日付 → 導入 → 要点 → 目次 → 各節 → FAQ → まとめ
    → 著者 → CTA → 関連リンク → 編集方針

本文中CTA（r27）・表の直後のCTAと不安3つ（r28）・関連ガイド（r31）は、
生成後に既存ツールを当てて入れる（このモジュールでは入れない）。
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r37_pages as R  # noqa: E402

SITE = R.SITE
TODAY = R.TODAY
PLAN_ROWS = R.PLAN_ROWS

GUIDE_SECTION = "/study-guides/"
SPECIALTY_SECTION = "/specialty/"


# --------------------------------------------------------------------------- #
# 表・部品
# --------------------------------------------------------------------------- #
def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


def tbl(caption: str, head: list[str], widths: list[int],
        rows: list[list[str]]) -> str:
    assert len(head) == len(widths), (head, widths)
    assert sum(widths) == 100, (sum(widths), head)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">'
            f"<caption>{caption}</caption><colgroup>{cols}</colgroup>"
            f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>")


def price_table(caption: str = "黒田塾の継続受講5プラン（月額・税込・月4セット）") -> str:
    return tbl(caption, ["プラン", "月額（税込）", "含まれるもの"], [30, 18, 52],
               [[td(name, True), td(price, True), td(note)]
                for name, price, note in [
                    ("面談のみ", "24,000円", "面談30分×月4回。学習計画・進捗確認・計画の週次更新"),
                    ("授業のみ（週1回）", "30,000円", "90分の個別授業×月4回（定期面談なし）"),
                    ("面談＋授業（週1回）", "54,990円", "週1回の30分面談＋90分授業。答案添削は月4通まで"),
                    ("面談＋授業（週2回）", "79,990円", "週1回の30分面談＋90分授業を週2回。添削は回数無制限"),
                    ("面談＋授業（週3回）", "104,990円", "週1回の30分面談＋90分授業を週3回。添削は回数無制限"),
                ]])


def faq_html(qas: list[tuple[str, str]]) -> str:
    return "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qas)


# --------------------------------------------------------------------------- #
# <main> の組み立て
# --------------------------------------------------------------------------- #
def byline(verb: str) -> str:
    return (f'<p class="byline">{verb}・執筆：<a href="/about/">黒田清友</a>'
            "（東京大学教育学部卒・黒田塾代表）｜公開日："
            f'<time datetime="{TODAY}">2026年11月29日</time> ｜ 更新日：'
            f'<time datetime="{TODAY}">2026年11月29日</time></p>')


def breadcrumb_html(spec: dict) -> str:
    return ('<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
            '<li><a href="/">黒田塾</a></li>'
            f'<li><a href="{spec["section"]}">{spec["section_label"]}</a></li>'
            f'<li aria-current="page">{spec["crumb"]}</li></ol></nav>')


def cta_html(spec: dict) -> str:
    heading, lead, topic, button = spec["cta"]
    return ('<div class="cta-box">'
            f"<h2>{heading}</h2><p>{lead}</p>"
            f'<a class="btn btn-line" href="/contact/?topic={topic}&amp;source=site#consultation-flow">'
            f"{button}</a>"
            '<p><a href="/pricing/">料金（単発添削3,000円・スポット相談12,000円）を見る</a></p>'
            "</div>")


def related_html(spec: dict) -> str:
    links = "".join(f'<a href="{url}">{label}</a>' for url, label in spec["related"])
    return (f'<nav aria-label="関連ページ" class="jump-links">{links}'
            '<a href="/study-guides/">学習ガイド一覧</a>'
            '<a href="/pricing/">料金</a></nav>')


def main_html(spec: dict) -> str:
    intro = "".join(f'<p class="intro">{t}</p>' for t in spec["intro"])
    points = "".join(f"<li>{t}</li>" for t in spec["points"])
    toc = "".join(f'<li><a href="#{sid}">{label}</a></li>' for sid, label in spec["toc"])
    toc += ('<li><a href="#faq">よくある質問</a></li>'
            '<li><a href="#summary">まとめ</a></li>')
    cta_top = ""
    if spec.get("top_cta"):
        strong, lead, topic, button = spec["top_cta"]
        cta_top = (f'<div class="seo-cta"><strong>{strong}</strong><p>{lead}</p>'
                   f'<a class="btn btn-dark" href="/contact/?topic={topic}&amp;source=site#consultation-flow">'
                   f"{button}</a></div>")
    verb = "指導" if spec["section"] == SPECIALTY_SECTION else "執筆・監修"
    author = spec.get("author") or (
        "黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、"
        "中学受験・大学受験の個別指導を続けてきました。教室を持たないオンライン専業の"
        "個別指導として、全国47都道府県から計画と答案の相談を受けています。"
        '詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。')
    return (
        '<main class="detail" id="main-content">'
        + breadcrumb_html(spec)
        + f'<h1>{spec["h1"]}</h1>'
        + byline(verb)
        + intro
        + f'<div class="summary-box"><strong>このページの要点</strong><ul>{points}</ul></div>'
        + cta_top
        + f'<nav aria-label="このページの目次" class="toc"><strong>このページで分かること</strong>'
          f"<ol>{toc}</ol></nav>"
        + spec["sections"]
        + f'<section id="faq"><h2>{spec["faq_heading"]}</h2>{faq_html(spec["qa"])}</section>'
        + f'<section id="summary"><h2>まとめ</h2>{spec["summary"]}</section>'
        + f'<section id="author-profile"><h2>このページの作成者</h2><p>{author}</p></section>'
        + cta_html(spec)
        + related_html(spec)
        + '<p class="editor-note"><a href="/about/#editorial-policy">'
          "教材の編集方針・誤りの連絡窓口</a></p>"
        + "</main>")


# --------------------------------------------------------------------------- #
# JSON-LD（テンプレートの共通ノードはそのまま使う）
# --------------------------------------------------------------------------- #
def guide_graph(spec: dict):
    path = spec["path"]

    def build(base: list[dict]) -> list[dict]:
        out = []
        for n in base:
            t = n.get("@type")
            if t == "WebPage":
                node = R.speakable_webpage(
                    R.node(base, "WebPage"), path=path, title=spec["title"],
                    desc=spec["desc"], published=TODAY,
                    extra={"author": {"@id": SITE + "/#teacher"},
                           "significantLink": SITE + path + "#faq"})
                node["mainEntity"] = {"@id": SITE + path + "#article"}
                out.append(node)
            elif t == "Article":
                a = R.node(base, "Article")
                a.update({
                    "@id": SITE + path + "#article",
                    "headline": spec["title"],
                    "description": spec["desc"],
                    "datePublished": TODAY,
                    "dateModified": TODAY,
                    "image": SITE + "/og/study-guides.png",
                    "mainEntityOfPage": {"@id": SITE + path + "#webpage"},
                })
                out.append(a)
            elif t == "BreadcrumbList":
                out.append(R.breadcrumb(R.node(base, "BreadcrumbList"), path, [
                    ("黒田塾", SITE + "/"),
                    ("学習ガイド", SITE + GUIDE_SECTION),
                    (spec["crumb"], SITE + path),
                ]))
            elif t == "FAQPage":
                out.append(R.faq(R.node(base, "FAQPage"), path, spec["qa"]))
            else:
                out.append(n)
        return out
    return build


def specialty_graph(spec: dict):
    path = spec["path"]

    def build(base: list[dict]) -> list[dict]:
        out = []
        for n in base:
            t = n.get("@type")
            if t == "WebPage":
                node = R.speakable_webpage(
                    R.node(base, "WebPage"), path=path, title=spec["title"],
                    desc=spec["desc"], published=TODAY,
                    extra={"about": {"@id": SITE + path + "#service"},
                           "author": {"@id": SITE + "/#teacher"},
                           "significantLink": SITE + path + "#faq"})
                out.append(node)
            elif t == "Service":
                s = R.node(base, "Service")
                s.update({
                    "@id": SITE + path + "#service",
                    "name": spec["title"],
                    "url": SITE + path,
                    "description": spec["desc"],
                    "dateModified": TODAY,
                    "serviceType": spec["service_type"],
                    "availableChannel": {
                        "@type": "ServiceChannel",
                        "serviceUrl": SITE + path,
                        "serviceLocation": {"@type": "VirtualLocation",
                                            "url": SITE + path},
                    },
                })
                out.append(s)
            elif t == "BreadcrumbList":
                out.append(R.breadcrumb(R.node(base, "BreadcrumbList"), path, [
                    ("黒田塾", SITE + "/"),
                    ("専門対策", SITE + SPECIALTY_SECTION),
                    (spec["crumb"], SITE + path),
                ]))
            elif t == "FAQPage":
                out.append(R.faq(R.node(base, "FAQPage"), path, spec["qa"]))
            else:
                out.append(n)
        return out
    return build


# --------------------------------------------------------------------------- #
# ページ全体
# --------------------------------------------------------------------------- #
def render(spec: dict) -> str:
    is_guide = spec["section"] == GUIDE_SECTION
    template = R.GUIDE_TEMPLATE if is_guide else R.SPECIALTY_TEMPLATE
    html = R.page(
        template,
        title=spec["title"], desc=spec["desc"], path=spec["path"],
        og_type="article" if is_guide else "website",
        og_image=SITE + ("/og/study-guides.png" if is_guide else "/og/university-exam.png"),
        build_graph=guide_graph(spec) if is_guide else specialty_graph(spec),
        main_html=main_html(spec),
        slug=spec["path"].strip("/").replace("/", "-"),
        published=TODAY,
        cta_old="private-tutoring-fees" if is_guide else "specialty-meiji",
        cta_new=spec["path"].strip("/").split("/")[-1] if is_guide
        else spec["path"].strip("/").replace("/", "-"),
    )
    return html


def check_spec(spec: dict) -> None:
    assert 12 <= len(spec["title"]) <= 40, (len(spec["title"]), spec["title"])
    assert 60 <= len(spec["desc"]) <= 120, (len(spec["desc"]), spec["title"])
    assert spec["path"].startswith(spec["section"]), spec["path"]
    assert 5 <= len(spec["points"]) <= 5, spec["path"]
    assert len(spec["qa"]) >= 5, spec["path"]
    assert len(spec["toc"]) >= 6, spec["path"]
    for _, _, _ in ():
        pass
