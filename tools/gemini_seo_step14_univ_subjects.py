#!/usr/bin/env python3
"""Step 14 (大学・学部・教科別の網羅強化, idempotent):
- 14-A: Create 5 genuinely missing high-demand national-university subject pages
        using the exact canonical template from `/specialty/todai-kokugo/`:
        1. `/specialty/todai-shakai/`  (東大 地理歴史：日本史・世界史・地理)
        2. `/specialty/kyodai-eigo/`   (京大 英語：英文和訳・英作文)
        3. `/specialty/kyodai-sugaku/` (京大 数学：文理記述・証明)
        4. `/specialty/kyodai-kokugo/` (京大 国語：現代文・古文記述)
        5. `/specialty/kyodai-shakai/` (京大 社会：日本史・世界史・地理)
- 14-B: Wire ALL 767 target university / faculty / medical pages in `/specialty/`
        (旧帝大・東京一工・地方国立大医学部・早慶・MARCH・関関同立) with a
        university-tailored subject & hub cross-link mesh + free tools 3本 +
        `/kyotsu/` + `/kijutsu/` + `/juku/toriaezu-juku/` + page-specific
        official LINE (@670gzfpd) CTA.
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
        "slug": "todai-shakai",
        "univ": "東京大学",
        "univ_hub": "/specialty/todai/",
        "course_hub": "/online-juku/todai/",
        "title": "東大の地理歴史（日本史・世界史・地理）対策｜論述答案の設計と添削｜黒田塾",
        "h1": "東京大学の地理歴史（日本史・世界史・地理）対策｜論述の組み立てと過去問添削",
        "desc": "東大文系の地理歴史（2科目150分）は、知識の丸暗記ではなく設問条件と資料から因果関係を整理し、字数内に要素を収める論述力が勝負です。東大教育学部卒の代表・黒田清友が1対1で答案添削します。",
        "lead": "東大文系の地理歴史は、日本史・世界史・地理から2科目を150分で解答します。黒田塾では、知識のインプットと並行して「設問の条件分解→要素の箇条書き→字数内の清書→添削で欠落を直す」手順を週次で回します。",
        "points": [
            ("時間配分の基本", "2科目150分を75分＋75分に固定せず、自分が安定して得点できる科目を先に70分で処理し、残り80分を重めの論述（世界史第1問の大論述や日本史の資料読み取り）へ配分する練習を過去問で固めます。"),
            ("日本史（資料読み取り＋因果説明）", "東大日本史は与えられた複数の史料から時代背景と変化を読み取る形式が特徴です。教科書レベルの通史を土台に、史料中のキーワードを答案の根拠へ結びつける添削を繰り返します。"),
            ("世界史（大論述＋中・小論述）", "第1問の大論述では指定語句をすべて正しく位置づけつつ、地域横断・時代通貫の因果関係を骨格から設計します。初稿を箇条書きで組んでから文章化すると構成崩れを防げます。"),
            ("地理（図表・統計＋短文論述）", "地形・気候・産業の原則から図表の異常値を読み解き、2〜3行の短文に必要要素を詰め込む訓練が有効です。根拠語を落とさず簡潔に書く添削で得点が安定します。"),
        ],
        "faqs": [
            ("東大の地歴論述はいつから過去問添削を始めるべきですか？", "通史の1周目が終わった段階から、まずは1題ずつ設問分析と要素出しを始め、高3の夏以降は時間を計った答案添削を週次で回すのが効果的です。"),
            ("日本史・世界史・地理のどの組み合わせでも指導できますか？", "はい、日本史・世界史・地理の3科目すべてに対応しています。志望科類や得意不得意に合わせて2科目の配分と参考書ルートを設計します。"),
            ("添削だけ単発で試すことはできますか？", "はい、単発添削（1答案3,000円）や体験授業（60分3,000円）、45分の無料相談（0円）から試せます。入塾金は0円、季節講習の別建て費用もありません。"),
        ],
    },
    {
        "slug": "kyodai-eigo",
        "univ": "京都大学",
        "univ_hub": "/specialty/kyodai/",
        "course_hub": "/online-juku/kyodai/",
        "title": "京大英語の対策｜英文和訳と和文英訳・自由英作文の答案添削｜黒田塾",
        "h1": "京都大学の英語対策｜英文和訳と英作文で減点を減らす答案の作り方",
        "desc": "京大英語は、複雑な構文を自然な日本語へ落とし込む英文和訳と、日本語の抽象表現を平易な英語へ言い換える英作文が軸です。東大教育学部卒の代表・黒田清友が1対1で直接添削します。",
        "lead": "京大英語は設問数が少ない分、1問あたりの配点と記述の精度が合否を分けます。黒田塾では、直訳調の減点や和文英訳の言い換えミスを1答案ごとに言語化して直します。",
        "points": [
            ("英文和訳（構文把握＋文脈に沿った日本語）", "SVOCと修飾関係・指示語・省略を正確に押さえたうえで、日本語として意味が通る訳文に整えます。構文の取り違えと語義選択のどちらで失点したかを毎回切り分けます。"),
            ("和文英訳（日本語の噛み砕き）", "京大特有の抽象的な日本語をそのまま辞書的に訳そうとせず、「誰が・何をするか」が明確な平易な日本語へ変換してから、ミスが出にくい英語構文へ落とし込みます。"),
            ("自由英作文（論理の一貫性と減点回避）", "主張→理由→具体例の骨格を先に決め、スペル・時制・冠詞・単複の基本ミスをゼロに近づける見直し手順を定着させます。"),
            ("過去問の復習サイクル", "解いて模範解答を眺めるだけでは記述力は伸びません。自分の答案と採点基準の差分を書き出し、同じ構造の問題を翌日にもう一度書き直すサイクルを週次で管理します。"),
        ],
        "faqs": [
            ("京大英語の和訳や英作文は独学と添削で何が違いますか？", "独学では「意味は合っているつもりだが構文要素が抜けている」「不自然な英語になっている」といった減点ポイントに気づきにくいのが課題です。1対1の添削で毎回減点理由を特定すると、答案の精度が安定します。"),
            ("大手予備校に通いながら京大英語の添削だけ頼めますか？", "はい、予備校併用で単発添削（1答案3,000円）や月額の面談のみ（20,000円）・面談＋授業週1回（55,000円・税込・月4セット）だけを組み合わせる受講生も多くいます。"),
            ("料金や入塾金はいくらですか？", "入塾金は0円、季節講習の別建て費用もありません。継続受講は月額20,000円〜120,000円（税込・月4セット）の5プランで、45分の無料相談から始められます。"),
        ],
    },
    {
        "slug": "kyodai-sugaku",
        "univ": "京都大学",
        "univ_hub": "/specialty/kyodai/",
        "course_hub": "/online-juku/kyodai/",
        "title": "京大数学の対策｜文系・理系の記述証明と部分点の取り方｜黒田塾",
        "h1": "京都大学の数学対策｜文系・理系の誘導なし記述問題と答案添削",
        "desc": "京大数学は小問誘導が少なく、自力で方針を立てて論証を書き切る力が問われます。整数・確率・微積・図形の頻出分野について、東大教育学部卒の代表・黒田清友が1対1で記述答案を添削します。",
        "lead": "京大数学は典型解法の暗記だけでは手が止まりやすく、実験→予想→論証のプロセスと減点されない答案記述が不可欠です。黒田塾では白紙からの思考整理と答案添削を1対1で行います。",
        "points": [
            ("小問誘導なしへの対応（実験と方針決定）", "整数・確率・数列では小さい値で具体的に実験して規則性を掴み、背理法・数学的帰納法・余事象などの方針を10分以内に切り替える訓練を積みます。"),
            ("部分点を落とさない答案設計", "完答できない問題でも、必要条件の絞り込みや場合分けの整理を論理の飛躍なく書くことで部分点を積み上げられます。採点者に伝わる記述作法を添削で徹底します。"),
            ("文系・理系それぞれの重点分野", "文系は微積・確率・整数・図形と方程式の完答力、理系は数Ⅲ微積・複素数平面・整数・空間図形の計算精度と論証力を過去問ベースで仕上げます（大学二次試験の理科は対象外）。"),
            ("解き直しノートと週次計画", "初見で解けなかった問題について「どの1行目の発想が出なかったか」を1文で記録し、1週間後・1か月後に自力で再現できるまで週次計画に組み込みます。"),
        ],
        "faqs": [
            ("京大数学の理系（数Ⅲ含む）も対応していますか？", "はい、文系数学・理系数学（数ⅠA・ⅡBC・Ⅲ）ともに対応しています。なお、大学二次試験の理科（物理・化学・生物・地学）は指導対象外です。"),
            ("過去問は何年分くらい取り組むのが目安ですか？", "まずは直近10年分を時間を計って解き、頻出の整数・確率・微積はさらに遡ってテーマ別に演習すると京大特有の論証スタイルに慣れます。"),
            ("単発添削や無料相談だけでも利用できますか？", "はい、45分の無料相談（0円）や単発添削（1答案3,000円）、体験授業（60分3,000円）から試せます。入塾金は0円です。"),
        ],
    },
    {
        "slug": "kyodai-kokugo",
        "univ": "京都大学",
        "univ_hub": "/specialty/kyodai/",
        "course_hub": "/online-juku/kyodai/",
        "title": "京大国語の対策｜現代文・古文の長文記述と根拠の拾い方｜黒田塾",
        "h1": "京都大学の国語対策｜現代文・古文の記述答案の組み立てと過去問添削",
        "desc": "京大国語は解答欄の広さに対して本文の根拠を過不足なく整理し、論理的につなぐ記述力が求められます。現代文・古文の答案作成と添削を、東大教育学部卒の代表・黒田清友が1対1で指導します。",
        "lead": "京大国語は「なんとなく書く」と要素が抜けて点数が伸び悩む一方、本文の対比構造と指示語を丁寧に拾えば安定して得点源にできます。黒田塾では根拠抽出から清書まで1対1で添削します。",
        "points": [
            ("現代文（広めの解答欄を論理で埋める）", "傍線部前後の言い換え・対比・因果関係を本文から抜き出し、「なぜそう言えるのか」を段階的につないで記述します。感覚的な言い換えではなく本文根拠に忠実な答案を作ります。"),
            ("古文（主語補完と文脈に沿った現代語訳・説明）", "助動詞・敬語・和歌の修辞を押さえたうえで、省略された主語や心情の背景を補って記述します。単語・文法の土台確認と過去問演習を並行させます。"),
            ("文系・理系の配点に合わせた時間配分", "文系は現代文2題＋古文1題の120分、理系は現代文＋古文の90分について、解答欄の大きさに合わせた下書き時間と清書時間の配分を過去問で固定します。"),
            ("添削で要素漏れを可視化する", "模範解答と丸暗記で比べるのではなく、「本文のどの根拠を落としたか」「接続が飛んでいないか」を赤入れで確認し、書き直しまでセットで仕上げます。"),
        ],
        "faqs": [
            ("京大の理系国語でも対策してもらえますか？", "はい、文系・理系どちらの京大国語にも対応しています。他科目とのバランスを見ながら、最小の学習時間で安定した記述点を作る計画を組みます。"),
            ("現代文の記述はセンスがなくても伸びますか？", "本文の対比・言い換え・因果を拾う手順と、要素を並べてつなぐ型を添削で繰り返せば再現性高く伸ばせます。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習の別建てなしで、月額20,000円（面談のみ）〜120,000円（税込・月4セット）の5プラン、または単発添削1答案3,000円から選べます。"),
        ],
    },
    {
        "slug": "kyodai-shakai",
        "univ": "京都大学",
        "univ_hub": "/specialty/kyodai/",
        "course_hub": "/online-juku/kyodai/",
        "title": "京大の社会（日本史・世界史・地理）対策｜論述と一問一答の配分｜黒田塾",
        "h1": "京都大学の社会（日本史・世界史・地理）対策｜論述・知識問題の仕上げ方",
        "desc": "京大の日本史・世界史・地理は、精度の高い用語知識と本格的な論述問題の両輪で得点差がつきます。東大教育学部卒の代表・黒田清友が、週次計画と論述添削を1対1で指導します。",
        "lead": "京大文系の社会は1科目90分で、細かい用語・史料知識と本格的な論述の両方が問われます。黒田塾では知識の抜けを週次テストで潰しつつ、論述答案を1対1で添削します。",
        "points": [
            ("日本史（史料・文化史の精度＋200字級論述）", "時代背景と因果を問う論述と、文化史・史料を含む正確な用語記述の両立が必要です。教科書記述の正確な理解をベースに、論述の要素出しを添削で磨きます。"),
            ("世界史（300字級の大論述＋地域・時代横断）", "京大世界史は300字クラスの大論述が2題出題されるのが大きな特徴です。出題テーマの時代枠と地域枠を正確に押さえ、複数の出来事を因果で結ぶ設計図を作ってから清書します。"),
            ("地理（自然・人文の統合記述＋統計読解）", "統計・地形図の読み取りから地域構造を説明する論述が軸です。系統地理の原則を地誌の具体例へ結びつけて説明する練習を過去問で繰り返します。"),
            ("知識インプットと論述添削の週次配分", "知識が固まるまで論述を後回しにすると本番に間に合いません。通史の復習範囲と対応する過去問論述を毎週セットで回す計画を組みます。"),
        ],
        "faqs": [
            ("京大の世界史・日本史・地理のどれでも対応できますか？", "はい、日本史・世界史・地理の3科目すべてに対応しています。論述添削と知識定着の週次管理を1対1で行います。"),
            ("論述添削だけ単発でお願いすることもできますか？", "はい、単発添削（1答案3,000円）や体験授業（60分3,000円）、45分の無料相談（0円）から試せます。"),
            ("入塾金や季節講習の追加費用はかかりますか？", "入塾金は0円、夏期・冬期などの季節講習の別建て費用もありません。料金の正本は/pricing/をご確認ください。"),
        ],
    },
]


UNIV_CLUSTER_MAP = [
    ("todai", "東京大学", "/specialty/todai/", "/online-juku/todai/", [
        ("/specialty/todai/", "東大入試対策"), ("/specialty/todai-eigo/", "東大英語"),
        ("/specialty/todai-sugaku/", "東大数学"), ("/specialty/todai-kokugo/", "東大国語"),
        ("/specialty/todai-shakai/", "東大社会"),
    ], True),
    ("kyodai", "京都大学", "/specialty/kyodai/", "/online-juku/kyodai/", [
        ("/specialty/kyodai/", "京大入試対策"), ("/specialty/kyodai-eigo/", "京大英語"),
        ("/specialty/kyodai-sugaku/", "京大数学"), ("/specialty/kyodai-kokugo/", "京大国語"),
        ("/specialty/kyodai-shakai/", "京大社会"),
    ], True),
    ("hitotsubashi", "一橋大学", "/specialty/hitotsubashi/", "/online-juku/ichibashi-titech/", [
        ("/specialty/hitotsubashi/", "一橋大対策"), ("/kokuritsu-koryaku/hitotsubashi-eigo/", "一橋英語"),
        ("/kokuritsu-koryaku/hitotsubashi-sugaku/", "一橋数学"), ("/kokuritsu-koryaku/hitotsubashi-kokugo/", "一橋国語"),
        ("/kokuritsu-koryaku/hitotsubashi-shakai/", "一橋社会"),
    ], True),
    ("tokyo-kagaku", "東京科学大学", "/specialty/tokyo-kagaku/", "/online-juku/ichibashi-titech/", [
        ("/specialty/tokyo-kagaku/", "東京科学大対策"), ("/kokuritsu-koryaku/isct-eigo/", "東京科学大英語"),
        ("/kokuritsu-koryaku/isct-sugaku/", "東京科学大数学"), ("/online-juku/ichibashi-titech/", "一橋・東京科学大コース"),
    ], True),
    ("osaka", "大阪大学・大阪公立大", "/specialty/osaka/", "/online-juku/kyutei/", [
        ("/specialty/osaka/", "阪大対策"), ("/kokuritsu-koryaku/osaka-eigo/", "阪大英語"),
        ("/kokuritsu-koryaku/osaka-sugaku/", "阪大数学"), ("/online-juku/kyutei/", "旧帝大合格コース"),
    ], True),
    ("nagoya", "名古屋大学", "/specialty/nagoya/", "/online-juku/kyutei/", [
        ("/specialty/nagoya/", "名大対策"), ("/kokuritsu-koryaku/nagoya-eigo/", "名大英語"),
        ("/kokuritsu-koryaku/nagoya-sugaku/", "名大数学"), ("/online-juku/kyutei/", "旧帝大合格コース"),
    ], True),
    ("kyushu", "九州大学", "/specialty/kyushu/", "/online-juku/kyutei/", [
        ("/specialty/kyushu/", "九大対策"), ("/kokuritsu-koryaku/kyushu-eigo/", "九大英語"),
        ("/kokuritsu-koryaku/kyushu-sugaku/", "九大数学"), ("/online-juku/kyutei/", "旧帝大合格コース"),
    ], True),
    ("tohoku", "東北大学", "/specialty/tohoku/", "/online-juku/kyutei/", [
        ("/specialty/tohoku/", "東北大対策"), ("/kokuritsu-koryaku/tohoku-eigo/", "東北大英語"),
        ("/kokuritsu-koryaku/tohoku-sugaku/", "東北大数学"), ("/online-juku/kyutei/", "旧帝大合格コース"),
    ], True),
    ("hokudai", "北海道大学", "/specialty/hokudai/", "/online-juku/kyutei/", [
        ("/specialty/hokudai/", "北大対策"), ("/kokuritsu-koryaku/hokkaido-eigo/", "北大英語"),
        ("/kokuritsu-koryaku/hokkaido-sugaku/", "北大数学"), ("/online-juku/kyutei/", "旧帝大合格コース"),
    ], True),
    ("waseda", "早稲田大学", "/specialty/waseda/", "/online-juku/sokei/", [
        ("/specialty/waseda/", "早稲田対策"), ("/specialty/waseda-eigo/", "早稲田英語"),
        ("/specialty/waseda-kokugo/", "早稲田国語"), ("/specialty/waseda-nihonshi/", "早稲田日本史"),
        ("/specialty/waseda-sekaishi/", "早稲田世界史"), ("/online-juku/sokei/", "早慶合格コース"),
    ], False),
    ("keio", "慶應義塾大学", "/specialty/keio/", "/online-juku/sokei/", [
        ("/specialty/keio/", "慶應対策"), ("/specialty/keio-eigo/", "慶應英語"),
        ("/specialty/keio-nihonshi/", "慶應日本史"), ("/specialty/keio-sekaishi/", "慶應世界史"),
        ("/specialty/keio-hogaku-shoronbun/", "慶應小論文"), ("/online-juku/sokei/", "早慶合格コース"),
    ], False),
    ("meiji", "明治大学", "/specialty/meiji/", "/online-juku/march/", [
        ("/specialty/meiji/", "明治大対策"), ("/specialty/meiji-eigo/", "明治英語"),
        ("/specialty/meiji-sugaku/", "明治数学"), ("/online-juku/march/", "MARCH合格コース"),
    ], False),
    ("aoyama", "青山学院大学", "/specialty/aoyama-gakuin/", "/online-juku/march/", [
        ("/specialty/aoyama-gakuin/", "青学対策"), ("/specialty/aoyama-gakuin-eigo/", "青学英語"),
        ("/online-juku/march/", "MARCH合格コース"), ("/specialty/march/", "MARCH完全対策"),
    ], False),
    ("rikkyo", "立教大学", "/specialty/rikkyo/", "/online-juku/march/", [
        ("/specialty/rikkyo/", "立教大対策"), ("/specialty/rikkyo-eigo/", "立教英語"),
        ("/online-juku/march/", "MARCH合格コース"), ("/specialty/march/", "MARCH完全対策"),
    ], False),
    ("chuo", "中央大学", "/specialty/chuo/", "/online-juku/march/", [
        ("/specialty/chuo/", "中央大対策"), ("/specialty/chuo-eigo/", "中央英語"),
        ("/specialty/chuo-sugaku/", "中央数学"), ("/online-juku/march/", "MARCH合格コース"),
    ], False),
    ("hosei", "法政大学", "/specialty/hosei/", "/online-juku/march/", [
        ("/specialty/hosei/", "法政大対策"), ("/specialty/hosei-eigo/", "法政英語"),
        ("/specialty/hosei-sugaku/", "法政数学"), ("/online-juku/march/", "MARCH合格コース"),
    ], False),
    ("kansai", "関西大学", "/specialty/kansai/", "/online-juku/kankandoritsu/", [
        ("/specialty/kansai/", "関西大対策"), ("/online-juku/kankandoritsu/", "関関同立合格コース"),
        ("/specialty/kankandoritsu/", "関関同立完全対策"),
    ], False),
    ("kwansei", "関西学院大学", "/specialty/kwansei-gakuin/", "/online-juku/kankandoritsu/", [
        ("/specialty/kwansei-gakuin/", "関学対策"), ("/online-juku/kankandoritsu/", "関関同立合格コース"),
        ("/specialty/kankandoritsu/", "関関同立完全対策"),
    ], False),
    ("doshisha", "同志社大学", "/specialty/doshisha/", "/online-juku/kankandoritsu/", [
        ("/specialty/doshisha/", "同志社大対策"), ("/specialty/doshisha-sugaku/", "同志社数学"),
        ("/online-juku/kankandoritsu/", "関関同立合格コース"), ("/specialty/kankandoritsu/", "関関同立完全対策"),
    ], False),
    ("ritsumeikan", "立命館大学", "/specialty/ritsumeikan/", "/online-juku/kankandoritsu/", [
        ("/specialty/ritsumeikan/", "立命館大対策"), ("/online-juku/kankandoritsu/", "関関同立合格コース"),
        ("/specialty/kankandoritsu/", "関関同立完全対策"),
    ], False),
]


def _page_title(txt: str, fallback: str) -> str:
    m = re.search(r"<title>(.*?)</title>", txt, re.S)
    if not m:
        return fallback
    t = re.sub(r"\s+", " ", m.group(1)).strip()
    return t.split("｜")[0].strip() or fallback


def step14a_create_missing_subject_pages() -> int:
    tpl = (SPEC / "todai-kokugo" / "index.html").read_text(encoding="utf-8")
    # Extract stylesheet links and canonical org/teacher/website nodes from template
    css_links = "".join(re.findall(r'<link[^>]+rel="stylesheet"[^>]*>', tpl))
    header_m = re.search(r"<header>.*?</header>", tpl, re.S)
    footer_m = re.search(r"<footer>.*?</footer>", tpl, re.S)
    assert header_m and footer_m, "header/footer missing in template"
    header_html = header_m.group(0)
    footer_html = footer_m.group(0)

    # Extract #website, #organization, #teacher from template JSON-LD
    ld_m = re.search(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', tpl, re.S)
    assert ld_m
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
            f"「{spec['h1']}」のページを見ました。学年と現状の模試・過去問の課題を伝えるので、対策と添削の進め方を相談したいです。［サイト:/specialty/{spec['slug']}/］"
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

        points_html = "".join(
            f"<section><h2>{pt_h}</h2><p>{pt_b}</p></section>"
            for pt_h, pt_b in spec["points"]
        )
        faq_html = "".join(
            f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
            for q, a in spec["faqs"]
        )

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
            '<h2>黒田塾での受講プランと年間総額（入塾金0円・季節講習なし）</h2>'
            '<p class="s58-island">東大教育学部卒の代表・黒田清友が全回1対1で担当します。入塾金は0円、夏期・冬期講習の別建て費用もありません（市販教材費のみ実費）。</p>'
            '<div class="table-scroll"><table class="guide-table">'
            '<caption>黒田塾の料金プラン（税込・月4セット／正本は/pricing/）</caption>'
            '<thead><tr><th scope="col">プラン</th><th scope="col">内容</th><th scope="col">料金（税込）</th></tr></thead>'
            '<tbody>'
            '<tr><th scope="row">面談のみ</th><td>学習計画・復習管理の面談30分×月4回</td><td>月額 20,000円</td></tr>'
            '<tr><th scope="row">授業のみ（週1回）</th><td>個別授業60分×月4回</td><td>月額 40,000円</td></tr>'
            '<tr><th scope="row">面談＋授業（週1〜3回）</th><td>面談30分＋授業60分×週1〜3回</td><td>週1: 55,000円／週2: 90,000円／週3: 120,000円</td></tr>'
            '<tr><th scope="row">単発メニュー</th><td>添削1答案 3,000円／体験授業60分 3,000円／スポット相談60分 12,000円</td><td>無料面談45分 0円</td></tr>'
            '</tbody></table></div>'
            '<p>12か月一括前払いは2か月分無料です。大学二次試験の理科は指導対象外です。詳細は<a href="/pricing/">料金・プラン</a>をご確認ください。</p>'
            '</section>'
            '<section id="faq"><h2>よくある質問</h2>'
            f'{faq_html}'
            '</section>'
            '<section id="line-consultation-cta">'
            '<h2>45分の無料相談・答案添削のご相談（公式LINE）</h2>'
            f'<p>過去問の答案写真や模試の成績表をもとに、今後の勉強順を整理します。'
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


def step14b_wire_all_target_specialty_pages() -> int:
    updated = 0
    for p in sorted(SPEC.iterdir()):
        if not p.is_dir():
            continue
        name = p.name
        fp = p / "index.html"
        if not fp.exists():
            continue

        matched_entry = None
        for pref, u_label, u_hub, c_hub, links, is_national in UNIV_CLUSTER_MAP:
            if name == pref or name.startswith(pref + "-"):
                matched_entry = (u_label, u_hub, c_hub, links, is_national)
                break

        is_med = "igaku" in name
        if not matched_entry and not is_med:
            continue

        orig = fp.read_text(encoding="utf-8")
        if 'id="univ-subject-cluster-nav"' in orig:
            continue

        rel = f"/specialty/{name}/"
        short_title = _page_title(orig, name)

        if matched_entry:
            u_label, u_hub, c_hub, links, is_national = matched_entry
            if is_med:
                links = list(links) + [("/online-juku/igakubu/", "医学部合格コース（二次理科除く）"), ("/specialty/igakubu-juku/", "医学部完全対策")]
        else:
            u_label = "医学部・地方国立大医学部"
            is_national = True
            links = [
                ("/online-juku/igakubu/", "医学部合格コース（二次理科除く）"),
                ("/specialty/igakubu-juku/", "医学部完全対策"),
                ("/specialty/igakubu-kokkouritsu/", "国公立医学部配点データ"),
                ("/specialty/igakubu-shiritsu/", "私立医学部併願判断"),
                ("/specialty/igakubu-eigo/", "医学部英語"),
                ("/specialty/igakubu-sugaku/", "医学部数学"),
                ("/specialty/igakubu-shouronbun/", "医学部小論文"),
                ("/specialty/igakubu-mensetsu/", "医学部面接"),
            ]

        link_html = " ／ ".join(f'<a href="{href}">{lbl}</a>' for href, lbl in links if href != rel)
        scope_note = (
            "英語・数学・国語・社会・小論文・面接と共通テスト基礎理科まで1対1で対策します（大学二次試験の理科は対象外）。"
            if (is_national or is_med)
            else "学部・方式ごとの配点と出題傾向に合わせて、英語・数学・国語・地歴・小論文を1対1で対策します（大学二次試験の理科は対象外）。"
        )
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。志望学部・現状の模試や過去問の課題を伝えるので、教科別の対策順を相談したいです。［サイト:{rel}］"
        )

        block = (
            '<section id="univ-subject-cluster-nav">'
            f'<h2>{u_label}の科目別対策・共通テスト・記述添削と無料ツール</h2>'
            f'<p class="s58-island">{scope_note}</p>'
            f'<p>{u_label}の関連対策：{link_html}</p>'
            '<ul>'
            '<li><a href="/kyotsu/">共通テスト全12科目対策</a> ／ <a href="/study-guides/kyotsu-rika-kiso/">理科基礎</a> ／ <a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025比較</a></li>'
            '<li><a href="/kokuritsu-koryaku/">難関国公立の二次試験攻略</a> ／ <a href="/kijutsu/">記述・論述の型（全14テーマ）</a></li>'
            '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野・印刷用）</a> ／ <a href="/tools/benkyo-keikaku/">勉強計画表自動作成（無料ツール）</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（入塾金0円・45分無料相談）</a></li>'
            '</ul>'
            f'<p>志望学部・教科別の優先順位や過去問添削（単発1答案3,000円〜）は、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="spec-cluster-{name}">公式LINE（@670gzfpd）で無料相談する</a>'
            '（相談だけでも歓迎・原則24時間以内に代表の黒田が直接返信）からご相談ください。</p>'
            '</section>'
        )

        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def main() -> None:
    c_new = step14a_create_missing_subject_pages()
    c_wire = step14b_wire_all_target_specialty_pages()
    print(f"Step 14 (new_subject_pages={c_new}, wired_univ_faculty_pages={c_wire})")


if __name__ == "__main__":
    main()
