#!/usr/bin/env python3
"""r478: 露出拡大ウェーブ（本人の2026-12-25 11:23指示）。
A. 新規ロングテールガイド3ページ新設（傾斜配点・繰り上げ合格・同日体験受験）
B. 被リンク最弱5ページへの文脈リンク補完（r476・r477と対象非重複）
C. facts Q&A 6件は tools/r478_facts_qa.json + build.py の _r478_qa() で取り込む。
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
    # --- JSON-LD rebuild ---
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
    # --- head / chrome replacements ---
    doc = doc.replace(OLD_TITLE, p["title"]).replace(OLD_DESC, p["desc"])
    doc = doc.replace("2026-12-23", DATE).replace(OLD_SLUG, p["slug"])
    # --- main replacement ---
    m0 = doc.index('<main class="detail" id="main-content">') + len('<main class="detail" id="main-content">')
    m1 = doc.index('</main>')
    doc = doc[:m0] + build_main(p) + doc[m1:]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(f"{p['slug']}: created")
    return 1


PAGES = [
    {
        "slug": "kyotsu-keisha-haiten",
        "title": "共通テストの傾斜配点と換算の仕組み｜出願で損をしない読み方｜黒田塾",
        "desc": "傾斜配点があると、共通テストの素点の合計と志望校での得点は一致しない。換算の仕組み、募集要項での確認手順、自己採点を換算後に直して比べる出願判断の進め方を整理。45分の無料相談で出願の組み方を相談できる。",
        "keywords": "共通テスト 傾斜配点, 得点換算 仕組み, 共通テスト 換算 出願, 傾斜配点 調べ方",
        "crumb": "傾斜配点と換算の仕組み",
        "h1": "共通テストの傾斜配点：自己採点を、志望校の物差しに換算してから比べる",
        "cta_topic": "傾斜配点と出願判断",
        "intro": "共通テストの自己採点が終わると、多くの受験生が素点の合計で志望校との距離を測ります。ところが、傾斜配点を採用する大学では、素点の合計がそのまま合否の物差しにはなりません。科目ごとの比重を変えて換算するため、素点では届いていても換算後には届かない、逆に素点では不利でも換算後に順位が入れ替わることがあります。このページでは、傾斜配点の仕組みと、募集要項での確認手順、出願判断への活かし方を整理します。",
        "summary": [
            "傾斜配点では素点の合計と志望校での得点が一致しない",
            "換算の方式は大学・学部・学科ごとに違い、正本は募集要項と大学公表の換算方法",
            "出願判断は、自己採点を換算後の得点に直してから合格最低点の見方と合わせる",
        ],
        "definition": "傾斜配点とは、共通テストや個別試験の科目ごとに配点の比重を変え、特定の科目を重く（または軽く）評価して合計点を計算する方式です。共通テスト利用・併用入試と国公立の総合点計算の両方で使われます。",
        "table": [
            ("対象", "共通テストの科目別得点が大学の配点に換算される", "募集要項の配点表"),
            ("違いが出る所", "得意科目の比重が高い大学では換算後の順位が入れ替わる", "大学公表の換算方法"),
            ("判断の物差し", "素点ではなく換算後の得点で合格最低点と比べる", "過去の合格最低点（換算後の満点基準）"),
        ],
        "toc": ["傾斜配点とは：素点がそのまま使われない仕組み", "換算方式の確認手順（募集要項で見る場所）",
                "換算で順位が入れ替わる典型パターン", "出願判断への活かし方"],
        "sections": [
            ("傾斜配点とは：素点がそのまま使われない仕組み",
             "<p>傾斜配点の代表的な形は3つあります。1つ目は、共通テストの満点を圧縮・拡大して大学独自の満点に直す形です。たとえば900点満点の素点を200点満点に圧縮する大学では、1点の重みが素点とは変わります。2つ目は、科目間の比率を変える形で、英語のリーディングとリスニングの比率変更や、特定科目だけを2倍に数える方式がこれに当たります。3つ目は、二次試験との合算で共通テスト側の比重を学科ごとに変える形です。</p><p>いずれも「どの科目をどれだけ評価するか」という大学側の設計であり、方式は大学・学部・学科ごと、年度ごとに変わることがあります。攻略サイトのまとめではなく、志望校の募集要項そのもので確認することが前提になります。</p>"),
            ("換算方式の確認手順（募集要項で見る場所）",
             "<ol><li>募集要項の「大学入学共通テストの利用科目・配点」の表で、科目ごとの配点と満点を確認する</li><li>リーディングとリスニングなど、科目内の比率が指定されていないか確認する</li><li>「高得点の科目を採用」「第1解答科目のみ採用」等の条件文を見落とさない</li><li>二次試験との配点比率（共通テスト：二次の比率）を総合点の満点とセットで確認する</li><li>昨年度の合格最低点が、換算後の満点のうち何点かを確認する</li></ol><p>手順の中心は、自分の自己採点を「その大学の満点・配点に置き直す」ことです。素点の合計同士の比較は、傾斜配点のある大学では判断材料になりません。</p>"),
            ("換算で順位が入れ替わる典型パターン",
             "<p>よくあるのは、英語の比重が高い大学で、合計点は同じでも英語の得点が高い受験生が換算後に上回るパターンです。逆に、苦手科目の比重が重い大学では、素点の合計が高い受験生が換算後に下がることもあります。理系学部で数学の比重が重い、文系学部で国語の比重が重いといった設計は、得意科目を持つ受験生に有利に働きます。</p><p>ここで大切なのは、パターンを一般論で覚えることではなく、自分の科目別得点を志望校ごとの配点に当てはめて計算し直すことです。計算は単純な掛け算と割り算で足ります。面倒でも、出願前に1校ずつ置き直す作業が、出願の精度を決めます。</p>"),
            ("出願判断への活かし方",
             "<p>出願判断では、換算後の得点を、昨年度の合格最低点（換算後の得点）と比べます。最低点は年度で動くため、1点単位の精密さで比べる意味は薄く、「最低点の少し上を目標に置く」「届かない場合は二次試験での逆転幅を見積もる」という使い方をします。国公立では共通テストと二次の合算で判断するため、二次の配点が重い大学ほど、共通テストの換算後の差は二次で埋めやすくなります。</p><p>私立の共通テスト利用では、換算後の得点だけで合否が決まる方式が多いため、換算の置き直しが出願校の取捨に直結します。自己採点の合計だけで出願を決めず、換算後の姿で並べ替えてから、一般選抜との併願バランスを決めてください。</p>"),
        ],
        "related": [
            ("/study-guides/kyotsu-self-scoring/", "共通テストの自己採点のやり方"),
            ("/study-guides/kyotsu-border-todokanai/", "共通テストがボーダーに届かないとき"),
            ("/study-guides/goukaku-saiteiten-mikata/", "合格最低点の見方"),
            ("/terms/keisha-haiten/", "傾斜配点とは（用語）"),
            ("/study-guides/kyotsu-riyo-nyushi/", "共通テスト利用入試の仕組み"),
            ("/study-guides/bairitsu-yomikata/", "倍率の読み方"),
        ],
        "faq": [
            ("傾斜配点はどの大学にもありますか？",
             "全ての大学にあるわけではありません。共通テストの素点をそのまま使う大学もあれば、圧縮や科目別の比重変更を行う大学もあります。志望校ごとに募集要項で確認してください。"),
            ("換算後の自分の得点はどう計算しますか？",
             "募集要項の配点表に沿って、科目ごとに「素点÷その科目の満点×大学の配点」を計算し、合計します。科目内の比率指定（リーディングとリスニング等）がある場合は、その比率を先に適用します。"),
            ("判定サービスの結果は傾斜配点を反映していますか？",
             "各社の判定は、大学ごとの換算方式を前提に計算されるのが一般的です。ただし最終判断は、募集要項の配点で自分で置き直した換算後の得点と、合格最低点の見方を合わせて行ってください。"),
            ("傾斜配点に合わせて出願校を変えるべきですか？",
             "換算後に大きく順位が変わる場合は、出願校の見直し材料になります。ただし最低点は年度で動くため、換算後の差が小さい場合は、二次試験や一般選抜での得意形式との相性も含めて判断してください。"),
        ],
    },
    {
        "slug": "kuriage-gokaku",
        "title": "繰り上げ合格・補欠合格の仕組み｜連絡の来方と待つ間の判断｜黒田塾",
        "desc": "補欠合格と繰り上げ合格（追加合格）の仕組み、連絡が来る方法と時期、手続き期限の短さ、他の大学の手続きと重なったときの判断軸を整理。数値は大学・年度で違うため、確認先と進め方に絞って解説。45分の無料相談で手続きの優先順位を相談できる。",
        "keywords": "繰り上げ合格, 補欠合格 連絡, 追加合格 いつまで, 補欠合格 手続き",
        "crumb": "繰り上げ合格・補欠合格の進め方",
        "h1": "繰り上げ合格・補欠合格：連絡はいつ、どう来て、待つ間は何を決めておくか",
        "cta_topic": "繰り上げ合格と手続きの判断",
        "intro": "補欠合格は、合格とも不合格とも言い切れない宙ぶらりんな状態で、多くの受験生と保護者が「いつまで待てばいいのか」「他の大学の手続きを進めてよいのか」で迷います。繰り上げの人数や時期は大学・年度で大きく違い、一律の正解はありません。だからこそ、仕組みと連絡の来方、手続き期限の付き合い方を先に押さえ、待つ間の判断を感情ではなく期限で決めることが大切です。このページでは、その整理をします。",
        "summary": [
            "補欠・繰り上げは、入学手続き者の数に応じて大学が追加で出す合格で、時期と人数は大学・年度で大きく違う",
            "連絡は電話・郵便・Web発表など大学ごとに違い、手続き期限が数日と短いことが多い",
            "待つ間は、他の大学の入学金・手続き期限と延納の可否を先に一覧化して判断する",
        ],
        "definition": "補欠合格とは、合格発表の時点で入学辞退者の数を見込んで設けられる候補の扱いで、辞退者が出た分だけ順次「繰り上げ合格（追加合格）」として正式な合格に切り替わります。補欠の順位や人数を公表するかどうかは大学によって異なります。",
        "table": [
            ("時期", "入学手続き締切の直後から動き、大学によっては3月末まで続く", "大学の合格発表・手続き日程"),
            ("連絡方法", "電話・速達郵便・Web発表など大学ごとに違う", "受験票・出願書類の案内"),
            ("手続き期限", "連絡から数日と短いことが多い", "追加合格者向けの手続き要項"),
        ],
        "toc": ["補欠合格と繰り上げ合格の仕組み", "連絡はいつ・どう来るか",
                "手続き期限が短いことへの備え", "待つ間の判断：他大学の手続きとどう両立させるか"],
        "sections": [
            ("補欠合格と繰り上げ合格の仕組み",
             "<p>大学は、合格者が全員入学手続きをするとは限らない前提で合格者を出します。辞退者が見込みより多かった場合に、補欠の候補から順に追加の合格を出すのが繰り上げ合格です。補欠の順位を番号で示す大学、順位を示さず「補欠」とだけ通知する大学、補欠制度自体を公表しない大学があります。</p><p>繰り上がる人数は、年度の辞退者数に左右されるため、昨年度の実績がそのまま今年の見通しにはなりません。「昨年は多く繰り上がった」という情報だけで進路を決めないことが、待つ間の大前提です。</p>"),
            ("連絡はいつ・どう来るか",
             "<p>動きが出やすいのは、各大学の入学手続き締切日の直後です。第1回・第2回と手続き締切が複数回ある大学では、その都度追加合格が出ることがあります。国公立の後期日程の結果が出る3月下旬まで、断続的に続く大学もあります。</p><p>連絡方法は大学ごとに違い、電話連絡の大学では出願時に登録した電話番号にかかってきます。知らない番号からの着信を取れる状態にしておくこと、家族にも「大学から電話が来るかもしれない」と共有しておくことが、実務上の備えになります。Web発表や郵便のみの大学もあるため、自分の大学の方式は合格発表時の案内で必ず確認してください。</p>"),
            ("手続き期限が短いことへの備え",
             "<p>追加合格の手続き期限は、通常の合格より短く設定されることが多く、連絡から数日で入学金の納入や書類提出を求められる場合があります。備えとして、追加合格が出た場合の手続き書類（住民票・卒業証明書など、大学が指定するもの）を事前に確認し、そろえられるものは先に用意しておきます。</p><p>また、入学金の納入方法（振込期限・金額）も大学の案内で先に確認しておくと、連絡が来た当日に慌てません。期限を過ぎると権利を失う扱いが一般的なので、「連絡が来たら即日動く」前提で準備しておくことが大切です。</p>"),
            ("待つ間の判断：他大学の手続きとどう両立させるか",
             "<p>一番の悩みは、繰り上げを待つ間に、すでに合格している大学の手続き期限が来てしまうことです。判断の軸は感情ではなく期限の一覧化です。合格済みの大学の入学金納入期限・延納制度の有無、第一志望の追加合格が出やすい時期を並べ、「どの期限までは待てるか」を先に決めておきます。</p><p>入学金は、後から第一志望に繰り上がっても戻らない扱いの大学が多いため、納入は「保険料」として割り切るかどうかを家庭で先に話し合っておくことが、後悔を防ぎます。具体的な期限の整理は、合格発表後の手続きガイドと合わせて確認してください。</p>"),
        ],
        "related": [
            ("/study-guides/gokaku-happyo-tetsuzuki/", "合格発表後の手続きと期限の整理"),
            ("/study-guides/heigan-zenochi/", "併願の全落ちを防ぐ組み方"),
            ("/study-guides/kouki-ukerubeki/", "後期日程を受けるか"),
            ("/study-guides/ronin-handan/", "浪人の判断"),
            ("/terms/kuriage-gokaku/", "繰り上げ合格とは（用語）"),
            ("/university-exam/", "大学受験の進め方"),
        ],
        "faq": [
            ("補欠合格から繰り上がる確率はどのくらいですか？",
             "大学・学部・年度で大きく違い、公表していない大学も多いため、一律の目安は出せません。昨年度の繰り上げ実績は参考情報にとどめ、進路の判断は手続き期限を軸に行ってください。"),
            ("繰り上げの連絡は3月を過ぎても来ますか？",
             "大学によっては、入学手続きの最終締切や後期日程の結果を受けて、3月下旬まで追加合格を出すことがあります。自分の大学の日程は、合格発表時の案内と大学の公式発表で確認してください。"),
            ("繰り上げを待つ間、合格済みの大学の入学金は払うべきですか？",
             "その大学の納入期限が、第一志望の追加合格の見通しより先に来る場合は、進学先を確保するために納入する判断が一般的です。入学金は後から繰り上がっても返還されない扱いの大学が多いため、延納制度の有無も含めて期限で判断してください。"),
            ("繰り上げ合格を辞退する場合はどうしますか？",
             "大学の案内に従い、速やかに辞退の連絡を入れることがマナーです。次の候補者へ枠が回るため、進学先が確定した時点で早めに連絡してください。連絡方法は追加合格の通知書類に記載されています。"),
        ],
    },
    {
        "slug": "kyotsu-dojitsu-taiken",
        "title": "共通テスト同日体験受験（高2）｜受け方と結果の活かし方｜黒田塾",
        "desc": "高2が共通テスト本番と同じ日に同じ問題を解く同日体験受験の意味、未習範囲がある前提での受け方、判定の割り引き方、その後3月までの動き方を整理。45分の無料相談で高2の受験スタートを相談できる。",
        "keywords": "共通テスト 同日体験受験, 高2 共通テスト 体験, 同日体験 結果 見方, 高2 受験 スタート",
        "crumb": "共通テスト同日体験受験の活かし方",
        "h1": "高2の共通テスト同日体験受験：本番の問題を今解く意味と、結果の使い方",
        "cta_topic": "高2の受験スタート",
        "intro": "共通テストの本番当日、一部の予備校では高2・高1が本番と同じ問題を同じ日に解く「同日体験受験」が実施されます。まだ習っていない範囲が残る状態で本番の問題を解くことに、意味があるのかと迷う人もいます。結論から言えば、点数を競うためではなく、「本番の形式と自分の現在地の差」を1年前に知るための機会として使うと価値があります。このページでは、受け方と結果の見方、その後の動き方を整理します。",
        "summary": [
            "同日体験受験は、本番と同じ問題・制限時間で「形式と現在地」を知るための機会",
            "未習範囲の失点は割り引いて見て、既習範囲の得点率と時間配分を点検する",
            "結果は高2の3月までの学習配分を決める材料にし、判定の数字だけで一喜一憂しない",
        ],
        "definition": "同日体験受験とは、共通テストの実施日に、受験生ではない学年（主に高2・高1）が本番と同一の問題を同一の制限時間で解く、予備校などが実施する模試形式の体験受験です。採点と判定が返却される実施形態が一般的です。",
        "table": [
            ("目的", "点数ではなく本番形式と現在地の差を知ること", "返却される科目別得点"),
            ("割り引く部分", "未習範囲の失点と、母集団による判定の数字", "学校の履修進度"),
            ("活かす部分", "既習範囲の得点率と時間配分の崩れ方", "3月までの学習配分"),
        ],
        "toc": ["同日体験受験とは：本番と同じ問題を1年前に解く機会", "受ける前の準備：範囲を割り切る",
                "結果の見方：判定を割り引く3つの視点", "その後3月までの動き方"],
        "sections": [
            ("同日体験受験とは：本番と同じ問題を1年前に解く機会",
             "<p>同日体験受験で解くのは、その年の共通テスト本番の問題そのものです。問題の形式・量・制限時間は本番と同一で、マーク式の本番感覚を1年前に体験できます。高3になってから受ける模試との違いは、「習っていない範囲が残っている前提」で受ける点です。</p><p>この前提があるため、返ってくる得点や判定は、高3の本番予測としては割り引いて見る必要があります。価値は点数ではなく、本番の問題量と時間配分を体で知ることと、既習範囲で落としている問題の型を知ることにあります。</p>"),
            ("受ける前の準備：範囲を割り切る",
             "<p>直前に詰め込む必要はありません。既習範囲の基本事項（英語の単語・文法、数学の公式と典型解法、国語の古文単語など）を確認する程度で十分です。未習範囲の問題は「本番までに習う範囲」として割り切り、当日は解ける問題から処理する順番だけ決めて臨みます。</p><p>当日の運びは本番に寄せます。制限時間いっぱいの使い方、見直しの時間の残し方、解く順番を試すことが、当日の収穫になります。体調や移動も含めて、本番のリハーサルとして使うと、1年後の直前期の設計が具体化します。</p>"),
            ("結果の見方：判定を割り引く3つの視点",
             "<p>1つ目は未習範囲の割り引きです。まだ習っていない単元の失点は、現在地の評価から外して見ます。2つ目は既習範囲の得点率です。習ったはずの範囲で落としている問題は、知識の穴か、形式への不慣れか、時間不足かを切り分けます。ここが3月までの復習対象です。3つ目は時間配分です。最後までたどり着けなかった科目は、知識よりも処理速度と順番の問題であることが多く、対策の立て方が変わります。</p><p>判定や偏差値の数字は、受ける母集団と未習範囲の影響が大きいため、高2時点では進路を決める材料にしません。数字よりも「科目×単元×原因」の切り分けが結果の正しい使い方です。</p>"),
            ("その後3月までの動き方",
             "<p>体験受験の後は、切り分けた穴を3月までに埋める計画に落とします。既習範囲の穴は復習で、その時点で学校の進度に合わせて進む単元は授業と並行して定着させます。高2の春休みは、高3の年間計画の土台を作る時期です。志望校の形式（共通テストと二次の配点比率）を確認し、科目ごとの時間配分を決めるところまで進めると、高3のスタートで迷いません。</p><p>黒田塾の無料面談では、同日体験受験や模試の結果を持ち込んでの相談も受けています。結果の切り分けと3月までの配分を、代表が直接一緒に整理します。</p>"),
        ],
        "related": [
            ("/study-guides/kou2-haru-benkyo/", "高2の春休みの勉強"),
            ("/study-guides/kyotsu-1month-left/", "共通テストまであと1ヶ月の動き方"),
            ("/study-guides/kyotsu-self-scoring/", "共通テストの自己採点のやり方"),
            ("/study-guides/moshi-kekka-mikata/", "模試の結果の見方"),
            ("/specialty/kou1-kou2/", "高1・高2の対策"),
            ("/study-guides/kyotsu-kakomon/", "共通テストの過去問の使い方"),
        ],
        "faq": [
            ("同日体験受験は受けた方がよいですか？",
             "本番の形式と時間配分を1年前に体験できる機会として、受ける価値はあります。ただし結果の判定を進路判断に使うものではありません。既習範囲の穴の切り分けに使う前提で受けてください。"),
            ("習っていない範囲が多くて点数が低かったです。大丈夫ですか？",
             "高2の1月時点で未習範囲が残るのは普通のことです。評価するのは既習範囲の得点率と時間配分で、未習範囲の失点は割り引いて見てください。点数の低さ自体は、高3の伸びを否定するものではありません。"),
            ("同日体験受験と通常の模試は何が違いますか？",
             "解く問題が、その年の共通テスト本番の問題そのものである点が違います。通常の模試は実施時期の履修範囲に合わせて作られますが、同日体験受験は本番の問題を使うため、形式と量の体感が本番に最も近くなります。"),
            ("結果を受けた後、最初にやることは何ですか？",
             "科目ごとに「既習範囲で落とした問題」を抜き出し、知識の穴・形式への不慣れ・時間不足のどれが原因かを切り分けることです。その切り分けをもとに、3月までの復習と先取りの配分を決めます。"),
        ],
    },
]


CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

# (file, sec_id, heading, body_paras_and_list_html, cta_lead)
SECTIONS = [
    # --- A: 新規ページへの文脈リンク ---
    {"file": "study-guides/kyotsu-self-scoring/index.html", "sec_id": "r478-scoring-keisha",
     "section": """
