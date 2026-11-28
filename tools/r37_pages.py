#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r37（2026-11-29）第15弾: 相談意図の高い2ページを追加する。

    python3 tools/r37_pages.py            # 生成
    python3 tools/r37_pages.py --check    # 生成せずに前提だけ確認

作るページは2つ。

* /study-guides/chugaku-juku-follow/  中学受験・集団塾のフォロー（復習の組み方）
* /specialty/kamen-ronin/             仮面浪人・在学中の再受験（学習管理）

第14弾の r36_pages.py と同じ作り。既存ページの <head>（共通の WebSite /
EducationalOrganization / Person ノード、CSS・JS・GA4 の参照）を土台にし、
ページ固有の WebPage / Article / FAQPage / BreadcrumbList / Service だけを
差し替える。共通ノードを書き直さないので、全ページで同一でなければならない
定義（build.py の検査）がずれない。

事実は、公開済みの料金表（月額5プラン・単発添削3,000円・スポット相談12,000円）
と、既存ページに書かれている範囲だけを使う。他塾の教材名・カリキュラムの
中身は断定しない（特定の塾の評価もしない）。

何度実行しても同じ結果になる。本文を作り直すため、実行後に
``python3 tools/related_links_r31.py`` を再実行して関連リンクを入れ直す。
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
# 共通部品（r36 と同じ）
# --------------------------------------------------------------------------- #
def sub1(pattern: str, repl, text: str) -> str:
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
                 og_image: str, slug_for_cta: str, old_cta: str) -> str:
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
    # ヘッダー・追従バーの計測IDに残るテンプレートのslugを差し替える
    head = head.replace(old_cta, slug_for_cta)
    return head


def replace_main(body: str, main_html: str) -> str:
    m = re.search(r'<main class="detail" id="main-content">.*?</main>', body, re.S)
    if not m:
        raise SystemExit("template main not found")
    return body[:m.start()] + main_html + body[m.end():]


def finish(body: str, slug: str, published: str,
           cta_old: str, cta_new: str) -> str:
    body = body.replace(cta_old, cta_new)
    body = re.sub(r"公開版 \d{4}-\d{2}-\d{2}", f"公開版 {published}", body)
    return body


def page(template: Path, *, title: str, desc: str, path: str, og_type: str,
         og_image: str, build_graph, main_html: str, slug: str,
         published: str, cta_old: str, cta_new: str) -> str:
    raw = template.read_text(encoding="utf-8")
    head, body = raw.split("<body>", 1)
    body = "<body>" + body
    graph = build_graph(graph_of(head))
    head = rewrite_head(head, title=title, desc=desc, path=path,
                        og_type=og_type, og_image=og_image,
                        slug_for_cta=cta_new, old_cta=cta_old)
    head = head_with_graph(head, graph)
    body = finish(replace_main(body, main_html), slug, published, cta_old, cta_new)
    return head + body


def speakable_webpage(base: dict, *, path: str, title: str, desc: str,
                      published: str, extra: dict | None = None) -> dict:
    n = copy.deepcopy(base)
    n.update({
        "@id": SITE + path + "#webpage",
        "url": SITE + path,
        "name": title,
        "description": desc,
        "inLanguage": "ja",
        "isPartOf": {"@id": SITE + "/#website"},
        "breadcrumb": {"@id": SITE + path + "#breadcrumb"},
        "datePublished": published,
        "dateModified": published,
        "speakable": {"@type": "SpeakableSpecification",
                      "cssSelector": ["h1", ".summary-box"]},
    })
    if extra:
        n.update(extra)
    return n


def breadcrumb(base: dict, path: str, items: list[tuple[str, str]]) -> dict:
    n = copy.deepcopy(base)
    n["@id"] = SITE + path + "#breadcrumb"
    n["itemListElement"] = [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
        for i, (name, url) in enumerate(items)
    ]
    return n


def faq(base: dict, path: str, qas: list[tuple[str, str]]) -> dict:
    n = copy.deepcopy(base)
    n["@id"] = SITE + path + "#faq"
    n["mainEntity"] = [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in qas
    ]
    return n


def details(qas: list[tuple[str, str]]) -> str:
    return "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qas
    )


def oa(text: str) -> str:
    from urllib.parse import quote
    return OA + quote(text)


PLAN_ROWS = "".join(
    f'<tr><td style="white-space:nowrap">{name}</td><td style="white-space:nowrap">{price}</td>'
    f"<td>{note}</td></tr>"
    for name, price, note in [
        ("面談のみ", "24,000円", "面談30分×月4回。学習計画・進捗確認・計画の週次更新"),
        ("授業のみ（週1回）", "30,000円", "90分の個別授業×月4回（定期面談なし）"),
        ("面談＋授業（週1回）", "54,990円", "週1回の30分面談＋90分授業"),
        ("面談＋授業（週2回）", "79,990円", "週1回の30分面談＋90分授業を週2回"),
        ("面談＋授業（週3回）", "104,990円", "週1回の30分面談＋90分授業を週3回"),
    ]
)


