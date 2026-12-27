#!/usr/bin/env python3
"""
Step 24 (共通テスト全19科目完全網羅＋大学・学部別「対策」「2次試験対策」title徹底改造, idempotent):
- 24-A: Create 11 missing exact-match /kyotsu/ pages:
        eigo-reading, eigo-listening, gendai-shakai,
        butsuri-kiso, kagaku-kiso, seibutsu-kiso, chigaku-kiso,
        butsuri, kagaku, seibutsu, chigaku.
        Upgrade /kyotsu/joho/ title from 「共テ情報I」 -> 「共通テスト情報I」.
        Add complete 23-subject cross-link hub block on /kyotsu/, /kyotsu/eigo/, /kyotsu/rika/, /kyotsu/seikei/.
- 24-B: Upgrade /kokuritsu-koryaku/ title to include 「国公立 2次試験対策」.
        Systematically upgrade boilerplate /specialty/ <title> & og:title tags across
        national/public universities & faculties (injecting 「2次試験・共通テスト」 & 「対策」)
        and private university faculties (replacing generic 「東大卒塾長が直接指導」 boilerplate
        with 「対策｜入試傾向・過去問・勉強法」), guaranteeing 0 duplicate titles.
Idempotent: running twice produces 0 diffs.
"""
import json
import pathlib
import re
from urllib.parse import quote

ROOT = pathlib.Path("public")
KYOTSU = ROOT / "kyotsu"
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

GA4_SNIPPET = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-QBX05P7M5T"></script>'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    'gtag("js",new Date());gtag("config","G-QBX05P7M5T");</script>'
)

