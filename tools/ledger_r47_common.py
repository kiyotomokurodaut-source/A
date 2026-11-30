#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第47弾: 後半15ページ（台帳 #16〜#30）の共通部品。

第46弾の組み立て（`ledger_r46_common`）をそのまま使い、2026-12-01の設計書が
求める品質基準を足す。

* 記事の結論（`div.answer-box#conclusion`）を導入の直後に置く
* 末尾CTAに LINE無料相談・2分のAI診断・通話なしフォームの3つを並べる
* 本文1,200字以上・FAQ5問以上・内部リンク8〜14本を `audit()` で確かめる

見出し・表・FAQ・JSON-LD・著者ボックス・更新日は第46弾と同じ部品から作る。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import ledger_r46_common as C  # noqa: E402
from ledger_r46_common import (GUIDE_SECTION, PLAN_ROWS, SPECIALTY_SECTION,  # noqa: E402,F401
                               SITE, TODAY, faq_html, price_table, tbl, td)

LINE = "https://lin.ee/VKV65IQ"


def conclusion_html(text: str) -> str:
    return ('<div class="answer-box" id="conclusion">'
            f"<p><strong>この記事の結論</strong>：{text}</p></div>")


def cta_extra() -> str:
    return ('<p class="cta-sub">LINEで無料相談（登録1分・トークだけで完結）／'
            '<a href="/shindan/">2分のAI診断（登録不要）</a>／'
            '<a href="/contact/">通話なしのフォーム相談</a></p>')


def main_html(spec: dict) -> str:
    html = C.main_html(spec)

    # 1) 記事の結論を、執筆者・日付の直後に置く
    m = re.search(r'<p class="byline">.*?</p>', html, re.S)
    if not m:
        raise SystemExit("byline not found")
    if "conclusion" not in html:
        html = html[:m.end()] + conclusion_html(spec["conclusion"]) + html[m.end():]

    # 2) 最後の節に「あわせて読みたい」を置き、本文中の内部リンクを8本以上にする
    cut = html.find('<section id="faq">')
    body = html[:cut] if cut > 0 else html
    toc = html.find('aria-label="このページの目次"')
    window = html[toc:cut] if 0 <= toc < cut else body
    existing = len(re.findall(r'href="(/[^"#?]+)', window))
    pool = [(u, label) for u, label in spec["related"] if f'href="{u}"' not in window]
    for extra in (("/pricing/", "料金とプラン"),
                  ("/study-guides/", "学習ガイド一覧"),
                  ("/contact/", "無料受験診断"),
                  ("/faq/", "よくある質問"),
                  ("/juku/", "個別指導塾の案内"),
                  ("/study-coaching/", "学習管理・コーチング")):
        if f'href="{extra[0]}"' not in window:
            pool.append(extra)
    links = pool[:max(0, 8 - existing)]
    if links:
        block = ("<p>このページとあわせて読みたい："
                 + "・".join(f'<a href="{u}">{label}</a>' for u, label in links)
                 + "。</p>")
        ends = [x.end() for x in re.finditer(r'<section id="sec-\d+">', body)]
        if not ends:
            raise SystemExit("sections not found")
        close = body.find("</section>", ends[-1])
        html = body[:close] + block + html[close:]

    # 3) 記事末に「あわせて読みたい学習ガイド」（r31の型）を置く
    guides = [(u, l) for u, l in spec["related"] if u.startswith("/study-guides/")][:4]
    if len(guides) >= 3:
        items = "".join(f'<li><a href="{u}">{l}</a></li>' for u, l in guides)
        block = ("    <!-- r31:related-guides:start -->\n"
                 '    <section class="related-guides"><h2>あわせて読みたい学習ガイド</h2>'
                 f"<ul>{items}</ul></section>\n"
                 "    <!-- r31:related-guides:end -->\n")
        i = html.find('<div class="cta-box">')
        if i < 0:
            raise SystemExit("cta box not found (related)")
        html = html[:i] + block + html[i:]

    # 4) 末尾CTAに LINE・AI診断・フォームを並べる
    m = re.search(r'<div class="cta-box">.*?</div>', html, re.S)
    if not m:
        raise SystemExit("cta box not found")
    box = m.group(0)
    if "cta-sub" not in box:
        box = box.replace("</div>", cta_extra() + "</div>")
        html = html[:m.start()] + box + html[m.end():]

    return html


def render(spec: dict) -> str:
    is_guide = spec["section"] == GUIDE_SECTION
    template = C.R.GUIDE_TEMPLATE if is_guide else C.R.SPECIALTY_TEMPLATE
    return C.R.page(
        template,
        title=spec["title"], desc=spec["desc"], path=spec["path"],
        og_type="article" if is_guide else "website",
        og_image=SITE + ("/og/study-guides.png" if is_guide else "/og/university-exam.png"),
        build_graph=C.guide_graph(spec) if is_guide else C.specialty_graph(spec),
        main_html=main_html(spec),
        slug=spec["path"].strip("/").replace("/", "-"),
        published=TODAY,
        cta_old="private-tutoring-fees" if is_guide else "specialty-meiji",
        cta_new=spec["path"].strip("/").split("/")[-1] if is_guide
        else spec["path"].strip("/").replace("/", "-"),
    )


def body_text(html: str) -> str:
    m = re.search(r"<main.*?</main>", html, re.S)
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", m.group(0))) if m else ""


def internal_links(html: str) -> list[str]:
    """本文中の内部リンク（目次より後・FAQより前のhref）。"""
    m = re.search(r"<main.*?</main>", html, re.S)
    if not m:
        return []
    body = m.group(0)
    i = body.find('aria-label="このページの目次"')
    j = body.find('<section id="faq">')
    body = body[i:j] if i >= 0 and j > i else body
    return re.findall(r'href="(/[^"#?]+)', body)


def check_spec(spec: dict) -> None:
    """第46弾の検査に、設計書の必須項目（結論・AI診断の導線）を加える。"""
    C.check_spec(spec)
    assert spec.get("conclusion"), f"conclusion なし: {spec.get('path')}"
    assert len(spec["related"]) >= 5, spec["path"]


def audit(spec: dict, html: str) -> list[str]:
    """設計書の最低ライン（結論・1,200字・FAQ5問・内部リンク8〜14本）を確かめる。"""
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
    if 'href="/shindan/"' not in html:
        problems.append("AI診断の導線なし")
    return problems
