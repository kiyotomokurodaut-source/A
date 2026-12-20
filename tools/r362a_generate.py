#!/usr/bin/env python3
"""r362a ウェーブA: 検索意図の網羅（新規52ページ＋既存強化＋ハブ配線＋診断プリフィル）。

既存の最新型ページ（specialty/igakubu-eigo）の head/header/footer/エンティティ
JSON-LD を土台に、title/H1/冒頭結論/本文/FAQ3問（可視=JSON-LD一致）/LINE CTA/
志望校名入り文言/関連リンクを持つページを生成する。index.md も同時生成。
料金・合格実績は確定表記のみ。相場系は出典なしの数値を断定せず、内訳と
総額の計算方法＋黒田塾の実料金で答える。
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
DATE = "2026-12-20"
LINE = "https://lin.ee/VKV65IQ"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r362a_pages_a import PAGES_A  # noqa: E402
from r362a_pages_b import PAGES_B  # noqa: E402

PAGES = PAGES_A + PAGES_B

PRICING = (
    "継続受講は月額24,000円（面談のみ）・30,000円（授業のみ・週1回）・"
    "54,990円〜104,990円（面談＋授業・週1〜3回）の5プラン（税込・月4セット）で、"
    "入塾金はありません。単発の答案添削は1答案3,000円、スポット相談は60分12,000円で、"
    "単独でも頼めます。料金の正本は料金・プランのページです。"
)
RECORD = (
    "黒田塾は、東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した"
    "黒田清友が一人で運営するオンライン個別指導塾です。指導実績は累計50人以上、"
    "合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・"
    "外国語大学など多数で、明治・法政は推薦入試での合格実績、国際校への合格実績、"
    "英語ゼロから外国語大学に合格した生徒の実績もあります"
    "（合格を保証するものではありません）。"
)

# --- テンプレート（head の資産・header・footer・エンティティノードを借用） ---
_tpl = (PUBLIC / "specialty/igakubu-eigo/index.html").read_text(encoding="utf-8")
_head_tpl = _tpl[: _tpl.find("</head>")]
_header = _tpl[_tpl.find("<body>") : _tpl.find("<main")]
_footer = _tpl[_tpl.find("</main>") + len("</main>") :]
_ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', _tpl, re.S).group(1))
ENTITY_NODES = [n for n in _ld["@graph"] if n.get("@id", "").endswith(("#website", "#organization", "#teacher"))]
assert len(ENTITY_NODES) == 3

SECTION_CRUMB = {
    "hikaku": ("塾の形態比較・費用", "/hikaku/"),
    "study-guides": ("学習ガイド", "/study-guides/"),
    "specialty": ("大学受験の専門対策", "/specialty/"),
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_head(p: dict) -> str:
    url = f"{SITE}/{p['path']}/"
    title, desc = p["title"], p["desc"]
    assert 12 <= len(title) <= 42, (p["path"], len(title), title)
    assert 60 <= len(desc) <= 130, (p["path"], len(desc), desc)
    head = _head_tpl
    # title / description / canonical / og / twitter / lastmod / md alternate を差し替え
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head, count=1)
    head = head.replace(
        "https://kurodaschool.jp/specialty/igakubu-eigo/", url
    ).replace("/specialty/igakubu-eigo/index.md", f"/{p['path']}/index.md")
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', _head_tpl).group(1)
    head = head.replace(old_desc, esc(desc))
    old_title = re.search(r"<title>([^<]*)</title>", _head_tpl).group(1)
    head = head.replace(old_title, esc(title))
    # JSON-LD を組み直す
    crumb_name, crumb_url = SECTION_CRUMB[p["path"].split("/")[0]]
    faqs = p["faqs"] + [("料金と相談の方法を教えてください。", PRICING + f"公式LINEで「{p['line']}」と送っていただければ、相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。")]
    p["_faqs_full"] = faqs
    graph = [
        {
            "@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title,
            "description": desc, "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
            "isPartOf": {"@id": SITE + "/#website"},
            "breadcrumb": {"@id": url + "#breadcrumb"},
            "mainEntity": {"@id": url + "#article"},
            "datePublished": DATE, "dateModified": DATE,
            "publishingPrinciples": SITE + "/about/#editorial-policy",
            "reviewedBy": {"@id": SITE + "/#teacher"},
            "author": {"@id": SITE + "/#teacher"},
        },
        {
            "@type": "Article", "image": SITE + "/og/university-exam.png",
            "@id": url + "#article", "headline": title, "description": desc,
            "inLanguage": "ja", "mainEntityOfPage": {"@id": url + "#webpage"},
            "author": {"@id": SITE + "/#teacher"},
            "publisher": {"@id": SITE + "/#organization"},
            "isAccessibleForFree": True, "datePublished": DATE, "dateModified": DATE,
            "keywords": p["keywords"],
        },
        {
            "@type": "BreadcrumbList", "@id": url + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": crumb_name, "item": SITE + crumb_url},
                {"@type": "ListItem", "position": 3, "name": p["query"], "item": url},
            ],
        },
        {
            "@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        },
    ] + ENTITY_NODES
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: f'<script type="application/ld+json">{ld}</script>', head, count=1, flags=re.S)
    # header 内の topic 参照を差し替え
    header = _header.replace("study-guides-kyotsu-6weeks-student", p["path"].replace("/", "-"))
    header = header.replace("study-guides/kyotsu-6weeks-student-line-1", p["path"].replace("/", "-") + "-line-1")
    return head + "</head>" + header


def build_main(p: dict) -> str:
    crumb_name, crumb_url = SECTION_CRUMB[p["path"].split("/")[0]]
    slug = p["path"].replace("/", "-")
    out = [f'<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
           f'<li><a href="/">黒田塾</a></li><li><a href="{crumb_url}">{crumb_name}</a></li>'
           f'<li aria-current="page">{esc(p["query"])}</li></ol></nav>']
    out.append(f"<h1>{esc(p['h1'])}</h1>")
    out.append(f'<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜'
               f'公開日：<time datetime="{DATE}">2026年12月20日</time> ｜ 更新日：<time datetime="{DATE}">2026年12月20日</time></p>')
    out.append(f'<p class="intro">{esc(p["intro"])}</p>')
    bullets = "".join(f"<li>{esc(b)}</li>" for b in p["bullets"])
    out.append(f'<div class="summary-box"><strong>この記事の要点</strong><ul>{bullets}</ul></div>')
    toc = "".join(f'<li><a href="#sec-{i+1}">{esc(s[0])}</a></li>' for i, s in enumerate(p["sections"]))
    toc += '<li><a href="#sec-juku">黒田塾の進め方と料金</a></li><li><a href="#faq">よくある質問</a></li>'
    out.append(f'<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc}</ol></nav>')
    for i, (h2, paras, table) in enumerate(p["sections"]):
        out.append(f'<section id="sec-{i+1}"><h2>{esc(h2)}</h2>')
        for para in paras:
            out.append(f"<p>{esc(para)}</p>")
        if table:
            cap, head_row, rows = table
            th = "".join(f'<th scope="col">{esc(c)}</th>' for c in head_row)
            trs = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="table-scroll"><table class="guide-table"><caption>{esc(cap)}</caption>'
                       f"<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>")
        out.append("</section>")
    # 黒田塾の進め方と料金
    shindan = ""
    if p.get("shindan"):
        shindan = f' <a href="/shindan/?target={p["shindan"]}">簡易診断で現在地を確認する（{esc(p["query"])}）</a>'
    out.append(
        f'<section id="sec-juku"><h2>{esc(p["query"])}で迷ったら、東大卒塾長一人が最初から最後まで直接指導する黒田塾へ</h2>'
        f"<p>{RECORD}</p>"
        f'<p>料金は<a href="/pricing/">料金・プラン</a>が正本で、{PRICING}45分の無料相談（オンライン）で、'
        f"志望校名と現在の成績・答案、次の7日を整理します。</p>"
        f'<p>公式LINEで「{esc(p["line"])}」と送ってください。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
        f'<p><a class="btn btn-line" data-line-cta="{slug}-line" href="{LINE}" rel="noopener" target="_blank">'
        f'LINEで無料相談する（{esc(p["query"])}）</a>{shindan}</p></section>'
    )
    rel = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in p["related"])
    out.append(f'<section id="related"><h2>関連ページ</h2><ul>{rel}</ul></section>')
    faq_html = "".join(
        f'<details class="answer-box"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for q, a in p["_faqs_full"]
    )
    out.append(f'<section id="faq"><h2>よくある質問</h2>{faq_html}</section>')
    out.append(
        f'<div class="cta-box"><h2>{esc(p["query"])}の相談を、現在地から組み直す。</h2>'
        f'<p>45分の無料相談（オンライン）で、志望校と現在の成績・答案、次の7日を整理します。'
        f'公式LINEで「{esc(p["line"])}」と送ってください。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
        f'<a class="btn btn-line" data-line-cta="{slug}-line-2" href="{LINE}" rel="noopener" target="_blank">無料相談を申し込む</a>'
        f'<p><a href="/contact/?topic={slug}&amp;source=site#consultation-flow" rel="nofollow">45分の無料相談の申し込み方法を見る</a></p></div>'
    )
    out.append(
        '<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。'
        '東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業。累計50人以上を指導してきました。'
        '合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数で、'
        '明治・法政は推薦入試での合格実績、国際校への合格実績、英語ゼロから外国語大学に合格した生徒の実績もあります。'
        '教育メディア「みんなの学校新聞」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>'
        '<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>'
    )
    out.append("</main>")
    footer = _footer.replace("specialty-igakubu-eigo", slug)
    return "".join(out) + footer


def build_md(p: dict) -> str:
    lines = [
        "---",
        f'title: "{p["title"]}"',
        f'url: "{SITE}/{p["path"]}/"',
        f'description: "{p["desc"]}"',
        f'updated: "{DATE}"',
        'source: "このMarkdownはHTML版から自動生成しています。表示はHTML版が正本です。"',
        "---",
        f"# {p['h1']}",
        "",
        "執筆・監修： [黒田清友](https://kurodaschool.jp/about/)（東京大学教育学部卒・黒田塾代表）｜公開日：2026年12月20日 ｜ 更新日：2026年12月20日",
        "",
        p["intro"],
        "",
        "**この記事の要点**",
        "",
    ]
    lines += [f"- {b}" for b in p["bullets"]] + [""]
    for h2, paras, table in p["sections"]:
        lines += [f"## {h2}", ""]
        for para in paras:
            lines += [para, ""]
        if table:
            cap, head_row, rows = table
            lines += [f"*{cap}*", "", "| " + " | ".join(head_row) + " |",
                      "| " + " | ".join("---" for _ in head_row) + " |"]
            lines += ["| " + " | ".join(r) + " |" for r in rows] + [""]
    lines += [
        f"## {p['query']}で迷ったら、東大卒塾長一人が最初から最後まで直接指導する黒田塾へ",
        "", RECORD, "",
        f"料金は[料金・プラン]({SITE}/pricing/)が正本で、{PRICING}",
        "",
        f"公式LINE（{LINE}）で「{p['line']}」と送ってください。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。",
        "", "## 関連ページ", "",
    ]
    lines += [f"- [{t}]({SITE}{u})" for u, t in p["related"]]
    lines += ["", "## よくある質問", ""]
    for q, a in p["_faqs_full"]:
        lines += [f"### {q}", "", a, ""]
    return "\n".join(lines) + "\n"


def generate_pages() -> list[str]:
    made = []
    for p in PAGES:
        d = PUBLIC / p["path"]
        if (d / "index.html").exists():
            # 再実行時: FAQ全文だけ組み直してスキップ
            build_head(p)
            continue
        d.mkdir(parents=True, exist_ok=True)
        html_text = build_head(p) + build_main(p)
        (d / "index.html").write_text(html_text, encoding="utf-8")
        (d / "index.md").write_text(build_md(p), encoding="utf-8")
        made.append(p["path"])
    return made


# --- ハブ・関連ページへの内部リンク配線（r362a マーカー、冪等） ---
WIRE = {
    # hub path -> (見出し, [(url, anchor), ...])
    "hikaku": ("塾の選び方・料金・比較の新着ガイド", [
        ("/hikaku/online-juku-osusume/", "オンライン塾 おすすめの選び方"),
        ("/hikaku/kobetsu-juku-osusume/", "個別指導塾 おすすめの選び方"),
        ("/hikaku/online-kateikyoshi-osusume/", "オンライン家庭教師 おすすめの選び方"),
        ("/hikaku/shudan-juku-osusume/", "集団塾 おすすめはどんな子か"),
        ("/hikaku/oote-vs-kojinjuku/", "大手塾と個人塾の違い"),
        ("/hikaku/kateikyoshi-ryoukin-souba/", "家庭教師 料金 相場の読み方"),
        ("/hikaku/juku-dai-souba/", "塾代 相場と年間総額の計算"),
        ("/hikaku/nyujukukin-souba/", "入塾金 相場と入塾金なしの塾"),
        ("/hikaku/juku-hikaku-site/", "塾 比較サイトの使い方"),
        ("/hikaku/juku-kengaku-shitsumon/", "塾見学・体験授業の質問リスト"),
    ]),
    "juku": ("目的・学年・悩みから塾を探す", [
        ("/hikaku/online-juku-osusume/", "オンライン塾 おすすめ"),
        ("/hikaku/kobetsu-juku-osusume/", "個別指導塾 おすすめ"),
        ("/study-guides/kou1-juku/", "高1 塾はいつから必要か"),
        ("/study-guides/kou2-juku/", "高2 塾の始め方"),
        ("/study-guides/kou3-juku/", "高3 塾は間に合うか"),
        ("/study-guides/chu3-juku/", "中3 塾の選び方"),
        ("/study-guides/shogakusei-juku/", "小学生 塾の選び方"),
        ("/study-guides/dokugaku-genkai/", "独学の限界を感じたら"),
        ("/study-guides/benkyoho-wakaranai/", "勉強法が分からないとき"),
        ("/hikaku/juku-dai-souba/", "塾代 相場"),
    ]),
    "online-juku": ("オンライン塾の選び方・地域から探す", [
        ("/hikaku/online-juku-osusume/", "オンライン塾 おすすめの選び方"),
        ("/hikaku/online-kateikyoshi-osusume/", "オンライン家庭教師 おすすめ"),
        ("/specialty/sapporo-online-juku/", "札幌 オンライン塾"),
        ("/specialty/sendai-online-juku/", "仙台 オンライン塾"),
        ("/specialty/yokohama-online-juku/", "横浜 オンライン塾"),
        ("/specialty/nagoya-online-juku/", "名古屋 オンライン塾"),
        ("/specialty/kyoto-online-juku/", "京都 オンライン塾"),
        ("/specialty/kobe-online-juku/", "神戸 オンライン塾"),
        ("/specialty/hiroshima-online-juku/", "広島 オンライン塾"),
        ("/specialty/fukuoka-online-juku/", "福岡 オンライン塾"),
    ]),
    "daigaku-juken": ("学年・偏差値・判定から対策を探す", [
        ("/study-guides/kou1-juku/", "高1 塾"),
        ("/study-guides/kou2-juku/", "高2 塾"),
        ("/study-guides/kou3-juku/", "高3 塾"),
        ("/study-guides/hensachi-40/", "偏差値40からの勉強法"),
        ("/study-guides/hensachi-60/", "偏差値60からの伸ばし方"),
        ("/study-guides/c-hantei/", "模試 C判定からの巻き返し"),
        ("/study-guides/d-hantei/", "模試 D判定からの立て直し"),
        ("/study-guides/juken-chokuzen-juku/", "受験直前に塾へ入る判断"),
        ("/study-guides/kokugo-juku/", "国語 塾"),
        ("/study-guides/joho-1-juku/", "情報Ⅰ 塾"),
    ]),
    "koko-juken": ("中3・定期テスト・内申の新着ガイド", [
        ("/study-guides/chuugakusei-juku/", "中学生 塾の選び方"),
        ("/study-guides/chu3-juku/", "中3 塾はいつから・どこがいいか"),
        ("/study-guides/teiki-test-juku/", "定期テスト 塾の使い方"),
        ("/study-guides/naishin-ten-juku/", "内申点 塾で上げられるか"),
        ("/study-guides/hensachi-40/", "偏差値40からの勉強法"),
        ("/study-guides/game-benkyo-ryoritsu/", "ゲームと勉強の両立"),
        ("/study-guides/bukatsu-to-juku/", "部活と塾の両立"),
    ]),
    "chugaku-juken": ("小学生・講習・親の悩みの新着ガイド", [
        ("/study-guides/shogakusei-juku/", "小学生 塾の選び方"),
        ("/study-guides/haruki-koshu/", "春期講習の選び方"),
        ("/study-guides/natsuki-koshu-juku/", "夏期講習 塾の選び方"),
        ("/study-guides/kodomo-juku-iyagaru/", "子どもが塾を嫌がるとき"),
        ("/study-guides/seiseki-sagatta/", "塾で成績が下がったとき"),
    ]),
    "for-parents": ("保護者の悩み別ガイド", [
        ("/study-guides/kodomo-juku-iyagaru/", "子どもが塾を嫌がる"),
        ("/study-guides/seiseki-sagatta/", "塾で成績が下がった"),
        ("/study-guides/game-benkyo-ryoritsu/", "ゲームと勉強の両立"),
        ("/hikaku/juku-dai-souba/", "塾代 相場"),
        ("/hikaku/juku-kengaku-shitsumon/", "塾見学の質問リスト"),
        ("/study-guides/futoko-juku-erabi/", "不登校の子の塾選び"),
    ]),
    "futoko": ("不登校・通信制の塾選びガイド", [
        ("/study-guides/futoko-juku-erabi/", "不登校 塾選びの基準"),
        ("/study-guides/tsushinsei-juku-erabi/", "通信制高校 塾選び"),
    ]),
    "suisen": ("推薦・総合型の書類と面接ガイド", [
        ("/study-guides/katsudo-houkokusho/", "活動報告書の書き方"),
        ("/study-guides/sogogata-presentation/", "総合型選抜 プレゼンテーション対策"),
        ("/study-guides/mensetsu-taisaku-juku/", "面接対策 塾の使い方"),
    ]),
    "subject": ("科目別に塾を探す", [
        ("/study-guides/kokugo-juku/", "国語 塾"),
        ("/study-guides/joho-1-juku/", "情報Ⅰ 塾"),
        ("/study-guides/rika-kiso-juku/", "理科基礎 塾"),
        ("/study-guides/mensetsu-taisaku-juku/", "面接対策 塾"),
    ]),
    "moshi": ("判定・偏差値別の立て直しガイド", [
        ("/study-guides/c-hantei/", "C判定からの巻き返し"),
        ("/study-guides/d-hantei/", "D判定からの立て直し"),
        ("/study-guides/hensachi-35/", "偏差値35からの勉強法"),
        ("/study-guides/hensachi-40/", "偏差値40からの勉強法"),
        ("/study-guides/hensachi-60/", "偏差値60からの伸ばし方"),
    ]),
    "area": ("主要都市のオンライン塾", [
        ("/specialty/sapporo-online-juku/", "札幌 オンライン塾"),
        ("/specialty/sendai-online-juku/", "仙台 オンライン塾"),
        ("/specialty/yokohama-online-juku/", "横浜 オンライン塾"),
        ("/specialty/nagoya-online-juku/", "名古屋 オンライン塾"),
        ("/specialty/kyoto-online-juku/", "京都 オンライン塾"),
        ("/specialty/kobe-online-juku/", "神戸 オンライン塾"),
        ("/specialty/hiroshima-online-juku/", "広島 オンライン塾"),
        ("/specialty/fukuoka-online-juku/", "福岡 オンライン塾"),
    ]),
    "study-guides": ("学年・悩み・時期から探す新着ガイド", [
        ("/study-guides/kou1-juku/", "高1 塾"),
        ("/study-guides/kou2-juku/", "高2 塾"),
        ("/study-guides/kou3-juku/", "高3 塾"),
        ("/study-guides/chuugakusei-juku/", "中学生 塾"),
        ("/study-guides/chu3-juku/", "中3 塾"),
        ("/study-guides/hensachi-40/", "偏差値40"),
        ("/study-guides/hensachi-60/", "偏差値60"),
        ("/study-guides/dokugaku-genkai/", "独学の限界"),
        ("/study-guides/benkyoho-wakaranai/", "勉強法が分からない"),
        ("/study-guides/shakaijin-juku/", "社会人 塾"),
        ("/study-guides/manabinaoshi-juku/", "学び直し 塾"),
        ("/study-guides/haruki-koshu/", "春期講習"),
        ("/study-guides/juken-go-benkyo/", "受験後の勉強"),
    ]),
}


def wire_hubs() -> list[str]:
    done = []
    for hub, (heading, links) in WIRE.items():
        hp = PUBLIC / hub / "index.html"
        h = hp.read_text(encoding="utf-8")
        if "r362a:wire:start" in h:
            continue
        items = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in links)
        block = (f'<!-- r362a:wire:start --><section id="r362a-wire"><h2>{esc(heading)}</h2>'
                 f"<ul>{items}</ul></section><!-- r362a:wire:end -->")
        # FAQ セクションの直前、なければ cta-box の直前、なければ </main> 直前
        for marker in ('<section id="faq">', '<div class="cta-box">', "</main>"):
            if marker in h:
                h = h.replace(marker, block + marker, 1)
                break
        hp.write_text(h, encoding="utf-8")
        mp = PUBLIC / hub / "index.md"
        if mp.exists():
            md = mp.read_text(encoding="utf-8")
            if "r362a:wire" not in md:
                md += f"\n## {heading}\n\n" + "\n".join(f"- [{t}]({SITE}{u})" for u, t in links) + "\n"
                mp.write_text(md, encoding="utf-8")
        done.append(hub)
    return done


# --- 既存ページ強化: exact query を title/H1 へ＋ r362a 節追加 ---
# path -> (旧title, 新title, 旧H1部分文字列, 新H1, 節見出し, [段落], [(url,anchor)])
STRENGTHEN = {
 "specialty/ronin": (
  "浪人生に強い黒田塾｜答案分析から始める個別指導",
  "浪人 塾なら黒田塾｜浪人生の答案分析と学習管理",
  "浪人生専門対策。<br/>昨年の答案を分析し、今年の計画に変える。",
  "浪人 塾は、昨年の答案を分析し、今年の計画に変える塾を。",
  "浪人 塾を探す方へ：昨年の答案分析から始める理由",
  ["浪人 塾を選ぶときに最初に確認するのは、昨年の答案と模試記録を分析して、失点の型と計画の崩れ方を特定してくれるかどうかです。昨年の計画をそのまま繰り返す形は、同じ結果になりやすくなります。黒田塾は東大教育学部卒の塾長一人が、学習計画・授業・答案添削・面談を全回担当し、浪人生の学習管理に対応します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。スポット相談（60分12,000円）で浪人の計画の組み直しだけを整理することもできます。"],
  [("/study-guides/juken-go-benkyo/","受験後の勉強と浪人の切り替え"),("/daigaku-juken/ronin/","浪人生の塾の選び方"),("/pricing/","料金・プラン")]),
 "specialty/sogogata": (
  "総合型選抜の対策・添削｜志望理由書・小論文・面接",
  "総合型選抜 塾｜志望理由書・小論文・面接の添削",
  "総合型選抜専門対策。<br/>志望理由書・小論文・面接を、一つの軸で仕上げる。",
  "総合型選抜 塾は、志望理由書・小論文・面接を一つの軸で仕上げる塾を。",
  "総合型選抜 塾を探す方へ：書類と面接を一つの軸で仕上げる",
  ["総合型選抜 塾を選ぶときに確認するのは、志望理由書・活動報告書・小論文・面接を一つの軸で一貫させて仕上げてくれるかどうかです。書類ごとに主張がずれると、面接の深掘り質問で崩れます。黒田塾は東大教育学部卒の塾長一人が、材料整理から添削、模擬面接まで全回担当します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。単発の答案添削は1答案3,000円から試せます。"],
  [("/study-guides/katsudo-houkokusho/","活動報告書の書き方"),("/study-guides/sogogata-presentation/","総合型選抜 プレゼンテーション対策"),("/study-guides/mensetsu-taisaku-juku/","面接対策 塾"),("/pricing/","料金・プラン")]),
 "specialty/suisen": (
  "学校推薦型選抜に強い黒田塾｜指定校・公募の小論文と面接",
  "学校推薦型選抜 塾｜指定校・公募の小論文と面接対策",
  "学校推薦型専門対策。<br/>評定と小論文・面接を、両立させて仕上げる。",
  "学校推薦型選抜 塾は、評定と小論文・面接を両立させる塾を。",
  "学校推薦型選抜 塾を探す方へ：評定対策と書類・面接の両立",
  ["学校推薦型選抜 塾を選ぶときに確認するのは、評定平均を守る定期テスト対策と、小論文・志望理由書・面接の準備を両立させて設計してくれるかどうかです。どちらかに寄せすぎると、校内選考や本選考で崩れます。黒田塾は東大教育学部卒の塾長一人が全回担当します。合格実績には明治・法政の推薦入試での合格があります。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/study-guides/katsudo-houkokusho/","活動報告書の書き方"),("/study-guides/mensetsu-taisaku-juku/","面接対策 塾"),("/suisen/","大学別の推薦・総合型"),("/pricing/","料金・プラン")]),
 "specialty/shoronbun": (
  "小論文に強い黒田塾｜構成と添削の専門対策",
  "小論文 塾｜構成と添削を東大卒塾長が直接指導",
  "小論文専門対策。<br/>型と材料を積み、書けるテーマを増やす。",
  "小論文 塾は、型と材料を積み、添削で書けるテーマを増やす塾を。",
  "小論文 塾を探す方へ：添削と書き直しで精度を上げる",
  ["小論文 塾を選ぶときに確認するのは、書いた答案を添削し、同じ型で書き直すまで含めて指導してくれるかどうかです。型と材料を積むだけでは、志望校のテーマで書ける形になりません。黒田塾は東大教育学部卒の塾長一人が、構成から添削まで全回担当します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。単発の答案添削は1答案3,000円から試せます。"],
  [("/study-guides/shoronbun-kakikata/","小論文の書き方"),("/study-guides/katsudo-houkokusho/","活動報告書の書き方"),("/pricing/","料金・プラン")]),
 "specialty/eigo": (
  "英語に強い黒田塾｜大学受験英語の専門対策・長文・英作文",
  "英語 塾｜大学受験英語の長文・英作文を東大卒が指導",
  "英語に強い黒田塾の英語専門対策。土台・長文・英作文を分けて、失点を止める。",
  "英語 塾は、土台・長文・英作文を分けて失点を止める塾を。",
  "英語 塾を探す方へ：土台・長文・英作文を分けて対策する",
  ["英語 塾を選ぶときに確認するのは、語彙・文法・構文の土台、長文の読み取り、英作文の添削を分けて診断してくれるかどうかです。長文演習だけを増やしても、土台の穴が原因の失点は残ります。黒田塾は東大教育学部卒の塾長一人が、答案添削まで全回担当します。英語ゼロから外国語大学に合格した生徒の実績もあります。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/subject/eigo-choubun/","英語長文の科目対策"),("/subject/eisakubun/","英作文の科目対策"),("/pricing/","料金・プラン")]),
 "specialty/sugaku": (
  "文系数学に強い黒田塾｜計算・方針・答案を分けて個別指導",
  "数学 塾｜文系数学の計算・方針・答案を個別指導",
  "文系数学に強い黒田塾の数学専門対策。計算・方針・答案を分けて、自力で解ける形へ。",
  "数学 塾は、計算・方針・答案を分けて自力で解ける形にする塾を。",
  "数学 塾を探す方へ：計算・方針・答案のどこで落とすかを分ける",
  ["数学 塾を選ぶときに確認するのは、計算の正確さ、方針の立て方、答案の書き方を分けて診断してくれるかどうかです。解説を聞いて分かった気になる形では、自力で解ける力はつきません。黒田塾は東大教育学部卒の塾長一人が、答案添削まで全回担当します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。単発の答案添削は1答案3,000円から試せます。"],
  [("/subject/math-1a/","数学ⅠAの科目対策"),("/subject/math-2b/","数学ⅡBの科目対策"),("/pricing/","料金・プラン")]),
 "specialty/shakai": (
  "社会に強い黒田塾｜日本史・世界史・地理・政経の対策",
  "社会 塾｜日本史・世界史・地理・政経の個別対策",
  "社会に強い黒田塾の社会専門対策。流れで理解し、用語を点に変える。",
  "社会 塾は、流れで理解し、用語を点に変える塾を。",
  "社会 塾を探す方へ：流れの理解と用語の定着を両立させる",
  ["社会 塾を選ぶときに確認するのは、用語の暗記だけでなく、時代や地域の流れで理解させ、資料読み取りや論述の型まで含めて指導してくれるかどうかです。黒田塾は東大教育学部卒の塾長一人が、日本史・世界史・地理・政治経済の対策を全回担当します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/subject/nihonshi/","日本史の科目対策"),("/subject/sekaishi/","世界史の科目対策"),("/subject/chiri/","地理の科目対策"),("/pricing/","料金・プラン")]),
 "specialty/tsushin-kou": (
  "通信制高校生に強い黒田塾｜大学受験とレポートの両立",
  "通信制高校 塾｜大学受験とレポートを両立させる指導",
  None, None,
  "通信制高校 塾を探す方へ：レポート締切と受験勉強の統合",
  ["通信制高校 塾を選ぶときに確認するのは、レポートの締切カレンダーと大学受験の勉強計画を一つの計画に統合してくれるかどうかです。自由度が高い分、週単位の計画と記録の仕組みが成否を分けます。黒田塾は東大教育学部卒の塾長一人が全回担当します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/study-guides/tsushinsei-juku-erabi/","通信制高校 塾選び"),("/study-guides/futoko-juku-erabi/","不登校 塾選び"),("/pricing/","料金・プラン")]),
 "futoko": (
  None, None, None, None,
  "不登校 塾選びで確認すること：ペース・担当・進学先への接続",
  ["不登校 塾選びでは、学習の再開ペースを子どもの状態に合わせられるか、担当が固定で同じ相手と話し続けられるか、通信制高校や大学進学への接続が見えるかを確認してください。黒田塾の支援は学習支援と個別指導の範囲で、医療・診断・療育の専門性や効果の保証は謳いません。",
   "黒田塾は東大教育学部卒の塾長一人が、自宅からオンラインで全回担当します。料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/study-guides/futoko-juku-erabi/","不登校 塾選びの基準"),("/study-guides/tsushinsei-juku-erabi/","通信制高校 塾選び"),("/pricing/","料金・プラン")]),
 "online-tutoring": (
  "オンライン塾の選び方と料金｜東大卒が全回担当・入塾金なし｜黒田塾",
  "オンライン家庭教師・オンライン塾の料金｜東大卒が全回担当",
  None, None,
  "オンライン家庭教師 おすすめの基準で比べる",
  ["オンライン家庭教師 おすすめの基準は、担当が固定か、学習計画と答案添削まで同じ目で見るか、料金の年間総額が見えるかです。黒田塾は東大教育学部卒の塾長本人が全回担当する個人契約型で、会社経由との違いも含めて比べられます。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/hikaku/online-kateikyoshi-osusume/","オンライン家庭教師 おすすめ"),("/hikaku/kateikyoshi-ryoukin-souba/","家庭教師 料金 相場"),("/pricing/","料金・プラン")]),
 "hikaku/kobetsu-getsu-souba": (
  "東大卒の塾長が教える個別指導塾の月額相場｜月謝平均の読み方",
  "個別指導 料金 相場｜月謝の内訳と年間総額の読み方",
  None, None,
  "個別指導 料金 相場を、年間総額で比べる",
  ["個別指導 料金 相場は、月謝の平均より、入塾金・講習費・教材費を含めた年間総額と、担当の固定・答案添削の有無で比べることが正確です。出典のない平均値は断定せず、内訳の確認方法で判断してください。",
   "黒田塾は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はなく、季節講習の追加請求もありません。"],
  [("/hikaku/kobetsu-juku-osusume/","個別指導塾 おすすめ"),("/hikaku/juku-dai-souba/","塾代 相場"),("/pricing/","料金・プラン")]),
 "study-guides/shibou-riyusho-tensaku": (
  None, None, None, None,
  "志望理由書 添削の進め方：軸の確定から書き直しまで",
  ["志望理由書 添削は、文章の直しだけでなく、志望理由の軸を確定し、活動報告書や面接と一貫させる所まで含めて進めることが要点です。黒田塾は東大教育学部卒の塾長一人が、材料整理から添削まで全回担当します。単発の答案添削は1答案3,000円から試せます。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/study-guides/katsudo-houkokusho/","活動報告書の書き方"),("/specialty/sogogata/","総合型選抜 塾"),("/pricing/","料金・プラン")]),
 "study-guides/juku-yametai": (
  None, None, None, None,
  "塾 やめたいと感じたら：辞める前に原因を分ける",
  ["塾 やめたいと感じたときは、進度・担当・宿題・生活リズムのどこが原因かを分けることが先です。条件変更で改善するかを見て、改善しない場合は転塾や形式変更を検討します。子どもが塾を嫌がる場合の原因分けも参考にしてください。",
   "黒田塾は東大教育学部卒の塾長一人が担当固定で全回指導し、宿題の量と直しの仕組みを状態に合わせて設計します。料金は月額24,000円〜・入塾金なしです。"],
  [("/study-guides/kodomo-juku-iyagaru/","子どもが塾を嫌がるとき"),("/study-guides/seiseki-sagatta/","塾で成績が下がったとき"),("/pricing/","料金・プラン")]),
 "study-guides/juku-awanai-ko": (
  None, None, None, None,
  "塾 合わないと感じたら：タイプ別の切り替え判断",
  ["塾 合わないと感じたときは、進度・担当・宿題・生活リズムのどこが合っていないかを分けることが先です。条件変更で改善するかを見て、改善しない場合は個別形式への切り替えや転塾を検討します。",
   "黒田塾は東大教育学部卒の塾長一人が担当固定で全回指導し、量と順番を子どもの状態に合わせて設計します。料金は月額24,000円〜・入塾金なしです。"],
  [("/study-guides/kodomo-juku-iyagaru/","子どもが塾を嫌がるとき"),("/hikaku/shudan-juku-osusume/","集団塾 おすすめはどんな子か"),("/pricing/","料金・プラン")]),
 "study-guides/otona-eigo-manabinaoshi": (
  None, None, None, None,
  "社会人 塾・学び直し 塾として使う場合の設計",
  ["社会人 塾として英語の学び直しを進める場合は、仕事で使う場面に合わせて読む・書く・話すの優先順位を決め、週単位の計画と記録で継続を設計することが要点です。黒田塾は東大教育学部卒の塾長一人が、計画から添削まで全回担当します。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プランで入塾金はありません。"],
  [("/study-guides/shakaijin-juku/","社会人 塾"),("/study-guides/manabinaoshi-juku/","学び直し 塾"),("/pricing/","料金・プラン")]),
 "study-guides/naishin-agekata": (
  None, None, None, None,
  "内申点 塾で設計できること：定期テストと提出物の管理",
  ["内申点 塾で設計できるのは、定期テスト2週間前の計画、提出物の期限と質の管理、答案の直しによる理解の定着です。学校の評価そのものは変えられないため、評価の材料を揃える設計として考えてください。都道府県ごとの制度確認も先に行います。",
   "黒田塾は東大教育学部卒の塾長一人が全回担当し、料金は月額24,000円〜・入塾金なしです。"],
  [("/study-guides/naishin-ten-juku/","内申点 塾"),("/study-guides/teiki-test-juku/","定期テスト 塾"),("/pricing/","料金・プラン")]),
 "study-guides/teiki-test-seiseki": (
  None, None, None, None,
  "定期テスト 塾の使い方：2週間前の計画と直しの管理",
  ["定期テスト 塾を使う場合は、テスト範囲が分かる2週間前から逆算した計画、提出物の管理、間違い直しの回転まで含めて設計してくれるかを確認してください。内申点や評定平均に直結するため、高校受験・推薦を狙う場合は特に重要です。",
   "黒田塾は東大教育学部卒の塾長一人が全回担当し、料金は月額24,000円〜・入塾金なしです。"],
  [("/study-guides/teiki-test-juku/","定期テスト 塾"),("/study-guides/naishin-ten-juku/","内申点 塾"),("/pricing/","料金・プラン")]),
 "daigaku-juken/juku-hiyou": (
  None, None, None, None,
  "塾代 相場との比べ方：年間総額と内訳で見る",
  ["大学受験の塾の費用を塾代 相場と比べるときは、月謝に講習費・教材費・模試代を加えた年間総額と、担当の固定・答案添削の有無で比べることが正確です。黒田塾は月額のみで入塾金がなく、季節講習の追加請求もありません。",
   "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）の5プラン（税込・月4セット）です。"],
  [("/hikaku/juku-dai-souba/","塾代 相場"),("/hikaku/nyujukukin-souba/","入塾金 相場"),("/pricing/","料金・プラン")]),
}


def strengthen() -> list[str]:
    done = []
    for path, spec in STRENGTHEN.items():
        hp = PUBLIC / path / "index.html"
        h = hp.read_text(encoding="utf-8")
        if "r362a:strengthen:start" in h:
            continue
        old_t, new_t, old_h1, new_h1, heading, paras, links = spec
        if old_t and new_t:
            assert old_t in h, (path, "title not found")
            h = h.replace(old_t, new_t)
        if old_h1 and new_h1:
            assert old_h1 in h, (path, "h1 not found")
            h = h.replace(old_h1, new_h1, 1)
        items = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in links)
        ps = "".join(f"<p>{esc(x)}</p>" for x in paras)
        block = (f'<!-- r362a:strengthen:start --><section id="r362a-strengthen">'
                 f"<h2>{esc(heading)}</h2>{ps}<ul>{items}</ul></section>"
                 f"<!-- r362a:strengthen:end -->")
        for marker in ('<section id="faq">', '<div class="cta-box">', "</main>"):
            if marker in h:
                h = h.replace(marker, block + marker, 1)
                break
        # last-modified / dateModified を更新
        h = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                   rf"\g<1>{DATE}\g<2>", h)
        h = re.sub(r'(<meta name="last-modified" content=")\d{4}-\d{2}-\d{2}(")',
                   rf"\g<1>{DATE}\g<2>", h)
        h = re.sub(r'("dateModified":")\d{4}-\d{2}-\d{2}(")', rf"\g<1>{DATE}\g<2>", h)
        hp.write_text(h, encoding="utf-8")
        mp = PUBLIC / path / "index.md"
        if mp.exists():
            md = mp.read_text(encoding="utf-8")
            if old_t and new_t:
                md = md.replace(old_t, new_t)
            md = re.sub(r'updated: "\d{4}-\d{2}-\d{2}"', f'updated: "{DATE}"', md, count=1)
            if "r362a:strengthen" not in md:
                md += (f"\n## {heading}\n\n" + "\n\n".join(paras) + "\n\n"
                       + "\n".join(f"- [{t}]({SITE}{u})" for u, t in links) + "\n")
            mp.write_text(md, encoding="utf-8")
        done.append(path)
    return done


# --- 診断プリフィル追加＋ハッシュ付きJS再発行 ---
def shindan_prefill() -> str:
    js_path = PUBLIC / "assets/shindan-diagnosis-r32.js"
    js = js_path.read_text(encoding="utf-8")
    additions = []
    for p in PAGES:
        if p.get("shindan") and f"'{p['shindan']}':" not in js:
            label = p["query"]
            additions.append(f" '{p['shindan']}':{{label:'{label}',level:{p.get('shindan_level') or 'null'}}},")
    if additions:
        js = js.replace("var TARGET_PREFILL={\n", "var TARGET_PREFILL={\n" + "\n".join(additions) + "\n", 1)
        js_path.write_text(js, encoding="utf-8")
    digest = hashlib.sha256(js.encode("utf-8")).hexdigest()[:12]
    hashed = PUBLIC / f"assets/shindan-diagnosis-r32-{digest}.js"
    hashed.write_text(js, encoding="utf-8")
    sp = PUBLIC / "shindan/index.html"
    s = sp.read_text(encoding="utf-8")
    s = re.sub(r"shindan-diagnosis-r32-[0-9a-f]{12}\.js", f"shindan-diagnosis-r32-{digest}.js", s)
    sp.write_text(s, encoding="utf-8")
    return digest


if __name__ == "__main__":
    made = generate_pages()
    print(f"new pages: {len(made)}")
    for m in made:
        print(" /" + m + "/")
    print("wired hubs:", wire_hubs())
    print("strengthened:", strengthen())
    print("shindan hash:", shindan_prefill())