<section id="r478-scoring-keisha"><h2>自己採点の合計は、志望校の配点に換算してから比べましたか</h2>
<p>傾斜配点を採用する大学では、素点の合計がそのまま合否の物差しになりません。科目ごとの比重で換算し直してから、合格最低点と比べてください。</p>
<ul>
<li><a href="/study-guides/kyotsu-keisha-haiten/">共通テストの傾斜配点と換算の仕組み</a>｜募集要項での確認手順と出願判断への活かし方</li>
</ul>
""" + CTA.format(lead="換算後の得点で出願を組み直したい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-border-todokanai/index.html", "sec_id": "r478-border-keisha",
     "section": """
<section id="r478-border-keisha"><h2>ボーダーの判定は、傾斜配点の換算後で確かめましたか</h2>
<p>判定が届かない理由が、素点ではなく換算方式にある場合があります。志望校の配点に置き直すと、見え方が変わることがあります。</p>
<ul>
<li><a href="/study-guides/kyotsu-keisha-haiten/">共通テストの傾斜配点と換算の仕組み</a>｜換算で順位が入れ替わるパターン</li>
</ul>
""" + CTA.format(lead="ボーダー前後の出願判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/gokaku-happyo-tetsuzuki/index.html", "sec_id": "r478-tetsuzuki-kuriage",
     "section": """
