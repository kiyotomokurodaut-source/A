#!/usr/bin/env python3
"""Step 3 + Step 4 + Step 5 (idempotent):
- Step 3: Fix 1,184-page FAQ duplicate typo ('の5プラン（いずれも税込・月4セット）の5プランで')
          and fix URL-encoded old price ('24%2C000') in /online-juku/ronin/ LINE CTA.
- Step 4: Wire missing mutual role-clarification links across the 14 overlapping /online-juku/ <-> /specialty/ themes,
          and add an explicit annual total cost breakdown section (入塾金0円・季節講習別建てなし・12か月一括2か月分無料)
          to the 19 core pages lacking it.
- Step 5: Create /juku/toriaezu-juku/ ('とりあえず塾を探している・迷っている人向け' entry page)
          with full schema/robots/LINE CTA and wire contextual links from /juku/, /juku/benkyou-hou-wakaranai/, /online-juku/osusume/.
"""
import json
import pathlib
import re

ROOT = pathlib.Path("public")
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-27"


def step3_fix_typo_and_line_old_price() -> tuple[int, bool]:
    typo_old = "の5プラン（いずれも税込・月4セット）の5プランで"
    typo_new = "の5プラン（いずれも税込・月4セット）で"
    typo_count = 0
    for fp in sorted(ROOT.rglob("index.html")):
        orig = fp.read_text(encoding="utf-8", errors="ignore")
        if typo_old in orig:
            fp.write_text(orig.replace(typo_old, typo_new), encoding="utf-8")
            typo_count += 1

    ronin_fp = ROOT / "online-juku/ronin/index.html"
    ronin_orig = ronin_fp.read_text(encoding="utf-8")
    ronin_fixed = False
    if "24%2C000" in ronin_orig:
        ronin_fp.write_text(ronin_orig.replace("24%2C000", "20%2C000"), encoding="utf-8")
        ronin_fixed = True

    return typo_count, ronin_fixed


