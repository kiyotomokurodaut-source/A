#!/usr/bin/env python3
"""
Step 22 (不登校・学び直し・全国国公立11大学14科目新設＋クラスター完全統合, idempotent):
- 22-A: Create flagship /manabinaoshi/ pillar hub page (学び直し・社会人・再受験・高卒認定).
- 22-B: Create 14 missing high-demand nationwide national/public university secondary-exam subject pages:
        osaka-kouritsu-eigo, osaka-kouritsu-kokugo,
        tokyo-gaigo-eigo, tokyo-gaigo-sekaishi,
        ochanomizu-kokugo, ochanomizu-sugaku,
        saitama-eigo, niigata-eigo, shizuoka-eigo, shinshu-eigo,
        nagasaki-eigo, kagoshima-eigo, ryukyu-eigo, shiga-sugaku.
- 22-C: Cross-link all 11 parent university hubs to the 14 new subject pages.
- 22-D: Build tight topic-cluster cross-links for 不登校 (22 pages <-> /futoko/)
        and 学び直し・社会人・再受験・高卒認定 (62 pages <-> /manabinaoshi/).
Idempotent: running twice produces 0 diffs.
"""
import json
import os
import pathlib
import re
from urllib.parse import quote

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

GA4_SNIPPET = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-QBX05P7M5T"></script>'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    'gtag("js",new Date());gtag("config","G-QBX05P7M5T");</script>'
)

