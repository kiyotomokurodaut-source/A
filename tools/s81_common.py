#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第81弾: 大量ページ生成の共通部品。

既存ページ（/study-guides/kyotsu-6weeks-student/）の head・footer・sticky・
LINE CTA をそのまま土台にし、<main> と head の題名・説明文・canonical・
JSON-LD だけを差し替えて、監査を最初から満たすページを作る。

* 全ページ共通のエンティティ（WebSite / EducationalOrganization / Person）は
  トップページの @graph から読む（監査 #58・#65）。
* 各節の直後には Answer Island（<p class="s58-island">・40〜60字）を置く。
* 無料相談は45分。料金は /pricing/（月額・税込・月4セット）を正本とする。
* 確認済み事実（黒田清友、2026年3月東京大学教育学部卒業、指導実績50名以上、
  合格実績＝東大・早慶・MARCH・南山中・医学部等、みんなの学校新聞連載）だけを書く。
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-20"
TODAY_JP = "2026年12月20日"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"
DONOR = PUBLIC / "study-guides/kyotsu-6weeks-student/index.html"

PRICING_LINE = (
    "月額24,000円（面談のみ）・30,000円（授業のみ・週1回）・"
    "54,990円〜104,990円（面談＋授業・週1〜3回）の5プラン（いずれも税込・月4セット）"
)
TRIAL_LINE = "体験授業は60分3,000円、45分の無料相談はオンラインで受け付けています。"


def esc(text: str) -> str:
    return html.escape(str(text), quote=False)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def entity_nodes() -> dict:
    """トップページの @graph にある共通ノード（WebSite 等）を返す。"""
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    blocks = re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', raw, re.S)
    for block in blocks:
        try:
            data = json.loads(block)
        except Exception:
            continue
        found = {}
        for node in data.get("@graph", []):
            if node.get("@type") in ("WebSite", "EducationalOrganization", "Person"):
                found[node["@type"]] = node
        if len(found) == 3:
            return found
    raise SystemExit("トップページから共通ノードを読めませんでした")


_NODES = None


def nodes() -> dict:
    global _NODES
    if _NODES is None:
        _NODES = entity_nodes()
    return _NODES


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


def island_ok(text: str) -> bool:
    n = len(strip_tags(text))
    return 40 <= n <= 60


def section_html(i: int, sec: dict) -> str:
    chunk = [f'<section id="sec-{i}"><h2>{esc(sec["h2"])}</h2>']
    if sec.get("island"):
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
    for href, label in sec.get("links", []):
        chunk.append(f'<p><a href="{esc(href)}">{esc(label)}</a></p>')
    chunk.append("</section>")
    return "\n".join(chunk)


def mid_cta(title: str, slug: str) -> str:
    from urllib.parse import quote

    msg = (
        f"「{title}」のページを読みました。学年・志望校・いまの成績を送るので、"
        "何から手をつけるか相談したいです。"
    )
    href = OA_BASE + quote(msg, safe="")
    return (
        '<!-- r27:cro-mid:start -->'
        '<section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        '<h2 class="r27-heading" id="r27-cta-title">この内容を、自分の答案と計画で確かめる</h2>'
        '<p class="r27-lead">読んで分かったつもりになっていないかを、答案と計画で確認します。'
        "志望校にそのまま当てはめる必要はありません。</p>"
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        "<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>"
        "<li>学年・志望校・模試の結果を送るだけで、学習の優先順位を整理</li></ul>"
        '<div class="r27-actions">'
        f'<a class="r27-line" href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{slug}">LINEで相談する（無料）</a>'
        '<a class="r27-form" href="/contact/">45分の無料相談を申し込む</a>'
        "</div></section>"
        "<!-- r27:cro-mid:end -->"
    )


def ld_json(spec: dict) -> str:
    url = f"{SITE}/{spec['path'].strip('/')}/"
    n = nodes()
    faq = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in spec["faq"]
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": spec["title"],
            "description": spec["description"],
            "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
            "mainEntity": {"@id": f"{url}#article"},
            "datePublished": spec.get("date", TODAY),
            "dateModified": TODAY,
            "publishingPrinciples": f"{SITE}/about/#editorial-policy",
            "reviewedBy": {"@id": f"{SITE}/#teacher"},
            "author": {"@id": f"{SITE}/#teacher"},
        },
        {
            "@type": "Article",
            "image": f"{SITE}{spec.get('og_image', '/og/study-guides.png')}",
            "@id": f"{url}#article",
            "headline": spec["title"],
            "description": spec["description"],
            "inLanguage": "ja",
            "mainEntityOfPage": {"@id": f"{url}#webpage"},
            "author": {"@id": f"{SITE}/#teacher"},
            "publisher": {"@id": f"{SITE}/#organization"},
            "isAccessibleForFree": True,
            "datePublished": spec.get("date", TODAY),
            "dateModified": TODAY,
            "keywords": spec.get("keywords", ""),
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": name, "item": f"{SITE}{href}"}
                for i, (name, href) in enumerate(spec["crumbs"], start=1)
            ],
        },
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq},
        n["WebSite"],
        n["EducationalOrganization"],
        n["Person"],
    ]
    return json.dumps(
        {"@context": "https://schema.org", "@graph": graph},
        ensure_ascii=False,
        separators=(",", ":"),
    )


