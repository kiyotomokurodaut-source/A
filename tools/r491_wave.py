#!/usr/bin/env python3
"""r491: 本人の追加指示（2026-12-26 08:15「SEOさらに強化」）による追加ウェーブ。
「私立大学一般選抜の直前期」と「高2の冬＝新高3の始動期」の2クラスタで、未カバーテーマ3ページを新設し、
強い関連ページから文脈リンクを各2件配線する。
既存カバー済みテーマ（私立直前対策・連日受験・併願設計・出願手続き・過去問の使い方・当日の動き方・得点調整、
高2冬休み・新高3春休み・高3年間日程）は重複作成しない。
事実は検証できる一般論のみ。特定大学の個別日程・未検証の数値・実績・体験談は書かない。
冪等：既存ページ・既存セクションはスキップする。"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATE = "2026-12-26"
DATE_JA = "2026年12月26日"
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
    assert OLD_TITLE in doc and OLD_DESC in doc, "template title/desc mismatch"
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
        "slug": "kou2-3gakki",
        "title": "高2の3学期の過ごし方｜高3の0学期にやることと春休みへの引き継ぎ｜黒田塾",
        "desc": "高2の3学期は、冬休みの切り替えと春休みの本格始動の間にある「高3の0学期」。学校がある期間だからこそ量より継続の設計が要る。3学期にやること、定期テストとの付き合い方、春休みへの引き継ぎを整理。45分の無料相談で新高3の進め方を相談できる。",
        "keywords": "高2 3学期 勉強, 高3の0学期, 高2 3学期 やること, 新高3 準備 3学期",
        "crumb": "高2の3学期（高3の0学期）の過ごし方",
        "h1": "高2の3学期の過ごし方：「高3の0学期」にやることと、春休みへの引き継ぎ",
        "cta_topic": "新高3の進め方",
        "intro": "高2の冬休みに「受験生に切り替える」と決めても、3学期が始まると学校の授業と定期テストに流され、気づけば春休みという人は少なくありません。3学期は、冬休み（まとまった時間で切り替える期間）と春休み（本格始動の期間）の間にある、学校と並行しながら受験勉強を「続ける型」を作る期間です。このページでは、3学期の位置づけと、やることの絞り方、定期テストとの付き合い方、春休みへの引き継ぎを整理します。",
        "summary": [
            "3学期の役割は、冬休みに始めた勉強を学校のある日常の中で継続する型を作ること",
            "やることは英数の基礎の残りを終わらせることに絞り、広げすぎない",
            "春休みに入る前に、志望校の仮決定と年間計画の骨格、模試の日程確認まで済ませる",
        ],
        "definition": "高3の0学期とは、高2の3学期を、高3の学習の準備期間として捉える呼び方です。学校の授業が通常どおりあるため、冬休みのような長時間の勉強は前提にできず、平日の限られた時間で受験勉強を継続する設計が中心になります。",
        "table": [
            ("位置づけ", "冬休みの切り替えと春休みの本格始動の間にある継続の期間", "高2の冬休み・新高3の春休みのページとあわせて確認"),
            ("中心課題", "英数の基礎の残りを終わらせ、苦手単元を洗い出す", "冬休みに作った学習計画の進み具合"),
            ("引き継ぎ", "志望校の仮決定・年間計画の骨格・模試の日程を春休み前に決める", "高3の年間日程のページ"),
        ],
        "toc": ["3学期は「量」より「継続の型」を作る期間", "3学期にやること：英数の基礎の残りを終わらせる",
                "定期テストとの付き合い方", "春休みへの引き継ぎ：3月までに決めること"],
        "sections": [
            ("3学期は「量」より「継続の型」を作る期間",
             "<p>3学期は授業・定期テスト・学校行事が通常どおりあり、冬休みと同じペースの勉強は続きません。ここで「冬休みほど進まない」と焦って計画を組み直すより、平日は短くても毎日触れる科目を決め、休日にまとめて進める、という学校のある生活に合った型を作ることが先です。型ができていれば、春休みと高3の4月はその延長で量を増やせます。</p><p>逆に、3学期に完全に止まってしまうと、春休みの始動は「再開」から始まり、立ち上がりに時間がかかります。3学期の目標は、進んだ量ではなく、途切れさせないこと自体に置いてください。</p>"),
            ("3学期にやること：英数の基礎の残りを終わらせる",
             "<p>内容は冬休みの続きです。英語は単語・文法の基礎範囲の残り、数学は既習範囲の典型問題の解き直しを、3学期の終わりまでに一通り終えることを目安にします。冬休みに洗い出した苦手単元は、3学期のうちに「どこでつまずくか」を具体的に特定しておくと、春休みの計画が立てやすくなります。</p><p>新しい科目や新しい参考書を増やす時期ではありません。手を広げるのは、基礎の残りが終わってからです。国公立志望で理科・社会が必要な人も、3学期は英数の基礎を優先し、他科目は学校の授業の理解を保つ範囲にとどめるのが基本です。</p>"),
            ("定期テストとの付き合い方",
             "<p>3学期の定期テストは、受験勉強と完全に切り離す必要はありません。出題範囲が受験の基礎範囲と重なる科目では、テスト勉強そのものが基礎の確認になります。受験と関係の薄い範囲に時間を割きすぎないよう、科目ごとに「受験勉強として兼ねる」「学校用に最低限で済ませる」の線引きを先に決めておきます。</p><p>評定が推薦入試等で関わる可能性がある人は、その分だけ学校の成績も軽視できません。自分の志望する入試方式で評定がどう扱われるかは、方式ごとに異なるため、募集要項の確認が前提です。一般選抜中心で進める場合も、テスト期間に受験勉強が完全に止まらないよう、最低限の継続ライン（例：英単語だけは毎日）を決めておきます。</p>"),
            ("春休みへの引き継ぎ：3月までに決めること",
             "<ol><li>志望校の仮決定：第一志望と、その周辺の大学群を仮でよいので決める</li><li>年間計画の骨格：春・夏・秋・冬に何を終えるかの大枠を置く（詳細は高3の年間日程のページ）</li><li>模試の日程確認：新年度の模試の予定を早めに把握し、受験する模試を決める</li><li>3学期の残課題の棚卸し：終わらなかった基礎範囲を春休みの計画へ明示的に引き継ぐ</li></ol><p>春休みは短いため、計画づくりに春休みを使うと実働が削られます。決めることは3学期のうちに決め、春休みは実行から入れる状態にしておくことが、3学期の仕上げです。</p>"),
        ],
        "related": [
            ("/study-guides/kou2-fuyuyasumi/", "高2の冬休みの勉強法"),
            ("/study-guides/spring-break-shin-kou3/", "新高3の春休みの勉強法"),
            ("/study-guides/kou3-nenkan-schedule/", "高3の年間日程と月別の進め方"),
            ("/study-guides/kou2-juku/", "高2の塾の始め方"),
            ("/daigaku-juken/itsukara/", "大学受験の勉強はいつから始めるか"),
            ("/study-guides/kou2-eigo/", "高2の英語の仕上げ方"),
        ],
        "faq": [
            ("高2の3学期から受験勉強を始めても間に合いますか？",
             "冬休みに始めていない場合でも、3学期は十分に始動の期間になります。大切なのは量の挽回ではなく、英数の基礎から順に積み上げる順番を守ることです。現在地によって優先順位は変わるため、計画は一人で抱えず早めに相談してください。"),
            ("3学期の定期テストは受験勉強のために手を抜いてよいですか？",
             "一律に手を抜く判断は勧めません。範囲が受験と重なる科目はテスト勉強がそのまま基礎確認になりますし、推薦入試等を使う可能性がある人は評定も関わります。科目ごとに兼ねる範囲と最低限で済ませる範囲を分けるのが現実的です。"),
            ("部活が3学期も続く場合はどう進めますか？",
             "平日は短時間でも毎日触れる科目を1つ決め、演習量は休日に寄せる設計にします。部活の引退時期は人によって異なるため、引退後に量を増やす前提で、3学期は継続の型づくりに絞るのが無理のない進め方です。"),
            ("冬休みと3学期では、勉強の進め方は何が違いますか？",
             "冬休みはまとまった時間で切り替えと基礎の着手をする期間、3学期は学校と並行して継続の型を作る期間です。3学期に冬休みと同じ量を求めると続かなくなるため、平日と休日で役割を分けて設計します。"),
        ],
    },
    {
        "slug": "parents-kou2-fuyu",
        "title": "高2の冬に親ができること｜新高3の始動を支える関わり方｜黒田塾",
        "desc": "高2の冬は、お子さんが受験生へ切り替わる始動期。親が先回りしすぎても、放置しても始動は遅れる。親子で受験までの見通しを共有すること、情報と実務の整理、声かけの置き方、塾を検討する時期の考え方を、保護者向けに整理。45分の無料相談で進め方を相談できる。",
        "keywords": "高2 冬 親 できること, 新高3 保護者 関わり方, 高校2年 受験 親 サポート, 高2 冬 塾 検討",
        "crumb": "高2の冬に親ができること",
        "h1": "高2の冬に親ができること：新高3の始動を支える関わり方と実務の整理",
        "cta_topic": "新高3の進め方（保護者相談）",
        "intro": "高2の冬は、お子さんが「受験生になる」始動期です。この時期、保護者の関わり方は両極に寄りがちです。心配のあまり先回りして志望校や塾を決めてしまうと本人の反発を招き、本人に任せきりにすると始動そのものが春までずれ込むことがあります。親の役割は、勉強の中身に踏み込むことではなく、見通しと環境と実務を整えることです。このページでは、高2の冬に保護者ができることを、見通しの共有、情報と実務の整理、声かけ、塾の検討の4つに分けて整理します。",
        "summary": [
            "親の役割は勉強の管理ではなく、受験までの見通しを親子で共有し、環境と実務を整えること",
            "入試方式の大枠と費用の見通しは、親が先に整理しておくと直前期に慌てない",
            "塾・予備校の検討は、始動の遅れが見えた時点が一つの目安。本人の納得を経て決める",
        ],
        "definition": "高2の冬の保護者の関わりとは、お子さんが新高3として受験勉強を始動する時期に、保護者が見通しの共有・情報と実務の整理・生活環境の調整を担うことです。学習内容そのものの指導や管理は本人の領域であり、保護者は土台づくりに徹するのが基本とされます。",
        "table": [
            ("見通し", "受験までの大まかな流れを親子で一度共有する", "高3の年間日程のページ"),
            ("実務", "入試方式の大枠と費用の見通しを先に整理する", "受験費用の全体像のページ"),
            ("関わり方", "勉強の指示より、環境と声かけで始動を支える", "このページの声かけの節"),
        ],
        "toc": ["まず親子で「受験までの見通し」を共有する", "親が先に整理しておく情報と実務",
                "声かけと関わり方：指示より環境", "塾・予備校を検討するなら冬のうちに"],
        "sections": [
            ("まず親子で「受験までの見通し」を共有する",
             "<p>始動が遅れる家庭に多いのは、親だけが焦り、本人は受験までの距離感を持てていない状態です。冬のうちに一度、「高3の1年間は大まかにこう進む」という見通しを親子で共有してください。月ごとの流れは高3の年間日程のページが使えます。志望校をこの時点で確定させる必要はなく、第一志望の仮置きと、受験する入試方式の大枠（一般選抜中心か、推薦も視野に入れるか）が共有できれば十分です。</p><p>この話し合いは、説教の場ではなく予定の確認の場にするのが要点です。本人が自分の言葉で「いつまでに何をする年か」を言える状態になれば、冬の目的はほぼ達しています。</p>"),
            ("親が先に整理しておく情報と実務",
             "<p>保護者が先に持っておくと後で効くのは、入試方式の大枠と費用の見通しです。大学受験には一般選抜のほか、学校推薦型・総合型などの方式があり、方式によって準備の時期も必要なものも変わります。お子さんの志望先でどの方式が使えるかは、各大学の募集要項が正本です。個別の日程は年度で変わるため、冬の時点では「方式の大枠」までに留め、詳細は高3になってから要項で確認します。</p><p>費用は、受験料・交通費・宿泊費などの受験そのものの費用と、塾など学習支援の費用に分けて見通しを立てます。全体像は受験費用のページで整理しています。お金の話を直前期に初めてすると親子双方の負担になるため、冬のうちに大枠だけでも共有しておくことを勧めます。</p>"),
            ("声かけと関わり方：指示より環境",
             "<p>「勉強しなさい」という声かけは、始動期にはほぼ効かず、関係を硬くするだけになりがちです。代わりに効くのは、勉強する時間と場所が自然に確保される環境づくりと、始めたことを認める声かけです。冬休みに作った計画が3学期に崩れかけたときも、量の不足を指摘するより、「平日は短くても続ける型に変えよう」と計画側の調整に話を持っていく方が、本人の動きは止まりません。</p><p>模試の結果が返ってきた際も、判定の文字だけを取り上げないことが大切です。結果の読み解きは本人と一緒に、次にやることへ変換する形で行ってください。保護者向けの声かけ全般は、保護者向けのページでも扱っています。</p>"),
            ("塾・予備校を検討するなら冬のうちに",
             "<p>塾の検討は、「始動が遅れている」「計画の立て方と進み具合の確認を外から入れたい」という状態が見えたときが一つの目安です。高3の春以降は各塾とも混み合い、体験や相談の日程も取りにくくなります。冬のうちに候補を絞り、体験を受けて本人が納得して決める進め方が、後の継続にもつながります。</p><p>比較の観点は、料金の総額だけでなく、誰が担当するか、計画の管理まで含むか、お子さんの現在地に合った指導形式か、です。保護者だけで決めて通わせる形は長続きしにくいため、最終判断には必ず本人の体験と納得を挟んでください。</p>"),
        ],
        "related": [
            ("/study-guides/parents-university-exam/", "大学受験に向けた保護者の関わり方"),
            ("/study-guides/kou2-3gakki/", "高2の3学期（高3の0学期）の過ごし方"),
            ("/study-guides/kou2-fuyuyasumi/", "高2の冬休みの勉強法"),
            ("/study-guides/kou2-juku/", "高2の塾の始め方"),
            ("/study-guides/juken-hiyo-zentaizo/", "大学受験にかかる費用の全体像"),
            ("/for-parents/", "保護者向けの案内"),
        ],
        "faq": [
            ("親が志望校を決めてしまってもよいですか？",
             "最終決定は本人のものにするのが原則です。冬の時点では、親は選択肢と情報（方式の大枠や費用の見通し）をそろえる役割に徹し、志望校は仮置きの共有までに留めてください。本人の納得がない志望校は、直前期の踏ん張りが効きにくくなります。"),
            ("高2の冬から塾は必要ですか？",
             "全員に必要というものではありません。自分で計画を立てて継続できる場合は独学でも進められます。始動が遅れている、計画の確認役がほしい、苦手科目の進め方が分からない、といった状態があれば、冬のうちの検討に意味があります。"),
            ("子どもが受験の話を嫌がります。どう切り出せばよいですか？",
             "勉強の指示ではなく、予定の確認として切り出すのが有効です。「高3の1年間の流れを一緒に見よう」という形なら、説教に聞こえにくくなります。年間日程のページなどを材料に、事実を並べる場にしてください。"),
            ("費用の話は本人にどこまで伝えるべきですか？",
             "金額の細部まで共有する必要はありませんが、塾や受験方式の選択肢が費用と無関係でない以上、大枠は冬のうちに親子で共有しておく方が、直前期の判断がぶれません。隠したまま直前期に制限が出ると、本人の意欲に影響することがあります。"),
        ],
    },
    {
        "slug": "shiritsu-zenjitsu",
        "title": "私立大学一般入試の前日の過ごし方｜確認リストと勉強の切り上げ方｜黒田塾",
        "desc": "私立大学の一般入試は試験日が複数あり、前日が何度も来る。大学ごとに違う開始時刻・会場・持ち物の確認、前日にやることとやらないこと、連日受験のときの前日の整え方を整理。45分の無料相談で直前期の進め方を相談できる。",
        "keywords": "私立大学 入試 前日, 私立 一般入試 前日 過ごし方, 受験 前日 確認リスト, 連日受験 前日",
        "crumb": "私立大学一般入試の前日の過ごし方",
        "h1": "私立大学一般入試の前日の過ごし方：確認リストと、勉強の切り上げ方",
        "cta_topic": "私立一般入試の直前期の進め方",
        "intro": "私立大学の一般入試では、2月を中心に試験日が複数並び、「前日」が何度もやってきます。しかも私立は、試験の開始時刻も会場も、持ち物や計算機などの扱いも大学ごとに異なります。前日の役割は、新しい勉強をすることではなく、翌日の条件をそろえ、確認を終えて、早く切り上げることです。このページでは、私立の前日にやる確認と、勉強の切り上げ方、連日受験のときの前日の整え方を整理します。直前1か月の全体計画は、私立大学一般入試の直前対策のページで扱います。",
        "summary": [
            "私立の前日は「翌日の条件をそろえる日」。開始時刻・会場・持ち物は大学ごとに募集要項で確認する",
            "前日の勉強は確認だけに絞り、新しい問題集や新しい解法には手を出さない",
            "連日受験では、前日そのものが別の大学の試験日になる。夜の確認は最小限の型に決めておく",
        ],
        "definition": "私立大学一般入試の前日準備とは、翌日に受験する大学・学部ごとに異なる試験開始時刻、試験会場、持ち物の条件を募集要項と受験票でそろえ、当日の移動と起床の時刻を確定させる実務です。私立は日程が複数あるため、この準備を試験日ごとに繰り返す点が共通テストの前日と異なります。",
        "table": [
            ("確認の正本", "受験する大学の募集要項と受験票（大学ごとに条件が異なる）", "各大学の募集要項・受験票"),
            ("前日の勉強", "暗記物の最終確認と形式の見直しまで。新規の学習はしない", "直前対策のページの計画に沿う"),
            ("切り上げ", "翌日の起床時刻から逆算し、睡眠を優先して早めに終える", "受験前日の睡眠のページ"),
        ],
        "toc": ["私立の前日は「大学ごとに違う」をそろえる日", "前日の確認リスト",
                "前日の勉強は「確認だけ」に切り上げる", "連日受験のときの前日の整え方"],
        "sections": [
            ("私立の前日は「大学ごとに違う」をそろえる日",
             "<p>共通テストと違い、私立大学の一般入試は大学ごとに試験の設計が独立しています。開始時刻、集合の目安、試験会場（キャンパスとは限らず、地方会場や貸し会場の場合もあります）、持ち込める物・使える物の条件は、同じ受験生でも日によって変わります。前日の第一の仕事は、翌日の大学の募集要項と受験票を開き、この条件をその日の分だけ確定させることです。</p><p>とくに会場は、前の試験日と場所が違うことが珍しくありません。「昨日と同じ感覚」で動くと、移動時間の読み違いが起きます。会場までの経路と所要時間は、前日のうちにその日専用のものとして確認し直してください。</p>"),
            ("前日の確認リスト",
             "<ol><li>受験票と、本人確認に使う物（大学の指定に合わせる）</li><li>翌日の開始時刻と、会場到着の目標時刻、起床時刻</li><li>会場までの経路と乗り換え、遅延時の代替経路</li><li>筆記用具と時計など、持ち物の条件（大学ごとに可否が異なるため要項で確認）</li><li>昼食と休憩時間の過ごし方の想定（会場周辺で買える前提にしない）</li><li>翌日以降の試験日程も含めた、荷物の組み直し</li></ol><p>持ち物全体の考え方は当日の持ち物リストのページにまとめています。前日は、その中から「明日の大学の条件に合うもの」だけを選んでそろえる作業だと捉えてください。</p>"),
            ("前日の勉強は「確認だけ」に切り上げる",
             "<p>前日に新しい問題集や新しい単元に手を出すと、解けない問題に触れて不安だけが残り、睡眠も削られます。前日の勉強は、暗記物の最終確認、過去問で解いた問題の解法の見直し、時間配分の再確認までに絞るのが原則です。目安として、勉強は夕方から夜の早い時間で終え、残りは翌日の準備と休息に使います。</p><p>どうしても不安な科目がある場合は、その科目の「確認リスト」だけを作って眺める形に留めます。解き直しは翌日以降の試験日の合間に行う分と混同せず、前日は翌日の1校に集中する日と決めてください。</p>"),
            ("連日受験のときの前日の整え方",
             "<p>試験日が連続する場合、前日は別の大学の試験を終えた夜になります。この夜にできることは限られるため、確認作業は型を決めて最小化します。帰宅後にやるのは、翌日の受験票・会場・開始時刻の確認と荷物の入れ替え、軽い食事と入浴、そして早めの就寝です。その日の試験の自己採点や反省会は、連日が終わるまで後回しにします。</p><p>連日受験全体の組み方（回復を前提にした日程設計）は直前対策のページで扱っています。前日の整え方は、その計画を実行する単位として、毎回同じ手順で回すことが疲労の蓄積を抑えます。緊張で眠れない場合の整え方は、受験前日の睡眠のページを参照してください。</p>"),
        ],
        "related": [
            ("/study-guides/shiritsu-ippan-chokuzen/", "私立大学一般入試の直前1か月の対策計画"),
            ("/honban/suimin/", "受験前日の睡眠"),
            ("/honban/mochimono/", "大学受験当日の持ち物リスト"),
            ("/honban/tojitsu-nagare/", "大学受験当日の動き方"),
            ("/study-guides/kyotsu-zenjitsu-tojitsu/", "共通テスト前日・当日の過ごし方"),
            ("/study-guides/heigan-nittei-kasanari/", "併願で試験日が重なるときの選び方"),
        ],
        "faq": [
            ("私立入試の前日に過去問は解いてもよいですか？",
             "新しい年度の過去問を時間を計って解くのは勧めません。解けなかった場合の不安が残り、睡眠にも響きます。前日は、すでに解いた問題の解法の見直しと暗記物の確認までに留めてください。"),
            ("前日は何時まで勉強してよいですか？",
             "一律の時刻はありませんが、翌日の起床時刻から逆算して睡眠時間を確保できる範囲が上限です。私立は試験日が複数あるため、1日の無理が後半の日程に響きます。夜の早い時間に切り上げる前提で計画してください。"),
            ("試験会場の下見は必要ですか？",
             "必須ではありませんが、初めて行く会場で、経路や所要時間に不安がある場合は有効です。下見に行けない場合も、前日のうちに経路検索で所要時間と代替経路を確認し、到着目標に余裕を持たせてください。"),
            ("前日に別の大学の試験がある日は、どう過ごせばよいですか？",
             "その日の試験が終わったら、自己採点は連日が終わるまで後回しにし、翌日の確認（受験票・会場・開始時刻）と荷物の入れ替えだけを行って早めに休みます。確認の手順を毎回同じ型にしておくことが大切です。"),
        ],
    },
]


CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "study-guides/kou2-fuyuyasumi/index.html", "sec_id": "r491-fuyu-3gakki",
     "section": """
