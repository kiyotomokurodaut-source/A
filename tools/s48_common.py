#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第48弾: 「なんとなく塾に通う」14ページと /about/naming/ の共通部品。

第46・47弾の組み立て（`ledger_r46_common` / `r37_pages`）を再利用し、
2026-12-01の設計書が求める品質基準を満たすページを組み立てる。

* 記事の結論（`div.answer-box#conclusion`）を執筆者の直後に置く
* 本文1,200字以上・表かチェックリストの固有データ・FAQ5問以上
  （JSON-LDのFAQPageと本文を同じ配列から作る）・内部リンク8〜14本
* 著者ボックスと更新日（2026-12-01）
* LINE導線は s48_line_cta の共通モジュール（初期href=lin.ee、JSで
  oaMessage+プリフィルへ差し替え、`[data-prefill]` のプレビュー、
  5つの安心要素、GA4の line_click）
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r37_pages as R  # noqa: E402

SITE = "https://kurodaschool.jp"
TODAY = "2026-12-01"
LINE = "https://lin.ee/VKV65IQ"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"

TEMPLATE = R.GUIDE_TEMPLATE

NANTONAKU = "/nantonaku/"
NAMING = "/about/naming/"

# 安心要素（公開済みの事実だけ。誇張しない）
SAFETY = [
    ("通話なし", "フォームはテキストだけ。通話が苦手でも相談できます"),
    ("勧誘なし", "相談だけでも歓迎。乗り換えを前提にした提案はしません"),
    ("24時間以内に返信", "LINEは原則24時間以内に黒田が直接返信します"),
    ("文面は入力済み", "下の文面が入った状態でLINEが開きます。送る前に直せます"),
    ("相談だけでもOK", "塾を変える・やめる前提でなくても構いません"),
]