<section id="r478-tetsuzuki-kuriage"><h2>補欠・繰り上げの連絡への備えは、仕組みから確認しましたか</h2>
<p>追加合格は、連絡方法も手続き期限も大学ごとに違います。待つ間の判断軸を、期限の一覧化で先に決めておくことが後悔を防ぎます。</p>
<ul>
<li><a href="/study-guides/kuriage-gokaku/">繰り上げ合格・補欠合格の仕組み</a>｜連絡の来方と待つ間の判断</li>
</ul>
""" + CTA.format(lead="手続きの優先順位で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "university-exam/index.html", "sec_id": "r478-university-kuriage",
     "section": """
<section id="r478-university-kuriage"><h2>補欠合格だったときの動き方は決めていますか</h2>
<p>繰り上げ合格は、入学手続きの締切ごとに断続的に出ます。連絡の来方と、他大学の手続きとの両立の決め方を先に押さえておくと、発表後に慌てません。</p>
<ul>
<li><a href="/study-guides/kuriage-gokaku/">繰り上げ合格・補欠合格の仕組み</a>｜連絡の来方と待つ間の判断</li>
</ul>
""" + CTA.format(lead="受験全体の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kou2-haru-benkyo/index.html", "sec_id": "r478-kou2-dojitsu",
     "section": """