def main_html(spec: dict) -> str:
    slug = spec["path"].strip("/").replace("/", "-")
    title = spec["title"]
    crumbs = "".join(
        f'<li><a href="{esc(href)}">{esc(name)}</a></li>' if i < len(spec["crumbs"]) - 1
        else f'<li aria-current="page">{esc(name)}</li>'
        for i, (name, href) in enumerate(spec["crumbs"])
    )
    summary = "".join(f"<li>{esc(s)}</li>" for s in spec["summary"])
    toc = "".join(
        f'<li><a href="#sec-{i}">{esc(sec["h2"])}</a></li>'
        for i, sec in enumerate(spec["sections"], start=1)
    )
    body = "\n".join(
        section_html(i, sec) for i, sec in enumerate(spec["sections"], start=1)
    )
    source_html = ""
    if spec.get("sources"):
        items = "".join(
            f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a></li>'
            for label, url in spec["sources"]
        )
        source_html = (
            '<section id="sources"><h2>参考にした一次情報</h2>'
            "<p>科目・配点・制度は年度ごとに変わるため、次の公式情報で最新の内容を確認してください。</p>"
            f"<ul>{items}</ul></section>"
        )
    faq_html = "".join(
        f'<details class="answer-box"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for q, a in spec["faq"]
    )
    related_items = "".join(
        f'<li><a href="{esc(href)}">{esc(label)}</a></li>' for href, label in spec["related"]
    )
    related_plain = "".join(
        f'<a href="{esc(href)}">{esc(label)}</a>' for href, label in spec["related"]
    )
    guide_block = ""
    if spec.get("guide"):
        guide_block = (
            '<!-- r31:related-guides:start -->\n'
            '<section class="r31-related" id="related-guides" aria-labelledby="related-guides-title">\n'
            '<h2 id="related-guides-title">あわせて読みたい学習ガイド</h2>\n'
            "<p>この記事と近いテーマの記事です。読み終えたら、次に必要な1本だけ選んでください。</p>\n"
            f'<ul class="r31-related-list">{related_items}</ul>\n'
            "</section>\n<!-- r31:related-guides:end -->"
        )
    extra = spec.get("after_faq", "")
    return (
        '<main class="detail" id="main-content">'
        '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">' + crumbs + "</ol></nav>\n"
        f"<h1>{esc(spec['h1'])}</h1>\n"
        f'<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜'
        f'公開日：<time datetime="{TODAY}">{TODAY_JP}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JP}</time></p>\n'
        f'<p class="intro">{esc(spec["intro"])}</p>\n'
        f'<div class="summary-box"><strong>この記事の要点</strong><ul>{summary}</ul></div>\n'
        f'<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc}</ol></nav>\n'
        f"{body}\n"
        f"{source_html}\n"
        f"{mid_cta(title, slug)}\n"
        f'<section id="faq"><h2>よくある質問</h2>{faq_html}</section>\n'
        f"{extra}\n"
        f'<div class="cta-box"><h2>{esc(spec["cta_h2"])}</h2><p>{esc(spec["cta_text"])}</p>'
        f'<a class="btn btn-line" data-line-cta="{slug}-line-2" href="https://lin.ee/VKV65IQ" '
        'rel="noopener" target="_blank">無料相談を申し込む</a>'
        '<p><a href="/contact/">45分の無料相談の申し込み方法を見る</a></p></div>\n'
        f"{guide_block}\n"
        f'<nav aria-label="関連ページ" class="jump-links">{related_plain}'
        '<a href="/pricing/">料金・プラン</a></nav>\n'
        '<section id="author-profile"><h2>この記事の著者</h2>'
        "<p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、"
        "2026年3月に東京大学教育学部を卒業。プロ講師として累計50人以上の生徒を指導してきました。"
        "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などです。"
        '教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">'
        "みんなの学校新聞</a>」で学習コラムを連載しています。"
        '詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>\n'
        '<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>'
        "</main>"
    )