NEW_UNIV_PAGES = [
    {
        "slug": "osaka-kouritsu-eigo",
        "univ": "大阪公立大学",
        "univ_hub": "/specialty/osaka-kouritsu/",
        "title": "大阪公立大学の英語対策｜長文読解・和訳・英作文の100分記述攻略｜黒田塾",
        "h1": "大阪公立大学の英語対策｜長文読解・下線部和訳・自由英作文の答案添削",
        "desc": "大阪公立大学の二次英語は100分で長文読解・和訳・英作文を処理する記述重視の試験です。東大教育学部卒の代表・黒田清友が全国オンラインで1対1添削します。",
        "lead": "大阪公立大学の二次英語は、旧大阪市立大・大阪府立大の伝統を受け継ぐ本格的な記述試験です。黒田塾では和訳の構文精度と英作文の論理構成を1対1で添削します。",
        "points": [
            ("長文読解と下線部和訳の精読精度を上げる", "抽象度の高い論説文でも構造を正確に読み解き、減点されない自然な日本語に整える手順を過去問添削で身につけます。"),
            ("英作文（和文英訳・自由英作文）の減点ゼロ習慣", "平易で正確な英語表現に言い換える技術と、構成テンプレートで時間内に書き切る訓練を週次で行います。"),
            ("100分の時間配分と学部別の目標点設計", "文・法・経済・商・理・工・医・看護など学部ごとの共テ・二次配点に合わせて優先順位を設計します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("大阪公立大の英作文だけ添削してもらえますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("大阪公立大の二次理科も指導できますか？", "黒田塾は英語・数学・国語・社会・小論文・面接と共通テスト理科基礎に対応しており、大学二次試験の理科は対象外です。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "osaka-kouritsu-kokugo",
        "title": "大阪公立大学の国語対策｜現代文・古文の記述答案を1対1添削｜黒田塾",
        "univ": "大阪公立大学",
        "univ_hub": "/specialty/osaka-kouritsu/",
        "h1": "大阪公立大学の国語対策｜現代文・古文の記述要素を揃える添削手順",
        "desc": "大阪公立大学の二次国語は現代文・古文の記述説明が中心で、本文の根拠を過不足なくまとめる力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "大阪公立大学の二次国語（文系学部中心）は、本文の論理を踏まえた記述解答の完成度がそのまま得点差になります。黒田塾では答案の過不足を1行ごとに添削します。",
        "points": [
            ("現代文の記述で必要な要素を落とさない", "傍線部の前後だけでなく文章全体の対比構造から根拠を拾い、指定字数・解答欄に収める要約力を鍛えます。"),
            ("古文の現代語訳・説明問題で文法と主語を補う", "敬語・助動詞・主語の省略を正確に補い、採点基準に合う現代語訳を書く訓練を過去問で繰り返します。"),
            ("関関同立併願と両立する国語学習計画", "大阪公立大の記述対策と関関同立のマーク・記述併願を効率よく両立する週間スケジュールを設計します。"),
        ],
        "faqs": [
            ("大阪公立大の国語と英語を両方見てもらえますか？", "はい、英語・国語・数学・社会・小論文まで志望学部の二次科目に合わせて指導します。"),
            ("関関同立との併願計画も相談できますか？", "はい、45分の無料面談で大阪公立大を第一志望とした併願・学習計画を一緒に整理します。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "tokyo-gaigo-eigo",
        "univ": "東京外国語大学",
        "univ_hub": "/specialty/tokyo-gaigo/",
        "title": "東京外国語大学の英語対策｜超長文・自由英作文・リスニングの記述攻略｜黒田塾",
        "h1": "東京外国語大学の英語対策｜超長文読解・要約・自由英作文で高得点を取る手順",
        "desc": "東京外国語大学の二次英語は120分で超長文・記述要約・自由英作文・リスニングをこなす全国屈指の英語重視試験です。東大教育学部卒の代表・黒田清友が1対1で指導します。",
        "lead": "東京外国語大学は二次試験における英語の配点比重が極めて高く、長文の速読精読・英語による要約や自由英作文・リスニングの総合力が合否を決めます。",
        "points": [
            ("長大パッセージの論理把握と記述解答の精度", "語数の多い英文でも段落ごとの主張を素早く整理し、内容説明・要約問題で減点されない答案を作ります。"),
            ("自由英作文・英語記述の徹底添削", "主張の明確さ・論理的一貫性・語彙と文法の正確さを毎回1対1で添削し、時間内に書き切る型を仕上げます。"),
            ("リスニングと世界史（または選択科目）との時間配分設計", "英語に偏りすぎず、共通テストおよび二次社会とのバランスを取った年間・週間計画を設計します。"),
        ],
        "faqs": [
            ("東京外国語大学の英語の配点対策と英作文添削に対応していますか？", "はい、長文記述・要約・自由英作文の過去問添削とリスニング学習管理まで1対1で対応しています。"),
            ("世界史や共通テスト対策も一緒に相談できますか？", "はい、世界史論述や共通テスト全科目（英数国社・理科基礎・情報I）の計画管理にも対応しています。"),
            ("都内なので対面指導も相談できますか？", "基本はオンライン個別指導ですが、東京都内に限り対面・出講も応相談で対応しています。"),
        ],
    },
    {
        "slug": "tokyo-gaigo-sekaishi",
        "univ": "東京外国語大学",
        "univ_hub": "/specialty/tokyo-gaigo/",
        "title": "東京外国語大学の世界史対策｜400字論述と短答・地域史の攻略法｜黒田塾",
        "h1": "東京外国語大学の世界史対策｜大論述・中論述の構成力と根拠整理",
        "desc": "東京外国語大学の二次世界史は90分で大論述と細かな知識問題を解き切る本格記述試験です。東大教育学部卒の代表・黒田清友が論述答案を1対1で直接添削します。",
        "lead": "東京外国語大学の世界史は、地域横断的な視点と因果関係を問う本格的な論述問題が特徴です。黒田塾では知識の整理から論述の構成・添削まで1対1で伴走します。",
        "points": [
            ("大論述の設計図（時代・地域・因果）を5分で作る", "書き始める前に必須語句と因果の骨格をメモで確定し、論点のズレや字数不足を防ぐ手順を定着させます。"),
            ("欧米・アジア・イスラーム・中南米の横断整理", "地域史のつながりをテーマ別ノートで整理し、初見の切り口でも構成が崩れない知識基盤を作ります。"),
            ("過去問添削で「採点者に伝わる論述」へ磨く", "単なる用語の羅列ではなく、設問の要求に正面から答える文章表現へ1答案ごとに添削します。"),
        ],
        "faqs": [
            ("東京外大の世界史論述だけ単発添削をお願いできますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("英語と世界史をセットで指導してもらえますか？", "はい、東京外大の二次英語・世界史を並行して計画管理・添削指導できます。"),
            ("無料相談はどのように申し込めますか？", "公式LINE（@670gzfpd）から45分無料面談をご予約いただけます。テキスト相談のみも歓迎です。"),
        ],
    },
    {
        "slug": "ochanomizu-kokugo",
        "univ": "お茶の水女子大学",
        "univ_hub": "/specialty/ochanomizu/",
        "title": "お茶の水女子大学の国語対策｜現代文・古文・漢文の記述添削攻略｜黒田塾",
        "h1": "お茶の水女子大学の国語対策｜長文記述と古典解釈で安定得点する手順",
        "desc": "お茶の水女子大学の二次国語は現代文・古文・漢文の丁寧な記述解答が求められます。東大教育学部卒の代表・黒田清友が1対1で記述答案を直接添削します。",
        "lead": "お茶の水女子大学の二次国語は、文章の細やかなニュアンスを汲み取り、論理的かつ過不足なく記述する力が問われます。黒田塾では過去問答案を1対1で添削します。",
        "points": [
            ("現代文の記述で「言い換え＋根拠」を揃える", "傍線部の言葉をそのまま使わず、本文の文脈から抽象度を調整して説明する記述技術を添削で定着させます。"),
            ("古文・漢文の現代語訳と内容説明の精度向上", "重要古語・文法・句形を確実に押さえたうえで、主語や背景を補った読みやすい解答に仕上げます。"),
            ("英語・社会との配点バランスを踏まえた時間設計", "文教育学部などの配点に合わせて、国語で確実に合格点を確保するための演習計画を設計します。"),
        ],
        "faqs": [
            ("お茶の水女子大の国語と英語を両方見てもらえますか？", "はい、国語・英語・数学・社会・小論文まで志望学科に合わせて指導しています。"),
            ("単発の過去問添削から試すことはできますか？", "はい、単発添削（1答案3,000円）や体験授業（60分3,000円）、45分無料面談（0円）から始められます。"),
            ("東京都内での対面相談も可能ですか？", "基本はオンライン個別指導ですが、東京都内に限り対面も応相談で対応しています。"),
        ],
    },
    {
        "slug": "ochanomizu-sugaku",
        "univ": "お茶の水女子大学",
        "univ_hub": "/specialty/ochanomizu/",
        "title": "お茶の水女子大学の数学対策｜標準良問の論証と計算精度を磨く添削｜黒田塾",
        "h1": "お茶の水女子大学の数学対策｜文系・理系の記述証明と完答戦略",
        "desc": "お茶の水女子大学の二次数学は標準〜やや難の記述良問で、論証の丁寧さと計算の正確さが合否を分けます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "お茶の水女子大学の二次数学は、基本概念を深く理解し、論理の飛躍なく答案として表現できるかが試されます。黒田塾では途中式・論証まで1行ごとに添削します。",
        "points": [
            ("微積・確率・数列・ベクトル・数Ⅲの標準良問を完答レベルへ", "網羅系問題集の解法を自力で再現できる状態にし、過去問演習で初見問題への応用力を高めます。"),
            ("論証・場合分けの抜け漏れを防ぐ答案添削", "必要十分条件や定義域の確認など、減点されやすいポイントを毎回1答案ごとにチェックします。"),
            ("共通テストと二次試験のバランス設計", "学部・学科の配点比率から数学の目標点を逆算し、無理のない週次スケジュールを組みます（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("お茶の水女子大の理学部・共創工学部志望ですが数Ⅲも対応していますか？", "はい、文系数学・理系数学（数Ⅲ含む）に対応しています。なお大学二次試験の理科は対象外です。"),
            ("オンラインで途中式まで細かく添削してもらえますか？", "はい、ノートの答案を写真で共有いただくことで、計算過程や論証の飛躍まで丁寧に添削します。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "saitama-eigo",
        "univ": "埼玉大学",
        "univ_hub": "/specialty/saitama/",
        "title": "埼玉大学の英語対策｜長文読解・和訳・英作文の記述攻略｜黒田塾",
        "h1": "埼玉大学の英語対策｜長文精読と英作文で合格点を確保する添削手順",
        "desc": "埼玉大学の二次英語は長文読解と英作文を中心とする標準的な記述試験です。東大教育学部卒の代表・黒田清友が1対1で和訳・英作文を添削します。",
        "lead": "埼玉大学の二次英語は、基礎〜標準レベルの語彙・構文を正確に使いこなし、和訳や英作文で着実に得点する力が求められます。",
        "points": [
            ("長文読解の構文把握と内容説明の精度向上", "段落ごとの論旨を正確に追い、和訳や日本語説明で減点を最小限に抑える答案を作成します。"),
            ("英作文は減点されない正確な英文で書き切る", "難しい構文を避け、確実に正しい文法・語法で条件を満たす練習を1対1添削で繰り返します。"),
            ("共通テスト配点と併願MARCHとの両立計画", "埼玉大志望者に多い共通テスト重視型の配点とMARCH併願を踏まえた週次計画を組みます（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("埼玉大の英語と共通テスト対策を両方見てもらえますか？", "はい、共通テスト全科目（理科基礎・情報I含む）と埼玉大二次英語・数学・国語・小論文に対応しています。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
            ("まずは無料相談だけ受けられますか？", "はい、公式LINE（@670gzfpd）から45分無料面談（0円）をご予約いただけます。"),
        ],
    },
    {
        "slug": "niigata-eigo",
        "univ": "新潟大学",
        "univ_hub": "/specialty/niigata-daigaku/",
        "title": "新潟大学の英語対策｜長文読解・和訳・自由英作文の記述攻略｜黒田塾",
        "h1": "新潟大学の英語対策｜長文精読・和訳・英作文で安定得点する手順",
        "desc": "新潟大学の二次英語は長文読解・和訳・自由英作文を軸とした記述試験です。東大教育学部卒の代表・黒田清友が全国オンラインで1対1添削します。",
        "lead": "新潟大学の二次英語は、学部（医学部含む）ごとに必要得点率が大きく変わりますが、いずれも正確な構文把握と減点の少ない英作文が合否を分けます。",
        "points": [
            ("長文読解・和訳の根拠を本文から正確に拾う", "下線部和訳と内容説明で文脈に沿った自然な日本語を書く訓練を過去問添削で行います。"),
            ("自由英作文の構成力と減点回避", "主張→理由→結論の型を固定し、文法・スペル・語法ミスを潰して安定得点源にします。"),
            ("医学部・人文学部・経済科学部など学部別の配点設計", "共テ比率と二次目標点を逆算し、移動時間ゼロのオンライン指導で週次管理を行います（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("新潟大学医学部志望ですが英語と数学を見てもらえますか？", "はい、英語・数学・面接等に対応しています（大学二次試験の理科は対象外）。"),
            ("地方からでもオンラインで添削を受けられますか？", "はい、全国47都道府県オンライン対応で、答案添削から週間計画管理まで1対1で行います。"),
            ("入塾金や季節講習の費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "shizuoka-eigo",
        "univ": "静岡大学",
        "univ_hub": "/specialty/shizuoka-daigaku/",
        "title": "静岡大学の英語対策｜長文読解・和訳・英作文の記述攻略｜黒田塾",
        "h1": "静岡大学の英語対策｜標準長文の精読と英作文添削で合格点を取る手順",
        "desc": "静岡大学の二次英語は標準的な長文読解と和訳・英作文が中心で、基本構文の正確さが合否を分けます。東大教育学部卒の代表・黒田清友が1対1で添削します。",
        "lead": "静岡大学の二次英語は、奇問よりも標準的な読解力と記述の丁寧さを問う良問構成です。黒田塾では基礎の抜けを埋めつつ過去問添削で得点力を仕上げます。",
        "points": [
            ("標準長文の精読と下線部和訳の完成度", "英文解釈の型を固めたうえで、静岡大過去問を使って過不足のない和訳・説明答案を作ります。"),
            ("英作文で減点されない表現選び", "和文英訳・自由英作文の双方で、安全で正確な英語構文を選ぶ訓練を添削で行います。"),
            ("共通テスト重視の配点に合わせた年間設計", "共通テストの目標点確保と二次記述対策を両立する週間スケジュールを設計します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("静岡大の共通テスト対策と二次英語を一緒に見てもらえますか？", "はい、共通テスト全科目（理科基礎・情報I含む）の計画管理と二次英語・数学・国語の添削に対応しています。"),
            ("無料相談だけでも大丈夫ですか？", "はい、45分無料面談で現状と学習方針を整理するだけでも歓迎しています。無理な勧誘はしません。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "shinshu-eigo",
        "univ": "信州大学",
        "univ_hub": "/specialty/shinshu/",
        "title": "信州大学の英語対策｜長文読解・和訳・英作文の記述攻略｜黒田塾",
        "h1": "信州大学の英語対策｜長文精読と記述答案で安定得点する添削手順",
        "desc": "信州大学の二次英語は長文読解と記述・英作文が軸で、医学部から人文・経法・教育まで正確な精読力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1添削します。",
        "lead": "信州大学の二次英語は、標準〜やや長めの英文を正確に読み解き、日本語説明・和訳・英作文で着実に得点する力が試されます。",
        "points": [
            ("長文の精読力と記述説明の要素整理", "段落の主張と具体例を区別し、内容説明や和訳で必要な要素を落とさない答案を作ります。"),
            ("英作文の論理構成と文法精度の徹底", "毎週の添削で冠詞・時制・前置詞などの細かな減点を潰し、本番で確実に稼げる科目にします。"),
            ("医学部・各学部の配点に合わせた計画管理", "共通テストと二次の配点差を踏まえて優先順位を設計します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("信州大学医学部志望ですが英語・数学に対応していますか？", "はい、英語・数学・面接等に対応しています（大学二次試験の理科は対象外）。"),
            ("長野県からでもオンラインで受講できますか？", "はい、全国47都道府県オンライン個別指導に対応しており、通塾時間ゼロで続けられます。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "nagasaki-eigo",
        "univ": "長崎大学",
        "univ_hub": "/specialty/nagasaki-daigaku/",
        "title": "長崎大学の英語対策｜長文読解・和訳・自由英作文の記述攻略｜黒田塾",
        "h1": "長崎大学の英語対策｜長文読解と英作文で合格点を確保する添削手順",
        "desc": "長崎大学の二次英語は長文読解・和訳・自由英作文のバランス型記述試験です。医学部・薬学部・経済学部など学部別の目標点に合わせて代表・黒田清友が1対1添削します。",
        "lead": "長崎大学の二次英語は、精読力と英作文の完成度がそのまま得点差につながる記述試験です。黒田塾では全国オンラインで1答案ごとに丁寧に添削します。",
        "points": [
            ("長文読解と下線部和訳の正確な構文処理", "複雑な修飾関係を分解して正確に訳出し、内容説明問題でも根拠を外さない手順を固めます。"),
            ("自由英作文の型づくりと減点回避", "意見を明確に示す構成と、文法ミスのない平易な表現で確実に高得点を取る訓練を行います。"),
            ("医学部・多文化社会学部など学部別の戦略設計", "学部ごとの共テ・二次比率と合格ラインから逆算した学習計画を作成します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("長崎大学医学部志望ですが英語と数学の添削をお願いできますか？", "はい、英語・数学・面接等の対策に対応しています（大学二次試験の理科は対象外）。"),
            ("単発の添削や体験授業から始められますか？", "はい、45分無料面談（0円）・単発添削（1答案3,000円）・体験授業（60分3,000円）から試せます。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "kagoshima-eigo",
        "univ": "鹿児島大学",
        "univ_hub": "/specialty/kagoshima-daigaku/",
        "title": "鹿児島大学の英語対策｜長文読解・和訳・英作文の記述攻略｜黒田塾",
        "h1": "鹿児島大学の英語対策｜長文精読と英作文添削で安定得点する手順",
        "desc": "鹿児島大学の二次英語は長文読解と和訳・英作文が中心で、標準レベルの正確さが合否を分けます。東大教育学部卒の代表・黒田清友が全国オンラインで1対1添削します。",
        "lead": "鹿児島大学の二次英語は、基礎〜標準レベルの英語力を丁寧に記述答案へ落とし込む力が問われます。黒田塾では鹿児島・九州エリアから移動ゼロで1対1指導を受けられます。",
        "points": [
            ("長文読解の精読力と和訳・説明問題の精度", "構文と文脈の両面から根拠を確認し、部分点を取りこぼさない答案作成を徹底します。"),
            ("英作文（和文英訳・自由英作文）の減点ゼロ訓練", "日本語を英語にしやすい形へ噛み砕く手順を身につけ、添削で文法ミスを潰します。"),
            ("医学部・法文学部など学部別の共テ＋二次設計", "共通テストの得点率目標と二次英語の必要点数を整理し、週次計画で伴走します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("鹿児島大学医学部志望ですが英語・数学に対応していますか？", "はい、英語・数学・面接等に対応しています（大学二次試験の理科は対象外）。"),
            ("地方在住で近くに個別指導塾がないのですが大丈夫ですか？", "はい、全国47都道府県オンライン個別指導で、代表の黒田が直接授業・添削・計画管理を行います。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "ryukyu-eigo",
        "univ": "琉球大学",
        "univ_hub": "/specialty/ryukyu/",
        "title": "琉球大学の英語対策｜長文読解・和訳・英作文の記述攻略｜黒田塾",
        "h1": "琉球大学の英語対策｜標準長文の精読と英作文添削で合格点を取る手順",
        "desc": "琉球大学の二次英語は長文読解と記述・英作文が軸の標準良問です。医学部から人文社会・国際地域創造学部まで、代表・黒田清友がオンラインで1対1添削します。",
        "lead": "琉球大学の二次英語は、基本構文と語彙を確実に押さえ、長文読解と英作文で取りこぼしを防ぐことが合格への近道です。",
        "points": [
            ("標準長文の精読と設問根拠の確認", "段落ごとの要点を正確に把握し、和訳・内容説明で減点されない答案を作ります。"),
            ("英作文の基本構文徹底と添削フィードバック", "頻出の文法・語法ミスをチェックリスト化し、毎回1答案ごとに精度を高めます。"),
            ("沖縄から移動ゼロで全国水準の記述添削を継続", "共通テスト対策と二次記述対策をオンラインで一貫管理します（大学二次試験の理科は対象外）。"),
        ],
        "faqs": [
            ("琉球大学医学部志望ですが英語と数学を見てもらえますか？", "はい、英語・数学・面接等に対応しています（大学二次試験の理科は対象外）。"),
            ("無料相談はLINEから予約できますか？", "はい、公式LINE（@670gzfpd）から45分無料面談（0円）をご予約いただけます。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "shiga-sugaku",
        "univ": "滋賀大学",
        "univ_hub": "/specialty/shiga-daigaku/",
        "title": "滋賀大学の数学対策｜データサイエンス・経済学部の記述数学攻略｜黒田塾",
        "h1": "滋賀大学の数学対策｜データサイエンス・経済学部で差がつく確率・微積・数列攻略",
        "desc": "滋賀大学の二次数学（データサイエンス学部・経済学部等）は標準〜やや応用の記述問題で、確率・微積・数列・ベクトルの完答力が合否を分けます。代表・黒田清友が1対1添削します。",
        "lead": "滋賀大学はデータサイエンス学部・経済学部を中心に数学の配点・重要度が高く、標準良問を論理の飛躍なく書き切る力が合否に直結します。",
        "points": [
            ("データサイエンス・経済学部の頻出分野を徹底強化", "確率・統計的思考・微積・数列・ベクトルなど頻出単元を網羅系問題集＋滋賀大過去問で仕上げます。"),
            ("記述答案の論理構成と部分点確保", "途中式や場合分けの根拠を採点者に伝わる形で書く作法を、1答案ごとの添削で定着させます。"),
            ("共通テスト数学（IA・IIBC）と二次記述の連動設計", "共通テストのスピード処理と二次記述の論証力を並行して伸ばす週間計画を設計します。"),
        ],
        "faqs": [
            ("滋賀大学データサイエンス学部の数学と情報I対策も相談できますか？", "はい、二次数学の記述添削と共通テスト数学・情報I・英語等の学習計画管理に対応しています。"),
            ("文系からデータサイエンス学部を目指す場合も対応できますか？", "はい、現在の定着度に合わせて基礎から段階的に計画を設計します。"),
            ("料金や入塾金を教えてください。", "入塾金0円・季節講習別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
]

PARENT_LINK_MAP = {
    "/specialty/osaka-kouritsu/": [
        ("/specialty/osaka-kouritsu-eigo/", "大阪公立大学の英語対策"),
        ("/specialty/osaka-kouritsu-kokugo/", "大阪公立大学の国語対策"),
        ("/specialty/osaka-kouritsu-sugaku/", "大阪公立大学の数学対策"),
    ],
    "/specialty/tokyo-gaigo/": [
        ("/specialty/tokyo-gaigo-eigo/", "東京外国語大学の英語対策"),
        ("/specialty/tokyo-gaigo-sekaishi/", "東京外国語大学の世界史対策"),
    ],
    "/specialty/ochanomizu/": [
        ("/specialty/ochanomizu-eigo/", "お茶の水女子大学の英語対策"),
        ("/specialty/ochanomizu-kokugo/", "お茶の水女子大学の国語対策"),
        ("/specialty/ochanomizu-sugaku/", "お茶の水女子大学の数学対策"),
    ],
    "/specialty/saitama/": [("/specialty/saitama-eigo/", "埼玉大学の英語対策")],
    "/specialty/niigata-daigaku/": [("/specialty/niigata-eigo/", "新潟大学の英語対策")],
    "/specialty/shizuoka-daigaku/": [("/specialty/shizuoka-eigo/", "静岡大学の英語対策")],
    "/specialty/shinshu/": [("/specialty/shinshu-eigo/", "信州大学の英語対策")],
    "/specialty/nagasaki-daigaku/": [("/specialty/nagasaki-eigo/", "長崎大学の英語対策")],
    "/specialty/kagoshima-daigaku/": [("/specialty/kagoshima-eigo/", "鹿児島大学の英語対策")],
    "/specialty/ryukyu/": [("/specialty/ryukyu-eigo/", "琉球大学の英語対策")],
    "/specialty/shiga-daigaku/": [("/specialty/shiga-sugaku/", "滋賀大学の数学対策")],
}


def load_template_parts():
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
    return css_links, header_html, footer_html, core_nodes


def render_page(url_path: str, title: str, h1: str, desc: str, lead: str, crumbs: list, sections_html: str, faqs: list, line_msg: str, tpl_parts) -> str:
    css_links, header_html, footer_html, core_nodes = tpl_parts
    full_url = f"https://kurodaschool.jp{url_path}"
    crumb_items = [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": f"https://kurodaschool.jp{u}"}
        for i, (name, u) in enumerate(crumbs)
    ]
    graph = list(core_nodes) + [
        {"@type": "BreadcrumbList", "@id": f"{full_url}#breadcrumb", "itemListElement": crumb_items},
        {
            "@type": "Article",
            "@id": f"{full_url}#article",
            "headline": h1,
            "description": desc,
            "url": full_url,
            "datePublished": TODAY,
            "dateModified": TODAY,
            "author": {"@id": "https://kurodaschool.jp/#teacher"},
            "publisher": {"@id": "https://kurodaschool.jp/#organization"},
        },
        {
            "@type": "FAQPage",
            "@id": f"{full_url}#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        },
    ]
    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    crumb_nav = " &rsaquo; ".join(
        f'<a href="{u}">{name}</a>' if i < len(crumbs) - 1 else f"<span>{name}</span>"
        for i, (name, u) in enumerate(crumbs)
    )
    faq_html = "".join(
        f'<details style="margin:.6rem 0;padding:.75rem 1rem;border:1px solid #e2e8f0;border-radius:8px;background:#fff;">'
        f'<summary style="font-weight:700;cursor:pointer;">{q}</summary>'
        f'<p style="margin:.5rem 0 0;">{a}</p></details>'
        for q, a in faqs
    )
    line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
    return (
        f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{title}</title>"
        f'<meta name="description" content="{desc}">'
        f'<link rel="canonical" href="{full_url}">'
        f'<meta property="og:title" content="{title}">'
        f'<meta property="og:description" content="{desc}">'
        f'<meta property="og:url" content="{full_url}">'
        f'<meta property="og:type" content="article">'
        f'<meta property="og:site_name" content="黒田塾"><meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1"><meta property="og:image" content="https://kurodaschool.jp/og/university-exam.png"><meta name="twitter:card" content="summary_large_image"><meta name="last-modified" content="2026-12-27">'
        f"{css_links}"
        f"{GA4_SNIPPET}"
        f'<script type="application/ld+json">{ld_json}</script>'
        f"</head><body>{header_html}<main class=\"wrap\" style=\"max-width:860px;margin:0 auto;padding:1.5rem 1rem 3rem;\">"
        f'<nav aria-label="パンくずリスト" style="font-size:.85rem;color:#64748b;margin-bottom:1rem;">{crumb_nav}</nav>'
        f"<h1>{h1}</h1>"
        f'<p style="font-size:1.02rem;line-height:1.8;margin:1rem 0 1.5rem;">{lead}</p>'
        f"{sections_html}"
        f'<section style="margin:2rem 0;"><h2>よくある質問</h2>{faq_html}</section>'
        f'<section class="card" data-gemini-step="22" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
        f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">45分無料相談・学習計画づくり（公式LINE）</h2>'
        f'<p style="margin:0 0 .8rem;">現在の状況や志望校に合わせて、東大教育学部卒の代表・黒田清友が1対1で学習方針を整理します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
        f'<p style="margin:0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
        f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
        f"</section></main>{footer_html}</body></html>"
    )


def step22a_create_manabinaoshi_hub(tpl_parts) -> int:
    out_dir = ROOT / "manabinaoshi"
    out_fp = out_dir / "index.html"
    if out_fp.exists():
        return 0
    out_dir.mkdir(parents=True, exist_ok=True)
    sections_html = """
<section style="margin:1.75rem 0;">
  <h2>目的別：学び直し・社会人・再受験・高卒認定ガイド</h2>
  <p>ブランクの長さや目標（基礎のやり直し・高卒認定・大学再受験・資格や英語の土台づくり）に合わせて、今の自分に近いガイドから読み進められます。</p>
  <ul style="line-height:1.9;">
    <li><a href="/study-guides/manabinaoshi-bunkei-hajimekata/">大人の学び直しの始め方（文系・基礎から）</a></li>
    <li><a href="/study-guides/manabinaoshi-chugaku-eigo/">中学英語からの学び直しロードマップ</a></li>
    <li><a href="/study-guides/manabinaoshi-chugaku-sugaku/">中学数学からの学び直しロードマップ</a></li>
    <li><a href="/study-guides/otona-eigo-manabinaoshi/">大人の英語学び直しガイド</a></li>
    <li><a href="/study-guides/otona-sugaku-manabinaoshi/">大人の数学学び直しガイド</a></li>
    <li><a href="/study-guides/manabinaoshi-kokugo/">国語の学び直しガイド</a></li>
    <li><a href="/study-guides/manabinaoshi-shakai/">社会科の学び直しガイド</a></li>
    <li><a href="/study-guides/manabinaoshi-rika-kiso/">理科基礎の学び直しガイド</a></li>
    <li><a href="/study-guides/manabinaoshi-mokuhyo-settei/">学び直しの目標設定と継続のコツ</a></li>
    <li><a href="/study-guides/manabinaoshi-juku/">大人の学び直しに合う個別指導塾の選び方</a></li>
  </ul>
</section>
<section style="margin:1.75rem 0;">
  <h2>社会人受験・大学再受験・高卒認定・不登校からの再開</h2>
  <ul style="line-height:1.9;">
    <li><a href="/juku/shakaijin/">社会人向け個別指導塾ガイド</a> / <a href="/online-juku/shakaijin/">社会人向けオンライン塾</a></li>
    <li><a href="/specialty/saijuken/">大学再受験対策ハブ</a> / <a href="/saijuken-schedule/">仕事・家事と両立する再受験スケジュール</a></li>
    <li><a href="/kousotsu-nintei/">高卒認定試験対策ハブ（科目免除・勉強法・大学受験）</a></li>
    <li><a href="/futoko/">不登校からの学習支援・受験再開ガイド</a></li>
    <li><a href="/tools/benkyo-keikaku/">無料・勉強計画自動生成ツール</a> / <a href="/daigaku-juken/sankosho-route/level-betsu/">レベル別 参考書ルート一覧</a></li>
  </ul>
</section>
<section style="margin:1.75rem 0;">
  <h2>黒田塾の学び直し・再受験サポートの特徴</h2>
  <p>黒田塾は「大手より、親身に寄り添う個人塾」として、代表の黒田清友（東京大学教育学部卒）が計画設計から授業・添削まで一貫して担当します。全国47都道府県オンライン対応（東京都内は対面も応相談）、入塾金0円・季節講習の別建て費用なしで、面談のみ月20,000円（30分×4）から無理のないペースで始められます。</p>
  <p style="font-size:.9rem;color:#475569;">対応科目：英語・数学（算数）・国語・社会・小論文・面接、および中学受験・高校受験・大学受験基礎科目の理科（大学二次試験の理科は対象外）。</p>
</section>
"""
    faqs = [
        ("中学レベルからブランクがあっても学び直しできますか？", "はい、中学英語・中学数学の基礎から現状に合わせて教材とペースを設計します。"),
        ("仕事をしながら週1回や面談のみでも続けられますか？", "はい、面談のみ月20,000円（30分×4）や授業のみ週1回月40,000円など、生活リズムに合わせて選べます。"),
        ("高卒認定から大学受験まで一貫して相談できますか？", "はい、高卒認定試験の科目計画から共通テスト・大学受験対策まで一貫してサポートします（大学二次試験の理科は対象外）。"),
    ]
    html = render_page(
        "/manabinaoshi/",
        "大人の学び直し・社会人再受験・高卒認定の個別指導ハブ｜黒田塾",
        "大人の学び直し・社会人再受験・高卒認定 総合ガイド",
        "中学英語・数学のやり直しから高卒認定・社会人入試・大学再受験まで、東大教育学部卒の代表・黒田清友が1対1で学習計画と指導を行うオンライン個別指導ガイドです。",
        "「何から手をつければいいかわからない」「仕事や家事と両立しながら基礎からやり直したい」という社会人・再受験生・学び直し希望者向けに、科目別の手順と関連ガイドをまとめました。",
        [("黒田塾", "/"), ("学び直し・社会人再受験", "/manabinaoshi/")],
        sections_html,
        faqs,
        "「大人の学び直し・社会人再受験ガイド」を読みました。現在の状況から始め方について45分無料相談を希望します。",
        tpl_parts,
    )
    out_fp.write_text(html, encoding="utf-8")
    return 1


def step22b_create_14_univ_pages(tpl_parts) -> int:
    created = 0
    for spec in NEW_UNIV_PAGES:
        out_dir = SPEC / spec["slug"]
        out_fp = out_dir / "index.html"
        if out_fp.exists():
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        points_html = "".join(
            f'<div style="margin:1rem 0;padding:1rem;border-left:4px solid #0f172a;background:#f8fafc;">'
            f'<h3 style="margin:0 0 .4rem;font-size:1.05rem;">{pt_t}</h3>'
            f'<p style="margin:0;line-height:1.75;">{pt_b}</p></div>'
            for pt_t, pt_b in spec["points"]
        )
        sections_html = (
            f'<section style="margin:1.75rem 0;"><h2>{spec["univ"]}合格に向けた3つの重点ポイント</h2>{points_html}</section>'
            f'<section style="margin:1.75rem 0;"><h2>関連ガイド・無料ツール</h2>'
            f'<ul style="line-height:1.9;">'
            f'<li><a href="{spec["univ_hub"]}">{spec["univ"]}の受験対策ハブに戻る</a></li>'
            f'<li><a href="/kokuritsu-koryaku/">国公立二次試験・記述対策ハブ</a></li>'
            f'<li><a href="/kyotsu/">共通テスト全12科目対策ハブ</a></li>'
            f'<li><a href="/data/kyotsu-heikinten/">共通テスト平均点・目標点データ</a></li>'
            f'<li><a href="/tools/benkyo-keikaku/">無料・志望校別 勉強計画自動生成ツール</a></li>'
            f'<li><a href="/daigaku-juken/sankosho-route/level-betsu/">レベル別 参考書ルート一覧</a></li>'
            f'</ul></section>'
        )
        html = render_page(
            f'/specialty/{spec["slug"]}/',
            spec["title"],
            spec["h1"],
            spec["desc"],
            spec["lead"],
            [("黒田塾", "/"), ("志望校別対策", "/specialty/"), (spec["univ"], spec["univ_hub"]), (spec["h1"].split("｜")[0], f'/specialty/{spec["slug"]}/')],
            sections_html,
            spec["faqs"],
            f'「{spec["h1"].split("｜")[0]}」を読みました。{spec["univ"]}の対策方針について45分無料相談を希望します。',
            tpl_parts,
        )
        out_fp.write_text(html, encoding="utf-8")
        created += 1
    return created


def inject_before_main_end(fp: pathlib.Path, marker: str, block_html: str) -> bool:
    if not fp.is_file():
        return False
    html = fp.read_text(encoding="utf-8")
    if marker in html:
        return False
    idx = html.rfind("</main>")
    if idx == -1:
        return False
    fp.write_text(html[:idx] + block_html + html[idx:], encoding="utf-8")
    return True


def step22c_wire_parent_univ_hubs() -> int:
    updated = 0
    for hub_url, links in PARENT_LINK_MAP.items():
        fp = ROOT / hub_url.strip("/") / "index.html"
        items = "".join(f'<li><a href="{u}">{lbl}</a></li>' for u, lbl in links)
        block = (
            '\n<!-- gemini-step22-univ:start -->\n'
            '<section class="card" data-gemini-step="22-univ" style="margin:1.75rem 0;padding:1.15rem;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc;">'
            '<h2 style="font-size:1.1rem;margin:0 0 .5rem;">二次試験 科目別対策ページ</h2>'
            f'<ul style="margin:0;padding-left:1.2rem;line-height:1.85;">{items}</ul>'
            '</section>\n<!-- gemini-step22-univ:end -->\n'
        )
        if inject_before_main_end(fp, "<!-- gemini-step22-univ:start -->", block):
            updated += 1
    return updated


def step22d_wire_futoko_and_manabinaoshi_clusters() -> tuple:
    # 1. Futoko pillar (/futoko/) -> all spoke pages
    futoko_spokes = [
        ("/online-juku/futoko/", "不登校向けオンライン個別指導ガイド"),
        ("/koko-juken/futoko/", "不登校からの高校受験対策"),
        ("/kousotsu-nintei/futoko-kousotsu/", "不登校から高卒認定試験を目指す手順"),
        ("/study-guides/futoko-benkyo-saikai/", "不登校からの勉強再開ステップ"),
        ("/study-guides/futoko-shogakusei-benkyo/", "不登校の小学生の勉強の進め方"),
        ("/study-guides/futoko-chugakusei-benkyo/", "不登校の中学生の勉強・内申対策"),
        ("/study-guides/futoko-koukosei-benkyo/", "不登校の高校生の学習・進路設計"),
        ("/study-guides/futoko-daigaku-juken/", "不登校から大学受験を目指すロードマップ"),
        ("/study-guides/futoko-kousotsu-nintei-daigaku/", "高卒認定から大学進学までの流れ"),
        ("/study-guides/futoko-juku-erabi/", "不登校でも続けやすい塾の選び方"),
        ("/study-guides/futoko-oya-benkyo-kakawari/", "保護者の声かけと学習サポートの距離感"),
        ("/study-guides/futoko-shusseki-atsukai/", "ICT・自宅学習の出席扱い制度の確認先"),
        ("/manabinaoshi/", "大人の学び直し・高卒認定・再受験総合ハブ"),
    ]
    futoko_links_html = "".join(
        f'<li><a href="{u}">{lbl}</a></li>'
        for u, lbl in futoko_spokes
        if (ROOT / u.strip("/") / "index.html").is_file()
    )
    futoko_hub_block = (
        '\n<!-- gemini-step22-futoko-hub:start -->\n'
        '<section class="card" data-gemini-step="22-futoko" style="margin:2rem 0;padding:1.25rem;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc;">'
        '<h2 style="font-size:1.15rem;margin:0 0 .5rem;">学年・進路別：不登校からの学習支援ガイド一覧</h2>'
        '<p style="margin:0 0 .75rem;">黒田塾は医療・診断・療育ではなく、学習支援・個別指導の範囲で一人ひとりのペースに合わせた勉強計画を一緒に設計します（小中高生の無料面談は保護者同席）。</p>'
        f'<ul style="margin:0;padding-left:1.2rem;line-height:1.85;">{futoko_links_html}</ul>'
        '</section>\n<!-- gemini-step22-futoko-hub:end -->\n'
    )
    futoko_updated = 0
    if inject_before_main_end(ROOT / "futoko/index.html", "<!-- gemini-step22-futoko-hub:start -->", futoko_hub_block):
        futoko_updated += 1

    # Reciprocal links on all futoko spoke pages
    for root, _, files in os.walk(ROOT):
        if "index.html" not in files:
            continue
        rel = os.path.relpath(root, ROOT).replace(os.sep, "/")
        if rel == "futoko" or "futoko" not in rel:
            continue
        fp = pathlib.Path(root) / "index.html"
        block = (
            '\n<!-- gemini-step22-futoko-spoke:start -->\n'
            '<p data-gemini-step="22-futoko-spoke" style="margin:1.25rem 0;padding:.85rem 1rem;border-left:4px solid #334155;background:#f8fafc;font-size:.95rem;">'
            '関連ハブ：<a href="/futoko/">不登校からの学習支援・受験再開ガイド（総合一覧）</a> ｜ '
            '<a href="/kousotsu-nintei/">高卒認定試験対策ハブ</a> ｜ '
            '<a href="/manabinaoshi/">学び直し・再受験総合ハブ</a>'
            '</p>\n<!-- gemini-step22-futoko-spoke:end -->\n'
        )
        if inject_before_main_end(fp, "<!-- gemini-step22-futoko-spoke:start -->", block):
            futoko_updated += 1

    # 2. Reciprocal links on all manabinaoshi / shakaijin / saijuken / kousotsu-nintei pages -> /manabinaoshi/
    manabi_updated = 0
    for root, _, files in os.walk(ROOT):
        if "index.html" not in files:
            continue
        rel = os.path.relpath(root, ROOT).replace(os.sep, "/")
        if rel == "manabinaoshi":
            continue
        if any(k in rel for k in ("manabinaoshi", "shakaijin", "saijuken", "kousotsu-nintei")):
            fp = pathlib.Path(root) / "index.html"
            block = (
                '\n<!-- gemini-step22-manabi:start -->\n'
                '<p data-gemini-step="22-manabi" style="margin:1.25rem 0;padding:.85rem 1rem;border-left:4px solid #334155;background:#f8fafc;font-size:.95rem;">'
                '関連ハブ：<a href="/manabinaoshi/">大人の学び直し・社会人再受験・高卒認定 総合ハブ</a> ｜ '
                '<a href="/kousotsu-nintei/">高卒認定対策</a> ｜ '
                '<a href="/specialty/saijuken/">大学再受験対策</a> ｜ '
                '<a href="/futoko/">不登校からの学習再開</a>'
                '</p>\n<!-- gemini-step22-manabi:end -->\n'
            )
            if inject_before_main_end(fp, "<!-- gemini-step22-manabi:start -->", block):
                manabi_updated += 1

    return futoko_updated, manabi_updated


def main():
    tpl_parts = load_template_parts()
    c_manabi = step22a_create_manabinaoshi_hub(tpl_parts)
    c_univ = step22b_create_14_univ_pages(tpl_parts)
    u_parent = step22c_wire_parent_univ_hubs()
    u_futoko, u_manabi = step22d_wire_futoko_and_manabinaoshi_clusters()
    print(
        f"Step 22 complete: manabinaoshi_hub_created={c_manabi}, univ_pages_created={c_univ}, "
        f"parent_hubs_wired={u_parent}, futoko_cluster_wired={u_futoko}, manabinaoshi_cluster_wired={u_manabi}"
    )


if __name__ == "__main__":
    main()