<section id="r478-kou2-dojitsu"><h2>春休みの前に、同日体験受験の結果を切り分けましたか</h2>
<p>1月に本番の問題を解いた経験は、既習範囲の穴を知る材料になります。穴の切り分けが、春休みの配分を決めます。</p>
<ul>
<li><a href="/study-guides/kyotsu-dojitsu-taiken/">共通テスト同日体験受験の活かし方</a>｜判定の割り引き方と3月までの動き方</li>
</ul>
""" + CTA.format(lead="高2の受験スタートで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/kou1-kou2/index.html", "sec_id": "r478-kou12-dojitsu",
     "section": """
<section id="r478-kou12-dojitsu"><h2>高2の1月は、本番の問題に触れる機会があります</h2>
<p>共通テスト本番と同じ日に同じ問題を解く同日体験受験は、本番の形式と現在地の差を1年前に知るための機会です。結果の見方を押さえて受けると、高3の計画が具体化します。</p>
<ul>
<li><a href="/study-guides/kyotsu-dojitsu-taiken/">共通テスト同日体験受験の活かし方</a>｜受け方と結果の使い方</li>
</ul>
""" + CTA.format(lead="高1・高2の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    # --- B: 被リンク最弱5ページへの補完 ---
    {"file": "specialty/anaba-shihyo/index.html", "sec_id": "r478-anaba-bairitsu",
     "section": """
