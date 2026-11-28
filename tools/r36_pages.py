#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r36（2026-11-29）第14弾: 大学別の受け皿と料金の受け皿を追加する。

    python3 tools/r36_pages.py            # 生成
    python3 tools/r36_pages.py --check    # 生成せずに前提だけ確認

作るページは2つ。

* /specialty/kyodai/            京都大学専門対策（第14弾）
* /study-guides/online-tutoring-fees/  オンライン個別指導の料金の見方（第14弾）

どちらも、既存ページの <head>（共通の WebSite / EducationalOrganization /
Person ノード、CSS・JS・GA4 の参照）をそのまま土台にし、ページ固有の
WebPage / FAQPage / BreadcrumbList / Service / Article ノードだけを差し替える。
共通ノードを書き直さないので、全ページで同一でなければならない定義
（build.py の検査）がずれない。

何度実行しても同じ結果になる。ただし本文を作り直すため、実行後は
``python3 tools/related_links_r31.py`` を再実行して関連リンク・クラスタを入れ直す。
"""
from __future__ import annotations

import argparse
import copy
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-11-29"

LINE = "https://lin.ee/VKV65IQ"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"

SPECIALTY_TEMPLATE = PUBLIC / "specialty" / "meiji" / "index.html"
GUIDE_TEMPLATE = PUBLIC / "study-guides" / "private-tutoring-fees" / "index.html"


# --------------------------------------------------------------------------- #
# 共通部品
# --------------------------------------------------------------------------- #
def sub1(pattern: str, repl: str, text: str) -> str:
    new, n = re.subn(pattern, repl, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"template pattern not found: {pattern[:60]}")
    return new


def graph_of(head: str) -> list[dict]:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    if not m:
        raise SystemExit("template has no JSON-LD")
    data = json.loads(m.group(1))
    return data["@graph"]


def head_with_graph(head: str, graph: list[dict]) -> str:
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph},
                         ensure_ascii=False, separators=(",", ":"))
    return sub1(r'<script type="application/ld\+json">.*?</script>',
                lambda m: '<script type="application/ld+json">' + payload + "</script>",
                head)


def node(graph: list[dict], ntype: str) -> dict:
    for n in graph:
        if n.get("@type") == ntype:
            return copy.deepcopy(n)
    raise SystemExit(f"template graph has no {ntype}")


def rewrite_head(head: str, *, title: str, desc: str, path: str, og_type: str,
                 og_image: str) -> str:
    url = SITE + path
    head = sub1(r"<title>.*?</title>", f"<title>{title}</title>", head)
    head = sub1(r'<meta content="[^"]*" name="description"/>',
                f'<meta content="{desc}" name="description"/>', head)
    head = sub1(r'<link href="[^"]*" rel="canonical"/>',
                f'<link href="{url}" rel="canonical"/>', head)
    head = sub1(r'<meta content="[^"]*" property="og:type"/>',
                f'<meta content="{og_type}" property="og:type"/>', head)
    head = sub1(r'<meta content="[^"]*" property="og:title"/>',
                f'<meta content="{title}" property="og:title"/>', head)
    head = sub1(r'<meta content="[^"]*" property="og:description"/>',
                f'<meta content="{desc}" property="og:description"/>', head)
    head = sub1(r'<meta content="[^"]*" property="og:url"/>',
                f'<meta content="{url}" property="og:url"/>', head)
    head = sub1(r'<meta content="[^"]*" property="og:image"/>',
                f'<meta content="{og_image}" property="og:image"/>', head)
    head = sub1(r'<meta content="[^"]*" property="og:image:alt"/>',
                f'<meta content="{title}" property="og:image:alt"/>', head)
    head = sub1(r'<meta content="[^"]*" name="twitter:image"/>',
                f'<meta content="{og_image}" name="twitter:image"/>', head)
    head = sub1(r'<meta content="[^"]*" name="twitter:image:alt"/>',
                f'<meta content="{title}" name="twitter:image:alt"/>', head)
    head = sub1(r'<meta content="[^"]*" name="twitter:title"/>',
                f'<meta content="{title}" name="twitter:title"/>', head)
    head = sub1(r'<meta content="[^"]*" name="twitter:description"/>',
                f'<meta content="{desc}" name="twitter:description"/>', head)
    head = sub1(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                f'<meta content="{TODAY}" name="last-modified"/>', head)
    head = sub1(r'<link rel="alternate" type="text/markdown" href="[^"]*"/>',
                f'<link rel="alternate" type="text/markdown" href="{path}index.md"/>', head)
    return head


def replace_main(body: str, main_html: str) -> str:
    m = re.search(r'<main class="detail" id="main-content">.*?</main>', body, re.S)
    if not m:
        raise SystemExit("template main not found")
    return body[:m.start()] + main_html + body[m.end():]


def finish(body: str, slug: str, published: str) -> str:
    body = body.replace("specialty-meiji", slug)
    body = re.sub(r"公開版 \d{4}-\d{2}-\d{2}", f"公開版 {published}", body)
    return body


def page(template: Path, *, title: str, desc: str, path: str, og_type: str,
         og_image: str, build_graph, main_html: str, slug: str,
         published: str) -> str:
    raw = template.read_text(encoding="utf-8")
    head, body = raw.split("<body>", 1)
    body = "<body>" + body
    graph = build_graph(graph_of(head))
    head = rewrite_head(head, title=title, desc=desc, path=path,
                        og_type=og_type, og_image=og_image)
    head = head_with_graph(head, graph)
    body = finish(replace_main(body, main_html), slug, published)
    return head + body


def speakable_webpage(base: dict, *, path: str, title: str, desc: str,
                      published: str, crumb: str, extra: dict | None = None) -> dict:
    node_ = copy.deepcopy(base)
    node_.update({
        "@id": SITE + path + "#webpage",
        "url": SITE + path,
        "name": title,
        "description": desc,
        "inLanguage": "ja",
        "isPartOf": {"@id": SITE + "/#website"},
        "breadcrumb": {"@id": SITE + path + "#breadcrumb"},
        "datePublished": published,
        "dateModified": published,
    })
    if extra:
        node_.update(extra)
    return node_


def breadcrumb(base: dict, path: str, items: list[tuple[str, str]]) -> dict:
    node_ = copy.deepcopy(base)
    node_["@id"] = SITE + path + "#breadcrumb"
    node_["itemListElement"] = [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
        for i, (name, url) in enumerate(items)
    ]
    return node_


def faq(base: dict, path: str, qas: list[tuple[str, str]]) -> dict:
    node_ = copy.deepcopy(base)
    node_["@id"] = SITE + path + "#faq"
    node_["mainEntity"] = [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in qas
    ]
    return node_


def to_int(s: str) -> int:
    return int(s.replace(",", "").replace("円", ""))


PLANS = [
    ("面談のみ", "24,000円", "面談30分×月4セット。学習計画と進捗確認のみ", "6,000円", "面談1回あたり"),
    ("授業のみ（週1回）", "30,000円", "90分の個別授業を週1回（定期面談なし）", "7,500円", "授業1回あたり"),
    ("面談＋授業（週1回）", "54,990円", "週1回の30分面談＋90分授業を週1回", "13,750円", "授業1回あたり"),
    ("面談＋授業（週2回）", "79,990円", "週1回の30分面談＋90分授業を週2回", "10,000円", "授業1回あたり"),
    ("面談＋授業（週3回）", "104,990円", "週1回の30分面談＋90分授業を週3回", "8,750円", "授業1回あたり"),
]


# --------------------------------------------------------------------------- #
# 1. /specialty/kyodai/
# --------------------------------------------------------------------------- #
KYODAI_PATH = "/specialty/kyodai/"
KYODAI_TITLE = "京都大学専門対策｜前期日程の記述と配点から設計｜黒田塾"
KYODAI_DESC = (
    "京都大学の一般選抜は前期日程のみで、共通テストと記述中心の個別学力検査の配点は学部ごとに異なります。"
    "学部別の配点、記述答案の直し方、阪大・神戸大・関関同立との併願と他塾併用の設計を整理します。"
)

KYODAI_QA = [
    ("京都大学は、後期日程を受験できますか？",
     "京都大学の一般選抜は前期日程のみで実施され、後期日程はありません。併願は、大阪大学・神戸大学などの"
     "国公立大学の前期日程や、同志社大学・立命館大学などの私立大学が中心になります。"),
    ("二次試験が記述式で、答案を書くのが苦手でも対策できますか？",
     "はい。国語は根拠の位置・構成・表現、数学は方針・場合分け・計算、英語は和訳の精度と英作文の論理に分け、"
     "答案のどこで点を落としているかを特定します。書けない原因を分ければ、直す順番を決められます。"),
    ("共通テストの比率が低い学部は、共通テスト対策を軽くしてよいですか？",
     "軽くはできません。京都大学は2段階選抜を行うことがあり、志願者が募集人員の約3.0〜3.5倍を超えると"
     "共通テストの得点で第1段階選抜が行われます。配点が低い学部でも、共通テストで足切りに届かないと"
     "個別学力検査を受けられません。"),
    ("大阪大学・神戸大学との併願は、どう設計しますか？",
     "京都大学と併願校では、記述の形式と配点が異なります。共通して効く土台を先に固め、大学別に変える仕上げを"
     "時期で分けます。前期日程の試験日が近いため、過去問を始める順番と量を先に決めておきます。"),
    ("予備校に通いながらでも受けられますか？",
     "はい。予備校の進度を前提に、答案添削と週単位の計画の確認だけを黒田塾で担当する使い方ができます。"
     "面談のみのプランは月額24,000円で、学習計画と進捗確認に絞った使い方です。"),
    ("理科（物理・化学など）が必要な学部にも対応できますか？",
     "大学二次試験レベルの理科は指導対象外です。理科が必要な学部は、理科を外部で進める前提で、"
     "国語・数学・英語の記述と計画の管理を分担する形で設計します。"),
    ("特色入試（総合型）の相談もできますか？",
     "はい。特色入試は全学部・学科で実施され、書類審査に加えて共通テストや学部ごとの考査が組み合わされます。"
     "小論文・面接・志望理由の作成は担当範囲に含まれます。書類の内容は本人の活動が前提のため、"
     "面談で材料を整理するところから始めます。"),
]

KYODAI_MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li><li aria-current="page">京都大学専門対策</li></ol></nav>
<h1>京都大学専門対策。<br/>前期日程の配点から、記述の答案まで逆算する。</h1>
<p class="intro">京都大学の一般選抜は前期日程だけで実施され、合否は大学入学共通テストと、記述・論述中心の個別学力検査の合計で決まります。学部ごとに配点の比率が違い、同じ「京大対策」でも文学部と法学部、経済学部の文系と理系では、力の置き方が変わります。まず志望学部の配点を確認し、そのうえで答案のどこで点を落としているかを分けることが出発点です。</p>
<p>黒田塾の京都大学専門対策は、志望学部の募集要項と現在の答案を並べ、国語・数学・英語の記述で何が足りないかを分けるところから始まります。東京大学教育学部を卒業した黒田清友が、科目の指導から週単位の計画の確認までを直接担当するオンライン個別指導です。</p>
<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜東京大学教育学部卒</p>
<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong><p>志望学部の配点と現在の答案、科目ごとの課題を整理し、前期日程までに優先することを決めます。面談実施後、希望者に90日学習ロードマップ設計キットを進呈します。</p><a class="btn btn-dark" href="/contact/?topic=specialty-kyodai-strategy&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>
<nav aria-label="目次" class="r7-toc"><strong>京都大学対策で確認すること</strong><ul><li><a href="#issues">課題</a></li><li><a href="#method">黒田塾の対策</a></li><li><a href="#exam">入試方式と配点</a></li><li><a href="#flow">対策の進め方</a></li><li><a href="#heigo">併願・他塾併用</a></li><li><a href="#pricing-note">料金について</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="issues"><h2>京都大学を目指す受験生の課題</h2><h3>1. 記述・論述の答案が、そのまま点になる</h3><p>京都大学の個別学力検査は、国語・数学・英語のいずれも記述式で、答えだけでなく、そこに至る根拠や過程を書くことが求められます。選択式のように「合っているか」だけで決まらないため、書いた内容の精度が得点に直結します。書けない原因を「知らない」「気づかない」「表現できない」に分けないと、同じ失点を繰り返します。</p><h3>2. 学部ごとに、共通テストと二次の比率が違う</h3><p>共通テストと個別学力検査の配点は学部で異なります。文学部は共通テスト250点・個別学力検査500点、法学部は285点・600点、経済学部の文系は300点・550点です（2026年度）。共通テストの比率が低い学部ほど、二次の記述で差がつきやすくなります。一方で、共通テストの得点は2段階選抜にも使われるため、対策を軽くすることはできません。</p><h3>3. 前期日程の1回に、対策が集中する</h3><p>京都大学は前期日程のみの実施で、後期日程はありません。併願は大阪大学・神戸大学などの国公立前期や、同志社大学・立命館大学などの私立が中心になります。京大の記述形式と併願校の形式は同じではないため、共通する土台と、大学別に変える仕上げを分けて配分する必要があります。</p></section>
<section id="method"><h2>黒田塾の京都大学対策は、配点の確認と記述答案の分解から組み立てる</h2><div class="r9-card-grid"><article class="r9-card"><h3>学部・方式の確定</h3><p>志望学部の募集要項で、共通テストの利用科目と配点、個別学力検査の科目と配点を確認します。配点は年度で変わることがあるため、毎年、最新の募集要項で確かめる形に統一します。</p></article><article class="r9-card"><h3>記述答案の分解</h3><p>国語は「根拠の位置→構成→表現」、数学は「方針→場合分け→計算」、英語は「和訳の精度→英作文の論理」に分け、答案のどこで点を落としているかを特定します。漠然と「記述が苦手」とせず、直す一点を決めます。</p></article><article class="r9-card"><h3>前期日程までの計画</h3><p>共通テスト対策と二次の記述対策を時期で分け、併願校の過去問をいつ入れるかまで含めて週単位の計画にします。模試や学校行事で崩れたときは、計画全体ではなく優先順位を入れ替えます。</p></article></div><p>担当科目は英語・数学（文系）・国語・社会・小論文・面接です。大学二次試験レベルの理科は指導対象外のため、理科が必要な学部は、理科を外部で進める前提で、担当科目と計画の分担型として設計します。</p><p>京大の国語は、現代文・古文・漢文のいずれも記述が中心で、字数や設問の指示に沿って根拠を書く力が問われます。答案の組み立て方は「<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>」、直前期の仕上げ方は「<a href="/study-guides/nijishiken-final-stage/">二次試験直前期の過ごし方</a>」にまとめました。</p></section>
<section id="exam"><h2>京都大学の入試方式と、学部別の配点（2026年度）</h2><div class="table-scroll"><table class="guide-table"><caption>京都大学 一般選抜（前期日程）の配点。令和8年度学生募集要項の記載による</caption><thead><tr><th>学部・区分</th><th>共通テスト</th><th>個別学力検査</th><th>合計</th></tr></thead><tbody><tr><td>総合人間学部（文系）</td><td>175点</td><td>650点</td><td>825点</td></tr><tr><td>総合人間学部（理系）</td><td>125点</td><td>700点</td><td>825点</td></tr><tr><td>文学部</td><td>250点</td><td>500点</td><td>750点</td></tr><tr><td>教育学部（文系・理系）</td><td>265点</td><td>650点</td><td>915点</td></tr><tr><td>法学部</td><td>285点</td><td>600点</td><td>885点</td></tr><tr><td>経済学部（文系）</td><td>300点</td><td>550点</td><td>850点</td></tr><tr><td>経済学部（理系）</td><td>300点</td><td>650点</td><td>950点</td></tr></tbody></table></div>
<!-- r28:table-cta:start --><p class="r28-table-cta">この表の条件を、自分の学部・学年で確かめる： <a href="https://line.me/R/oaMessage/%40670gzfpd/?%E4%BA%AC%E9%83%BD%E5%A4%A7%E5%AD%A6%E3%81%AE%E8%A1%A8%E3%82%92%E8%A6%8B%E3%81%BE%E3%81%97%E3%81%9F%E3%80%82%E5%BF%97%E6%9C%9B%E5%AD%A6%E9%83%A8%E3%83%BB%E5%AD%A6%E5%B9%B4%E3%83%BB%E4%BB%8A%E3%81%AE%E6%A8%A1%E8%A9%A6%E3%81%AE%E7%B5%90%E6%9E%9C%E3%82%92%E9%80%81%E3%82%8B%E3%81%AE%E3%81%A7%E3%80%81%E8%87%AA%E5%88%86%E3%81%AE%E6%9D%A1%E4%BB%B6%E3%81%A7%E3%81%A9%E3%81%86%E9%80%B2%E3%82%81%E3%82%8B%E3%81%8B%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82" target="_blank" rel="noopener" data-line-cta="table-specialty-kyodai">自分の条件でLINE相談する</a> <span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p><!-- r28:table-cta:end -->
<p>文学部の共通テストは265点満点を250点に換算して用います。理学部・医学部・薬学部・工学部・農学部は、学科・区分ごとに配点が異なるため、この表には載せていません。志望学部の欄を、必ず最新の<a href="https://www.kyoto-u.ac.jp/ja/admissions/undergrad" rel="noopener" target="_blank">京都大学 一般選抜</a>の募集要項で確認してください。</p>
<p>一般選抜は前期日程のみで、後期日程はありません。志願者が募集人員の約3.0〜3.5倍を超えると、共通テストの得点で第1段階選抜が行われることがあります。また、大学入学共通テストでは全学部で「情報Ⅰ」を含む教科・科目の受験が必要です。特色入試は全学部・学科で実施され、書類審査に加えて、共通テストの成績と学部ごとの考査（論文・面接・口頭試問等）を組み合わせて選抜します。詳しくは<a href="https://www.kyoto-u.ac.jp/ja/admissions/tokusyoku" rel="noopener" target="_blank">京都大学 特色入試</a>をご覧ください。</p></section>
<section id="flow"><h2>対策の進め方</h2><div class="table-scroll"><table class="guide-table"><thead><tr><th>段階</th><th>主な目的</th><th>終了条件の例</th></tr></thead><tbody><tr><td>診断</td><td>志望学部の配点と、現在の答案の差を特定</td><td>科目ごとの失点原因を説明できる</td></tr><tr><td>記述の型</td><td>国語・数学・英語で、根拠と構成をそろえる</td><td>時間内に、根拠を書いて答案を完成できる</td></tr><tr><td>前期までの仕上げ</td><td>京大と併願校の過去問を、配分に沿って演習</td><td>失点を分類し、次の1週間を自分で決められる</td></tr></tbody></table></div>
<p>過去問を始める時期の考え方は「<a href="/study-guides/kakomon-start-timing/">過去問はいつから解き始めるか</a>」、共通テスト後の切り替えは「<a href="/study-guides/kyotsu-self-scoring/">共通テスト自己採点後の出願判断</a>」にまとめました。</p></section>
<section id="heigo"><h2>併願と、予備校・他塾を併用するときの設計</h2><p>京都大学志望の併願は、大阪大学・神戸大学などの国公立前期と、同志社大学・立命館大学などの私立が中心になります。共通して効く土台を先に固め、大学ごとに形式が違う部分を時期で分けて仕上げます。</p>
<div class="table-scroll"><table class="guide-table"><colgroup><col style="width:34%"/><col style="width:28%"/><col style="width:38%"/></colgroup><thead><tr><th>併用の型</th><th>向いている状況</th><th>黒田塾で見る範囲（税込）</th></tr></thead><tbody><tr><td>予備校の授業を軸に、添削と計画だけを任せる</td><td>集団授業で科目全体は進んでいる</td><td>答案添削・週計画・優先順位（面談のみ 月額24,000円から）</td></tr><tr><td>苦手な1科目だけ授業を足す</td><td>英語か数学のどちらかで大きく遅れている</td><td>授業のみ（週1回）月額30,000円と、計画の確認</td></tr><tr><td>参考書で独学し、確認だけを任せる</td><td>自分で進められるが、答案の評価がほしい</td><td>単発添削 1答案3,000円、スポット相談 60分12,000円</td></tr></tbody></table></div>
<p>予備校の進度や使っている教材は、面談で確認したうえで重複を減らします。特定の予備校・塾を指定したり、やめるよう勧めたりすることはありません。学習管理だけを切り出した使い方は「<a href="/study-coaching/">学習管理・受験コーチング</a>」、追加費用の見方は「<a href="/study-guides/online-tutoring-fees/">オンライン個別指導の料金の見方</a>」にまとめました。</p></section>
<section id="pricing-note"><h2>料金について</h2><p>専門対策の料金は、通常の継続受講と共通の5プラン（月額・税込・月4セット）です。面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円で、志望校や地域によって料金が変わることはありません。継続の前に、単発添削（1答案3,000円）やスポット相談（60分12,000円）で試すこともできます。</p><p><a href="/pricing/">料金とプランの詳細を見る</a></p></section>
<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta"><p class="r27-kicker">LINEで無料相談・登録1分</p><h2 class="r27-heading" id="r27-cta-title">京都大学の対策を、現在地から組み直す</h2><p class="r27-lead">志望学部の配点と今の答案を並べ、記述で先に直す一点を決めます。</p><ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li><li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li><li>学年・志望学部・模試の結果を送るだけで、優先順位を整理</li></ul><div class="r27-actions"><a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?%E4%BA%AC%E9%83%BD%E5%A4%A7%E5%AD%A6%E3%81%AE%E5%AF%BE%E7%AD%96%E3%82%92%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82%E5%BF%97%E6%9C%9B%E5%AD%A6%E9%83%A8%E3%83%BB%E5%AD%A6%E5%B9%B4%E3%83%BB%E4%BB%8A%E3%81%AE%E6%A8%A1%E8%A9%A6%E3%81%AE%E7%B5%90%E6%9E%9C%E3%82%92%E9%80%81%E3%82%8A%E3%81%BE%E3%81%99%E3%80%82" target="_blank" rel="noopener" data-line-cta="mid-specialty-kyodai" data-cta-variant="c">まずは質問だけ、LINEで送る</a><a class="r27-alt" href="/contact/?topic=specialty-kyodai&amp;source=r27#consultation-flow">フォームで相談する（通話なし）</a></div><p class="r27-fact">無料・30分／オンライン（通話が苦手ならテキストのみでも可）／継続受講は月額24,000円〜（税込・月4セット）</p></section><!-- r27:cro-mid:end -->
<section id="faq"><h2>京都大学専門対策についてよくある質問</h2>__FAQ__</section>
<div class="cta-box"><h2>京都大学対策で、いま最優先の一手を決める。</h2><p>30分で現在地・学部の配点・次の7日を整理します。</p><a class="btn btn-line" href="/contact/?topic=specialty-kyodai-strategy&amp;source=site#consultation-flow">無料の受験戦略診断へ</a></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/specialty/">大学受験の専門対策トップ</a><a href="/specialty/kyoto/">京都府の大学受験対策</a><a href="/specialty/osaka/">大阪大学専門対策</a><a href="/specialty/kobe/">神戸大学専門対策</a><a href="/specialty/kankandoritsu/">関関同立専門対策</a><a href="/specialty/kokkouritsu/">国公立専門対策</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>
<section id="related-specialty-links"><h2>あわせて確認したい専門対策</h2><p>志望校のグループや科目が近いページもあわせてご覧ください。<a href="/specialty/todai-bunkei/">東大文系専門対策。記述と論述を、答案から鍛える。</a>・<a href="/specialty/osaka/">大阪大学専門対策。二次の記述と科目配分を、学部から設計する。</a>・<a href="/specialty/kobe/">神戸大学専門対策。二次の配点と記述の型を、学部別に整える。</a>・<a href="/specialty/nijishiken/">二次試験・記述専門対策。答案の型から作り直す。</a>・<a href="/specialty/kokugo/">国語専門対策。現代文・古文・漢文の記述を分けて直す。</a>・<a href="/specialty/eigo/">英語専門対策。和訳と英作文を、根拠から書けるようにする。</a></p></section></main>"""


