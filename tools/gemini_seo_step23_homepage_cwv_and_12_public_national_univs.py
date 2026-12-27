#!/usr/bin/env python3
"""
Step 23 (トップページPageRank直結＋CWV高速化47ページ＋全国国公立12大学二次英語新設, idempotent):
- 23-A: Wire 8 missing flagship hubs directly from homepage (public/index.html)
        (/kyotsu/, /kokuritsu-koryaku/, /kijutsu/, /manabinaoshi/, /kousotsu-nintei/,
         /suisen/, /juku/toriaezu-juku/, /area/) so every pillar is 1 click from root /.
- 23-B: Add print-safe @media screen content-visibility:auto CSS to all heavy HTML pages
        (>100KB, ~47 flagship pages including todai/waseda/keio/meiji/kobe/nagoya/faq/juku)
        for faster LCP/INP rendering.
- 23-C: Create 12 missing secondary-exam English pages for major public & regional national
        universities nationwide (横浜市立・名古屋市立・京都府立・兵庫県立・岐阜・三重・群馬・
        茨城・山口・愛媛・徳島・山形) + wire all 12 parent university hubs.
Idempotent: running twice produces 0 diffs.
"""
import json
import pathlib
import re
from urllib.parse import quote

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

GA4_SNIPPET = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-QBX05P7M5T"></script>'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    'gtag("js",new Date());gtag("config","G-QBX05P7M5T");</script>'
)

CWV_STYLE = (
    '<style data-gemini-cwv="23">@media screen{'
    'main section:nth-of-type(n+3){content-visibility:auto;contain-intrinsic-size:auto 600px;}'
    '}</style>'
)

NEW_12_PAGES = [
    ("yokohama-shiritsu-eigo", "横浜市立大学", "/specialty/yokohama-shiritsu/", "国際教養・国際商・データサイエンス・医学部の二次英語（長文読解・自由英作文）"),
    ("nagoya-shiritsu-eigo", "名古屋市立大学", "/specialty/nagoya-shiritsu/", "医・薬・経済・人文社会・データサイエンス学部の二次英語（長文精読・和訳・英作文）"),
    ("kyoto-furitsu-eigo", "京都府立大学", "/specialty/kyoto-furitsu/", "文・公共政策・生命環境学部の二次英語（長文読解・和訳・英作文の記述攻略）"),
    ("hyogo-kenritsu-eigo", "兵庫県立大学", "/specialty/hyogo-kenritsu-daigaku/", "国際商経・社会情報科学・工・理・看護学部の二次英語（長文・和訳・英作文）"),
    ("gifu-eigo", "岐阜大学", "/specialty/gifu/", "医・教育・地域科学・工・応用生物科学部の二次英語（長文読解・和訳・英作文）"),
    ("mie-eigo", "三重大学", "/specialty/mie/", "医・人文・教育・工・生物資源学部の二次英語（長文精読・内容説明・英作文）"),
    ("gunma-eigo", "群馬大学", "/specialty/gunma/", "医・共同教育・情報・理工学部の二次英語（長文読解・和訳・自由英作文）"),
    ("ibaraki-eigo", "茨城大学", "/specialty/ibaraki/", "人文社会・教育・理・工・農学部の二次英語（長文読解・和訳・英作文）"),
    ("yamaguchi-eigo", "山口大学", "/specialty/yamaguchi/", "医・人文・教育・経済・国際総合科学・理・工学部の二次英語（長文・和訳・英作文）"),
    ("ehime-eigo", "愛媛大学", "/specialty/ehime/", "医・法文・教育・社会共創・理・工・農学部の二次英語（長文精読・英作文）"),
    ("tokushima-eigo", "徳島大学", "/specialty/tokushima/", "医・歯・薬・総合科学・理工・生物資源産業学部の二次英語（長文・和訳・英作文）"),
    ("yamagata-eigo", "山形大学", "/specialty/yamagata/", "医・人文社会・地域教育文化・理・工・農学部の二次英語（長文精読・英作文）"),
]