# --------------------------------------------------------------------------- #
# 部品
# --------------------------------------------------------------------------- #
def esc(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def prefill_text(spec: dict) -> str:
    """LINEに自動で入る文面。HTMLのプレビューとJSが同じ形にする。"""
    cluster = spec["cluster"]
    short = spec["crumb"]
    ask = spec.get("prefill_ask") or "今の状況で何から手を付けるか相談したいです。"
    return (f"黒田塾の「{short}」を読みました。{ask}"
            f"\n#seo:{cluster}\n#page:{spec['path'].strip('/').replace('/', '-')}")


def oa_href(spec: dict) -> str:
    return OA + quote(prefill_text(spec), safe="")


def tbl(caption: str, head: list[str], widths: list[int],
        rows: list[list[str]]) -> str:
    assert len(head) == len(widths), (head, widths)
    assert sum(widths) == 100, (sum(widths), head)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join(
        "<tr>" + "".join(
            c if c.startswith("<td") else f"<td>{c}</td>" for c in cells) + "</tr>"
        for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">'
            f"<caption>{caption}</caption><colgroup>{cols}</colgroup>"
            f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>")


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


def checklist(items: list[str], title: str = "") -> str:
    head = f'<p class="s48-check-title"><strong>{title}</strong></p>' if title else ""
    body = "".join(f"<li>{i}</li>" for i in items)
    return f'<div class="s48-check">{head}<ul class="s48-checklist">{body}</ul></div>'


def faq_html(qas: list[tuple[str, str]]) -> str:
    return "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qas)


def line_module(spec: dict, *, position: str, heading: str,
                compact: bool = False) -> str:
    """LINE導線モジュール。初期hrefはlin.ee（JS失敗時も飛べる）。"""
    safe = ""
    if not compact:
        safe = '<ul class="s48-safety">' + "".join(
            f'<li><strong>{esc(t)}</strong>：{esc(d)}</li>' for t, d in SAFETY) + "</ul>"
    preview = esc(prefill_text(spec)).replace("\n", "<br/>")
    attr = esc(prefill_text(spec)).replace("\n", "&#10;")
    lead = ("学年・志望校・いまの答案のどれか1つを送るだけで、次に優先することを整理します。"
            "返信は黒田清友（東京大学教育学部卒）が直接、原則24時間以内に行います。")
    if compact:
        lead = "このページの内容を、自分の学年・志望校に置き換えて相談できます。"
    return (
        f'<aside class="s48-line{" s48-compact" if compact else ""}" '
        f'data-s48-line="{position}" '
        f'data-cluster="{spec["cluster"]}" '
        f'data-slug="{spec["path"].strip("/").replace("/", "-")}" '
        'data-oa-template="https://line.me/R/oaMessage/%40670gzfpd/?">'
        f'<h2 class="s48-line-title">{heading}</h2>'
        f"<p>{lead}</p>"
        + safe +
        '<p class="s48-prefill-label">この文面が入力済みで開きます（送る前に編集できます）</p>'
        f'<p class="s48-prefill" data-prefill="{spec["cluster"]}" '
        f'data-prefill-text="{attr}">{preview}</p>'
        f'<div class="s48-actions">'
        f'<a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener" '
        f'data-line-cta="s48-{position}-{spec["path"].strip("/").replace("/", "-")}" '
        f'data-s48-cta="1">LINEで無料相談（登録1分）</a>'
        '<a class="btn btn-dark" href="/shindan/">2分のAI診断（登録不要）</a>'
        f'<a class="s48-form" href="/contact/?topic={spec["cluster"]}'
        '&amp;source=s48#consultation-flow">フォームで相談（通話なし）</a>'
        "</div>"
        '<p class="s48-fact">無料・30分／オンライン／テキストのみでも可／'
        "継続受講は月額24,000円〜（税込・月4セット）</p>"
        "</aside>")


# --------------------------------------------------------------------------- #
# <main>
# --------------------------------------------------------------------------- #
def breadcrumb_html(spec: dict) -> str:
    items = [("黒田塾", "/")]
    items += spec.get("crumbs", [])
    items.append((spec["crumb"], None))
    lis = "".join(
        (f'<li><a href="{url}">{name}</a></li>' if url
         else f'<li aria-current="page">{name}</li>')
        for name, url in items)
    return f'<nav aria-label="パンくずリスト"><ol class="breadcrumbs">{lis}</ol></nav>'


def byline() -> str:
    return ('<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>'
            "（東京大学教育学部卒・黒田塾代表）｜公開日："
            f'<time datetime="{TODAY}">2026年12月1日</time> ｜ 更新日：'
            f'<time datetime="{TODAY}">2026年12月1日</time></p>')


LINK_POOL = [("/study-guides/", "学習ガイド一覧"),
             ("/pricing/", "料金とプラン"),
             ("/juku/", "個別指導塾の案内"),
             ("/contact/", "通話なしの相談フォーム"),
             ("/faq/", "よくある質問")]


def fill_links(prefix: str, spec: dict) -> str:
    """本文中の内部リンクを8〜14本に整える（多すぎるときは足さない）。"""
    current = len(re.findall(r'href="(/[^"#?]+)', prefix))
    if current >= 8:
        return prefix
    pool = list(spec["related"]) + LINK_POOL
    used = set(re.findall(r'href="(/[^"#?]+)', prefix))
    picks: list[tuple[str, str]] = []
    for url, label in pool:
        if url in used or any(u == url for u, _ in picks):
            continue
        picks.append((url, label))
        if current + len(picks) >= 10:
            break
    if not picks:
        return prefix
    block = ("<p class=\"s48-more\">このページとあわせて読みたい："
             + "・".join(f'<a href="{u}">{label}</a>' for u, label in picks)
             + "。</p>")
    return prefix + block


def main_html(spec: dict) -> str:
    intro = "".join(f'<p class="intro">{t}</p>' for t in spec["intro"])
    points = "".join(f"<li>{t}</li>" for t in spec["points"])
    toc = "".join(f'<li><a href="#{sid}">{label}</a></li>'
                  for sid, label in spec["toc"])
    toc += ('<li><a href="#faq">よくある質問</a></li>'
            '<li><a href="#summary">まとめ</a></li>')
    author = spec.get("author") or (
        "黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、"
        "教育学部を卒業。授業・学習計画・答案添削を一人で担当し、累計50人以上を指導して"
        "きました。教室を持たないオンライン専業の個別指導として、全国47都道府県から"
        '相談を受けています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。')
    related = "".join(f'<a href="{u}">{label}</a>' for u, label in spec["related"])
    extras = [(u, label) for u, label in (("/study-guides/", "学習ガイド一覧"),
                                           ("/pricing/", "料金"),
                                           ("/faq/", "よくある質問"))
              if u not in {x for x, _ in spec["related"]}]
    related += "".join(f'<a href="{u}">{label}</a>' for u, label in extras)
    return (
        '<main class="detail" id="main-content">'
        + breadcrumb_html(spec)
        + f'<h1>{spec["h1"]}</h1>'
        + byline()
        + f'<div class="answer-box" id="conclusion"><p><strong>この記事の結論</strong>：'
          f'{spec["conclusion"]}</p></div>'
        + intro
        + f'<div class="summary-box"><strong>このページの要点</strong><ul>{points}</ul></div>'
        + f'<nav aria-label="このページの目次" class="toc"><strong>このページで分かること</strong>'
          f"<ol>{toc}</ol></nav>"
        + fill_links(spec["sections"], spec)
        + '<!-- r27:cro-mid:start -->'
        + line_module(spec, position="mid", heading=spec.get("mid_heading") or "読み終わる前に、自分の条件で相談する", compact=True)
        + '<!-- r27:cro-mid:end -->'
        + f'<section id="faq"><h2>{spec["faq_heading"]}</h2>{faq_html(spec["qa"])}</section>'
        + f'<section id="summary"><h2>まとめ</h2>{spec["summary"]}</section>'
        + f'<section id="author-profile"><h2>このページの作成者</h2><p>{author}</p></section>'
        + line_module(spec, position="end", heading=spec["cta_heading"])
        + f'<nav aria-label="関連ページ" class="jump-links">{related}</nav>'
        + '<p class="editor-note"><a href="/about/#editorial-policy">'
          "教材の編集方針・誤りの連絡窓口</a></p>"
        + "</main>")


# --------------------------------------------------------------------------- #
# JSON-LD
# --------------------------------------------------------------------------- #
def graph_builder(spec: dict):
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
                    "author": {"@id": SITE + "/#teacher"},
                    "publisher": {"@id": SITE + "/#organization"},
                    "mainEntityOfPage": {"@id": SITE + path + "#webpage"},
                })
                out.append(a)
            elif t == "BreadcrumbList":
                items = [("黒田塾", SITE + "/")]
                items += [(name, SITE + url) for name, url in spec.get("crumbs", [])]
                items.append((spec["crumb"], SITE + path))
                out.append(R.breadcrumb(R.node(base, "BreadcrumbList"), path, items))
            elif t == "FAQPage":
                out.append(R.faq(R.node(base, "FAQPage"), path, spec["qa"]))
            elif t == "Service":
                continue  # 記事ページにServiceは付けない（テンプレート由来の型を落とす）
            else:
                out.append(n)
        if spec.get("pillar"):
            # ピラーは配下ページの一覧を持つ
            out.append({
                "@type": "CollectionPage",
                "@id": SITE + path + "#collection",
                "name": spec["title"],
                "url": SITE + path,
                "isPartOf": {"@id": SITE + path + "#webpage"},
                "hasPart": [{"@type": "WebPage", "@id": SITE + u, "name": label}
                            for u, label in spec.get("children", [])],
            })
        return out
    return build


