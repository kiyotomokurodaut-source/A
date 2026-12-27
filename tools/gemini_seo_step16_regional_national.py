#!/usr/bin/env python3
"""Step 16 (地方国立・難関国公立10大学の二次試験 科目別12ページ新設 ＋ 全87ページ統合, idempotent):
- 16-A: Create 12 genuinely missing high-demand regional/major national-university
        secondary-exam subject pages:
        - tsukuba-eigo (筑波大 英語)
        - yokohama-kokuritsu-eigo / yokohama-kokuritsu-sugaku (横浜国立大 英語・数学)
        - chiba-sugaku (千葉大 数学)
        - kobe-sugaku / kobe-kokugo (神戸大 数学・国語)
        - hiroshima-sugaku (広島大 数学)
        - okayama-eigo (岡山大 英語)
        - kanazawa-sugaku (金沢大 数学)
        - kumamoto-eigo (熊本大 英語)
        - tokyo-toritsu-eigo / tokyo-toritsu-sugaku (東京都立大 英語・数学)
- 16-B: Wire ALL unwired pages across these 10 major national universities
        (千葉・筑波・横国・神戸・広島・岡山・金沢・熊本・都立大・お茶の水女子大)
        with university-specific subject cross-links, /kyotsu/, /kokuritsu-koryaku/,
        /kijutsu/, 3 free tools, /juku/toriaezu-juku/, and prefilled LINE CTAs.
"""
import json
import pathlib
import re
import urllib.parse

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