<section id="r478-anaba-bairitsu"><h2>穴場の判断には、倍率の読み方もセットで確認しましたか</h2>
<p>穴場度は倍率だけで決まりません。志願者数の動きと実質倍率の違いを押さえると、指標の見え方が変わります。</p>
<ul>
<li><a href="/study-guides/bairitsu-yomikata/">倍率の読み方</a>｜志願倍率と実質倍率の違い</li>
</ul>
""" + CTA.format(lead="出願先の選び方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/boshu-yoko-yomikata/index.html", "sec_id": "r478-yoko-bairitsu",
     "section": """
<section id="r478-yoko-bairitsu"><h2>募集要項とあわせて、倍率の数字の読み方も確認しましたか</h2>
<p>要項の定員と過去の志願者数を並べると、倍率の動きが見えてきます。数字の見方を先に押さえてください。</p>
<ul>
<li><a href="/study-guides/bairitsu-yomikata/">倍率の読み方</a>｜志願倍率と実質倍率の違い</li>
</ul>
""" + CTA.format(lead="出願の確認で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/suisen-hyotei-heikin/index.html", "sec_id": "r478-hyotei-moraenai",
     "section": """
<section id="r478-hyotei-moraenai"><h2>評定が足りず推薦がもらえない場合の進路も考えましたか</h2>
<p>評定平均の条件に届かない場合でも、方式を変えれば推薦の道が残ることがあります。一般選抜との両立も含めて確認してください。</p>
<ul>
<li><a href="/study-guides/suisen-moraenai/">学校推薦がもらえないとき</a>｜方式の切り替えと一般への備え</li>
</ul>
""" + CTA.format(lead="推薦の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/hyotei-heikin/index.html", "sec_id": "r478-hyotei-moraenai2",
     "section": """
