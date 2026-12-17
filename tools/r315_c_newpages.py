#!/usr/bin/env python3
"""r314 stage C: ハブ /online-juku/ と比較ページ /hikaku/erabikata-daigaku/ を
早慶ピラーの骨格（head・header・footer）から新規作成し、/hikaku/ 一覧へリンクを追加する。"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = "2026-12-17"


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def load(p):
    return Path(p).read_text(encoding="utf-8")


def save(p, text):
    Path(p).write_text(text, encoding="utf-8")


PRICING = (
    "継続受講は月額・税込・月4セットで、面談のみ24,000円、授業のみ（週1回）30,000円、"
    "面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円の5プランです。"
    "入塾金はいただいていません。志望校によって料金が変わることはありません。"
)

sokei = load(PUBLIC / "online-juku/sokei/index.html")
SOKEI_TITLE = "オンライン塾で早慶を目指す｜早慶合格実績・東大卒が全回担当｜黒田塾"
SOKEI_DESC = ("早慶対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン塾の個別指導で、"
              "早稲田・慶應の学部と方式ごとの違いに合わせて計画と答案添削を設計します。"
              "入塾金なし・費用は月額のみ。45分の無料相談あり。")
SOKEI_URL = "https://kurodaschool.jp/online-juku/sokei/"
SOKEI_META_DESC = ("早慶対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン塾の個別指導で、"
                   "早稲田・慶應の学部と方式ごとの違いに合わせて計画と答案添削を設計します。"
                   "東大卒の代表が全回担当。入塾金なし・費用は月額のみ。45分の無料相談あり。")

head_end = sokei.index("</head>") + len("</head>")
head_part = sokei[:head_end]
header_start = sokei.index("<header")
header_end = sokei.index("</header>") + len("</header>")
header_chunk = sokei[header_start:header_end]
main_start = sokei.index("<main")
h1_start = sokei.index("<h1")
main_prefix = sokei[main_start:h1_start]  # <main ...> + パンくず
footer_chunk = sokei[sokei.index("<footer"):]
author_section = re.search(r'<section id="author-profile">.*?</section>',
                           sokei[sokei.index("<main"):], re.S).group(0)

jm = re.search(r'<script type="application/ld\+json">(.*?)</script>', head_part, re.S)
sokei_graph = json.loads(jm.group(1))["@graph"]
base_nodes = {}
for node in sokei_graph:
    base_nodes.setdefault(node.get("@type"), node)
for needed in ("WebSite", "EducationalOrganization", "Person"):
    if needed not in base_nodes:
        fail(f"sokei graph missing {needed}")


def build_head(title, desc, canonical, graph_nodes, label):
    if not (12 <= len(title) <= 42):
        fail(f"{label}: title length {len(title)}")
    if not (60 <= len(desc) <= 130):
        fail(f"{label}: desc length {len(desc)}")
    head = head_part
    # JSON-LD を除いた部分で文字列置換する
    m = re.search(r'<script type="application/ld\+json">.*?</script>', head, re.S)
    before, after = head[: m.start()], head[m.end():]
    for part_name, part in (("before", before), ("after", after)):
        if SOKEI_TITLE not in part and part_name == "before":
            fail(f"{label}: sokei title not in head-before")
    before = before.replace(SOKEI_TITLE, title).replace(SOKEI_DESC, desc).replace(SOKEI_META_DESC, desc).replace(SOKEI_URL, canonical)
    after = after.replace(SOKEI_TITLE, title).replace(SOKEI_DESC, desc).replace(SOKEI_META_DESC, desc).replace(SOKEI_URL, canonical)
    if SOKEI_TITLE in before + after or SOKEI_URL in before + after:
        fail(f"{label}: leftover sokei strings in head")
    if f'<meta content="{TODAY}" name="last-modified"/>' not in before + after:
        fail(f"{label}: lastmod not {TODAY}")
    new_json = json.dumps({"@context": "https://schema.org", "@graph": graph_nodes},
                          ensure_ascii=False, separators=(",", ":"))
    return before + '<script type="application/ld+json">' + new_json + '</script>' + after


def webpage_node(title, desc, canonical, about_id):
    return {
        "@type": "WebPage",
        "@id": canonical + "#webpage",
        "url": canonical,
        "name": title,
        "description": desc,
        "inLanguage": "ja",
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
        "isPartOf": {"@id": "https://kurodaschool.jp/#website"},
        "about": {"@id": about_id},
        "author": {"@id": "https://kurodaschool.jp/#teacher"},
        "breadcrumb": {"@id": canonical + "#breadcrumb"},
        "datePublished": TODAY,
        "dateModified": TODAY,
    }


def breadcrumb_node(canonical, items):
    return {
        "@type": "BreadcrumbList",
        "@id": canonical + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
            for i, (name, url) in enumerate(items)
        ],
    }


def build_page(title, desc, canonical, graph_nodes, breadcrumb_html, main_html,
               sticky_id, label):
    head = build_head(title, desc, canonical, graph_nodes, label)
    prefix = main_prefix
    old_bc = ('<li><a href="/online-juku/">オンライン塾</a></li>'
              '<li aria-current="page">早慶対策のオンライン塾</li>')
    if old_bc not in prefix:
        fail(f"{label}: breadcrumb pattern not in main prefix")
    prefix = prefix.replace(old_bc, breadcrumb_html)
    footer = footer_chunk
    sticky_old = re.search(r'data-line-cta="sticky-[^"]*"', footer)
    if not sticky_old:
        fail(f"{label}: sticky data-line-cta not found")
    footer = footer.replace(sticky_old.group(0), f'data-line-cta="{sticky_id}"')
    return head + "<body>" + header_chunk + prefix + main_html + "</main>" + footer


# ================================================================ ハブ
HUB_URL = "https://kurodaschool.jp/online-juku/"
HUB_TITLE = "オンライン塾の大学群別対策｜東大・早慶・MARCH｜黒田塾"
HUB_DESC = ("東大・早慶・MARCHを目指す受験生のための、黒田塾のオンライン塾案内です。"
            "大学群ごとに形式と対策が違う理由と、各大学群の対策ページへの入口、"
            "選び方と料金の考え方をまとめています。")
hub_graph = [
    webpage_node(HUB_TITLE, HUB_DESC, HUB_URL, "https://kurodaschool.jp/#organization"),
    breadcrumb_node(HUB_URL, [("黒田塾", "https://kurodaschool.jp/"),
                              ("オンライン塾", HUB_URL)]),
    {
        "@type": "ItemList",
        "name": "大学群別のオンライン塾",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "オンライン塾 東大",
             "url": "https://kurodaschool.jp/online-juku/todai/"},
            {"@type": "ListItem", "position": 2, "name": "オンライン塾 早慶",
             "url": "https://kurodaschool.jp/online-juku/sokei/"},
            {"@type": "ListItem", "position": 3, "name": "オンライン塾 MARCH",
             "url": "https://kurodaschool.jp/online-juku/march/"},
        ],
    },
    base_nodes["WebSite"], base_nodes["EducationalOrganization"], base_nodes["Person"],
]
hub_main = (
    '<h1>東大・早慶・MARCHを目指すオンライン塾。大学群別に、頼む範囲を決める。</h1>'
    '<p class="intro">黒田塾は、東大教育学部卒の代表・黒田清友が全回を直接担当する、オンライン専業の個別指導塾です。大学受験のオンライン塾は「どの大学群を目指すか」で、対策の中身が大きく変わります。このページは、東大・早慶・MARCHの大学群別対策への入口です。</p>'
    '<div class="summary-box"><p><strong>要点</strong></p><ul>'
    '<li>東大は記述答案の添削、早慶は学部ごとの形式対応、MARCHは方式の確定が、それぞれ対策の中心です。</li>'
    '<li>黒田塾は代表が全回担当し、週次計画と答案添削を同じ担当者が持ちます。</li>'
    f'<li>料金は志望校で変わりません。{PRICING}</li>'
    '</ul></div>'
    '<section id="groups"><h2>大学群別のオンライン塾</h2>'
    '<h3><a href="/online-juku/todai/">オンライン塾 東大</a></h3>'
    '<p>東大の二次試験は記述式が中心です。答案を書く力と週次計画を、東大卒の代表が直接見る進め方を整理しています。</p>'
    '<h3><a href="/online-juku/sokei/">オンライン塾 早慶</a></h3>'
    '<p>早慶は学部ごとに試験が別物です。学部と方式ごとの配点から、頼む範囲を1つに絞る考え方を整理しています。合格実績には早稲田大学・慶應義塾大学の両方があります。</p>'
    '<h3><a href="/online-juku/march/">オンライン塾 MARCH</a></h3>'
    '<p>MARCHは5大学で方式が大きく違います。大学ごとに頼む範囲を決め直す進め方を整理しています。合格実績には明治大学・法政大学などがあります。</p>'
    '</section>'
    '<section id="erabikata"><h2>オンライン塾の選び方と料金</h2>'
    '<p>大学群が決まったら、次は塾の選び方です。担当が固定か、週次計画を一人ひとりに作るか、添削と面談があるか、料金が公開されているか、解約と振替の条件が文章で確認できるか。この5つの基準と黒田塾の料金は、<a href="/online-tutoring/">オンライン塾の選び方と料金</a>のページと<a href="/pricing/">料金ページ</a>で整理しています。形態ごとの違いから比べたい場合は<a href="/hikaku/erabikata-daigaku/">大学受験の塾の選び方</a>をご覧ください。</p></section>'
    '<div class="seo-cta"><strong>45分の無料相談で、志望校に合う進め方を一緒に決めます</strong>'
    '<p>東大・早慶・MARCHのどこを目指す場合も、最初に「何を塾に頼むか」を1つに絞るところから始めます。相談だけでも歓迎です。無理な勧誘はしません。</p>'
    '<a class="btn btn-line" data-line-cta="online-juku-hub-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">公式LINEで無料相談する</a></div>'
)
hub_html = build_page(HUB_TITLE, HUB_DESC, HUB_URL, hub_graph,
                      '<li aria-current="page">オンライン塾</li>',
                      hub_main, "sticky-online-juku", "hub")
hub_path = PUBLIC / "online-juku/index.html"
hub_path.parent.mkdir(parents=True, exist_ok=True)
save(hub_path, hub_html)
print("hub written:", hub_path)

# ================================================================ 比較ページ
CMP_URL = "https://kurodaschool.jp/hikaku/erabikata-daigaku/"
CMP_TITLE = "大学受験の塾の選び方｜東大・早慶・MARCHはどこがいいか"
CMP_DESC = ("大学受験の塾はどこがいいか。判断軸は、誰が教えるか、計画の個別性、添削・面談の有無、"
            "料金の透明性、志望校の形式別対策の5つです。大手予備校・映像授業・個別指導・オンラインの違いと、"
            "東大・早慶・MARCHで軸が変わる理由を整理します。")
CMP_FAQ = [
    ("東大受験の塾は、どこがいいですか？",
     "東大は記述式の二次試験が中心のため、「どこがいいか」は答案を書く力をどう伸ばすかで決まります。記述添削が毎週あるか、計画を作る人と添削する人が同じか、東大の形式に合わせた演習が組めるかを確認してください。黒田塾は東大教育学部卒の代表が全回を担当するオンライン塾です。"),
    ("早慶対策の塾でおすすめの選び方は？",
     "早慶は学部ごとに試験の形が違うため、合格者数の広告ではなく、志望学部の形式に合わせた演習と添削があるかで選ぶのがおすすめです。小論文や論述が必要な学部では、その添削が継続的に受けられるかも確認してください。方式（一般選抜・共通テスト利用・学校推薦型）まで先に決められる塾だと、配分がぶれません。"),
    ("オンライン塾と予備校、どちらがいいですか？",
     "知識のインプットを体系的に進めたい場合は予備校の集団授業や映像授業が向いていて、答案の添削と週次計画を個別に見てほしい場合はオンラインの個別指導が向いています。両方を組み合わせ、予備校でインプットし、オンライン塾で計画と添削だけを頼む使い方もできます。黒田塾には面談のみのプランがあります。"),
    ("大学受験の塾の料金は、どれくらいかかりますか？",
     "黒田塾の場合、" + PRICING + "比べる場合は、1回の長さ・月の回数・添削が含まれるかをそろえて、月額の総額で比較してください。"),
]
cmp_article = dict(base_nodes["Article"])
cmp_article.update({
    "@id": CMP_URL + "#article",
    "url": CMP_URL,
    "headline": CMP_TITLE,
    "description": CMP_DESC,
    "datePublished": TODAY,
    "dateModified": TODAY,
    "mainEntityOfPage": {"@id": CMP_URL + "#webpage"},
})
cmp_graph = [
    cmp_article,
    webpage_node(CMP_TITLE, CMP_DESC, CMP_URL, "https://kurodaschool.jp/#organization"),
    {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in CMP_FAQ
        ],
    },
    breadcrumb_node(CMP_URL, [("黒田塾", "https://kurodaschool.jp/"),
                              ("塾の形態比較", "https://kurodaschool.jp/hikaku/"),
                              ("大学受験の塾の選び方", CMP_URL)]),
    base_nodes["WebSite"], base_nodes["EducationalOrganization"], base_nodes["Person"],
]
faq_details = "".join(
    f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
    for q, a in CMP_FAQ)
cmp_main = (
    '<h1>大学受験の塾の選び方。東大・早慶・MARCHは「どこがいいか」で判断軸が変わる。</h1>'
    '<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：2026年12月17日｜更新日：2026年12月17日</p>'
    '<p class="intro">「大学受験の塾は、どこがいいですか」と聞かれることがよくあります。結論から言うと、評判や合格者数の広告では決められません。見るべきは、誰が教えるか、計画の個別性、添削・面談の有無、料金の透明性、志望校の形式別対策の5つで、この優先順位は志望する大学群によって変わります。このページでは、形態ごとの違いと大学群ごとの軸の変化を整理します。</p>'
    '<nav aria-label="このページの目次" class="r7-toc"><strong>このページで分かること</strong><ul>'
    '<li><a href="#kekron">結論｜5つの判断軸</a></li>'
    '<li><a href="#keitai">塾の形態ごとの違い</a></li>'
    '<li><a href="#daigakugun">大学群で「どこがいい」が変わる理由</a></li>'
    '<li><a href="#kuroda">この軸で見た黒田塾の位置づけ</a></li>'
    '<li><a href="#hiyou">料金の見方</a></li>'
    '<li><a href="#faq">よくある質問</a></li>'
    '</ul></nav>'
    '<section id="kekron"><h2>結論｜大学受験の塾は、5つの判断軸で選ぶ</h2>'
    '<div class="summary-box"><p><strong>判断軸は次の5つです。</strong></p><ul>'
    '<li>誰が教えるか：担当が固定で、途中で替わらないか。</li>'
    '<li>計画の個別性：週次計画を一人ひとりの答案と進度に合わせて作るか。</li>'
    '<li>添削・面談の有無：書いた答案を見てもらえ、進捗を話し合う場があるか。</li>'
    '<li>料金の透明性：月額・入塾金・追加費用が通う前に文章で確認できるか。</li>'
    '<li>志望校の形式別対策：志望校・学部の出題形式に合わせた演習が組めるか。</li>'
    '</ul><p>この5つがそろっていれば、規模の大小は合否に直結しません。逆に、1つでも欠けると「通っているのに伸びない」が起きやすくなります。</p></div></section>'
    '<section id="keitai"><h2>塾の形態ごとの違い｜大手予備校・映像授業・個別指導・オンライン</h2>'
    '<p>形態ごとに、得意なことと弱いことが違います。欠けている部分を何で補うかまで含めて選んでください。</p>'
    '<table><thead><tr><th>形態</th><th>特徴</th><th>向いている人</th><th>注意点</th></tr></thead><tbody>'
    '<tr><td>大手予備校（集団授業）</td><td>体系的な講義と大規模な模試・データ</td><td>講義でインプットを進めたい人</td><td>答案の添削と個別の計画は別に用意が要ることが多い</td></tr>'
    '<tr><td>映像授業</td><td>自分のペースで講義を進められる</td><td>部活や学校の予定と両立したい人</td><td>進捗の管理と答案の確認は自己管理になりやすい</td></tr>'
    '<tr><td>個別指導塾（通塾型）</td><td>その場で質問でき、答案を直接見てもらえる</td><td>近くの教室に通える人</td><td>担当の交代や教室ごとの差が出やすい</td></tr>'
    '<tr><td>オンライン個別指導</td><td>場所を問わず、計画と添削を同じ担当者が持てる</td><td>通塾の時間を演習と添削に回したい人</td><td>自己管理が苦手な場合は面談の頻度で補う設計が要る</td></tr>'
    '</tbody></table>'
    '<p>形態は1つに決める必要はありません。予備校や映像授業でインプットし、オンラインの個別指導で週次計画と添削だけを頼む併用も、判断軸の「添削・面談」を補う現実的な組み合わせです。</p></section>'
    '<section id="daigakugun"><h2>大学群で「どこがいい」が変わる理由</h2>'
    '<p>同じ5つの軸でも、重みは大学群で変わります。東大は記述式の二次試験が中心で「添削」の重みが最も大きく、早慶は学部ごとに形式が違うため「形式別対策」が先に来ます。MARCHは方式の数が多いため「計画の個別性（方式の確定）」が効いてきます。</p>'
    '<ul>'
    '<li><a href="/online-juku/todai/">オンライン塾 東大</a>：記述答案の添削と週次計画をどう回すか。</li>'
    '<li><a href="/online-juku/sokei/">オンライン塾 早慶</a>：学部と方式ごとの配点から、頼む範囲をどう絞るか。</li>'
    '<li><a href="/online-juku/march/">オンライン塾 MARCH</a>：5大学の形式差と方式の多さに、計画をどう対応させるか。</li>'
    '</ul></section>'
    '<section id="kuroda"><h2>この判断軸で見た黒田塾の位置づけ</h2>'
    '<p>黒田塾は、東京大学文科二類に現役合格し東京大学教育学部を卒業した代表・黒田清友が、週次計画から答案添削までを一人で直接担当する、オンライン専業の個人塾です。教室・校舎は持たず、全国から同じ料金・同じ内容で受講できます。</p>'
    '<p>5つの軸に当てはめると、担当は代表が全回固定、計画は面談で週次に組み直し、添削は指導の中心、料金は月額制で入塾金なし・全プランを料金ページに公開、形式別対策は東大・早慶・MARCHの大学群別に行います。指導の核は「黒田式メソッド」、つまり知識を定着させ、模試で応用できるまでに力を広げる進め方です。累計指導人数は50人以上で、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学・難関中学・外国語大学など多数です（合格を保証するものではありません）。大手のような規模のデータや施設はありません。その代わり、答案と計画を同じ担当者が毎週見る近さが、個人塾の強みです。</p></section>'
    f'<section id="hiyou"><h2>料金の見方</h2><p>{PRICING}</p>'
    '<p>単発の答案添削は1答案3,000円（税込）、スポット相談は60分12,000円（税込）で、継続受講なしでも頼めます。料金の正本は<a href="/pricing/">料金ページ</a>です。他の塾と比べるときは、月額だけでなく、1回の長さ・月の回数・添削と面談が含まれるかをそろえてください。</p></section>'
    '<section id="faq"><h2>よくある質問</h2>' + faq_details + '</section>'
    + author_section +
    '<div class="seo-cta"><strong>45分の無料相談で、あなたの条件での選び方を一緒に整理します</strong>'
    '<p>志望校と今の学習状況を聞いたうえで、塾に頼む範囲を1つに絞ります。相談だけでも歓迎です。無理な勧誘はしません。</p>'
    '<a class="btn btn-line" data-line-cta="hikaku-erabikata-daigaku-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">公式LINEで無料相談する</a></div>'
)
cmp_html = build_page(CMP_TITLE, CMP_DESC, CMP_URL, cmp_graph,
                      '<li><a href="/hikaku/">塾の形態比較</a></li>'
                      '<li aria-current="page">大学受験の塾の選び方</li>',
                      cmp_main, "sticky-hikaku-erabikata-daigaku", "comparison")
cmp_path = PUBLIC / "hikaku/erabikata-daigaku/index.html"
cmp_path.parent.mkdir(parents=True, exist_ok=True)
save(cmp_path, cmp_html)
print("comparison written:", cmp_path)

# ================================================================ /hikaku/ 一覧へ追加
p = PUBLIC / "hikaku/index.html"
html = load(p)
old = '<li><a href="/hikaku/erabikata-chugakusei/">中学生の塾の選び方</a></li>'
if html.count(old) != 1:
    fail(f"hikaku index list item count = {html.count(old)}")
html = html.replace(old, old + '<li><a href="/hikaku/erabikata-daigaku/">大学受験の塾の選び方</a></li>')
save(p, html)
print("hikaku index link added")
print("stage C done")
