#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r75（2026-12-02）: 受験用語辞典 第1弾50語の生成ビルダー（プログラマティックSEO パイロット）。

    python3 tools/terms_r75.py            # 用語50ページ＋ハブ＋ピラーへの辞典リンク節
    python3 tools/terms_r75.py --check    # 題名・説明文・見出しだけ点検

設計は ~/workspace/seo-sprint/terms-design-2026-12-02.md。
データは tools/terms_r75_data_{a,b,c}.json（用語ごとに定義・説明・誤解・見解・FAQ）。
新セクション /terms/{slug}/ に、定義（冒頭の定義文）→詳しい説明→誤解・注意点→
黒田塾の見解→FAQ→関連用語（兄弟リンク5本）→関連ガイド の構成で生成する。
組み立ては tools/r48_build.py の部品（共通エンティティ・検証）を再利用し、
JSON-LD は WebPage＋DefinedTerm＋BreadcrumbList＋FAQPage とする（Articleにしない）。
未検証の必要評定・足切り・倍率の断定は書かない。冪等ではない（ピラー節はマーカーで判定）。
生成後は TZ=Asia/Tokyo python3 build.py --check を通すこと。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r48_build as R48  # noqa: E402

SITE = R48.SITE
TODAY = "2026-12-03"
R48.TODAY = TODAY

CLUSTERS = {
    "suisen": ("推薦・選抜の仕組み", "/specialty/suisen/", "学校推薦型選抜の対策"),
    "hyotei": ("評定・調査書", "/study-guides/hyotei-heikin/", "評定平均の上げ方"),
    "senko": ("面接・小論文などの選考形式", "/study-guides/mensetsu-taisaku/", "面接対策ガイド"),
    "futoko": ("不登校・通信制・多様な学び", "/specialty/futoukou-tsushin/", "不登校・通信制からの大学受験"),
    "ippan": ("一般選抜・合格・手続き", "/university-exam/", "大学受験の全体像"),
    "juku": ("塾・学習環境", "/study-coaching/", "学習管理・受験コーチングとは"),
}


def load_terms() -> list[dict]:
    terms: list[dict] = []
    for name in ("terms_r75_data_a.json", "terms_r75_data_b.json", "terms_r75_data_c.json",
                 "terms_r75_data_d.json", "terms_r75_data_e.json", "terms_r75_data_f.json",
                 "terms_r75_data_g.json",
                 "terms_r75_data_h.json"):
        data = json.loads((ROOT / "tools" / name).read_text(encoding="utf-8"))
        terms += data["terms"]
    return terms


TERMS = load_terms()
BY_SLUG = {t["slug"]: t for t in TERMS}

OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"


def oa(msg: str) -> str:
    return OA + quote(msg, safe="")


def siblings(term: dict) -> list[dict]:
    same = [t for t in TERMS if t["cluster"] == term["cluster"]]
    i = same.index(term)
    return [same[(i + k) % len(same)] for k in range(1, min(6, len(same)))]


def term_url(slug: str) -> str:
    return f"{SITE}/terms/{slug}/"


def ld_json(t: dict) -> str:
    url = term_url(t["slug"])
    faq = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in t["faq"]
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": t["title"],
            "description": t["description"],
            "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
            "mainEntity": {"@id": f"{url}#term"},
            "datePublished": TODAY,
            "dateModified": TODAY,
        },
        {
            "@type": "DefinedTerm",
            "@id": f"{url}#term",
            "name": t["term"],
            "description": t["def"],
            "inDefinedTermSet": {"@id": f"{SITE}/terms/#termset"},
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "受験用語辞典", "item": f"{SITE}/terms/"},
                {"@type": "ListItem", "position": 3, "name": t["term"], "item": url},
            ],
        },
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq},
        R48.NODES["WebSite"],
        R48.NODES["EducationalOrganization"],
        R48.NODES["Person"],
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))