def render(spec: dict) -> str:
    slug = spec["path"].strip("/").replace("/", "-")
    html = R.page(
        TEMPLATE,
        title=spec["title"], desc=spec["desc"], path=spec["path"],
        og_type="article",
        og_image=SITE + "/og/study-guides.png",
        build_graph=graph_builder(spec),
        main_html=main_html(spec),
        slug=slug,
        published=TODAY,
        cta_old="private-tutoring-fees",
        cta_new=slug,
    )
    # テンプレート由来の last-modified を、このページの更新日（2026-12-01）にそろえる
    return html.replace(f'content="{R.TODAY}" name="last-modified"',
                        f'content="{TODAY}" name="last-modified"')


# --------------------------------------------------------------------------- #
# 検査
# --------------------------------------------------------------------------- #
def body_text(html: str) -> str:
    m = re.search(r"<main.*?</main>", html, re.S)
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", m.group(0))) if m else ""


def internal_links(html: str) -> list[str]:
    m = re.search(r"<main.*?</main>", html, re.S)
    if not m:
        return []
    body = m.group(0)
    i = body.find('aria-label="このページの目次"')
    j = body.find('<section id="faq">')
    body = body[i:j] if i >= 0 and j > i else body
    return re.findall(r'href="(/[^"#?]+)', body)


def check_spec(spec: dict) -> None:
    assert 12 <= len(spec["title"]) <= 40, (len(spec["title"]), spec["title"])
    assert 60 <= len(spec["desc"]) <= 130, (len(spec["desc"]), spec["desc"])
    assert spec["path"].startswith("/") and spec["path"].endswith("/"), spec["path"]
    assert len(spec["points"]) == 5, spec["path"]
    assert len(spec["qa"]) >= 5, spec["path"]
    assert len(spec["toc"]) >= 5, spec["path"]
    assert spec.get("conclusion"), spec["path"]
    # FAQ本文とJSON-LDが同じ配列から作られること（片方だけ直さない）
    for q, a in spec["qa"]:
        assert "<" not in q and "<" not in a, (spec["path"], q)


def audit(spec: dict, html: str) -> list[str]:
    problems = []
    if 'id="conclusion"' not in html:
        problems.append("結論ボックスなし")
    chars = len(body_text(html))
    if chars < 1200:
        problems.append(f"本文{chars}字（1,200字未満）")
    qa = len(re.findall(r'<details class="answer-box">', html))
    if qa < 5:
        problems.append(f"FAQ{qa}問（5問未満）")
    links = internal_links(html)
    if not 8 <= len(links) <= 14:
        problems.append(f"本文の内部リンク{len(links)}本（8〜14本）")
    for need in ('href="/shindan/"', "data-prefill=", 'class="s48-safety"'):
        if need not in html:
            problems.append(f"{need} なし")
    if html.count("<h1") != 1:
        problems.append("h1が1つでない")
    # FAQの本文とJSON-LDの一致
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    data = json.loads(m.group(1))
    faq_node = next(n for n in data["@graph"] if n.get("@type") == "FAQPage")
    names = [x["name"] for x in faq_node["mainEntity"]]
    if names != [q for q, _ in spec["qa"]]:
        problems.append("FAQのJSON-LDと本文が不一致")
    return problems