NEW_PAGES = [
    {
        "slug": "tsukuba-eigo",
        "univ": "筑波大学",
        "univ_hub": "/specialty/tsukuba/",
        "title": "筑波大学の英語対策｜長文2題＋自由英作文の120分記述攻略｜黒田塾",
        "h1": "筑波大学の英語対策｜長文読解・和訳・自由英作文で安定得点する手順",
        "desc": "筑波大学の英語（120分）は長文読解2題と自由英作文が軸で、語数に対する精読力と論理的な英作文の構成力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "筑波大学の二次英語は120分で長文読解（内容説明・和訳含む）と自由英作文を書き切る記述型の良問です。黒田塾では和訳の構文精度と自由英作文の減点回避を1対1で添削します。",
        "points": [
            ("長文2題の日本語説明・和訳で根拠を落とさない", "筑波大の長文は論理構造が明快な論説文が多く、段落ごとの主張と指示語を押さえれば内容説明問題で確実に得点できます。直訳調の不自然な日本語を添削で修正します。"),
            ("自由英作文は「構成の型＋減点ゼロ」で稼ぐ", "自分の意見を述べる自由英作文では、主張→理由2点→結論の型を先に固定し、難しい語彙で冒険せず正確な文法・語法で書き切る訓練を週次で行います。"),
            ("共通テストとの配点バランスから逆算した120分設計", "学群・学類ごとの共テ・二次配点比率を確認し、英語で何割取れば合格ラインに乗るかを明確にしたうえで過去問演習を回します。"),
        ],
        "faqs": [
            ("筑波大学の自由英作文だけ単発で添削してもらえますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("筑波大の二次理科も指導してもらえますか？", "黒田塾は英語・数学・国語・社会・小論文・面接と共通テスト基礎理科まで対応しており、大学二次試験の理科は対象外です。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランから選べます。"),
        ],
    },
    {
        "slug": "yokohama-kokuritsu-eigo",
        "univ": "横浜国立大学",
        "univ_hub": "/specialty/yokohama-kokuritsu/",
        "title": "横浜国立大学の英語対策｜長文精読・和訳・英作文の90分記述戦略｜黒田塾",
        "h1": "横浜国立大学の英語対策｜90分で長文読解と英作文をまとめ切る手順",
        "desc": "横浜国立大学の二次英語（90分）は長文読解の記述・和訳と英作文が中心で、時間あたりの処理精度が問われます。東大教育学部卒の代表・黒田清友が1対1で答案を添削します。",
        "lead": "横浜国立大学の二次英語は90分とやや短めの試験時間の中で、長文精読・和訳・内容説明・英作文をバランスよく処理する力が求められます。黒田塾では90分の時間割と減点されない記述を固めます。",
        "points": [
            ("90分の時間配分（長文60分＋英作文25分＋見直し5分）", "英作文に時間を残さないと最後に大きく失点します。長文の設問先読みと英作文のテンプレート化で90分のペースを安定させます。"),
            ("和訳・内容説明での要素抜け対策", "傍線部を含む文の構文把握だけでなく、前後の文脈から指示語・省略を補って自然な日本語に整える訓練を添削で行います。"),
            ("学部別の二次科目構成（経済・経営・理工など）に合わせた戦略", "横国は学部によって二次が1〜3科目と大きく異なります。志望学部の配点に合わせて英語の目標得点率を設計します。"),
        ],
        "faqs": [
            ("横国の経済・経営学部志望ですが、英語と数学の両方を指導できますか？", "はい、英語・数学・小論文まで志望学部の二次科目を一貫して1対1で担当します（大学二次試験の理科は対象外）。"),
            ("無料相談では何を確認できますか？", "45分の無料面談で共テと二次の配点バランスを確認し、本番までの週次計画を整理します。"),
            ("単発添削や体験授業だけでも利用できますか？", "はい、単発添削1答案3,000円・体験授業60分3,000円・無料面談45分から試せます。"),
        ],
    },
    {
        "slug": "yokohama-kokuritsu-sugaku",
        "univ": "横浜国立大学",
        "univ_hub": "/specialty/yokohama-kokuritsu/",
        "title": "横浜国立大学の数学対策｜文系・理系の記述証明と標準〜応用問題の完答力｜黒田塾",
        "h1": "横浜国立大学の数学対策｜微積・確率・数列の記述答案と部分点の積み上げ方",
        "desc": "横浜国立大学の二次数学は標準〜やや難の良問が多く、計算力と論理の飛躍がない記述答案が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で答案添削します。",
        "lead": "横浜国立大学の二次数学は、奇抜な難問よりも標準〜応用レベルの典型手法を正確に組み合わせて完答する力が試されます。黒田塾では計算ミスの原因分析と記述添削を1対1で行います。",
        "points": [
            ("頻出分野（微積・確率・数列・ベクトル）の完答精度", "文系は微積・確率・ベクトル・数列、理系は数Ⅲ微積・複素数・確率の計算量が多い大問で途中計算を崩さない手順を固めます。"),
            ("部分点を確実に拾う記述の作法", "完答できない問題でも、立式・場合分け・必要条件の確認を論理的に書けば部分点が積み上がります。採点基準に沿った答案を添削で徹底します。"),
            ("過去問の解き直しと週次定着チェック", "解説を読んで納得して終わらせず、1週間後に白紙から自力で再現できるまで週次計画に組み込みます（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("横国の理系数学（数Ⅲ）にも対応していますか？", "はい、文系数学・理系数学（数ⅠA・ⅡBC・Ⅲ）ともに対応しています。なお大学二次試験の理科は対象外です。"),
            ("経済・経営学部の数学の対策法は？", "標準レベルの網羅系問題集を1冊仕上げたうえで、横国過去問10年分を時間を計って解き、計算精度と記述力を固めるのが最短です。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "chiba-sugaku",
        "univ": "千葉大学",
        "univ_hub": "/specialty/chiba/",
        "title": "千葉大学の数学対策｜文系・理系の標準良問を完答する記述答案と添削｜黒田塾",
        "h1": "千葉大学の数学対策｜文系・理系（数Ⅲ含む）の頻出分野と答案添削",
        "desc": "千葉大学の二次数学は学部ごとに指定大問が分かれる構成で、標準〜やや難の良問を正確に解き切る計算力と論証力が鍵です。東大教育学部卒の代表・黒田清友が1対1で指導します。",
        "lead": "千葉大学の二次数学は、全学共通冊子から志望学部・学科が指定する大問を解く形式が特徴です。黒田塾では志望学部の指定範囲に合わせて微積・確率・整数・数Ⅲの記述答案を1対1で添削します。",
        "points": [
            ("志望学部の指定大問に合わせた出題範囲の最適化", "文系学部・理系学部・医学部で解答する大問数と範囲が異なります。志望学部の過去問傾向から優先分野を絞って演習します。"),
            ("数Ⅲ微積・確率・数列の計算精度と論証の抜け防止", "千葉大数学は誘導が丁寧な一方、計算量が多く途中での符号・場合分けミスが致命傷になります。検算手順と論理記述を添削で整えます。"),
            ("共テ比率を踏まえた二次目標点の設定", "共通テストと二次の配点比率を確認し、数学で確保すべき完答数と部分点ラインを明確にします（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("千葉大学医学部の数学にも対応していますか？", "はい、千葉大医学部の数学・英語・面接等の対策に対応しています（二次試験の理科は対象外）。専用の/specialty/chiba-igaku-sugaku/もあわせてご覧ください。"),
            ("計算ミスが多くて点が安定しません。", "ミスの種類（移項・微分積分・場合分け漏れ）を答案ごとに分類し、1問ごとの検算チェック項目を固定すると大きく減らせます。"),
            ("無料相談から始められますか？", "はい、45分の無料面談（0円）や単発添削（1答案3,000円）から気軽に試せます。"),
        ],
    },
    {
        "slug": "kobe-sugaku",
        "univ": "神戸大学",
        "univ_hub": "/specialty/kobe/",
        "title": "神戸大学の数学対策｜文系80分・理系120分の標準良問を完答する手順｜黒田塾",
        "h1": "神戸大学の数学対策｜文系3問・理系5問で高得点を取る記述と時間配分",
        "desc": "神戸大学の二次数学は標準的で質の高い問題が揃い、文系は80分3問・理系は120分5問でミスなく完答する精度が合否を決めます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "神戸大学の二次数学は、難問奇問が少なく「標準問題をどれだけ確実に、減点なく完答できるか」で差がつく試験です。黒田塾では典型解法の定着と採点者に伝わる記述答案を1対1で仕上げます。",
        "points": [
            ("文系（80分3問）・理系（120分5問）の1問あたり時間管理", "1問に固執せず、確実に完答できる2〜3問を先に確保する撤退・見直しルールを過去問演習で体に染み込ませます。"),
            ("標準問題の「思考の抜け」と記述の飛躍を潰す", "神戸大は受験生のレベルが高いため、小さな論理の飛躍や条件の確認漏れが減点につながります。1答案ごとに赤入れで記述の精度を上げます。"),
            ("頻出分野（微積・ベクトル・確率・数列・数Ⅲ）の完成度", "網羅系問題集の標準例題を穴なく固めたうえで、神戸大過去問10年分を時間を計って仕上げます（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("神戸大の文系数学（経済・経営・法など）はどのレベルまで仕上げるべきですか？", "標準レベルの典型問題を確実に完答し、3問中2完＋1半を安定して取れる状態が合格の目安です。"),
            ("理系数学の数Ⅲ対策も対応していますか？", "はい、数Ⅲを含む理系数学に対応しています。なお大学二次試験の理科は対象外です。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "kobe-kokugo",
        "univ": "神戸大学",
        "univ_hub": "/specialty/kobe/",
        "title": "神戸大学の国語対策｜現代文・古文・漢文の100分記述と添削｜黒田塾",
        "h1": "神戸大学の国語対策｜現代文・古文・漢文の記述答案と根拠のまとめ方",
        "desc": "神戸大学の二次国語（100分）は現代文・古文・漢文（学部により現代文・古文）の記述式で、本文の根拠を的確にまとめる力が問われます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "神戸大学の二次国語は、難解な悪文よりも論理明快な文章に対して「本文の根拠を過不足なく、簡潔な記述にまとめる力」を問う良問です。黒田塾では1答案ごとの添削で記述の型を定着させます。",
        "points": [
            ("現代文の記述（言い換え・対比・因果の整理）", "傍線部の構造を分解し、本文中のキーワードを拾って字数・解答欄に収める練習を過去問で繰り返します。"),
            ("古文・漢文の現代語訳と内容説明の精度", "文法・句法の知識を正確に反映させた現代語訳と、省略された主語・背景を補う説明記述を添削で磨きます。"),
            ("100分（または80分）の時間配分固定", "古文・漢文を先に40〜45分で処理して現代文に十分な下書き・清書時間を残す配分を過去問計測で定着させます。"),
        ],
        "faqs": [
            ("神戸大の国語で漢文が出ない学部も対応していますか？", "はい、志望学部の最新出題範囲に合わせて現代文・古文のみ、または漢文込みの配分で個別計画を組みます。"),
            ("単発添削だけでもお願いできますか？", "はい、単発添削（1答案3,000円）や45分の無料相談（0円）から試せます。"),
            ("英語や数学もセットで相談できますか？", "はい、神戸大の英語・数学・国語まで全科目を一貫して1対1で管理します。"),
        ],
    },
    {
        "slug": "hiroshima-sugaku",
        "univ": "広島大学",
        "univ_hub": "/specialty/hiroshima-daigaku/",
        "title": "広島大学の数学対策｜文系・理系の記述答案と頻出分野の完答手順｜黒田塾",
        "h1": "広島大学の数学対策｜確率・微積・数列・数Ⅲの記述力と過去問添削",
        "desc": "広島大学の二次数学は標準〜やや難の記述式で、誘導に乗りながら正確に計算・論証を書き切る力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で答案を添削します。",
        "lead": "広島大学の二次数学は、小問誘導が丁寧な問題が多く、前半の誘導を後半へ正しく活かす思考整理と計算精度が勝負です。黒田塾では過去問の記述添削と解き直し管理を1対1で行います。",
        "points": [
            ("小問誘導を活かす解法設計", "（1）（2）の結果が（3）のヒントになっている構造を見抜く練習を過去問で重ね、方針迷子を減らします。"),
            ("頻出分野（確率・微積・ベクトル・数列・数Ⅲ）の徹底", "文理それぞれの頻出分野で典型問題を穴なく仕上げ、計算量の多い数Ⅲ微積でも途中ミスを防ぐ検算手順を固めます（大学二次試験の理科は対象外）。"),
            ("減点されない記述答案の添削", "必要十分条件や定義域の確認など、理系・文系問わず減点されやすいポイントを毎回赤入れで修正します。"),
        ],
        "faqs": [
            ("広島大学医学部の数学対策もできますか？", "はい、広島大医学部の数学・英語・面接等の対策に対応しています（大学二次試験の理科は対象外）。"),
            ("地方在住ですがオンラインで添削まで完結しますか？", "はい、答案をスマホで撮影して共有いただければ、全国47都道府県どこからでも1対1で直接添削・解説を行います。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "okayama-eigo",
        "univ": "岡山大学",
        "univ_hub": "/specialty/okayama-daigaku/",
        "title": "岡山大学の英語対策｜長文読解・和訳・英作文の120分記述攻略｜黒田塾",
        "h1": "岡山大学の英語対策｜長文精読と和文英訳・自由英作文の答案添削",
        "desc": "岡山大学の二次英語（120分）は長文読解2題と英作文2題（和文英訳・自由英作文）の記述中心構成です。東大教育学部卒の代表・黒田清友が英作文・和訳を1対1で直接添削します。",
        "lead": "岡山大学の二次英語は、長文読解に加えて和文英訳・自由英作文の比重が大きく、英作文の完成度がそのまま合否に直結します。黒田塾では減点を減らす英作文添削と長文精読を1対1で行います。",
        "points": [
            ("英作文2題（和文英訳＋自由英作文）の徹底添削", "和文英訳では日本語の噛み砕き、自由英作文では論理構成と語数調整の型を固め、毎回1答案ごとに文法・語法ミスを潰します。"),
            ("長文2題の和訳・内容説明の根拠特定", "構文把握を正確に行ったうえで、文脈に沿った自然な日本語へ仕上げる手順を添削で身につけます。"),
            ("120分の時間配分と医学部・他学部の目標点設計", "医学部など高得点が必要な学部から他学部まで、志望学部の配点に合わせて120分の配分と目標点を設計します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("岡山大学の英作文だけ添削をお願いできますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("岡山大医学部志望ですが英語と数学を見てもらえますか？", "はい、英語・数学・面接等の対策に対応しています（二次試験の理科は対象外）。"),
            ("無料相談では何を確認できますか？", "45分の無料面談で現在の模試・過去問の状況を確認し、本番までの週次計画を整理します。"),
        ],
    },
    {
        "slug": "kanazawa-sugaku",
        "univ": "金沢大学",
        "univ_hub": "/specialty/kanazawa-daigaku/",
        "title": "金沢大学の数学対策｜文系・理系の記述答案と標準良問の完答戦略｜黒田塾",
        "h1": "金沢大学の数学対策｜頻出分野（微積・確率・数列・数Ⅲ）の記述添削",
        "desc": "金沢大学の二次数学は標準〜やや難の記述問題で、誘導を活かした正確な論証と計算力が合否を分けます。東大教育学部卒の代表・黒田清友が全国オンラインで1対1添削します。",
        "lead": "金沢大学の二次数学は、文系・理系ともに標準的な良問を論理の飛躍なく書き切る力が試されます。黒田塾では自宅からオンラインで答案添削と週次計画管理を1対1で行います。",
        "points": [
            ("文系・理系（数Ⅲ含む）の頻出テーマを完答レベルへ", "微積・確率・数列・ベクトル・複素数平面の頻出パターンを網羅系問題集＋金沢大過去問で穴なく固めます。"),
            ("誘導の意図を読み取り部分点を積み上げる", "小問（1）（2）の結論を次の設問に使う流れを意識し、完答できない問題でも確実に部分点を拾う答案設計を身につけます。"),
            ("北陸エリアから移動ゼロで記述添削を継続", "冬の悪天候や通塾距離に左右されず、週次の復習管理と答案添削を安定して続けられます（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("金沢大学医学類志望ですが数学・英語を見てもらえますか？", "はい、英語・数学・面接等に対応しています（大学二次試験の理科は対象外）。"),
            ("オンラインで数学の途中式まで細かく見てもらえますか？", "はい、ノートの答案を撮影して共有いただくことで、計算過程や論理の飛躍まで1行ごとに添削します。"),
            ("料金や入塾金はいくらですか？", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "kumamoto-eigo",
        "univ": "熊本大学",
        "univ_hub": "/specialty/kumamoto-daigaku/",
        "title": "熊本大学の英語対策｜長文読解・和訳・自由英作文の120分記述攻略｜黒田塾",
        "h1": "熊本大学の英語対策｜長文精読と和訳・英作文で高得点を取る添削手順",
        "desc": "熊本大学の二次英語（120分）は長文読解の記述・和訳と英作文が中心で、論理的な記述力と語彙力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で直接添削します。",
        "lead": "熊本大学の二次英語は、長文の和訳・内容説明に加えて英作文が課される本格的な記述試験です。黒田塾では地方からでも移動ゼロで、和訳と英作文の1対1添削を受けられます。",
        "points": [
            ("長文読解の和訳・日本語説明で要素を揃える", "構文の正確な把握と文脈に沿った日本語表現の両立を、過去問答案の1対1添削で定着させます。"),
            ("英作文（和文英訳・自由英作文）の減点ゼロ習慣", "平易で正確な英語構文を使う書き換え技術と、見直しチェックリストでスペル・時制・冠詞ミスを潰します。"),
            ("医学部・薬学部・法学部など学部別の目標点設計", "共テと二次の配点比率から英語の必要得点率を逆算し、過去問演習のスケジュールを組みます（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("熊本大学医学部の英語・数学対策も対応していますか？", "はい、英語・数学・面接等の対策に対応しています（大学二次試験の理科は対象外）。"),
            ("無料相談はLINEのテキストだけでも可能ですか？", "はい、公式LINE（@670gzfpd）でテキスト相談のみも歓迎しています。原則24時間以内に代表の黒田が返信します。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "tokyo-toritsu-eigo",
        "univ": "東京都立大学",
        "univ_hub": "/specialty/tokyo-toritsu/",
        "title": "東京都立大学の英語対策｜長文2題＋英作文の90分記述攻略｜黒田塾",
        "h1": "東京都立大学の英語対策｜90分で長文読解・和訳・自由英作文を解く手順",
        "desc": "東京都立大学の二次英語（90分）は長文読解2題と自由英作文の構成で、時間配分と記述の正確さが鍵です。東大教育学部卒の代表・黒田清友が1対1で添削します（都内対面も応相談）。",
        "lead": "東京都立大学の二次英語は90分で長文2題と英作文を処理する記述試験です。黒田塾ではオンライン個別指導（東京都内は対面も応相談）で和訳・内容説明・英作文を1対1で添削します。",
        "points": [
            ("長文2題の精読・和訳・内容説明を60分で処理", "論説文の論理構造を段落ごとに押さえ、下線部和訳と内容説明で要素を落とさない答案を作ります。"),
            ("自由英作文を25分で論理的に書き切る", "主張・理由・具体例の型を固定し、減点されにくい正確な英文で語数条件を満たす練習を添削で重ねます。"),
            ("学部別の共テ・二次配点に合わせた優先設計", "都立大は学部・学科によって共テ比率と二次科目数が異なります。配点に合わせて英語・数学・国語の比重を最適化します。"),
        ],
        "faqs": [
            ("東京都内なので対面授業も相談できますか？", "はい、基本はオンライン個別指導ですが、東京都内に限り対面授業・出講も応相談で対応しています。"),
            ("単発添削や無料相談だけでも利用できますか？", "はい、45分の無料面談（0円）・単発添削（1答案3,000円）・体験授業（60分3,000円）から試せます。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "tokyo-toritsu-sugaku",
        "univ": "東京都立大学",
        "univ_hub": "/specialty/tokyo-toritsu/",
        "title": "東京都立大学の数学対策｜文系・理系の記述答案と頻出分野の完答戦略｜黒田塾",
        "h1": "東京都立大学の数学対策｜標準〜応用レベルの記述証明と計算精度の仕上げ方",
        "desc": "東京都立大学の二次数学は標準的な良問が多く、微積・確率・数列・ベクトル・数Ⅲの計算精度と論理記述が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "東京都立大学の二次数学は、奇問よりも標準的な解法を確実に組み合わせて書き切る力が試されます。黒田塾では文系・理系（数Ⅲ含む）の記述答案を1対1で添削します（大学二次試験の理科は対象外）。",
        "points": [
            ("頻出分野（微積・確率・数列・ベクトル・数Ⅲ）の完成度", "網羅系問題集の標準問題を自力で再現できる状態にし、都立大過去問10年分で時間感覚と計算精度を固めます。"),
            ("部分点を確保する答案構成と検算習慣", "計算ミスを防ぎつつ、途中経過を採点者に伝わる形で書く作法を1答案ごとの添削で定着させます。"),
            ("早慶・MARCH併願との両立計画", "都立大志望者に多い早慶・MARCH併願を踏まえ、共通する数学の土台と私大特有の形式差を整理した週次計画を組みます。"),
        ],
        "faqs": [
            ("都立大の理系数学（数Ⅲ）にも対応していますか？", "はい、文系数学・理系数学（数Ⅲ含む）ともに対応しています。なお大学二次試験の理科は対象外です。"),
            ("早慶やMARCHの併願計画も一緒に相談できますか？", "はい、志望順位と配点差に合わせて、国公立二次と私大併願を両立する計画を1対1で作成します。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
]

REGIONAL_MAP = [
    ("chiba", "千葉大学", [
        ("/specialty/chiba/", "千葉大対策"), ("/specialty/chiba-eigo/", "千葉大英語"),
        ("/specialty/chiba-sugaku/", "千葉大数学"), ("/specialty/chiba-igaku-sugaku/", "千葉大医学部数学"),
    ]),
    ("tsukuba", "筑波大学", [
        ("/specialty/tsukuba/", "筑波大対策"), ("/specialty/tsukuba-eigo/", "筑波大英語"),
        ("/specialty/tsukuba-sugaku/", "筑波大数学"), ("/specialty/tsukuba-shoronbun/", "筑波大小論文"),
    ]),
    ("yokohama-kokuritsu", "横浜国立大学", [
        ("/specialty/yokohama-kokuritsu/", "横浜国立大対策"), ("/specialty/yokohama-kokuritsu-eigo/", "横国英語"),
        ("/specialty/yokohama-kokuritsu-sugaku/", "横国数学"), ("/specialty/yokohama-kokuritsu-shoronbun/", "横国小論文"),
    ]),
    ("kobe", "神戸大学", [
        ("/specialty/kobe/", "神戸大対策"), ("/specialty/kobe-eigo/", "神戸大英語"),
        ("/specialty/kobe-sugaku/", "神戸大数学"), ("/specialty/kobe-kokugo/", "神戸大国語"),
        ("/specialty/kobe-shoronbun/", "神戸大小論文"),
    ]),
    ("hiroshima", "広島大学", [
        ("/specialty/hiroshima-daigaku/", "広島大対策"), ("/specialty/hiroshima-eigo/", "広島大英語"),
        ("/specialty/hiroshima-sugaku/", "広島大数学"), ("/specialty/hiroshima-igaku-eigo/", "広島大医学部英語"),
    ]),
    ("okayama", "岡山大学", [
        ("/specialty/okayama-daigaku/", "岡山大対策"), ("/specialty/okayama-eigo/", "岡山大英語"),
        ("/specialty/okayama-sugaku/", "岡山大数学"),
    ]),
    ("kanazawa", "金沢大学", [
        ("/specialty/kanazawa-daigaku/", "金沢大対策"), ("/specialty/kanazawa-eigo/", "金沢大英語"),
        ("/specialty/kanazawa-sugaku/", "金沢大数学"),
    ]),
    ("kumamoto", "熊本大学", [
        ("/specialty/kumamoto-daigaku/", "熊本大対策"), ("/specialty/kumamoto-eigo/", "熊本大英語"),
        ("/specialty/kumamoto-sugaku/", "熊本大数学"),
    ]),
    ("tokyo-toritsu", "東京都立大学", [
        ("/specialty/tokyo-toritsu/", "東京都立大対策"), ("/specialty/tokyo-toritsu-eigo/", "都立大英語"),
        ("/specialty/tokyo-toritsu-sugaku/", "都立大数学"),
    ]),
    ("ochanomizu", "お茶の水女子大学", [
        ("/specialty/ochanomizu/", "お茶の水女子大対策"), ("/specialty/ochanomizu-eigo/", "お茶大英語"),
    ]),
]


def _page_title(txt: str, fallback: str) -> str:
    m = re.search(r"<title>(.*?)</title>", txt, re.S)
    if not m:
        return fallback
    t = re.sub(r"\s+", " ", m.group(1)).strip()
    return t.split("｜")[0].strip() or fallback


def step16a_create_12_pages() -> int:
    tpl = (SPEC / "todai-kokugo" / "index.html").read_text(encoding="utf-8")
    css_links = "".join(re.findall(r'<link[^>]+rel="stylesheet"[^>]*>', tpl))
    header_html = re.search(r"<header>.*?</header>", tpl, re.S).group(0)
    footer_html = re.search(r"<footer>.*?</footer>", tpl, re.S).group(0)
    ld_m = re.search(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', tpl, re.S)
    tpl_graph = json.loads(ld_m.group(1)).get("@graph", [])
    core_nodes = [
        n for n in tpl_graph
        if isinstance(n, dict) and n.get("@id") in (
            "https://kurodaschool.jp/#website",
            "https://kurodaschool.jp/#organization",
            "https://kurodaschool.jp/#teacher",
        )
    ]

    created = 0
    for spec in NEW_PAGES:
        out_dir = SPEC / spec["slug"]
        out_fp = out_dir / "index.html"
        if out_fp.exists():
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        url = f"https://kurodaschool.jp/specialty/{spec['slug']}/"

        graph = list(core_nodes) + [
            {
                "@type": "BreadcrumbList",
                "@id": f"{url}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "ホーム", "item": "https://kurodaschool.jp/"},
                    {"@type": "ListItem", "position": 2, "name": "志望校別対策", "item": "https://kurodaschool.jp/specialty/"},
                    {"@type": "ListItem", "position": 3, "name": f"{spec['univ']}対策", "item": f"https://kurodaschool.jp{spec['univ_hub']}"},
                    {"@type": "ListItem", "position": 4, "name": spec["h1"], "item": url},
                ],
            },
            {
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": spec["h1"],
                "description": spec["desc"],
                "inLanguage": "ja",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "author": {"@id": "https://kurodaschool.jp/#teacher"},
                "publisher": {"@id": "https://kurodaschool.jp/#organization"},
                "mainEntityOfPage": url,
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in spec["faqs"]
                ],
            },
        ]
        ld_str = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
        points_html = "".join(f"<section><h2>{h}</h2><p>{b}</p></section>" for h, b in spec["points"])
        faq_html = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in spec["faqs"])

        html = (
            '<!DOCTYPE html><html lang="ja"><head>'
            '<meta charset="utf-8"/>'
            '<meta content="width=device-width, initial-scale=1.0" name="viewport"/>'
            f'<title>{spec["title"]}</title>'
            f'<meta content="{spec["desc"]}" name="description"/>'
            '<meta content="index, follow, max-image-preview:large, max-snippet:-1" name="robots"/>'
            f'<link href="{url}" rel="canonical"/>'
            '<meta content="article" property="og:type"/>'
            '<meta content="ja_JP" property="og:locale"/>'
            '<meta content="黒田塾（大学受験・オンライン）" property="og:site_name"/>'
            f'<meta content="{spec["title"]}" property="og:title"/>'
            f'<meta content="{spec["desc"]}" property="og:description"/>'
            f'<meta content="{url}" property="og:url"/>'
            '<meta content="summary_large_image" name="twitter:card"/>'
            '<meta content="https://kurodaschool.jp/og/university-exam.png" property="og:image"/>'
            '<meta content="https://kurodaschool.jp/og/university-exam.png" name="twitter:image"/>'
            f'<meta content="{TODAY}" name="last-modified"/>'
            f'{css_links}'
            f'<script type="application/ld+json">{ld_str}</script>'
            '</head><body>'
            '<a class="skip-link" href="#main-content">本文へ移動</a>'
            f'{header_html}'
            '<main class="detail" id="main-content"><div class="wrap">'
            f'<nav aria-label="パンくずリスト" class="breadcrumb"><a href="/">ホーム</a> › <a href="/specialty/">志望校別対策</a> › <a href="{spec["univ_hub"]}">{spec["univ"]}対策</a> › <span>{spec["h1"]}</span></nav>'
            f'<h1>{spec["h1"]}</h1>'
            f'<p class="s58-island">{spec["lead"]}</p>'
            f'{points_html}'
            '<section id="annual-cost-summary">'
            '<h2>黒田塾の受講プランと年間総額（入塾金0円・季節講習なし）</h2>'
            '<p class="s58-island">東大教育学部卒の代表・黒田清友が全回1対1で担当します。入塾金0円・季節講習の別建てなし（市販教材費のみ実費／大学二次試験の理科は対象外）。</p>'
            '<p>継続受講は月額・税込・月4セット（面談のみ20,000円／授業のみ週1回40,000円／面談＋授業 週1回55,000円・週2回90,000円・週3回120,000円）。12か月一括前払いは2か月分無料。単発添削1答案3,000円、体験授業60分3,000円、無料面談45分。詳細は<a href="/pricing/">料金・プラン</a>をご確認ください。</p>'
            '</section>'
            f'<section id="faq"><h2>よくある質問</h2>{faq_html}</section>'
            '</div></main>'
            f'{footer_html}'
            '</body></html>'
        )
        out_fp.write_text(html, encoding="utf-8")
        created += 1
    return created


def step16b_wire_regional_national_pages() -> int:
    updated = 0
    for p in sorted(SPEC.iterdir()):
        if not p.is_dir():
            continue
        name = p.name
        fp = p / "index.html"
        if not fp.exists():
            continue

        matched = None
        for pref, u_label, links in REGIONAL_MAP:
            if name == pref or name.startswith(pref + "-"):
                matched = (u_label, links)
                break
        if not matched:
            continue

        orig = fp.read_text(encoding="utf-8")
        if 'id="univ-subject-cluster-nav"' in orig:
            continue

        u_label, links = matched
        rel = f"/specialty/{name}/"
        short_title = _page_title(orig, name)
        link_html = " ／ ".join(f'<a href="{h}">{l}</a>' for h, l in links if h != rel)
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。志望学部と共テ・二次の課題を伝えるので、対策と添削の進め方を相談したいです。［サイト:{rel}］"
        )
        block = (
            '<section id="univ-subject-cluster-nav">'
            f'<h2>{u_label}の科目別対策・共通テスト・記述添削と無料ツール</h2>'
            '<p class="s58-island">英語・数学・国語・社会・小論文・面接と共通テスト基礎理科まで1対1で対策します（大学二次試験の理科は対象外）。</p>'
            f'<p>{u_label}の関連対策：{link_html} ／ <a href="/online-juku/kokkoritsu/">国公立合格コース</a></p>'
            '<ul>'
            '<li><a href="/kyotsu/">共通テスト全12科目対策</a> ／ <a href="/study-guides/kyotsu-rika-kiso/">理科基礎</a> ／ <a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025比較</a></li>'
            '<li><a href="/kokuritsu-koryaku/">難関国公立の二次試験攻略</a> ／ <a href="/kijutsu/">記述・論述の型（全14テーマ）</a></li>'
            '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野・印刷用）</a> ／ <a href="/tools/benkyo-keikaku/">勉強計画表自動作成（無料ツール）</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（入塾金0円・45分無料相談）</a></li>'
            '</ul>'
            f'<p>過去問の添削（単発1答案3,000円〜）や共テ〜二次の優先配分は、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="reg-nat-{name}">公式LINE（@670gzfpd）で無料相談する</a>'
            '（相談だけでも歓迎・原則24時間以内に代表の黒田が直接返信）からご相談ください。</p>'
            '</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def main() -> None:
    c1 = step16a_create_12_pages()
    c2 = step16b_wire_regional_national_pages()
    print(f"Step 16 (new_regional_national_pages={c1}, wired_pages={c2})")


if __name__ == "__main__":
    main()