def step23a_homepage_flagship_hubs() -> int:
    fp = ROOT / "index.html"
    html = fp.read_text(encoding="utf-8")
    marker = "<!-- gemini-step23-home-hubs:start -->"
    if marker in html:
        return 0
    block = (
        f"\n{marker}\n"
        '<section class="card" data-gemini-step="23-home" style="margin:2rem 0;padding:1.4rem;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc;">'
        '<h2 style="font-size:1.2rem;margin:0 0 .6rem;">目的・入試方式別の主要対策ハブ</h2>'
        '<p style="margin:0 0 .9rem;line-height:1.75;">共通テスト全科目から国公立二次記述、不登校・大人の学び直し、全国エリア別オンライン個別指導まで、主要ガイドへすぐ移動できます。</p>'
        '<ul style="margin:0;padding-left:1.2rem;line-height:1.95;columns:2;column-gap:1.5rem;">'
        '<li><a href="/kyotsu/">共通テスト全12科目対策ハブ（英数国社・理科基礎・情報I）</a></li>'
        '<li><a href="/kokuritsu-koryaku/">国公立二次試験・記述対策ハブ（旧帝大・地方国公立）</a></li>'
        '<li><a href="/kijutsu/">記述・論述・小論文添削の進め方ガイド</a></li>'
        '<li><a href="/suisen/">総合型選抜・学校推薦型選抜対策ハブ</a></li>'
        '<li><a href="/manabinaoshi/">大人の学び直し・社会人再受験・高卒認定 総合ハブ</a></li>'
        '<li><a href="/kousotsu-nintei/">高卒認定試験対策ハブ（科目免除・大学進学）</a></li>'
        '<li><a href="/juku/toriaezu-juku/">とりあえず塾に入る前に確認したいチェックリスト</a></li>'
        '<li><a href="/area/">全国47都道府県エリア別 オンライン個別指導ガイド</a></li>'
        '</ul>'
        '</section>\n<!-- gemini-step23-home-hubs:end -->\n'
    )
    idx = html.rfind("</main>")
    if idx == -1:
        return 0
    fp.write_text(html[:idx] + block + html[idx:], encoding="utf-8")
    return 1


def step23b_cwv_heavy_pages() -> int:
    updated = 0
    for p in ROOT.rglob("*.html"):
        if p.stat().st_size <= 100000:
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if "content-visibility" in txt:
            continue
        idx = txt.find("</head>")
        if idx == -1:
            continue
        p.write_text(txt[:idx] + CWV_STYLE + txt[idx:], encoding="utf-8")
        updated += 1
    return updated


