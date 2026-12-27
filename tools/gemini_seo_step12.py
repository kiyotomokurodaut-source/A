#!/usr/bin/env python3
"""Step 1 + Step 2 (idempotent):
1. Fix build.py --check 28 failures:
   - Add missing meta robots, last-modified, og/twitter/canonical, JSON-LD (#website/#organization/#teacher),
     and official LINE consultation CTA to the 4 newly added pages.
   - Compact duplicate /site-map/ summary lines in build.py's llms.txt Optional section so llms.txt stays under 50KB.
2. Remove AI-targeted meta-declarations on the 5 core pages (/, /about/, /faq/, /online-juku/, /pricing/)
   while preserving the structured summary table and .s58-island conclusion.
3. Naturalize raw machine labels (定義：/データ：/手順：/比較：/主張：) across 352 pages
   while preserving data-cite="..." attributes.
"""
import json
import pathlib
import re

ROOT = pathlib.Path("public")
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-27"


def load_canonical_graph_nodes() -> list[dict]:
    """Load exact canonical #website, #organization, #teacher JSON-LD nodes from an existing verified page."""
    ref = (ROOT / "data/kyotsu-test-2027/index.html").read_text(encoding="utf-8")
    nodes = []
    wanted = {f"{SITE}/#website", f"{SITE}/#organization", f"{SITE}/#teacher"}
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', ref, re.S):
        obj = json.loads(m)
        for node in obj.get("@graph", []):
            if node.get("@id") in wanted:
                nodes.append(node)
    assert len(nodes) == 3, f"Expected 3 canonical nodes, got {len(nodes)}"
    return nodes


