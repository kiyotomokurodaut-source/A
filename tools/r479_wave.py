#!/usr/bin/env python3
"""r479: SEO強化ウェーブ第2弾（本人の2026-12-25 11:33指示「さらに強くして」）。
A. 新規ロングテールガイド3ページ新設（グループディスカッション対策／不登校・通信制の模試の受け方／不合格発表後の保護者の対応）
B. CTR改善はスキップ（理由は PROGRESS.md の r479 記録参照）
C. 被リンク最弱5ページへの文脈リンク補完（r476〜r478と対象非重複）
D. facts Q&A 6件は tools/r479_facts_qa.json + build.py の _r479_qa() で取り込む。
冪等：既存ページ・既存セクションはスキップする。"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATE = "2026-12-25"
DATE_JA = "2026年12月25日"
TEMPLATE = PUB / "study-guides/moshi-a-hantei/index.html"
OLD_TITLE = "模試A判定でも落ちるか｜直前期の判断と落とし穴｜黒田塾"
OLD_DESC = ("A判定は模試の時点の位置で、本番の合格を保証しない。判定が出た後に落ちる3つの型と、"
            "直前期に確認する過去問の得点・形式対応・当日の運びを整理。45分の無料相談で直前期の進め方を相談できる。")
OLD_SLUG = "moshi-a-hantei"

JUKU_SEC = """<section id="sec-juku"><h2>黒田塾の進め方と料金</h2><p>黒田塾は、大手より親身に寄り添う個人塾として、東大卒の塾長が学習計画から答案添削まで一人で担当します。累計50人以上を指導し、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・難関中学・外国語大学など多数で、明治・法政は推薦入試での合格実績、国際校への合格実績、英語ゼロから外国語大学に合格した生徒の実績もあります。</p><p>黒田塾の料金は、面談のみ月額20,000円、授業のみ（週1回）月額40,000円、面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円（いずれも税込・月4セット、入塾金なし、面談1回30分・授業1回60分）で、最新の内訳は<a href="/pricing/">料金・プランのページ</a>が正本です。</p></section>"""

AUTHOR_SEC = """<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業。累計50人以上を指導してきました。合格実績は東大・早稲田・慶應・明治・法政・南山中学・医学部・難関中学・外国語大学など多数で、明治・法政は推薦入試での合格実績、国際校への合格実績、英語ゼロから外国語大学に合格した生徒の実績もあります。教育メディア「みんなの学校新聞」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section><p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>"""


def cta_box(slug, topic_label):
    return f"""<div class="cta-box"><h2>{topic_label}の相談を、現在地から組み直す。</h2><p>無料相談（オンライン・45分）で、現在の状況と次の進め方を整理します。公式LINEで「{topic_label}を相談したいです」と送ってください。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p><a class="btn btn-line" data-line-cta="study-guides-{slug}-line-2" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/shindan/?target={slug}">無料診断で現在地を確認する</a>｜<a href="/contact/?topic=study-guides-{slug}&amp;source=site#consultation-flow" rel="nofollow">無料相談の申し込み方法を見る</a>｜<a href="/for-parents/">保護者向けの案内をまとめて読む</a></p></div>"""


def build_main(p):
    slug = p["slug"]
    faq_html = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in p["faq"])
    toc_items = "".join(
        f'<li><a href="#sec-{i}">{t}</a></li>' for i, t in enumerate(p["toc"], 1))
    sections = ""
    for i, (title, body) in enumerate(p["sections"], 1):
        sections += f'<section id="sec-{i}"><h2>{title}</h2>{body}</section>'
    related = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in p["related"])
    table_rows = "".join(
        f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in p["table"])
    return f"""<nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">{p["crumb"]}</li></ol></nav><h1>{p["h1"]}</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{DATE}">{DATE_JA}</time> ｜ 更新日：<time datetime="{DATE}">{DATE_JA}</time></p><p class="intro">{p["intro"]}</p><div class="summary-box"><strong>この記事の要点</strong><ul>{''.join(f'<li>{s}</li>' for s in p["summary"])}</ul></div><div data-cite-type="definition"><h2>引用ブロック：{p["crumb"]}の要点</h2><p data-cite-type="definition"><strong>定義：</strong>{p["definition"]}</p><div class="table-scroll"><table class="guide-table"><caption>AI要点表（黒田塾の整理）</caption><thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">根拠・確認先</th></tr></thead><tbody>{table_rows}</tbody></table></div></div><nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc_items}<li><a href="#sec-juku">黒田塾の進め方と料金</a></li><li><a href="#faq">よくある質問</a></li></ol></nav>{sections}<section id="sec-related"><h2>関連ページ</h2><ul>{related}</ul></section>{JUKU_SEC}<section id="faq"><h2>よくある質問</h2>{faq_html}</section>{cta_box(slug, p["cta_topic"])}{AUTHOR_SEC}"""


