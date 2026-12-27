#!/usr/bin/env python3
"""Step 15 (MARCH国語5校 ＋ 関関同立英語4校・国語4校 ＝ 計13ページ新設＆親ハブ配線, idempotent):
- 15-A: Create 13 genuinely missing high-demand private-university subject pages
        using the exact canonical template from `/specialty/todai-kokugo/`:
        - 関関同立 英語 (4): kansai-eigo, kwansei-gakuin-eigo, doshisha-eigo, ritsumeikan-eigo
        - MARCH 国語 (5): meiji-kokugo, aoyama-gakuin-kokugo, rikkyo-kokugo, chuo-kokugo, hosei-kokugo
        - 関関同立 国語 (4): kansai-kokugo, kwansei-gakuin-kokugo, doshisha-kokugo, ritsumeikan-kokugo
- 15-B: Inject reciprocal links from each parent university hub + `/online-juku/march/`
        and `/online-juku/kankandoritsu/` to the newly created subject pages.
"""
import json
import pathlib
import re
import urllib.parse

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

NEW_PAGES = [
    # --- 関関同立 英語 (4) ---
    {
        "slug": "kansai-eigo",
        "univ": "関西大学",
        "univ_hub": "/specialty/kansai/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "関西大学の英語対策｜会話文・パラグラフ整序・長文2題の90分戦略｜黒田塾",
        "h1": "関西大学の英語対策｜長文中心の90分構成とパラグラフ整序の攻略法",
        "desc": "関西大学の英語は文法単独問題がなく、会話文・パラグラフ整序・長文2題の読解力が合否を分けます。東大教育学部卒の代表・黒田清友が1対1で時間配分と精読・速読を指導します。",
        "lead": "関西大学の英語（90分）は、大問1の会話文・パラグラフ整序と大問2・3の長文読解が柱です。黒田塾では、論理マーカーを使ったパラグラフ整序の解法と、長文2題を時間内に読み切る演習計画を1対1で固めます。",
        "points": [
            ("大問1（会話文＋パラグラフ整序）を15〜20分で突破", "関西大特有のパラグラフ整序は、指示語（this/these/such）・接続副詞（however/therefore）・時系列のつながりを線で結ぶと安定して得点できます。感覚で並べ替えず根拠を言語化して確認します。"),
            ("大問2・3（長文読解2題）の配分と設問処理", "語数が多めの長文2題を約65〜70分で処理するため、段落ごとの要点メモと設問先読みの型を固定します。空所補充・内容一致それぞれの失点パターンを過去問ごとに記録します。"),
            ("文法単独問題がないからこその語彙・構文の土台", "文法4択がない代わりに、長文中の語彙言い換えと構文把握力がそのまま点数に出ます。標準レベルの単語帳1冊と英文解釈の型を早めに仕上げ、過去問演習へ移行します。"),
        ],
        "faqs": [
            ("関西大学の英語でパラグラフ整序が苦手ですが伸びますか？", "はい、指示語と論理接続のつながりを確認する手順を過去問で繰り返すと、短期間で正答率が安定します。"),
            ("英語の過去問は何年分から解くべきですか？", "全学部日程・学部個別日程あわせて直近5〜8年分を時間を計って解き、設問形式ごとの失点原因を潰すのが効果的です。"),
            ("料金や入塾金はいくらですか？", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プラン、または体験授業60分3,000円・無料面談45分から試せます。"),
        ],
    },
    {
        "slug": "kwansei-gakuin-eigo",
        "univ": "関西学院大学",
        "univ_hub": "/specialty/kwansei-gakuin/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "関西学院大学の英語対策｜長文3題＋文法・整序・会話の90分戦略｜黒田塾",
        "h1": "関西学院大学の英語対策｜長文3題と文法・整序を90分で解き切る順番",
        "desc": "関西学院大学の英語は長文3題に加え、文法・語法・語句整序・会話文までバランスよく出題される90分試験です。東大教育学部卒の代表・黒田清友が配点と時間配分を1対1で指導します。",
        "lead": "関西学院大学の英語（90分）は、大問6題構成（長文3題＋文法・語法＋整序＋会話文）で処理速度と正確さの両方が求められます。黒田塾では大問別のタイムテーブルを固定して得点源を作ります。",
        "points": [
            ("大問4〜6（文法・整序・会話）を20〜25分で確実に取る", "知識系の後半3題で時間を削り、長文3題に65分以上を残すのが合格の定石です。イディオム・語法・整序の頻出パターンを週次テストで仕上げます。"),
            ("長文3題の精読とパラグラフリーディング", "関学の長文は標準的で良質な論説文が多く、段落の主張と設問の照合を丁寧に行えば高得点が狙えます。語彙の言い換え表現を過去問復習で蓄積します。"),
            ("学部別の英語配点（英語重視方式など）への最適化", "英語の配点比率が高い方式では英語1科目の安定度が合否を左右します。志望学部の配点に合わせて英語・国語・社会の学習時間配分を設計します。"),
        ],
        "faqs": [
            ("関西学院大学の英語は90分で最後まで解き終わりません。", "後半の文法・整序・会話から先に20分で処理する順番に変えるだけで、長文3題に集中できる時間が増え、得点も安定しやすくなります。"),
            ("英検利用や共通テスト併用と一般入試の両立も相談できますか？", "はい、志望学部の全入試方式を比較し、一般入試と併用方式の優先順位を45分の無料相談で一緒に整理します。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金は0円、季節講習の別建て費用もありません。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "doshisha-eigo",
        "univ": "同志社大学",
        "univ_hub": "/specialty/doshisha/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "同志社大学の英語対策｜長文2題＋会話＋和訳・英訳記述の100分攻略｜黒田塾",
        "h1": "同志社大学の英語対策｜長文読解と和訳・英訳記述で高得点を取る手順",
        "desc": "同志社大学の英語（100分・200点）は配点が高く、長文2題・会話文に加えて和訳・英訳の記述設問が出題されます。東大教育学部卒の代表・黒田清友が記述答案まで1対1で直接添削します。",
        "lead": "同志社大学の英語は100分・200点満点と配点比重が非常に大きく、長文読解の精度と和訳・英訳記述の完成度が合否を決めます。黒田塾では記述添削と長文精読を1対1で徹底します。",
        "points": [
            ("長文2題（語数多め）の精読力と語彙の言い換え", "同志社の長文は抽象度の高い評論文・社会科学系が多く、同義語言い換えと内容一致の精度が問われます。1文の構造を正確に取る解釈練習と、段落要約を並行させます。"),
            ("和訳・和文英訳の記述設問で減点を防ぐ", "下線部和訳では指示語と構文要素の抜けを防ぎ、和文英訳では日本語を平易な構造へ変換してからミスなく英作する型を添削で定着させます。"),
            ("大問3（会話文）の素早い処理と100分の配分", "大問1・2の長文に各35〜40分、大問3の会話文に15〜20分、残りを見直しに充てる配分を過去問で体得し、本番の焦りを防ぎます。"),
        ],
        "faqs": [
            ("同志社大学の英語の和訳・英訳記述だけ添削してもらえますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("同志社英語で8割を目指すには何から始めればいいですか？", "標準〜難関レベルの単語帳と英文解釈を固めたうえで、同志社の過去問を全学部・個別日程あわせて10年分近く精読・復習するのが最短ルートです。"),
            ("無料相談では何を確認できますか？", "45分の無料面談で現在の模試成績や過去問の失点を見て、本番までの週次計画と参考書ルートを具体化します。"),
        ],
    },
    {
        "slug": "ritsumeikan-eigo",
        "univ": "立命館大学",
        "univ_hub": "/specialty/ritsumeikan/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "立命館大学の英語対策｜80分5題（長文・会話・文法語彙）の高速処理｜黒田塾",
        "h1": "立命館大学の英語対策｜80分で長文2題・会話・文法語彙を解き切る戦略",
        "desc": "立命館大学の英語は80分で大問5題（長文2題・会話・文法空所・語彙定義）を処理するスピード勝負です。東大教育学部卒の代表・黒田清友が時間配分と語彙対策を1対1で指導します。",
        "lead": "立命館大学の英語（80分）は、大問1・2の長文読解に加え、大問3〜5の会話・文法空所・語彙（英英定義など）の得点効率が合否を分けます。黒田塾では80分の時間設計と弱点補強を1対1で行います。",
        "points": [
            ("大問3〜5（会話・文法・語彙）を25分以内で高得点化", "立命館の後半3題は知識が固まっていれば短時間で稼げるパートです。文法・語法と単語の英英イメージ（言い換え）を週次で点検します。"),
            ("大問1・2（長文読解）を50分で正確に読み切る", "設問の根拠が本文のどの段落にあるかを素早く特定するスキャニングと、段落ごとの要旨把握を過去問演習で固めます。"),
            ("複数日程受験を活かした過去問演習の回し方", "立命館は全学統一方式・学部個別配点方式など日程が多く出題形式が安定しています。日程ごとの過去問で本番と同じ80分計測を繰り返します。"),
        ],
        "faqs": [
            ("立命館大学の英語で語彙問題（大問5）が取れません。", "日本語訳1対1暗記だけでなく、単語のコアイメージと品詞・派生語をセットで覚える復習法に切り替えると正答率が上がります。"),
            ("関関同立の併願（同志社・立命館・関学など）の計画も組めますか？", "はい、志望順位と配点差に合わせて、共通部分と大学別の差分を整理した併願計画を1対1で作成します。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランから選べます。"),
        ],
    },
    # --- MARCH 国語 (5) ---
    {
        "slug": "meiji-kokugo",
        "univ": "明治大学",
        "univ_hub": "/specialty/meiji/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "明治大学の国語対策｜学部別の現代文・古文・漢字と60分時間配分｜黒田塾",
        "h1": "明治大学の国語対策｜現代文2題＋古文の60分戦略と学部別の出題傾向",
        "desc": "明治大学の国語は全学部・個別学部で時間（60分）がタイトで、現代文の精読力・漢字語彙・古文の速読が勝負です。東大教育学部卒の代表・黒田清友が学部別の過去問対策を1対1で指導します。",
        "lead": "明治大学の国語は多くの学部で60分・大問3題（現代文2題＋古文1題、文学部など一部で漢文）と時間がタイトです。黒田塾では、志望学部の出題形式に合わせた時間配分と根拠の拾い方を1対1で固めます。",
        "points": [
            ("60分を「古文15〜18分＋現代文2題で40分」に固定", "明治の国語は迷う選択肢で時間を使いすぎると後半が崩れます。古文の単語・文法を固めて15〜18分で処理し、現代文2題に40分確保する配分を徹底します。"),
            ("漢字・語彙・文学史の取りこぼしゼロ化", "明治は漢字・慣用句・四字熟語などの知識設問が安定して出題されます。現代文読解と並行して週次で語彙チェックを回します。"),
            ("学部別の記述・漢文の有無を先に確認", "文学部や一部学部では記述設問や漢文が出題されます。志望学部の過去問に合わせて記述添削・漢文句法の比重を調整します。"),
        ],
        "faqs": [
            ("明治大学の国語で古文の時間が足りなくなります。", "助動詞・敬語・主語補完の基本を固めたうえで、古文を最初に15〜18分で解く順番へ固定すると全体の得点が安定します。"),
            ("明治大学の複数学部を併願する場合、国語対策はどう変えますか？", "共通する現代文読解・古文単語の土台を固めつつ、漢文や記述が出る学部だけ過去問演習を追加する効率的な計画を組みます。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "aoyama-gakuin-kokugo",
        "univ": "青山学院大学",
        "univ_hub": "/specialty/aoyama-gakuin/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "青山学院大学の国語対策｜全学部日程と個別学部（共テ併用）の切り分け｜黒田塾",
        "h1": "青山学院大学の国語対策｜独自問題・共通テスト併用方式の配点と読解手順",
        "desc": "青山学院大学の国語は全学部日程の独自問題と、個別学部日程の共通テスト併用・独自総合問題で求められる力が異なります。東大教育学部卒の代表・黒田清友が方式別に1対1で指導します。",
        "lead": "青山学院大学は学部・方式によって「全学部日程の独自国語」「共通テスト国語の利用」「独自総合問題（論述含む）」が分かれます。黒田塾では受験方式を先に確定し、無駄のない国語計画を組みます。",
        "points": [
            ("全学部日程（60分）の現代文・古文スピード対策", "全学部日程はマーク式中心で60分とタイトです。現代文の対比・因果の整理と古文の文法・敬語の即答力を過去問で固めます。"),
            ("共通テスト併用方式に向けた共テ国語の得点安定化", "個別学部で共通テスト国語を使う場合は、現代文（実用的文章含む）・古文・漢文の80分時間配分を早期に完成させます。"),
            ("論述・総合問題が出る学部の答案添削", "学部独自の記述・論述が課される方式では、設問条件の分解と字数内の要素構成を1対1の添削で仕上げます。"),
        ],
        "faqs": [
            ("青学のどの方式を受けるべきか迷っています。", "45分の無料面談で現在の英語・国語・社会のバランスを確認し、全学部日程と個別学部（共テ併用）の最適な組み合わせを整理します。"),
            ("総合問題の論述対策もお願いできますか？", "はい、現代文記述・小論文・総合問題の添削まで代表の黒田が1対1で直接担当します。"),
            ("単発添削や体験授業だけでも利用できますか？", "はい、単発添削（1答案3,000円）・体験授業（60分3,000円）・無料面談（45分）から試せます。"),
        ],
    },
    {
        "slug": "rikkyo-kokugo",
        "univ": "立教大学",
        "univ_hub": "/specialty/rikkyo/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "立教大学の国語対策｜現代文2題＋古文の75分戦略と記述設問の攻略｜黒田塾",
        "h1": "立教大学の国語対策｜現代文・古文の75分構成と記述・知識問題の仕上げ方",
        "desc": "立教大学の国語（75分）は現代文2題＋古文1題（文学部一部で漢文）に加え、抜き出しや短文記述が出題されます。東大教育学部卒の代表・黒田清友が1対1で読解と記述を添削します。",
        "lead": "立教大学は英語を外部検定・共通テストで代替する方式が多く、本番当日の試験科目として国語の得点差が合否に直結します。黒田塾では75分の配分と記述・漢字語彙の精度を1対1で高めます。",
        "points": [
            ("当日の得点源になる国語（75分）の安定設計", "英語外部試験を活用する受験生ほど、当日の国語と選択科目で合否が決まります。現代文2題と古文1題の解答順と時間配分を過去問で固定します。"),
            ("抜き出し・短文記述の根拠特定", "立教の現代文では本文の論理構造を踏まえた抜き出しや短文説明が出ます。傍線部の言い換えを段落単位で探す手順を添削で身につけます。"),
            ("古文の文法・敬語・文学史と漢字の取りこぼし対策", "古文は標準的な良問が多く、単語・助動詞・敬語を固めれば安定して8割以上を狙えます。週次テストで知識の抜けを潰します。"),
        ],
        "faqs": [
            ("立教は英検スコアを持っているので国語と社会を重点的に伸ばしたいです。", "はい、科目ごとの優先配分を自在に組めるのが個人塾の強みです。国語と選択科目に絞った週次計画・添削にも対応します。"),
            ("文学部の漢文対策もできますか？", "はい、漢文の句法と読解手順から過去問演習まで1対1で指導します。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "chuo-kokugo",
        "univ": "中央大学",
        "univ_hub": "/specialty/chuo/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "中央大学の国語対策｜学部別の現代文・古文・漢文と記述設問の攻略｜黒田塾",
        "h1": "中央大学の国語対策｜法・商・経済・文学部別の出題傾向と過去問演習",
        "desc": "中央大学の国語は法学部の論理的な評論文や記述設問など、学部ごとに出題形式が異なります。東大教育学部卒の代表・黒田清友が志望学部に合わせた読解・記述対策を1対1で指導します。",
        "lead": "中央大学の国語は統一入試と学部別入試で形式が異なり、法学部をはじめ論理的な評論文や記述設問が課される学部もあります。黒田塾では志望学部の過去問から逆算して1対1で対策します。",
        "points": [
            ("法学部・経済学部など学部別の形式差を先に整理", "現代文中心か古文・漢文を含むか、マーク中心か記述を含むかを志望学部ごとに確認し、参考書ルートと過去問演習の比重を決めます。"),
            ("硬めの評論文を正確に読み切る論理読解", "中央の評論文は法・社会・思想系の文章が多く、対比構造と筆者の主張の言い換えを整理する訓練がそのまま得点につながります。"),
            ("記述設問・漢字語彙の減点を減らす添削", "記述設問がある学部では、設問の要求に対する要素不足を1答案ごとに添削で修正し、漢字・語彙の失点も週次でゼロに近づけます。"),
        ],
        "faqs": [
            ("中央大学法学部の国語（現代文・古文）は難しいですか？", "文章の抽象度がやや高く記述設問もあるため、本文の論理構造を整理して根拠から書く練習を過去問で積むと差がつきます。"),
            ("統一入試と学部別入試の両方を受ける場合の対策は？", "共通する現代文・古文の土台を固めたうえで、学部別特有の記述や漢文だけを上乗せする計画を組みます。"),
            ("無料相談や単発添削だけでも利用できますか？", "はい、45分の無料相談（0円）や単発添削（1答案3,000円）、体験授業（60分3,000円）から試せます。"),
        ],
    },
    {
        "slug": "hosei-kokugo",
        "univ": "法政大学",
        "univ_hub": "/specialty/hosei/",
        "group_hub": "/online-juku/march/",
        "group_label": "MARCH合格コース",
        "title": "法政大学の国語対策｜T日程（現代文）とA方式（現代文＋古文）の60分戦略｜黒田塾",
        "h1": "法政大学の国語対策｜T日程・A方式の違いと60分で高得点を取る手順",
        "desc": "法政大学の国語はT日程（現代文中心）とA方式（現代文＋古文、一部漢文）で範囲が異なり、60分の時間配分が鍵です。東大教育学部卒の代表・黒田清友が方式別に1対1で指導します。",
        "lead": "法政大学の国語（60分）は、T日程では現代文のみ、A方式では現代文＋古文（一部学部で漢文）と範囲が明確に分かれます。黒田塾では受験方式に合わせた最短ルートで得点力を固めます。",
        "points": [
            ("T日程（現代文のみ）で高得点を安定させる", "T日程は2科目受験で現代文の比重が大きいため、語彙・漢字の知識問題と長文の消去法精度を徹底して8割以上を狙います。"),
            ("A方式（60分）の古文スピード処理", "A方式は60分で現代文と古文を解くため、古文の単語・助動詞・敬語を固めて15〜20分で解き切る訓練を過去問で積みます。"),
            ("選択肢の切り方（本文根拠との照合）を言語化", "「なんとなく2択で迷って外す」状態をなくすため、誤答選択肢のどこが本文と矛盾するかを毎回言葉にして確認します。"),
        ],
        "faqs": [
            ("法政のT日程だけ受ける場合、古文はやらなくていいですか？", "T日程のみであれば現代文に特化できますが、A方式や他大学のMARCH併願も視野に入れる場合は古文との時間配分を無料相談で整理します。"),
            ("現代文の点数が模試ごとに上下して安定しません。", "設問の根拠を本文から引く手順と、誤答選択肢を切る基準を毎回同じ型で練習すると得点のブレが小さくなります。"),
            ("料金や入塾金はいくらですか？", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    # --- 関関同立 国語 (4) ---
    {
        "slug": "kansai-kokugo",
        "univ": "関西大学",
        "univ_hub": "/specialty/kansai/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "関西大学の国語対策｜傍線部なし現代文と古文の75分攻略法｜黒田塾",
        "h1": "関西大学の国語対策｜傍線部なし現代文の読み方と古文75分の配分",
        "desc": "関西大学の国語（75分）は本文に傍線部が引かれていない独特の現代文形式と、標準的な古文が特徴です。東大教育学部卒の代表・黒田清友が関西大特有の読解手順を1対1で指導します。",
        "lead": "関西大学の国語（75分）は、現代文の本文中に傍線部がない独自形式に戸惑う受験生が多い一方、出題パターンを掴めば高得点が安定します。黒田塾では過去問ベースで読解の型を定着させます。",
        "points": [
            ("傍線部なし現代文の攻略手順", "段落ごとに番号を振り、設問文中のキーワードから該当段落を素早く特定して照合する読み方を徹底します。初見の戸惑いを過去問演習で完全になくします。"),
            ("古文（75分のうち25〜30分）の正確な読解", "関西大の古文は基本単語・文法・主語把握が素直に問われます。敬語と接続助詞で主語を追いながら正確に読む訓練を重ねます。"),
            ("漢字・語彙・空所補充の取りこぼし対策", "現代文中の空所補充や漢字問題は配点効率が高いため、週次で語彙チェックを回して確実に得点します。"),
        ],
        "faqs": [
            ("関西大学の傍線部なし現代文は慣れるまでにどれくらいかかりますか？", "段落番号と設問キーワード照合の型を身につけて過去問を5〜6年分解くと、多くの方が得点源に変えられます。"),
            ("漢文は出題されますか？", "一般入試の多くの方式では現代文＋古文ですが、志望学部・方式の最新要項を確認したうえで過不足なく計画を組みます。"),
            ("無料相談から始められますか？", "はい、45分の無料面談（0円）で過去問の相性や勉強順をそのままご相談いただけます。"),
        ],
    },
    {
        "slug": "kwansei-gakuin-kokugo",
        "univ": "関西学院大学",
        "univ_hub": "/specialty/kwansei-gakuin/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "関西学院大学の国語対策｜現代文＋古文の75分戦略と記述設問の書き方｜黒田塾",
        "h1": "関西学院大学の国語対策｜現代文・古文の75分構成と記述・知識問題の攻略",
        "desc": "関西学院大学の国語（75分）は現代文・古文の2題構成で、内容一致に加えて短文記述や語彙・文法問題が出題されます。東大教育学部卒の代表・黒田清友が1対1で記述まで添削します。",
        "lead": "関西学院大学の国語（75分）は現代文1題＋古文1題の標準的な2題構成で、精読力と短文記述の正確さが問われます。黒田塾では過去問添削と知識定着を1対1で進めます。",
        "points": [
            ("現代文（約40〜45分）の論理読解と記述対策", "評論文の対比・言い換えを押さえたうえで、記述設問では本文中のキーワードを組み合わせて減点されない答案を作る練習を添削で行います。"),
            ("古文（約30分）の文法・和歌・内容把握", "助動詞・敬語・和歌の修辞など標準知識がそのまま得点に直結します。現代語訳や説明問題も本文根拠に沿って書けるよう指導します。"),
            ("漢字・語彙・文学史の確実な得点化", "知識設問での失点を防ぐため、標準問題集を週次計画に組み込んで取りこぼしをなくします。"),
        ],
        "faqs": [
            ("関西学院大学の国語の記述問題はどう対策すればいいですか？", "本文の根拠語を抜き出して因果関係でつなぐ型を過去問で練習し、1答案ずつ添削で要素漏れを直すと安定します。"),
            ("英語と国語をセットで指導してもらえますか？", "はい、英語・国語・社会（または数学）まで志望学部の全科目を一貫して1対1で管理します（大学二次試験の理科は対象外）。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用もありません。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "doshisha-kokugo",
        "univ": "同志社大学",
        "univ_hub": "/specialty/doshisha/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "同志社大学の国語対策｜現代文・古文75分と30〜40字記述の攻略法｜黒田塾",
        "h1": "同志社大学の国語対策｜現代文・古文の75分戦略と字数制限記述の添削",
        "desc": "同志社大学の国語（75分）は現代文1題＋古文1題の構成で、最後に課される30〜40字程度の記述設問が合否を分けます。東大教育学部卒の代表・黒田清友が記述答案を1対1で添削します。",
        "lead": "同志社大学の国語（75分）は、選択問題の精読力に加えて、現代文・古文それぞれの最後に出題される30〜40字程度の記述問題で差がつきます。黒田塾では要素を落とさない記述添削を徹底します。",
        "points": [
            ("30〜40字記述で満点近くを取る要素設計", "字数が短い記述ほど、本文中の必須キーワードを2〜3個選び抜いて因果でつなぐ精度が問われます。初稿の添削→書き直しを毎回セットで行います。"),
            ("現代文（約40〜45分）の抽象評論文の読み方", "同志社の現代文は抽象度の高い評論文が多く、段落ごとの主張と対比をメモしながら読むと、難しめの選択肢も根拠から絞り込めます。"),
            ("古文（約30分）の主語補完と記述説明", "古文の最後にも内容説明の記述が出るため、敬語・接続助詞で主語を正確に追い、文脈上の理由を過不足なくまとめる練習を積みます。"),
        ],
        "faqs": [
            ("同志社大学の国語の30〜40字記述だけ添削してもらえますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            ("同志社は英語の配点が高いですが、国語はどれくらい力を入れるべきですか？", "英語200点に対して国語150点の学部が多く、国語も十分に配点比重が高い科目です。英語と国語のバランスを45分の無料面談で設計します。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "ritsumeikan-kokugo",
        "univ": "立命館大学",
        "univ_hub": "/specialty/ritsumeikan/",
        "group_hub": "/online-juku/kankandoritsu/",
        "group_label": "関関同立合格コース",
        "title": "立命館大学の国語対策｜現代文2題＋古文・漢文の80分と知識問題攻略｜黒田塾",
        "h1": "立命館大学の国語対策｜現代文2題・古文（漢文）の80分時間配分と記述対策",
        "desc": "立命館大学の国語（80分）は現代文2題＋古文1題（方式により漢文）に加え、文学史・漢字・抜き出し・短文記述が出題されます。東大教育学部卒の代表・黒田清友が1対1で指導します。",
        "lead": "立命館大学の国語（80分）は大問3題構成で分量が多く、現代文の速読精読と古文・漢文・文学史の正確な知識が求められます。黒田塾では80分の時間設計と過去問復習を1対1で回します。",
        "points": [
            ("80分で大問3題を解き切る時間配分", "古文（または古文・漢文）を25分以内で処理し、現代文2題に50分以上を確保する時間割を過去問計測で定着させます。"),
            ("漢字・語彙・文学史の知識問題で差をつける", "立命館は文学史や語彙・四字熟語などの知識設問が定期的に出題されます。直前期に慌てないよう週次計画へ組み込みます。"),
            ("抜き出し・短文記述の根拠確認", "記述・抜き出し設問では、設問の条件（字数・文末表現・該当箇所）を正確に満たす確認手順を添削で徹底します。"),
        ],
        "faqs": [
            ("立命館の国語で文学史はどこまで対策すべきですか？", "頻出の時代区分・代表作・作者を中心にコンパクトに整理し、過去問で出た範囲から優先的に固めるのが効率的です。"),
            ("漢文が必要な方式かどうか迷っています。", "志望学部・方式によって漢文の有無が異なるため、最新要項の確認と受験方式の選定から45分の無料相談でサポートします。"),
            ("無料相談はテキストだけでもできますか？", "はい、公式LINE（@670gzfpd）でのテキスト相談のみも歓迎しています。原則24時間以内に代表の黒田が返信します。"),
        ],
    },
]


def step15a_create_13_pages() -> int:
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
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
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
            '<p class="s58-island">東大教育学部卒の代表・黒田清友が全回1対1で担当します。入塾金は0円、季節講習の別建て費用もありません（市販教材費のみ実費）。</p>'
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


def step15b_link_from_parent_hubs() -> int:
    hub_additions = {
        "specialty/meiji/index.html": [("/specialty/meiji-kokugo/", "明治大学の国語対策")],
        "specialty/aoyama-gakuin/index.html": [("/specialty/aoyama-gakuin-kokugo/", "青山学院大学の国語対策")],
        "specialty/rikkyo/index.html": [("/specialty/rikkyo-kokugo/", "立教大学の国語対策")],
        "specialty/chuo/index.html": [("/specialty/chuo-kokugo/", "中央大学の国語対策")],
        "specialty/hosei/index.html": [("/specialty/hosei-kokugo/", "法政大学の国語対策")],
        "specialty/kansai/index.html": [("/specialty/kansai-eigo/", "関西大学の英語対策"), ("/specialty/kansai-kokugo/", "関西大学の国語対策")],
        "specialty/kwansei-gakuin/index.html": [("/specialty/kwansei-gakuin-eigo/", "関西学院大学の英語対策"), ("/specialty/kwansei-gakuin-kokugo/", "関西学院大学の国語対策")],
        "specialty/doshisha/index.html": [("/specialty/doshisha-eigo/", "同志社大学の英語対策"), ("/specialty/doshisha-kokugo/", "同志社大学の国語対策")],
        "specialty/ritsumeikan/index.html": [("/specialty/ritsumeikan-eigo/", "立命館大学の英語対策"), ("/specialty/ritsumeikan-kokugo/", "立命館大学の国語対策")],
        "online-juku/march/index.html": [
            ("/specialty/meiji-kokugo/", "明治国語"), ("/specialty/aoyama-gakuin-kokugo/", "青学国語"),
            ("/specialty/rikkyo-kokugo/", "立教国語"), ("/specialty/chuo-kokugo/", "中央国語"),
            ("/specialty/hosei-kokugo/", "法政国語"),
        ],
        "online-juku/kankandoritsu/index.html": [
            ("/specialty/kansai-eigo/", "関大英語"), ("/specialty/kansai-kokugo/", "関大国語"),
            ("/specialty/kwansei-gakuin-eigo/", "関学英語"), ("/specialty/kwansei-gakuin-kokugo/", "関学国語"),
            ("/specialty/doshisha-eigo/", "同志社英語"), ("/specialty/doshisha-kokugo/", "同志社国語"),
            ("/specialty/ritsumeikan-eigo/", "立命館英語"), ("/specialty/ritsumeikan-kokugo/", "立命館国語"),
        ],
    }
    updated = 0
    for rel_file, links in hub_additions.items():
        fp = ROOT / rel_file
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        if 'id="step15-subject-links"' in orig:
            continue
        missing = [(h, l) for h, l in links if h not in orig]
        if not missing:
            continue
        lhtml = " ／ ".join(f'<a href="{h}">{l}</a>' for h, l in missing)
        block = f'<section id="step15-subject-links"><h2>科目別の詳細対策ガイド</h2><p>{lhtml}</p></section>'
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def main() -> None:
    c1 = step15a_create_13_pages()
    c2 = step15b_link_from_parent_hubs()
    print(f"Step 15 (new_march_kkdr_pages={c1}, parent_hubs_linked={c2})")


if __name__ == "__main__":
    main()