def kyodai_main() -> str:
    qa = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in KYODAI_QA
    )
    return KYODAI_MAIN.replace("__FAQ__", qa)


def kyodai_graph(base: list[dict]) -> list[dict]:
    g = base
    by_type = {n.get("@type"): n for n in g}
    new = []
    for n in g:
        t = n.get("@type")
        if t == "WebPage":
            w = speakable_webpage(node(g, "WebPage"), path=KYODAI_PATH, title=KYODAI_TITLE,
                                  desc=KYODAI_DESC, published=TODAY, crumb=KYODAI_PATH,
                                  extra={"about": {"@id": SITE + KYODAI_PATH + "#service"},
                                         "author": {"@id": SITE + "/#teacher"},
                                         "significantLink": SITE + KYODAI_PATH + "#faq"})
            w["speakable"] = {"@type": "SpeakableSpecification",
                              "cssSelector": ["h1", ".summary-box"]}
            new.append(w)
        elif t == "FAQPage":
            new.append(faq(node(g, "FAQPage"), KYODAI_PATH, KYODAI_QA))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(g, "BreadcrumbList"), KYODAI_PATH, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("京都大学専門対策", SITE + KYODAI_PATH),
            ]))
        elif t == "Service":
            s = node(g, "Service")
            s.update({
                "@id": SITE + KYODAI_PATH + "#service",
                "name": KYODAI_TITLE,
                "url": SITE + KYODAI_PATH,
                "description": KYODAI_DESC,
                "dateModified": TODAY,
                "serviceType": "京都大学の専門対策",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + KYODAI_PATH,
                    "serviceLocation": {"@type": "VirtualLocation", "url": SITE + KYODAI_PATH},
                },
            })
            new.append(s)
        else:
            new.append(n)
    # まれに Service が無い場合に備えて
    if "Service" not in by_type:
        raise SystemExit("template has no Service node")
    return new