<section id="r478-hyotei-moraenai2"><h2>評定が届かない場合に、推薦を諦める以外の選択肢は見ましたか</h2>
<p>評定の条件は方式ごとに違います。公募制や総合型への切り替えで道が開ける場合があります。</p>
<ul>
<li><a href="/study-guides/suisen-moraenai/">学校推薦がもらえないとき</a>｜方式の切り替えと一般への備え</li>
</ul>
""" + CTA.format(lead="評定と進路の判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kouki-ukerubeki/index.html", "sec_id": "r478-kouki-zenochi",
     "section": """
<section id="r478-kouki-zenochi"><h2>後期を受ける前に、全落ちを防ぐ併願の組み直しも確認しましたか</h2>
<p>後期日程は最後の受け皿ですが、その前に併願全体の安全圏の置き方を点検すると、リスクの見積もりが変わります。</p>
<ul>
<li><a href="/study-guides/heigan-zenochi/">併願の全落ちを防ぐ組み方</a>｜安全圏の置き方と日程の設計</li>
</ul>
""" + CTA.format(lead="出願の組み直しで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/ronin/index.html", "sec_id": "r478-ronin-judgement",
     "section": """
<section id="r478-ronin-judgement"><h2>浪人を考える前に、全落ちを防ぐ組み方と、判断の軸を確認しましたか</h2>
<p>浪人の判断は、結果が出てから慌てて決めるものではありません。併願の安全設計と、浪人を選ぶ場合の判断軸を先に押さえてください。</p>
<ul>
<li><a href="/study-guides/heigan-zenochi/">併願の全落ちを防ぐ組み方</a>｜安全圏の置き方と日程の設計</li>
<li><a href="/study-guides/ronin-handan/">浪人の判断</a>｜決める時期と判断材料</li>
</ul>
""" + CTA.format(lead="進路の判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-riyo-vs-ippan/index.html", "sec_id": "r478-vs-ochita",
     "section": """