# --------------------------------------------------------------------------- #
# 1. /study-guides/chugaku-juku-follow/
# --------------------------------------------------------------------------- #
JU_FOLLOW_PATH = "/study-guides/chugaku-juku-follow/"
JU_FOLLOW_TITLE = "中学受験の集団塾フォロー｜塾のテキストで復習を回す"
JU_FOLLOW_DESC = (
    "中学受験の集団塾に通いながら、塾のテキストをそのまま使って復習を回す組み方を整理します。"
    "週1回の面談（月額24,000円）と週2回の授業の使い分け、学年別の週間例、家庭の役割分担、確認点をまとめました。"
)

JU_FOLLOW_QA = [
    ("集団塾に通ったまま、フォローだけを頼めますか？",
     "できます。塾のテキスト・宿題・テストをそのまま使い、解き直しの順序と量を調整する形が中心です。"
     "週1回の面談（月額24,000円）だけでも、計画の作成と進捗確認は続けられます。"),
    ("塾のテキスト以外に、教材を買う必要はありますか？",
     "原則として不要です。新しい教材を増やすより、いま使っているテキストのどこでつまずいているかを"
     "分けるほうが先です。市販教材の購入が必要な場合は実費で、買う前に面談で確認します。"),
    ("週1回の面談だけで足りますか？",
     "計画の修正と解き直しの指示が中心なら足ります。単元の説明をゼロからやり直す必要がある場合は、"
     "授業を含むプランのほうが進みます。判断は、直近のテストで落とした問題の種類で決められます。"),
    ("宿題が多く、解き直しまで手が回りません。",
     "まず宿題を「提出用」と「解き直し用」に分けます。塾の必須課題を自己判断で削る前に、"
     "塾の先生へ優先順位を確認してください。家庭では、間違えた問題の番号だけを記録し、"
     "翌週に1回まとめて解き直す形にすると、毎日抱え込まずに済みます。"),
    ("塾の先生に質問しづらいのですが、代わりに聞いてもらえますか？",
     "黒田塾では、分からなかった問題を持ち込んでもらい、式や根拠のどこで止まったかを確認します。"
     "塾の授業内容そのものの代行ではなく、家庭での解き直しを支える位置づけです。"),
    ("小6の12月から相談しても間に合いますか？",
     "間に合う範囲と、間に合わない範囲があります。12月は新しい単元を増やさず、"
     "志望校の出題形式に合わせた解き直しと、時間配分の確認が中心になります。"
     "志望校が決まっていれば、残り週数から逆算して優先順位を決められます。"),
]

