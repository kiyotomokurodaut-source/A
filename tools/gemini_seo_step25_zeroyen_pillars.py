#!/usr/bin/env python3
"""
Step 25 (ゼロ円SEO実行基盤：/specialty/sokei-juku/・/nijishiken/・/kyotsu/sokuho-2027/ 新設
＋早慶76ページ集約＋共食い301候補リスト自動抽出＋無料掲載・営業メールキット生成, idempotent):
- 25-A: Create /specialty/sokei-juku/ (早慶 塾 オンライン・個別・浪人・安い)
        and link all 76 waseda/keio/sokei pages in /specialty/ to /specialty/sokei-juku/.
- 25-B: Create /nijishiken/ (国公立2次試験対策・上位10校ハブ：東大・京大・一橋・東京科学・
        阪大・東北・名大・九大・北大・神戸) and link from / and /kokuritsu-koryaku/.
- 25-C: Create /kyotsu/sokuho-2027/ (2027年共通テスト 1/16・1/17 速報・講評・出願戦略の器)
        and link from / and /kyotsu/.
- 25-D: Generate CANNIBALIZATION_301_CANDIDATES.md (real scan of overlapping slugs/titles
        across all pages for GSC cross-check before editing _redirects)
        and ZERO_YEN_EXTERNAL_KIT.md (6 free listing templates + 3-line outreach emails + PR draft).
Idempotent: running twice produces 0 diffs.
"""
import json
import os
import pathlib
import re
from collections import defaultdict
from urllib.parse import quote

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

GA4_SNIPPET = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-QBX05P7M5T"></script>'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    'gtag("js",new Date());gtag("config","G-QBX05P7M5T");</script>'
)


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


def render_page(url_path, title, h1, desc, lead, crumbs, sections_html, faqs, line_msg, tpl_parts):
    css_links, header_html, footer_html, core_nodes = tpl_parts
    full_url = f"https://kurodaschool.jp{url_path}"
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
    line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
    return (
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
        f"{sections_html}"
        f'<section style="margin:2rem 0;"><h2>よくある質問</h2>{faq_html}</section>'
        f'<section class="card" data-gemini-step="25" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
        f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">45分無料相談・学習計画づくり（公式LINE）</h2>'
        f'<p style="margin:0 0 .8rem;">東大教育学部卒の代表・黒田清友が1対1で現状を整理します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
        f'<p style="margin:0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
        f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
        f"</section></main>{footer_html}</body></html>"
    )


def inject_before_main_end(fp: pathlib.Path, marker: str, block: str) -> bool:
    if not fp.is_file():
        return False
    txt = fp.read_text(encoding="utf-8")
    if marker in txt:
        return False
    idx = txt.rfind("</main>")
    if idx == -1:
        return False
    fp.write_text(txt[:idx] + block + txt[idx:], encoding="utf-8")
    return True