<section id="r478-vs-ochita"><h2>共通テスト利用で落ちた場合の切り替えも想定しましたか</h2>
<p>方式の比較は、落ちた後の動きまで含めて初めて実務的になります。一般選抜への切り替え手順を先に確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-riyo-ochita/">共通テスト利用で落ちたとき</a>｜一般への切り替えと残り日程</li>
</ul>
""" + CTA.format(lead="出願方式の判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/kyotsu-test/index.html", "sec_id": "r478-kyotsu-ochita",
     "section": """
<section id="r478-kyotsu-ochita"><h2>共通テスト利用の結果が悪かった場合の受け皿はありますか</h2>
<p>共通テスト利用で届かなかった場合も、一般選抜と後期日程の受け皿が残ります。切り替えの手順を先に押さえてください。</p>
<ul>
<li><a href="/study-guides/kyotsu-riyo-ochita/">共通テスト利用で落ちたとき</a>｜一般への切り替えと残り日程</li>
</ul>
""" + CTA.format(lead="共通テスト後の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/gap-year-study-plan/index.html", "sec_id": "r478-gap-handan",
     "section": """
<section id="r478-gap-handan"><h2>計画の前に、浪人そのものの判断は済んでいますか</h2>
<p>学習計画は、浪人を選ぶ判断が固まってから立てるものです。決める時期と判断材料を先に確認してください。</p>
<ul>
<li><a href="/study-guides/ronin-handan/">浪人の判断</a>｜決める時期と判断材料</li>
</ul>
""" + CTA.format(lead="浪人の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
    """study-guides ハブの指定セクションの </ul> 直前に <li> を追加する。"""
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
        ("/study-guides/kyotsu-keisha-haiten/", "共通テストの傾斜配点と換算の仕組み"),
        ("/study-guides/kuriage-gokaku/", "繰り上げ合格・補欠合格の仕組み"),
    ])
    total += hub_add('<section id="r372b-hub">', [
        ("/study-guides/kyotsu-dojitsu-taiken/", "共通テスト同日体験受験の活かし方"),
    ])
    print("total changes:", total)
