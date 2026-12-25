#!/usr/bin/env python3
"""r489: 本人の追加指示（2026-12-26 05:42「SEOをさらに強化」）による追加ウェーブ。
共通テスト直前・直後クラスタの未カバーテーマ3ページを新設し、強い関連ページから文脈リンクを各2件配線する。
既存カバー済みテーマ（直前対策・当日の過ごし方・自己採点後の出願判断・ボーダー/足切り・失敗時の切り替え・二次切替）は重複作成しない。
数値は検証できる制度事実のみ（大学入試センターの受験案内・成績通知の仕組み）。ボーダー・平均点等の未検証数値は書かない。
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
        "slug": "kyotsu-tokei",
        "title": "共通テストの時計ルール｜試験室に時計はない前提の時間管理｜黒田塾",
        "desc": "共通テストの試験室には、頼れる時計がない前提で当日を設計する。大学入試センターの受験案内に基づく腕時計のルール（使えない時計の種類）、科目ごとの目標時刻の決め方、時計を忘れた場合の対処を整理。45分の無料相談で直前期の進め方を相談できる。",
        "keywords": "共通テスト 時計, 共通テスト 腕時計 ルール, 共通テスト 教室 時計 ない, 共通テスト 時間管理 当日",
        "crumb": "共通テストの時計ルールと時間管理",
        "h1": "共通テストの時計ルール：試験室に時計はない前提で、当日の時間を見る方法",
        "cta_topic": "共通テスト直前期の進め方",
        "intro": "共通テストの直前対策というと問題演習に目が向きますが、当日の出来を左右する実務の一つが「時間の見方」です。試験室に正確な時計がある前提で時間配分を組んでいると、当日に計画の土台が崩れます。大学入試センターの受験案内では、試験室の時計は正確でない場合があるため自分の時計を持参するよう案内されており、使える時計にも条件があります。このページでは、時計のルールと、科目ごとの目標時刻の決め方、トラブル時の対処を整理します。",
        "summary": [
            "試験室の時計は正確でない場合があるため、自分の腕時計を持参するのが前提",
            "辞書・電卓・通信機能のある時計、秒針音のする時計、大型の時計、スマートウォッチは使えない",
            "時間配分は「開始からの経過時間」で区切り、科目ごとに到達時刻の目安を先に決めておく",
        ],
        "definition": "共通テストの時計ルールとは、大学入試センターの受験案内で示される、試験中に使用できる時計の条件です。試験室の時計は正確でない場合があるため受験者各自の時計が前提になり、辞書・電卓・通信等の機能があるもの、秒針音のするもの、大型のものは使用できないとされています。",
        "table": [
            ("前提", "試験室の時計は正確でない場合があり、自分の時計を持参する", "大学入試センターの受験案内"),
            ("使えない時計", "辞書・電卓・通信機能つき、秒針音のするもの、大型のもの、スマートウォッチ等の端末類", "大学入試センターの受験案内"),
            ("時間の基準", "開始・終了の時刻は試験室に掲示され、監督者の指示で進行する", "当日の試験室の掲示と指示"),
        ],
        "toc": ["試験室に時計はない前提で計画する", "持ち込める時計のルール（受験案内の条件）",
                "科目ごとの目標時刻を決めておく", "時計を忘れた・止まったときの対処"],
        "sections": [
            ("試験室に時計はない前提で計画する",
             "<p>共通テストの試験室には時計が備え付けられている場合もありますが、大学入試センターの受験案内では、その時計が正確でない場合があるため、各自の時計を持ってくるよう案内されています。つまり、時間配分の基準は「教室の時計」ではなく「自分の腕時計」に置くのが公式の前提です。</p><p>試験の開始と終了の時刻は試験室に掲示され、進行は監督者の指示に従います。自分の時計は、掲示された開始時刻に合わせて「経過時間」で読むのが基本です。何時何分という絶対時刻ではなく、「開始から30分で大問2に入る」という形で区切ると、時計の進み方の差に左右されません。</p>"),
            ("持ち込める時計のルール（受験案内の条件）",
             "<p>使える時計には条件があります。大学入試センターの受験案内では、辞書・電卓・通信などの機能がある時計、秒針音のする時計、大型の時計は使用できないとされています。スマートウォッチをはじめとするウェアラブル端末も、通信機能のある機器として持ち込み・使用はできません。アラームなど音の出る機能は、試験の妨げになるため使わないことが前提です。</p><p>無難なのは、機能の少ないアナログの腕時計です。文字盤が見やすく、秒針の音が静かなものを、直前期の演習から本番と同じものを使い続けてください。条件の細部は年度で変わることがあるため、最終確認は当年度の受験案内そのもので行ってください。スマートフォンを時計代わりに使うことはできず、試験中は電源を切ってかばんに入れる決まりです。</p>"),
            ("科目ごとの目標時刻を決めておく",
             "<ol><li>科目ごとに、大問（または問題の区切り）ごとの到達目安を「開始からの経過分」で決める</li><li>見直しに使う時間を最後に確保し、その分を引いて前半の配分を組む</li><li>途中で1回だけ、経過時間と進み具合のずれを確認するタイミングを決めておく</li><li>ずれが大きい場合に「どの大問を後回しにするか」の順番も先に決める</li></ol><p>ポイントは、当日に計算しないことです。目標時刻は直前期の過去問・予想問題演習で試し、崩れた科目は配分を直して本番に持ち込みます。科目別の時間配分そのものは、数学・英語などの科目別ガイドで扱っています。</p>"),
            ("時計を忘れた・止まったときの対処",
             "<p>時計を忘れた場合は、試験開始前に監督者へ申し出てください。試験室の掲示（開始・終了時刻）と問題の区切りを基準に、解く順番と区切りだけは守ることが次善の進め方です。途中で時計が止まった場合も、慌てて周囲に合わせようとせず、監督者の指示と掲示で残り時間を確認します。</p><p>どちらの場合も、失うのは「細かい配分管理」であって、解く順番や見直しの確保といった骨格は維持できます。忘れ物全般の備えは、前日・当日の過ごし方のページと当日のトラブル対処のページで合わせて確認してください。</p>"),
        ],
        "related": [
            ("/study-guides/kyotsu-zenjitsu-tojitsu/", "共通テスト前日・当日の過ごし方"),
            ("/study-guides/kyotsu-mark-sheet/", "共通テストのマークミスを防ぐ"),
            ("/study-guides/kyotsu-math-time/", "共通テスト数学の時間配分"),
            ("/study-guides/kyotsu-english-time/", "共通テスト英語の時間配分"),
            ("/study-guides/kyotsu-kyukei-jikan/", "共通テストの休憩時間の使い方"),
            ("/study-guides/kyotsu-tojitsu-trouble/", "共通テスト当日のトラブル対処法"),
        ],
        "faq": [
            ("共通テストの試験室に時計はありますか？",
             "備え付けられている場合もありますが、大学入試センターの受験案内では正確でない場合があるとされ、各自の時計を持参することが前提になっています。教室の時計に頼る計画は立てないでください。"),
            ("スマートウォッチは時計として使えますか？",
             "使えません。スマートウォッチ等のウェアラブル端末は通信機能のある機器に当たり、試験中の使用は認められていません。スマートフォンも同様で、電源を切ってかばんに入れます。"),
            ("秒針の音がする時計は使えますか？",
             "使えません。受験案内では、秒針音のする時計や大型の時計、辞書・電卓・通信機能のある時計は使用できないとされています。静かなアナログ時計を用意してください。"),
            ("時計を忘れたらどうすればよいですか？",
             "試験開始前に監督者へ申し出てください。そのうえで、試験室に掲示される開始・終了時刻と、問題の区切りを基準に進めます。解く順番と見直しの確保という骨格は、時計がなくても維持できます。"),
        ],
    },
    {
        "slug": "kyotsu-jiko-saiten-yarikata",
        "title": "共通テスト自己採点のやり方｜解答速報の使い方と採点ミスを防ぐ手順｜黒田塾",
        "desc": "共通テストの自己採点は、問題冊子に残した解答の控えと正解の照合が前提になる。大学入試センターが公表する正解・配点を正本とする理由、科目ごとの採点手順、自己採点がずれる典型的な原因と防ぎ方を整理。45分の無料相談で出願判断を相談できる。",
        "keywords": "共通テスト 自己採点 やり方, 共通テスト 解答速報, 自己採点 ずれる 原因, 自己採点 ミス 防ぐ",
        "crumb": "共通テスト自己採点のやり方",
        "h1": "共通テストの自己採点のやり方：解答速報との照合手順と、採点ミスを防ぐ進め方",
        "cta_topic": "自己採点と出願判断",
        "intro": "共通テストが終わると、合否判断の出発点になるのが自己採点です。ところが、自己採点は「速報を見て丸を数える」だけの作業ではなく、問題冊子に残した自分の解答の控えと、公表された正解・配点を、科目ごとに正確に照合する作業です。ここでずれた点数は、その後の出願判断全体を狂わせます。このページでは、自己採点そのものの手順と、ずれる原因の防ぎ方に絞って整理します。採点が終わった後の出願の決め方は、自己採点後の出願判断のページで扱います。",
        "summary": [
            "自己採点の前提は、試験中に問題冊子へ自分の解答を控えておくこと",
            "正解・配点の正本は大学入試センターの公表で、予備校等の解答速報は照合の補助に使う",
            "採点は科目ごとに分け、合計は科目別に出してから足す。ずれる前提で出願には幅を持たせる",
        ],
        "definition": "自己採点とは、共通テストの受験者が、問題冊子に控えた自分の解答と、大学入試センターが公表する正解・配点を照合して、科目ごとの得点を自分で算出する作業です。正式な成績が本人へ届く前に出願判断を行うため、共通テスト後の手続きは自己採点を前提に進みます。",
        "table": [
            ("正本", "大学入試センターが公表する問題・正解・配点", "大学入試センターの公表資料"),
            ("材料", "問題冊子に控えた自分の解答（科目ごと）", "当日の問題冊子"),
            ("進め方", "科目ごとに照合し、科目別の得点を出してから合計する", "このページの手順"),
        ],
        "toc": ["自己採点の前提：問題冊子に解答を残す", "解答速報の確認先と使い方",
                "科目ごとの採点手順", "自己採点がずれる典型的な原因"],
        "sections": [
            ("自己採点の前提：問題冊子に解答を残す",
             "<p>自己採点の精度は、試験当日の行動でほぼ決まります。マークした解答は、問題冊子の該当箇所に自分の選択を控えておくことが前提です。控えがない科目は、記憶に頼る採点になり、点数の信頼度が大きく下がります。</p><p>控え方は、解いた順に問題冊子の選択肢へ印を付けるのが基本です。時間に余裕がない科目では、最低限「選んだ番号」を設問の横に書き残します。2日目がある人は、1日目の科目の控えをその日のうちに軽く確認するところまでにとどめ、採点そのものは2日目が終わってからまとめて行う方が、当日の集中を保てます。</p>"),
            ("解答速報の確認先と使い方",
             "<p>正解と配点の正本は、大学入試センターが試験後に公表する資料です。予備校や新聞社なども解答速報を出しますが、速報段階では正解の扱いが確定していない問題が混ざることがあります。自己採点は、まず速報で大まかな姿を把握し、最終的にはセンター公表の正解・配点で照合し直す、二段構えが安全です。</p><p>とくに配点は、科目内の大問ごと・設問ごとに決まっており、速報の見出しにある合計点だけでは採点できません。科目ごとに、正解と配点の両方がそろった資料で照合してください。</p>"),
            ("科目ごとの採点手順",
             "<ol><li>科目を1つに絞り、問題冊子の控えと正解を設問番号順に照合する</li><li>正解した設問の配点を科目分だけ合計し、科目別の得点として記録する</li><li>照合が曖昧な設問は印を付け、その科目の得点に幅（下限〜上限）を持たせて記録する</li><li>全科目が終わってから合計点を出す。傾斜配点のある大学向けには、別途換算し直す</li></ol><p>合計点を先に作らないことが大切です。出願判断では科目別の得点（と換算後の得点）を使う場面が多く、合計だけでは判断材料が足りません。科目別の一覧がそろったら、出願判断のページの手順に進んでください。</p>"),
            ("自己採点がずれる典型的な原因",
             "<p>ずれの原因は大きく3つあります。1つ目は、問題冊子への控えの転記ミスや控え漏れです。2つ目は、本番でマークの位置がずれていた場合で、これは自己採点では検出できないことがあります。3つ目は、配点の読み違いで、科目内の配点差や、複数科目を使う場合の採用条件の見落としが典型です。</p><p>ずれをゼロにはできないため、出願は「自己採点ぴったり」を前提に組まないことが原則です。ボーダー前後では幅を持たせた判断をし、判定サービスの結果とも突き合わせてから決めてください。結果が思わしくなかった場合の切り替えは、共通テストで失敗したときのページで扱います。</p>"),
        ],
        "related": [
            ("/study-guides/kyotsu-self-scoring/", "共通テスト自己採点後の出願判断"),
            ("/study-guides/kyotsu-seiseki-tsuchi/", "共通テストの点数はいつ分かるか"),
            ("/study-guides/kyotsu-keisha-haiten/", "共通テストの傾斜配点と換算の仕組み"),
            ("/study-guides/kyotsu-research-shussan/", "共通テストリサーチの読み方"),
            ("/study-guides/kyotsu-day2-kirikae/", "共通テスト2日目への切り替え方"),
            ("/study-guides/kyotsu-shippai/", "共通テストで失敗したとき"),
        ],
        "faq": [
            ("自己採点はいつやるのがよいですか？",
             "2日目まである人は、1日目の夜に深追いせず、控えの確認程度にとどめるのが無難です。全科目が終わってから、科目ごとにまとめて採点すると、照合ミスが減ります。"),
            ("解答速報はどこで確認できますか？",
             "正解・配点の正本は大学入試センターの公表資料です。予備校等の解答速報は速さの面で便利ですが、最終的な採点はセンター公表の正解・配点で照合し直してください。"),
            ("自己採点と実際の点数がずれることはありますか？",
             "あります。控えの転記ミスや配点の読み違いのほか、本番のマーク位置のずれは自己採点で検出できないことがあります。出願判断は、ずれの幅を前提に余裕を持って行ってください。"),
            ("問題冊子に解答を控え忘れた科目はどうしますか？",
             "記憶で無理に復元せず、その科目は得点に幅を持たせて扱います。幅を前提に出願先の安全度を評価し、判定サービスの結果も合わせて判断してください。"),
        ],
    },
    {
        "slug": "kyotsu-seiseki-tsuchi",
        "title": "共通テストの点数はいつ分かる？｜成績通知の仕組みと自己採点で出願する理由｜黒田塾",
        "desc": "共通テストの正式な点数は、本人へ自動では届かない。成績通知サービスは出願時の申込制で、通知が届くのは出願判断に間に合わない時期。大学へはセンターから成績が提供される仕組みと、だから自己採点の精度が要になる理由を整理。45分の無料相談で出願判断を相談できる。",
        "keywords": "共通テスト 成績 いつ分かる, 共通テスト 成績通知, 共通テスト 点数 本人 通知, 共通テスト 自己採点 なぜ",
        "crumb": "共通テストの成績通知の仕組み",
        "h1": "共通テストの点数はいつ分かるのか：成績通知の仕組みと、自己採点で出願が進む理由",
        "cta_topic": "出願判断と今後の進め方",
        "intro": "共通テストが終わると、「自分の正式な点数はいつ分かるのか」と気になる人が多くいます。結論から言うと、正式な成績は本人へ自動的には届かず、出願や合否の判断はすべて自己採点を前提に進みます。この仕組みを知らないと、「正式な点数を待ってから出願を決めよう」という、間に合わない判断をしてしまいます。このページでは、成績通知の仕組みと、自己採点で進める理由、注意点を整理します。",
        "summary": [
            "共通テストの正式な成績は、本人へ自動では通知されない",
            "成績通知は出願時に申し込んだ人だけが対象で、届くのは出願・合否の判断が終わった後の時期",
            "大学へは大学入試センターから成績が提供されるため、手続きは自己採点を前提に進行する",
        ],
        "definition": "共通テストの成績通知とは、大学入試センターが、受験者本人の申込に応じて後日に送る成績通知書による本人通知の仕組みです。申し込みは共通テストの出願時に行うもので、試験後に新たに申し込むことはできません。通知が届く時期は、出願や合否判断の材料になる時期ではありません。",
        "table": [
            ("本人への通知", "成績通知を申し込んだ人だけに、後日通知書が届く", "大学入試センターの成績通知の案内"),
            ("申込の時期", "共通テストの出願時（試験後の申込は不可）", "共通テストの出願要項"),
            ("大学への提供", "出願先の大学へはセンターから成績が提供される", "大学入試センターの成績提供の仕組み"),
        ],
        "toc": ["正式な点数は自動では届かない", "大学へはセンターから成績が提供される",
                "だから出願判断は自己採点で行う", "成績通知を申し込む意味と、申し込まなかった場合"],
        "sections": [
            ("正式な点数は自動では届かない",
             "<p>共通テストの成績は、模試のように全員へ自動で返却される仕組みではありません。本人が自分の正式な点数を知る手段は、大学入試センターの成績通知サービスで、出願時に申し込んだ人にだけ、後日、成績通知書が送られます。</p><p>通知が届くのは、出願先の決定や合否の判断がすべて終わった後の時期です。つまり成績通知は「これからの判断に使う資料」ではなく、「終わった後に確認する記録」です。この前提を押さえると、共通テスト後の動き方は自己採点を中心に組み立てるしかないことが分かります。</p>"),
            ("大学へはセンターから成績が提供される",
             "<p>一方、出願先の大学は、本人の自己採点申告で合否を決めるわけではありません。大学入試センターから各大学へ、受験者の成績が正式に提供され、大学はその成績で合否判定を行います。本人が大学へ点数を伝える手続きは不要です。</p><p>ここで大切なのは、本人の手元にある数字（自己採点）と、大学が判定に使う数字（センター提供の正式な成績）は別物だという点です。両者がずれていた場合、合否は正式な成績で決まります。だからこそ、自己採点の精度管理と、ずれを前提にした出願の幅が重要になります。</p>"),
            ("だから出願判断は自己採点で行う",
             "<p>出願先の決定、判定サービスの利用、国公立の前期・中期・後期の組み立ては、すべて自己採点の数字で行います。進め方は、まず科目別に正確に採点し、傾斜配点のある大学は換算し直し、ボーダーとの距離を判定サービスとも突き合わせる、という順番です。</p><p>自己採点の手順そのものは自己採点のやり方のページで、採点が終わった後の出願の決め方は自己採点後の出願判断のページで、それぞれ詳しく扱っています。この「正式な点数を待たない」という前提を家族で共有しておくと、共通テスト直後の数日を判断に使えます。</p>"),
            ("成績通知を申し込む意味と、申し込まなかった場合",
             "<p>成績通知は、出願時に申し込むかどうかを決めるものです。申し込んだ人には、後日に正式な成績が届き、自己採点との答え合わせができます。翌年以降に再受験する場合の記録としても使えます。</p><p>申し込まなかった場合でも、出願や合否に不利になることはありません。大学への成績提供は申込の有無とは別に行われるためです。ただし、その場合は本人が正式な点数を知る手段がなくなります。申込の有無は出願時に決まっているため、試験後に慌てて申し込むことはできません。来年度に受験する人は、出願時にこの選択肢があることを覚えておいてください。</p>"),
        ],
        "related": [
            ("/study-guides/kyotsu-jiko-saiten-yarikata/", "共通テスト自己採点のやり方"),
            ("/study-guides/kyotsu-self-scoring/", "共通テスト自己採点後の出願判断"),
            ("/study-guides/shutsugan-tetsuzuki/", "出願手続き・願書の実務ガイド"),
            ("/study-guides/kyotsu-keisha-haiten/", "共通テストの傾斜配点と換算の仕組み"),
            ("/study-guides/kyotsu-border-todokanai/", "共通テストがボーダーに届かないとき"),
            ("/study-guides/kyotsu-after-switch/", "共通テスト後の切り替え方"),
        ],
        "faq": [
            ("共通テストの点数は本人に通知されますか？",
             "自動では通知されません。出願時に成績通知を申し込んだ人にだけ、後日に成績通知書が届きます。届く時期は出願や合否の判断には間に合いません。"),
            ("成績通知は試験が終わってから申し込めますか？",
             "申し込めません。成績通知の申込は共通テストの出願時に行うもので、試験後の追加申込はできません。申込の有無で出願や合否が不利になることはありません。"),
            ("大学には自分の点数がどう伝わりますか？",
             "大学入試センターから出願先の大学へ正式に提供されます。本人が大学へ点数を申告する手続きはなく、合否はセンター提供の成績で判定されます。"),
            ("自己採点と正式な点数が違ったら、出願はどうなりますか？",
             "合否は正式な成績で決まるため、自己採点のずれはそのまま結果に影響します。ずれを前提に、ボーダー前後では出願に幅を持たせ、判定サービスの結果とも突き合わせて判断してください。"),
        ],
    },
]


CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "study-guides/kyotsu-zenjitsu-tojitsu/index.html", "sec_id": "r489-zenjitsu-tokei",
     "section": """