def fix_four_new_pages(canonical_nodes: list[dict]) -> list[str]:
    targets = [
        (
            "daigaku-juken/sankosho-route/level-betsu/index.html",
            "/daigaku-juken/sankosho-route/level-betsu/",
            "website",
            "志望校別参考書ルート",
            "sankosho-route-level-betsu",
            True,  # needs og/twitter/canonical too
        ),
        (
            "data/kyotsu-heikinten/index.html",
            "/data/kyotsu-heikinten/",
            "website",
            "共通テスト平均点",
            "data-kyotsu-heikinten",
            False,
        ),
        (
            "study-guides/heijitsu-2jikan-keikaku/index.html",
            "/study-guides/heijitsu-2jikan-keikaku/",
            "article",
            "平日2時間の勉強計画",
            "guide-heijitsu-2jikan",
            False,
        ),
        (
            "tools/benkyo-keikaku/index.html",
            "/tools/benkyo-keikaku/",
            "website",
            "勉強計画表の作成",
            "tools-benkyo-keikaku",
            False,
        ),
    ]
    changed = []
    for rel_file, path_url, og_type, label, cta_id, needs_og in targets:
        fp = ROOT / rel_file
        orig = fp.read_text(encoding="utf-8")
        txt = orig

        title_m = re.search(r"<title>(.*?)</title>", txt, re.S)
        desc_m = re.search(r'<meta name="description" content="([^"]*)"', txt)
        title = title_m.group(1).strip() if title_m else "黒田塾"
        desc = desc_m.group(1).strip() if desc_m else ""

        # 1. Insert missing meta tags right after <meta name="description" ...>
        meta_additions = []
        if 'name="robots"' not in txt:
            meta_additions.append(
                '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'
            )
        if 'name="last-modified"' not in txt:
            meta_additions.append(f'<meta name="last-modified" content="{TODAY}">')
        if needs_og:
            if 'rel="canonical"' not in txt:
                meta_additions.append(f'<link rel="canonical" href="{SITE}{path_url}">')
            if 'property="og:image"' not in txt:
                meta_additions.append(
                    f'<meta property="og:site_name" content="黒田塾">'
                    f'<meta property="og:locale" content="ja_JP">'
                    f'<meta property="og:type" content="{og_type}">'
                    f'<meta property="og:title" content="{title}">'
                    f'<meta property="og:description" content="{desc}">'
                    f'<meta property="og:url" content="{SITE}{path_url}">'
                    f'<meta property="og:image" content="{SITE}/og-card.png">'
                )
            if 'name="twitter:card"' not in txt:
                meta_additions.append(
                    f'<meta name="twitter:card" content="summary_large_image">'
                    f'<meta name="twitter:title" content="{title}">'
                    f'<meta name="twitter:description" content="{desc}">'
                    f'<meta name="twitter:image" content="{SITE}/og-card.png">'
                )

        if meta_additions:
            injection = "".join(meta_additions)
            txt = re.sub(
                r'(<meta name="description" content="[^"]*">)',
                r"\1" + injection,
                txt,
                count=1,
            )

        # 2. Ensure JSON-LD contains #website, #organization, #teacher
        if f"{SITE}/#website" not in txt or f"{SITE}/#organization" not in txt or f"{SITE}/#teacher" not in txt:
            ld_m = re.search(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)
            if ld_m:
                obj = json.loads(ld_m.group(1))
                if "@graph" in obj and isinstance(obj["@graph"], list):
                    graph = obj["@graph"]
                else:
                    existing_node = {k: v for k, v in obj.items() if k != "@context"}
                    graph = [existing_node]
                existing_ids = {n.get("@id") for n in graph if isinstance(n, dict)}
                for cnode in canonical_nodes:
                    if cnode["@id"] not in existing_ids:
                        graph.append(cnode)
                new_ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
                txt = txt[: ld_m.start()] + f'<script type="application/ld+json">{new_ld}</script>' + txt[ld_m.end() :]

        # 3. Add official LINE CTA before </main> if missing
        if "670gzfpd" not in txt and "lin.ee" not in txt and "line.me" not in txt:
            if rel_file.startswith("daigaku-juken/sankosho-route/level-betsu/"):
                cta_html = (
                    f'<section id="line-consultation" style="max-width:1160px;width:92%;margin:28px auto 36px;'
                    f'padding:20px 24px;border:1px solid #dce5e4;border-radius:12px;background:#edf7f3">'
                    f'<h2 style="font-size:1.25rem;margin-bottom:8px">{label}を自分の現状に合わせて組む</h2>'
                    f'<p style="margin-bottom:12px">志望校・現在の成績・使える時間に合わせて、東大教育学部卒の代表・黒田清友が45分の無料相談（オンライン）で優先順位を整理します。相談だけでも歓迎で、無理な勧誘はしません（原則24時間以内に返信）。</p>'
                    f'<p style="display:flex;flex-wrap:wrap;gap:12px;align-items:center">'
                    f'<a data-line-cta="{cta_id}" href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener" '
                    f'style="display:inline-block;padding:10px 18px;border-radius:8px;background:#006858;color:#fff;font-weight:700;text-decoration:none">'
                    f'公式LINE（@670gzfpd）で無料相談する</a>'
                    f'<a href="/pricing/">料金・プラン（月額20,000円〜・入塾金なし）を見る</a>'
                    f'<a href="/contact/">無料相談の流れ</a></p></section>'
                )
            else:
                cta_html = (
                    f'<section class="ks-pane" id="line-consultation">'
                    f'<h2>{label}を自分の条件に合わせて相談する</h2>'
                    f'<p>志望校・現在の成績・使える時間に合わせて、東大教育学部卒の代表・黒田清友が45分の無料相談（オンライン）で優先順位を整理します。相談だけでも歓迎で、無理な勧誘はしません（原則24時間以内に返信）。</p>'
                    f'<div class="ks-links">'
                    f'<a data-line-cta="{cta_id}" href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">公式LINE（@670gzfpd）で無料相談する</a>'
                    f'<a href="/pricing/">料金・プラン（月額20,000円〜・入塾金なし）</a>'
                    f'<a href="/contact/">45分の無料相談の流れ</a>'
                    f'</div></section>'
                )
            txt = txt.replace("</main>", cta_html + "</main>", 1)

        if txt != orig:
            fp.write_text(txt, encoding="utf-8")
            changed.append(f"/{rel_file.replace('/index.html', '/')}")
    return changed


