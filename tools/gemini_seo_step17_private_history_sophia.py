#!/usr/bin/env python3
"""Step 17 (上智・東京理科大・学習院 ＋ MARCH・関関同立の日本史/世界史 計14ページ新設＆成成明学含む56ページ統合, idempotent):
- 17-A: Create 14 missing high-demand private-university subject pages:
        - 上智/理科大/学習院 (4): sophia-eigo, tokyo-rika-eigo, tokyo-rika-sugaku, gakushuin-eigo
        - MARCH 日本史/世界史 (6): meiji-nihonshi, meiji-sekaishi, aoyama-gakuin-nihonshi,
                                   chuo-nihonshi, hosei-nihonshi, rikkyo-nihonshi
        - 関関同立 日本史/世界史 (4): doshisha-nihonshi, doshisha-sekaishi,
                                      ritsumeikan-nihonshi, kansai-nihonshi
- 17-B: Wire ALL unwired pages across 上智・東京理科大・学習院・成蹊・成城・獨協・國學院・武蔵
        (56 pages) + inject links from parent university hubs to the 14 newly created pages.
"""
import json
import pathlib
import re
import urllib.parse

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

NEW_PAGES = [
    # --- 上智・東京理科大・学習院 (4) ---
    {
        "slug": "sophia-eigo",
        "univ": "上智大学",
        "univ_hub": "/specialty/sophia/",
        "group_hub": "/online-juku/sokei/",
        "group_label": "早慶・難関私大対策",
        "title": "上智大学の英語対策｜TEAP利用・共通テスト併用・学部学科試験の攻略｜黒田塾",
        "h1": "上智大学の英語対策｜TEAPスコア戦略と学部別英語・総合問題の仕上げ方",
        "desc": "上智大学の入試はTEAPスコア利用方式・共通テスト併用方式・学部学科試験（英語長文・記述含む）の組み合わせが合否を分けます。東大教育学部卒の代表・黒田清友が1対1で対策します。",
        "lead": "上智大学はTEAP・英検などの外部英語試験と共通テスト・学部学科試験をどう組み合わせるかで合格率が大きく変わります。黒田塾では志望学科の配点から逆算し、4技能対策と読解・記述を1対1で固めます。",
        "points": [
            ("TEAP・外部英語試験の目標スコア設計と4技能対策", "リーディング・リスニングだけでなくライティング・スピーキングの型を添削で仕上げ、本番前に基準スコアを安定確保します。"),
            ("共通テスト併用方式に向けた英語・国語・地歴の配点最適化", "共通テストの得点率と独自試験（小論文・総合問題）の配点バランスを確認し、最短で合格点へ届く週次計画を組みます。"),
            ("外国語学部・国際教養学部などの独自英語・記述添削", "高難度の長文読解や要約・英作文が課される学科では、1答案ごとの添削で減点要因を潰します。"),
        ],
        "faqs": [
            ("上智大学はTEAP利用と共通テスト併用のどちらを優先すべきですか？", "志望学科の配点と現在の英語4技能スコアによって最適解が変わります。45分の無料面談で併願方式まで一緒に整理します。"),
            ("上智の学部学科試験（小論文・総合問題）の添削も対応していますか？", "はい、英語・小論文・総合問題・国語・社会まで代表の黒田が1対1で添削します（/specialty/sophia-shoronbun/も参照）。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "tokyo-rika-eigo",
        "univ": "東京理科大学",
        "univ_hub": "/specialty/tokyo-rika/",
        "group_hub": "/online-juku/sokei/",
        "group_label": "難関理系・早慶併願対策",
        "title": "東京理科大学の英語対策｜長文読解・理系語彙の60〜90分スピード攻略｜黒田塾",
        "h1": "東京理科大学の英語対策｜学部別の試験時間と長文・文法で安定得点する手順",
        "desc": "東京理科大学の英語は長文語数が多く、理系受験生が数学・理科に時間を取られがちな中で英語を安定得点源にできるかが合否を分けます。東大教育学部卒の代表・黒田清友が1対1で指導します。",
        "lead": "東京理科大学の英語は学部・方式により60〜90分で長文読解中心の分量が多い試験です。黒田塾では数学と両立できる最小負荷の英語計画を組み、長文の速読精読を仕上げます（大学二次試験の理科は対象外）。",
        "points": [
            ("理系受験生向けの「毎日30〜45分」で伸びる語彙・長文設計", "数学の演習時間を圧迫せず、単語・構文・長文精読を毎日固定ルーティン化して英語のブレをなくします。"),
            ("学部別の形式（マーク中心・一部記述）に合わせた過去問演習", "理工・工・先進工・理・薬・経営など志望学部の時間と設問形式を確認し、時間切れを防ぐ解答順を固定します。"),
            ("早慶理工・国公立理系併願との共通化", "早慶理工や東京科学大・旧帝大理系と併願する受験生向けに、共通する英文解釈と大学別の差分を整理して進めます。"),
        ],
        "faqs": [
            ("東京理科大学の理科（物理・化学）も指導してもらえますか？", "黒田塾は英語・数学・国語・社会・小論文・面接と大学受験基礎理科まで対応しており、大学二次・個別試験レベルの理科は対象外です。英語と数学に特化して1対1で仕上げます。"),
            ("英語が苦手で数学頼みになっていますが間に合いますか？", "単語と基本構文を絞り込んで長文演習へ早期移行すれば、理系受験生でも十分に合格ラインへ乗せられます。"),
            ("無料相談から始められますか？", "はい、45分の無料面談（0円）や体験授業（60分3,000円）から気軽に試せます。"),
        ],
    },
    {
        "slug": "tokyo-rika-sugaku",
        "univ": "東京理科大学",
        "univ_hub": "/specialty/tokyo-rika/",
        "group_hub": "/online-juku/sokei/",
        "group_label": "難関理系・早慶併願対策",
        "title": "東京理科大学の数学対策｜数Ⅲ微積・計算スピードと記述・マーク攻略｜黒田塾",
        "h1": "東京理科大学の数学対策｜80〜100分で数Ⅲ微積・確率・数列を解き切る戦略",
        "desc": "東京理科大学の数学は数Ⅲ微積を中心とした計算量と処理スピードが勝負です。マーク式・記述式それぞれの失点原因を、東大教育学部卒の代表・黒田清友が1対1で添削・指導します。",
        "lead": "東京理科大学の数学は、標準〜やや難の典型問題を高い計算スピードと正確さで処理する力が問われます。黒田塾では計算ミスのパターン分析と記述答案の添削を1対1で行います（大学二次試験の理科は対象外）。",
        "points": [
            ("数Ⅲ微積・極限・複素数平面の計算スピード強化", "理科大数学で時間切れになる最大の原因は数Ⅲの計算速度です。置換積分・部分積分・グラフ概形の定型処理を週次で反復します。"),
            ("マーク式（穴埋め）特有の誘導読み取りと検算術", "マーク式の大問では途中ミス1つで後半が全滅します。具体値代入や極限チェックで途中計算を検証する習慣を定着させます。"),
            ("記述大問の部分点確保と過去問10年分の解き直し", "記述問題がある学部では論理の飛躍を添削で潰し、初見で手が止まった問題を1週間後に白紙から再現できるまで管理します。"),
        ],
        "faqs": [
            ("東京理科大のB方式・A方式・S方式の違いも相談できますか？", "はい、志望学部の方式ごとの科目・配点差を確認し、最も合格可能性が高い併願設計を45分の無料面談で整理します。"),
            ("物理や化学も一緒に見てもらえますか？", "大学入試の二次・個別試験レベルの理科は指導対象外のため、数学と英語の得点力を引き上げる形で1対1指導を行います。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "gakushuin-eigo",
        "univ": "学習院大学",
        "univ_hub": "/specialty/gakushuin/",
        "group_hub": "/online-juku/march/",
        "group_label": "GMARCH・難関私大対策",
        "title": "学習院大学の英語対策｜長文・文法・和訳・英作文の90分記述攻略｜黒田塾",
        "h1": "学習院大学の英語対策｜90分で長文読解・文法・記述設問を安定得点する手順",
        "desc": "学習院大学の英語（90分）は標準的な長文読解・文法・会話に加えて、和訳や英作文などの記述設問が出題されます。東大教育学部卒の代表・黒田清友が記述答案まで1対1で添削します。",
        "lead": "学習院大学の英語は奇問が少なく、標準的な語彙・文法・英文解釈を土台に、和訳や英作文の記述を丁寧に書き切れる受験生が確実に合格します。黒田塾では記述添削と過去問復習を1対1で固めます。",
        "points": [
            ("文法・語法・会話文の知識パートで満点近くを取る", "標準レベルの文法問題集1冊を穴なく仕上げ、知識系大問を短時間で処理して長文・記述へ時間を残します。"),
            ("下線部和訳・英作文の記述設問を添削で仕上げる", "学習院の記述は減点法で差がつきやすいため、構文要素の抜けや基本文法ミスを1答案ごとに添削で潰します。"),
            ("MARCH併願との両立と学部別配点の確認", "GMARCH併願の中で学習院の過去問演習をいつ何年分入れるか、英語・国語・社会のバランスを週次計画で管理します。"),
        ],
        "faqs": [
            ("学習院大学の英語はMARCH他大学と比べて特徴はありますか？", "標準的で素直な良問が多く、記述設問（和訳・英作文など）の正確さが合否を分けやすいのが特徴です。"),
            ("単発添削や無料相談だけでも利用できますか？", "はい、45分の無料面談（0円）・単発添削（1答案3,000円）・体験授業（60分3,000円）から試せます。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    # --- MARCH 日本史・世界史 (6) ---
    {
        "slug": "meiji-nihonshi",
        "univ": "明治大学",
        "univ_hub": "/specialty/meiji/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "明治大学の日本史対策｜史料・文化史・漢字記述の60分攻略法｜黒田塾",
        "h1": "明治大学の日本史対策｜学部別の出題傾向と史料・記述用語の仕上げ方",
        "desc": "明治大学の日本史（60分）は近現代史・文化史・史料問題に加え、用語の漢字記述が求められる学部が多いのが特徴です。東大教育学部卒の代表・黒田清友が1対1で暗記計画と過去問復習を管理します。",
        "lead": "明治大学の日本史は教科書レベルの通史をベースに、史料読み取り・文化史・漢字記述の正確さが問われます。黒田塾では通史の抜けを週次テストで潰し、学部別の過去問傾向へ仕上げます。",
        "points": [
            ("近現代史・戦後史まで遅れずに通史を1周させる", "明治は近現代史の出題比率が高い学部が多く、江戸までで止まると失点します。夏〜秋初めに通史1周を終える逆算計画を組みます。"),
            ("用語の漢字記述と史料キーワードの定着", "マーク式だけでなく記述で書かせる学部もあるため、頻出人名・制度名・条約名は書いて確認する復習を徹底します。"),
            ("文化史・テーマ史（外交・土地制度・経済史）の横断整理", "時代をまたぐテーマ史をノート1枚に整理し、正誤問題のひっかけ選択肢を見抜く力を養います。"),
        ],
        "faqs": [
            ("明治の日本史で細かい用語集まで覚える必要はありますか？", "難問奇問を追うより、教科書・一問一答の標準〜頻出レベルと過去問の史料・正誤を確実に取る方が合格点に直結します。"),
            ("英語・国語とセットで日本史も指導してもらえますか？", "はい、3科目すべての時間配分と週次復習を一貫して1対1で管理します。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "meiji-sekaishi",
        "univ": "明治大学",
        "univ_hub": "/specialty/meiji/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "明治大学の世界史対策｜地域史・現代史・用語記述の60分攻略法｜黒田塾",
        "h1": "明治大学の世界史対策｜通史・地域横断テーマと用語記述の仕上げ方",
        "desc": "明治大学の世界史（60分）は欧米・中国史に加えてイスラーム・東南アジア・現代史まで幅広く出題され、用語記述の正確さが合否を分けます。東大教育学部卒の代表・黒田清友が1対1で管理します。",
        "lead": "明治大学の世界史は幅広い地域・時代からバランスよく出題され、マークと用語記述の両方で正確さが試されます。黒田塾ではタテ（各国史）とヨコ（同時代史）を整理した週次計画で得点源に変えます。",
        "points": [
            ("中国史・欧米史の軸＋手薄になりやすい地域史の補強", "イスラーム史・インド史・東南アジア史・ラテンアメリカ史の抜けを週次テストでチェックし、苦手地域をなくします。"),
            ("カタカナ用語の記述精度と年号・因果関係の整理", "記述設問でのスペル・表記ミスを防ぎつつ、出来事の前後関係（年代整序）を因果で覚える復習を定着させます。"),
            ("学部別の過去問演習で60分の処理速度を完成", "法・商・政経・文など志望学部の過去問を5〜8年分解き、正誤問題の出題パターンを体に染み込ませます。"),
        ],
        "faqs": [
            ("世界史の通史がまだ終わっていませんが明治に間に合いますか？", "受験日から逆算して週ごとの範囲を明確に割り振れば、残り期間に合わせた最短ルートで通史と過去問を間に合わせられます。"),
            ("45分の無料相談では何を確認できますか？", "現在の世界史の進度と英語・国語のバランスを見て、本番までの参考書ルートと週次計画を具体化します。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "aoyama-gakuin-nihonshi",
        "univ": "青山学院大学",
        "univ_hub": "/specialty/aoyama-gakuin/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "青山学院大学の日本史対策｜全学部日程と共テ併用・論述の攻略法｜黒田塾",
        "h1": "青山学院大学の日本史対策｜方式別の出題形式と通史・史料の仕上げ方",
        "desc": "青山学院大学の日本史は全学部日程の独自問題と個別学部の共通テスト併用・論述問題で対策が異なります。東大教育学部卒の代表・黒田清友が志望方式に合わせて1対1で指導します。",
        "lead": "青山学院大学の日本史は、全学部日程のスピード勝負の独自問題と、個別学部の共通テスト利用・論述対策を整理して進めることが重要です。黒田塾では方式別に最短ルートを設計します。",
        "points": [
            ("全学部日程（60分）の標準知識・史料の即答化", "教科書レベルの通史と頻出史料を確実に得点できるよう、週次テストで知識の抜けを潰します。"),
            ("共通テスト併用方式に向けた資料・グラフ・歴史総合対策", "共通テスト日本史特有の複数史料読み取りと歴史総合の範囲を早期から組み込み、共テ8〜9割を狙います。"),
            ("論述が課される方式の答案添削", "学部独自で日本史の記述・論述がある場合は、設問条件に沿った要素構成を1対1の添削で仕上げます。"),
        ],
        "faqs": [
            ("青学は全学部日程と個別学部のどちらで日本史を使うべきですか？", "英語や国語の得点状況によって有利な方式が変わります。45分の無料面談で最適な受験方式を一緒に整理します。"),
            ("共通テスト日本史と私大日本史の両立はどう進めればいいですか？", "通史の土台は共通のため、時期ごとに一問一答（私大）と史料読解（共テ）の比率を切り替える週次計画を組みます。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "chuo-nihonshi",
        "univ": "中央大学",
        "univ_hub": "/specialty/chuo/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "中央大学の日本史対策｜法・商・経済別の通史・史料・記述攻略｜黒田塾",
        "h1": "中央大学の日本史対策｜学部別の出題傾向と政治・外交・経済史の仕上げ方",
        "desc": "中央大学の日本史は法学部の政治・法制史や商・経済学部の経済史など、学部色がはっきり出るのが特徴です。東大教育学部卒の代表・黒田清友が志望学部に合わせて1対1で指導します。",
        "lead": "中央大学の日本史は教科書ベースの標準問題が中心ですが、法・商・経済・文など学部ごとの頻出分野と記述設問の有無を押さえると得点効率が一気に上がります。黒田塾では週次管理と添削で仕上げます。",
        "points": [
            ("志望学部の頻出テーマ（法制・外交・経済・文化史）を重点補強", "通史全体を固めたうえで、法学部なら政治・外交・法制史、商・経済学部なら社会経済史を過去問で重点演習します。"),
            ("用語記述と正誤問題の精度アップ", "漢字ミスや年代の勘違いを防ぐため、毎週のテストで「書いて確認」と「誤文の訂正箇所を言語化」をセットで行います。"),
            ("統一入試と学部別入試の過去問配分", "両方式の過去問を5〜8年分回して60分の時間感覚を完成させます。"),
        ],
        "faqs": [
            ("中央大学法学部の日本史は論述や細かい知識が出ますか？", "一部で記述設問や丁寧な通史理解を問う正誤が出ますが、教科書と標準一問一答を穴なく固めて過去問をやり込めば十分に高得点が狙えます。"),
            ("英語・国語と合わせた3科目の計画管理もできますか？", "はい、3科目すべての学習時間配分と復習管理を1対1で行います。"),
            ("無料相談から始められますか？", "はい、45分の無料面談（0円）で現状の模試結果から本番までの計画を整理します。"),
        ],
    },
    {
        "slug": "hosei-nihonshi",
        "univ": "法政大学",
        "univ_hub": "/specialty/hosei/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "法政大学の日本史対策｜A方式の史料・正誤・用語記述60分攻略｜黒田塾",
        "h1": "法政大学の日本史対策｜A方式の史料問題・近現代史で高得点を取る手順",
        "desc": "法政大学の日本史（A方式・60分）は史料問題・正誤問題・近現代史のバランスが問われ、教科書知識の正確な運用力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で指導します。",
        "lead": "法政大学の日本史はA方式で3科目受験の重要な得点源になります。史料と正誤問題で失点しない通史の固め方と、過去問復習の手順を黒田塾が1対1で管理します。",
        "points": [
            ("史料問題のキーワード特定と時代判別", "未見史料が出ても、文中の人名・役職・地名・制度名から時代と背景を特定する読み方を過去問で訓練します。"),
            ("近現代史と文化史の取りこぼしゼロ化", "手薄になりやすい戦後史・文化史を秋までに1周終え、正誤問題のひっかけを確実に見抜ける状態を作ります。"),
            ("MARCH併願での効率的な過去問回し", "明治・中央・法政など併願校の過去問スケジュールを整理し、日本史を安定した8割科目へ仕上げます。"),
        ],
        "faqs": [
            ("法政のT日程は2科目ですが、A方式に向けて日本史はどこまでやるべきですか？", "A方式や他MARCH併願も受ける場合は、日本史を8割安定させると合格確率が大きく上がります。併願全体の配分を無料面談で設計します。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
            ("テキスト相談だけでも大丈夫ですか？", "はい、公式LINE（@670gzfpd）でのテキスト相談のみも歓迎しています。"),
        ],
    },
    {
        "slug": "rikkyo-nihonshi",
        "univ": "立教大学",
        "univ_hub": "/specialty/rikkyo/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "立教大学の日本史対策｜英語外部利用で差がつく当日60分の攻略法｜黒田塾",
        "h1": "立教大学の日本史対策｜当日試験の日本史で高得点を安定させる手順",
        "desc": "立教大学は英語を外部検定・共テで代替する方式が多く、当日の日本史と国語の得点が合否に直結します。東大教育学部卒の代表・黒田清友が60分の過去問演習と知識定着を1対1で管理します。",
        "lead": "立教大学では英検などのスコアを揃えた受験生同士が当日の国語・日本史で競り合うため、日本史の取りこぼしゼロが合格の絶対条件になります。黒田塾では週次テストと過去問分析で8〜9割を狙います。",
        "points": [
            ("通史＋テーマ史＋史料を穴なく仕上げる", "立教の日本史は標準〜やや難の幅広い知識と史料・年代整序が出題されます。教科書の脚注や図表まで丁寧に押さえます。"),
            ("記述設問の漢字精度と正誤問題の根拠確認", "語句記述の漢字ミスをゼロにし、正誤問題は「なぜ誤りか」を口頭・メモで説明できるまで復習します。"),
            ("複数日程の過去問を活用した本番シミュレーション", "日程ごとに傾向が安定しているため、直近5〜8年分の複数日程を60分計測で演習します。"),
        ],
        "faqs": [
            ("立教志望で英検スコアは取れたので、日本史と国語に集中したいです。", "はい、科目ごとの優先配分を自在に組めるのが個人塾の強みです。日本史・国語に絞った週次計画にも対応します。"),
            ("単発相談や体験授業だけでも利用できますか？", "はい、45分の無料面談（0円）・体験授業（60分3,000円）から気軽に試せます。"),
            ("料金の正本はどこで確認できますか？", "月額5プランと単発メニューの正本は/pricing/をご確認ください。"),
        ],
    },
    # --- 関関同立 日本史・世界史 (4) ---
    {
        "slug": "doshisha-nihonshi",
        "univ": "同志社大学",
        "univ_hub": "/specialty/doshisha/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "同志社大学の日本史対策｜空欄補充・漢字記述75分の攻略法｜黒田塾",
        "h1": "同志社大学の日本史対策｜75分で記述用語・史料・文化史を高得点化する手順",
        "desc": "同志社大学の日本史（75分・150点）はマーク式に加えて正確な漢字記述が問われ、標準知識の完成度が得点差を生みます。東大教育学部卒の代表・黒田清友が1対1で知識定着と過去問復習を管理します。",
        "lead": "同志社大学の日本史は75分・150点満点で、標準的な通史・文化史・史料をどれだけ正確に漢字記述・選択できるかが勝負です。黒田塾では書いて覚える週次チェックと過去問復習を徹底します。",
        "points": [
            ("記述設問での漢字ミスをゼロにする復習法", "同志社日本史は人名・書名・制度名を漢字で書かせる設問が多く出ます。見て覚えるだけでなく毎週書いて定着させます。"),
            ("近現代史・文化史・史料のバランス強化", "古代〜近現代まで偏りなく出題されるため、苦手時代を作らない週次スケジュールを組みます。"),
            ("全学部・個別日程の過去問演習で75分の精度を上げる", "複数日程の過去問を解き、間違いノートで頻出テーマを再確認します。"),
        ],
        "faqs": [
            ("同志社の日本史で合格ラインは何割くらいを目指すべきですか？", "学部や年度にもよりますが、安定合格を狙うなら8割前後を目標に標準知識の穴を潰すのが安全です。"),
            ("英語・国語とセットで同志社対策をお願いできますか？", "はい、同志社の英語（200点）・国語（150点）・日本史（150点）の3科目を一貫して1対1で指導します。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "doshisha-sekaishi",
        "univ": "同志社大学",
        "univ_hub": "/specialty/doshisha/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "同志社大学の世界史対策｜通史・文化史・用語記述75分の攻略法｜黒田塾",
        "h1": "同志社大学の世界史対策｜75分で標準知識とカタカナ記述を固める手順",
        "desc": "同志社大学の世界史（75分・150点）は教科書レベルの通史・文化史を土台に、用語の正確な記述力が問われます。東大教育学部卒の代表・黒田清友が1対1で週次計画と復習を管理します。",
        "lead": "同志社大学の世界史は奇問よりも、教科書の太字〜本文レベルの用語を正確に記述・選択できるかが合否を決めます。黒田塾ではタテとヨコの整理と書いて確認するテストを週次で回します。",
        "points": [
            ("欧米史・中国史・イスラーム史の軸と正確な用語記述", "カタカナ用語の混同や表記ミスを防ぐため、頻出用語を書いて確認する週次テストを徹底します。"),
            ("現代史・文化史を後回しにしない逆算スケジュール", "直前期に詰め込みがちな戦後史・文化史を秋までに1周させ、過去問演習で得点源に変えます。"),
            ("英語200点・国語150点との3科目バランス管理", "世界史に時間をかけすぎて英語が崩れないよう、志望学部の配点に合わせて学習時間を配分します。"),
        ],
        "faqs": [
            ("同志社の世界史は早慶ほどマニアックな用語が必要ですか？", "いいえ、教科書レベルの正確な理解と用語記述の精度が最優先です。標準教材を穴なく仕上げる方が合格に直結します。"),
            ("45分の無料相談から始められますか？", "はい、公式LINE（@670gzfpd）から45分の無料相談（テキストのみ可）をお申し込みいただけます。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "ritsumeikan-nihonshi",
        "univ": "立命館大学",
        "univ_hub": "/specialty/ritsumeikan/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "立命館大学の日本史対策｜全問記述式80分の語句精度と史料攻略｜黒田塾",
        "h1": "立命館大学の日本史対策｜記述式80分で漢字ミスをなくし高得点を取る手順",
        "desc": "立命館大学の日本史（80分）はほぼ全問が語句記述式で、正確な漢字表記と教科書レベルの網羅性が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で暗記・復習を管理します。",
        "lead": "立命館大学の日本史は関関同立の中でも記述比率が極めて高く、「見てわかる」だけでは得点できません。黒田塾では書いて確認する週次テストと過去問演習で記述力を仕上げます。",
        "points": [
            ("「見て覚える」から「書いて即答する」への完全切り替え", "一問一答や教科書用語を実際に漢字で書く週次テストを回し、本番での漢字ミスをゼロに近づけます。"),
            ("史料・文化史・テーマ史の網羅的チェック", "立命館で頻出の史料読み取りや文化史・社会経済史を、複数日程の過去問で徹底演習します。"),
            ("80分の時間配分と関関同立併願への応用", "立命館レベルで記述が書けるようになると、同志社・関学・関大の選択・記述問題も圧倒的に解きやすくなります。"),
        ],
        "faqs": [
            ("立命館の日本史は全問記述なので不安です。", "難解な論述ではなく用語の正確な漢字記述が中心のため、早めに「書いて覚える」復習へ切り替えれば最も安定する科目になります。"),
            ("英語・国語と合わせた関関同立併願の計画も相談できますか？", "はい、志望順位と配点差を踏まえて全科目の週次計画を1対1で組みます。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "kansai-nihonshi",
        "univ": "関西大学",
        "univ_hub": "/specialty/kansai/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "関西大学の日本史対策｜史料・正誤・テーマ史60分の攻略法｜黒田塾",
        "h1": "関西大学の日本史対策｜マーク式60分で史料・正誤問題を攻略する手順",
        "desc": "関西大学の日本史（60分・全問マーク式）は史料問題・正誤問題・テーマ史の精度が問われます。東大教育学部卒の代表・黒田清友が通史の抜け潰しと過去問復習を1対1で管理します。",
        "lead": "関西大学の日本史は60分・マーク式中心で、語句の丸暗記よりも出来事の因果関係・年代順・史料の背景を正確に理解しているかが問われます。黒田塾では正誤の根拠を言語化して仕上げます。",
        "points": [
            ("正誤問題の「どこが間違いか」を説明できる復習法", "マーク式でも勘で選ばず、誤り選択肢の具体箇所を訂正する復習を繰り返すと8〜9割で安定します。"),
            ("史料問題とテーマ史（外交・土地制度・文化史）の整理", "頻出史料のキーワードと時代背景を結びつけ、初見史料にも対応できる読解手順を過去問で固めます。"),
            ("英語・国語と合わせた3科目バランスと60分計測", "全学部・個別日程の過去問を60分計測で回し、本番の解答リズムを固定します。"),
        ],
        "faqs": [
            ("関西大学の日本史はマーク式なので記述対策は不要ですか？", "関大単独ならマーク式中心ですが、同志社や立命館と併願する場合は記述対策と並行する計画を無料相談で整理します。"),
            ("無料相談はLINEのテキストだけでもできますか？", "はい、公式LINE（@670gzfpd）でのテキスト相談のみも歓迎しています。原則24時間以内に代表の黒田が返信します。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
]

STEP17_UNIV_MAP = [
    ("sophia", "上智大学", [
        ("/specialty/sophia/", "上智大対策"), ("/specialty/sophia-eigo/", "上智英語"),
        ("/specialty/sophia-shoronbun/", "上智小論文"), ("/online-juku/sokei/", "早慶・難関私大コース"),
    ]),
    ("tokyo-rika", "東京理科大学", [
        ("/specialty/tokyo-rika/", "東京理科大対策"), ("/specialty/tokyo-rika-eigo/", "理科大英語"),
        ("/specialty/tokyo-rika-sugaku/", "理科大数学"), ("/online-juku/sokei/", "難関私大コース"),
    ]),
    ("gakushuin", "学習院大学", [
        ("/specialty/gakushuin/", "学習院大対策"), ("/specialty/gakushuin-eigo/", "学習院英語"),
        ("/online-juku/march/", "MARCH合格コース"),
    ]),
    ("seikei", "成蹊大学", [
        ("/specialty/seikei/", "成蹊大対策"), ("/specialty/seikei-eigo/", "成蹊英語"),
        ("/online-juku/seiseimeigaku/", "成成明学合格コース"), ("/specialty/seisei-meigaku/", "成成明学完全対策"),
    ]),
    ("seijo", "成城大学", [
        ("/specialty/seijo/", "成城大対策"), ("/specialty/seijo-eigo/", "成城英語"),
        ("/online-juku/seiseimeigaku/", "成成明学合格コース"), ("/specialty/seisei-meigaku/", "成成明学完全対策"),
    ]),
    ("dokkyo", "獨協大学", [
        ("/specialty/dokkyo/", "獨協大対策"), ("/specialty/dokkyo-eigo/", "獨協英語"),
        ("/online-juku/seiseimeigaku/", "成成明学合格コース"), ("/specialty/seisei-meigaku/", "成成明学完全対策"),
    ]),
    ("kokugakuin", "國學院大学", [
        ("/specialty/kokugakuin/", "國學院大対策"), ("/specialty/kokugakuin-eigo/", "國學院英語"),
        ("/online-juku/seiseimeigaku/", "成成明学合格コース"), ("/specialty/seisei-meigaku/", "成成明学完全対策"),
    ]),
    ("musashi", "武蔵大学", [
        ("/specialty/musashi/", "武蔵大対策"), ("/specialty/musashi-eigo/", "武蔵英語"),
        ("/online-juku/seiseimeigaku/", "成成明学合格コース"), ("/specialty/seisei-meigaku/", "成成明学完全対策"),
    ]),
]


def _page_title(txt: str, fallback: str) -> str:
    m = re.search(r"<title>(.*?)</title>", txt, re.S)
    if not m:
        return fallback
    t = re.sub(r"\s+", " ", m.group(1)).strip()
    return t.split("｜")[0].strip() or fallback


def step17a_create_14_pages() -> int:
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
        msg = urllib.parse.quote(
            f"「{spec['h1']}」のページを見ました。志望学部と現状の模試・過去問の課題を伝えるので、対策の順番を相談したいです。［サイト:/specialty/{spec['slug']}/］"
        )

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
            '<section id="univ-subject-cluster-nav">'
            f'<h2>{spec["univ"]}の関連ページ・無料ツール・無料相談</h2>'
            f'<p><a href="{spec["univ_hub"]}">{spec["univ"]}入試対策トップ</a> ／ '
            f'<a href="{spec["group_hub"]}">{spec["group_label"]}</a> ／ '
            '<a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野）</a> ／ '
            '<a href="/tools/benkyo-keikaku/">勉強計画表自動作成（無料ツール）</a> ／ '
            '<a href="/data/kyotsu-heikinten/">共通テスト平均点比較</a> ／ '
            '<a href="/kyotsu/">共通テスト全12科目</a> ／ '
            '<a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ</a></p>'
            f'<p>過去問の添削や学部別の優先順位は、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="specialty-{spec["slug"]}">公式LINE（@670gzfpd）で無料相談する</a>'
            '（相談だけでも歓迎・無理な勧誘なし・原則24時間以内に代表の黒田が直接返信）。</p>'
            '</section>'
            '</div></main>'
            f'{footer_html}'
            '</body></html>'
        )
        out_fp.write_text(html, encoding="utf-8")
        created += 1
    return created


def step17b_wire_seisei_sophia_and_hubs() -> tuple[int, int]:
    wired = 0
    for p in sorted(SPEC.iterdir()):
        if not p.is_dir():
            continue
        name = p.name
        fp = p / "index.html"
        if not fp.exists():
            continue
        matched = None
        for pref, u_label, links in STEP17_UNIV_MAP:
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
            f"「{short_title}」のページを見ました。志望学部と模試・過去問の課題を伝えるので、対策の順番を相談したいです。［サイト:{rel}］"
        )
        block = (
            '<section id="univ-subject-cluster-nav">'
            f'<h2>{u_label}の科目別対策・共通テスト・無料ツール</h2>'
            '<p class="s58-island">学部・方式ごとの配点に合わせて、英語・数学・国語・地歴・小論文を1対1で対策します（大学二次試験の理科は対象外）。</p>'
            f'<p>{u_label}の関連対策：{link_html}</p>'
            '<ul>'
            '<li><a href="/kyotsu/">共通テスト全12科目対策</a> ／ <a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025比較</a></li>'
            '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野・印刷用）</a> ／ <a href="/tools/benkyo-keikaku/">勉強計画表自動作成（無料ツール）</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（入塾金0円・45分無料相談）</a></li>'
            '</ul>'
            f'<p>志望学部・教科別の優先順位や過去問添削（単発1答案3,000円〜）は、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="step17-{name}">公式LINE（@670gzfpd）で無料相談する</a>'
            '（相談だけでも歓迎・原則24時間以内に代表の黒田が直接返信）からご相談ください。</p>'
            '</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            wired += 1

    # Add links from MARCH/KKDR parent hubs to the new history pages
    hub_additions = {
        "specialty/meiji/index.html": [("/specialty/meiji-nihonshi/", "明治大学の日本史対策"), ("/specialty/meiji-sekaishi/", "明治大学の世界史対策")],
        "specialty/aoyama-gakuin/index.html": [("/specialty/aoyama-gakuin-nihonshi/", "青山学院大学の日本史対策")],
        "specialty/rikkyo/index.html": [("/specialty/rikkyo-nihonshi/", "立教大学の日本史対策")],
        "specialty/chuo/index.html": [("/specialty/chuo-nihonshi/", "中央大学の日本史対策")],
        "specialty/hosei/index.html": [("/specialty/hosei-nihonshi/", "法政大学の日本史対策")],
        "specialty/doshisha/index.html": [("/specialty/doshisha-nihonshi/", "同志社大学の日本史対策"), ("/specialty/doshisha-sekaishi/", "同志社大学の世界史対策")],
        "specialty/ritsumeikan/index.html": [("/specialty/ritsumeikan-nihonshi/", "立命館大学の日本史対策")],
        "specialty/kansai/index.html": [("/specialty/kansai-nihonshi/", "関西大学の日本史対策")],
    }
    hubs_linked = 0
    for rel_file, links in hub_additions.items():
        fp = ROOT / rel_file
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        if 'id="step17-history-links"' in orig:
            continue
        missing = [(h, l) for h, l in links if h not in orig]
        if not missing:
            continue
        lhtml = " ／ ".join(f'<a href="{h}">{l}</a>' for h, l in missing)
        block = f'<section id="step17-history-links"><h2>日本史・世界史の詳細対策ガイド</h2><p>{lhtml}</p></section>'
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            hubs_linked += 1

    return wired, hubs_linked


def main() -> None:
    c1 = step17a_create_14_pages()
    c2, c3 = step17b_wire_seisei_sophia_and_hubs()
    print(f"Step 17 (new_pages={c1}, wired_seisei_sophia={c2}, history_hubs_linked={c3})")


if __name__ == "__main__":
    main()