def section_html(idx: int, h2: str, paras: list, bullets) -> str:
    chunk = [f'<section id="sec-{idx}"><h2>{R48.esc(h2)}</h2>']
    for p in paras:
        if p:
            chunk.append(f"<p>{R48.esc(p)}</p>")
    if bullets:
        chunk.append("<ul>" + "".join(f"<li>{R48.esc(b)}</li>" for b in bullets) + "</ul>")
    chunk.append("</section>")
    return "\n".join(chunk)


def term_body(t: dict) -> str:
    esc = R48.esc
    summary = "".join(f"<li>{esc(s)}</li>" for s in t["summary"])
    toc_items = [f"{t['term']}とは（定義）"] + [s["h2"] for s in t["sections"]] + [
        f"{t['term']}でよくある誤解と注意点", "黒田塾の見解", "よくある質問"]
    toc = "".join(
        f'<li><a href="#sec-{i}">{esc(h)}</a></li>' if i <= len(t["sections"]) + 3
        else '<li><a href="#faq">よくある質問</a></li>'
        for i, h in enumerate(toc_items, start=1)
    )
    parts = []
    def_chunk = [
        f'<section id="sec-1"><h2>{esc(t["term"])}とは（定義）</h2>',
        f"<p><strong>{esc(t['def'])}</strong></p>",
    ]
    for p in t.get("def_more", []):
        def_chunk.append(f"<p>{esc(p)}</p>")
    def_chunk.append("</section>")
    parts.append("\n".join(def_chunk))
    for j, sec in enumerate(t["sections"], start=2):
        parts.append(section_html(j, sec["h2"], sec.get("paras", []), sec.get("bullets")))
    n = len(t["sections"]) + 2
    parts.append(section_html(n, f"{t['term']}でよくある誤解と注意点",
                              t["miscon"]["paras"], t["miscon"].get("bullets")))
    parts.append(section_html(n + 1, "黒田塾の見解", [t["view"]], None))

    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in t["faq"])
    sib = "".join(
        f'<a href="/terms/{s["slug"]}/">{esc(s["term"])}</a>' for s in siblings(t)
    )
    guides = "".join(
        f'<a href="{href}">{esc(label)}</a>' for href, label in t["guides"]
    )
    cname = CLUSTERS[t["cluster"]][0]
    card = (
        '<section id="r75-cta"><div class="cta-box">'
        "<h2>LINEで相談する（文面は入力済みです）</h2>"
        "<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。</p>"
        f'<p class="r75-line-msg">送信される文面：「{esc(t["cta_msg"])}」</p>'
        f'<a class="btn btn-line" href="{oa(t["cta_msg"])}" target="_blank" rel="noopener">無料相談を申し込む</a>'
        f"<p>{FIVE}</p></div></section>"
    )
    return f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/terms/">受験用語辞典</a></li><li aria-current="page">{esc(t['term'])}</li></ol></nav>
