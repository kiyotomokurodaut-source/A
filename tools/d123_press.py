"""d123（2026-12-09）被リンクの受け皿づくり。冪等。--check で未適用数を表示。

1. /press/（取材・寄稿・引用のご案内）を /nagare/ の外枠から生成
2. 東大文系数学データと /data/ に「引用用のHTML」と /press/ への導線
3. /about/・/contact/・/site-map/ から /press/ へ導線
4. Organization の sameAs にアメ塾の掲載ページを追加（build.py・site_entity_r24.py・全ページ）
"""
from __future__ import annotations
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-09"
TODAY_JA = "2026年12月9日"
CHECK = "--check" in sys.argv
pending = 0

OLD_SAME = ('"https://smartrador.com/teachers/6039e30a-2e2d-4d77-ab60-97ac663f2b05/","https://lin.ee/VKV65IQ"]')
NEW_SAME = ('"https://smartrador.com/teachers/6039e30a-2e2d-4d77-ab60-97ac663f2b05/","https://lin.ee/VKV65IQ","https://juku.ameba.jp/b00021083/"]')
AMEBA = "https://juku.ameba.jp/b00021083/"

TITLE = "取材・寄稿・引用のご案内｜プロフィールと公開データ｜黒田塾"
DESC = ("黒田塾代表・黒田清友への取材・寄稿・出演のご依頼と、公開データや教材の引用・リンクについての案内です。"
        "掲載用のプロフィールと写真、引用の表記とHTML、連絡先をまとめました。")
H = html.escape

DATA_URL = f"{SITE}/data/todai-bunkei-math-50years/"
DATA_NAME = "黒田塾『東大文系数学 過去問データベース（1977〜2026年）』"
SNIP_DATA = f'<a href="{DATA_URL}">{DATA_NAME}</a>'
SNIP_SITE = f'<a href="{SITE}/">黒田塾（オンライン個別指導）</a>'

FAQ = [
    ("黒田塾のページにリンクを張るのに、許可は要りますか？",
     "要りません。トップページ・学習ガイド・公開データのどのページにも、連絡なしでリンクできます。"),
    ("公開データの数値を記事や資料で使えますか？",
     "使えます。出典として「黒田塾『東大文系数学 過去問データベース（1977〜2026年）』」とURLを添えてください。数値は更新されることがあります。"),
    ("取材はオンラインでも受けられますか？",
     "受けられます。黒田塾は教室を持たないオンライン専業の塾のため、取材や打ち合わせもオンラインで行えます。"),
    ("取材や寄稿の依頼はどこに送ればよいですか？",
     "メール（kiyotomokurodaut@gmail.com）か、サイトの相談フォームにお送りください。媒体名・内容・掲載予定日・締め切りを書いていただくと、確認が早く進みます。"),
]


def cro_mid() -> str:
    d = (PUB / "data" / "index.html").read_text(encoding="utf-8")
    blk = d[d.index("<!-- r27:cro-mid:start -->"):d.index("<!-- r27:cro-mid:end -->") + len("<!-- r27:cro-mid:end -->")]
    return blk.replace("mid-https:--kurodaschool.jp-data", "mid-press").replace("topic=https:--kurodaschool.jp-data", "topic=press")


def main_html() -> str:
    faq_html = "".join(
        f'<details class="answer-box"><summary>{H(q)}</summary><p>{H(a)}</p></details>' for q, a in FAQ)
    return f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li aria-current="page">取材・寄稿・引用のご案内</li></ol></nav><h1>取材・寄稿・引用のご案内</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p><div class="answer-box" id="conclusion"><p><strong>このページの結論</strong>：黒田塾代表の黒田清友は、受験・学習計画・オンライン個別指導をテーマにした取材、寄稿、番組出演のご依頼をお受けしています。サイトのページや公開データへのリンク・引用は、連絡なしで自由に行えます。引用するときは、下にある表記とURLを添えてください。</p></div><p class="intro">記者・編集者・番組制作の方、学校や団体で資料を作る方、ブログで受験情報を書く方に向けたページです。掲載用のプロフィール、写真、引用の表記、連絡先を一か所にまとめました。</p><div class="summary-box"><strong>このページの要点</strong><ul><li>掲載用のプロフィール（短い版・長い版）と写真をそのまま使える</li><li>東大入試・共通テスト・学習計画・オンライン指導のテーマで取材・寄稿を受ける</li><li>東大文系数学50年・200問のデータは、出典を添えれば記事や資料で使える</li><li>リンクは連絡不要。引用用のHTMLをコピーして使える</li><li>依頼はメールか相談フォームへ。取材はオンラインで受ける</li></ul></div><nav aria-label="このページの目次" class="toc"><strong>このページで分かること</strong><ol><li><a href="#profile">掲載用のプロフィールと写真</a></li><li><a href="#themes">取材・寄稿でお話しできるテーマ</a></li><li><a href="#record">これまでの掲載・出演</a></li><li><a href="#cite">引用に使える公開データと表記</a></li><li><a href="#link">リンクについて</a></li><li><a href="#request">ご依頼の送り先</a></li><li><a href="#faq">よくある質問</a></li></ol></nav>