# --------------------------------------------------------------------------- #
# 2. /study-guides/online-tutoring-fees/
# --------------------------------------------------------------------------- #
FEE_PATH = "/study-guides/online-tutoring-fees/"
FEE_TITLE = "オンライン個別指導の料金｜月額の仕組みと追加費用の見抜き方｜黒田塾"
FEE_DESC = (
    "オンライン個別指導の料金は、コマ制・月額制・セット制の違いと、学習管理や添削を含むかで中身が変わります。"
    "月額の内訳、追加費用の見抜き方、90分1回あたりへの換算、黒田塾5プランとの照合を整理します。"
)

FEE_QA = [
    ("オンライン個別指導の料金相場は、月額いくらですか？",
     "月額の相場をひとつの金額で示すことはできません。コマ制と月額制で表記の単位が違い、1回の長さ、月の回数、"
     "学習管理や添削を含むかで中身が変わるためです。同じ月額でも含まれる支援が違えば、比較になりません。"
     "まず単位と含まれる範囲をそろえてください。"),
    ("入会金がない塾を選べば、安く済みますか？",
     "入会金の有無だけで判断すると、総額を見誤ることがあります。月額の諸経費、教材費、季節講習の費用、"
     "オプションの添削費まで含めた年間の総額で比べてください。入会金がなくても、月額や教材費が高い場合があります。"),
    ("週1回と週2回では、どちらが得ですか？",
     "1回あたりの換算額は、回数が多いほど下がるのが一般的です。ただし、必要以上の回数を契約しても成績は上がりません。"
     "復習に使える時間と、自分が止まる場所（分からないのか、進められないのか）から必要な回数を決めてください。"),
    ("教材費が月額に含まれているかは、どう確認しますか？",
     "見積もりで「教材費の扱い」を項目として確認してください。市販教材は実費、塾の独自教材は月額に含む、"
     "季節講習の教材は別、といった違いがあります。黒田塾では市販教材の購入費は実費で、面談を含むプランは"
     "オーダーメイド教材の作成費を月額に含みます。"),
    ("授業時間外の質問対応は、無料ですか？",
     "塾によって扱いが異なります。無料とする塾、回数を区切る塾、オプション料金を取る塾があります。"
     "契約前に、対応する範囲・返信の目安・回数の上限を確認してください。黒田塾では面談を含むプランに"
     "LINEでの質問対応を含み、授業のみのプランは付帯サービスの範囲を契約前に確認します。"),
    ("黒田塾の料金で、月額以外にかかる費用はありますか？",
     "継続受講は月額（税込・月4セット）で、入会金はありません。市販教材の購入費は実費です。"
     "単発添削（1答案3,000円）やスポット相談（60分12,000円）は、継続契約なしで利用できます。"
     "欠席時の扱い・振替・支払い方法・解約の条件は、契約前に個別に確認してください。"),
]