<h1>{esc(t['h1'])}</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time></p>
<div class="summary-box"><strong>この用語の要点</strong><ul>{summary}</ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc}</ol></nav>
{chr(10).join(parts)}
<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<section id="related-terms"><h2>関連用語（{esc(cname)}）</h2><p>同じテーマの用語もあわせて確認できます。</p><nav class="jump-links">{sib}<a href="/terms/">受験用語辞典トップ</a></nav></section>
<section id="related-specialty"><h2>関連する対策ページ・ガイド</h2><p>この用語の対策や進め方は、次のページで詳しく扱っています。</p><nav class="jump-links">{guides}</nav></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数です。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
{card}
<nav aria-label="関連ページ" class="jump-links"><a href="/terms/">受験用語辞典トップ</a>{guides}<a href="/pricing/">料金・プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p></main>"""


def build_head(title: str, description: str, template: str, url: str, ld: str) -> str:
    old_title = re.search(r"<title>(.*?)</title>", template).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', template).group(1)
    old_url = SITE + "/study-guides/kyotsu-6weeks-student/"
    head = template[: template.find("<main")]
    head = head.replace(old_title, title).replace(old_desc, description)
    head = head.replace(old_url, url)
    head = head.replace("/study-guides/kyotsu-6weeks-student/", url[len(SITE):])
    head = head.replace('<meta content="article" property="og:type"/>',
                        '<meta content="website" property="og:type"/>')
    head = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                  f'<meta content="{TODAY}" name="last-modified"/>', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: f'<script type="application/ld+json">{ld}</script>',
                  head, count=1, flags=re.S)
    return head


def footer_of(template: str) -> str:
    footer = template[template.find("<footer>"):]
    cut = footer.find('<a class="r27-sticky"')
    if cut > 0:
        footer = footer[:cut]
    return footer.replace("</body></html>", "").rstrip()


def build_term_page(t: dict, template: str) -> str:
    url = term_url(t["slug"])
    head = build_head(t["title"], t["description"], template, url, ld_json(t))
    return head + term_body(t) + footer_of(template) + "</body></html>\n"


# ---------------------------------------------------------------- hub ----
HUB_TITLE = "受験用語辞典｜推薦・評定・総合型・不登校の用語集｜黒田塾"
HUB_DESC = ("大学受験の推薦・総合型選抜、評定・調査書、不登校・通信制まわりの用語を、"
            "定義・注意点・塾の見解つきで解説する用語辞典です。募集要項や学校の説明で"
            "出てくる言葉の意味を、正確に確認できます。")


def hub_ld() -> str:
    url = f"{SITE}/terms/"
    terms = [
        {"@type": "DefinedTerm", "name": t["term"], "url": term_url(t["slug"])}
        for t in TERMS
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": HUB_TITLE,
            "description": HUB_DESC,
            "inLanguage": "ja",
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
            "mainEntity": {"@id": f"{url}#termset"},
            "datePublished": TODAY,
            "dateModified": TODAY,
        },
        {
            "@type": "DefinedTermSet",
            "@id": f"{url}#termset",
            "name": "黒田塾 受験用語辞典",
            "description": HUB_DESC,
            "hasDefinedTerm": terms,
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "受験用語辞典", "item": url},
            ],
        },
        R48.NODES["WebSite"],
        R48.NODES["EducationalOrganization"],
        R48.NODES["Person"],
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))


def build_hub(template: str) -> str:
    esc = R48.esc
    head = build_head(HUB_TITLE, HUB_DESC, template, f"{SITE}/terms/", hub_ld())
    parts = []
    for key, (cname, purl, plabel) in CLUSTERS.items():
        items = "".join(
            f'<p><a href="/terms/{t["slug"]}/"><strong>{esc(t["term"])}</strong></a>：{esc(t["def"])}</p>'
            for t in TERMS if t["cluster"] == key
        )
        parts.append(
            f'<section><h2>{esc(cname)}</h2>{items}'
            f'<p>対策の進め方は<a href="{purl}">{esc(plabel)}</a>もあわせてご覧ください。</p></section>'
        )
    body = f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li aria-current="page">受験用語辞典</li></ol></nav>
<h1>受験用語辞典：推薦・評定・不登校まわりの言葉を正確に</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time></p>
<p class="intro">募集要項、学校の進路説明、塾の面談では、評定平均・調査書・総合型選抜のように、意味を取り違えると判断を誤る言葉が多く出てきます。この辞典では、大学受験で実際に使われる用語を、定義、詳しい説明、よくある誤解、黒田塾の見解の順で解説します。数値の基準は大学・年度で異なるため、最終確認は各大学の募集要項で行ってください。</p>
{chr(10).join(parts)}
<section id="author-profile"><h2>この辞典の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数です。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>用語の意味が分かっても、進め方に迷うときは</h2><p>黒田塾の無料相談では、志望校の募集要項に出てくる条件の読み方から、評定や書類の準備の順番まで一緒に整理します。相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。</p><a class="btn btn-line" data-line-cta="terms-hub-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/">無料受験戦略診断の申し込み方法を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a><a href="/specialty/">専門対策ページ一覧</a><a href="/pricing/">料金・プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p></main>"""
    return head + body + footer_of(template) + "</body></html>\n"