<section id="r489-zenjitsu-tokei"><h2>当日の時間の見方は、時計のルールから確認しましたか</h2>
<p>試験室の時計は正確でない場合があるため、時間配分は自分の腕時計が前提になります。使える時計の条件と、科目ごとの目標時刻の決め方を先に押さえてください。</p>
<ul>
<li><a href="/study-guides/kyotsu-tokei/">共通テストの時計ルール</a>｜試験室に時計はない前提の時間管理</li>
</ul>
""" + CTA.format(lead="直前期の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-mark-sheet/index.html", "sec_id": "r489-mark-tokei",
     "section": """
<section id="r489-mark-tokei"><h2>マークの確認とあわせて、時間を見る手段は決まっていますか</h2>
<p>当日の手順は、マークの確認と時間管理をセットで固めるものです。自分の時計で経過時間を読む前提と、目標時刻の決め方を確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-tokei/">共通テストの時計ルール</a>｜科目ごとの目標時刻の決め方</li>
</ul>
""" + CTA.format(lead="当日の運びで不安が残る方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-self-scoring/index.html", "sec_id": "r489-scoring-yarikata",
     "section": """
<section id="r489-scoring-yarikata"><h2>出願判断の前に、自己採点そのものの手順は固まっていますか</h2>
<p>出願の決め方の前提は、採点の正確さです。問題冊子の控えと公表された正解・配点の照合手順と、採点がずれる原因の防ぎ方を確認してから判断に進んでください。</p>
<ul>
<li><a href="/study-guides/kyotsu-jiko-saiten-yarikata/">共通テスト自己採点のやり方</a>｜解答速報の使い方と採点ミスを防ぐ手順</li>
</ul>
""" + CTA.format(lead="自己採点と出願判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-shippai/index.html", "sec_id": "r489-shippai-yarikata",
     "section": """