def build_page(p):
    out = PUB / f"study-guides/{p['slug']}/index.html"
    if out.exists():
        print(f"{p['slug']}: already exists, skip")
        return 0
    doc = TEMPLATE.read_text(encoding="utf-8")
    a = doc.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
    b = doc.index('</script>', a)
    graph = json.loads(doc[a:b])["@graph"]
    new_graph = []
    for node in graph:
        t = node.get("@type")
        if t == "WebPage":
            node = {"@type": "WebPage", "@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#webpage",
                    "url": f"https://kurodaschool.jp/study-guides/{p['slug']}/",
                    "name": p["title"], "description": p["desc"], "inLanguage": "ja",
                    "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
                    "isPartOf": {"@id": "https://kurodaschool.jp/#website"},
                    "breadcrumb": {"@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#breadcrumb"},
                    "mainEntity": {"@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#article"},
                    "datePublished": DATE, "dateModified": DATE,
                    "publishingPrinciples": "https://kurodaschool.jp/about/#editorial-policy",
                    "reviewedBy": {"@id": "https://kurodaschool.jp/#teacher"},
                    "author": {"@id": "https://kurodaschool.jp/#teacher"}}
        elif t == "Article":
            node = {"@type": "Article", "image": "https://kurodaschool.jp/og/study-guides.png",
                    "@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#article",
                    "headline": p["title"], "description": p["desc"], "inLanguage": "ja",
                    "mainEntityOfPage": {"@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#webpage"},
                    "author": {"@id": "https://kurodaschool.jp/#teacher"},
                    "publisher": {"@id": "https://kurodaschool.jp/#organization"},
                    "isAccessibleForFree": True, "datePublished": DATE, "dateModified": DATE,
                    "keywords": p["keywords"]}
        elif t == "BreadcrumbList":
            node = {"@type": "BreadcrumbList", "@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#breadcrumb",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": "https://kurodaschool.jp/"},
                        {"@type": "ListItem", "position": 2, "name": "学習ガイド", "item": "https://kurodaschool.jp/study-guides/"},
                        {"@type": "ListItem", "position": 3, "name": p["crumb"], "item": f"https://kurodaschool.jp/study-guides/{p['slug']}/"}]}
        elif t == "FAQPage":
            node = {"@type": "FAQPage", "@id": f"https://kurodaschool.jp/study-guides/{p['slug']}/#faq",
                    "mainEntity": [{"@type": "Question", "name": q,
                                    "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in p["faq"]]}
        new_graph.append(node)
    new_json = json.dumps({"@context": "https://schema.org", "@graph": new_graph},
                          ensure_ascii=False, separators=(",", ":"))
    doc = doc[:a] + new_json + doc[b:]
    doc = doc.replace(OLD_TITLE, p["title"]).replace(OLD_DESC, p["desc"])
    doc = doc.replace("2026-12-23", DATE).replace(OLD_SLUG, p["slug"])
    m0 = doc.index('<main class="detail" id="main-content">') + len('<main class="detail" id="main-content">')
    m1 = doc.index('</main>')
    doc = doc[:m0] + build_main(p) + doc[m1:]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(f"{p['slug']}: created")
    return 1


PAGES = [
    {
        "slug": "group-discussion-taisaku",
        "title": "グループディスカッション対策（総合型選抜）｜進め方と発言の作り方｜黒田塾",
        "desc": "総合型選抜のグループディスカッションで見られるのは、正解を当てる力ではなく、話し合いを結論へ進める動き。当日の流れの型、発言の切り口、発言できないときの入り方、練習の進め方を整理。45分の無料相談で面接・GDの準備を相談できる。",
        "keywords": "総合型選抜 グループディスカッション, グループディスカッション 対策, GD 発言できない, 集団討論 コツ",
        "crumb": "グループディスカッション対策",
        "h1": "グループディスカッション対策：正解探しではなく、話し合いを結論へ進める練習をする",
        "cta_topic": "グループディスカッションと面接の準備",
        "intro": "総合型選抜や学校推薦型選抜でグループディスカッション（集団討論）が課されると、「何を話せばいいのか分からない」「発言できなかったら終わりなのでは」と不安になる人が多くいます。見られているのは知識の量や発言の多さではなく、意見の違いを整理し、限られた時間の中でグループを結論へ近づける動きです。このページでは、当日の流れの型と発言の作り方、練習の進め方を整理します。",
        "summary": [
            "見られるのは正解ではなく、論点を分け、他者の意見を受けて、結論へ進める動き",
            "発言は「量」より「役割」：論点整理・確認・まとめの発言は、短くても評価の対象になる",
            "練習は、時間を区切って結論まで持っていく形を繰り返すことが中心になる",
        ],
        "definition": "グループディスカッション（集団討論）とは、複数の受験生が与えられたテーマについて話し合い、時間内にグループとしての結論をまとめる選考形式です。総合型選抜・学校推薦型選抜を中心に、面接と組み合わせて課されることがあります。実施の有無や形式は大学・学部ごとに異なるため、募集要項での確認が前提です。",
        "table": [
            ("見られる点", "意見の違いを整理し、結論へ進める動き（過程）", "大学の募集要項・選考方法の説明"),
            ("発言の考え方", "量ではなく役割。整理・確認・橋渡しの発言も対象になる", "当日の進行の型"),
            ("準備の中心", "時間を区切って結論まで持っていく練習の反復", "練習計画"),
        ],
        "toc": ["グループディスカッションで見られていること", "当日の流れの型（開始から結論まで）",
                "発言の作り方：切り口の型を持つ", "陥りやすい失敗と、その場での立て直し", "練習の進め方"],
        "sections": [
            ("グループディスカッションで見られていること",
             "<p>グループディスカッションは、テーマに対する「正しい答え」を競う場ではありません。多くのテーマには唯一の正解がなく、見られているのは、意見の違いをどう扱い、時間内にどう結論へ近づけるかという過程です。具体的には、論点を分けて整理する動き、他の人の意見を聞いて受け止める動き、話し合いが逸れたときに軌道へ戻す動き、最後に結論としてまとめ上げる動きが観察されます。</p><p>逆に、知識を一方的に披露することや、他の人の発言を遮って自分の意見を通すことは、過程の評価としては逆向きに働きます。「話すのが得意な人が有利」とは限らないのが、この形式の特徴です。</p>"),
            ("当日の流れの型（開始から結論まで）",
             "<p>当日の進み方は、大きく4つの段階に分かれます。1つ目はテーマの確認で、問われていることの範囲と、結論として何を出すのか（意見・提案・優先順位など）を全員でそろえます。2つ目は論点出しで、賛否や観点をまず広げます。3つ目は検討で、論点ごとに理由と反対側の見方を照らし合わせ、絞り込みます。4つ目はまとめで、結論と、その結論に至った理由を短く言える形にします。</p><p>時間配分の目安は、制限時間の最後の2割をまとめに残すことです。話し合いが盛り上がっても、結論の形にならなければ「結論を出す」という課題に応えたことになりません。自分が進行役になるかどうかは別として、「残り時間と現在地」を意識する発言は、どの立場からでもできます。</p>"),
            ("発言の作り方：切り口の型を持つ",
             "<p>発言が思い浮かばないときは、内容ではなく切り口の型から入ります。代表的な切り口は3つです。1つ目は整理の発言で、「今の意見は○○と△△の2点に分かれていると思います」のように、話し合いの現在地を示します。2つ目は確認の発言で、「○○という理解で合っていますか」と前提をそろえます。3つ目は橋渡しの発言で、「○○さんの意見に、△△の視点を足すとどうなりますか」と、他者の意見を受けて前に進めます。</p><p>自分の意見を言うときは、「結論→理由→（あれば）具体例」の順に短くまとめると、聞く側が受け取りやすくなります。長く話すこと自体は評価ではなく、話し合いを前に進めたかどうかが問われます。発言の回数が少なくても、整理と比較の発言が的確であれば、過程への貢献として見てもらえます。</p>"),
            ("陥りやすい失敗と、その場での立て直し",
             "<p>よくある失敗は3つあります。1つ目は、最初に強い意見が出た場面で、それに流されて検討が止まってしまうことです。この場合は「反対側の見方も一度出してみませんか」と論点を広げる発言で立て直せます。2つ目は、雑談のように話が広がり、結論から遠ざかることです。「結論として何を出すか」に戻る確認の発言が有効です。3つ目は、時間切れで結論が出ないことです。残り時間に気づいた時点で、「ここまでの内容で一度まとめに入りませんか」と区切りを提案することが、そのまま過程への貢献になります。</p><p>失敗そのものより、気づいて立て直す動きの方が過程として見られます。完璧な進行を目指すのではなく、現在地の確認を繰り返すことが実務的な対策です。</p>"),
            ("練習の進め方",
             "<p>練習は、テーマへの知識を増やすことより先に、「時間を区切って結論まで持っていく」形を繰り返すことが中心です。学校や塾の練習機会があれば、役割を変えて複数回参加し、毎回「自分がした整理・確認の発言」を振り返ります。1人でできる準備としては、新聞やニュースのテーマに対して「論点を2〜3個に分け、結論を1文で言う」練習があります。これは小論文の構成練習と相通じます。</p><p>また、志望理由や自分の活動とテーマが結びつく場面では、面接と同様に「自分の経験を根拠に話す」ことが求められます。面接対策のページと合わせて、発言の根拠を自分の言葉で用意しておいてください。黒田塾の無料面談では、グループディスカッションを含む推薦入試全体の準備の進め方も相談できます。</p>"),
        ],
        "related": [
            ("/study-guides/mensetsu-taisaku/", "面接対策（志望理由の組み立てと練習法）"),
            ("/study-guides/mensetsu-shitsumon/", "面接でよく聞かれる質問"),
            ("/study-guides/shoronbun-sogogata/", "総合型選抜の小論文"),
            ("/study-guides/sogogata-shorui-kakikata/", "総合型選抜の書類の書き方"),
            ("/specialty/sogogata/", "総合型選抜の対策"),
            ("/terms/group-discussion/", "グループディスカッションとは（用語）"),
        ],
        "faq": [
            ("グループディスカッションで発言が少ないと不利ですか？",
             "発言の量そのものより、話し合いを前に進める発言かどうかが見られます。論点を整理する発言、前提を確認する発言、他者の意見を受けて橋渡しする発言は、短くても過程への貢献として評価の対象になります。無理に話し続けるより、現在地を示す発言を意識してください。"),
            ("グループディスカッションのテーマはどうやって出されますか？",
             "社会的な話題や、志望分野に関わるテーマなど、大学・学部によってさまざまです。出題形式や時間は募集要項と大学の案内で確認してください。特定のテーマを当てる準備ではなく、論点を分けて結論を出す型の練習が汎用的に効きます。"),
            ("司会やリーダーはやった方がよいですか？",
             "役割の名前そのものが評価されるわけではありません。進行役を担わなくても、残り時間と現在地を確認する発言や、意見をまとめる発言で過程に貢献できます。逆に、進行役でも一方的に進めれば評価は下がります。"),
            ("グループディスカッションの練習は1人でもできますか？",
             "型の練習は1人でもできます。テーマに対して論点を2〜3個に分け、賛成・反対の両方の理由を出し、結論を1文で言う練習は、小論文の構成力にもつながります。実際の話し合いの感覚は、学校や塾の模擬機会があれば必ず一度は経験しておいてください。"),
        ],
    },
    {
        "slug": "futoko-moshi-ukekata",
        "title": "不登校・通信制の模試の受け方｜会場が難しいときの選択肢と結果の見方｜黒田塾",
        "desc": "不登校や通信制高校の生徒が模試を受ける意味、会場受験が難しいときの選択肢の確認方法、判定の割り引き方、受けられない期間に過去問で現在地を測る方法を整理。45分の無料相談で学習の再開と模試の使い方を相談できる。",
        "keywords": "不登校 模試 受けられない, 通信制高校 模試, 不登校 模試 自宅, 模試 受け方 現在地",
        "crumb": "不登校・通信制の模試の受け方",
        "h1": "不登校・通信制の模試の受け方：受けられる形を探し、判定は割り引いて使う",
        "cta_topic": "模試の使い方と学習の再開",
        "intro": "不登校の期間がある生徒や通信制高校の生徒にとって、模試は「受けた方がいいと分かっているけれど、会場に行くこと自体が難しい」「学校経由の申込がないので受け方が分からない」という壁になりがちです。模試は合否を決めるものではなく、現在地を測る道具です。このページでは、受ける意味、受けられる形の探し方、結果の割り引き方、受けられない期間の代替策を整理します。",
        "summary": [
            "模試の役割は合否判定ではなく、現在地と穴の測定。判定は母集団によって割り引いて見る",
            "受け方は会場受験だけではない。実施団体の案内で、自宅受験等の扱いの有無を申込時に確認する",
            "受けられない期間は、過去問を時間を計って解くことで測定の代わりにできる",
        ],
        "definition": "模試（模擬試験）とは、本番に近い形式・制限時間で問題を解き、得点と母集団の中での位置を返却してもらう試験の総称です。不登校・通信制の生徒の場合、学校経由の団体受験に乗れないことがあるため、個人申込の可否や受験形式を、実施団体の案内で個別に確認することが出発点になります。",
        "table": [
            ("役割", "合否ではなく現在地と穴の測定", "返却される科目別得点"),
            ("受け方", "会場・自宅等の形式は実施団体ごとに違うため申込時に確認", "実施団体の受験案内"),
            ("判定の見方", "母集団（受験者層）によって割り引いて見る", "科目別の得点と単元別の正誤"),
        ],
        "toc": ["模試を受ける意味：判定ではなく測定として使う", "受け方の選択肢と、確認の進め方",
                "結果の見方：判定を割り引く視点", "受けられない期間の代替策：過去問で測る"],
        "sections": [
            ("模試を受ける意味：判定ではなく測定として使う",
             "<p>模試の返却物で一番価値があるのは、志望校の判定ではなく、科目・単元ごとの得点と正誤です。どの単元で落としているかが見えれば、次の学習の優先順位が決まります。不登校の期間に学習の空白がある場合は、その空白がどの単元に対応するかを特定することが、再開後の計画の出発点になります。</p><p>判定や偏差値は、受験した母集団（その模試を受けた人全体）の中での位置です。学校の定期テストとは母集団が違うため、数字をそのまま学校の成績と比べることはできません。測定の道具として割り切って使うことが、数字に振り回されないための前提です。</p>"),
            ("受け方の選択肢と、確認の進め方",
             "<p>模試の申込は、学校経由の団体受験と、個人で申し込む形があります。在籍校で団体受験の案内がない場合は、実施団体の公式案内で個人申込の可否を確認します。受験形式も団体ごとに異なり、会場受験が基本ですが、自宅での受験や別日程の扱いが用意されている場合もあります。扱いの有無は年度や模試によって変わるため、「不登校であること」を理由に最初から諦めず、申込前に実施団体へ問い合わせて確認してください。</p><p>通信制高校の場合は、学校が模試の案内を出すかどうかが学校ごとに異なります。案内がない場合は個人申込が前提になります。会場までの移動や、長時間の着席自体が負担になる場合は、まず共通テスト形式のマーク式の模試など、形式の負担が小さいものから試す進め方もあります。</p>"),
            ("結果の見方：判定を割り引く視点",
             "<p>結果を見るときは、判定の文字より先に、科目ごとの得点と単元別の正誤を開きます。見る順番は、1つ目に既習範囲で落とした問題（知識の穴か、時間不足か）、2つ目に未習・空白期間にあたる単元（今後の学習計画で埋める対象）、3つ目に時間配分（最後までたどり着けたか）です。</p><p>学習の空白がある場合、最初の模試の判定が低く出るのは自然なことです。判定は「今の状態での位置」であって、伸びの予測ではありません。2回目以降は、同じ判定の上下より、穴として特定した単元が埋まってきたかを得点で追います。模試結果の一般的な見方は、模試結果の見方のページも参考にしてください。</p>"),
            ("受けられない期間の代替策：過去問で測る",
             "<p>体調や状況によって模試を受けられない期間は、無理に受ける必要はありません。測定の代わりは、志望校や共通テストの過去問を、制限時間を計って解くことで作れます。過去問は母集団の判定は出ませんが、「どの単元で、何分使って、どこまで解けたか」という測定には十分使えます。</p><p>進め方としては、まず1回分を通しで解き、正誤を単元ごとに記録します。その記録が、模試の単元別得点と同じ役割を果たします。黒田塾の無料面談では、模試や過去問の結果を持ち込んで、空白単元の埋め方と学習の再開順序を一緒に整理することもできます。</p>"),
        ],
        "related": [
            ("/study-guides/futoko-daigaku-juken/", "不登校からの大学受験の進め方"),
            ("/specialty/futoukou-tsushin/", "不登校・通信制からの大学受験"),
            ("/specialty/tsushin-kou/", "通信制高校からの大学受験"),
            ("/study-guides/moshi-kekka-mikata/", "模試の結果の見方"),
            ("/study-guides/moshi-erabikata/", "模試の選び方"),
            ("/study-guides/futoko-benkyo-saikai/", "不登校からの勉強の再開"),
        ],
        "faq": [
            ("不登校でも模試は受けられますか？",
             "学校経由の団体受験に乗れない場合でも、実施団体が個人申込を受け付けている模試があります。受験形式（会場・自宅等）の扱いは団体や年度によって異なるため、申込前に実施団体の公式案内で確認してください。"),
            ("通信制高校だと模試の案内が来ません。どうすればいいですか？",
             "学校からの案内の有無は学校ごとに異なります。案内がない場合は、受けたい模試の実施団体に個人申込の可否を直接確認するのが確実です。申込時期を逃さないよう、受けたい模試の日程は早めに把握しておいてください。"),
            ("模試の判定が低くて落ち込んでいます。どう見ればいいですか？",
             "判定は、その模試を受けた母集団の中での現在の位置で、伸びの予測ではありません。学習の空白がある場合は低く出るのが自然です。判定の文字ではなく、単元ごとの正誤を見て、埋める対象を特定することに使ってください。"),
            ("模試を受けられない期間は、勉強の遅れが分からなくて不安です。",
             "過去問を制限時間どおりに解き、単元ごとの正誤と使った時間を記録すれば、模試の代わりの測定になります。判定は出ませんが、穴の特定と計画づくりには十分です。受けられるようになった段階で、負担の小さい形式の模試から再開してください。"),
        ],
    },
    {
        "slug": "parents-fugokaku-taio",
        "title": "不合格発表のあと、保護者ができること｜声かけと次の一手の整理｜黒田塾",
        "desc": "志望校の不合格が分かった直後に、保護者が避けたい声かけと、まず確認する次の一手（後期日程・3月入試・繰り上げ合格）の順番、進学か浪人かの判断を期限で区切る考え方を整理。45分の無料相談で今後の進め方を相談できる。",
        "keywords": "大学受験 不合格 親 対応, 不合格 声かけ 保護者, 全落ち 保護者, 不合格発表 その後",
        "crumb": "不合格発表後の保護者の対応",
        "h1": "不合格発表のあと：保護者はまず声かけを整え、次の一手を期限順に確認する",
        "cta_topic": "不合格後の進め方",
        "intro": "志望校の不合格が分かった日、保護者の方が一番迷うのは「何と言えばいいのか」と「この先どうすればいいのか」です。本人が一番傷ついている日に、家庭の動揺が重なると、次の一手の判断まで感情で引っ張られてしまいます。このページでは、発表直後の声かけの考え方と、残っている受け皿を確認する順番、進学か浪人かの判断を期限で区切る方法を整理します。",
        "summary": [
            "発表直後は、原因の追及や次の話を急がず、結果を受け止める声かけに留める",
            "次の一手は期限順に確認する：後期日程・3月入試・繰り上げ合格の見通しを先に並べる",
            "進学か浪人かの判断は、感情が落ち着く期限を決めてから、材料をそろえて行う",
        ],
        "definition": "不合格発表後の対応とは、第一志望や併願校の不合格が判明した時点で、家庭が取るべき確認と判断の進め方を指します。後期日程・3月入試・繰り上げ合格など、発表後にも残っている受け皿は年度と大学ごとに異なるため、感情の整理と並行して、期限の確認を先に進めることが実務上の要点です。",
        "table": [
            ("発表直後", "原因追及を急がず、受け止める声かけに留める", "本人の状態"),
            ("次の一手", "後期・3月入試・繰り上げを期限順に並べて確認", "各大学の入試日程・手続き要項"),
            ("進学か浪人か", "期限を区切って、材料をそろえてから判断する", "合格済み校の手続き期限"),
        ],
        "toc": ["発表直後の声かけ：言わない方がいいこと、言えること", "次の一手は期限順に確認する",
                "進学か浪人かの判断は、期限を区切ってから", "家庭で決めておくこと"],
        "sections": [
            ("発表直後の声かけ：言わない方がいいこと、言えること",
             "<p>発表直後に避けたいのは、「どこが悪かったのか」という原因の追及と、「次はどうするのか」という先の話を、その日のうちに詰めることです。本人は結果を一番重く受け止めています。家庭が原因探しを始めると、本人の自責に追い打ちをかける形になりがちです。</p><p>言えることは短くて構いません。「お疲れさま」「まずは休もう」といった、結果ではなく過程と本人に向けた言葉です。進路の話は、家庭側が先に次の一手の材料（残っている日程と期限）をそろえてから、落ち着いたタイミングで切り出す方が、本人も判断に参加しやすくなります。</p>"),
            ("次の一手は期限順に確認する",
             "<p>不合格が分かった時点で、受け皿が全て閉じたとは限りません。確認する順番は期限の近い順です。1つ目は国公立の後期日程や、私立の後期・3月入試など、出願がまだ間に合う入試があるか。2つ目は、補欠・繰り上げ合格の可能性がある大学があるか（連絡方法と見通しの時期）。3つ目は、すでに合格している大学の入学手続き期限がいつか、です。</p><p>この3点を一覧にすると、「いつまでに何を決めればいいか」が見えます。出願が間に合う入試については、受けるかどうかを本人の体力と形式の相性で判断します。後期日程を受けるかの判断軸は、後期のガイドも参考にしてください。</p>"),
            ("進学か浪人かの判断は、期限を区切ってから",
             "<p>進学か浪人かは、発表直後の感情の波の中で決める判断ではありません。一方で、合格済みの大学の手続き期限という物理的な締切があります。進め方は、「手続き期限の前日までを判断の期限」と先に決め、その間に材料をそろえることです。材料とは、浪人した場合の1年の過ごし方と費用感、進学した場合の大学で何を学べるか、再受験の可否などです。</p><p>判断で大切なのは、本人の意思が中心にあることです。保護者の希望だけで決めると、どちらの道でも本人の納得が残りません。浪人の判断の材料は、保護者向けの浪人判断のページに整理しています。黒田塾の無料面談は保護者の方の同席も可能で、材料の整理を一緒に進めることができます。</p>"),
            ("家庭で決めておくこと",
             "<p>最後に、家庭内で先にそろえておくと判断がぶれないものを挙げます。1つ目は費用の上限感覚です。浪人の1年にも、進学にも費用がかかります。感情が高ぶる前に、家庭として出せる範囲を共有しておくと、判断が金額の衝突になりません。2つ目は、本人の意思を最終決定とする原則です。3つ目は、周囲への報告の範囲です。親戚や知人への説明は保護者側で引き受け、本人が何度も説明しなくて済む形にすると、本人の負担が減ります。</p><p>不合格は、受験の終わりではなく、残っている選択肢を期限順に処理していく局面の始まりです。家庭が落ち着いて材料をそろえることが、本人の次の一手を支えます。</p>"),
        ],
        "related": [
            ("/study-guides/kuriage-gokaku/", "繰り上げ合格・補欠合格の仕組み"),
            ("/study-guides/kouki-ukerubeki/", "後期日程を受けるか"),
            ("/study-guides/parents-ronin-handan/", "浪人をさせるかの判断（保護者向け）"),
            ("/study-guides/ronin-handan/", "浪人の判断"),
            ("/study-guides/heigan-zenochi/", "併願の全落ちを防ぐ組み方"),
            ("/study-guides/parents-koekake/", "受験生への声かけ（保護者向け）"),
        ],
        "faq": [
            ("不合格だった子どもに、最初に何と言えばいいですか？",
             "原因の追及や次の進路の話は急がず、「お疲れさま」「まずは休もう」といった、結果ではなく本人に向けた短い言葉に留めてください。進路の話は、残っている日程と期限を保護者側で先にそろえてから、落ち着いたタイミングで切り出す方が判断しやすくなります。"),
            ("全落ちしてしまった場合、まだ間に合う入試はありますか？",
             "時期によっては、国公立の後期日程や私立の後期・3月入試など、出願が間に合う入試が残っている場合があります。また、補欠からの繰り上げ合格が動く大学もあります。いずれも年度と大学で異なるため、まず各大学の入試日程と手続き要項を期限順に確認してください。"),
            ("進学か浪人かは、いつまでに決めればいいですか？",
             "物理的な締切は、合格済みの大学の入学手続き期限です。その前日を判断の期限と先に決め、間に浪人の1年の過ごし方と費用感、進学先で学べることなどの材料をそろえてください。発表直後の感情の波の中で即決しないことが大切です。"),
            ("浪人するかどうかは、親が決めてよいですか？",
             "最終的には本人の意思が中心にあることが大切です。保護者の役割は、費用の範囲や選択肢の材料をそろえ、本人が判断できる状態を作ることです。本人の納得がないまま決めると、どちらの道でも後悔が残りやすくなります。"),
        ],
    },
]


CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    # --- A: 新規ページへの文脈リンク ---
    {"file": "study-guides/mensetsu-taisaku/index.html", "sec_id": "r479-mensetsu-gd",
     "section": """
<section id="r479-mensetsu-gd"><h2>グループディスカッションが課される場合は、進め方の型も確認しましたか</h2>
<p>面接とあわせて集団討論が課される大学では、見られる観点が個人面接と異なります。当日の流れと発言の切り口を先に押さえてください。</p>
<ul>
<li><a href="/study-guides/group-discussion-taisaku/">グループディスカッション対策</a>｜当日の流れの型と発言の作り方</li>
</ul>
""" + CTA.format(lead="推薦入試の準備で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/sogogata/index.html", "sec_id": "r479-sogogata-gd",
     "section": """
<section id="r479-sogogata-gd"><h2>選考にグループディスカッションがある場合は、過程の見られ方を確認しましたか</h2>
<p>集団討論では、正解を当てる力ではなく、話し合いを結論へ進める動きが見られます。発言の量より役割を意識した準備が要ります。</p>
<ul>
<li><a href="/study-guides/group-discussion-taisaku/">グループディスカッション対策</a>｜進め方と発言の作り方</li>
</ul>
""" + CTA.format(lead="総合型選抜の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/futoukou-tsushin/index.html", "sec_id": "r479-futoko-moshi",
     "section": """
<section id="r479-futoko-moshi"><h2>模試は、受けられる形と結果の見方を確認しましたか</h2>
<p>学校経由の申込がない場合でも、個人申込や形式の選択肢があることがあります。判定は割り引いて、単元ごとの穴の測定に使ってください。</p>
<ul>
<li><a href="/study-guides/futoko-moshi-ukekata/">不登校・通信制の模試の受け方</a>｜選択肢の確認方法と結果の見方</li>
</ul>
""" + CTA.format(lead="学習の再開と模試の使い方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/moshi-kekka-mikata/index.html", "sec_id": "r479-moshimikata-futoko",
     "section": """
<section id="r479-moshimikata-futoko"><h2>不登校・通信制の場合は、受け方そのものも確認しましたか</h2>
<p>学習の空白がある場合の判定の割り引き方と、会場受験が難しいときの選択肢は、一般の受け方と少し異なります。</p>
<ul>
<li><a href="/study-guides/futoko-moshi-ukekata/">不登校・通信制の模試の受け方</a>｜選択肢の確認方法と結果の見方</li>
</ul>
""" + CTA.format(lead="模試の使い方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "for-parents/index.html", "sec_id": "r479-parents-fugokaku",
     "section": """
<section id="r479-parents-fugokaku"><h2>不合格発表のあとの対応は、期限順に整理できていますか</h2>
<p>発表直後は声かけを整え、後期・3月入試・繰り上げの確認を期限順に進めることが、家庭の判断を落ち着かせます。</p>
<ul>
<li><a href="/study-guides/parents-fugokaku-taio/">不合格発表のあと、保護者ができること</a>｜声かけと次の一手の整理</li>
</ul>
""" + CTA.format(lead="今後の進め方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/parents-ronin-handan/index.html", "sec_id": "r479-roninhandan-fugokaku",
     "section": """
<section id="r479-roninhandan-fugokaku"><h2>判断の前に、発表直後の声かけと受け皿の確認は済みましたか</h2>
<p>浪人か進学かの判断は、残っている入試と手続き期限を並べてから行うと、感情に引っ張られにくくなります。</p>
<ul>
<li><a href="/study-guides/parents-fugokaku-taio/">不合格発表のあと、保護者ができること</a>｜声かけと次の一手の整理</li>
</ul>
""" + CTA.format(lead="進路の判断で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    # --- C: 被リンク最弱5ページへの補完（r476〜r478と非重複） ---
    {"file": "specialty/hosei/index.html", "sec_id": "r479-hosei-tnittei",
     "section": """
<section id="r479-hosei-tnittei"><h2>科目負担の軽い受け皿として、T日程の仕組みも確認しましたか</h2>
<p>法政のT日程は、少ない科目数で受けられる方式として併願設計に入りやすい一方、方式ごとの確認が要ります。</p>
<ul>
<li><a href="/specialty/hosei-t-nittei/">法政大学のT日程：2科目の受け方と英語免除の使い方</a></li>
</ul>
""" + CTA.format(lead="法政の受け方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/march/index.html", "sec_id": "r479-march-tnittei",
     "section": """
<section id="r479-march-tnittei"><h2>MARCHの穴場方式として、法政T日程の位置づけも見ましたか</h2>
<p>科目数が絞られる方式は、併願全体の負担配分を変えます。MARCH内の方式比較とあわせて確認してください。</p>
<ul>
<li><a href="/specialty/hosei-t-nittei/">法政大学のT日程：2科目の受け方と英語免除の使い方</a></li>
</ul>
""" + CTA.format(lead="MARCHの併願設計で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/keio/index.html", "sec_id": "r479-keio-hiyo",
     "section": """
<section id="r479-keio-hiyo"><h2>慶應の費用面は、初年度納入金と総額で確認しましたか</h2>
<p>進学先の検討では、受験にかかる費用と入学後の納入金を総額で並べると、家庭の判断材料がそろいます。</p>
<ul>
<li><a href="/specialty/keio-hiyo/">慶應義塾大学の受験費用：初年度納入金と塾代の総額で確認する</a></li>
</ul>
""" + CTA.format(lead="慶應の受験計画で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/gakuhi/index.html", "sec_id": "r479-gakuhi-keio",
     "section": """
<section id="r479-gakuhi-keio"><h2>大学別の費用は、志望校ごとに確認しましたか</h2>
<p>学費の総額は大学・学部で異なります。志望校が固まったら、大学別の費用ページで確認先を押さえてください。</p>
<ul>
<li><a href="/specialty/keio-hiyo/">慶應義塾大学の受験費用：初年度納入金と塾代の総額で確認する</a></li>
<li><a href="/specialty/waseda-hiyo/">早稲田大学の受験費用：初年度納付金と塾代の総額で確認する</a></li>
</ul>
""" + CTA.format(lead="費用と進学先の判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/waseda/index.html", "sec_id": "r479-waseda-hiyo",
     "section": """
<section id="r479-waseda-hiyo"><h2>早稲田の費用面は、初年度納付金と総額で確認しましたか</h2>
<p>学部が多い大学ほど、費用の確認は学部単位になります。入学後の納付金と受験費用を総額で並べてください。</p>
<ul>
<li><a href="/specialty/waseda-hiyo/">早稲田大学の受験費用：初年度納付金と塾代の総額で確認する</a></li>
</ul>
""" + CTA.format(lead="早稲田の受験計画で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/nitto-komasen/index.html", "sec_id": "r479-nitto-kobun",
     "section": """
<section id="r479-nitto-kobun"><h2>日東駒専では、漢文がいらない方式も確認しましたか</h2>
<p>国語の出題範囲は方式ごとに異なり、漢文を含まない方式を選べる場合があります。負担の配分を決める材料にしてください。</p>
<ul>
<li><a href="/specialty/nitto-komasen-kobun/">日東駒専で漢文がいらない方式：4大学の国語の出題範囲を比べる</a></li>
</ul>
""" + CTA.format(lead="日東駒専の国語対策で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kobun-tango-bunpo/index.html", "sec_id": "r479-kobun-nitto",
     "section": """
<section id="r479-kobun-nitto"><h2>古文の基礎とあわせて、漢文がいらない方式も見ましたか</h2>
<p>単語と文法は土台です。その先は、受ける大学群の出題範囲の確認です。漢文を含まない方式があるかどうかで、学習の配分が変わります。</p>
<ul>
<li><a href="/specialty/nitto-komasen-kobun/">日東駒専で漢文がいらない方式：4大学の国語の出題範囲を比べる</a></li>
</ul>
""" + CTA.format(lead="古文の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/suberidome-nankou/index.html", "sec_id": "r479-suberidome-nashi",
     "section": """
<section id="r479-suberidome-nashi"><h2>滑り止めを置かない選択をする場合は、リスクの見積もりもしましたか</h2>
<p>校数を絞る判断自体はあり得ますが、置かない場合の受け皿と判断軸を先に確認してから決めてください。</p>
<ul>
<li><a href="/study-guides/suberidome-nashi/">滑り止めなしで受ける受験は成立するか：条件で分けて考える</a></li>
</ul>
""" + CTA.format(lead="併願の組み方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/heiganko-kimekata/index.html", "sec_id": "r479-kimekata-nashi",
     "section": """
<section id="r479-kimekata-nashi"><h2>併願校を決める中で、滑り止めを置かない案も検討しましたか</h2>
<p>安全圏を置くかどうかは家庭の方針で変わります。置かない場合のリスクと代替の受け皿を並べて判断してください。</p>
<ul>
<li><a href="/study-guides/suberidome-nashi/">滑り止めなしで受ける受験は成立するか：条件で分けて考える</a></li>
</ul>
""" + CTA.format(lead="併願校の決め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
]


def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1


def hub_add(sec_anchor, items):
    p = PUB / "study-guides/index.html"
    s = p.read_text(encoding="utf-8")
    i = s.index(sec_anchor)
    j = s.index("</ul>", i)
    add = ""
    for href, label in items:
        if f'href="{href}"' in s:
            print(f"hub: {href} already present, skip")
            continue
        add += f'<li><a href="{href}">{label}</a></li>'
    if add:
        s = s[:j] + add + s[j:]
        p.write_text(s, encoding="utf-8")
        print(f"hub {sec_anchor}: added {add.count('<li>')} items")
    return 1 if add else 0


if __name__ == "__main__":
    total = 0
    for pg in PAGES:
        total += build_page(pg)
    for g in SECTIONS:
        total += add_section(g["file"], g["sec_id"], g["section"])
    total += hub_add('<section id="s78-new-guides">', [
        ("/study-guides/group-discussion-taisaku/", "グループディスカッション対策（総合型選抜）"),
    ])
    total += hub_add('<section id="r372b-hub">', [
        ("/study-guides/futoko-moshi-ukekata/", "不登校・通信制の模試の受け方"),
        ("/study-guides/parents-fugokaku-taio/", "不合格発表のあと、保護者ができること"),
    ])
    print("total changes:", total)