JU_FOLLOW_MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">中学受験の集団塾フォロー</li></ol></nav>
<h1>中学受験の集団塾フォロー。塾のテキストを、そのまま復習に変える。</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-11-29">2026年11月29日</time> ｜ 更新日：<time datetime="2026-11-29">2026年11月29日</time></p>
<p class="intro">中学受験の集団塾に通い始めると、多くの家庭が同じ壁に当たります。授業は分かったはずなのに、宿題の解き直しが終わらない。テキストが増え続けて、どれを先にやるのか決められない。テストの点数は取れているのに、同じ単元でまた間違える。集団塾のカリキュラムは、多くの受験生が同じ順序で進めるように組まれています。合わないのは塾そのものではなく、家庭での復習の順序であることが少なくありません。この記事では、塾のテキストをそのまま使い、週1〜2回のフォローで復習を回す組み方を整理します。</p>
<div class="summary-box"><strong>この記事の要点</strong><ul><li>集団塾のフォローは「教材を増やす」より「解き直しの順序を決める」仕事</li><li>使うのは塾のテキスト・授業ノート・テスト・解き直しノートの4点</li><li>週1回の面談（月額24,000円）で足りるか、授業（30,000円〜）が必要かは、落とす問題の種類で決まる</li><li>学年別に、平日30分・土曜60分の枠から始める（小6は演習の比重を上げる）</li></ul></div>
<div class="seo-cta"><strong>30分の無料「学習の組み方相談」</strong><p>通っている塾、使用教材、直近のテストを持ち寄って、家庭でどこを回すかを決めます。通話が難しい場合はテキストだけでも相談できます。</p><a class="btn btn-dark" href="/contact/?topic=study-guides-chugaku-juku-follow&amp;source=site#consultation-flow">無料相談を申し込む</a></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">集団塾に通っていても起きる3つのずれ</a></li><li><a href="#sec-2">増やすのは「解き直しの1冊」だけ</a></li><li><a href="#sec-3">週1回と週2回、どちらで足りるか？</a></li><li><a href="#sec-4">学年別の週間ルーティン例</a></li><li><a href="#sec-5">塾のタイプ別に、フォローで見る点</a></li><li><a href="#sec-6">家庭の役割分担</a></li><li><a href="#sec-7">費用</a></li><li><a href="#sec-8">確認しておきたいこと</a></li><li><a href="#sec-9">よくある質問</a></li><li><a href="#sec-10">まとめ</a></li></ol></nav>
<section id="sec-1"><h2>集団塾に通っていても起きる3つのずれ</h2><p>集団塾の授業は、決まったカリキュラムに沿って進みます。そのぶん、家庭の側で調整が必要になる部分が3つあります。どれも「塾が合っていない」とは別の話で、順序を決めれば解けることが多いずれです。</p><h3>1. 授業の進度と、理解の定着のずれ</h3><p>週1回の授業で新しい単元が進み、理解が固まる前に次の単元が来ます。塾のテキストは、授業で扱った範囲と家庭で解く範囲が分かれていることが多く、家庭の範囲が終わらないまま次回を迎えると、分からない点が持ち越されます。持ち越しが2週続くと、その単元は「苦手」として固定化します。</p><h3>2. 宿題の量と、使える時間のずれ</h3><p>塾の宿題は、通っている全員が同じ量を出されるとは限りませんが、目安の量は示されます。学校の宿題、習い事、送迎の時間を足すと、平日に確保できる時間は限られます。量をそのまま抱えると、解き直しまで届かず、提出だけの作業になります。</p><h3>3. テストの点数と、解き直しのずれ</h3><p>点数が取れていても、同じ単元でまた間違えることがあります。これは、解き方が分かっていても、条件が変わると使えない状態です。点数ではなく、間違えた理由（知識がなかった／読み違えた／計算で落とした）を分けておくと、次に戻る場所が決まります。</p></section>
<section id="sec-2"><h2>増やすのは「解き直しの1冊」だけ</h2><p>集団塾のフォローで最初にやることは、教材を足すことではありません。いま手元にあるものを使い切る形に組み替えます。使うのは次の4点です。</p><ul><li><strong>塾のテキスト</strong>：授業で扱った範囲と、家庭で解く範囲を分けて確認する。</li><li><strong>授業ノート</strong>：板書の写しより、その回で「分からなかったこと」が1行でも残っているかを見る。</li><li><strong>テスト（塾の確認テスト・模試）</strong>：点数ではなく、落とした問題の種類を記録する。</li><li><strong>解き直しノート（1冊）</strong>：問題番号と、間違えた理由を1行。解き直した日付を書く。</li></ul><p>参考書を買い足すと、たいていは「やる時間」が増えないまま「やるもの」だけが増えます。塾の進度と順序がずれるため、同じ単元を二度手間になることもあります。買い足すのは、塾のテキストで説明が足りない単元が特定できたときだけにしてください。</p><h3>解き直しノートの作り方</h3><p>1ページに1問は要りません。問題集のページと番号、間違えた理由を1行、解き直した日を書くだけで十分です。翌週に同じ問題を、解説を閉じて解けるかを確かめます。できなければ、理由の欄に「まだ」と書き、翌週もう一度戻します。この往復があると、塾の宿題を「提出した」で終わらせずに済みます。</p><p>宿題の量と実際にかかった時間を記録するフォーマットは「<a href="/study-guides/homework-priorities/">宿題の優先順位のつけ方</a>」で配布しています。記録が1週間分そろうと、どこを削るかを塾の先生と相談しやすくなります。</p></section>
<section id="sec-3"><h2>週1回と週2回、どちらで足りるか？</h2><p>フォローの回数は、勉強量ではなく「どの問題で止まっているか」で決めます。目安は次の表です。黒田塾の料金は月額・税込・月4セットで、どのプランも志望校や地域で変わりません。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:22%"/><col style="width:26%"/><col style="width:30%"/><col style="width:22%"/></colgroup><thead><tr><th>フォローの形</th><th>向いている状況</th><th>何を見るか</th><th>月額（税込）</th></tr></thead><tbody><tr><td>面談のみ（30分×月4回）</td><td>塾の授業は足りているが、家庭の順序が決まらない</td><td>週の計画、解き直しの指示、テストの見直し</td><td style="white-space:nowrap">24,000円</td></tr><tr><td>授業のみ（90分×月4回）</td><td>特定の科目（多くは算数）で、単元の説明から必要</td><td>つまずいた単元の説明と、その場での解き直し</td><td style="white-space:nowrap">30,000円</td></tr><tr><td>面談＋授業（週1回）</td><td>説明と計画の両方が必要だが、回数は週1回で足りる</td><td>30分面談＋90分授業。答案添削は月4通まで</td><td style="white-space:nowrap">54,990円</td></tr><tr><td>面談＋授業（週2回）</td><td>小6で、算数と国語の両方を見てほしい</td><td>面談＋授業を週2回。答案添削は回数無制限</td><td style="white-space:nowrap">79,990円</td></tr></tbody></table></div><p>「分からない」が中心なら授業、「決められない」「終わらない」が中心なら面談です。両方が混ざっている場合は、週1回の面談から始めて、説明が必要な単元だけ単発添削（1答案3,000円）やスポット相談（60分12,000円）を足すほうが、総額を抑えられます。</p></section>
<section id="sec-4"><h2>学年別の週間ルーティン例</h2><p>以下は一例です。塾の曜日と宿題の量に合わせて入れ替えてください。共通するのは、平日は短く、週末にまとめる形にすることです。毎日長時間を設定すると、1日崩れたときに週全体が崩れます。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:20%"/><col style="width:27%"/><col style="width:27%"/><col style="width:26%"/></colgroup><thead><tr><th>時間帯</th><th>小4（面談のみ）</th><th>小5（面談のみ）</th><th>小6（週2回）</th></tr></thead><tbody><tr><td>塾のある日（15〜30分）</td><td>授業ノートの見直し1行</td><td>授業ノート＋宿題の仕分け</td><td>宿題の仕分け＋翌日の1問</td></tr><tr><td>塾のない日（30〜45分）</td><td>算数の解き直し1問</td><td>算数1問＋理科または社会1問</td><td>算数2問＋国語1問</td></tr><tr><td>土曜（60分）</td><td>確認テストの解き直し</td><td>週テストの解き直し</td><td>模試・過去問の解き直し</td></tr><tr><td>日曜（30分）</td><td>翌週の予定を決める</td><td>翌週の優先順位を決める</td><td>翌週の計画と面談の準備</td></tr></tbody></table></div><p>小6の秋以降は、解き直しに使う時間を増やし、新しい教材は増やしません。志望校の過去問は、点数ではなく「時間配分で崩れたのか、知識で落としたのか」を分けて記録します。過去問を始める時期の考え方は「<a href="/study-guides/kakomon-start-timing/">過去問はいつから解き始めるか</a>」にまとめました。</p></section>
<section id="sec-5"><h2>塾のタイプ別に、フォローで見る点</h2><p>中学受験の集団塾は、テキストの構成と家庭学習の指示の出し方が違います。SAPIX・日能研・四谷大塚・早稲田アカデミーのように大手の集団塾が複数ありますが、どの型に当てはまるかは、通っている塾のカリキュラムとテキストで確かめてください。ここでは型ごとに、フォローで先に見る点だけを整理します。特定の塾の良し悪しを評価するものではありません。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:26%"/><col style="width:37%"/><col style="width:37%"/></colgroup><thead><tr><th>塾の型（一般的な整理）</th><th>起きやすいこと</th><th>フォローで先に見る点</th></tr></thead><tbody><tr><td>進度が速く、テキストの分量が多い</td><td>復習が追いつかず、未消化の単元が積み上がる</td><td>今週やらない単元を決める（取捨選択）</td></tr><tr><td>予習型で、家庭学習の指定が細かい</td><td>予習の段階で止まり、授業が分からないまま終わる</td><td>予習の詰まりを授業前に拾う</td></tr><tr><td>授業内テスト・週テストが頻繁にある</td><td>テスト直しが形だけで、同じ問題を落とす</td><td>テストの解き直しを週の軸にする</td></tr><tr><td>記述・思考力系の課題が多い</td><td>答えは合うが、書き方が定まらない</td><td>答案の型（根拠→構成→表現）をそろえる</td></tr></tbody></table></div><p>型が分かると、家庭で抱える仕事が「全部」ではなく「1つ」になります。塾の指示と食い違う場合は、塾の先生に優先順位を確認したうえで、家庭の順序を決めてください。</p></section>
<section id="sec-6"><h2>家庭の役割分担</h2><p>保護者が採点・声かけ・計画のすべてを担当すると、長期では続きません。次の3つに分けると、家庭が抱える範囲が決まります。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:18%"/><col style="width:41%"/><col style="width:41%"/></colgroup><thead><tr><th>担当</th><th>決めること</th><th>抱えないこと</th></tr></thead><tbody><tr><td>本人</td><td>終わった範囲、解けなかった問題、止まった箇所を伝える</td><td>分からない問題を「全部できた」で終わらせる</td></tr><tr><td>塾</td><td>カリキュラムの順序、必須課題の範囲、テストの位置づけ</td><td>家庭ごとの時間配分の設計</td></tr><tr><td>家庭（黒田塾）</td><td>週の順序、解き直しの指示、答案の見方</td><td>毎日の監視や即時の連絡</td></tr></tbody></table></div><p>黒田塾の面談は週1回30分で、進捗の確認と計画の更新を行います。毎日の監視や、塾の送迎・提出物の管理を代わるものではありません。保護者面談は面談＋授業（週2回・週3回）のプランに月1回含まれています。家庭での声かけを減らす考え方は「<a href="/study-guides/parents-koekake/">保護者の声かけを減らす整理</a>」にまとめました。</p></section>
<section id="sec-7"><h2>費用</h2><p>中学受験のフォローも、大学受験と同じ月額5プラン（税込・月4セット）です。入会金はありません。市販教材の購入費は実費です。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:32%"/><col style="width:18%"/><col style="width:50%"/></colgroup><thead><tr><th>プラン</th><th>月額（税込）</th><th>含まれるもの</th></tr></thead><tbody>__PLAN_ROWS__</tbody></table></div><p>継続の前に試す場合は、単発添削（1答案3,000円・税込）とスポット相談（60分12,000円・税込）を、継続契約なしで利用できます。12か月前払いの年間一括は、10か月分の額で12か月受講できます。金額と含まれる範囲の正本は「<a href="/pricing/">料金・プラン</a>」です。</p><p>塾に通いながらフォローを足す場合、判断の単位は月額ではなく年間の総額です。<a href="https://www.mext.go.jp/b_menu/toukei/chousa03/gakushuuhi/kekka/k_detail/mext_00002.html" rel="noopener" target="_blank">文部科学省「令和5年度子供の学習費調査」</a>では、学習塾費の年間支出は、小学校（公立）の平均が75,194円、第6学年が145,161円とされています（1円以上支出した場合の平均は、公立小学校で193,000円）。ここにフォローの費用が加わるため、塾の月謝と合わせた年間の見通しを先に出しておくと、途中で回数を減らさずに済みます。</p></section>
<section id="sec-8"><h2>確認しておきたいこと</h2><ul><li>塾の必須課題は、自己判断で削らずに、塾の先生へ優先順位を確認してください。</li><li>合格を保証するものではありません。フォローは、家庭での復習の順序と答案の見方を整える支援です。</li><li>特定の塾・指導者の評価はしません。塾をやめるよう勧めることもしません。</li><li>毎日の監視、塾への送迎、提出物の管理の代行は行いません。</li><li>大学二次試験レベルの理科は指導対象外です（中学受験の理科は対象です）。</li></ul></section>
__MID_CTA__
<section id="sec-9"><h2>よくある質問</h2>__FAQ__</section>
<section id="sec-10"><h2>まとめ</h2><p>集団塾のフォローは、新しい教材を足すことではなく、いま使っているテキストのどこでつまずいているかを分けて、解き直しの順序を決めることです。塾の授業はそのままに、家庭での順序だけを整えると、宿題は「提出するもの」から「できるようになるためのもの」に変わります。</p><p>回数は、分からない問題が多いなら授業、決められない・終わらないなら面談が起点です。小6の秋以降は、解き直しと時間配分の確認に比重を移します。まずは1週間分の記録から、家庭で回す順序を決めてください。</p></section><div class="cta-box"><h2>塾はそのままで、家庭の順序を決める。</h2><p>通っている塾・使用教材・直近のテストから、次の1週間で回すことを決めます。</p><a class="btn btn-line" href="/contact/?topic=study-guides-chugaku-juku-follow&amp;source=site#consultation-flow">無料の学習相談へ</a></div>
<section id="related-specialty"><h2>中学受験の指導ページ</h2><p>中学受験の家庭教師・学習管理は「<a href="/junior-high-exam/">中学受験の家庭教師・学習管理</a>」で、塾の宿題と復習の支え方をまとめています。オンラインで受ける場合の進め方は「<a href="/study-guides/junior-high-online-tutoring/">中学受験のオンライン個別指導</a>」、塾そのものの選び方は「<a href="/study-guides/choosing-a-juku/">塾の選び方</a>」と「<a href="/study-guides/kobetsu-vs-shudan/">個別指導と集団塾の違い</a>」をご覧ください。</p></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、中学受験・大学受験の指導を続けてきました。教室を持たないオンライン専業の個別指導として、集団塾に通いながら家庭で復習を回す相談を受けてきた経験をもとに書いています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section></main>"""


def ju_follow_main() -> str:
    mid = (
        '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        '<h2 class="r27-heading" id="r27-cta-title">塾の宿題と復習、どこから手をつけるか決める</h2>'
        '<p class="r27-lead">学年・通っている塾・直近のテストで気になっている点を送るだけで、家庭で回す順序を整理します。</p>'
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        '<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>'
        '<li>塾をやめる前提の話はしません。併用のまま整える相談もできます</li></ul>'
        '<div class="r27-actions">'
        f'<a class="r27-line" href="{oa("中学受験の集団塾のフォローについて相談したいです。学年・通っている塾・直近のテストで気になっている点を送ります。")}" target="_blank" rel="noopener" data-line-cta="mid-study-guides-chugaku-juku-follow" data-cta-variant="c">まずは質問だけ、LINEで送る</a>'
        '<a class="r27-alt" href="/contact/?topic=study-guides-chugaku-juku-follow&amp;source=r27#consultation-flow">フォームで相談する（通話なし）</a>'
        "</div>"
        '<p class="r27-fact">無料・30分／オンライン（通話が苦手ならテキストのみでも可）／継続受講は月額24,000円〜（税込・月4セット）</p>'
        "</section><!-- r27:cro-mid:end -->"
    )
    return (JU_FOLLOW_MAIN
            .replace("__PLAN_ROWS__", PLAN_ROWS)
            .replace("__MID_CTA__", mid)
            .replace("__FAQ__", details(JU_FOLLOW_QA)))


def ju_follow_graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            w = speakable_webpage(node(base, "WebPage"), path=JU_FOLLOW_PATH,
                                  title=JU_FOLLOW_TITLE, desc=JU_FOLLOW_DESC,
                                  published=TODAY,
                                  extra={"mainEntity": {"@id": SITE + JU_FOLLOW_PATH + "#article"},
                                         "significantLink": SITE + JU_FOLLOW_PATH + "#faq"})
            new.append(w)
        elif t == "Article":
            a = node(base, "Article")
            a.update({
                "@id": SITE + JU_FOLLOW_PATH + "#article",
                "headline": JU_FOLLOW_TITLE,
                "description": JU_FOLLOW_DESC,
                "datePublished": TODAY,
                "dateModified": TODAY,
                "image": SITE + "/og/study-guides.png",
                "mainEntityOfPage": {"@id": SITE + JU_FOLLOW_PATH + "#webpage"},
            })
            new.append(a)
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), JU_FOLLOW_PATH, [
                ("黒田塾", SITE + "/"),
                ("学習ガイド", SITE + "/study-guides/"),
                ("中学受験の集団塾フォロー", SITE + JU_FOLLOW_PATH),
            ]))
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), JU_FOLLOW_PATH, JU_FOLLOW_QA))
        else:
            new.append(n)
    return new


# --------------------------------------------------------------------------- #
# 2. /specialty/kamen-ronin/
# --------------------------------------------------------------------------- #
KAMEN_PATH = "/specialty/kamen-ronin/"
KAMEN_TITLE = "仮面浪人・在学中の再受験｜単位と両立する学習管理｜黒田塾"
KAMEN_DESC = (
    "大学に在籍しながら再受験を目指す仮面浪人向けに、履修と両立する週次ルーティン、"
    "予備校か宅浪かの判断軸、面談のみ月額24,000円でのペース管理、休学・退学を決める時期を整理します。"
)

KAMEN_QA = [
    ("仮面浪人でも受講できますか？",
     "できます。大学の履修と受験勉強の両立を前提に、週単位の計画と答案の確認を行います。"
     "面談は夜間や土日にも設定でき、通話が難しい場合はテキストだけで進められます。"),
    ("在籍したまま受験すると、不合格だった場合はどうなりますか？",
     "不合格でも、在籍している大学には残れます（退学・休学をしていない場合）。"
     "一方で、学費と受験費用が同じ年に重なるため、家計の確認が先に必要です。"
     "合否の判断と在籍の扱いは、出願前に家庭で決めておく事項です。"),
    ("退学・休学は、いつまでに決めればよいですか？",
     "出願の前までに決めておくのが安全です。大学ごとに休学の申し出期限と授業料の扱いが異なるため、"
     "学務の案内を確認してください。黒田塾は在籍の手続きに関与できません。"),
    ("予備校と宅浪、どちらが向いていますか？",
     "講義を受け直す必要があるなら予備校、判断と答案の確認だけを外に出せば足りるなら宅浪＋面談です。"
     "宅浪の場合は、面談のみ（月額24,000円）で計画と優先順位を管理し、必要な月だけ授業を足せます。"),
    ("大学の授業と両立できる時間は、どのくらいですか？",
     "文系で週10〜15コマ程度、理系は実験の有無で大きく変わります。時間は本人の時間割で測るしかないため、"
     "1週間の実測を先に行い、その範囲で計画を組みます。"),
    ("対象外の相談はありますか？",
     "在籍大学の履修相談・休学手続きの代行、出願書類の代理提出、大学二次試験レベルの理科の指導は対象外です。"
     "合格を保証することもありません。"),
]

KAMEN_MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li><li aria-current="page">仮面浪人・在学中の再受験</li></ol></nav>
<h1>仮面浪人。<br/>在籍したままの一年を、二重生活のまま崩さない。</h1>
<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-11-29">2026年11月29日</time> ｜ 更新日：<time datetime="2026-11-29">2026年11月29日</time></p>
<p class="intro">仮面浪人は、勉強時間の確保より「二重生活の設計」でつまずきます。平日の昼は大学の講義と課題、夜と週末が受験勉強。この形は、時間割を決めただけでは続きません。単位の取り方、休学・退学を決める時期、家族との費用の確認、そして「不合格だった場合にどうするか」を、出願の前に決めておく必要があります。黒田塾は、その判断と週単位の計画を外部に置くための指導です。授業を増やすのではなく、面談と答案添削で、優先順位を一緒に決めます。</p>
<div class="summary-box"><strong>このページの要点</strong><ul><li>仮面浪人の負担は、時間ではなく「二重生活の判断」。計画を外部に置く</li><li>退学・休学・在籍のままの3択は、出願の前に決める（休学の期限は大学ごとに違う）</li><li>予備校か宅浪かは、講義を受け直す必要があるかで決まる（面談のみ月額24,000円）</li><li>学費と受験費用が同じ年に重なる。家計の確認を先に行う</li></ul></div>
<div class="seo-cta"><strong>30分の無料「受験戦略診断」</strong><p>在籍大学の時間割、昨年の答案、志望校を並べ、使える時間と出願条件を整理します。通話が難しい場合はテキストだけで相談できます。</p><a class="btn btn-dark" href="/contact/?topic=specialty-kamen-ronin-strategy&amp;source=site#consultation-flow">受験戦略診断を申し込む</a></div>
<nav aria-label="目次" class="r7-toc"><strong>仮面浪人で確認すること</strong><ul><li><a href="#issues">つまずきやすい点</a></li><li><a href="#decide">先に決める3つ</a></li><li><a href="#routine">週次ルーティン</a></li><li><a href="#choice">予備校か宅浪か</a></li><li><a href="#pricing-note">料金</a></li><li><a href="#cautions">確認しておきたいこと</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="issues"><h2>仮面浪人が難しいのは、時間ではなく判断</h2><h3>1. 講義・課題・受験勉強が、同じ頭で回る</h3><p>大学の講義は、興味の有無にかかわらず単位が必要です。レポートや試験が重なる時期と、模試や過去問の時期が重なります。どちらを先に処理するかを毎週決めることになり、判断そのものが負担になります。</p><h3>2. 「在籍している」ことが、勉強の緊張を緩める</h3><p>不合格でも在籍校に残れるため、追い込まれにくくなります。これは安全側の設計ですが、受験勉強の優先順位が下がりやすいということでもあります。週単位で外から確認する相手がいると、下がり方を戻せます。</p><h3>3. 家族との合意が、途中で揺らぐ</h3><p>学費を払いながら受験費用も重なるため、家計の負担は現役時より増えます。始めた後に「やはりやめる」となると、失うものは時間だけではありません。始める前に、費用と、不合格だった場合の扱いを決めておくことが、続ける条件になります。</p></section>
<section id="decide"><h2>出願の前に決める3つ</h2><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:24%"/><col style="width:38%"/><col style="width:38%"/></colgroup><thead><tr><th>決めること</th><th>選択肢</th><th>確認する場所</th></tr></thead><tbody><tr><td>在籍の扱い</td><td>在籍のまま／休学／退学</td><td>大学の学務（休学の申し出期限・授業料の扱い）</td></tr><tr><td>出願資格</td><td>高校卒業の資格で出願できるか、必要な書類は何か</td><td>志望大学の募集要項（出願資格・提出書類）</td></tr><tr><td>費用と不合格時の扱い</td><td>学費と受験費用の合計、続ける年数</td><td>家庭内の合意（書面に残す）</td></tr></tbody></table></div><p>在籍のまま受験する場合でも、出願資格は高校卒業（または見込み）で足りるのが一般的です。ただし、大学・方式によって提出書類が異なるため、募集要項で確認してください。休学を選ぶ場合は、申し出の期限と、その年の授業料の扱いを学務に確かめます。黒田塾は在籍の手続きには関与できません。</p></section>
<section id="routine"><h2>週次ルーティンの例（文系・週12コマの場合）</h2><p>時間は、まず1週間の実測から決めます。次の表は、平日の昼を大学、夜と週末を受験勉強に置く例です。講義のない曜日がある場合は、そこを演習の時間に充てます。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:18%"/><col style="width:30%"/><col style="width:30%"/><col style="width:22%"/></colgroup><thead><tr><th>時間帯</th><th>大学（単位・課題）</th><th>受験勉強</th><th>面談で確認すること</th></tr></thead><tbody><tr><td>平日 昼</td><td>講義、課題の提出</td><td>移動中の単語・音読（20分）</td><td>—</td></tr><tr><td>平日 夜</td><td>レポート（週2回まで）</td><td>90分×3日（英語・数学・国語）</td><td>先週の遅れをどこで吸収したか</td></tr><tr><td>土曜</td><td>—</td><td>過去問1年分（時間を計る）</td><td>時間配分で崩れた大問</td></tr><tr><td>日曜</td><td>—</td><td>解き直し＋翌週の計画</td><td>翌週に削る課題を1つ決める</td></tr></tbody></table></div><p>平日に90分を3日確保できない場合は、60分×4日に分けます。合計を先に決めてから曜日に入れると、1日崩れても週で戻せます。生活リズムの立て直し方は「<a href="/study-guides/taicho-suimin-mental/">体調と生活リズムの整え方</a>」にまとめました。</p></section>
<section id="choice"><h2>予備校に行くか、宅浪＋面談のみで管理するか</h2><p>判断は「講義を受け直す必要があるか」で分かれます。昨年の失点が知識の抜けなら講義が効きますが、判断と答案の直しで止まっていたなら、講義を増やしても同じ構造が残ります。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:26%"/><col style="width:37%"/><col style="width:37%"/></colgroup><thead><tr><th>選び方</th><th>向いている状況</th><th>黒田塾で見る範囲（税込）</th></tr></thead><tbody><tr><td>予備校＋添削と計画だけ</td><td>科目全体を学び直す必要がある</td><td>答案添削・週計画・優先順位（面談のみ 月額24,000円）</td></tr><tr><td>宅浪＋面談のみ</td><td>教材と進め方は決まっているが、判断を外に出したい</td><td>面談30分×月4回。計画の週次更新と進捗確認</td></tr><tr><td>宅浪＋苦手1科目の授業</td><td>1科目だけ説明から必要</td><td>授業のみ（週1回）月額30,000円と、計画の確認</td></tr><tr><td>単発で確認だけ</td><td>進め方は決まっているが、答案の評価がほしい</td><td>単発添削 1答案3,000円、スポット相談 60分12,000円</td></tr></tbody></table></div><p>予備校の進度や使っている教材は、面談で確認したうえで重複を減らします。特定の予備校を指定したり、やめるよう勧めたりすることはありません。</p></section>
<section id="pricing-note"><h2>料金について</h2><p>専門対策の料金は、通常の継続受講と共通の5プラン（月額・税込・月4セット）です。面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円で、住んでいる場所や志望校によって料金が変わることはありません。継続の前に、単発添削（1答案3,000円）やスポット相談（60分12,000円）で試すこともできます。</p><p><a href="/pricing/">料金とプランの詳細を見る</a></p></section>
<section id="cautions"><h2>確認しておきたいこと</h2><ul><li>合格を保証するものではありません。仮面浪人での合格には、学習量と外部模試での位置の確認の両方が必要です。</li><li>大学の履修・休学・退学の手続きは、在籍大学の学務が窓口です。黒田塾は代理できません。</li><li>出願資格と提出書類は、志望大学の募集要項が正本です。年度による変更も確認してください。</li><li>大学二次試験レベルの理科（物理・化学・生物・地学）は指導対象外です。</li><li>学費と受験費用が同じ年に重なるため、始める前に家庭で費用を確認してください。</li></ul></section>
<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta"><p class="r27-kicker">LINEで無料相談・登録1分</p><h2 class="r27-heading" id="r27-cta-title">在籍したままの一年を、週単位で組み直す</h2><p class="r27-lead">時間割と昨年の答案から、使える時間と次に優先することを決めます。相談だけでも歓迎します。</p><ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li><li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li><li>退学・休学を前提にした提案はしません</li></ul><div class="r27-actions"><a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?%E4%BB%AE%E9%9D%A2%E6%B5%AA%E4%BA%BA%E3%81%AE%E5%AD%A6%E7%BF%92%E7%AE%A1%E7%90%86%E3%82%92%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82%E5%9C%A8%E7%B1%8D%E5%A4%A7%E5%AD%A6%E3%81%AE%E6%99%82%E9%96%93%E5%89%B2%E3%81%A8%E5%BF%97%E6%9C%9B%E6%A0%A1%E3%82%92%E9%80%81%E3%82%8A%E3%81%BE%E3%81%99%E3%80%82" target="_blank" rel="noopener" data-line-cta="mid-specialty-kamen-ronin" data-cta-variant="c">まずは質問だけ、LINEで送る</a><a class="r27-alt" href="/contact/?topic=specialty-kamen-ronin&amp;source=r27#consultation-flow">フォームで相談する（通話なし）</a></div><p class="r27-fact">無料・30分／オンライン（通話が苦手ならテキストのみでも可）／継続受講は月額24,000円〜（税込・月4セット）</p></section><!-- r27:cro-mid:end -->
<section id="faq"><h2>仮面浪人についてよくある質問</h2>__FAQ__</section>
<div class="cta-box"><h2>仮面浪人の一年を、出願の前に設計する。</h2><p>30分で、使える時間・出願条件・次の7日を整理します。</p><a class="btn btn-line" href="/contact/?topic=specialty-kamen-ronin-strategy&amp;source=site#consultation-flow">無料の受験戦略診断へ</a></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/specialty/ronin/">浪人生の対策（予備校併用を含む）</a><a href="/specialty/takuro/">宅浪の大学受験対策</a><a href="/specialty/saijuken/">再受験・社会人の対策</a><a href="/study-guides/gap-year-study-plan/">浪人生の勉強計画</a><a href="/study-guides/dokugaku-susumekata/">独学の進め方</a><a href="/pricing/">料金プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>
<section id="author-profile"><h2>このページの作成者</h2><p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、浪人生・再受験生の計画と答案を見てきた経験をもとに書いています。教室を持たないオンライン専業の個別指導として、通学と受験の両立についての相談を受けています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section></main>"""


