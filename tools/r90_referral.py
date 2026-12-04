#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r90 (2026-12-02): 紹介プログラムの案内ページ /referral/ を新設する。

生徒獲得施策・施策2「紹介プログラムの制度化」（提案書 proposal-2026-12-03.md、
本人が「3つとも進めて」と承認）。設計の正本は
~/workspace/growth-proposals/referral-program-design.md。
特典は自社サービスの無償提供のみ（単発添削1回無料券／スポット相談30分無料）、
現金・金券なし。口コミ投稿と特典は連動させないことを本文とFAQに明記する。
料金は /pricing/・/faq/ の正本どおり。入塾金は「いただいていません」と表記。
未公開ブランチ unpublished-referral-20261202 用。公開は本人の別途指示時のみ。

    python3 tools/r90_referral.py
"""
import json, pathlib, re
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-02"
TODAY_JP = "2026年12月2日"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"

def oa(msg):
    return OA + quote(msg, safe="")

def cta_card(msg, label="無料相談を申し込む"):
    return (f'<div class="cta-box"><h2>LINEで相談する（文面は入力済みです）</h2>'
            f'<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。紹介してくださった方のお名前は、文面の（紹介者名）の部分に入れ替えてください。</p>'
            f'<p class="r62-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">{label}</a>'
            f'<p>{FIVE}</p></div>')

def build_page(slug, title, desc, crumb, h1, intro, summary, toc, sections, faq, cta_msg, extra_links):
    tpl = (PUB / "juku/index.html").read_text(encoding="utf-8")
    head = tpl[:tpl.find("<main")]
    footer = tpl[tpl.find("<footer>"):]
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head, count=1, flags=re.S)
    head = head.replace("https://kurodaschool.jp/juku/", f"{SITE}/{slug}/")
    head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{desc}" name="description"/>', head, count=1)
    head = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{title}" property="og:title"/>', head, count=1)
    head = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{desc}" property="og:description"/>', head, count=1)
    head = re.sub(r'<meta content="[^"]*" name="twitter:title"/>', f'<meta content="{title}" name="twitter:title"/>', head, count=1)
    head = re.sub(r'<meta content="[^"]*" name="twitter:description"/>', f'<meta content="{desc}" name="twitter:description"/>', head, count=1)
    head = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>', f'<meta content="{TODAY}" name="last-modified"/>', head, count=1)
    head = head.replace("/juku/index.md", f"/{slug}/index.md")
    head = head.replace('data-line-cta="juku-line-1"', f'data-line-cta="{slug}-line-1"')
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    data = json.loads(m.group(1)); graph = data["@graph"]; newg = []
    for n in graph:
        t = n.get("@type")
        if t == "WebPage":
            n = {"@type":"WebPage","@id":f"{SITE}/{slug}/#webpage","url":f"{SITE}/{slug}/","name":title,"description":desc,"inLanguage":"ja",
                 "speakable":{"@type":"SpeakableSpecification","cssSelector":["h1",".summary-box"]},
                 "isPartOf":{"@id":f"{SITE}/#website"},"about":{"@id":f"{SITE}/{slug}/#service"},"author":{"@id":f"{SITE}/#teacher"},
                 "breadcrumb":{"@id":f"{SITE}/{slug}/#breadcrumb"},"datePublished":TODAY,"dateModified":TODAY}
        elif t == "BreadcrumbList":
            n = {"@type":"BreadcrumbList","@id":f"{SITE}/{slug}/#breadcrumb","itemListElement":[
                {"@type":"ListItem","position":1,"name":"黒田塾","item":f"{SITE}/"},
                {"@type":"ListItem","position":2,"name":crumb,"item":f"{SITE}/{slug}/"}]}
        elif t == "FAQPage":
            n = {"@type":"FAQPage","@id":f"{SITE}/{slug}/#faq","mainEntity":[
                {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
        elif t == "Service":
            n = {"@type":"Service","@id":f"{SITE}/{slug}/#service","name":title,"url":f"{SITE}/{slug}/",
                 "provider":{"@id":f"{SITE}/#organization"},"areaServed":"JP",
                 "availableChannel":{"@type":"ServiceChannel","serviceUrl":f"{SITE}/{slug}/","serviceLocation":{"@type":"VirtualLocation","url":f"{SITE}/{slug}/"}},
                 "description":desc,"dateModified":TODAY,"availableLanguage":"ja","serviceType":crumb}
        newg.append(n)
    payload = json.dumps({"@context":"https://schema.org","@graph":newg}, ensure_ascii=False, separators=(",",":"))
    head = head[:m.start(1)] + payload + head[m.end(1):]
    toc_html = "".join(f'<li><a href="#{sid}">{h}</a></li>' for sid,h in toc)
    body_secs = ""
    for sid,h,inner in sections:
        body_secs += f'<section id="{sid}"><h2>{h}</h2>{inner}</section>'
    faq_html = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)
    links = "".join(f'<a href="{u}">{label}</a>' for u,label in extra_links)
    main = (f'<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li aria-current="page">{crumb}</li></ol></nav>'
            f'<h1>{h1}</h1>'
            f'<p class="intro definition">黒田塾は、東京大学教育学部卒の黒田清友が授業・計画・添削の全回を担当する、オンライン専業の中学受験・大学受験個別指導塾です。</p>'
            f'<p class="intro">{intro}</p>'
            f'<p class="byline">指導担当：<a href="/about/">黒田清友（東京大学教育学部卒・黒田塾代表）</a>｜オンライン専業・全国47都道府県対応｜公開日：<time datetime="{TODAY}">{TODAY_JP}</time></p>'
            f'<div class="summary-box"><strong>このページの要点</strong><ul>{"".join(f"<li>{s}</li>" for s in summary)}</ul></div>'
            f'<nav aria-label="目次" class="r7-toc"><strong>このページで分かること</strong><ul>{toc_html}<li><a href="#faq">よくある質問</a></li></ul></nav>'
            f'{body_secs}'
            f'<section id="faq"><h2>よくある質問</h2>{faq_html}</section>'
            f'{cta_card(cta_msg)}'
            f'<nav aria-label="関連ページ" class="jump-links">{links}</nav>'
            f'</main>')
    out = PUB / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + main + footer, encoding="utf-8")
    print(slug, "built", len(head+main+footer))

# ---------------- /referral/ ----------------
R_MSG = "紹介で相談します。紹介者は（紹介者名）さんです。学年と志望校、今の悩みを相談したいです。"
build_page(
 slug="referral",
 title="紹介プログラムのご案内｜紹介した方への特典と条件｜黒田塾",
 desc="黒田塾の紹介プログラムのご案内です。在籍生・卒業生・公式LINE登録者からのご紹介で、紹介された方が無料相談を受けると、紹介した方に単発添削1回無料券かスポット相談30分無料を進呈します。入塾金はいただいていません。",
 crumb="紹介プログラム",
 h1="紹介プログラムのご案内。紹介した方へ、単発添削かスポット相談の特典をお渡しします。",
 intro="黒田塾では、在籍生・卒業生・公式LINE登録者の方からのご紹介を制度として始めました。ご紹介先の方が無料相談を受けてくださった際に、紹介してくださった方へ御礼の特典をお渡しします。特典は単発添削・スポット相談という当塾のサービスの無償提供のみで、現金や金券は使いません。このページでは、流れ・特典・条件を正確にお伝えします。",
 summary=["紹介できるのは在籍生・卒業生・公式LINE登録者・相談経験者など、当塾を知っている方",
          "紹介された方が無料相談を受けると、紹介した方に単発添削1回無料券かスポット相談30分無料を進呈",
          "口コミや評価の投稿は特典の条件ではありません"],
 toc=[("flow","紹介の流れ（4つの手順）"),("benefits","特典の内容"),("conditions","条件と上限・対象外"),("line","口コミとの線引き")],
 sections=[
  ("flow","紹介の流れ（4つの手順）",
   "<p>①<strong>紹介の案内</strong>：お知り合いに、公式LINEまたはこのページをご案内ください。あわせて公式LINEで「〇〇さんを紹介します」と一言いただけると確実です（任意）。</p>"
   "<p>②<strong>無料相談の申込</strong>：紹介された方は、無料相談の申込時に<strong>紹介してくださった方のお名前</strong>をお書きください。お名前の記入がない場合は、紹介として記録できません。</p>"
   "<p>③<strong>無料相談の実施</strong>：学年・志望校・今のお悩みをお聞きし、進め方を一緒に整理します。相談だけでも歓迎で、無理な勧誘はしません。返信は原則24時間以内です。</p>"
   "<p>④<strong>特典の付与</strong>：無料相談の実施が確認できた時点で、紹介してくださった方へ特典をお渡しします。紹介された方が入塾するかどうかは、特典の条件にはしません。</p>"),
  ("benefits","特典の内容",
   "<p><strong>紹介してくださった方へ</strong>：次のどちらか1つをお選びいただけます。<strong>単発添削1回無料券</strong>（通常は1答案3,000円・税込）、または<strong>スポット相談30分無料</strong>（通常のスポット相談は60分12,000円・税込で、その半分の時間枠です）。有効期限はお渡しした日から6か月で、ご本人とその世帯の生徒の利用に限ります。第三者への譲渡や換金はできません。</p>"
   "<p><strong>紹介された方へ</strong>：初回の無料相談と学習診断は無料です（紹介経由でなくても同じです）。入塾される場合は、初月の面談1回分を無料にします（面談を含むプランが対象です）。授業のみのプランの場合は、初月に単発添削1回を無料にします。</p>"
   "<p>継続受講の料金は<a href=\"/pricing/\">料金ページ</a>が正本です（月額24,000円〜104,990円・税込・月4セット）。黒田塾は<strong>入塾金はいただいていません</strong>ので、費用は月額のみで始められます。単発の料金は<a href=\"/faq/\">よくある質問</a>にも公開しています。</p>"),
  ("conditions","条件と上限・対象外",
   "<p>特典のお渡しは、紹介された方が無料相談を実施した時点です。申込だけ、LINE登録だけでは対象になりません。同一の方への特典のお渡しは<strong>月2件まで</strong>とします（悪用を防ぐためです）。同じ方への紹介が重なった場合は、最初に申告された方を対象にします。</p>"
   "<p>次の場合は対象外です。<strong>自分自身の紹介</strong>、<strong>同一世帯の家族内の紹介</strong>（例：兄の紹介で弟が相談・入塾する場合）、名義を変えた重複申告、営利目的で組織的に紹介を行う事業者経由の申告。虚偽の申告が分かった場合は、特典を取り消すことがあります。</p>"
   "<p>この制度は、内容の変更や終了をすることがあります。その場合は、このページで事前にお知らせします。</p>"),
  ("line","口コミとの線引き",
   "<p>この特典は、<strong>紹介という行為への御礼</strong>です。<strong>評価や口コミの投稿は特典の条件ではありません。</strong>投稿の有無や内容によって、特典が変わることはありません。</p>"
   "<p>特典を受け取った方が、ご自身の感想などを公開される場合は、黒田塾から特典を受けたことが分かるよう、その旨を添えていただけると助かります（広告表示のルールに沿うためです）。</p>"),
 ],
 faq=[
  ("誰を紹介できますか？","中学受験・高校受験・大学受験を目指すお知り合いとその保護者の方、大人の学び直しを考えている方を紹介できます。紹介してくださる方は、在籍生・卒業生・公式LINE登録者・無料相談やセミナーの参加経験者など、当塾を知っている方が対象です。"),
  ("特典はいつ、どのようにもらえますか？","紹介された方が無料相談を実施した時点で確定し、公式LINEでお渡しします。単発添削1回無料券か、スポット相談30分無料のどちらかをお選びいただけます。有効期限はお渡しした日から6か月です。"),
  ("紹介された側に、費用はかかりますか？","無料相談と学習診断は無料です。入塾される場合も、黒田塾は入塾金はいただいていませんので、費用は月額のみで始められます。継続受講の料金は料金ページが正本です（月額24,000円〜104,990円・税込・月4セット）。"),
  ("家族を紹介しても、特典はもらえますか？","同一世帯の家族内の紹介は対象外です。たとえば、兄の紹介で弟が相談・入塾する場合には特典は付きません。家族割引の制度も設けていませんので、ご了承ください。"),
  ("口コミを書かないと、特典はもらえませんか？","もらえます。評価や口コミの投稿は特典の条件ではありません。この特典は紹介という行為への御礼であり、投稿の有無や内容によって特典が変わることは一切ありません。"),
 ],
 cta_msg=R_MSG,
 extra_links=[("/pricing/","料金・プラン"),("/faq/","よくある質問"),("/contact/","相談ページ"),("/about/","講師紹介"),("/cases/","指導事例"),("/juku/","塾を探している方へ"),("/","トップページ")],
)

# サイトマップからリンクして孤立ページにしない（冪等）
sm = PUB / "site-map/index.html"
html = sm.read_text(encoding="utf-8")
if 'href="/referral/"' not in html:
    anchor = '<li><a href="/pricing/">料金</a></li>'
    assert anchor in html, "site-map anchor not found"
    html = html.replace(anchor, anchor + '<li><a href="/referral/">紹介プログラム</a></li>', 1)
    sm.write_text(html, encoding="utf-8")
    print("site-map linked")