<section id="profile"><h2>掲載用のプロフィールと写真</h2><p>記事や番組の紹介欄には、次の文をそのまま、または短くしてお使いください。肩書きは「黒田塾代表」「東京大学教育学部卒」です。</p><div class="table-scroll"><table class="guide-table"><caption>掲載用プロフィール</caption><colgroup><col style="width:18%"/><col style="width:82%"/></colgroup><thead><tr><th>長さ</th><th>文面</th></tr></thead><tbody><tr><td style="white-space:nowrap">短い版</td><td>黒田清友（くろだ・きよとも）。黒田塾代表。東京大学文科二類に現役合格し、教育学部を卒業。オンライン専業の個別指導塾「黒田塾」で、中学受験から大学受験までの授業・学習計画・答案添削をすべて一人で担当している。</td></tr><tr><td style="white-space:nowrap">長い版</td><td>黒田清友（くろだ・きよとも）。黒田塾代表。東京大学文科二類に現役合格し、教育学部を卒業。教室を持たないオンライン専業の個別指導塾「黒田塾」を運営し、中学受験から大学受験まで、授業・学習計画・答案添削のすべてを一人で担当している。これまでに指導した生徒は累計50人以上。教育メディア「みんなの学校新聞」で学習コラムを連載し、東大文系数学50年分の出題データなどの学習資料を公開している。公式サイト：https://kurodaschool.jp/</td></tr></tbody></table></div><figure><img src="/profile-600.webp" width="300" height="300" alt="黒田清友（黒田塾代表）の写真" loading="lazy" decoding="async"/><figcaption>取材記事・紹介記事に使える写真です（大きいサイズ：<a href="/profile.jpg">profile.jpg</a>）。トリミングして構いません。</figcaption></figure></section>
<section id="themes"><h2>取材・寄稿でお話しできるテーマ</h2><p>授業と学習相談で実際に扱っていることを中心にお話しします。</p><ul><li>東大入試（英語・文系数学）の出題の特徴と、過去問の使い方</li><li>共通テストの時間配分と、直前期の学習計画</li><li>中学受験・大学受験の学習計画の立て方と、保護者の関わり方</li><li>近くに塾がない地域の生徒や、不登校の生徒のオンライン学習</li><li>模試の結果の読み方と、復習の進め方</li><li>塾の選び方（個別・集団・オンライン・家庭教師の違い）</li></ul><p>各テーマの考え方は、<a href="/study-guides/">学習ガイド</a>と<a href="/nagare/">黒田塾の進め方</a>でも公開しています。</p></section>
<section id="record"><h2>これまでの掲載・出演</h2><ul><li>教育メディア「みんなの学校新聞」（桐生タイムス社）で連載「東大卒 黒田塾長と考える 学びの進め方」：<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">模試の結果が返ってきたら、点数の次に何を見る？</a>／<a href="https://np-schools.com/news/29738/" rel="noopener" target="_blank">学習計画が終わらないときの直し方</a></li><li>塾探しサイト「アメ塾（Ameba塾探し）」に掲載：<a href="{AMEBA}" rel="noopener" target="_blank">黒田塾の掲載ページ</a></li><li>FMヨコハマ「Flow of Hope」にゲスト出演（2027年1月23日放送予定）</li></ul></section>
<section id="cite"><h2>引用に使える公開データと表記</h2><p>次の資料は、出典を添えれば記事・授業資料・ブログで使えます。問題文や教材の本文の転載ではなく、数値や要点の引用としてお使いください。</p><div class="table-scroll"><table class="guide-table"><caption>引用できる資料</caption><thead><tr><th>資料</th><th>内容</th><th>引用するときの表記</th></tr></thead><tbody><tr><td><a href="/data/todai-bunkei-math-50years/">東大文系数学 過去問データベース</a></td><td>1977〜2026年の200問を、年度・大問番号・出題分野・難易度の目安で整理。CSV・JSONでも取得できる</td><td>{H(DATA_NAME)}とURL</td></tr><tr><td><a href="/data/">公開データの一覧</a></td><td>公開中のデータと、機械可読ファイル（facts.json・llms.txt）の一覧</td><td>黒田塾「公開データ」とURL</td></tr><tr><td><a href="/learning-check/">無料学習チェック</a></td><td>英語・数学・中学受験・学習計画のチェックシート</td><td>黒田塾「無料学習チェック」とURL</td></tr></tbody></table></div><p>ウェブページで紹介する場合は、次のHTMLをコピーして貼り付けられます。</p><p><strong>データを引用するとき</strong></p><pre class="d123-snippet"><code>{H(SNIP_DATA)}</code></pre><p><strong>塾として紹介するとき</strong></p><pre class="d123-snippet"><code>{H(SNIP_SITE)}</code></pre><p>分野分類と難易度の目安は黒田塾の整理で、東京大学が公表した分類ではありません。数値を使うときは、データページに書かれた更新日も添えてください。</p></section>
<section id="link"><h2>リンクについて</h2><p>黒田塾のページには、連絡なしで自由にリンクできます。トップページでも、学習ガイドや公開データの個別のページでも構いません。リンクした旨をお知らせいただければ、こちらからも内容を確認します。</p><p>名前の似た塾・法人と取り違えられることがあります。紹介するときは、公式サイトが https://kurodaschool.jp/ であることをご確認ください（<a href="/naming/">同名の塾・法人の見分け方</a>）。</p></section>
<section id="request"><h2>ご依頼の送り先</h2><p>取材・寄稿・出演のご依頼は、メール（<a href="mailto:kiyotomokurodaut@gmail.com">kiyotomokurodaut@gmail.com</a>）か、<a href="/contact/">相談フォーム</a>にお送りください。件名に「取材」「寄稿」などと入れ、媒体名・内容・掲載予定日・締め切りを書いていただくと、確認が早く進みます。黒田本人が内容を読んで返信します。</p></section>
{cro_mid()}<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<section id="author-profile"><h2>このページの作成者</h2><p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、教育学部を卒業。授業・学習計画・答案添削を一人で担当し、累計50人以上を指導してきました。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<nav aria-label="関連ページ" class="jump-links"><a href="/about/">講師紹介</a><a href="/data/">公開データ</a><a href="/data/todai-bunkei-math-50years/">東大文系数学50年の出題データ</a><a href="/study-guides/">学習ガイド一覧</a><a href="/contact/">お問い合わせ</a></nav><p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p><style>.d123-snippet{{background:#f4f7fb;border:1px solid #d9e0ea;border-radius:8px;padding:12px 14px;overflow-x:auto;font-size:13px;line-height:1.7;white-space:pre-wrap;word-break:break-all;}}</style></main>'''


def build_press() -> None:
    global pending
    out = PUB / "press" / "index.html"
    src = (PUB / "nagare" / "index.html").read_text(encoding="utf-8")
    if out.exists():
        return
    pending += 1
    if CHECK:
        return
    head, rest = src.split("</head>", 1)
    old_title = re.search(r"<title>([^<]*)</title>", head).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
    head = head.replace(old_title, H(TITLE)).replace(old_desc, H(DESC))
    head = head.replace(f"{SITE}/nagare/", f"{SITE}/press/")
    head = head.replace('content="2026-12-06" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    head = head.replace('content="article" property="og:type"', 'content="website" property="og:type"')
    head = head.replace("/og/study-guides.png", "/og/about.png")
    # JSON-LD: page nodes rebuilt, site-wide nodes kept
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    data = json.loads(m.group(1))
    keep = [n for n in data["@graph"] if n.get("@id", "").startswith(f"{SITE}/#")]
    P = f"{SITE}/press/"
    nodes = [
        {"@type": "WebPage", "@id": P + "#webpage", "url": P, "name": TITLE, "description": DESC,
         "inLanguage": "ja", "isPartOf": {"@id": f"{SITE}/#website"}, "breadcrumb": {"@id": P + "#breadcrumb"},
         "about": {"@id": f"{SITE}/#organization"}, "mainEntity": {"@id": P + "#article"},
         "datePublished": TODAY, "dateModified": TODAY, "author": {"@id": f"{SITE}/#teacher"},
         "publishingPrinciples": f"{SITE}/about/#editorial-policy", "reviewedBy": {"@id": f"{SITE}/#teacher"},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
         "significantLink": P + "#faq"},
        {"@type": "Article", "@id": P + "#article", "headline": TITLE, "description": DESC, "inLanguage": "ja",
         "image": f"{SITE}/og/about.png", "mainEntityOfPage": {"@id": P + "#webpage"},
         "author": {"@id": f"{SITE}/#teacher"}, "publisher": {"@id": f"{SITE}/#organization"},
         "isAccessibleForFree": True, "datePublished": TODAY, "dateModified": TODAY},
        {"@type": "BreadcrumbList", "@id": P + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "取材・寄稿・引用のご案内", "item": P}]},
        {"@type": "FAQPage", "@id": P + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    data["@graph"] = nodes + keep
    head = head[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + head[m.end(1):]
    i, j = rest.index("<main"), rest.index("</main>") + len("</main>")
    rest = rest[:i] + main_html() + rest[j:]
    rest = rest.replace("study-guides-nagare", "press").replace("study-guides/nagare-line-1", "press-line-1")
    out.parent.mkdir(exist_ok=True)
    out.write_text(head + "</head>" + rest, encoding="utf-8")


def edit(path: str, marker: str, old: str, new: str) -> None:
    global pending
    p = PUB / path
    s = p.read_text(encoding="utf-8")
    if marker in s:
        return
    if old not in s:
        raise SystemExit(f"anchor not found: {path}: {old[:60]}")
    pending += 1
    if not CHECK:
        p.write_text(s.replace(old, new, 1), encoding="utf-8")


def links() -> None:
    snippet_box = ('<!-- d123:cite --><p>ウェブページで紹介する場合は、次のHTMLをコピーして使えます。リンクは連絡なしで自由に張れます。</p>'
                   f'<pre class="d123-snippet" style="background:#f4f7fb;border:1px solid #d9e0ea;border-radius:8px;padding:12px 14px;overflow-x:auto;font-size:13px;line-height:1.7;white-space:pre-wrap;word-break:break-all;"><code>{H(SNIP_DATA)}</code></pre>'
                   '<p>取材・寄稿のご依頼や、掲載用のプロフィールは<a href="/press/">取材・寄稿・引用のご案内</a>にまとめています。</p><!-- /d123:cite -->')
    edit("data/todai-bunkei-math-50years/index.html", "d123:cite",
         "とURLを添えてください。数値は更新されることがあります。</p>",
         "とURLを添えてください。数値は更新されることがあります。</p>" + snippet_box)
    edit("data/index.html", "d123:cite",
         "難易度は正答率などのデータではないため、数値としての比較には使えません。</p></section>",
         "難易度は正答率などのデータではないため、数値としての比較には使えません。</p>" + snippet_box + "</section>")
    edit("about/index.html", "d123:press",
         "公式LINE（@670gzfpd）で受け付けています。",
         "公式LINE（@670gzfpd）で受け付けています。<!-- d123:press -->取材・寄稿のご依頼と、掲載用のプロフィール・写真は<a href=\"/press/\">取材・寄稿・引用のご案内</a>にまとめています。")
    edit("site-map/index.html", "d123:press",
         "<h2>黒田塾の進め方</h2>",
         "<h2>黒田塾の進め方</h2><!-- d123:press --><p><a href=\"/press/\">取材・寄稿・引用のご案内</a>（掲載用プロフィール・引用の表記）</p>")


def same_as() -> None:
    global pending
    for f in (ROOT / "build.py", ROOT / "tools" / "site_entity_r24.py"):
        s = f.read_text(encoding="utf-8")
        if AMEBA in s:
            continue
        old = '    "https://lin.ee/VKV65IQ",\n]'
        if old not in s:
            raise SystemExit(f"SAME_AS anchor not found in {f}")
        pending += 1
        if not CHECK:
            f.write_text(s.replace(old, f'    "https://lin.ee/VKV65IQ",\n    "{AMEBA}",\n]', 1), encoding="utf-8")
    n = 0
    for p in PUB.rglob("*.html"):
        s = p.read_text(encoding="utf-8")
        if OLD_SAME in s:
            n += 1
            if not CHECK:
                p.write_text(s.replace(OLD_SAME, NEW_SAME), encoding="utf-8")
    pending += n


if __name__ == "__main__":
    build_press()
    links()
    same_as()
    print(("未適用 " if CHECK else "適用 ") + str(pending))