def kamen_main() -> str:
    return KAMEN_MAIN.replace("__FAQ__", details(KAMEN_QA))


def kamen_graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            w = speakable_webpage(node(base, "WebPage"), path=KAMEN_PATH,
                                  title=KAMEN_TITLE, desc=KAMEN_DESC, published=TODAY,
                                  extra={"about": {"@id": SITE + KAMEN_PATH + "#service"},
                                         "author": {"@id": SITE + "/#teacher"},
                                         "significantLink": SITE + KAMEN_PATH + "#faq"})
            new.append(w)
        elif t == "FAQPage":
            new.append(faq(node(base, "FAQPage"), KAMEN_PATH, KAMEN_QA))
        elif t == "BreadcrumbList":
            new.append(breadcrumb(node(base, "BreadcrumbList"), KAMEN_PATH, [
                ("黒田塾", SITE + "/"),
                ("専門対策", SITE + "/specialty/"),
                ("仮面浪人・在学中の再受験", SITE + KAMEN_PATH),
            ]))
        elif t == "Service":
            s = node(base, "Service")
            s.update({
                "@id": SITE + KAMEN_PATH + "#service",
                "name": KAMEN_TITLE,
                "url": SITE + KAMEN_PATH,
                "description": KAMEN_DESC,
                "dateModified": TODAY,
                "serviceType": "仮面浪人・在学中の再受験の学習管理",
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": SITE + KAMEN_PATH,
                    "serviceLocation": {"@type": "VirtualLocation", "url": SITE + KAMEN_PATH},
                },
            })
            new.append(s)
        else:
            new.append(n)
    return new


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    ju = page(GUIDE_TEMPLATE,
              title=JU_FOLLOW_TITLE, desc=JU_FOLLOW_DESC, path=JU_FOLLOW_PATH,
              og_type="article", og_image=SITE + "/og/study-guides.png",
              build_graph=ju_follow_graph, main_html=ju_follow_main(),
              slug="study-guides-chugaku-juku-follow", published=TODAY,
              cta_old="private-tutoring-fees", cta_new="chugaku-juku-follow")
    km = page(SPECIALTY_TEMPLATE,
              title=KAMEN_TITLE, desc=KAMEN_DESC, path=KAMEN_PATH,
              og_type="website", og_image=SITE + "/og/university-exam.png",
              build_graph=kamen_graph, main_html=kamen_main(),
              slug="specialty-kamen-ronin", published=TODAY,
              cta_old="specialty-meiji", cta_new="specialty-kamen-ronin")

    targets = [(PUBLIC / JU_FOLLOW_PATH.strip("/") / "index.html", ju),
               (PUBLIC / KAMEN_PATH.strip("/") / "index.html", km)]
    for path, html in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        if args.check:
            print(f"{path.relative_to(PUBLIC)}: {len(html)} chars (not written)")
        else:
            path.write_text(html, encoding="utf-8")
            print(f"wrote {path.relative_to(PUBLIC)} ({len(html)} chars)")
    print(f"title/desc: ju={len(JU_FOLLOW_TITLE)}/{len(JU_FOLLOW_DESC)} "
          f"kamen={len(KAMEN_TITLE)}/{len(KAMEN_DESC)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