NEW_KYOTSU_PAGES = [
    {
        "slug": "eigo-reading",
        "name": "共通テスト英語リーディング",
        "title": "共通テスト英語リーディング対策｜80分の時間配分と大問別攻略法｜黒田塾",
        "h1": "共通テスト英語リーディング対策｜80分で最後まで読み切る時間配分と解法手順",
        "desc": "共通テスト英語リーディング（80分・100点）の対策ガイド。情報検索・論説文の読み方、大問別の目標時間配分、過去問・予想問題演習の進め方を東大教育学部卒の代表・黒田清友が解説します。",
        "lead": "共通テスト英語リーディングは80分で膨大な英文と図表を処理する速読・情報処理試験です。設問先読みと大問別の撤退ラインを固定するだけで、点数が大きく安定します。",
        "points": [
            ("80分の大問別タイムスケジュールを本番前に固定する", "前半の情報検索系で時間を貯金し、後半の複数資料・長文論説に十分な時間を残す配分を模試・予想問題で毎回同じルールで検証します。"),
            ("全訳しない「設問根拠ピンポイント読解」を徹底", "設問のキーワードを先に確認し、段落の主張・対比・具体例の構造から根拠箇所だけを正確に照合する読み方へ切り替えます。"),
            ("語彙・熟語＋音読シャドーイングで返り読みをなくす", "単語の即答スピードと英語の語順のまま理解する処理速度を毎日の音読ルーティンで底上げします。"),
        ],
        "scope_note": "",
        "faqs": [
            ("共通テスト英語リーディングで時間が足りなくなります。何から変えるべきですか？", "まず大問ごとの制限時間を決め、1問に90秒以上詰まったら仮マークして進むルールを徹底しつつ、単語即答力とパラグラフリーディングを並行して鍛えます。"),
            ("英語リーディングとリスニングを両方見てもらえますか？", "はい、リーディング・リスニングともに毎日の学習計画から過去問分析まで1対1で指導しています。"),
            ("45分無料相談だけでも利用できますか？", "はい、公式LINE（@670gzfpd）から45分無料面談（0円）をご予約いただけます。無理な勧誘はしません。"),
        ],
    },
    {
        "slug": "eigo-listening",
        "name": "共通テスト英語リスニング",
        "title": "共通テスト英語リスニング対策｜1回読み後半・先読みの攻略法｜黒田塾",
        "h1": "共通テスト英語リスニング対策｜1回読み（第3〜6問）と先読み手順で8割超を狙う",
        "desc": "共通テスト英語リスニング（30分・100点）の対策ガイド。配点の大きい1回読み後半（第3〜6問）の攻略法、選択肢の先読み手順、毎日のディクテーション・シャドーイング法を解説します。",
        "lead": "共通テスト英語リスニングは配点の過半が「1回読み」の後半問題に集中しています。先読みの型と音声変化の聞き取り訓練を積めば、短期間でも得点源に変えられます。",
        "points": [
            ("第3〜6問（1回読み）の先読みルーティンを固定する", "音声が流れる前の数秒で設問の主語・条件・図表の軸を確認し、「何を聞き取るか」を絞った状態で音声を待ち受けます。"),
            ("音の連結・脱落（リンキング）をスクリプト音読で潰す", "聞き取れない原因の多くは単語不足ではなく音声変化です。過去問スクリプトを使ったオーバーラッピングとシャドーイングを毎日15分継続します。"),
            ("メモ取りのルール化（特に第5問・第6問）", "複数話者の意見対立やワークシート穴埋めでは、話者ごとの記号（A/B、＋/−）を決めて最小限のメモで整理します。"),
        ],
        "scope_note": "",
        "faqs": [
            ("リスニング対策は毎日どれくらいやれば伸びますか？", "毎日15〜20分の音声学習（過去問・模試音声の精聴＋シャドーイング）を継続するのが最も効果的です。"),
            ("リーディングとリスニングの配点比率が違う大学にも対応できますか？", "はい、志望校の換算配点に合わせてリーディング・リスニングの学習比重を個別に設計します。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "gendai-shakai",
        "name": "共通テスト現代社会・公共",
        "title": "共通テスト現代社会・公共対策｜時事・統計資料と頻出テーマ攻略｜黒田塾",
        "h1": "共通テスト現代社会・公共対策｜新課程「公共」の資料読解・政治経済・倫理を攻略",
        "desc": "共通テスト現代社会（新課程「公共」）の対策ガイド。民主政治・憲法・経済の仕組み・国際社会・統計資料の読み取り方と、短期間で8割超を狙う学習計画を黒田塾が解説します。",
        "lead": "旧課程の「現代社会」は新課程で「公共（公共、倫理／公共、政治・経済）」へ再編されました。用語暗記だけでなく、憲法・経済データ・時事資料を読み解く思考力が得点差を生みます。",
        "points": [
            ("「現代社会」と新課程「公共」の出題範囲の重なりを押さえる", "基本的人権・三権分立・需要と供給・金融政策・社会保障・国際機構といった核テーマは共通しており、過去問の良問も演習素材として活かせます。"),
            ("資料・グラフ・会話文の根拠照合で失点を防ぐ", "知識だけで即断せず、グラフの単位・増減率・設問の前提条件を丁寧に確認する手順を過去問演習で固めます。"),
            ("他科目とのバランスを考えた最小時間・最大得点設計", "理系や他科目負担の大きい受験生でも、1冊の講義系参考書＋過去問・予想問題演習で効率よく8割以上を狙える週次計画を組みます。"),
        ],
        "scope_note": "",
        "faqs": [
            ("「公共、政治・経済」と「公共、倫理」のどちらを選ぶべきですか？", "志望校の受験可能科目と、計算・時事系が得意か思想・読解系が得意かで変わります。45分無料相談で一緒に選定できます。"),
            ("社会科1科目だけでも計画管理をお願いできますか？", "はい、社会科の対策を含む共通テスト全科目の週間計画管理・個別指導に対応しています。"),
            ("料金プランを教えてください。", "入塾金0円・季節講習別建てなしで、月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
        ],
    },
    {
        "slug": "butsuri-kiso",
        "name": "共通テスト物理基礎",
        "title": "共通テスト物理基礎対策｜力学・波・電気の30分得点戦略｜黒田塾",
        "h1": "共通テスト物理基礎対策｜力学・熱・波・電気の公式理解とグラフ読解で満点を狙う",
        "desc": "共通テスト物理基礎（30分・50点）の対策ガイド。文系受験生でも高得点が狙える力学・波・電気の公式整理、実験グラフの読み方、過去問演習の進め方を黒田塾が解説します。",
        "lead": "共通テスト物理基礎は範囲がコンパクトで、公式の意味とグラフの傾き・面積の読み方さえ押さえれば文系受験生でも8割〜満点を安定して狙える科目です。",
        "points": [
            ("暗記量を減らし「v-tグラフ・力のつり合い・エネルギー保存」を軸にする", "公式を丸暗記せず、図とグラフで現象をイメージできるように整理すると初見の実験問題でも迷わなくなります。"),
            ("波（定常波・気柱共鳴）と電気（オームの法則・電力）の頻出型を完答", "毎年出題されやすい定型計算と単位換算を問題集1冊で反復し、計算ミスをゼロにします。"),
            ("もう1科目の理科基礎と合わせた60分の時間配分", "化学基礎・生物基礎・地学基礎との組み合わせで30分ずつ確実に解き切るペース配分を定着させます。"),
        ],
        "scope_note": "黒田塾は大学受験の理科基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）の学習計画・基礎指導に対応しています（大学二次試験の理科は対象外）。",
        "faqs": [
            ("文系で物理基礎を選ぶメリットはありますか？", "暗記量が最も少なく、計算とグラフの型を一度理解すれば直前期の復習コストが非常に軽い点が強みです。"),
            ("物理基礎ともう1科目の理科基礎をセットで相談できますか？", "はい、志望校の必要科目と相性に合わせて最適な2科目の組み合わせと学習計画を設計します。"),
            ("無料相談はLINEから申し込めますか？", "はい、公式LINE（@670gzfpd）から45分無料面談（0円）をご予約いただけます。"),
        ],
    },
    {
        "slug": "kagaku-kiso",
        "name": "共通テスト化学基礎",
        "title": "共通テスト化学基礎対策｜モル計算・酸塩基・酸化還元の攻略法｜黒田塾",
        "h1": "共通テスト化学基礎対策｜物質量（モル）・中和滴定・酸化還元で高得点を取る手順",
        "desc": "共通テスト化学基礎（30分・50点）の対策ガイド。つまずきやすいモル計算・中和滴定・酸化還元反応の整理法と、短期間で8割超を狙う演習ルートを黒田塾が解説します。",
        "lead": "共通テスト化学基礎は「物質量（モル）」「酸と塩基（中和滴定）」「酸化還元（電池・金属のイオン化傾向）」の3本柱を正確に押さえれば、高得点が安定する科目です。",
        "points": [
            ("物質量（モル）の換算を1つの軸で統一する", "質量・気体体積・粒子数・モル濃度の変換を毎回単位付きで立式する習慣をつけると、中和・酸化還元計算まで一気に解けるようになります。"),
            ("周期表・化学結合・イオン化傾向の知識を確実に得点源にする", "知識問題でのケアレスミスをなくすため、頻出事項を薄い参考書1冊で繰り返し確認します。"),
            ("実験操作（器具の使い方・滴定曲線）の定番問題を網羅", "ホールピペット・ビュレット・指示薬の変色域など、共通テスト定番の実験設問を過去問で仕上げます。"),
        ],
        "scope_note": "黒田塾は大学受験の理科基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）の学習計画・基礎指導に対応しています（大学二次試験の理科は対象外）。",
        "faqs": [
            ("化学基礎のモル計算が苦手でも間に合いますか？", "はい、単位を揃える基本手順に絞って演習すれば数週間で計算問題の苦手意識を解消できます。"),
            ("化学基礎と生物基礎・地学基礎のどれと組み合わせるのがよいですか？", "文系では化学基礎＋生物基礎、または化学基礎＋地学基礎が多く、暗記と計算のバランスで選べます。"),
            ("入塾金や季節講習の追加費用はありますか？", "入塾金0円・季節講習の別建て費用なしです。料金の正本は/pricing/をご確認ください。"),
        ],
    },
    {
        "slug": "seibutsu-kiso",
        "name": "共通テスト生物基礎",
        "title": "共通テスト生物基礎対策｜実験考察・グラフ読解で満点を狙う手順｜黒田塾",
        "h1": "共通テスト生物基礎対策｜体内環境・免疫・生態系と実験考察問題の攻略法",
        "desc": "共通テスト生物基礎（30分・50点）の対策ガイド。計算負担が少なく文系受験生に人気の生物基礎で、用語暗記から実験考察・グラフ読解まで8割〜満点を狙う手順を解説します。",
        "lead": "共通テスト生物基礎は計算問題が少なく取り組みやすい一方、近年は「初見の実験データ・グラフから論理的に推論する問題」が増えており、対照実験の読み方が鍵になります。",
        "points": [
            ("細胞・遺伝子・体内環境（ホルモン・免疫）・生態系の4分野を体系整理", "用語をバラバラに覚えず、フィードバック調節や免疫の流れを矢印図でつなげて理解します。"),
            ("実験考察問題では「対照実験の条件差」を最初に確認する", "実験群と対照群で何が1つだけ違うのかをマーキングすれば、初見のグラフでも選択肢の誤りを論理的に切れます。"),
            ("過去問・予想問題で30分以内の読み切りリズムを作る", "文章量が増えても焦らず処理できるよう、設問のリード文から先に要点をつかむ練習を重ねます。"),
        ],
        "scope_note": "黒田塾は大学受験の理科基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）の学習計画・基礎指導に対応しています（大学二次試験の理科は対象外）。",
        "faqs": [
            ("生物基礎はいつから始めれば間に合いますか？", "他科目との兼ね合いによりますが、夏〜秋に講義系1冊＋問題集1冊を回し、秋後半から過去問・予想問題演習に入ると安定して8割超を狙えます。"),
            ("理科基礎2科目の学習計画をまとめて相談できますか？", "はい、英数国社・情報Iを含めた共通テスト全体の時間配分と週次計画を45分無料面談で整理します。"),
            ("小中高生の面談は保護者同席が必要ですか？", "はい、小中高生の無料面談は保護者の同席をお願いしています。"),
        ],
    },
    {
        "slug": "chigaku-kiso",
        "name": "共通テスト地学基礎",
        "title": "共通テスト地学基礎対策｜短期間で8割〜9割を狙う暗記と図表攻略｜黒田塾",
        "h1": "共通テスト地学基礎対策｜地球・気象・宇宙の頻出図表と短期高得点ロードマップ",
        "desc": "共通テスト地学基礎（30分・50点）の対策ガイド。学習負担が軽く文系受験生が短期間で8〜9割を狙いやすい地学基礎の分野別攻略法と参考書ルートを黒田塾が解説します。",
        "lead": "共通テスト地学基礎は学習範囲がコンパクトで、地震・火山・地層・大気と海洋・宇宙の基本図表を正確に押さえれば、少ない学習時間で高得点を狙えるコスパの高い科目です。",
        "points": [
            ("固体地球（プレート・地震・火山）と地層の読み取りを最優先", "柱状図の対比や火成岩の分類表は毎年のように出題されるため、図表ベースで完璧にします。"),
            ("大気・海洋・天気図と宇宙（HR図・宇宙膨張）の定番計算を押さえる", "飽和水蒸気量・大森公式・恒星の明るさなど限られた計算パターンを確実に得点源にします。"),
            ("独学でも進めやすい1冊完結＋過去問10年分演習", "学校で履修していない受験生でも、講義系参考書1冊と過去問演習で短期間に仕上げる計画を組めます。"),
        ],
        "scope_note": "黒田塾は大学受験の理科基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）の学習計画・基礎指導に対応しています（大学二次試験の理科は対象外）。",
        "faqs": [
            ("学校で地学基礎を履修していなくても独学で受験できますか？", "はい、範囲が狭く参考書も充実しているため、計画的に進めれば独学＋週次進捗管理で十分に高得点を狙えます。"),
            ("地学基礎と相性のよいもう1科目は何ですか？", "文系では生物基礎＋地学基礎、または化学基礎＋地学基礎の組み合わせが一般的です。"),
            ("無料相談だけでも大丈夫ですか？", "はい、相談だけでも歓迎で、無理な勧誘はしません。公式LINE（@670gzfpd）からご予約ください。"),
        ],
    },
    {
        "slug": "butsuri",
        "name": "共通テスト物理",
        "title": "共通テスト物理対策｜60分の時間配分・参考書ルートと全体得点戦略｜黒田塾",
        "h1": "共通テスト物理対策｜力学・電磁気・波・熱・原子の時間配分と全体得点計画",
        "desc": "共通テスト物理（60分・100点）の対策ガイド。小問集合から力学・電磁気・波・熱・原子の時間配分、定性問題・実験考察の攻略法と、英数国社・情報Iを含めた共通テスト全体の得点戦略を解説します。",
        "lead": "共通テスト物理は60分で力学・電磁気・波動・熱力学・原子を処理する試験で、公式計算だけでなく「現象の定性的な理解・実験データの解釈」が問われます。",
        "points": [
            ("力学・電磁気の配点比重を押さえた60分タイム設計", "大問ごとの制限時間（12〜15分目安）を決め、計算が重い設問で止まらず全問に目を通すルールを固定します。"),
            ("定性問題（グラフ選択・実験考察）は「次元チェックと極限確認」で検算", "文字式の単位・次元と、変数を0や∞にしたときの挙動を確認するだけで、選択肢の誤りを高確率で見抜けます。"),
            ("英数国・社会・情報Iを含めた理系共通テスト全体の得点戦略", "物理単独に偏らず、理系受験生が落としやすい英語・国語・社会・情報Iと合わせた総得点最大化を計画管理します。"),
        ],
        "scope_note": "※黒田塾の直接指導科目は英語・数学・国語・社会・小論文・面接および基礎理科（中学・高校・大学受験基礎科目）であり、大学二次試験の専門理科は対象外です。理系受験生には英数国社・情報Iの直接指導と、物理を含む全科目の週間学習計画・時間配分管理で伴走します。",
        "faqs": [
            ("黒田塾で共通テスト物理を含む理系の全体計画を相談できますか？", "はい、英数国社・情報Iの直接指導・添削と、物理を含む全科目の週間学習計画・ペース管理に対応しています（大学二次試験の専門理科は対象外）。"),
            ("理系で共通テストの国語・社会・情報Iも対策してもらえますか？", "はい、理系受験生が独学で後回しにしがちな国語・社会・情報I・英語の得点底上げを1対1で徹底サポートします。"),
            ("まずは無料相談で全体の勉強計画を見てもらえますか？", "はい、45分無料面談で志望校の配点から逆算した全科目スケジュールを一緒に整理します。"),
        ],
    },
    {
        "slug": "kagaku",
        "name": "共通テスト化学",
        "title": "共通テスト化学対策｜理論・無機・有機の配分と演習計画｜黒田塾",
        "h1": "共通テスト化学対策｜理論計算・無機・有機・高分子を60分で解き切る戦略",
        "desc": "共通テスト化学（60分・100点）の対策ガイド。理論・無機・有機・高分子のバランス配分、計算スピードを落とさない演習手順と、英数国社・情報Iを含めた理系全体の得点設計を解説します。",
        "lead": "共通テスト化学は60分に対して設問数・計算量が多く、無機・有機の知識問題で時間を貯金し、理論化学と実験考察に時間を使う設計が不可欠です。",
        "points": [
            ("無機・有機・高分子の知識を即答レベルまで反復して時間を稼ぐ", "沈殿・気体製法・構造決定の定番知識を迷わず処理できれば、後半の理論・融合問題に余裕が生まれます。"),
            ("理論化学の計算は「概算と有効数字」でスピードを上げる", "選択肢の数値幅を確認してから計算桁数を調整するだけで、無駄な筆算時間を大幅に削減できます。"),
            ("英数国社・情報Iを含めた理系共通テスト全体の週間管理", "化学の暗記メンテナンスと並行して、英語・数学・国語・社会・情報Iの得点計画を一貫管理します。"),
        ],
        "scope_note": "※黒田塾の直接指導科目は英語・数学・国語・社会・小論文・面接および基礎理科（中学・高校・大学受験基礎科目）であり、大学二次試験の専門理科は対象外です。理系受験生には英数国社・情報Iの直接指導と、化学を含む全科目の学習計画管理で伴走します。",
        "faqs": [
            ("理系志望で英語・数学の二次添削と共通テスト全体の計画管理をお願いできますか？", "はい、二次試験の英語・数学（数Ⅲ含む）の1対1添削と、共通テスト全科目の週間計画管理に対応しています（大学二次試験の理科は対象外）。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
            ("無料相談では何を確認できますか？", "45分無料面談で現在の模試成績と志望校配点を確認し、本番までの科目別ロードマップを整理します。"),
        ],
    },
    {
        "slug": "seibutsu",
        "name": "共通テスト生物",
        "title": "共通テスト生物対策｜実験考察問題の読み方と時間配分・学習計画｜黒田塾",
        "h1": "共通テスト生物対策｜長文実験考察・グラフ読解を60分で処理する攻略手順",
        "desc": "共通テスト生物（60分・100点）の対策ガイド。長文化する実験考察問題の読み解き方、知識分野の抜け漏れ防止、および英数国社・情報Iを含めた理系・医療系受験生の全体計画を解説します。",
        "lead": "共通テスト生物は、基礎知識の正確さに加えて長い実験リード文と複数のグラフから仮説を検証する読解力が問われる試験です。",
        "points": [
            ("実験考察は「仮説→対照実験の条件→結果」の3段メモで整理", "長いリード文を漫然と読まず、変えた条件と得られた結果だけを余白に箇条書きすると選択肢判断が速くなります。"),
            ("代謝・遺伝情報・発生・応答・生態・進化の基礎知識を穴なく維持", "考察問題の前提となる教科書用語・仕組みを定期的に総復習し、知識問題での取りこぼしを防ぎます。"),
            ("医療・看護・農学・理系志望者の英数国社・情報Iとの両立管理", "生物選択者に多い英語・数学・小論文・面接対策とあわせて、共通テスト全体の総得点を引き上げます。"),
        ],
        "scope_note": "※黒田塾の直接指導科目は英語・数学・国語・社会・小論文・面接および基礎理科（中学・高校・大学受験基礎科目）であり、大学二次試験の専門理科は対象外です。生物選択の受験生には英数国社・小論文・面接の直接指導と、全科目の週間学習計画管理で伴走します。",
        "faqs": [
            ("看護・薬学・農学・医学部志望で生物選択ですが相談できますか？", "はい、英語・数学・国語・社会・小論文・面接の直接指導と、生物を含む全科目の学習計画管理に対応しています（大学二次試験の理科は対象外）。"),
            ("小論文や面接対策も一緒にお願いできますか？", "はい、医療系・国公立の推薦や二次面接・小論文の1対1添削・模擬面接にも対応しています。"),
            ("無料相談はLINEから予約できますか？", "はい、公式LINE（@670gzfpd）から45分無料面談（0円）をご予約いただけます。"),
        ],
    },
    {
        "slug": "chigaku",
        "name": "共通テスト地学",
        "title": "共通テスト地学対策｜天文・地質・気象の頻出分野と学習計画｜黒田塾",
        "h1": "共通テスト地学対策｜固体地球・地史・大気海洋・宇宙の図表と計算攻略",
        "desc": "共通テスト地学（60分・100点）の対策ガイド。受験者数が少なく情報が限られる専門「地学」の頻出分野・過去問活用法と、英数国社・情報Iを含めた全体学習計画を解説します。",
        "lead": "共通テストの専門「地学」は、地質図・天気図・天球図・HR図などの図表解釈と基本計算を正確に積み上げれば、安定して高得点を狙える科目です。",
        "points": [
            ("地質図（走向・傾斜）と地史・古生物の頻出パターンを固める", "毎年配点の大きい地質図の読み取りは、過去問10年分で立体イメージを定着させます。"),
            ("大気・海洋と宇宙（ケプラー・ハッブル・黒体放射）の計算整理", "地学特有の計算問題はパターンが限られるため、公式の導出と単位確認をセットで仕上げます。"),
            ("情報が少ない科目だからこそ週次の進捗管理と全体配分が鍵", "地学の過去問演習ペースを管理しつつ、英語・数学・国語・社会・情報Iの直接指導で総得点を底上げします。"),
        ],
        "scope_note": "※黒田塾の直接指導科目は英語・数学・国語・社会・小論文・面接および基礎理科（中学・高校・大学受験基礎科目）であり、大学二次試験の専門理科は対象外です。地学選択の受験生には英数国社・情報Iの直接指導と、地学を含む全科目の週間学習計画管理で伴走します。",
        "faqs": [
            ("地学選択で近くに相談できる塾がないのですが対応できますか？", "はい、英語・数学・国語・社会・情報Iの直接指導と、地学を含む全科目の週間計画・過去問進捗管理で全国オンライン伴走します（大学二次試験の理科は対象外）。"),
            ("入塾金や季節講習の費用はかかりますか？", "入塾金0円・季節講習の別建て費用なしです。月額20,000円〜120,000円（税込・月4セット）の5プランです。"),
            ("無料相談はLINEのテキストだけでも可能ですか？", "はい、公式LINE（@670gzfpd）でのテキスト相談のみも歓迎です。原則24時間以内に代表の黒田が返信します。"),
        ],
    },
]

ALL_KYOTSU_LINKS = [
    ("/kyotsu/eigo/", "英語（総合）"),
    ("/kyotsu/eigo-reading/", "英語リーディング"),
    ("/kyotsu/eigo-listening/", "英語リスニング"),
    ("/kyotsu/suugaku/", "数学（ⅠA・ⅡBC）"),
    ("/kyotsu/gendaibun/", "現代文"),
    ("/kyotsu/kobun/", "古文"),
    ("/kyotsu/kanbun/", "漢文"),
    ("/kyotsu/nihonshi/", "日本史"),
    ("/kyotsu/sekaishi/", "世界史"),
    ("/kyotsu/chiri/", "地理"),
    ("/kyotsu/gendai-shakai/", "現代社会・公共"),
    ("/kyotsu/rinri/", "倫理（公共・倫理）"),
    ("/kyotsu/seikei/", "政治経済（公共・政経）"),
    ("/kyotsu/butsuri-kiso/", "物理基礎"),
    ("/kyotsu/kagaku-kiso/", "化学基礎"),
    ("/kyotsu/seibutsu-kiso/", "生物基礎"),
    ("/kyotsu/chigaku-kiso/", "地学基礎"),
    ("/kyotsu/butsuri/", "物理"),
    ("/kyotsu/kagaku/", "化学"),
    ("/kyotsu/seibutsu/", "生物"),
    ("/kyotsu/chigaku/", "地学"),
    ("/kyotsu/joho/", "情報I"),
    ("/kyotsu/rika/", "理科（科目選択ガイド）"),
]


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


def step24a_kyotsu_all19() -> tuple:
    css_links, header_html, footer_html, core_nodes = load_template_parts()
    created = 0

    for spec in NEW_KYOTSU_PAGES:
        out_dir = KYOTSU / spec["slug"]
        out_fp = out_dir / "index.html"
        if out_fp.exists():
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        url_path = f'/kyotsu/{spec["slug"]}/'
        full_url = f"https://kurodaschool.jp{url_path}"
        crumbs = [("黒田塾", "/"), ("共通テスト対策", "/kyotsu/"), (spec["name"], url_path)]
        graph = list(core_nodes) + [
            {
                "@type": "BreadcrumbList",
                "@id": f"{full_url}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": n, "item": f"https://kurodaschool.jp{u}"}
                    for i, (n, u) in enumerate(crumbs)
                ],
            },
            {
                "@type": "Article",
                "@id": f"{full_url}#article",
                "headline": spec["h1"],
                "description": spec["desc"],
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
                    for q, a in spec["faqs"]
                ],
            },
        ]
        ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
        crumb_nav = " &rsaquo; ".join(
            f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else f"<span>{n}</span>"
            for i, (n, u) in enumerate(crumbs)
        )
        points_html = "".join(
            f'<div style="margin:1rem 0;padding:1rem;border-left:4px solid #0f172a;background:#f8fafc;">'
            f'<h3 style="margin:0 0 .4rem;font-size:1.05rem;">{pt_t}</h3>'
            f'<p style="margin:0;line-height:1.75;">{pt_b}</p></div>'
            for pt_t, pt_b in spec["points"]
        )
        other_links = "".join(
            f'<a href="{u}" style="display:inline-block;margin:.2rem .4rem .2rem 0;padding:.25rem .6rem;border:1px solid #cbd5e1;border-radius:6px;background:#fff;font-size:.9rem;text-decoration:none;">{lbl}</a>'
            for u, lbl in ALL_KYOTSU_LINKS if u != url_path
        )
        faq_html = "".join(
            f'<details style="margin:.6rem 0;padding:.75rem 1rem;border:1px solid #e2e8f0;border-radius:8px;background:#fff;">'
            f'<summary style="font-weight:700;cursor:pointer;">{q}</summary>'
            f'<p style="margin:.5rem 0 0;">{a}</p></details>'
            for q, a in spec["faqs"]
        )
        scope_p = f'<p style="font-size:.9rem;color:#475569;margin:.75rem 0 0;">{spec["scope_note"]}</p>' if spec["scope_note"] else ""
        line_msg = f'「{spec["name"]}対策」を読みました。共通テストの勉強計画と対策について45分無料相談を希望します。'
        line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
        html = (
            f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{spec["title"]}</title>'
            f'<meta name="description" content="{spec["desc"]}">'
            f'<link rel="canonical" href="{full_url}">'
            f'<meta property="og:title" content="{spec["title"]}">'
            f'<meta property="og:description" content="{spec["desc"]}">'
            f'<meta property="og:url" content="{full_url}">'
            f'<meta property="og:type" content="article">'
            f'<meta property="og:site_name" content="黒田塾">'
            f'<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'
            f'<meta property="og:image" content="https://kurodaschool.jp/og/university-exam.png">'
            f'<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="last-modified" content="{TODAY}">'
            f"{css_links}{GA4_SNIPPET}"
            f'<script type="application/ld+json">{ld_json}</script>'
            f'</head><body>{header_html}<main class="wrap" style="max-width:860px;margin:0 auto;padding:1.5rem 1rem 3rem;">'
            f'<nav aria-label="パンくずリスト" style="font-size:.85rem;color:#64748b;margin-bottom:1rem;">{crumb_nav}</nav>'
            f'<h1>{spec["h1"]}</h1>'
            f'<p style="font-size:1.02rem;line-height:1.8;margin:1rem 0 1.5rem;">{spec["lead"]}</p>'
            f'<section style="margin:1.75rem 0;"><h2>{spec["name"]}で高得点を取る3つの重点手順</h2>{points_html}{scope_p}</section>'
            f'<section style="margin:1.75rem 0;"><h2>共通テスト全科目対策ガイド・無料ツール</h2>'
            f'<div style="margin:.5rem 0 1rem;">{other_links}</div>'
            f'<ul style="line-height:1.9;">'
            f'<li><a href="/data/kyotsu-heikinten/">共通テスト平均点・目標点データ一覧</a></li>'
            f'<li><a href="/tools/benkyo-keikaku/">無料・志望校別 勉強計画自動生成ツール</a></li>'
            f'<li><a href="/daigaku-juken/sankosho-route/level-betsu/">レベル別 参考書ルート一覧</a></li>'
            f'<li><a href="/kokuritsu-koryaku/">国公立 2次試験対策（大学別・科目別記述攻略）</a></li>'
            f"</ul></section>"
            f'<section style="margin:2rem 0;"><h2>よくある質問</h2>{faq_html}</section>'
            f'<section class="card" data-gemini-step="24" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
            f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">45分無料相談・共通テスト計画づくり（公式LINE）</h2>'
            f'<p style="margin:0 0 .8rem;">志望校の配点と現在の模試結果をもとに、東大教育学部卒の代表・黒田清友が1対1で科目別スケジュールを整理します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
            f'<p style="margin:0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
            f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
            f"</section></main>{footer_html}</body></html>"
        )
        out_fp.write_text(html, encoding="utf-8")
        created += 1

    # Upgrade /kyotsu/joho/ title to exact-match 「共通テスト情報I」
    joho_fp = KYOTSU / "joho" / "index.html"
    joho_updated = 0
    if joho_fp.is_file():
        jtxt = joho_fp.read_text(encoding="utf-8")
        if "<title>共テ情報Iの対策" in jtxt:
            new_t = "共通テスト情報Iの対策｜配点25点のプログラミングとデータ分析｜黒田塾"
            jtxt = re.sub(r"<title>.*?</title>", f"<title>{new_t}</title>", jtxt, count=1, flags=re.S)
            jtxt = re.sub(r'(<meta[^>]+property="og:title"[^>]+content=")[^"]*(")', rf"\g<1>{new_t}\g<2>", jtxt)
            jtxt = re.sub(r'(<meta[^>]+content=")[^"]*("[^>]+property="og:title")', rf"\g<1>{new_t}\g<2>", jtxt)
            joho_fp.write_text(jtxt, encoding="utf-8")
            joho_updated = 1

    # Wire full 23-subject grid on /kyotsu/, /kyotsu/eigo/, /kyotsu/rika/, /kyotsu/seikei/
    hubs_wired = 0
    marker = "<!-- gemini-step24-kyotsu-all:start -->"
    for rel in ("index.html", "eigo/index.html", "rika/index.html", "seikei/index.html"):
        fp = KYOTSU / rel
        if not fp.is_file():
            continue
        txt = fp.read_text(encoding="utf-8")
        if marker in txt:
            continue
        self_u = "/kyotsu/" if rel == "index.html" else f'/kyotsu/{rel.split("/")[0]}/'
        chips = "".join(
            f'<a href="{u}" style="display:inline-block;margin:.25rem .4rem .25rem 0;padding:.3rem .65rem;border:1px solid #cbd5e1;border-radius:6px;background:#fff;font-size:.9rem;text-decoration:none;">共通テスト{lbl}</a>'
            for u, lbl in ALL_KYOTSU_LINKS if u != self_u
        )
        block = (
            f"\n{marker}\n"
            '<section class="card" data-gemini-step="24-kyotsu" style="margin:1.75rem 0;padding:1.2rem;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc;">'
            '<h2 style="font-size:1.15rem;margin:0 0 .5rem;">共通テスト 全科目別対策一覧（英数国社・理科基礎・専門理科・情報I）</h2>'
            f'<div style="margin:.4rem 0 0;">{chips}</div>'
            '</section>\n<!-- gemini-step24-kyotsu-all:end -->\n'
        )
        idx = txt.rfind("</main>")
        if idx != -1:
            fp.write_text(txt[:idx] + block + txt[idx:], encoding="utf-8")
            hubs_wired += 1

    return created, joho_updated, hubs_wired


def _replace_title_and_og(html: str, new_title: str) -> str:
    html = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", html, count=1, flags=re.S)
    html = re.sub(r'(<meta[^>]+property="og:title"[^>]+content=")[^"]*(")', rf"\g<1>{new_title}\g<2>", html)
    html = re.sub(r'(<meta[^>]+content=")[^"]*("[^>]+property="og:title")', rf"\g<1>{new_title}\g<2>", html)
    return html


def step24b_title_overhaul() -> tuple:
    # 1. Upgrade /kokuritsu-koryaku/ title to exact-match 「国公立 2次試験対策」
    kk_fp = ROOT / "kokuritsu-koryaku" / "index.html"
    kk_updated = 0
    if kk_fp.is_file():
        kk_txt = kk_fp.read_text(encoding="utf-8")
        if "2次試験対策" not in re.search(r"<title>(.*?)</title>", kk_txt, re.S).group(1):
            new_kk = "国公立 2次試験対策｜大学別・科目別の記述攻略ガイド｜黒田塾"
            kk_fp.write_text(_replace_title_and_og(kk_txt, new_kk), encoding="utf-8")
            kk_updated = 1

    # 2. Systematic title upgrade across /specialty/
    nat_prefixes = (
        "todai", "kyodai", "osaka-", "tohoku", "nagoya-", "kyushu", "hokudai", "hokkaido",
        "hitotsubashi", "titech", "kobe", "tsukuba", "chiba", "yokohama-kokuritsu",
        "hiroshima", "okayama", "kanazawa", "kumamoto", "tokyo-toritsu", "ochanomizu",
        "tokyo-gaigo", "osaka-kouritsu", "saitama", "niigata", "shizuoka", "shinshu",
        "nagasaki", "kagoshima", "ryukyu", "shiga", "gifu", "mie", "gunma", "ibaraki",
        "yamaguchi", "ehime", "tokushima", "yamagata", "yokohama-shiritsu", "nagoya-shiritsu",
        "kyoto-furitsu", "hyogo-kenritsu", "iwate", "akita", "hirosaki", "fukushima",
        "utsunomiya", "yamanashi", "toyama", "fukui", "wakayama", "tottori", "shimane",
        "kagawa", "kochi", "saga", "oita", "miyazaki", "tokyo-noko", "tokyo-gakugei",
        "denki-tsushin", "nara-joshi"
    )
    priv_ex = (
        "osaka-keizai", "osaka-ika", "osaka-kogyo", "osaka-shogyo", "osaka-gakuin",
        "saitama-ika", "hyogo-ika", "nagoya-gakuin", "nagoya-gaikokugo", "kyoto-sangyo",
        "kyoto-joshi", "kyoto-gaikokugo", "kobe-gakuin", "kobe-jogakuin", "hiroshima-shudo",
        "hiroshima-kogyo", "fukuoka-daigaku", "fukuoka-kogyo"
    )

    # Collect all existing titles across entire site to guarantee 0 collisions
    used_titles = set()
    for p in ROOT.rglob("*.html"):
        m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8", errors="ignore"), re.S)
        if m:
            used_titles.add(m.group(1).strip())

    nat_upgraded = 0
    priv_upgraded = 0

    for d in sorted(SPEC.iterdir()):
        fp = d / "index.html"
        if not fp.is_file():
            continue
        name = d.name
        txt = fp.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", txt, re.S)
        if not m:
            continue
        old_t = m.group(1).strip()
        is_nat = (
            any(name == p.rstrip("-") or name.startswith(p) for p in nat_prefixes)
            and not any(name.startswith(e) for e in priv_ex)
            and not name.endswith("-ken") and not name.endswith("-fu")
            and "suisen" not in name and "kyotsu" not in name
        )

        new_t = None
        if "東大卒塾長が直接指導" in old_t:
            # Extract clean base (e.g., "千葉大学文学部対策" or "愛媛大学対策")
            base = old_t.split("｜")[0].replace("なら黒田塾", "").strip()
            if not base.endswith("対策"):
                base = base + "対策"
            if is_nat:
                cand = f"{base}｜2次試験・共通テストの傾向と勉強法｜黒田塾"
            else:
                cand = f"{base}｜入試傾向・過去問・勉強法｜黒田塾"
            if cand != old_t and cand not in used_titles and len(cand) <= 42:
                new_t = cand
        elif is_nat and "2次" not in old_t and "二次" not in old_t and "共通テスト" not in old_t:
            parts = old_t.split("｜")
            if len(parts) >= 2 and parts[-1] == "黒田塾":
                head = parts[0].strip()
                mid = "｜".join(parts[1:-1]).strip()
                if len(f"{head}｜2次試験対策・{mid}｜黒田塾") <= 42:
                    cand = f"{head}｜2次試験対策・{mid}｜黒田塾"
                    if cand not in used_titles:
                        new_t = cand

        if new_t:
            used_titles.discard(old_t)
            used_titles.add(new_t)
            fp.write_text(_replace_title_and_og(txt, new_t), encoding="utf-8")
            if is_nat:
                nat_upgraded += 1
            else:
                priv_upgraded += 1

    return kk_updated, nat_upgraded, priv_upgraded


def main():
    c, j, h = step24a_kyotsu_all19()
    kk, nat_u, priv_u = step24b_title_overhaul()
    print(
        f"Step 24 complete: kyotsu_created={c}, joho_title_fixed={j}, kyotsu_hubs_wired={h}, "
        f"kokuritsu_hub_title_fixed={kk}, nat_titles_upgraded={nat_u}, priv_titles_upgraded={priv_u}"
    )


if __name__ == "__main__":
    main()