FEE_MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">オンライン個別指導の料金の見方</li></ol></nav><h1>オンライン個別指導の料金は、何で決まるか。月額の仕組みと追加費用の見抜き方</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-11-29">2026年11月29日</time> ｜ 更新日：<time datetime="2026-11-29">2026年11月29日</time></p><p class="intro">オンライン個別指導の料金を調べると、同じ「月額」でも塾ごとに中身が違うことに気づきます。コマ制と月額制では表記の単位が違い、学習管理・教材・添削を含むかどうかでも、支払う金額の意味が変わります。この記事では、月額の内訳を分けて見る方法、追加費用の見抜き方、90分1回あたりに換算して比べる手順、そして黒田塾の5プランに何が含まれるかを整理します。特定の塾の価格を評価するのではなく、見積もりを自分で読めるようにするための記事です。</p><div class="summary-box"><strong>この記事の要点</strong><ul><li>料金は「1回の長さ×回数」と「含まれる支援」に分けると比べられる</li><li>追加費用は入会金・諸経費・教材費・季節講習・オプションの5項目で確認する</li><li>黒田塾は月額5プラン（24,000〜104,990円・税込・月4セット）と単発メニューで、入会金はない</li></ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">料金相場が一言で言えないのはなぜですか？</a></li><li><a href="#sec-2">月額の内訳は、どの項目に分けて見ればよいですか？</a></li><li><a href="#sec-3">追加費用は、どこを見抜けばよいですか？</a></li><li><a href="#sec-4">90分1回あたりに換算すると、何が分かりますか？</a></li><li><a href="#sec-5">黒田塾の5プランには、何が含まれますか？</a></li><li><a href="#sec-6">見積もりを並べるとき、何を同じ条件にそろえますか？</a></li><li><a href="#sec-7">契約前に、何を確認すればよいですか？</a></li><li><a href="#sec-8">まとめ</a></li></ol></nav>
<section id="sec-1"><h2>料金相場が一言で言えないのはなぜですか？</h2><p>「オンライン個別指導の相場は月額いくらか」と聞かれても、ひとつの金額では答えられません。理由は3つあります。</p><h3>1. 表記の単位が違う</h3><p>「1コマ○円」と表示する塾と「月額○円」と表示する塾では、そのままでは比べられません。1コマが60分か90分か、月に何コマ入るかが違うからです。まず単位をそろえることが比較の出発点になります。</p><h3>2. 「授業だけ」か「学習管理まで」かが違う</h3><p>面談で計画を確認する、授業外の質問に答える、答案を添削する、といった支援を含むかどうかで、同じ月額でも中身が変わります。授業時間だけの料金と、学習管理まで含む料金を「高い・安い」で比べることはできません。</p><h3>3. 誰が教えるかで単価が違う</h3><p>社会人のプロ講師か、学生講師か、講師が固定か交代制かでも水準は変わります。どちらが良いかは目的によりますが、金額の内訳の一部として確認しておく項目です。</p><p>この3点をそろえずに金額だけを並べると、「安い塾のほうが得」という判断を誤ります。次の節から、実際に何を分けて見るかを示します。</p></section>
<section id="sec-2"><h2>月額の内訳は、どの項目に分けて見ればよいですか？</h2><p>見積もりは、次の6項目に分けると読みやすくなります。すべての塾に当てはまるわけではありませんが、項目が「書かれていない」こと自体が確認すべき点になります。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>項目</th><th>内容</th><th>見積もりで確認すること</th></tr></thead><tbody><tr><td>入会金</td><td>入会時だけかかる費用</td><td>金額と、割引・免除の条件があるか</td></tr><tr><td>月謝（授業料）</td><td>1か月分の授業・面談の費用</td><td>1回の長さ、月の回数、セット数の数え方</td></tr><tr><td>諸経費・管理費</td><td>システム利用料・施設費などの名目</td><td>月額に含むか、別請求か</td></tr><tr><td>教材費</td><td>市販教材の実費、独自教材の作成費</td><td>実費か込みか、年間でいくらか</td></tr><tr><td>季節講習・追加講習</td><td>夏期・冬期などの集中講習</td><td>通常月謝に含むか、別料金か</td></tr><tr><td>オプション</td><td>添削・質問対応・教科追加など</td><td>単価、回数の上限、使わない場合の扱い</td></tr></tbody></table></div>
<!-- r28:table-cta:start --><p class="r28-table-cta">この表の条件を、自分の学年・志望校で確かめる： <a href="https://line.me/R/oaMessage/%40670gzfpd/?%E6%96%99%E9%87%91%E3%81%AE%E8%A1%A8%E3%82%92%E8%A6%8B%E3%81%BE%E3%81%97%E3%81%9F%E3%80%82%E5%B9%B4%E9%BD%A2%E3%83%BB%E5%BF%97%E6%9C%9B%E6%A0%A1%E3%83%BB%E4%BB%8A%E3%81%AE%E6%82%A9%E3%81%BF%E3%82%92%E9%80%81%E3%82%8B%E3%81%AE%E3%81%A7%E3%80%81%E8%87%AA%E5%88%86%E3%81%AE%E6%9D%A1%E4%BB%B6%E3%81%A7%E3%81%A9%E3%81%86%E9%80%B2%E3%82%81%E3%82%8B%E3%81%8B%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82" target="_blank" rel="noopener" data-line-cta="table-study-guides-online-tutoring-fees">自分の条件でLINE相談する</a> <span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p><!-- r28:table-cta:end -->
<p>月謝と諸経費が分かれている場合、合計が「月額」として表示されている金額と一致するかを確かめてください。年間で見ると、季節講習と教材費が総額の差を大きくすることがあります。</p></section>
<section id="sec-3"><h2>追加費用は、どこを見抜けばよいですか？</h2><p>月額の表示だけを見て契約すると、後から「聞いていない費用」が増えることがあります。次の7点を、見積もりの段階で質問してください。</p><ul><li><strong>入会金・登録料</strong>：金額と、いつ請求されるか。</li><li><strong>月額の諸経費</strong>：授業料と別に、毎月かかるものがあるか。</li><li><strong>教材費</strong>：市販教材は実費か、独自教材は月額込みか。年間の目安。</li><li><strong>季節講習</strong>：夏期・冬期が通常月謝と別料金か。参加は任意か。</li><li><strong>添削の回数</strong>：月に何通までか、超えた場合の単価。</li><li><strong>振替・変更</strong>：欠席時の振替の可否、期限、回数の上限。</li><li><strong>解約・休会</strong>：申し出の期限、違約金や残回数の扱い。</li></ul><p>「無料」「無制限」と書かれている場合も、範囲を確認してください。無料の対象が初月だけなのか、特定の曜日だけなのかで意味が変わります。口頭の説明だけでなく、契約書・利用規約・特定商取引法に基づく表記の3つを照らし合わせると、食い違いに気づけます。</p></section>
<section id="sec-4"><h2>90分1回あたりに換算すると、何が分かりますか？</h2><p>回数や時間の違うプランを比べるときは、「90分1回あたり」に換算すると同じ土俵に載ります。計算は、月額をその月に実施する授業の回数で割るだけです。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>黒田塾のプラン</th><th>月額（税込）</th><th>月の回数</th><th>1回あたりの目安</th></tr></thead><tbody>__PLAN_ROWS__</tbody></table></div><p>たとえば面談＋授業（週1回）は月額54,990円で、授業は月4回なので1回あたり13,750円です。週3回にすると月12回で1回あたり8,750円になり、1回の単価は下がります。ただし、これは「月額に含まれる分を割った換算額」で、1回だけを単品で買う価格ではありません。回数を増やせば成績が上がるわけでもないため、必要な回数は復習に使える時間から決めてください。</p><p>1回あたりの換算は、塾を比べるための道具であって、安さの判定ではありません。同じ13,750円でも、含まれるのが授業だけか、面談・添削・質問対応まで含むかで中身は違います。</p></section>
<section id="sec-5"><h2>黒田塾の5プランには、何が含まれますか？</h2><p>黒田塾の継続受講は、月額・税込・月4セットの5プランです。面談と授業を分けているので、必要な支援だけを選べます。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:24%"/><col style="width:13%"/><col style="width:40%"/><col style="width:23%"/></colgroup><thead><tr><th>プラン</th><th>月額（税込）</th><th>含まれるもの</th><th>別に確認するもの</th></tr></thead><tbody><tr><td style="white-space:nowrap">面談のみ</td><td style="white-space:nowrap">24,000円</td><td>面談30分×月4回。学習計画の設計、進捗確認、計画の週次更新、LINEでの質問対応、オーダーメイド教材の作成費</td><td>90分の個別授業は含まない</td></tr><tr><td style="white-space:nowrap">授業のみ（週1回）</td><td style="white-space:nowrap">30,000円</td><td>90分の個別授業×月4回</td><td>定期面談なし。教材・質問対応・添削などの付帯サービスは契約前に確認</td></tr><tr><td style="white-space:nowrap">面談＋授業（週1回）</td><td style="white-space:nowrap">54,990円</td><td>面談30分＋授業90分を週1回。答案添削は月4通まで</td><td>それを超える添削の扱い</td></tr><tr><td style="white-space:nowrap">面談＋授業（週2回）</td><td style="white-space:nowrap">79,990円</td><td>面談30分＋授業90分を週2回。答案添削は回数無制限、保護者面談が月1回</td><td>教科の組み方、振替の条件</td></tr><tr><td style="white-space:nowrap">面談＋授業（週3回）</td><td style="white-space:nowrap">104,990円</td><td>面談30分＋授業90分を週3回。優先のLINE質問対応、受講外科目の学習計画管理</td><td>実施日程、振替の条件</td></tr></tbody></table></div><p>入会金はありません。市販教材の購入費は実費です。継続の前に試したい場合は、単発添削（1答案3,000円）とスポット相談（60分12,000円）を、継続契約なしで利用できます。12か月前払いの年間一括は、10か月分の額で12か月受講できます（例：面談＋授業の週1回は549,900円）。</p><p>金額と含まれる範囲の正本は「<a href="/pricing/">料金・プラン</a>」のページです。この記事と表示が違う場合は、料金ページを優先してください。</p></section>
<section id="sec-6"><h2>見積もりを並べるとき、何を同じ条件にそろえますか？</h2><p>2つ以上の塾を比べるときは、次の表の空欄を埋めながら並べると、判断の理由が残ります。A・B・Cの列は、比較したい塾の見積もりを入れてください。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>そろえる条件</th><th>A</th><th>B</th><th>C</th></tr></thead><tbody><tr><td>1回の長さ（分）</td><td></td><td></td><td></td></tr><tr><td>月の回数（授業・面談）</td><td></td><td></td><td></td></tr><tr><td>月額（税込）</td><td></td><td></td><td></td></tr><tr><td>90分1回あたりの換算</td><td></td><td></td><td></td></tr><tr><td>入会金・諸経費</td><td></td><td></td><td></td></tr><tr><td>教材費（年間）</td><td></td><td></td><td></td></tr><tr><td>添削・質問対応の範囲</td><td></td><td></td><td></td></tr><tr><td>振替・解約の条件</td><td></td><td></td><td></td></tr></tbody></table></div><p>空欄が多い塾は、情報が足りないという意味です。問い合わせて埋めるか、判断を保留してください。金額が同じでも、空欄の項目が違えば、同じ条件で比べたことにはなりません。</p></section>
<section id="sec-7"><h2>契約前に、何を確認すればよいですか？</h2><p>最後に、契約の直前に確認する項目をまとめます。金額の大小より、この7点が埋まっているかで後のトラブルが変わります。</p><ul><li>月額に含まれる支援の範囲（授業・面談・添削・質問対応・教材）</li><li>追加費用の有無と、請求のタイミング</li><li>欠席したときの振替の可否と期限</li><li>解約・休会の申し出期限と、残回数の扱い</li><li>担当が変わる可能性と、引き継ぎの方法</li><li>支払い方法と、支払いの時期</li><li>成績・合格に関する表現が、何を根拠にしているか</li></ul><p>「必ず成績が上がる」「合格保証」といった表現がある場合は、根拠と条件を確認してください。条件が書かれていない保証は、判断の材料になりません。黒田塾では、合格実績の数値や口コミの掲載について、本人・保護者の許可がないものを載せていません。</p><p>支払い条件の正本は「<a href="/legal/">特定商取引法に基づく表記</a>」です。個別の条件は、契約前の確認文で示します。</p></section>
<section id="sec-8"><h2>まとめ</h2><p>オンライン個別指導の料金は、金額だけで比べられません。1回の長さと回数、含まれる支援、追加費用の3点をそろえて初めて、同じ土俵で比べられます。まず自分の課題が「分からない」のか「進められない」のかを分け、必要な支援を決めてから、プランを選んでください。</p><p>黒田塾は、面談のみ24,000円から、授業と学習管理を分けて選べる5プランです。どのプランが合うかは、学年と志望校、今の学習状況で変わります。無料の相談で、必要な支援の量を一緒に整理できます。</p></section>
<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta"><p class="r27-kicker">LINEで無料相談・登録1分</p><h2 class="r27-heading" id="r27-cta-title">料金の見積もりを、自分の条件で確かめる</h2><p class="r27-lead">学年・志望校・今の課題を送るだけで、必要な支援の量とプランを整理します。</p><ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li><li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li><li>見積もりの読み方だけの質問でも構いません</li></ul><div class="r27-actions"><a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?%E6%96%99%E9%87%91%E3%81%A8%E3%83%97%E3%83%A9%E3%83%B3%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82%E5%AD%A6%E5%B9%B4%E3%83%BB%E5%BF%97%E6%9C%9B%E6%A0%A1%E3%83%BB%E4%BB%8A%E3%81%AE%E8%AA%B2%E9%A1%8C%E3%82%92%E9%80%81%E3%82%8A%E3%81%BE%E3%81%99%E3%80%82" target="_blank" rel="noopener" data-line-cta="mid-study-guides-online-tutoring-fees" data-cta-variant="c">まずは質問だけ、LINEで送る</a><a class="r27-alt" href="/contact/?topic=study-guides-online-tutoring-fees&amp;source=r27#consultation-flow">フォームで相談する（通話なし）</a></div><p class="r27-fact">無料・30分／オンライン（通話が苦手ならテキストのみでも可）／継続受講は月額24,000円〜（税込・月4セット）</p></section><!-- r27:cro-mid:end -->
<section id="faq"><h2>オンライン個別指導の料金についてよくある質問</h2>__FAQ__</section>
<section id="related-specialty"><h2>関連する専門対策ページ</h2><p>料金とあわせて、志望校に合わせた進め方を <a href="/specialty/">大学受験の専門対策一覧</a> で確認できます。早慶・MARCH・京大など、大学別の配点と記述の対策を整理しています。</p></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数です。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>見積もりを並べたうえで、必要な支援を確認したい方へ</h2><p>無料の受験戦略診断（30分・オンライン）では、今の学習状況をもとに、授業だけのプランで足りるのか、面談による学習管理まで必要なのかを整理します。診断を受けたからといって、申し込みが決まるわけではありません。</p><a class="btn btn-line" href="/contact/?topic=study-guides-online-tutoring-fees&amp;source=site#consultation-flow">無料の受験戦略診断へ</a><p><a href="/pricing/">継続受講の月額料金とプランの比較を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a><a href="/study-guides/private-tutoring-fees/">大学受験の個別指導の料金相場</a><a href="/study-guides/choosing-a-juku/">塾の選び方</a><a href="/study-guides/coaching-vs-private-tutoring/">受験コーチングと個別指導の違い</a><a href="/pricing/">料金・プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p></main>"""


def fee_main() -> str:
    rows = "".join(
        f"<tr><td>{name}</td><td>{price}</td><td>{sets}</td><td>{per}（{unit}）</td></tr>"
        for name, price, sets, per, unit in
        [("面談のみ", "24,000円", "面談4回", "6,000円", "面談1回あたり"),
         ("授業のみ（週1回）", "30,000円", "授業4回", "7,500円", "授業1回あたり"),
         ("面談＋授業（週1回）", "54,990円", "面談4回・授業4回", "13,750円", "授業1回あたり"),
         ("面談＋授業（週2回）", "79,990円", "面談4回・授業8回", "10,000円", "授業1回あたり"),
         ("面談＋授業（週3回）", "104,990円", "面談4回・授業12回", "8,750円", "授業1回あたり")]
    )
    qa = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in FEE_QA
    )
    return FEE_MAIN.replace("__PLAN_ROWS__", rows).replace("__FAQ__", qa)


def fee_graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            w = speakable_webpage(node(base, "WebPage"), path=FEE_PATH, title=FEE_TITLE,
                                  desc=FEE_DESC, published=TODAY, crumb=FEE_PATH)
            w["speakable"] = {"@type": "SpeakableSpecification",
                              "cssSelector": ["h1", ".summary-box"]}
            w["mainEntity"] = {"@id": SITE + FEE_PATH + "#article"}
            new.append(w)
        elif t == "Article":
            a = node(base, "Article")
            a.update({
                "@id": SITE + FEE_PATH + "#article",
                "headline": FEE_TITLE,
                "description": FEE_DESC,
                "datePublished": TODAY,
                "dateModified": TODAY,
                "image": SITE + "/og/study-guides.png",
                "mainEntityOfPage": {"@id": SITE + FEE_PATH + "#webpage"},
            })
            new.append(a)
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), FEE_PATH, [
                ("黒田塾", SITE + "/"),
                ("学習ガイド", SITE + "/study-guides/"),
                ("オンライン個別指導の料金の見方", SITE + FEE_PATH),
            ]))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), FEE_PATH, FEE_QA))
        else:
            new.append(n)
    return new


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    kyodai = page(SPECIALTY_TEMPLATE,
                  title=KYODAI_TITLE, desc=KYODAI_DESC, path=KYODAI_PATH,
                  og_type="website", og_image=SITE + "/og/university-exam.png",
                  build_graph=kyodai_graph, main_html=kyodai_main(),
                  slug="specialty-kyodai", published=TODAY)
    fee = page(GUIDE_TEMPLATE,
               title=FEE_TITLE, desc=FEE_DESC, path=FEE_PATH,
               og_type="article", og_image=SITE + "/og/study-guides.png",
               build_graph=fee_graph, main_html=fee_main(),
               slug="study-guides-online-tutoring-fees", published=TODAY)

    targets = [(PUBLIC / KYODAI_PATH.strip("/") / "index.html", kyodai),
               (PUBLIC / FEE_PATH.strip("/") / "index.html", fee)]
    for path, html in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        if args.check:
            print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
        else:
            path.write_text(html, encoding="utf-8")
            print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
