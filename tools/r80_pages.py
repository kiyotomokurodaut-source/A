#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r80（2026-12-02）SEO指令書 PH-2 と対象層の追加ページを、/cases/ の外枠（head・ヘッダ・フッタ）から生成する。

    python3 tools/r80_pages.py     # public/review/・public/hoshu/・public/chiho-juku/ を書き出す

* /review/      「黒田塾 評判・やばい」への正面回答。良い点と悪い点を同じ形で並べる。
* /hoshu/       学校の授業の補習を探す保護者向け。
* /chiho-juku/  近くに塾がない・地方で塾が少ない人向け。

方針:
* H2 は質問文、その直下に40〜60字の結論文（answer-island）を置き、FAQPage の回答と一字一句そろえる。
* 料金・対応科目・受講条件は /pricing/ と /faq/ の記載だけを使う。口コミの引用・架空の数値は書かない。
* 生成後は python3 build.py --check を通す。
"""
from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-02"
LINE = "https://lin.ee/VKV65IQ"


def island(qid: str, q: str, a: str) -> str:
    return f'<h2 id="{qid}">{escape(q)}</h2><p class="answer-island"><strong>{escape(a)}</strong></p>'


def ol(rows, cls="") -> str:
    lis = "".join(f"<li><strong>{escape(t)}</strong>：{escape(d)}</li>" for t, d in rows)
    return f'<ol class="{cls}">{lis}</ol>' if cls else f"<ol>{lis}</ol>"


def table(caption: str, head: list[str], rows: list[list[str]]) -> str:
    th = "".join(f'<th scope="col">{escape(h)}</th>' for h in head)
    body = "".join(
        "<tr>" + f'<th scope="row">{escape(r[0])}</th>' + "".join(f"<td>{escape(c)}</td>" for c in r[1:]) + "</tr>"
        for r in rows
    )
    return (f'<div class="table-scroll"><table class="guide-table"><caption>{escape(caption)}</caption>'
            f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>")


def summary(items: list[str]) -> str:
    return '<div class="summary-box"><strong>このページの要点</strong><ul>' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul></div>"


def cta(heading: str, text: str, key: str) -> str:
    return (f'<div class="case-cta"><h2>{escape(heading)}</h2><p>{escape(text)}</p>'
            f'<a class="btn btn-line" data-line-cta="{key}-line-1" href="{LINE}" rel="noopener" target="_blank">無料相談を申し込む</a></div>')


def build(slug: str, title: str, desc: str, crumb: str, eyebrow: str, h1: str, lead: str,
          body: str, faqs: list[tuple[str, str, str]], related: list[tuple[str, str]], note: str) -> None:
    url = f"{SITE}/{slug}/"
    shell = (PUB / "cases" / "index.html").read_text(encoding="utf-8")
    head, rest = shell.split("<main", 1)
    _, foot = rest.split("</main>", 1)
    foot = foot.replace('data-line-cta="sticky-cases"', f'data-line-cta="sticky-{slug}"')

    old_title = re.search(r"<title>(.*?)</title>", head).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
    head = head.replace(old_title, title).replace(old_desc, desc)
    head = head.replace(f"{SITE}/cases/", url).replace("/cases/index.md", f"/{slug}/index.md")
    head = head.replace(f"{SITE}/og/cases.png", f"{SITE}/og-card.png")
    head = re.sub(r'<meta content="[0-9-]+" name="last-modified"/>', f'<meta content="{TODAY}" name="last-modified"/>', head)

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    graph = json.loads(m.group(1))
    common = [n for n in graph["@graph"] if n["@type"] in ("WebSite", "EducationalOrganization", "Person")]
    nodes = [
        {"@type": "WebPage", "@id": f"{url}#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": "ja",
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box", ".answer-island"]},
         "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#organization"},
         "author": {"@id": f"{SITE}/#teacher"}, "breadcrumb": {"@id": f"{url}#breadcrumb"},
         "mainEntity": {"@id": f"{url}#faq"}, "dateModified": TODAY},
        {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
        {"@type": "FAQPage", "@id": f"{url}#faq", "url": url, "inLanguage": "ja", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in faqs]},
    ]
    head = head[:m.start(1)] + json.dumps({"@context": "https://schema.org", "@graph": nodes + common},
                                          ensure_ascii=False, separators=(",", ":")) + head[m.end(1):]

    rel = "".join(f'<a href="{h}">{escape(t)}</a>' for h, t in related)
    main = (f'<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
            f'<li><a href="/">黒田塾</a></li><li aria-current="page">{escape(crumb)}</li></ol></nav>'
            f'<div class="wrap cases-intro"><p class="eyebrow">{escape(eyebrow)}</p><h1>{escape(h1)}</h1>'
            f'<p class="lead">{escape(lead)}</p>{body}<p class="editorial-note">{escape(note)}</p></div>'
            f'<nav aria-label="関連ページ" class="r15-related">{rel}</nav></main>')
    out = PUB / slug / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(head + main + foot, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


# ---------------------------------------------------------------- /review/
def review() -> None:
    f = [
        ("q-reviews", "黒田塾の口コミは掲載していますか？",
         "このページは代表の黒田清友による自己評価で、口コミの引用ではありません。架空や謝礼つきの口コミは載せません。"),
        ("q-good", "黒田塾の良い点は何ですか？",
         "良い点は、東大教育学部卒の黒田清友が交代なしで全回を担当し、全国どこからでも月額24,000円から受講できることです。"),
        ("q-bad", "黒田塾の悪い点は何ですか？",
         "悪い点は、教室・自習室がなく、大学二次試験レベルの理科は対象外で、講師が1人のため別の先生に替える選択肢がないことです。"),
        ("q-fit", "黒田塾はどんな人に向いていますか？",
         "黒田塾が向いているのは、自習室よりも学習計画と答案添削を必要とし、同じ講師に継続して見てもらいたい人です。"),
        ("q-yabai", "「黒田塾 やばい」と検索すると何が出てきますか？",
         "「黒田塾」という名前の塾や講座は複数あり、運営者は別です。当塾の公式サイトは kurodaschool.jp だけです。"),
    ]
    good = [
        ("担当が交代しない", "授業・学習計画・答案添削を黒田清友が直接担当します。登録講師から都度割り当てる形ではありません。"),
        ("東大教育学部卒の代表が教える", "東京大学文科二類に現役合格し、教育学部を卒業した代表本人が指導します。累計50人以上を指導し、合格実績は東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数です。"),
        ("全国どこからでも受講できる", "オンライン専業のため通塾時間がかかりません。全国47都道府県から受講でき、不登校・通信制の方も相談できます。"),
        ("料金を税込で全部公開している", "継続受講は月額24,000円〜104,990円の5プラン（税込・月4セット）。入会金はありません。"),
        ("契約の前に試せる", "体験授業は1時間3,000円、単発添削は1答案3,000円、スポット相談は60分12,000円。継続受講を前提にせず頼めます。"),
        ("回数を一律に勧めない", "受験学年だから週3回、のような勧め方はしません。使える時間と課題の量を照合して回数を決めます。"),
        ("相談の返信が早い", "公式LINEの返信は原則24時間以内。無料相談は30分で、保護者だけの相談もできます。"),
    ]
    bad = [
        ("教室・自習室がない", "オンライン専業で、常設の教室・自習室はありません（東京都内での対面授業・出講は応相談）。通塾の必要はなく、校舎の自習室や、周りと競い合う環境が必要な人には向きません。"),
        ("大学二次レベルの理科は対象外", "理科は中学受験・高校受験と、大学受験の基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）までです。大学二次試験の物理・化学・生物などは指導していません。"),
        ("講師を替える選択肢がない", "講師は黒田清友1人です。複数講師の塾のように、相性で別の先生へ切り替えることはできません。"),
        ("授業にはパソコンかタブレットが要る", "相談はスマートフォンだけでもできますが、授業では画面共有を使うため、パソコンまたはタブレットを推奨しています。"),
        ("授業のみプランは課題管理が限られる", "授業のみ（週1回）は定期面談がないため、宿題や課題をどこまで管理するかは契約前に確認します。"),
        ("契約条件の一部がサイト上で確定していない", "振替・欠席・解約・支払い方法の条件は、サイトでは確定させず、契約前に個別に確認しています。"),
        ("画面越しの限界がある", "通信環境に左右され、対面より表情の変化に気づきにくい面があります。接続が不安な場合は事前に確認します。"),
    ]
    fit = [
        ["自習室・対面の競争環境", "必要ない", "必要"],
        ["学習計画と答案添削", "重視したい", "授業だけ受けられればよい"],
        ["講師", "同じ人に継続して見てほしい", "複数の講師から選びたい"],
        ["理科（大学二次レベル）", "受講科目に入らない", "黒田塾で受けたい"],
        ["通塾", "時間をかけたくない・難しい", "教室に通いたい"],
    ]
    names = [
        "行政書士向けの相続・離婚実務講座「黒田塾」（kurodajuku.com）",
        "茨城県水戸市の個別指導塾「黒田学習塾」「オンライン黒田塾」",
        "福岡県福岡市の医療コンサルティング会社「株式会社総合医療コンサルタント黒田塾」",
        "大阪府大阪市生野区の集団指導塾「黒田進学ゼミ」",
    ]
    d = {k: (q, a) for k, q, a in f}
    body = (
        summary([
            "代表の黒田清友が、良い点7つと悪い点7つを同じ形で書いています（口コミの引用ではありません）",
            "良い点：交代なしの固定担当、合格実績は東大・慶應・医学部など多数、全国から受講可、体験授業は1時間3,000円",
            "悪い点：教室・自習室なし、大学二次レベルの理科は対象外、講師を替えられない、授業にはパソコンかタブレットが要る",
        ])
        + island("q-reviews", *d["q-reviews"])
        + '<p>第三者サイトの口コミを取りまとめて掲載する仕組みは、まだ整えていません。入塾を考えている方が判断を誤らないよう、料金ページ・よくある質問・講師紹介に書いている事実をもとに、良い点と悪い点を並べました。気になる点は、<a href="/contact/">30分の無料相談</a>でそのまま質問できます。</p>'
        + island("q-good", *d["q-good"]) + ol(good, "review-good")
        + '<p>料金の内訳は<a href="/pricing/">料金ページ</a>、講師の経歴は<a href="/about/">講師紹介</a>、指導の例は<a href="/cases/">指導事例</a>で確認できます。</p>'
        + island("q-bad", *d["q-bad"]) + ol(bad, "review-bad")
        + '<p>対応科目と契約前の確認事項は<a href="/faq/">よくある質問</a>にまとめています。</p>'
        + island("q-fit", *d["q-fit"]) + table("黒田塾が向いている人・向いていない人", ["比べること", "向いている人", "向いていない人"], fit)
        + island("q-yabai", *d["q-yabai"])
        + "<p>「やばい」という検索語だけでは、良い意味なのか悪い意味なのかは分かりません。評判を調べるときは、まず運営者と公式サイトが同じかを確かめてください。次の塾・講座・法人は、黒田清友の黒田塾とは資本・運営・提携の関係がありません。</p><ul>"
        + "".join(f"<li>{escape(n)}</li>" for n in names)
        + '</ul><p>当塾の連絡先は、このサイトの<a href="/contact/">お問い合わせページ</a>・公式LINE・<a href="/pricing/">料金ページ</a>に載せている電話番号だけです。</p>'
        + cta("悪い点も含めて、自分に合うかを確かめる",
              "志望校・学年・困っている科目・使える時間を送っていただければ、黒田塾が合うかどうかも含めて30分で整理します。合わないと判断した場合は、そのままお伝えします。", "review")
    )
    build("review",
          "黒田塾の評判・口コミは？良い点と悪い点を代表が正直に整理｜黒田塾",
          "黒田塾の評判を、代表の黒田清友が良い点7つ・悪い点7つで正直に整理しました。講師1人の固定担当、月額24,000円からの料金公開、体験授業は1時間3,000円。自習室なし・大学二次の理科は対象外などの弱点も書いています。",
          "評判・良い点と悪い点", "REPUTATION", "黒田塾の評判：良い点と悪い点",
          "黒田塾は、黒田清友が一人で全回を担当するオンライン個別指導塾で、向く人と向かない人がはっきり分かれます。",
          body, f, [("/faq/", "よくある質問"), ("/pricing/", "料金"), ("/cases/", "指導事例"), ("/about/", "講師紹介")],
          "このページは黒田塾の代表・黒田清友が書いた自己評価です。生徒・保護者の発言の引用ではなく、サイトに書いていない条件を補って書くことはしていません。内容確認日：2026年12月2日。")


# ---------------------------------------------------------------- /hoshu/
def hoshu() -> None:
    f = [
        ("q-diff", "補習塾と受験塾は何が違いますか？",
         "補習塾は学校の授業の理解と定期テストを、受験塾は入試の合格を目標にします。黒田塾はどちらにも対応します。"),
        ("q-what", "黒田塾の補習では何をしますか？",
         "黒田塾の補習では、つまずいた単元まで戻って学校の教科書やワークで解き直し、授業に追いつくまで進めます。"),
        ("q-sansu", "算数が嫌いな子でも大丈夫ですか？",
         "大丈夫です。黒田塾には、算数が嫌いだった子が算数を好きになるまで伴走した指導経験が豊富にあります。"),
        ("q-scope", "補習で対応している学年と科目は？",
         "小学生から高校生まで、英語・算数（数学）・国語・社会に対応します。理科は高校受験の全範囲と、大学受験の基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）までです。"),
        ("q-price", "オンライン補習の料金はいくらですか？",
         "体験授業は1時間3,000円です。継続は授業のみ週1回の月額30,000円（税込・90分×月4回）から選べます。"),
    ]
    d = {k: (q, a) for k, q, a in f}
    steps = [
        ("止まっている単元を見つける", "学校のテストやワークの間違いから、どの学年のどの単元で止まっているかを確かめます。"),
        ("分かるところまで戻る", "学年にこだわらず、自力で解ける所まで戻ってから積み上げ直します。"),
        ("学校の教材で解き直す", "教科書・学校のワーク・プリントを優先して使い、授業とテストに直接つながる形で練習します。"),
        ("定期テストの前に仕上げる", "テスト範囲と日程から逆算して、何をいつまでに終えるかを決めます。"),
        ("次の授業までの課題を決める", "量は使える時間に合わせ、終わりの条件まで決めて渡します。"),
    ]
    sansu = [
        ("1問を小さく分ける", "式や考え方を一度に教えず、できる手順まで区切って一つずつ確かめます。"),
        ("図にしてから考える", "文章題は図や表に置き換えて、何を求めるのかを目で見える形にします。"),
        ("できたことを言葉で返す", "正解したときに、どこが良かったのかを具体的に伝え、次も同じ手順を使えるようにします。"),
    ]
    diff = [
        ["目標", "学校の授業の理解・定期テスト・内申", "入試の合格"],
        ["教材", "教科書・学校のワーク・プリント", "入試問題・過去問・塾の教材"],
        ["進め方", "学校の進度に合わせる", "入試日から逆算する"],
        ["黒田塾では", "補習として受講できる", "中学受験・高校受験・大学受験として受講できる"],
    ]
    price = [
        ["体験授業", "1時間 3,000円", "授業の進め方と、画面越しの授業が合うかを確かめる"],
        ["授業のみ（週1回）", "月額 30,000円", "90分の個別授業を週1回（月4回）。定期面談なし"],
        ["面談＋授業（週1回）", "月額 54,990円", "週1回の30分面談と90分授業。学習計画と課題の管理つき"],
        ["面談のみ", "月額 24,000円", "30分面談を月4回。授業はせず、家庭学習の計画と確認だけ"],
    ]
    body = (
        summary([
            "学校の授業の復習・苦手科目のやり直し・定期テスト対策を、黒田清友がオンラインで1対1で担当します",
            "算数が嫌いだった子が算数を好きになるまで伴走した指導経験が豊富にあります",
            "体験授業は1時間3,000円、継続は月額24,000円から（税込）。保護者だけの無料相談もできます",
        ])
        + island("q-diff", *d["q-diff"]) + table("補習塾と受験塾の違い", ["比べること", "補習", "受験対策"], diff)
        + '<p>補習塾そのものの選び方は<a href="/study-guides/hoshu-juku/">補習塾とは（進学塾との違い・選び方）</a>で詳しく説明しています。</p>'
        + island("q-what", *d["q-what"]) + ol(steps)
        + '<p>学校や他の塾の教材を優先する使い方もできます。塾との併用の考え方は<a href="/faq/">よくある質問</a>にまとめています。</p>'
        + island("q-sansu", *d["q-sansu"])
        + "<p>算数が苦手な子の多くは、どこかの単元で一度分からなくなったまま先へ進んでいます。黒田塾では、次の3つを繰り返して「分かる」「できる」を取り戻します。</p>"
        + ol(sansu)
        + '<p>中学受験の塾の宿題が回らない場合は、<a href="/junior-homework-support/">中学受験の算数・塾の宿題の整理</a>で進め方を案内しています。</p>'
        + island("q-scope", *d["q-scope"])
        + "<p>指導は全回、東京大学教育学部卒の黒田清友が担当します。授業はビデオ通話で行い、答案や学校のプリントは写真で共有します。授業では画面共有を使うため、パソコンまたはタブレットを推奨しています。</p>"
        + island("q-price", *d["q-price"]) + table("補習で使えるプラン（税込）", ["プラン", "料金", "内容"], price)
        + '<p>すべてのプランと単発メニューは<a href="/pricing/">料金ページ</a>で確認できます。入会金はありません。</p>'
        + cta("お子さまの「分からない」がどこからか、30分で整理します",
              "学年・困っている科目・最近のテストの結果を送っていただければ、どの単元から戻ればよいかをお伝えします。保護者の方だけでの相談もできます。", "hoshu")
    )
    build("hoshu",
          "補習塾をオンラインで｜学校の授業の復習と苦手克服の個別指導｜黒田塾",
          "学校の授業の補習・苦手科目のやり直し・定期テスト対策を、東大教育学部卒の黒田清友がオンラインで1対1で担当。算数が嫌いな子が好きになった指導経験も豊富です。体験授業は1時間3,000円、月額24,000円から。",
          "補習（学校の授業の復習）", "SUPPLEMENTARY LESSONS", "学校の授業の補習：オンライン個別指導",
          "黒田塾の補習は、学校の授業の復習と苦手科目のやり直しを、黒田清友がオンラインで1対1で担当する個別指導です。",
          body, f,
          [("/for-parents/", "保護者の方へ"), ("/junior-homework-support/", "中学受験の宿題整理"), ("/math-support/", "数学が解けない方へ"), ("/pricing/", "料金"), ("/review/", "黒田塾の評判")],
          "このページは黒田塾の代表・黒田清友が書いています。料金と対応科目は料金ページ・よくある質問の記載に合わせています。内容確認日：2026年12月2日。")


# ---------------------------------------------------------------- /chiho-juku/
def chiho() -> None:
    f = [
        ("q-options", "近くに塾がないとき、どんな選択肢がありますか？",
         "選択肢は、遠くの塾に通う・映像授業・オンラインの個別指導の3つです。質問と添削まで受けたいならオンライン個別が合います。"),
        ("q-goal", "地方からでも東大・早慶・MARCHを目指せますか？",
         "目指せます。必要なのは志望校の出題に合わせた計画と添削で、教室の近さではありません。オンラインで十分に補えます。"),
        ("q-need", "オンライン塾を始めるのに何が必要ですか？",
         "必要なのは、ビデオ通話ができる端末とインターネット接続だけです。授業ではパソコンまたはタブレットを推奨しています。"),
        ("q-start", "どうやって始めればよいですか？",
         "まず30分の無料相談で状況を整理し、必要なら1時間3,000円の体験授業で、画面越しの授業が合うかを確かめてください。"),
    ]
    d = {k: (q, a) for k, q, a in f}
    options = [
        ["遠くの塾に通う", "往復の移動時間がかかる", "対面で質問できる", "部活や家の手伝いとの両立が難しくなりやすい"],
        ["映像授業", "移動なし", "質問の仕組みはサービスによる", "答案を見てもらう機会が少ないと、記述・論述が伸びにくい"],
        ["オンライン個別指導", "移動なし", "その場で質問できる", "通信環境に左右される"],
    ]
    plan = [
        ("志望校の出題を先に確かめる", "東大・早慶・MARCHは大学ごと、学部ごとに出題も配点も違います。最初に、何点をどの科目で取るかを決めます。"),
        ("週ごとの計画を立てる", "1日を埋める時間割ではなく、週ごとに終わったかどうかを確かめられる計画にします。"),
        ("答案を写真で送って添削を受ける", "記述・英作文・小論文は、答案を見てもらう回数で伸び方が変わります。写真で送れば距離は関係ありません。"),
        ("模試と共通テストの会場・日程を早めに押さえる", "会場が遠い場合は、移動や宿泊の段取りを含めて早めに予定に入れます。"),
    ]
    body = (
        summary([
            "近くに塾がなくても、オンラインなら東大教育学部卒の黒田清友に1対1で教わることができます",
            "全国47都道府県から受講でき、授業・学習計画・答案添削を同じ講師が担当します",
            "無料相談は30分、体験授業は1時間3,000円、継続は月額24,000円から（税込）",
        ])
        + island("q-options", *d["q-options"])
        + table("近くに塾がないときの選択肢", ["選択肢", "移動", "質問", "気をつけること"], options)
        + island("q-goal", *d["q-goal"]) + ol(plan)
        + '<p>志望校別の対策は<a href="/todai-juku/">東大受験</a>・<a href="/specialty/sokei-juku/">早慶対策</a>・<a href="/specialty/march/">MARCH対策</a>のページで、地方からの進め方は<a href="/study-guides/chihou-online-strategy/">地方から東大・京大・早慶を目指すオンライン学習戦略</a>で詳しく説明しています。</p>'
        + island("q-need", *d["q-need"])
        + "<p>答案は写真またはファイルで共有します。相談だけならスマートフォンでもできます。通話の手段は受講前に確認します。</p>"
        + island("q-start", *d["q-start"])
        + '<p>料金は<a href="/pricing/">料金ページ</a>に、都道府県ごとの大学と受験の事情は<a href="/area/">対応エリア</a>にまとめています。中学受験・高校受験の相談もできます。</p>'
        + cta("住んでいる場所で、受けられる指導を諦めない",
              "学年・志望校・今の成績と、使える時間を送ってください。近くに塾がない状況から、何をどの順番で進めればよいかを30分で整理します。", "chiho")
    )
    build("chiho-juku",
          "近くに塾がない・田舎で塾が少ない人のオンライン塾｜東大卒が全回担当｜黒田塾",
          "近くに塾がない地域でも、東大教育学部卒の黒田清友にオンラインで1対1の受験指導を受けられます。全国47都道府県から受講でき、東大・早慶・MARCH・中学受験に対応。体験授業は1時間3,000円です。",
          "近くに塾がない方へ", "NO JUKU NEARBY", "近くに塾がない人のためのオンライン塾",
          "近くに塾がない地域でも、黒田塾ならオンラインで東大教育学部卒の講師から1対1の受験指導を受けられます。",
          body, f,
          [("/area/", "対応エリア"), ("/online-tutoring/", "オンライン受講"), ("/juku/", "塾を探している方へ"), ("/pricing/", "料金"), ("/review/", "黒田塾の評判")],
          "このページは黒田塾の代表・黒田清友が書いています。料金と受講条件は料金ページ・よくある質問の記載に合わせています。内容確認日：2026年12月2日。")


if __name__ == "__main__":
    review()
    hoshu()
    chiho()