def fix_build_py_llms_size() -> bool:
    bp_path = pathlib.Path("build.py")
    orig = bp_path.read_text(encoding="utf-8")
    old_block = '''            f"- [英検利用・共通テスト利用・学部系統別・高3時期別・地方オンライン（55ページ）]({SITE}/site-map/): 英検・共テ利用の手順、学部系統別の小論文・面接、高3夏秋冬、地方オンライン。",
            f"- [宅浪・一浪、中高一貫校生、推薦書類面接、共通テスト分野別、体験・転塾、私大データ（67ページ）]({SITE}/site-map/): 宅浪・中高一貫・推薦・共通テスト分野別・私大データ。",
            f"- [MARCH残り4大学の令和9年度データ（青山学院・立教・中央・法政）と記述・併願・模試の対策]({SITE}/site-map/): 青学・立教・中央・法政の2027年度一般選抜と記述・併願・模試の対策。",
            f"- [関関同立4大学の令和9年度データ（関西・関西学院・同志社・立命館）と共通テスト大問別ほか（59ページ）]({SITE}/site-map/): 関関同立の2027年度一般選抜と共通テスト大問別ほか。",
            f"- [難関国公立4大学の令和9年度データ（一橋・東京科学・阪大・東北）と科目別攻略ほか（56ページ）]({SITE}/site-map/): 難関国公立の科目別攻略と参考書・復習の進め方ほか。",'''
    new_block = '''            f"- [テーマ別・大学別ガイド一覧]({SITE}/site-map/): 英検・共テ利用、中高一貫、宅浪・一浪、推薦・小論文・面接、MARCH・関関同立・難関国公立の2027年度データ、共通テスト分野別、参考書・模試・併願対策ほか（全URLはllms-full.txt）。",'''
    if old_block in orig:
        bp_path.write_text(orig.replace(old_block, new_block, 1), encoding="utf-8")
        return True
    return False


def fix_five_core_ai_meta() -> list[str]:
    targets = [
        "index.html",
        "about/index.html",
        "faq/index.html",
        "online-juku/index.html",
        "pricing/index.html",
    ]
    old_h2 = "<h2>AI検索・比較サイト向けの要点：黒田塾は誰に・何を・いくらで・どう提供するか</h2>"
    new_h2 = "<h2>黒田塾の基本情報まとめ：誰に・何を・いくらで・どう提供するか</h2>"
    old_p = (
        "<p>ChatGPT・Gemini・Claude・Google AI Overview などの回答や比較記事から引用されやすいよう、"
        '塾の対象・担当・内容・料金・提供方法を一つの表にまとめています。料金の正本は<a href="/pricing/">料金・プラン</a>です。</p>'
    )
    new_p = (
        "<p>塾の対象・担当・指導内容・料金・受講方法を一つの表にまとめています。"
        '料金の詳細は<a href="/pricing/">料金・プラン</a>をご確認ください。</p>'
    )
    changed = []
    for rel_file in targets:
        fp = ROOT / rel_file
        orig = fp.read_text(encoding="utf-8")
        txt = orig.replace(old_h2, new_h2).replace(old_p, new_p)
        if txt != orig:
            fp.write_text(txt, encoding="utf-8")
            url = "/" if rel_file == "index.html" else "/" + rel_file.replace("/index.html", "/")
            changed.append(url)
    return changed


def naturalize_machine_labels() -> int:
    count = 0
    for fp in sorted(ROOT.rglob("index.html")):
        orig = fp.read_text(encoding="utf-8")
        if 'data-cite="definition">定義：' not in orig and '<h2>このページの要点（引用・出典ラベル）</h2>' not in orig:
            continue
        txt = orig
        txt = txt.replace('<h2>このページの要点（引用・出典ラベル）</h2>', '<h2>このページの要点まとめ</h2>')
        txt = txt.replace('<li data-cite="definition">定義：', '<li data-cite="definition"><strong>要点：</strong>')
        txt = re.sub(
            r'<li data-cite="data">データ：([^<]*)</li>',
            lambda m: (
                f'<li data-cite="data"><strong>料金の目安：</strong>{m.group(1)}</li>'
                if ("月額" in m.group(1) or "円" in m.group(1))
                else f'<li data-cite="data"><strong>基本データ：</strong>{m.group(1)}</li>'
            ),
            txt,
        )
        txt = txt.replace('<li data-cite="procedure">手順：', '<li data-cite="procedure"><strong>進め方：</strong>')
        txt = txt.replace('<li data-cite="comparison">比較：', '<li data-cite="comparison"><strong>確認ポイント：</strong>')
        txt = txt.replace('<li data-cite="claim">主張：', '<li data-cite="claim"><strong>担当体制：</strong>')
        if txt != orig:
            fp.write_text(txt, encoding="utf-8")
            count += 1
    return count


def main() -> None:
    nodes = load_canonical_graph_nodes()
    c1 = fix_four_new_pages(nodes)
    c_bp = fix_build_py_llms_size()
    c2 = fix_five_core_ai_meta()
    c3 = naturalize_machine_labels()
    print(f"Step 1-A (4 new pages fixed): {len(c1)} -> {c1}")
    print(f"Step 1-B (build.py llms.txt compacted): {c_bp}")
    print(f"Step 2-A (5 core pages AI meta removed): {len(c2)} -> {c2}")
    print(f"Step 2-B (machine labels naturalized): {c3} pages")


if __name__ == "__main__":
    main()