def build_page(spec: dict) -> str:
    template = DONOR.read_text(encoding="utf-8")
    old_title = re.search(r"<title>(.*?)</title>", template).group(1)
    m_desc = re.search(r'<meta content="([^"]*)" name="description"/>', template)
    old_desc = m_desc.group(1)
    old_url = SITE + "/study-guides/kyotsu-6weeks-student/"
    new_url = f"{SITE}/{spec['path'].strip('/')}/"

    head = template[: template.find("<main")]
    head = head.replace(old_title, spec["title"]).replace(old_desc, spec["description"])
    head = head.replace(old_url, new_url)
    head = head.replace(
        "/study-guides/kyotsu-6weeks-student/index.md",
        f"/{spec['path'].strip('/')}/index.md",
    )
    og_img = spec.get("og_image", "/og/study-guides.png")
    head = head.replace(SITE + "/og/study-guides.png", SITE + og_img)
    head = re.sub(
        r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
        f'<meta content="{TODAY}" name="last-modified"/>',
        head,
    )
    head = re.sub(
        r'<script type="application/ld\+json">.*?</script>',
        lambda m: f'<script type="application/ld+json">{ld_json(spec)}</script>',
        head,
        count=1,
        flags=re.S,
    )
    head = head.replace(
        'href="https://kurodaschool.jp/og/study-guides.png"',
        f'href="{SITE}{og_img}"',
    )
    # トップの og:image など別パスの置換は上で済み。残る donor 固有の題名・説明文を直す。
    head = head.replace(old_title, spec["title"]).replace(old_desc, spec["description"])

    footer = template[template.find("<footer>"):]
    slug = spec["path"].strip("/").replace("/", "-")
    footer = footer.replace("study-guides-kyotsu-6weeks-student", slug)
    footer = footer.replace("study-guides/kyotsu-6weeks-student", spec["path"].strip("/"))
    footer = footer.replace("kyotsu-6weeks-student", spec["path"].strip("/").replace("/", "-"))
    body = main_html(spec)
    page = head + body + footer
    # 第86弾: 主要勝負ページの AI検索向け要約ブロック（s86_blocks）を FAQ の直前に挿入する。
    # 生成時と --check の両方が同じ build_page を通るため、後からブロックを足しても
    # s84/s85 の --check は一致したままになる。
    try:
        import s86_blocks  # noqa: PLC0415
        _blk = s86_blocks.block_for("/" + spec["path"].strip("/") + "/")
        if _blk:
            page = page.replace('<section id="faq">', _blk + '<section id="faq">', 1)
    except ImportError:
        pass
    # 第86弾: 勝負語アンカーの内部リンク集中（nav.s86-xlink）を </main> 直前に挿入する。
    try:
        import s86_wire  # noqa: PLC0415
        _keys = s86_wire.wanted_links("/" + spec["path"].strip("/") + "/")
        if _keys:
            _idx = page.rfind("</main>")
            if _idx >= 0:
                page = page[:_idx] + s86_wire.xlink_block(_keys) + page[_idx:]
    except ImportError:
        pass
    # 第96弾: 勝負6ページの結論ファースト・/data/ 参照・比較表（s96_ai_citation）を、
    # 生成時と --check の両方で同じ build_page を通して再適用する（s85 の /online-juku/osusume/ 用）。
    try:
        import s96_ai_citation as _s96  # noqa: PLC0415
        _p = "/" + spec["path"].strip("/") + "/"
        if _p in _s96.TARGETS:
            _mode, _anchor, _block = _s96.TARGETS[_p]
            page = _s96.apply_block(page, _p, _mode, _anchor, _block)
    except ImportError:
        pass
    return page


def write_spec(spec: dict, problems: list[str]) -> None:
    title, desc, h1 = spec["title"], spec["description"], spec["h1"]
    if not 12 <= len(title) <= 42:
        problems.append(f"{spec['path']}: title {len(title)}字")
    if display_width(title) > 66:
        problems.append(f"{spec['path']}: title幅 {display_width(title)}")
    if not 60 <= len(desc) <= 120:
        problems.append(f"{spec['path']}: desc {len(desc)}字")
    if len(h1) > 70:
        problems.append(f"{spec['path']}: h1 {len(h1)}字")
    head = title.split("｜")[0]
    grams = {head[i : i + 3] for i in range(max(0, len(head) - 2))}
    if grams and not any(g in h1 for g in grams):
        problems.append(f"{spec['path']}: H1にtitleの主題語なし ({head} / {h1[:20]})")
    h2s = [s["h2"] for s in spec["sections"]] + ["よくある質問"]
    if len(h2s) != len(set(h2s)):
        problems.append(f"{spec['path']}: H2重複")
    if len(spec["sections"]) < 5:
        problems.append(f"{spec['path']}: H2が{len(spec['sections'])}個")
    for sec in spec["sections"]:
        if sec.get("island") and not island_ok(sec["island"]):
            problems.append(
                f"{spec['path']}: island {len(strip_tags(sec['island']))}字「{sec['island'][:16]}」"
            )
        for p in sec.get("paras", []) + sec.get("after", []):
            if len(p) > 400:
                problems.append(f"{spec['path']}: 400字超の段落（{len(p)}字）")
    if len(spec["faq"]) < 4:
        problems.append(f"{spec['path']}: FAQ {len(spec['faq'])}問")
    for q, a in spec["faq"]:
        if len(a) < 40:
            problems.append(f"{spec['path']}: FAQ回答40字未満「{q[:16]}」")
    if len(spec["related"]) < 3:
        problems.append(f"{spec['path']}: 関連{len(spec['related'])}本")

    path = PUBLIC / spec["path"].strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_page(spec), encoding="utf-8")