# ------------------------------------------------------------- pillars ----
PILLAR_LINKS = [
    ("/specialty/suisen/",
     [("shiteiko-suisen", "指定校推薦"), ("kobosei-suisen", "公募制推薦"),
      ("kounai-senko", "校内選考"), ("shutsugan-yoken", "出願要件")]),
    ("/specialty/sogogata/",
     [("sogogata-senbatsu", "総合型選抜"), ("katsudo-jisseki", "活動実績"),
      ("shibou-riyusho", "志望理由書"), ("shiteiko-waku-kaijo", "指定校枠の解除")]),
    ("/study-guides/hyotei-heikin/",
     [("hyotei-heikin", "評定平均"), ("naishin-ten", "内申点"),
      ("chosasho", "調査書"), ("kanten-betsu-hyoka", "観点別評価")]),
    ("/specialty/futoukou-tsushin/",
     [("tsushinsei-koko", "通信制高校"), ("tanisei", "単位制"),
      ("kosotsu-nintei", "高卒認定"), ("futoko", "不登校")]),
]


def add_pillar_links() -> None:
    for path, links in PILLAR_LINKS:
        p = PUBLIC / path.strip("/") / "index.html"
        t = p.read_text(encoding="utf-8")
        if 'id="r75-terms-links"' in t:
            print("[skip] pillar already linked", path)
            continue
        nav = "".join(
            f'<a href="/terms/{slug}/">{label}とは</a>' for slug, label in links
        )
        section = (
            '<section id="r75-terms-links"><h2>受験用語辞典で言葉の意味を確認する</h2>'
            "<p>このページに出てくる入試用語は、受験用語辞典で定義と注意点をまとめています。"
            "募集要項を読む前に、言葉の意味を正確にそろえておくと判断を誤りません。</p>"
            f'<nav class="jump-links">{nav}<a href="/terms/">受験用語辞典トップ</a></nav></section>'
        )
        idx = t.rfind("</main>")
        assert idx > 0, path
        t = t[:idx] + section + t[idx:]
        p.write_text(t, encoding="utf-8")
        print("pillar linked", path)


# -------------------------------------------------------------- checks ----
def validate() -> list:
    problems = []
    titles, descs = set(), set()
    for t in TERMS:
        tl, dl = len(t["title"]), len(t["description"])
        if not 12 <= tl <= 40:
            problems.append(f"{t['slug']}: title {tl}字")
        if R48.display_width(t["title"]) > 66:
            problems.append(f"{t['slug']}: title幅 {R48.display_width(t['title'])}")
        if not 60 <= dl <= 130:
            problems.append(f"{t['slug']}: description {dl}字")
        if t["title"] in titles:
            problems.append(f"{t['slug']}: title重複")
        if t["description"] in descs:
            problems.append(f"{t['slug']}: description重複")
        titles.add(t["title"])
        descs.add(t["description"])
        h2s = [f"{t['term']}とは（定義）"] + [s["h2"] for s in t["sections"]] + [
            f"{t['term']}でよくある誤解と注意点", "黒田塾の見解", "よくある質問",
            "関連用語", "関連する対策ページ・ガイド", "この記事の著者"]
        if len(h2s) != len(set(h2s)):
            problems.append(f"{t['slug']}: H2重複")
        if not 2 <= len(t["faq"]) <= 3:
            problems.append(f"{t['slug']}: FAQ {len(t['faq'])}問")
        if t["cluster"] not in CLUSTERS:
            problems.append(f"{t['slug']}: 未知クラスタ {t['cluster']}")
    if len(TERMS) < 50:
        problems.append(f"用語数が {len(TERMS)}（50未満）")
    slugs = [t["slug"] for t in TERMS]
    if len(slugs) != len(set(slugs)):
        problems.append("slug重複")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    problems = validate()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if args.check:
        print(f"{len(TERMS)}語の題名・説明文・見出しを点検（生成なし）")
        return 0
    template = R48.TEMPLATE.read_text(encoding="utf-8")
    for t in TERMS:
        out = PUBLIC / "terms" / t["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_term_page(t, template), encoding="utf-8")
        print("wrote", out / "index.html")
    hub = PUBLIC / "terms" / "index.html"
    hub.write_text(build_hub(template), encoding="utf-8")
    print("wrote", hub)
    add_pillar_links()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