def load_template_parts():
    tpl = (SPEC / "todai-kokugo" / "index.html").read_text(encoding="utf-8")
    css_links = "".join(re.findall(r'<link[^>]+rel="stylesheet"[^>]*>', tpl))
    header_html = re.search(r"<header>.*?</header>", tpl, re.S).group(0)
    footer_html = re.search(r"<footer>.*?</footer>", tpl, re.S).group(0)
    ld_m = re.search(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', tpl, re.S)
    tpl_graph = json.loads(ld_m.group(1)).get("@graph", [])
    core_nodes = [
        n for n in tpl_graph
        if isinstance(n, dict) and n.get("@id") in (
            "https://kurodaschool.jp/#website",
            "https://kurodaschool.jp/#organization",
            "https://kurodaschool.jp/#teacher",
        )
    ]
    return css_links, header_html, footer_html, core_nodes


def step23c_create_12_univ_pages_and_wire_parents() -> tuple:
    css_links, header_html, footer_html, core_nodes = load_template_parts()
    created = 0
    wired = 0

    for slug, univ, hub_url, focus_desc in NEW_12_PAGES:
        out_dir = SPEC / slug
        out_fp = out_dir / "index.html"
        page_url_path = f"/specialty/{slug}/"
        full_url = f"https://kurodaschool.jp{page_url_path}"

        if not out_fp.exists():
            out_dir.mkdir(parents=True, exist_ok=True)
            title = f"{univ}の英語対策｜長文読解・和訳・英作文の二次記述攻略｜黒田塾"
            h1 = f"{univ}の英語対策｜長文精読・和訳・英作文で合格点を取る添削手順"
            desc = f"{univ}の二次英語対策ガイド。{focus_desc}に向けて、東大教育学部卒の代表・黒田清友が全国オンラインで1対1添削・学習計画管理を行います。"
            lead = f"{univ}の二次英語（{focus_desc}）は、標準〜やや長めの英文を正確に読み解き、減点の少ない和訳・内容説明・英作文に仕上げる力が合否を分けます。黒田塾では全国オンラインで1答案ごとに1対1添削を行います。"
            faqs = [
                (f"{univ}の英作文や和訳だけ単発で添削してもらえますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
                (f"{univ}の二次試験の理科も指導してもらえますか？", "黒田塾は英語・数学・国語・社会・小論文・面接と共通テスト基礎理科に対応しており、大学二次試験の理科は対象外です。"),
                ("入塾金や季節講習の追加費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランから選べます。"),
            ]
            crumbs = [
                ("黒田塾", "/"),
                ("志望校別対策", "/specialty/"),
                (univ, hub_url),
                (f"{univ}の英語対策", page_url_path),
            ]
            graph = list(core_nodes) + [
                {
                    "@type": "BreadcrumbList",
                    "@id": f"{full_url}#breadcrumb",
                    "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"https://kurodaschool.jp{u}"}
                        for i, (n, u) in enumerate(crumbs)
                    ],
                },
                {
                    "@type": "Article",
                    "@id": f"{full_url}#article",
                    "headline": h1,
                    "description": desc,
                    "url": full_url,
                    "datePublished": TODAY,
                    "dateModified": TODAY,
                    "author": {"@id": "https://kurodaschool.jp/#teacher"},
                    "publisher": {"@id": "https://kurodaschool.jp/#organization"},
                },
                {
                    "@type": "FAQPage",
                    "@id": f"{full_url}#faq",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in faqs
                    ],
                },
            ]
            ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
            crumb_nav = " &rsaquo; ".join(
                f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else f"<span>{n}</span>"
                for i, (n, u) in enumerate(crumbs)
            )
            faq_html = "".join(
                f'<details style="margin:.6rem 0;padding:.75rem 1rem;border:1px solid #e2e8f0;border-radius:8px;background:#fff;">'
                f'<summary style="font-weight:700;cursor:pointer;">{q}</summary>'
                f'<p style="margin:.5rem 0 0;">{a}</p></details>'
                for q, a in faqs
            )
            line_msg = f"「{univ}の英語対策」を読みました。{univ}の対策方針と勉強計画について45分無料相談を希望します。"
            line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
            html = (
                f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
                f'<meta name="viewport" content="width=device-width,initial-scale=1">'
                f"<title>{title}</title>"
                f'<meta name="description" content="{desc}">'
                f'<link rel="canonical" href="{full_url}">'
                f'<meta property="og:title" content="{title}">'
                f'<meta property="og:description" content="{desc}">'
                f'<meta property="og:url" content="{full_url}">'
                f'<meta property="og:type" content="article">'
                f'<meta property="og:site_name" content="黒田塾">'
                f'<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'
                f'<meta property="og:image" content="https://kurodaschool.jp/og/university-exam.png">'
                f'<meta name="twitter:card" content="summary_large_image">'
                f'<meta name="last-modified" content="{TODAY}">'
                f"{css_links}{GA4_SNIPPET}"
                f'<script type="application/ld+json">{ld_json}</script>'
                f'</head><body>{header_html}<main class="wrap" style="max-width:860px;margin:0 auto;padding:1.5rem 1rem 3rem;">'
                f'<nav aria-label="パンくずリスト" style="font-size:.85rem;color:#64748b;margin-bottom:1rem;">{crumb_nav}</nav>'
                f"<h1>{h1}</h1>"
                f'<p style="font-size:1.02rem;line-height:1.8;margin:1rem 0 1.5rem;">{lead}</p>'
                f'<section style="margin:1.75rem 0;"><h2>{univ}英語で合格点を取る3つの手順</h2>'
                f'<div style="margin:1rem 0;padding:1rem;border-left:4px solid #0f172a;background:#f8fafc;">'
                f'<h3 style="margin:0 0 .4rem;font-size:1.05rem;">1. 長文読解・下線部和訳の構文精度を固める</h3>'
                f'<p style="margin:0;line-height:1.75;">段落ごとの論理展開と修飾関係を正確に押さえ、直訳調の減点を防ぐ自然な日本語答案を過去問添削で仕上げます。</p></div>'
                f'<div style="margin:1rem 0;padding:1rem;border-left:4px solid #0f172a;background:#f8fafc;">'
                f'<h3 style="margin:0 0 .4rem;font-size:1.05rem;">2. 和文英訳・自由英作文の減点ゼロ習慣</h3>'
                f'<p style="margin:0;line-height:1.75;">平易で正確な英語構文へ言い換える技術と、時制・冠詞・語法のミスを潰す見直しチェックリストを週次で定着させます。</p></div>'
                f'<div style="margin:1rem 0;padding:1rem;border-left:4px solid #0f172a;background:#f8fafc;">'
                f'<h3 style="margin:0 0 .4rem;font-size:1.05rem;">3. 共通テスト配点と志望学部から逆算した時間設計</h3>'
                f'<p style="margin:0;line-height:1.75;">学部ごとの共テ・二次比率に合わせて英語の目標得点率を決め、無理のない週次計画で伴走します（大学二次試験の理科は対象外）。</p></div>'
                f"</section>"
                f'<section style="margin:1.75rem 0;"><h2>関連ガイド・無料ツール</h2><ul style="line-height:1.9;">'
                f'<li><a href="{hub_url}">{univ}の受験対策ハブに戻る</a></li>'
                f'<li><a href="/kokuritsu-koryaku/">国公立二次試験・記述対策ハブ</a></li>'
                f'<li><a href="/kyotsu/">共通テスト全12科目対策ハブ</a></li>'
                f'<li><a href="/data/kyotsu-heikinten/">共通テスト平均点・目標点データ</a></li>'
                f'<li><a href="/tools/benkyo-keikaku/">無料・志望校別 勉強計画自動生成ツール</a></li>'
                f'<li><a href="/daigaku-juken/sankosho-route/level-betsu/">レベル別 参考書ルート一覧</a></li>'
                f"</ul></section>"
                f'<section style="margin:2rem 0;"><h2>よくある質問</h2>{faq_html}</section>'
                f'<section class="card" data-gemini-step="23" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
                f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">45分無料相談・学習計画づくり（公式LINE）</h2>'
                f'<p style="margin:0 0 .8rem;">{univ}の志望学部の配点と現在の模試結果をもとに、東大教育学部卒の代表・黒田清友が1対1で対策方針を整理します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
                f'<p style="margin:0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
                f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
                f"</section></main>{footer_html}</body></html>"
            )
            out_fp.write_text(html, encoding="utf-8")
            created += 1

        # Wire parent hub
        parent_fp = ROOT / hub_url.strip("/") / "index.html"
        if parent_fp.is_file():
            ptxt = parent_fp.read_text(encoding="utf-8")
            pmarker = "<!-- gemini-step23-univ:start -->"
            if pmarker not in ptxt:
                pidx = ptxt.rfind("</main>")
                if pidx != -1:
                    pblock = (
                        f"\n{pmarker}\n"
                        '<section class="card" data-gemini-step="23-univ" style="margin:1.75rem 0;padding:1.15rem;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc;">'
                        '<h2 style="font-size:1.1rem;margin:0 0 .5rem;">二次試験 科目別対策ページ</h2>'
                        f'<ul style="margin:0;padding-left:1.2rem;line-height:1.85;"><li><a href="{page_url_path}">{univ}の英語対策（長文読解・和訳・英作文）</a></li></ul>'
                        '</section>\n<!-- gemini-step23-univ:end -->\n'
                    )
                    parent_fp.write_text(ptxt[:pidx] + pblock + ptxt[pidx:], encoding="utf-8")
                    wired += 1

    return created, wired


def main():
    h = step23a_homepage_flagship_hubs()
    c = step23b_cwv_heavy_pages()
    cr, wr = step23c_create_12_univ_pages_and_wire_parents()
    print(f"Step 23 complete: homepage_wired={h}, cwv_heavy_updated={c}, univ_pages_created={cr}, parent_hubs_wired={wr}")


if __name__ == "__main__":
    main()