def step25a_sokei_juku(tpl_parts) -> tuple:
    out_dir = SPEC / "sokei-juku"
    out_fp = out_dir / "index.html"
    created = 0
    if not out_fp.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
        sections = """
<section style="margin:1.75rem 0;">
  <h2>早慶対策で「大手予備校」と「黒田塾の1対1オンライン個別指導」が違う点</h2>
  <p>早稲田・慶應は学部ごとに英語の設問形式、小論文の有無、日本史・世界史・数学の難度が大きく異なります。大手の一斉授業や季節講習の追加課金ではなく、志望学部の過去問から逆算して週次計画と答案添削を1対1で回すのが最短ルートです。</p>
  <ul style="line-height:1.9;">
    <li><strong>料金が明確で続けやすい（安い・追加課金なし）</strong>：入塾金0円・季節講習の別建て費用なし。面談のみ月20,000円（30分×4）〜面談＋授業週1回月55,000円（税込・月4セット）。12か月前払いで2か月分無料。</li>
    <li><strong>現役生・浪人生のどちらにも対応</strong>：宅浪・仮面浪人の生活リズム管理から、部活と両立する現役生の参考書ルート設計まで1対1で伴走します。</li>
    <li><strong>代表の黒田清友（東大教育学部卒）が直接担当</strong>：英語・数学・国語・社会・小論文・面接に対応（大学二次試験の理科は対象外）。早稲田・慶應をはじめ多数の合格実績があります。</li>
  </ul>
</section>
<section style="margin:1.75rem 0;">
  <h2>早稲田・慶應 学部別・科目別対策ページ</h2>
  <ul style="line-height:1.9;columns:2;column-gap:1.5rem;">
    <li><a href="/specialty/waseda/">早稲田大学 総合対策ハブ</a></li>
    <li><a href="/specialty/keio/">慶應義塾大学 総合対策ハブ</a></li>
    <li><a href="/online-juku/sokei/">早慶オンライン個別指導ガイド</a></li>
    <li><a href="/specialty/waseda-seikei/">早稲田 政治経済学部対策</a></li>
    <li><a href="/specialty/waseda-hogaku/">早稲田 法学部対策</a></li>
    <li><a href="/specialty/waseda-shogaku/">早稲田 商学部対策</a></li>
    <li><a href="/specialty/keio-hogaku/">慶應 法学部対策</a></li>
    <li><a href="/specialty/keio-keizai/">慶應 経済学部対策</a></li>
    <li><a href="/specialty/keio-shogaku/">慶應 商学部対策</a></li>
    <li><a href="/specialty/keio-shoronbun/">慶應 小論文対策</a></li>
    <li><a href="/tools/benkyo-keikaku/">無料・早慶向け勉強計画自動生成ツール</a></li>
    <li><a href="/daigaku-juken/sankosho-route/level-betsu/">レベル別 参考書ルート一覧</a></li>
  </ul>
</section>
"""
        faqs = [
            ("早慶志望の浪人生（宅浪）でも面談のみ月20,000円で利用できますか？", "はい、宅浪・仮面浪人の学習計画管理と過去問進捗確認に面談のみ月20,000円（30分×4）や授業付きプランを利用いただけます。"),
            ("慶應の小論文や早稲田の英語・社会だけ添削をお願いできますか？", "はい、単発添削（1答案3,000円）から継続プランまで志望学部の科目に合わせて対応します（大学二次試験の理科は対象外）。"),
            ("入塾金や夏期・冬期講習の追加費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ]
        html = render_page(
            "/specialty/sokei-juku/",
            "早慶 塾 オンライン個別指導｜浪人・安い料金で早稲田・慶應対策｜黒田塾",
            "早慶対策のオンライン個別指導塾｜現役・浪人・追加講習なしで早稲田・慶應合格へ",
            "早慶（早稲田・慶應）対策のオンライン個別指導塾なら黒田塾。入塾金0円・季節講習別建てなし、月20,000円〜の明朗料金で現役生・浪人生の学部別過去問・小論文・英数国社を1対1で指導します。",
            "「早慶対策の塾を探しているが、大手の高額な季節講習は避けたい」「宅浪・オンラインで志望学部に絞った個別指導を受けたい」という受験生向けに、黒田塾の早慶対策と学部別ガイドをまとめました。",
            [("黒田塾", "/"), ("志望校別対策", "/specialty/"), ("早慶対策のオンライン個別指導塾", "/specialty/sokei-juku/")],
            sections,
            faqs,
            "「早慶対策のオンライン個別指導塾」ページを見ました。早稲田・慶應の対策方針について45分無料相談を希望します。",
            tpl_parts,
        )
        out_fp.write_text(html, encoding="utf-8")
        created = 1

    # Wire all waseda / keio / sokei pages in /specialty/ -> /specialty/sokei-juku/
    wired = 0
    marker = "<!-- gemini-step25-sokei:start -->"
    for d in sorted(SPEC.iterdir()):
        if not d.is_dir() or d.name == "sokei-juku":
            continue
        if not any(d.name.startswith(p) for p in ("waseda", "keio", "sokei")):
            continue
        block = (
            f"\n{marker}\n"
            '<p data-gemini-step="25-sokei" style="margin:1.1rem 0;padding:.8rem 1rem;border-left:4px solid #0f172a;background:#f8fafc;font-size:.95rem;">'
            '早慶専門の個別指導・料金比較はこちら：<a href="/specialty/sokei-juku/">早慶 塾 オンライン個別指導（現役・浪人・入塾金0円）</a>'
            '</p>\n<!-- gemini-step25-sokei:end -->\n'
        )
        if inject_before_main_end(d / "index.html", marker, block):
            wired += 1

    # Unshadow /specialty/sokei-juku/ in public/_redirects if old r314 rule exists
    redir_fp = ROOT / "_redirects"
    if redir_fp.is_file():
        rlines = redir_fp.read_text(encoding="utf-8").splitlines()
        new_rlines = [ln for ln in rlines if not ln.strip().startswith("/specialty/sokei-juku")]
        if len(new_rlines) != len(rlines):
            redir_fp.write_text("\n".join(new_rlines) + "\n", encoding="utf-8")

    return created, wired


def step25b_nijishiken_hub(tpl_parts) -> tuple:
    out_dir = ROOT / "nijishiken"
    out_fp = out_dir / "index.html"
    created = 0
    if not out_fp.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
        sections = """
<section style="margin:1.75rem 0;">
  <h2>難関国公立 上位10大学の2次試験対策ハブ</h2>
  <p>国公立の2次試験は大学ごとに出題形式・字数制限・部分点のつき方が大きく異なります。志望大学の総合ハブと科目別記述対策へ直接移動できます。</p>
  <ul style="line-height:1.95;columns:2;column-gap:1.5rem;">
    <li><a href="/specialty/todai/">東京大学 2次試験対策</a>（<a href="/specialty/todai-eigo/">英語</a>・<a href="/specialty/todai-sugaku/">数学</a>・<a href="/specialty/todai-kokugo/">国語</a>・<a href="/specialty/todai-shakai/">社会</a>）</li>
    <li><a href="/specialty/kyodai/">京都大学 2次試験対策</a>（<a href="/specialty/kyodai-eigo/">英語</a>・<a href="/specialty/kyodai-sugaku/">数学</a>・<a href="/specialty/kyodai-kokugo/">国語</a>・<a href="/specialty/kyodai-shakai/">社会</a>）</li>
    <li><a href="/specialty/hitotsubashi/">一橋大学 2次試験対策</a>（<a href="/specialty/hitotsubashi-shakai/">社会</a>・<a href="/specialty/hitotsubashi-shogaku-sugaku/">商学数学</a>）</li>
    <li><a href="/specialty/tokyo-kagaku/">東京科学大学 2次試験対策</a>（<a href="/specialty/tokyo-kagaku-rigakuin/">理学院</a>・<a href="/specialty/tokyo-kagaku-kogakuin/">工学院</a>・<a href="/specialty/tokyo-kagaku-igaku/">医学部</a>）</li>
    <li><a href="/specialty/osaka/">大阪大学 2次試験対策</a>（<a href="/specialty/osaka-eigo/">英語</a>・<a href="/specialty/osaka-ko-sugaku/">工学部数学</a>）</li>
    <li><a href="/specialty/tohoku/">東北大学 2次試験対策</a>（<a href="/specialty/tohoku-eigo/">英語</a>）</li>
    <li><a href="/specialty/nagoya/">名古屋大学 2次試験対策</a>（<a href="/specialty/nagoya-sugaku/">数学</a>・<a href="/specialty/nagoya-igaku-eigo/">医学部英語</a>）</li>
    <li><a href="/specialty/kyushu/">九州大学 2次試験対策</a>（<a href="/specialty/kyushu-eigo/">英語</a>）</li>
    <li><a href="/specialty/hokudai/">北海道大学 2次試験対策</a>（<a href="/specialty/hokudai-sugaku/">数学</a>）</li>
    <li><a href="/specialty/kobe/">神戸大学 2次試験対策</a>（<a href="/specialty/kobe-eigo/">英語</a>・<a href="/specialty/kobe-sugaku/">数学</a>・<a href="/specialty/kobe-kokugo/">国語</a>）</li>
  </ul>
  <p style="font-size:.9rem;color:#475569;margin-top:.75rem;">※黒田塾の指導科目は英語・数学・国語・社会・小論文・面接および共通テスト基礎理科までです（大学二次試験の理科は対象外）。</p>
</section>
<section style="margin:1.75rem 0;">
  <h2>2次試験の記述力を伸ばす関連ガイド・無料ツール</h2>
  <ul style="line-height:1.9;">
    <li><a href="/kokuritsu-koryaku/">国公立 2次試験対策（大学別・科目別攻略一覧）</a></li>
    <li><a href="/kijutsu/">記述・論述・小論文添削の進め方ガイド</a></li>
    <li><a href="/kyotsu/">共通テスト全科目対策ハブ（英数国社・理科・情報I）</a></li>
    <li><a href="/kyotsu/sokuho-2027/">2027年共通テスト速報・講評と自己採点後の出願戦略</a></li>
    <li><a href="/tools/benkyo-keikaku/">無料・志望校別 勉強計画自動生成ツール</a></li>
  </ul>
</section>
"""
        faqs = [
            ("2次試験の過去問添削だけ単発でお願いできますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("共通テストの自己採点後から2次試験直前までの短期対策も相談できますか？", "はい、自己採点結果と2次配点比率から逆算した直前40日の優先計画を45分無料面談で整理します。"),
            ("大学2次試験の理科（物理・化学・生物）も対応していますか？", "大学2次試験の理科は対象外です。英語・数学（数Ⅲ含む）・国語・社会・小論文・面接を1対1で指導します。"),
        ]
        html = render_page(
            "/nijishiken/",
            "2次試験対策｜国公立上位10大学の記述・論述攻略ハブ｜黒田塾",
            "国公立 2次試験対策ハブ｜東大・京大・一橋・東京科学・旧帝大・神戸大の記述攻略",
            "国公立大学の2次試験対策総合ハブ。東大・京大・一橋・東京科学・阪大・東北・名大・九大・北大・神戸大の英語・数学・国語・社会の記述答案添削と勉強法をまとめています。",
            "国公立2次試験は「解ける」だけでなく「採点者に伝わる記述答案を書く」ことで合否が決まります。上位10大学別の対策ページと添削手順をまとめました。",
            [("黒田塾", "/"), ("2次試験対策", "/nijishiken/")],
            sections,
            faqs,
            "「国公立 2次試験対策ハブ」を読みました。志望校の2次記述対策について45分無料相談を希望します。",
            tpl_parts,
        )
        out_fp.write_text(html, encoding="utf-8")
        created = 1

    links_added = 0
    for target_rel in ("index.html", "kokuritsu-koryaku/index.html"):
        marker = "<!-- gemini-step25-niji:start -->"
        block = (
            f"\n{marker}\n"
            '<p data-gemini-step="25-niji" style="margin:1.1rem 0;padding:.8rem 1rem;border-left:4px solid #0f172a;background:#f8fafc;font-size:.95rem;">'
            '注目特集：<a href="/nijishiken/">国公立 2次試験対策（上位10大学 記述・論述ハブ）</a> ｜ '
            '<a href="/kyotsu/sokuho-2027/">2027年共通テスト速報・講評と出願戦略</a> ｜ '
            '<a href="/specialty/sokei-juku/">早慶対策オンライン個別指導塾</a>'
            '</p>\n<!-- gemini-step25-niji:end -->\n'
        )
        if inject_before_main_end(ROOT / target_rel, marker, block):
            links_added += 1

    return created, links_added


def step25c_sokuho_2027(tpl_parts) -> tuple:
    out_dir = ROOT / "kyotsu" / "sokuho-2027"
    out_fp = out_dir / "index.html"
    created = 0
    if not out_fp.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
        sections = """
<section style="margin:1.75rem 0;">
  <h2>2027年共通テスト（1/16・1/17）試験当日の講評・難易度更新予定</h2>
  <p>本ページは2027年大学入学共通テスト（2027年1月16日・17日実施）の科目別難易度講評・出題傾向の変化・自己採点後の国公立出願および私大共テ利用戦略をまとめる専用ページです。試験当日は各科目終了後、順次講評を追記します。</p>
  <ul style="line-height:1.9;">
    <li><strong>1日目（1/16）更新予定</strong>：地理歴史・公民（<a href="/kyotsu/nihonshi/">日本史</a>・<a href="/kyotsu/sekaishi/">世界史</a>・<a href="/kyotsu/chiri/">地理</a>・<a href="/kyotsu/gendai-shakai/">公共・現代社会</a>・<a href="/kyotsu/rinri/">倫理</a>・<a href="/kyotsu/seikei/">政経</a>）、国語（<a href="/kyotsu/gendaibun/">現代文</a>・<a href="/kyotsu/kobun/">古文</a>・<a href="/kyotsu/kanbun/">漢文</a>）、英語（<a href="/kyotsu/eigo-reading/">リーディング</a>・<a href="/kyotsu/eigo-listening/">リスニング</a>）</li>
    <li><strong>2日目（1/17）更新予定</strong>：理科（<a href="/kyotsu/butsuri-kiso/">物理基礎</a>・<a href="/kyotsu/kagaku-kiso/">化学基礎</a>・<a href="/kyotsu/seibutsu-kiso/">生物基礎</a>・<a href="/kyotsu/chigaku-kiso/">地学基礎</a>・<a href="/kyotsu/butsuri/">物理</a>・<a href="/kyotsu/kagaku/">化学</a>・<a href="/kyotsu/seibutsu/">生物</a>・<a href="/kyotsu/chigaku/">地学</a>）、<a href="/kyotsu/suugaku/">数学（ⅠA・ⅡBC）</a>、<a href="/kyotsu/joho/">情報I</a></li>
  </ul>
</section>
<section style="margin:1.75rem 0;">
  <h2>自己採点後にすぐやるべき3ステップ（出願・2次切替）</h2>
  <ol style="line-height:1.9;">
    <li><strong>傾斜配点で志望校の持ち点を計算する</strong>：素点合計ではなく、志望大学の共通テスト圧縮・傾斜配点で判定を確認します（<a href="/data/kyotsu-heikinten/">共通テスト平均点・目標点データ</a>）。</li>
    <li><strong>国公立の前期・後期出願と私大共テ利用を確定する</strong>：2次逆転が可能な配点比率か、足切りラインに余裕があるかを客観データで判断します。</li>
    <li><strong>1/18から即座に2次試験・私大過去問モードへ切り替える</strong>：<a href="/nijishiken/">国公立 2次試験対策ハブ</a>・<a href="/specialty/sokei-juku/">早慶対策</a>・<a href="/tools/benkyo-keikaku/">無料勉強計画ツール</a>を活用し、残り40日の学習配分を固定します。</li>
  </ol>
</section>
"""
        faqs = [
            ("共通テストの自己採点結果をもとに国公立の出願校相談はできますか？", "はい、公式LINE（@670gzfpd）から45分無料面談をご予約いただければ、傾斜配点と2次配点比率を踏まえて出願と直前計画を整理します。"),
            ("試験当日の講評はどの科目が更新されますか？", "英語・数学・国語・社会・理科基礎・情報Iを中心に、全体の難易度感と2次試験への切替ポイントを順次更新します。"),
            ("直前期の単発添削（1答案3,000円）だけでも利用できますか？", "はい、共通テスト後から2次試験直前までの単発添削・スポット相談（60分12,000円）のみの利用も歓迎しています。"),
        ]
        html = render_page(
            "/kyotsu/sokuho-2027/",
            "2027年共通テスト速報・講評｜難易度・平均点予想と出願戦略｜黒田塾",
            "2027年共通テスト速報・科目別講評｜難易度変化と自己採点後の出願・2次切替戦略",
            "2027年大学入学共通テスト（1/16・1/17）の科目別難易度講評・出題傾向速報と、自己採点後の国公立出願・2次試験切替戦略をまとめた特設ページです。",
            "2027年共通テストの科目別講評と、自己採点後に迷わず出願・2次試験対策へ切り替えるための判断手順をまとめています。",
            [("黒田塾", "/"), ("共通テスト対策", "/kyotsu/"), ("2027年共通テスト速報・講評", "/kyotsu/sokuho-2027/")],
            sections,
            faqs,
            "「2027年共通テスト速報・講評」を見ました。自己採点後の出願・2次試験対策について45分無料相談を希望します。",
            tpl_parts,
        )
        out_fp.write_text(html, encoding="utf-8")
        created = 1

    kyotsu_wired = 0
    marker = "<!-- gemini-step25-sokuho:start -->"
    block = (
        f"\n{marker}\n"
        '<p data-gemini-step="25-sokuho" style="margin:1.1rem 0;padding:.8rem 1rem;border-left:4px solid #0f172a;background:#f8fafc;font-size:.95rem;">'
        '特設ページ：<a href="/kyotsu/sokuho-2027/">2027年共通テスト速報・講評（難易度・平均点予想と自己採点後の出願戦略）</a>'
        '</p>\n<!-- gemini-step25-sokuho:end -->\n'
    )
    if inject_before_main_end(ROOT / "kyotsu/index.html", marker, block):
        kyotsu_wired = 1
    return created, kyotsu_wired


def step25d_generate_reports() -> int:
    # 1. Cannibalization 301 candidates scan
    by_norm_key = defaultdict(list)
    for p in ROOT.rglob("index.html"):
        rel = str(p.relative_to(ROOT)).replace(os.sep, "/")
        url = "/" if rel == "index.html" else "/" + rel[:-len("index.html")]
        slug = url.strip("/").split("/")[-1] if url != "/" else "home"
        txt = p.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>(.*?)</title>", txt, re.S)
        title = m.group(1).strip() if m else ""
        # Normalize common overlap keys (e.g. same leaf slug across different top directories)
        if slug and slug not in ("home", "index", "eigo", "sugaku", "kokugo", "rika", "shakai", "suisen"):
            by_norm_key[slug].append((url, title))

    overlaps = [(k, v) for k, v in sorted(by_norm_key.items()) if len(v) >= 2]
    lines = [
        "# 共食い（カニバリゼーション）301統合 候補リスト（自動抽出）",
        "",
        f"抽出日: {TODAY} / 対象: サイト全HTMLページ",
        "",
        "## 重要ルール（実行前チェック）",
        "- **GSC（Search Console）で直近90日のクリック・表示回数を確認するまで一括301統合を実行しないこと。**",
        "- 同一テーマで複数URLが存在するグループのうち、**クリック・表示・被リンクが強い方を「正本（残すURL）」**とし、弱い方を `public/_redirects` に `301` 統合する。",
        "- 意図が異なるページ（例：`/juku/shakaijin/` と `/online-juku/shakaijin/` のように検索意図が分かれる場合）は統合せず、相互リンクとtitle差別化で棲み分ける。",
        "",
        f"## 同一スラッグ重複グループ（{len(overlaps)} グループ検出）",
        "",
    ]
    for slug, items in overlaps[:120]:
        lines.append(f"### `{slug}` ({len(items)} URLs)")
        for u, t in items:
            lines.append(f"- `{u}` — {t}")
        lines.append("")

    pathlib.Path("CANNIBALIZATION_301_CANDIDATES.md").write_text("\n".join(lines), encoding="utf-8")

    # 2. Zero-yen external outreach & free listing kit
    kit = """# ゼロ円SEO 外部施策キット（無料掲載6サイト・被リンク営業メール・無料PR・安全発信ガイド）

## 1. 塾比較サイト 無料掲載申請テキスト（6サイト共通ベース）
対象：塾シル / アメ塾 / 塾選（bestjuku） / studychain / ダイヤモンド教育ラボ / 口コミコム
※有料プラン・上位表示課金は断り、**無料掲載枠のみ**を利用する。

- **塾名**：黒田塾（オンライン個別指導）
- **キャッチコピー**：大手より、親身に寄り添う個人塾。東大教育学部卒の代表が学習計画から授業・添削まで一貫担当
- **代表・講師**：黒田清友（東京大学文科二類入学・東京大学教育学部2026年3月卒業）
- **対象**：小学生（中学受験）・中学生（高校受験）・高校生・既卒生・社会人再受験・高卒認定・不登校からの学習再開（学習支援・個別指導の範囲）
- **指導形態**：全国47都道府県オンライン個別指導（東京都内は対面・出講も応相談）
- **対応科目**：英語・数学（算数）・国語・社会・小論文・面接／理科は中学受験・高校受験・大学受験基礎科目まで（※大学二次試験の理科は対象外）
- **料金（税込・月4セット）**：
  - 入塾金：0円／季節講習の別建て費用：なし（市販教材費のみ実費）
  - 面談のみ（30分×4）：月額20,000円
  - 授業のみ週1回（60分×4）：月額40,000円
  - 面談＋授業：週1回 月額55,000円／週2回 月額90,000円／週3回 月額120,000円
  - 12か月前払いで2か月分無料／単発添削1答案3,000円・体験授業60分3,000円・45分無料面談0円
- **実績**：累計指導人数50人以上（東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数）
- **公式URL**：`https://kurodaschool.jp/`
- **問い合わせ**：公式LINE `@670gzfpd`（`https://lin.ee/VKV65IQ`）／電話 `090-8473-2403`

## 2. 無料被リンク営業メール（3行テンプレート・1日20通目安）
件名：【無料データ・ツール共有】大学受験の勉強計画ツール・共通テスト平均点DBのご案内（黒田塾）

〇〇様（サイト名／編集部ご担当者様）
東大教育学部卒の代表が運営するオンライン個別指導「黒田塾」の黒田と申します。
受験生向けに無料の「勉強計画自動生成ツール（https://kurodaschool.jp/tools/benkyo-keikaku/）」と「共通テスト平均点・目標点DB（https://kurodaschool.jp/data/kyotsu-heikinten/）」を広告・登録不要で公開しております。
貴サイトの受験記事の参考リンクとしてお役立ていただけそうでしたら、ぜひ自由にご紹介いただけますと幸いです。

## 3. 無料プレスリリース案（Dream News / ValuePress 無料枠・1/16公開用）
タイトル：2027年大学入学共通テスト（1/16・17）科目別難易度講評・自己採点後の出願戦略ガイドを無料公開｜オンライン個別指導「黒田塾」
URL：`https://kurodaschool.jp/kyotsu/sokuho-2027/`
ポイント：登録不要・無料で読める講評ページと、共通テスト全科目対策・無料勉強計画ツールをセットで紹介。

## 4. 安全・規約準拠の発信運用ルール（リスク回避）
- **Yahoo!知恵袋の複数アカウント自演・Wikipediaの本人／関係者作成は非推奨**（利用規約違反・景表法ステマ規制・WP:COI削除記録のリスクが高いため）。
- **推奨する無料発信**：note（サイト記事の要約＋実体験の深掘り→末尾に該当URL）、X・YouTubeショート（共通テスト1分解説・合格最低点データ図解）、公式1アカウントでの誠実なQ&A回答、既存生徒・LINE相談者への正規の口コミ依頼。
"""
    pathlib.Path("ZERO_YEN_EXTERNAL_KIT.md").write_text(kit, encoding="utf-8")
    return len(overlaps)


def main():
    tpl_parts = load_template_parts()
    c_sokei, w_sokei = step25a_sokei_juku(tpl_parts)
    c_niji, w_niji = step25b_nijishiken_hub(tpl_parts)
    c_sokuho, w_sokuho = step25c_sokuho_2027(tpl_parts)
    overlaps = step25d_generate_reports()
    print(
        f"Step 25 complete: sokei_juku_created={c_sokei}, sokei_pages_wired={w_sokei}, "
        f"nijishiken_created={c_niji}, niji_hubs_wired={w_niji}, "
        f"sokuho2027_created={c_sokuho}, kyotsu_wired={w_sokuho}, cannibal_groups={overlaps}"
    )


if __name__ == "__main__":
    main()