def step4_mutual_links_and_annual_totals() -> tuple[int, int]:
    # 4-A: Missing mutual role links among the 14 overlapping themes
    mutual_specs = [
        (
            "online-juku/ronin/index.html",
            "/specialty/ronin/",
            "浪人・宅浪の答案分析と年間計画の考え方（専門対策ページ）",
            "オンライン個別指導の受講コース・料金ではなく、浪人1年間の答案分析と計画設計の全体像から確認したい場合は、",
        ),
        (
            "specialty/ronin/index.html",
            "/online-juku/ronin/",
            "浪人生のオンライン塾コース（受講形態・月額プラン）",
            "具体的なオンライン個別指導の受講形式（面談のみ月額20,000円〜・週次計画と答案添削）を確認したい場合は、",
        ),
        (
            "online-juku/kamen-ronin/index.html",
            "/specialty/kamen-ronin/",
            "仮面浪人の判断と両立設計（専門対策ページ）",
            "大学在籍と受験勉強を両立する判断基準や年間スケジュールの考え方から整理したい場合は、",
        ),
        (
            "specialty/kamen-ronin/index.html",
            "/online-juku/kamen-ronin/",
            "仮面浪人のオンライン塾コース（受講形態・月額プラン）",
            "オンラインでの週次計画・答案添削コースの具体的な内容と料金を確認したい場合は、",
        ),
        (
            "specialty/saijuken/index.html",
            "/online-juku/saijuken/",
            "再受験・社会人向けオンライン塾コース（受講形態・月額プラン）",
            "働きながら・学び直しで受講できるオンライン個別指導のコース内容と料金を確認したい場合は、",
        ),
    ]
    mutual_added = 0
    for rel_file, target_href, link_text, lead in mutual_specs:
        fp = ROOT / rel_file
        orig = fp.read_text(encoding="utf-8")
        if target_href in orig or 'id="role-crosslink"' in orig:
            continue
        block = (
            f'<section id="role-crosslink"><h2>関連する案内ページ</h2>'
            f'<p>{lead}<a href="{target_href}">{link_text}</a>もあわせてご覧ください。</p></section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            mutual_added += 1

    # 4-B: Add explicit annual total cost transparency to the overlapping 14 themes where missing
    slugs = [
        "todai", "kyodai", "sokei", "march", "kankandoritsu", "kyutei",
        "eigo", "sugaku", "kokugo", "shoronbun", "suisen", "ronin", "kamen-ronin", "saijuken",
    ]
    annual_added = 0
    for s in slugs:
        for base in ("online-juku", "specialty"):
            fp = ROOT / base / s / "index.html"
            if not fp.exists():
                continue
            orig = fp.read_text(encoding="utf-8")
            has_annual = ("年間" in orig and ("総額" in orig or "2か月分無料" in orig or "一括" in orig))
            if has_annual or 'id="annual-cost-summary"' in orig:
                continue
            section = (
                '<section id="annual-cost-summary">'
                '<h2>入塾金・講習費を含めた年間総額の目安</h2>'
                '<p class="s58-island">黒田塾は入塾金0円・季節講習の別建てなしで、月額プラン×受講月数だけで年間総額が読めます。</p>'
                '<div class="table-scroll"><table class="guide-table">'
                '<caption>黒田塾の費用内訳（2026年12月時点・税込）</caption>'
                '<thead><tr><th scope="col">費目</th><th scope="col">金額・条件</th></tr></thead>'
                '<tbody>'
                '<tr><th scope="row">入塾金・管理費</th><td>0円（なし）</td></tr>'
                '<tr><th scope="row">継続受講（月額・月4セット）</th><td>面談のみ20,000円／授業のみ週1回40,000円／面談＋授業 週1回55,000円・週2回90,000円・週3回120,000円（授業60分・面談30分）</td></tr>'
                '<tr><th scope="row">夏期・冬期講習の別建て費用</th><td>なし（通常の月額プランの中で計画・演習量を調整）</td></tr>'
                '<tr><th scope="row">市販教材費</th><td>実費（今お持ちの教材を優先して活用）</td></tr>'
                '<tr><th scope="row">12か月一括前払い</th><td>10か月分の料金（2か月分無料）</td></tr>'
                '<tr><th scope="row">単発利用・体験</th><td>無料相談45分 0円／体験授業60分 3,000円／単発添削1答案 3,000円／スポット相談60分 12,000円</td></tr>'
                '</tbody></table></div>'
                '<p>料金の正本は<a href="/pricing/">料金・プラン</a>をご確認ください。志望校やご予算に合わせた最適なプラン配分は、'
                '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener" data-line-cta="annual-cost-line">公式LINE（@670gzfpd）の45分無料相談</a>でそのまま整理できます（無理な勧誘なし・原則24時間以内に返信）。</p>'
                '</section>'
            )
            if "</main>" in orig:
                fp.write_text(orig.replace("</main>", section + "\n</main>", 1), encoding="utf-8")
                annual_added += 1

    return mutual_added, annual_added


def step5_create_toriaezu_page_and_wire() -> tuple[bool, int]:
    ref_fp = ROOT / "juku/benkyou-hou-wakaranai/index.html"
    ref_html = ref_fp.read_text(encoding="utf-8")

    # Extract head style + header + footer cleanly from ref
    style_m = re.search(r'(<meta content="#fbfaf7".*?)</head>', ref_html, re.S)
    header_m = re.search(r"(<body>.*?<main[^>]*>)", ref_html, re.S)
    footer_m = re.search(r"(</main>.*)", ref_html, re.S)
    assert style_m and header_m and footer_m, "Failed to extract template parts"

    # Load canonical #website / #organization / #teacher nodes
    canonical_nodes = []
    wanted = {f"{SITE}/#website", f"{SITE}/#organization", f"{SITE}/#teacher"}
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', ref_html, re.S):
        obj = json.loads(m)
        for node in obj.get("@graph", []):
            if node.get("@id") in wanted:
                canonical_nodes.append(node)

    page_url = f"{SITE}/juku/toriaezu-juku/"
    title = "とりあえず塾を探している人へ｜迷ったときの選び方と無料相談｜黒田塾"
    desc = "「とりあえず塾に入った方がいい？」「どこがいいか分からない」と迷う受験生・保護者向けに、塾に入る前に確認する3つの基準と、入塾を前提としない45分の無料相談の使い方を東大教育学部卒の塾長が解説します。"

    faqs = [
        (
            "とりあえず塾に入るべきか迷っているだけでも無料相談できますか？",
            "できます。入塾を前提とせず、いまの成績・志望校・使える時間から「そもそも塾が必要か」「独学と塾のどこを分担すべきか」を45分の無料相談で一緒に整理します。無理な勧誘はしません。",
        ),
        (
            "まだ志望校や苦手科目がはっきりしていなくても大丈夫ですか？",
            "大丈夫です。直近の模試や定期テストの結果、今使っている教材を教えていただければ、現在地と次の7日間で優先する1点を整理します。",
        ),
        (
            "大手塾と個人塾で迷っています。どう比べればいいですか？",
            "「担当講師が途中で替わらないか」「授業以外の週次計画と答案添削まで含まれるか」「入塾金や季節講習を含めた総額がいくらか」の3点で比べると判断しやすくなります。黒田塾は東大教育学部卒の代表・黒田清友が全回1対1で担当します。",
        ),
        (
            "料金はいくらかかりますか？入塾金や季節講習の追加費用はありますか？",
            "入塾金は0円、季節講習の別建て費用もありません。継続受講は月額・税込・月4セットで、面談のみ20,000円、授業のみ（週1回）40,000円、面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円の5プランです。単発添削（1答案3,000円）や体験授業（60分3,000円）だけでも試せます。",
        ),
        (
            "通話が苦手なのですが、LINEのテキストだけでも相談できますか？",
            "はい、テキストのみのご相談も歓迎しています。公式LINE（@670gzfpd）に学年と気になっていることを送っていただければ、原則24時間以内に代表の黒田が直接返信します。",
        ),
    ]

    graph = [
        {
            "@type": "WebPage",
            "@id": f"{page_url}#webpage",
            "url": page_url,
            "name": title,
            "description": desc,
            "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".s58-island"]},
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{page_url}#breadcrumb"},
            "mainEntity": {"@id": f"{page_url}#article"},
            "datePublished": TODAY,
            "dateModified": TODAY,
            "publishingPrinciples": f"{SITE}/about/#editorial-policy",
            "reviewedBy": {"@id": f"{SITE}/#teacher"},
            "author": {"@id": f"{SITE}/#teacher"},
        },
        {
            "@type": "Article",
            "@id": f"{page_url}#article",
            "headline": "とりあえず塾を探している人へ｜迷ったときの選び方と45分無料相談の使い方",
            "description": desc,
            "image": f"{SITE}/og/juku.png",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "inLanguage": "ja",
            "author": {"@id": f"{SITE}/#teacher"},
            "publisher": {"@id": f"{SITE}/#organization"},
            "mainEntityOfPage": {"@id": f"{page_url}#webpage"},
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{page_url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "塾の選び方", "item": f"{SITE}/juku/"},
                {"@type": "ListItem", "position": 3, "name": "とりあえず塾を探している人へ", "item": page_url},
            ],
        },
        {
            "@type": "FAQPage",
            "@id": f"{page_url}#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        },
    ] + canonical_nodes

    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    faq_html = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)

    main_body = f"""<div class="wrap">
<nav aria-label="パンくずリスト" class="breadcrumb"><a href="/">黒田塾</a> › <a href="/juku/">塾の選び方</a> › <span>とりあえず塾を探している人へ</span></nav>
<h1>とりあえず塾を探している人へ。入塾を決める前に確認する3つの基準</h1>
<p class="s58-island">「とりあえず塾に入る」前に、①今のつまずき、②任せる範囲（計画・授業・添削）、③年間総額の3つを整理すると失敗を防げます。</p>
<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜東京大学教育学部卒｜公開日：<time datetime="{TODAY}">2026年12月27日</time> ｜ 更新日：<time datetime="{TODAY}">2026年12月27日</time></p>

<section id="sec-conclusion">
<h2>結論：焦って契約せず「今の課題」を1つに絞るのが近道</h2>
<p>「成績が伸びない」「周りが通い始めた」と感じてとりあえず塾を探し始めると、広告でよく見る大手塾や近所の教室にそのまま入り、授業を聞くだけで終わってしまうケースが少なくありません。まずは45分の無料相談などで現在地を診断し、<strong>本当に塾が必要な部分だけをピンポイントで任せる</strong>のが、費用も時間も無駄にしない進め方です。</p>
<p>黒田塾は、東京大学文科二類に現役合格し2026年3月に東京大学教育学部を卒業した代表・黒田清友が、相談・学習計画・授業・答案添削まで全回を一人で担当する個人塾です（累計指導50人以上、合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数）。大手より親身に寄り添う個人塾として、全国47都道府県からオンラインで受講できます。</p>
</section>

<section id="sec-three-checks">
<h2>とりあえず塾を探すときに最初に確認する3つの基準</h2>
<div class="table-scroll"><table class="guide-table">
<caption>塾を決める前に確認する3つの比較軸（2026年12月時点）</caption>
<thead><tr><th scope="col">確認する軸</th><th scope="col">失敗しやすい選び方</th><th scope="col">黒田塾の考え方・条件</th></tr></thead>
<tbody>
<tr><th scope="row">1. 誰がどこまで見るか</th><td>授業のたびに講師が替わり、自習計画や答案添削が別々になる</td><td>東大教育学部卒の代表・黒田清友が、週次計画・60分授業・答案添削を全回1対1で担当</td></tr>
<tr><th scope="row">2. 任せる範囲を選べるか</th><td>不要な科目や映像講座までセット契約してしまう</td><td>面談のみ（学習管理）月額20,000円〜、授業付き月額40,000円〜、単発添削1答案3,000円から選択可能</td></tr>
<tr><th scope="row">3. 年間総額が読めるか</th><td>月謝は安く見えても、入塾金・季節講習・管理費で総額が膨らむ</td><td>入塾金0円・季節講習の別建てなし。市販教材費のみ実費（12か月一括は2か月分無料）</td></tr>
</tbody></table></div>
</section>

<section id="sec-types">
<h2>今の状況別：どの進め方から始めるべきか</h2>
<ul>
<li><strong>何から勉強すればいいか分からない</strong>：まずは<a href="/shindan/">2分の簡易AI診断（無料・登録不要）</a>や<a href="/tools/benkyo-keikaku/">勉強計画表の自動作成ツール</a>で現在地を整理し、面談のみプラン（月額20,000円・税込）から始める方法があります。</li>
<li><strong>学校や大手予備校の授業についていけない・併用したい</strong>：インプットは学校や予備校に任せ、週次の復習計画と記述答案の添削だけを黒田塾で補完できます。</li>
<li><strong>東大・早慶・MARCH・関関同立など志望校別の対策を固めたい</strong>：配点と出題形式から逆算した対策は<a href="/online-juku/">大学群別オンライン塾コース</a>（<a href="/online-juku/todai/">東大</a>・<a href="/online-juku/sokei/">早慶</a>・<a href="/online-juku/march/">MARCH</a>・<a href="/online-juku/kankandoritsu/">関関同立</a>）で整理しています。</li>
<li><strong>不登校・体調の波・学び直しで通塾が難しい</strong>：画面越しの会話が負担な時期はテキスト中心でも進められます（<a href="/futoko/">不登校の学習支援</a>）。</li>
</ul>
<p class="fine-print">※対応科目は英語・数学（算数）・国語・社会・小論文・面接、理科は中学受験・高校受験および大学受験の基礎科目までです（大学二次試験レベルの理科は対象外）。</p>
</section>

<section id="sec-pricing">
<h2>黒田塾の料金と年間総額の目安（入塾金なし）</h2>
<p>継続受講は月額・税込・月4セットの5プラン（面談のみ20,000円／授業のみ週1回40,000円／面談＋授業 週1回55,000円・週2回90,000円・週3回120,000円）で、入塾金や季節講習の別建て費用はありません。単発利用（体験授業60分3,000円、単発添削1答案3,000円、スポット相談60分12,000円）も可能です。詳細は<a href="/pricing/">料金・プラン</a>をご確認ください。</p>
</section>

<section aria-labelledby="toriaezu-cta-title" class="r27-cta">
<p class="r27-kicker">入塾を前提としない無料相談（45分）</p>
<h2 class="r27-heading" id="toriaezu-cta-title">「とりあえず話を聞いてみる」だけでも歓迎します</h2>
<p class="r27-lead">学年と今の悩みを送るだけで、東大教育学部卒の代表・黒田清友が「今やるべき1点」を一緒に整理します。相談だけで終えても構いません。</p>
<ul class="r27-points">
<li>無理な勧誘は一切しません（相談だけでも歓迎）</li>
<li>通話が苦手ならLINEのテキストだけでも相談OK</li>
<li>原則24時間以内に代表が直接返信します</li>
</ul>
<div class="r27-actions">
<a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?%E3%80%8C%E3%81%A8%E3%82%8A%E3%81%82%E3%81%88%E3%81%9A%E5%A1%BE%E3%82%92%E6%8E%A2%E3%81%97%E3%81%A6%E3%81%84%E3%82%8B%E4%BA%BA%E3%81%B8%E3%80%8D%E3%81%AE%E3%83%9A%E3%83%BC%E3%82%B8%E3%82%92%E8%AA%AD%E3%81%BF%E3%81%BE%E3%81%97%E3%81%9F%E3%80%82%E5%AD%A6%E5%B9%B4%E3%81%A8%E4%BB%8A%E3%81%AE%E7%8A%B6%E6%B3%81%E3%82%92%E9%80%81%E3%82%8B%E3%81%AE%E3%81%A7%E3%80%81%E4%BD%95%E3%81%8B%E3%82%89%E5%A7%8B%E3%82%81%E3%82%8B%E3%81%B9%E3%81%8D%E3%81%8B%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82%EF%BC%BB%E3%82%B5%E3%82%A4%E3%83%88%3A/juku/toriaezu-juku/%EF%BC%BD" target="_blank" rel="noopener" data-line-cta="juku-toriaezu-main">公式LINE（@670gzfpd）で無料相談する</a>
<a class="r27-alt" href="/contact/?topic=juku-toriaezu&amp;source=site#consultation-flow" rel="nofollow">45分の無料相談の流れを見る</a>
</div>
<p class="r27-fact">お子さま対象の面談は保護者様同席必須（保護者様のみ・成人ご本人のみも可）／継続受講は月額20,000円〜（税込・月4セット）</p>
</section>

<section id="faq">
<h2>よくある質問</h2>
{faq_html}
</section>

<nav aria-label="関連ページ" class="jump-links">
<a href="/juku/">塾の選び方（一覧）</a>
<a href="/juku/benkyou-hou-wakaranai/">勉強のやり方がわからないときの塾</a>
<a href="/online-juku/osusume/">大学受験 オンライン塾 おすすめの選び方</a>
<a href="/hikaku/">塾の形態比較・年間費用</a>
<a href="/pricing/">料金・プラン</a>
<a href="/about/">講師紹介</a>
</nav>
</div>"""

    new_html = (
        f'<!DOCTYPE html>\n<html lang="ja"><head>'
        f'<meta charset="utf-8"/>'
        f'<meta content="width=device-width, initial-scale=1.0" name="viewport"/>'
        f'<title>{title}</title>'
        f'<meta content="{desc}" name="description"/>'
        f'<meta content="index, follow, max-image-preview:large, max-snippet:-1" name="robots"/>'
        f'<link href="{page_url}" rel="canonical"/>'
        f'<meta content="article" property="og:type"/>'
        f'<meta content="ja_JP" property="og:locale"/>'
        f'<meta content="黒田塾（大学受験・オンライン）" property="og:site_name"/>'
        f'<meta content="{title}" property="og:title"/>'
        f'<meta content="{desc}" property="og:description"/>'
        f'<meta content="{page_url}" property="og:url"/>'
        f'<meta content="summary_large_image" name="twitter:card"/>'
        f'<meta content="{SITE}/og/juku.png" property="og:image"/>'
        f'<meta content="image/png" property="og:image:type"/>'
        f'<meta content="1200" property="og:image:width"/>'
        f'<meta content="630" property="og:image:height"/>'
        f'<meta content="{title}" property="og:image:alt"/>'
        f'<meta content="{SITE}/og/juku.png" name="twitter:image"/>'
        f'<meta content="{title}" name="twitter:image:alt"/>'
        f'<meta content="{TODAY}" name="last-modified"/>'
        f'<script type="application/ld+json">{ld_json}</script>'
        f'<meta content="{title}" name="twitter:title"/><meta content="{desc}" name="twitter:description"/>'
        f'{re.sub(r"2026-12-20", TODAY, style_m.group(1))}</head>'
        f'{header_m.group(1)}\n{main_body}\n{footer_m.group(1)}'
    )

    out_dir = ROOT / "juku/toriaezu-juku"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_fp = out_dir / "index.html"
    created = False
    if not out_fp.exists() or out_fp.read_text(encoding="utf-8") != new_html:
        out_fp.write_text(new_html, encoding="utf-8")
        created = True

    # Wire contextual links from 3 hubs so it has inbound >= 3 and depth <= 2
    wired = 0
    for hub_rel in (
        "juku/index.html",
        "juku/benkyou-hou-wakaranai/index.html",
        "online-juku/osusume/index.html",
    ):
        hfp = ROOT / hub_rel
        if not hfp.exists():
            continue
        orig = hfp.read_text(encoding="utf-8")
        if "/juku/toriaezu-juku/" in orig:
            continue
        link_block = (
            '<p class="toriaezu-link">まだ志望校や通うべき塾が絞れていない場合は、'
            '<a href="/juku/toriaezu-juku/">とりあえず塾を探している人向けの選び方と45分無料相談の使い方</a>から確認できます。</p>'
        )
        if "</main>" in orig:
            hfp.write_text(orig.replace("</main>", link_block + "\n</main>", 1), encoding="utf-8")
            wired += 1

    return created, wired


def main() -> None:
    typo_cnt, ronin_fixed = step3_fix_typo_and_line_old_price()
    mutual_cnt, annual_cnt = step4_mutual_links_and_annual_totals()
    created, wired = step5_create_toriaezu_page_and_wire()
    print(f"Step 3: typo fixed in {typo_cnt} pages | ronin LINE old price fixed={ronin_fixed}")
    print(f"Step 4: mutual links added={mutual_cnt} | annual total cost sections added={annual_cnt}")
    print(f"Step 5: /juku/toriaezu-juku/ created/updated={created} | hubs wired={wired}")


if __name__ == "__main__":
    main()