<section id="r491-fuyu-3gakki"><h2>冬休みが終わった後、3学期はどう過ごしますか</h2>
<p>冬休みで切り替えた勉強は、学校が始まる3学期に継続の型へ移す必要があります。3学期を「高3の0学期」として使う進め方をまとめました。</p>
<ul>
<li><a href="/study-guides/kou2-3gakki/">高2の3学期の過ごし方</a>｜高3の0学期にやることと春休みへの引き継ぎ</li>
</ul>
""" + CTA.format(lead="新高3の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/spring-break-shin-kou3/index.html", "sec_id": "r491-spring-3gakki",
     "section": """
<section id="r491-spring-3gakki"><h2>春休みの前に、3学期の引き継ぎは済んでいますか</h2>
<p>春休みを計画づくりで終わらせないためには、3学期のうちに志望校の仮決定と残課題の棚卸しを済ませておくことが前提になります。</p>
<ul>
<li><a href="/study-guides/kou2-3gakki/">高2の3学期の過ごし方</a>｜春休みへの引き継ぎで決めること</li>
</ul>
""" + CTA.format(lead="春休みの計画で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/parents-university-exam/index.html", "sec_id": "r491-parents-kou2fuyu",
     "section": """
<section id="r491-parents-kou2fuyu"><h2>お子さんが高2の冬を迎える保護者の方へ</h2>
<p>高2の冬は始動期で、保護者の関わり方が結果を左右します。見通しの共有、情報と実務の整理、声かけの置き方を学年特化でまとめました。</p>
<ul>
<li><a href="/study-guides/parents-kou2-fuyu/">高2の冬に親ができること</a>｜新高3の始動を支える関わり方</li>
</ul>
""" + CTA.format(lead="お子さんの始動で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kou2-juku/index.html", "sec_id": "r491-kou2juku-parents",
     "section": """