<section id="r489-shippai-yarikata"><h2>「失敗した」と判断する前に、採点の手順は合っていますか</h2>
<p>結果の受け止めは、採点の正確さに左右されます。照合の手順と、自己採点がずれる典型的な原因を先に確認すると、切り替えの判断がぶれません。</p>
<ul>
<li><a href="/study-guides/kyotsu-jiko-saiten-yarikata/">共通テスト自己採点のやり方</a>｜科目ごとの採点手順とずれの原因</li>
</ul>
""" + CTA.format(lead="結果を受けての進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-self-scoring/index.html", "sec_id": "r489-scoring-tsuchi",
     "section": """
<section id="r489-scoring-tsuchi"><h2>正式な点数を待たずに判断する理由は押さえていますか</h2>
<p>共通テストの正式な成績は本人へ自動では届かず、出願判断は自己採点で進めるしかありません。成績通知の仕組みを知っておくと、直後の数日の使い方が決まります。</p>
<ul>
<li><a href="/study-guides/kyotsu-seiseki-tsuchi/">共通テストの点数はいつ分かるか</a>｜成績通知の仕組みと自己採点で出願する理由</li>
</ul>
""" + CTA.format(lead="出願判断の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/shutsugan-tetsuzuki/index.html", "sec_id": "r489-tetsuzuki-tsuchi",
     "section": """
<section id="r489-tetsuzuki-tsuchi"><h2>出願の実務とあわせて、成績が大学へ届く仕組みは知っていますか</h2>
<p>本人が大学へ点数を伝える手続きはありません。センターから大学へ成績が提供される仕組みと、本人への成績通知の位置づけを確認しておくと、出願後の流れで迷いません。</p>
<ul>
<li><a href="/study-guides/kyotsu-seiseki-tsuchi/">共通テストの点数はいつ分かるか</a>｜成績通知の仕組み</li>
</ul>
""" + CTA.format(lead="出願手続きで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
        ("/study-guides/kyotsu-tokei/", "共通テストの時計ルール"),
        ("/study-guides/kyotsu-jiko-saiten-yarikata/", "共通テスト自己採点のやり方"),
        ("/study-guides/kyotsu-seiseki-tsuchi/", "共通テストの点数はいつ分かるか"),
    ])
    print("total changes:", total)
