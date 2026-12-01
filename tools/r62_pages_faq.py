#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r62 (2026-12-01): SEO抜本強化7h 第3ラン相当。
- /nantonaku/ ハブ新設 (C04, 5要素構成, oaMessage文面表示カード付き)
- /naming/ 独立ページ新設 (C18, /about/#naming の切り出し・拡張)
- /faq/ 88->100問 (組み合わせ台帳 次バッチFAQ判定分)
- 内部リンク: site-map へ2件追加, /about/ naming節から /naming/ へ, なんとなく系ガイド2本から /nantonaku/ へ
未検証の数値・基準は書かない。冪等ではない。
"""
import json, pathlib, re
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-01"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"

def oa(msg):
    return OA + quote(msg, safe="")

def cta_card(msg, label="無料相談を申し込む"):
    return (f'<div class="cta-box"><h2>LINEで相談する（文面は入力済みです）</h2>'
            f'<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。</p>'
            f'<p class="r62-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">{label}</a>'
            f'<p>{FIVE}</p></div>')

def build_page(slug, title, desc, crumb, h1, intro, summary, toc, sections, faq, cta_msg, extra_links):
    tpl = (PUB / "juku/index.html").read_text(encoding="utf-8")
    head = tpl[:tpl.find("<main")]
    footer = tpl[tpl.find("<footer>"):]
    # head replacements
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
    # JSON-LD graph rewrite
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
    # main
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
            f'<p class="byline">指導担当：<a href="/about/">黒田清友（東京大学教育学部卒・黒田塾代表）</a>｜オンライン専業・全国47都道府県対応｜公開日：<time datetime="{TODAY}">2026年12月1日</time></p>'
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

# ---------------- /nantonaku/ ----------------
N_MSG = "いま通っている塾が合っているか分かりません。学年と今の状況を送るので、続ける・変えるの判断を相談したいです。"
build_page(
 slug="nantonaku",
 title="なんとなく塾に通っている状態の見直し方｜続ける・変える・辞めるの判断｜黒田塾",
 desc="なんとなく塾に通い続けている状態を、目的の欠如・進度の不一致・復習不足・受け身の4類型に分けて点検します。見分け方チェックリスト、類型別の直し方、辞める・続ける・変えるの判断基準をまとめました。",
 crumb="なんとなく塾に通っている方へ",
 h1="なんとなく塾に通っている。その状態を、4つの類型に分けて見直す。",
 intro="「成績が大きく下がったわけではない。でも、通う意味もはっきりしない」。なんとなく通い続ける状態は、意志の問題ではなく、目的・進度・復習・姿勢のどこかが噛み合っていないサインです。このページでは状態を4類型に分け、チェックリストで自分の型を見分け、類型ごとに直し方と、辞める・続ける・変えるの判断基準を示します。",
 summary=["なんとなく通う状態は4類型（目的なし／進度不一致／復習不足／受け身）に分けられる","チェックリスト10項目で、自分の型を見分ける","判断は感覚ではなく、定期テスト2回分と答案の記録で決める"],
 toc=[("types","「なんとなく」は4類型に分けられる"),("check","見分け方チェックリスト（10項目）"),("cure","類型別の処方：先に直すのは1つだけ"),("judge","辞める・続ける・変えるの判断基準")],
 sections=[
  ("types","「なんとなく」は4類型に分けられる",
   "<p>1つ目は<strong>目的の欠如型</strong>です。何のために通うのかが本人にも保護者にも言語化されておらず、月謝と時間だけが過ぎます。2つ目は<strong>進度の不一致型</strong>で、塾の進み方が学校や自分の理解より速すぎる、あるいは遅すぎて退屈になっています。3つ目は<strong>復習不足型</strong>で、授業は分かるのに翌週には抜け、宿題が作業として消化されています。4つ目は<strong>受け身型</strong>で、質問も計画も塾任せになり、自分で決める場面がありません。</p>"
   "<p>類型によって直し方は正反対になることがあります。進度不一致型に復習量を足しても苦しくなるだけですし、復習不足型が塾を変えても同じ抜け方が繰り返されます。だから、変えるかどうかの前に、型の見分けが先です。詳しい点検の進め方は<a href=\"/study-guides/juku-nantonaku/\">なんとなく通い続けていないかの点検ガイド</a>にもまとめています。</p>"),
  ("check","見分け方チェックリスト（10項目）",
   "<p>直近1か月を思い出して、当てはまるものに印を付けてください。①今月の授業で扱った単元を言えない ②宿題を「終わらせる」ことが目的になっている ③分からない問題を質問せずに持ち帰ることが多い ④授業の進度が学校より大幅に先行し、置いていかれている ⑤逆に、授業内容が易しすぎて退屈だ ⑥復習の時間が週の計画に入っていない ⑦定期テストの答案を見直していない ⑧志望校や目標点が決まっていない ⑨塾を辞めたい理由も、続けたい理由も言葉にできない ⑩保護者が学習内容を把握できていない。</p>"
   "<p>①⑧⑨が多い場合は目的の欠如型、④⑤は進度不一致型、②⑥⑦は復習不足型、③⑩は受け身型の可能性が高くなります。当てはまる数が多い項目の型から、次節の処方を試してください。点検だけ先に済ませたい方は<a href=\"/shindan/\">簡易AI診断</a>でも学年と悩みから優先課題を整理できます。</p>"),
  ("cure","類型別の処方：先に直すのは1つだけ",
   "<p><strong>目的の欠如型</strong>は、次の定期テストで「どの科目を何点にするか」を1つだけ決め、そこから逆算して授業の使い方を決め直します。<strong>進度不一致型</strong>は、塾に進度の相談をするか、遅れている単元だけ個別に戻る時間を先に確保します。<strong>復習不足型</strong>は、授業の翌日と週末に解き直しの枠を固定し、宿題の量より解き直しの完了を優先します。<strong>受け身型</strong>は、授業前に質問を1つ用意する、週の計画を自分で1行書くなど、自分で決める場面を小さく足します。</p>"
   "<p>処方は1類型分だけを2週間試し、定期テストか小テストの答案で変化を見ます。複数を同時に変えると、何が効いたか分からなくなります。塾そのものの選び直しを考え始めた方は、<a href=\"/study-guides/juku-sagashikata/\">塾の探し方・決め方</a>と<a href=\"/specialty/tenjuku/\">転塾の進め方</a>もあわせて確認してください。</p>"),
  ("judge","辞める・続ける・変えるの判断基準",
   "<p><strong>続ける</strong>判断になるのは、類型別の処方を2週間試して答案に変化が出た場合と、進度や宿題量の相談に塾が応じて調整できた場合です。<strong>変える</strong>判断になるのは、相談しても進度・量の調整ができない状態が続く場合と、担当や形式が合わず質問できない状態が固定している場合です。<strong>辞める</strong>（塾なしに戻す）判断になるのは、学校の授業と自習の型だけで定期テストの目標を達成できている場合です。どの場合も、判断材料は「定期テスト2回分の答案」と「処方を試した2週間の記録」です。雰囲気や友達の有無だけで決めないでください。</p>"
   "<p>料金面の判断も、月額だけでは比べられません。含まれる授業・面談・添削を揃えた比べ方は<a href=\"/pricing/\">料金ページ</a>に正本があります。判断に迷う場合は、今の塾を辞める前に、答案を持って第三者に切り分けてもらう方法もあります。</p>"),
 ],
 faq=[
  ("なんとなく塾に通っている状態は、珍しいことですか？","珍しくありません。入塾時の目的が時間とともに薄れ、進度や復習の噛み合いがずれることは多くの生徒に起こります。問題は状態そのものより、点検しないまま時間が過ぎることです。このページのチェックリストで類型を見分けることが、最初の手当てになります。"),
  ("塾を変えれば、なんとなく感は解消しますか？","類型によります。進度不一致型や担当が合わない場合は変えることが効きますが、復習不足型と受け身型は、塾を変えても同じ状態が繰り返されがちです。変える前に、処方を2週間試した記録を作ることを勧めます。"),
  ("子どもが塾に行きたくないと言います。無理に続けさせるべきですか？","理由の切り分けが先です。進度が合わない、質問できない、疲労が蓄積しているなど、直せる理由が隠れていることがあります。理由が形式の問題なら変える選択肢も含めて検討し、学習そのものへの拒否なら、量と進め方を組み替える相談をしてください。"),
  ("点検には、どのくらいの期間を見ればよいですか？","直近1か月と定期テスト2回分が目安です。1回のテストの上下だけで判断せず、処方を試した2週間の記録と合わせて見ると、続ける・変える・辞めるの判断がぶれにくくなります。"),
  ("今の塾に通いながら、黒田塾に相談だけすることはできますか？","できます。相談だけでも歓迎で、無理な勧誘はしません。今の塾の課題や答案をもとに、続ける場合の直し方も含めて整理します。継続の前に試したい場合は、単発添削（1答案3,000円・税込）やスポット相談（60分12,000円・税込）もあります。料金の正本は料金ページです。"),
 ],
 cta_msg=N_MSG,
 extra_links=[("/study-guides/juku-nantonaku/","なんとなく通い続けていないかの点検"),("/study-guides/juku-toriaezu/","塾はとりあえず入るものか"),("/study-guides/juku-sagashikata/","塾の探し方・決め方"),("/specialty/tenjuku/","転塾の進め方"),("/juku/","塾を探している方へ"),("/pricing/","料金・プラン"),("/faq/","よくある質問"),("/shindan/","簡易AI診断")],
)

# ---------------- /naming/ ----------------
NM_MSG = "同名の塾と迷っています。こちらが東京大学教育学部卒の黒田清友が代表の黒田塾か、確認したいです。"
build_page(
 slug="naming",
 title="黒田塾の同名・類似名との違い｜見分け方｜黒田塾",
 desc="「黒田塾」という同名・類似名の塾・法人との違いを整理しました。このサイトの黒田塾は、東京大学教育学部卒の黒田清友が運営するオンライン専業の個別指導塾（kurodaschool.jp）で、他の同名塾・法人とは資本・運営・提携関係がありません。",
 crumb="同名の塾との違い",
 h1="「黒田塾」は複数あります。このサイトの黒田塾の見分け方。",
 intro="検索で「黒田塾」と調べると、分野も所在地も違う複数の塾・法人が表示されます。このページは、その判別のための専用ページです。このサイト（https://kurodaschool.jp/）の黒田塾は、東京大学教育学部卒業の黒田清友が個人で運営する、大学受験・中学受験のオンライン専業の個別指導塾です。教室・校舎は持たず、全国から受講できます。",
 summary=["このサイトの黒田塾＝黒田清友（東京大学教育学部卒）が運営するオンライン専業の個別指導塾","同名・類似名の塾・法人とは資本・運営・提携関係なし","見分け方は公式ドメイン kurodaschool.jp と公式LINE @670gzfpd"],
 toc=[("others","同名・類似名の塾・法人一覧"),("identify","このサイトの黒田塾の見分け方"),("contact","問い合わせ先の確認")],
 sections=[
  ("others","同名・類似名の塾・法人一覧",
   "<p>次の塾・法人とは、<strong>資本・運営・提携の関係が一切ありません</strong>。代表の黒田清友は、これらの運営者・講師・関係者でもありません。料金・指導内容・問い合わせ先も、それぞれ別のものです。</p>"
   '<div class="table-scroll"><table class="guide-table"><caption>同名・類似名の塾・法人（当塾とは関係がない）</caption><thead><tr><th scope="col">名称</th><th scope="col">分野・所在地</th><th scope="col">公式サイト</th></tr></thead><tbody>'
   "<tr><td>黒田塾（行政書士実務講座）</td><td>行政書士向けの相続・離婚実務講座</td><td>kurodajuku.com</td></tr>"
   "<tr><td>黒田学習塾／オンライン黒田塾</td><td>茨城県水戸市の小学生から高校生向けの個別指導塾</td><td>kuroda-juku-mito.jp／kuroda-juku.jp</td></tr>"
   "<tr><td>株式会社総合医療コンサルタント黒田塾</td><td>福岡県福岡市の医療コンサルティング（代表は黒田亮太）</td><td>kuroda.tv</td></tr>"
   "<tr><td>黒田進学ゼミ</td><td>大阪府大阪市生野区の集団指導の進学塾</td><td>—</td></tr>"
   "</tbody></table></div>"
   "<p>表は、名前の紛らわしさを避けるために、公開されている情報の範囲で分野と所在地だけを並べたものです。各塾・法人の評価や優劣を示すものではありません。詳しい経緯は<a href=\"/about/#naming\">講師紹介ページの同名分離セクション</a>にも同じ内容を掲載しています。</p>"),
  ("identify","このサイトの黒田塾の見分け方",
   "<p>見分け方は3点です。①公式サイトのドメインが <strong>kurodaschool.jp</strong> であること。②代表が<strong>黒田清友</strong>（東京大学文科二類に現役合格、同大学教育学部卒業）で、授業・計画・添削の全回を一人で担当すること。③<strong>教室・校舎を持たないオンライン専業</strong>で、対面の教室案内や通塾前提の案内をしていないことです。代表の経歴は<a href=\"/about/\">講師紹介</a>、料金は<a href=\"/pricing/\">料金ページ</a>が正本です。</p>"
   "<p>口コミや比較サイトで「黒田塾」の情報を見たときは、まずドメインと所在地（教室の有無）を確認してください。同名の別塾の料金・合格実績・授業形式が、このサイトの黒田塾のものとして紹介されている場合があります。</p>"),
  ("contact","問い合わせ先の確認",
   "<p>このサイトの黒田塾への問い合わせは、<a href=\"/contact/\">相談ページ</a>と公式LINE（@670gzfpd）で受け付けています。教室はないため、所在地への来訪は受け付けていません。電話番号は<a href=\"/pricing/\">料金ページ</a>に載せている番号だけです。間違えて別の同名塾へ連絡してしまった場合、その塾では当塾の料金や申込の案内はできませんので、ドメインを再確認のうえ、こちらへご連絡ください。</p>"),
 ],
 faq=[
  ("黒田塾という名前の塾は、ほかにもありますか？","はい。行政書士向け講座の「黒田塾」、水戸市の「黒田学習塾」「オンライン黒田塾」、福岡市の「株式会社総合医療コンサルタント黒田塾」、大阪市の「黒田進学ゼミ」などがあります。いずれも、このサイトの黒田塾とは資本・運営・提携関係がありません。"),
  ("このサイトの黒田塾は、どこに教室がありますか？","教室・校舎はありません。オンライン専業で、全国47都道府県から受講できます。教室のある「黒田塾」「黒田学習塾」は同名の別の塾です。"),
  ("黒田塾の代表は誰ですか？","このサイトの黒田塾の代表は黒田清友です。東京大学文科二類に現役合格し、東京大学教育学部を卒業しました。授業・学習計画・答案添削を最初から最後まで一人で担当します。"),
  ("同名の塾に申し込んでしまったかもしれません。どうすればよいですか？","まず申込先の公式サイトのドメインを確認してください。このサイトの黒田塾のドメインは kurodaschool.jp です。別の塾だった場合は、その塾の案内に従って手続きを確認し、必要であれば相談ページから当塾へご連絡ください。"),
  ("公式LINEのアカウントはどれですか？","公式LINEは @670gzfpd です。このページのボタンから開くLINEが、当塾の公式アカウントです。通話なし・勧誘なしで、返信は原則24時間以内です。"),
 ],
 cta_msg=NM_MSG,
 extra_links=[("/about/","講師紹介"),("/about/#naming","同名分離セクション（講師紹介内）"),("/pricing/","料金・プラン"),("/contact/","相談ページ"),("/faq/","よくある質問"),("/cases/","指導事例"),("/juku/","塾を探している方へ"),("/","トップページ")],
)

# ---------------- /faq/ 88->100 ----------------
p = PUB / "faq/index.html"
html = p.read_text(encoding="utf-8")
NEW = [
 ("模試でA判定でした。油断してもよいですか？","判定は、その模試を受けた時点の位置を示すものです。A判定でも、科目ごとの失点の内訳に偏りがあれば本番で崩れることがあります。判定の文字より、どの単元・どの形式で落としたかを答案で確認し、残り期間の優先順位に変えることが大切です。答案の見直し方は学習ガイドでも案内しています。"),
 ("模試でB判定でした。志望校を下げるべきですか？","B判定だけで志望校を下げる必要はありません。判定は模試の種類や母集団で動き、志望校の配点との相性も結果を左右します。第一志望の配点で換算したときの不足分と、残り期間で埋められる範囲を並べて判断してください。具体的なボーダーや合格最低点の数値は、大学の公表資料で確認するのが正本です。"),
 ("学校推薦型選抜は、専願と併願で何が違いますか？","専願は、合格したらその大学へ入学することを前提とする方式で、併願は他の大学や方式との併用が認められる方式です。どちらが採用されるかは大学・学部ごとに募集要項で決まります。一般論で判断せず、志望先ごとに要項の出願条件を確認してください。"),
 ("高校受験の調査書（内申書）とは何ですか？","中学校が作成し、高校へ提出される書類で、教科の評定や学校での活動の記録などが含まれます。評定の対象期間や、入試での扱いは都道府県と高校で異なります。具体的な扱いは、在籍する中学校と志望校の募集要項で確認してください。"),
 ("中学受験を、塾なし・独学で進めることはできますか？","可能ですが、カリキュラムの設計、進度の管理、志望校の過去問への接続を家庭で担う必要があります。市販教材で進める場合は、週ごとの範囲と解き直しの仕組みを先に決めることが要点です。部分的に困った単元だけ、単発の添削や相談を使う方法もあります。"),
 ("オンライン塾のデメリットは何ですか？","校舎の自習室や対面の競争環境がないこと、通信環境に依存すること、画面越しでは表情の変化に気づきにくいことが挙げられます。一方で、移動時間がなく、担当が固定される利点もあります。自分に必要なのが自習室なのか、計画と添削なのかで向き不向きが変わります。"),
 ("大学受験で、数学の計算ミスが多いときはどうすればよいですか？","ミスを「うっかり」でまとめず、符号・転記・計算の順序・見直しの省略など、起きた場所ごとに分類します。分類できると、直す練習が絞れます。演習では、解いた直後にミスの場所へ印を付ける習慣から始めるのが有効です。"),
 ("高校受験で、英語の長文が読めないときはどうすればよいですか？","単語不足か、文の構造が取れていないか、読む速度の問題かで対策が変わります。まず短い文で主語と動詞を取る練習に戻り、並行して頻出単語を固めるのが順序です。定期テストの長文で点が取れるかも、内申と実力の両面で確認してください。"),
 ("中学受験で、第一志望に成績が届かないときはどうすればよいですか？","模試の偏差値だけで判断せず、志望校の過去問でどの単元・形式で落としているかを見ます。届いていない理由が特定の単元なら、残り期間の配分で動かせる場合があります。併願校の組み立ても含め、早めに家族で判断材料を揃えることが大切です。具体的な合格最低点は学校の公表資料で確認してください。"),
 ("大学受験で、逆転合格を目指す計画はどう立てればよいですか？","志望校の配点で重い科目から優先し、残り期間で仕上がる範囲に絞ることが出発点です。全科目を均等に伸ばす計画は、残り期間が短いほど破綻しやすくなります。今の答案の失点分布をもとに、捨てる範囲と固める範囲を決めるところから始めます。"),
 ("塾はいつから通わせるのがよいですか？","学年だけで決まるものではありません。学校の授業についていけない、家庭学習の型が作れない、志望校との差を埋める計画が必要になった、のいずれかが起きたときが検討の合図です。時期別の目安は学習ガイドと塾の案内ページでも整理しています。"),
 ("大学受験の共通テストの申し込み手続きは、いつ確認すればよいですか？","出願の時期と方法は年度ごとに大学入試センター等から案内されます。在校生は学校経由の案内が基本になるため、学校の指示と公式案内の両方を早めに確認してください。手続きの遅れは学習以前の問題になるため、カレンダーへの登録まで済ませることを勧めます。"),
]
anchor_q = "大学受験で、塾に1科目だけ通うことはできますか？"
vis_idx = html.find(f"<summary>{anchor_q}</summary>", html.find("<body"))
assert vis_idx > 0
end_idx = html.find("</details>", vis_idx) + len("</details>")
block = "".join(f'<details class="r6-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in NEW)
html = html[:end_idx] + block + html[end_idx:]
marker = f'"name":"{anchor_q}"'
mi = html.find(marker); assert mi > 0
close_idx = html.find("}}", mi) + 2
jb = "," + ",".join(json.dumps({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}}, ensure_ascii=False, separators=(",",":")) for q, a in NEW)
html = html[:close_idx] + jb + html[close_idx:]
p.write_text(html, encoding="utf-8")
t = p.read_text(encoding="utf-8")
qs = re.findall(r'"@type":"Question","name":"(.*?)"', t)
vis = re.findall(r'<details class="r6-faq"><summary>(.*?)</summary><p>(.*?)</p></details>', t[t.find("<body"):], re.S)
print("faq qs", len(qs), "vis r6", len(vis))

# ---------------- internal links ----------------
# site-map: append links (find faq link pattern)
p = PUB / "site-map/index.html"; t = p.read_text(encoding="utf-8")
if "/nantonaku/" not in t:
    # insert after juku link if present else before </main>
    if '<a href="/juku/">' in t:
        i = t.find('<a href="/juku/">'); j = t.find('</a>', i) + 4
        t = t[:j] + '<a href="/nantonaku/">なんとなく塾に通っている方へ</a><a href="/naming/">同名の塾との違い</a>' + t[j:]
    else:
        t = t.replace("</main>", '<nav class="jump-links"><a href="/nantonaku/">なんとなく塾に通っている方へ</a><a href="/naming/">同名の塾との違い</a></nav></main>', 1)
    p.write_text(t, encoding="utf-8"); print("site-map ok")
# about -> naming page link
p = PUB / "about/index.html"; t = p.read_text(encoding="utf-8")
if 'href="/naming/"' not in t:
    anchor = "黒田塾への問い合わせは、このサイトの"
    assert anchor in t
    t = t.replace(anchor, '判別だけをまとめた専用ページは<a href="/naming/">同名の塾との違い</a>です。' + anchor, 1)
    p.write_text(t, encoding="utf-8"); print("about ok")
# guides -> nantonaku hub
for slug in ["juku-nantonaku", "juku-toriaezu"]:
    p = PUB / f"study-guides/{slug}/index.html"; t = p.read_text(encoding="utf-8")
    if 'href="/nantonaku/"' not in t:
        sec = '<section id="nantonaku-hub-link"><h2>「なんとなく」の点検をまとめたハブページ</h2><p>4類型への分解、見分け方チェックリスト、辞める・続ける・変えるの判断基準は、ハブページ<a href="/nantonaku/">なんとなく塾に通っている方へ</a>にまとめています。あわせて確認してください。</p></section>'
        assert "</main>" in t
        t = t.replace("</main>", sec + "</main>", 1)
        p.write_text(t, encoding="utf-8"); print(slug, "ok")
print("r62 done")