<section id="r491-kou2juku-parents"><h2>塾の検討とあわせて、保護者の関わり方も整理しましたか</h2>
<p>高2の冬の塾選びは、親子で受験までの見通しを共有したうえで進めると判断がぶれません。保護者が先に整理しておく情報と実務をまとめました。</p>
<ul>
<li><a href="/study-guides/parents-kou2-fuyu/">高2の冬に親ができること</a>｜塾を検討する時期の考え方</li>
</ul>
""" + CTA.format(lead="高2の冬の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/shiritsu-ippan-chokuzen/index.html", "sec_id": "r491-chokuzen-zenjitsu",
     "section": """
<section id="r491-chokuzen-zenjitsu"><h2>直前1か月の計画に、前日の過ごし方は入っていますか</h2>
<p>私立は試験日が複数あり、前日が何度も来ます。大学ごとに違う条件のそろえ方と、勉強の切り上げ方を前日専用にまとめました。</p>
<ul>
<li><a href="/study-guides/shiritsu-zenjitsu/">私立大学一般入試の前日の過ごし方</a>｜確認リストと連日受験の整え方</li>
</ul>
""" + CTA.format(lead="直前期の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "honban/tojitsu-nagare/index.html", "sec_id": "r491-tojitsu-zenjitsu",
     "section": """
<section id="r491-tojitsu-zenjitsu"><h2>当日の動き方の前に、私立の前日の確認は済んでいますか</h2>
<p>私立大学は大学ごとに開始時刻・会場・持ち物の条件が異なります。当日の動きを固める前提として、前日にそろえる確認をまとめました。</p>
<ul>
<li><a href="/study-guides/shiritsu-zenjitsu/">私立大学一般入試の前日の過ごし方</a>｜確認リストと勉強の切り上げ方</li>
</ul>
""" + CTA.format(lead="本番直前の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
    total += hub_add('<section id="r446-links-judge">', [
        ("/study-guides/kou2-3gakki/", "高2の3学期の過ごし方"),
        ("/study-guides/parents-kou2-fuyu/", "高2の冬に親ができること"),
        ("/study-guides/shiritsu-zenjitsu/", "私立大学一般入試の前日の過ごし方"),
    ])
    print("total changes:", total)
