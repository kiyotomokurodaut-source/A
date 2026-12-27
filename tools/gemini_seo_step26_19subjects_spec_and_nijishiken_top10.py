#!/usr/bin/env python3
"""
Step 26 (19科目仕様書準拠アップグレード＋/nijishiken/上位10校新設＋2027速報枠設置, idempotent):
- 26-A: Upgrade all 19 /kyotsu/ subject pages to the exact spec:
        - Exact front-loaded 【2027年度】/【2027】 titles (<=36 chars, 0 duplicates)
        - Unique subject-specific tables (配点・大問構成表 + 時間配分/処理手順表)
        - Subject-specific core method (「核」)
        - Official DNC primary-source link (https://www.dnc.ac.jp/)
        - Empty 2027-01-16/17 exam review slot (速報枠) ready for exam day
        - /kyotsu/gendai-shakai/ explicitly acts as Old-Curriculum -> 公共・政経・倫理 router
- 26-B: Create /nijishiken/{univ}/ for the Top 10 national universities:
        todai, kyodai, hitotsubashi, tokyo-kagaku, osaka, tohoku, nagoya, kyushu, hokudai, kobe
        each with spec skeleton (共テ:2次配点比率表, 試験時間・設問構成表, 部分点の型,
        直前1ヶ月練習順, 2027年2/25前期速報枠, FAQPage/Article/BreadcrumbList JSON-LD)
        and link them from /nijishiken/index.html.
Idempotent: running twice produces 0 diffs.
"""
import json
import pathlib
import re
from urllib.parse import quote

ROOT = pathlib.Path("public")
KYOTSU = ROOT / "kyotsu"
NIJI = ROOT / "nijishiken"
SPEC = ROOT / "specialty"
TODAY = "2026-12-27"

GA4_SNIPPET = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-QBX05P7M5T"></script>'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    'gtag("js",new Date());gtag("config","G-QBX05P7M5T");</script>'
)

# 19 subjects: (slug, exact_title, core_method, table1_title, table1_headers, table1_rows, table2_title, table2_headers, table2_rows)
SUBJECT_SPECS = [
    (
        "nihonshi",
        "共通テスト日本史｜歴史総合25点と資料の読み方【2027年度】",
        "歴史総合25点＋日本史探究75点（各15点×5大問）の配点構造を押さえ、史料は「制作年代→作成主体→目的」の順で読み、風刺画・地図・絵画を別処理して失点を防ぎます。",
        "大問別配点と目安時間（60分・100点目安）",
        ["大問", "テーマ区分", "配点目安", "目安時間"],
        [
            ["第1問", "歴史総合（近代〜現代・世界との接続）", "25点", "14分"],
            ["第2問", "古代・中世の政治・社会と史料", "15点", "9分"],
            ["第3問", "近世の幕藩体制・経済・文化史", "15点", "9分"],
            ["第4問", "近代の立憲国家・外交・産業", "15点", "9分"],
            ["第5問", "近現代の社会変容・戦後史", "15点", "9分"],
            ["第6問", "時代横断・テーマ史（資料複合）", "15点", "10分"],
        ],
        "史料タイプ別の処理手順",
        ["史料タイプ", "最初に見る場所", "よくある誤答パターン"],
        [
            ["文字史料", "出典名・年代・作成主体", "時期の前後を取り違える"],
            ["風刺画・絵画", "キャプションと人物の象徴", "細部の暗記に走り主旨を外す"],
            ["統計・地図", "単位・年次・増減の転換点", "絶対値と割合を混同する"],
        ],
    ),
    (
        "sekaishi",
        "共通テスト世界史｜地域別配点から解く順番を決める【2027年度】",
        "歴史総合25点と地域別出題比率を踏まえ、得意地域から処理して時間を貯金し、正誤判断に時間がかかる文化史・細部資料は後回しにする判断基準を固定します。",
        "地域×大問の配点目安（60分・100点目安）",
        ["大問", "主な領域", "配点目安", "目安時間"],
        [
            ["第1問", "歴史総合（近代化・国際秩序・グローバル化）", "25点", "14分"],
            ["第2問", "東アジア・東南アジア史", "15〜20点", "10分"],
            ["第3問", "西アジア・イスラーム・アフリカ史", "15〜20点", "10分"],
            ["第4問", "ヨーロッパ・アメリカ史", "20〜25点", "14分"],
            ["第5問", "地域横断・交流史・資料比較", "15〜20点", "12分"],
        ],
        "解く順番と見切りの基準",
        ["フェーズ", "処理する設問", "時間上限"],
        [
            ["前半（0〜25分）", "歴史総合＋得意地域の正誤・年号軸", "1問1分以内"],
            ["中盤（25〜50分）", "複数資料の照合・地域横断問題", "1問1.5分以内"],
            ["終盤（50〜60分）", "迷った文化史・細部選択肢の見直し", "残り10分で回収"],
        ],
    ),
    (
        "chiri",
        "共通テスト地理｜統計表と地形図の処理手順【2027年度】",
        "系統地理と地誌の配点比を押さえ、統計表は必ず「単位と年次」を先に読み、地形図は縮尺・等高線間隔・方位を最初に確認してから選択肢を切ります。",
        "分野別配点と目安時間（60分・100点目安）",
        ["分野", "主な出題テーマ", "配点目安", "目安時間"],
        [
            ["自然環境", "気候区分・地形・災害と防災", "20点", "11分"],
            ["資源・産業", "農林水産業・鉱工業・貿易統計", "20点", "12分"],
            ["都市・人口・生活", "人口ピラミッド・都市圏・文化", "20点", "12分"],
            ["世界地誌", "特定地域の複合資料比較", "20点", "13分"],
            ["地域調査・地形図", "新旧地形図比較・GIS・現地調査", "20点", "12分"],
        ],
        "統計表・地形図の3ステップ処理",
        ["対象", "手順1", "手順2→3"],
        [
            ["統計表", "単位（実数か割合か）と年次を確認", "極端な1位・最下位の国から特定→消去法"],
            ["地形図", "縮尺（1/25,000等）と方位を確認", "等高線と土地利用記号の変化を照合"],
            ["ハイサーグラフ", "最暖月・最寒月で南北半球を判定", "年降水量と雨季の時期で気候区分確定"],
        ],
    ),
    (
        "gendai-shakai",
        "共通テスト現代社会は廃止？公共・政経・倫理への振り分け【2027】",
        "2025年度から「現代社会」は新課程「公共（公共、政治・経済／公共、倫理）」へ再編されました。旧・現代社会の範囲が現行のどの科目へ移ったかを対応表で整理し、最適な選択科目へ振り分けます。",
        "旧「現代社会」→現行科目（公共・政経・倫理）対応表",
        ["旧・現代社会の領域", "現行の対応科目", "対策リンク"],
        [
            ["青年期・現代の倫理・思想", "公共、倫理", '<a href="/kyotsu/rinri/">共通テスト公共・倫理対策</a>'],
            ["民主政治・憲法・経済・国際社会", "公共、政治・経済", '<a href="/kyotsu/seikei/">共通テスト公共・政経対策</a>'],
            ["現代社会の諸課題・資料読解", "公共（共通分野）", '<a href="/kyotsu/seikei/">政経</a>／<a href="/kyotsu/rinri/">倫理</a>の両方で出題'],
        ],
        "受験生タイプ別の科目選択目安",
        ["タイプ", "おすすめ科目", "判断理由"],
        [
            ["計算・時事・ニュースが得意", "公共、政治・経済", "経済グラフ・制度比較で安定得点しやすい"],
            ["文章読解・思想の対比が得意", "公共、倫理", "原典資料の読み取りで知識の抜けを補える"],
            ["志望校の指定科目に制限あり", "募集要項を最優先", "国公立・私大の共テ利用要件を必ず事前確認"],
        ],
    ),
    (
        "rinri",
        "共通テスト公共・倫理｜原典資料と思想家の対比で解く【2027】",
        "原典の一節から思想家を特定する手順と、西洋思想・日本思想の対比軸、さらに「公共」の時事論点（生命倫理・情報倫理・環境倫理）を結びつけて解きます。",
        "思想家×原典キーワード対比表（60分・100点目安）",
        ["領域", "代表思想家・テーマ", "原典・頻出キーワード"],
        [
            ["公共（共通）", "ロールズ／セン／生命・環境倫理", "無知のヴェール・ケイパビリティ・インフォームドコンセント"],
            ["西洋近現代", "カント／ベンサム／ミル／サルトル", "定言命法・最大多数の最大幸福・実存は本質に先立つ"],
            ["源流思想", "ソクラテス／孔子／釈迦／キリスト", "無知の知・仁と礼・縁起と中道・アガペー"],
            ["日本思想", "親鸞／本居宣長／福沢諭吉／西田幾多郎", "悪人正機・もののあはれ・独立自尊・純粋経験"],
        ],
        "時間配分（公共25点＋倫理75点目安）",
        ["パート", "配点目安", "目安時間"],
        [
            ["公共パート", "25点", "15分"],
            ["倫理パート（原典・会話文）", "75点", "40分"],
            ["見直し・迷い選択肢の照合", "—", "5分"],
        ],
    ),
    (
        "seikei",
        "共通テスト公共・政治経済｜配点と計算・資料の攻略【2027年度】",
        "公共25点＋政治経済75点の構成を踏まえ、憲法・統治機構の正誤、需要供給・為替・GDP等の計算問題、統計グラフの読み取りを型化して時間内に処理します。",
        "分野別配点と目安時間（60分・100点目安）",
        ["パート・分野", "配点目安", "目安時間"],
        [
            ["公共（共通テーマ・資料）", "25点", "14分"],
            ["政治分野（憲法・選挙・地方自治・国際）", "35点", "20分"],
            ["経済分野（市場・金融・財政・労働・貿易）", "40点", "21分"],
            ["計算検算・見直し", "—", "5分"],
        ],
        "頻出計算・グラフのチェック項目",
        ["テーマ", "確認ポイント", "よくある失点"],
        [
            ["需要・供給曲線", "曲線自体のシフトか線上の移動か", "価格変動とシフト要因を混同"],
            ["為替・貿易", "円高＝1ドルあたりの円が減少", "輸出有利・輸入有利の向きを逆にする"],
            ["選挙制度・議席配分", "ドント式の割り算を丁寧に書く", "端数処理と定数確認のケアレスミス"],
        ],
    ),
    (
        "gendaibun",
        "共通テスト現代文｜評論・小説・実用文の時間配分【2027年度】",
        "評論45点・小説40点・実用文（複数資料）25点の計110点構成を踏まえ、資料照合型で時間が読みやすい実用文を先に処理する判断基準と、傍線部の言い換え手順を固定します。",
        "設問種別×配点×目安時間（国語90分のうち現代文目安50〜55分）",
        ["大問", "ジャンル", "配点", "目安時間"],
        [
            ["第1問", "論理的文章（評論・複数テクスト）", "45点", "20〜22分"],
            ["第2問", "文学的文章（小説・随筆）", "40点", "18〜20分"],
            ["第3問", "実用的な文章（図表・資料複合）", "25点", "10〜12分"],
        ],
        "傍線部言い換え・選択肢消去の手順",
        ["手順", "やること", "NG行動"],
        [
            ["1. 構造確認", "傍線部の主語・述語・指示語を確定", "印象だけで選択肢を見に行く"],
            ["2. 根拠照合", "本文の対比・因果の言い換え箇所に線引き", "本文にない一般論で正しいと思い込む"],
            ["3. 減点消去", "部分的に誤った修飾語・極端表現を切る", "2択で迷い5分以上止まる"],
        ],
    ),
    (
        "kobun",
        "共通テスト古文｜敬語で主語を判定する読み方【2027年度】",
        "主語が省略されやすい古文は、尊敬語・謙譲語・丁寧語の方向から動作主と受け手を機械的に確定し、単語・文法・和歌設問の優先順で20分以内に処理します。",
        "文法項目×出題頻度と優先度（国語90分のうち古文目安18〜20分）",
        ["項目", "出題頻度", "最初に押さえるポイント"],
        [
            ["敬語（尊敬・謙譲・丁寧）", "最頻出", "誰から誰への敬意かで主語・目的語を確定"],
            ["助動詞（接続・意味）", "最頻出", "る/らる・む・べし・なり・ぬ/ねの識別"],
            ["重要古語（約300語）", "最頻出", "現代語と意味が異なる語（おどろく・あやし等）"],
            ["和歌・修辞（掛詞・縁語）", "高頻度", "前後文脈とリード文の心情説明から逆算"],
        ],
        "古文18〜20分の時間配分",
        ["工程", "目安時間", "ポイント"],
        [
            ["リード文・注釈・設問確認", "2分", "登場人物の関係図を余白にメモ"],
            ["本文読解（主語補完）", "8分", "敬語と接続助詞（を・に・ば・ど）で主語転換を追う"],
            ["設問処理・見直し", "8〜10分", "文法設問を先に確保し内容合致を照合"],
        ],
    ),
    (
        "kanbun",
        "共通テスト漢文｜句法の優先順と書き下しの手順【2027年度】",
        "頻出句法（否定・疑問反語・使役・受身・比較・抑揚）の優先順と、返り点・再読文字の書き下し手順を固定し、国語90分の中で15分以内の得点源にします。",
        "句法×出題頻度×処理時間（国語90分のうち漢文目安15分）",
        ["句法カテゴリ", "頻度", "処理の核"],
        [
            ["否定・二重否定・部分否定", "最頻出", "不・非・無・莫と「必不／不必」の語順区別"],
            ["疑問・反語", "最頻出", "何・安・豈・孰の結びと文脈による反語判定"],
            ["使役・受身", "高頻度", "使・令・教（〜シム）と見・被・為〜所（〜ラル）"],
            ["再読文字・抑揚・比較", "高頻度", "未・将・当・宜・須と「況〜乎」「不如〜」"],
        ],
        "漢文15分の時間配分",
        ["工程", "目安時間", "ポイント"],
        [
            ["リード文・注釈確認", "1.5分", "時代背景と登場人物を把握"],
            ["本文通読＋句法チェック", "6分", "返り点と重要語に印をつけ大意を掴む"],
            ["設問解答（語句→書き下し→内容）", "7.5分", "漢字の意味と句法から確実に消去法"],
        ],
    ),
    (
        "eigo-reading",
        "共通テスト英語リーディング｜80分の時間配分と要旨の取り方【2027】",
        "80分100点の大問構成（全8問構成目安）に対し、前半の情報検索を高速処理して時間を貯金し、後半の複数資料・長文論説はパラグラフ要旨を拾いながら根拠照合で解きます。",
        "大問別配点と制限時間目安（80分・100点）",
        ["ゾーン", "出題形式", "目安時間", "戦略"],
        [
            ["前半（第1〜3問）", "実務文書・ブログ・メール・図表検索", "18〜20分", "設問先読み→キーワードスキャンで時間貯金"],
            ["中盤（第4〜5問）", "エッセイ・物語・意見比較", "22〜25分", "時系列・立場差をメモしながら根拠特定"],
            ["後半（第6〜8問）", "複数資料・長文論説・要約整理", "33〜35分", "段落トピック文で構造把握→設問照合"],
            ["見直し・マーク確認", "仮マーク回収", "2〜5分", "1問90秒超えは仮マークで進む"],
        ],
        "リーディング失点パターン別の対処",
        ["失点パターン", "原因", "処方"],
        [
            ["最後まで読み切れない", "全訳読み・返り読み", "スラッシュリーディング＋大問別タイマー演習"],
            ["FACT/OPINIONで誤答", "根拠文の主語・モダリティ見落とし", "数値・事実と筆者の評価語を区別してマーク"],
            ["後半で集中切れ", "前半で時間を使いすぎ", "第1〜3問を20分以内で切るルールを固定"],
        ],
    ),
    (
        "eigo-listening",
        "共通テスト英語リスニング｜先読みの型と30分の使い方【2027】",
        "30分100点のうち配点の過半を占める1回読み後半（第3〜6問）で崩れないよう、音声開始前15秒の先読み手順と、聞き逃した直後の切り替えルールを固定します。",
        "大問×配点×先読み秒数目安（30分・100点）",
        ["大問", "音声回数", "配点目安", "先読みで見る場所"],
        [
            ["第1・2問", "2回読み", "約40点", "イラストの違い（人・物・位置）を3秒で確認"],
            ["第3問", "1回読み", "約18点", "状況文のWho/Whereと疑問詞を先読み"],
            ["第4問", "1回読み", "約12点", "グラフ・表の軸と条件語に印をつける"],
            ["第5・6問", "1回読み", "約30点", "ワークシート空欄の前後・話者A/Bの対立軸"],
        ],
        "1回読みで崩れない切り替え手順",
        ["状況", "やること", "NG行動"],
        [
            ["音声前15秒", "設問と選択肢の差異語だけマーク", "選択肢を全文頭から和訳しようとする"],
            ["1問聞き逃した", "即座に仮マークして次の先読みへ移る", "前の問題を考え続けて次の音声を落とす"],
            ["第6問（複数話者）", "話者ごとに＋/−の記号メモだけ残す", "長い英文メモを書こうとして聞き落とす"],
        ],
    ),
    (
        "butsuri-kiso",
        "共通テスト物理基礎｜4分野の配点から捨て問を決める【2027年度】",
        "力学・熱・波・電気の4分野の配点構造から目標点別の取捨を決め、計算量が重い設問の見切りラインと公式の使う順番を固定して30分で安定得点します。",
        "分野別配点と目標点別の取捨目安（30分・50点）",
        ["分野", "配点目安", "頻出テーマ", "目標40点超の優先度"],
        [
            ["力学（運動とエネルギー）", "15〜20点", "v-tグラフ・力のつり合い・力学的エネルギー", "最優先（完答目標）"],
            ["波（音・振動）", "10〜15点", "波の式・定常波・気柱共鳴", "高優先（グラフ読解）"],
            ["電気（電流と回路）", "10〜15点", "オームの法則・消費電力・変圧器", "高優先（基本計算）"],
            ["熱・エネルギー利用", "5〜10点", "熱容量・比熱・エネルギー変換効率", "基本公式で確実に回収"],
        ],
        "30分の時間配分と見切り基準",
        ["経過時間", "目標進捗", "見切りルール"],
        [
            ["0〜10分", "小問集合・基本公式の即答問題", "立式に1分迷ったら印を付けて次へ"],
            ["10〜24分", "力学・波・電気の実験グラフ問題", "グラフの傾き・面積の単位を必ず確認"],
            ["24〜30分", "保留問題の再計算・単位検算", "有効数字と符号ミスを最終チェック"],
        ],
    ),
    (
        "kagaku-kiso",
        "共通テスト化学基礎｜中和滴定と酸化還元の計算の型【2027】",
        "中和滴定の計算を1つの型（価数×モル濃度×体積）に固定し、酸化数の処理順と実験器具の誤り選択肢パターンを潰して30分で高得点を安定させます。",
        "計算型×出題頻度（30分・50点目安）",
        ["テーマ", "出題頻度", "固定する計算の型"],
        [
            ["物質量（モル）換算", "最頻出", "すべて「mol」を中心に単位付きで立式"],
            ["中和滴定・pH", "最頻出", "a・c・V = b・c'・V' と指示薬の変色域"],
            ["酸化還元・イオン化傾向", "最頻出", "半反応式の電子e⁻数を揃えて合体"],
            ["原子構造・化学結合・物質の分類", "最頻出", "周期表1〜20番＋共有/イオン/金属結合の性質"],
        ],
        "実験操作・知識問題のチェック表",
        ["器具・操作", "正しい扱い", "定番の誤り選択肢"],
        [
            ["ホールピペット・ビュレット", "使う溶液で共洗いする", "純水で濡れたまま使う（濃度希釈）"],
            ["コニカルビーカー", "純水で濡れていても可（共洗い不要）", "使う溶液で共洗いしてしまう"],
            ["メスフラスコ", "標線まで純水で希釈（加熱厳禁）", "加熱乾燥させる"],
        ],
    ),
    (
        "seibutsu-kiso",
        "共通テスト生物基礎｜実験考察とグラフの読み方【2027年度】",
        "実験問題は「目的→操作（対照実験の差）→結果」の順で整理し、グラフの縦軸・横軸・単位を先に確認してから選択肢の飛躍を切ります。",
        "分野・実験テーマ別の配点目安（30分・50点）",
        ["分野", "配点目安", "頻出実験・考察テーマ"],
        [
            ["生物の特徴・遺伝子", "15〜20点", "DNA複製・転写翻訳・細胞周期のグラフ"],
            ["体内環境の維持（ホルモン・免疫）", "15〜20点", "血糖値調節・腎臓の再吸収・獲得免疫"],
            ["植生と生態系", "10〜15点", "光合成曲線・遷移・窒素循環・外来種"],
        ],
        "実験考察3ステップ処理手順",
        ["ステップ", "確認すること", "誤答選択肢の特徴"],
        [
            ["1. 目的と条件差", "実験群と対照群で何だけを変えたか", "実験していない要因を原因と断定"],
            ["2. グラフ軸確認", "縦軸・横軸の項目と単位・対数目盛", "増加率と絶対量を混同した記述"],
            ["3. 結論照合", "結果から直接言える範囲だけに絞る", "「常に」「すべて」など過度な一般化"],
        ],
    ),
    (
        "chigaku-kiso",
        "共通テスト地学基礎｜図版と地質断面の読み取り【2027年度】",
        "図版は必ず凡例から読み、地質断面の上下判定（地層累重の法則・貫入・不整合の順番）を機械的に処理し、計算が必要な分野の見切りを明確にします。",
        "分野別配点と目安時間（30分・50点）",
        ["分野", "配点目安", "目安時間", "頻出図版"],
        [
            ["固体地球（地震・火山・プレート）", "15点", "8分", "震源分布・火成岩分類表"],
            ["地層の形成と地球の歴史", "10〜15点", "8分", "地質断面図・柱状図・示準化石"],
            ["大気と海洋", "10〜15点", "7分", "天気図・飽和水蒸気量・海流図"],
            ["宇宙の構造", "10点", "7分", "HR図・スペクトル・銀河後退"],
        ],
        "地質断面・図版読解のルール",
        ["対象", "最初に読む場所", "判定ルール"],
        [
            ["地質断面図", "凡例（岩石・鍵層の種類）", "下→上、切られている方が古い（断層・貫入）"],
            ["柱状図対比", "凝灰岩などの鍵層と標高", "標高差から地層の傾斜方向を確定"],
            ["天気図・前線", "等圧線間隔と低気圧の進行方向", "温暖前線前方の層状雲・寒冷前線の積乱雲"],
        ],
    ),
    (
        "butsuri",
        "共通テスト物理｜融合問題の処理順と時間配分【2027年度】",
        "融合問題は「対象物体の切り出し→保存則の可否判定→文字式の次元チェック」の順で分解し、60分の時間設計で立式停滞を防ぎます。",
        "大問×配点×時間目安（60分・100点）",
        ["大問", "主な領域", "配点目安", "目安時間"],
        [
            ["第1問", "小問集合（全分野の基本＋定性問題）", "25点", "14分"],
            ["第2問", "力学（実験考察・グラフ・保存則）", "25点", "15分"],
            ["第3問", "波動または熱力学（融合・定性）", "25点", "15分"],
            ["第4問", "電磁気・原子（回路・電磁誘導等）", "25点", "16分"],
        ],
        "立式停滞を防ぐ3つの検算ルール",
        ["チェック項目", "やり方", "効果"],
        [
            ["次元（単位）チェック", "選択肢の文字式の単位が求める量と一致するか", "計算途中で誤答選択肢を即除外"],
            ["極限チェック", "角度0°/90°・質量0/∞を代入して挙動確認", "符号ミス・sin/cos逆転を瞬時に発見"],
            ["2分撤退ルール", "立式が浮かばない小問は印を付けて次問へ", "後半の易問取りこぼしを防止"],
        ],
    ),
    (
        "kagaku",
        "共通テスト化学｜有機・高分子の配点と構造決定【2027年度】",
        "配点比重の大きい有機・高分子の構造決定を「不飽和度→官能基反応→異性体整理」の順で型化し、煩雑な理論計算を後回しにする60分戦略を固定します。",
        "分野別配点と目安時間（60分・100点）",
        ["分野", "配点目安", "目安時間", "優先戦略"],
        [
            ["理論化学（物質の状態・平衡・電池電気分解）", "40点", "26分", "重い計算は印を付けて後半に回す"],
            ["無機化学（非金属・金属・沈殿・気体）", "20点", "10分", "知識即答で時間を貯金"],
            ["有機化学（脂肪族・芳香族・構造決定）", "25点", "15分", "不飽和度と呈色反応から即絞り込み"],
            ["高分子化合物（天然・合成）", "15点", "9分", "定番の反応・計算パターンを完答"],
        ],
        "構造決定の情報整理手順",
        ["手順", "確認項目", "メモの取り方"],
        [
            ["1. 不飽和度", "分子式から二重結合・環の数を算出", "C4H8O2→不飽和度1と即記"],
            ["2. 反応テスト", "銀鏡・ヨードホルム・FeCl3・Na反応", "確定した部分構造を丸で囲む"],
            ["3. 異性体照合", "光学異性体・幾何異性体の条件確認", "炭素骨格を書き出して漏れ防止"],
        ],
    ),
    (
        "seibutsu",
        "共通テスト生物｜実験考察の論理を組み立てる【2027年度】",
        "「仮説→操作→結果→考察」の4段骨格で長文リード文を分解し、複数資料を突き合わせて論理の飛躍がある選択肢を排除します。",
        "分野・出題テーマ別の配点目安（60分・100点）",
        ["分野", "配点目安", "目安時間", "頻出考察テーマ"],
        [
            ["生命現象と物質（代謝・酵素）", "20点", "12分", "酵素阻害実験・呼吸/光合成の速度グラフ"],
            ["生殖・発生・遺伝情報の発現", "25点", "15分", "オペロン・転写調節・誘導実験・PCR"],
            ["生物の環境応答（神経・植物ホルモン）", "20点", "12分", "活動電位・光屈性・花芽形成"],
            ["生態と環境・生物の進化と系統", "35点", "21分", "個体群動態・分子系統樹・ハーディワインベルグ"],
        ],
        "複数資料・考察設問の照合ルール",
        ["確認軸", "読む順番", "切るべき選択肢"],
        [
            ["仮説検証", "仮説が正しいなら「どんな結果になるはずか」を先に予測", "結果と矛盾する推論"],
            ["対照実験", "実験1と実験2の差分だけを抜き出す", "複数条件を同時に変えた結果から単一原因を断定"],
            ["知識前提", "教科書用語の定義と反しないか照合", "リード文の言葉を使った偽の因果関係"],
        ],
    ),
    (
        "chigaku",
        "共通テスト地学｜天文・気象の計算問題の処理【2027年度】",
        "天文・気象の計算問題で与えられる数値を「単位付きで一覧化」してから公式へ当てはめ、桁ズレ・単位変換ミスを防ぎながら60分で高得点を狙います。",
        "分野別配点と目安時間（60分・100点）",
        ["分野", "配点目安", "目安時間", "主な計算・図表"],
        [
            ["固体地球（地震波・重力・地磁気）", "25点", "15分", "走時曲線・アイソスタシー計算"],
            ["地質・地史（地質図・古環境）", "25点", "15分", "走向・傾斜・放射年代測定"],
            ["大気と海洋（気象・海流）", "25点", "15分", "地衡風・断熱変化・水蒸気計算"],
            ["宇宙（恒星・銀河・宇宙論）", "25点", "15分", "等級と距離・ケプラー・ハッブル法則"],
        ],
        "単位変換ミスを防ぐチェック表",
        ["分野", "よく出る単位変換", "検算ポイント"],
        [
            ["天文", "天文単位(AU)・パーセク(pc)・光年・nm↔m", "10のべき乗を先にまとめて処理"],
            ["気象", "hPa↔Pa・g/m³・℃↔K（+273）", "乾燥断熱減率(1℃/100m)と湿潤の区別"],
            ["固体地球", "km↔m・密度(g/cm³↔kg/m³)", "桁が現実的なオーダーか最後に確認"],
        ],
    ),
    (
        "joho",
        "共通テスト情報I｜擬似言語とデータ分析の対策【2027年度】",
        "擬似言語（DNCL）のトレース表の書き方、データ分析の「相関と因果の区別」、ネットワーク・情報セキュリティの暗記範囲を整理して60分で安定得点します。",
        "大問×配点×時間目安（60分・100点）",
        ["大問", "領域", "配点目安", "目安時間"],
        [
            ["第1問", "情報社会・法規・情報デザイン・2進数", "20点", "10分"],
            ["第2問", "コミュニケーション・ネットワーク・モデル化", "30点", "17分"],
            ["第3問", "コンピュータとプログラミング（擬似言語）", "25点", "18分"],
            ["第4問", "データ活用（散布図・箱ひげ図・回帰分析）", "25点", "15分"],
        ],
        "擬似言語・データ分析の必勝手順",
        ["領域", "処理手順", "よくある失点"],
        [
            ["擬似言語", "変数ごとに列を作ったトレース表を3周分だけ手で書く", "頭の中で追ってループ終了条件を1回ズラす"],
            ["データ分析", "外れ値・標本数・擬似相関の有無を確認", "相関係数が高い＝因果関係ありと誤認"],
            ["ネットワーク", "IP/MAC・DNS・公開鍵暗号の役割を表で区別", "暗号化鍵と復号鍵のペアを取り違える"],
        ],
    ),
]

NIJI_TOP10 = [
    ("todai", "東京大学", "/specialty/todai/", "共テ110点：2次440点（2次比率80%）", "英語120分・数学100/150分・国語100/150分・地歴150分（2科目）", "文理とも2次比率80%と圧倒的。英語の要約・自由英作文、数学の途中論証、国語・地歴の限られた解答欄に要素を凝縮する部分点設計が合否を分けます。", ["/specialty/todai-eigo/", "/specialty/todai-sugaku/", "/specialty/todai-kokugo/", "/specialty/todai-shakai/"]),
    ("kyodai", "京都大学", "/specialty/kyodai/", "学部により2次比率65%〜80%前後（法・理・工等は2次重視）", "英語120分・数学120/150分・国語90/120分・地歴90分", "長文の精読和訳と和文英訳、数学の誘導なし論証、国語の長い記述欄など「思考の深さと表現の正確さ」が問われます。1問の部分点を積み上げる答案型を磨きます。", ["/specialty/kyodai-eigo/", "/specialty/kyodai-sugaku/", "/specialty/kyodai-kokugo/", "/specialty/kyodai-shakai/"]),
    ("hitotsubashi", "一橋大学", "/specialty/hitotsubashi/", "学部により2次比率70%〜80%前後（商・経済・法・社会・SDS）", "英語120分・数学120分・国語100分・地歴120分", "文系数学（整数・確率・微積）と400字級の大論述（社会）、200字要約（国語）、自由英作文の4軸。過去問添削で減点を削る作業が直結します。", ["/specialty/hitotsubashi-shakai/", "/specialty/hitotsubashi-shogaku-sugaku/"]),
    ("tokyo-kagaku", "東京科学大学", "/specialty/tokyo-kagaku/", "理工学系は共テ基準点通過後・2次750点満点（医歯学系は学部別配点）", "理工学系：数学180分（300点）・英語90分（150点）ほか", "理工学系は180分・300点の数学が最大の勝負どころ（大学二次試験の理科は対象外）。英語の超長文速読精読と数学の完答・部分点戦略を1対1で仕上げます。", ["/specialty/tokyo-kagaku-rigakuin/", "/specialty/tokyo-kagaku-kogakuin/", "/specialty/tokyo-kagaku-igaku/"]),
    ("osaka", "大阪大学", "/specialty/osaka/", "学部により2次比率55%〜75%前後（外国語・法・経済・理・工・医等）", "英語90分（外国語120分）・数学120/150分・国語90/120分", "阪大英語の和訳・自由英作文・和文英訳と、阪大数学の計算力＋論証力が合否の核。90分のタイトな英語時間配分を過去問添削で体に染み込ませます。", ["/specialty/osaka-eigo/", "/specialty/osaka-ko-sugaku/"]),
    ("tohoku", "東北大学", "/specialty/tohoku/", "学部により2次比率60%〜75%前後（文・法・経済・理・工・医等）", "英語100分・数学100/150分・国語100分", "標準〜やや難の良問を正確に書き切る試験。英語の長文説明・和文英訳・自由英作文と、数学の誘導に乗った論証答案の完成度を高めます。", ["/specialty/tohoku-eigo/"]),
    ("nagoya", "名古屋大学", "/specialty/nagoya/", "学部により2次比率55%〜65%前後", "英語105分・数学105/150分・国語105分", "105分の英語は長文読解＋自由英作文・会話文の記述精度が鍵。数学は確率・微積・整数で途中経過を丁寧に書いて部分点を最大化します。", ["/specialty/nagoya-sugaku/", "/specialty/nagoya-igaku-eigo/"]),
    ("kyushu", "九州大学", "/specialty/kyushu/", "学部により2次比率50%〜65%前後", "英語120分・数学120/150分・国語120分", "120分の英語は長文3題＋自由英作文・和文英訳の記述型。数学は標準良問を確実に完答し、難問で部分点を拾う時間配分を固めます。", ["/specialty/kyushu-eigo/"]),
    ("hokudai", "北海道大学", "/specialty/hokudai/", "総合理系・文系とも共テ300点：2次450点前後が基準（学部別差異あり）", "英語90分・数学120分・国語90分", "基礎〜標準の良問をミスなく取り切る勝負。90分の英語（長文・自由英作文・要約）と120分の数学で取りこぼしをゼロにします。", ["/specialty/hokudai-sugaku/"]),
    ("kobe", "神戸大学", "/specialty/kobe/", "文系・理系とも共テと2次が概ね50%：50%前後（経営・経済・法・国際人間科学等）", "英語80分・数学80/120分・国語80/100分", "80分の英語・文系数学・国語はいずれも時間との勝負。標準良問を速く正確に記述する答案型と、共通テストとのバランス戦略が合否を決めます。", ["/specialty/kobe-eigo/", "/specialty/kobe-sugaku/", "/specialty/kobe-kokugo/"]),
]


def _render_table(headers, rows):
    th = "".join(f'<th style="padding:.55rem .7rem;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left;font-size:.9rem;">{h}</th>' for h in headers)
    trs = ""
    for r in rows:
        tds = "".join(f'<td style="padding:.55rem .7rem;border:1px solid #cbd5e1;font-size:.9rem;line-height:1.6;">{c}</td>' for c in r)
        trs += f"<tr>{tds}</tr>"
    return f'<div style="overflow-x:auto;margin:.75rem 0 1.25rem;"><table style="width:100%;border-collapse:collapse;background:#fff;"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def _replace_title_and_og(html: str, new_title: str) -> str:
    html = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", html, count=1, flags=re.S)
    html = re.sub(r'(<meta[^>]+property="og:title"[^>]+content=")[^"]*(")', rf"\g<1>{new_title}\g<2>", html)
    html = re.sub(r'(<meta[^>]+content=")[^"]*("[^>]+property="og:title")', rf"\g<1>{new_title}\g<2>", html)
    return html


def step26a_upgrade_19_subjects() -> int:
    updated = 0
    marker = "<!-- gemini-step26-spec:start -->"
    for slug, exact_title, core_method, t1_title, t1_h, t1_r, t2_title, t2_h, t2_r in SUBJECT_SPECS:
        fp = KYOTSU / slug / "index.html"
        if not fp.is_file():
            continue
        html = fp.read_text(encoding="utf-8")
        changed = False
        m_t = re.search(r"<title>(.*?)</title>", html, re.S)
        if not m_t or m_t.group(1).strip() != exact_title:
            html = _replace_title_and_og(html, exact_title)
            changed = True

        if marker not in html:
            t1_html = _render_table(t1_h, t1_r)
            t2_html = _render_table(t2_h, t2_r)
            block = (
                f"\n{marker}\n"
                f'<section class="card" data-gemini-step="26-spec" style="margin:1.75rem 0;padding:1.25rem;border:1px solid #cbd5e1;border-radius:12px;background:#fff;">'
                f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">【2027年度版】この科目固有の解法と配点・時間配分データ</h2>'
                f'<p style="margin:0 0 .9rem;line-height:1.75;">{core_method}</p>'
                f'<h3 style="font-size:1.02rem;margin:.8rem 0 .4rem;">{t1_title}</h3>{t1_html}'
                f'<h3 style="font-size:1.02rem;margin:.8rem 0 .4rem;">{t2_title}</h3>{t2_html}'
                f'<div style="margin:1rem 0;padding:.9rem 1rem;border:1px dashed #64748b;border-radius:8px;background:#f8fafc;">'
                f'<h3 style="font-size:1rem;margin:0 0 .35rem;">2027年共通テスト（1/16・1/17）当日講評・速報枠</h3>'
                f'<p style="margin:0;font-size:.92rem;line-height:1.7;">試験当日（2027年1月16日・17日）の終了後、本枠および<a href="/kyotsu/sokuho-2027/">2027年共通テスト速報・講評ページ</a>にて難易度・出題傾向の変化を順次更新します。</p>'
                f'</div>'
                f'<p style="font-size:.85rem;color:#475569;margin:.75rem 0 0;">※配点・出題構成は年度により変更される場合があります。最新の公式要項は<a href="https://www.dnc.ac.jp/" target="_blank" rel="noopener">独立行政法人 大学入試センター公表資料</a>で必ずご確認ください。</p>'
                f'</section>\n<!-- gemini-step26-spec:end -->\n'
            )
            # Insert right after first </section> or before </main>
            idx = html.rfind("</main>")
            if idx != -1:
                html = html[:idx] + block + html[idx:]
                changed = True

        if changed:
            fp.write_text(html, encoding="utf-8")
            updated += 1
    return updated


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


def step26b_nijishiken_top10() -> tuple:
    css_links, header_html, footer_html, core_nodes = load_template_parts()
    created = 0

    for slug, univ, spec_hub, ratio_str, time_str, core_desc, sub_links in NIJI_TOP10:
        out_dir = NIJI / slug
        out_fp = out_dir / "index.html"
        if out_fp.exists():
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        url_path = f"/nijishiken/{slug}/"
        full_url = f"https://kurodaschool.jp{url_path}"
        title = f"{univ}の2次試験対策｜配点比率と部分点の取り方【2027年度】"
        h1 = f"{univ}の2次試験対策｜配点比率・設問構成と部分点が来る答案の型"
        desc = f"{univ}の2次試験対策ガイド（2027年度版）。共通テストと2次の配点比率、試験時間・設問構成、部分点を積み上げる答案の型、直前1ヶ月の練習順を東大教育学部卒の代表・黒田清友が解説します。"
        crumbs = [("黒田塾", "/"), ("2次試験対策", "/nijishiken/"), (f"{univ}の2次試験対策", url_path)]
        faqs = [
            (f"{univ}の2次過去問だけ単発で添削してもらえますか？", "はい、単発添削（1答案3,000円）や継続プランでの過去問添削に対応しています。"),
            (f"{univ}の2次試験の理科も指導対象ですか？", "黒田塾は英語・数学（数Ⅲ含む）・国語・社会・小論文・面接に対応しており、大学2次試験の理科は対象外です。"),
            ("共通テスト自己採点後から2/25前期試験までの短期計画も相談できますか？", "はい、45分無料面談（0円）で自己採点結果と2次配点比率から直前40日の優先順位を整理します。"),
        ]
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
            f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else f"<span>{n}</span>"
            for i, (n, u) in enumerate(crumbs)
        )
        t_ratio = _render_table(
            ["項目", f"{univ}の2次試験 概要目安（最新は公式募集要項を確認）"],
            [
                ["共テ：2次 配点比率目安", ratio_str],
                ["主な試験時間・科目構成", time_str],
                ["黒田塾の指導対応科目", "英語・数学（数Ⅲ含む）・国語・社会・小論文・面接（大学2次試験の理科は対象外）"],
            ],
        )
        t_month = _render_table(
            ["時期", "直前1ヶ月の練習順", "到達目標"],
            [
                ["1/18〜1/31", "過去問3〜5年分を本番同時間で演習＋1対1添削", "時間配分と失点パターンを確定"],
                ["2/1〜2/15", "弱点大問（英作文・数学論証・国社記述）の集中リライト", "部分点を落とさない答案の型を固定"],
                ["2/16〜2/24", "最新2年分の総仕上げ＋過去添削答案の解き直し", "本番当日の撤退ラインと検算手順を確認"],
            ],
        )
        sub_li = "".join(f'<li><a href="{u}">{univ} 科目別・学部別対策（{u.strip("/").split("/")[-1]}）</a></li>' for u in sub_links)
        faq_html = "".join(
            f'<details style="margin:.6rem 0;padding:.75rem 1rem;border:1px solid #e2e8f0;border-radius:8px;background:#fff;">'
            f'<summary style="font-weight:700;cursor:pointer;">{q}</summary>'
            f'<p style="margin:.5rem 0 0;">{a}</p></details>'
            for q, a in faqs
        )
        line_msg = f"「{univ}の2次試験対策」を読みました。2次記述の添削と対策計画について45分無料相談を希望します。"
        line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
        html = (
            f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{title}</title>"
            f'<meta name="description" content="{desc}">'
            f'<link rel="canonical" href="{full_url}">'
            f'<meta property="og:title" content="{title}">'
            f'<meta property="og:description" content="{desc}">'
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
            f"<h1>{h1}</h1>"
            f'<p style="font-size:1.02rem;line-height:1.8;margin:1rem 0 1.5rem;">{core_desc}</p>'
            f'<section style="margin:1.5rem 0;"><h2>2次：共通テスト配点比率と試験構成</h2>{t_ratio}</section>'
            f'<section style="margin:1.5rem 0;"><h2>部分点が来る答案の型（科目別）</h2>'
            f'<ul style="line-height:1.9;">'
            f'<li><strong>英語</strong>：下線部和訳は構文の骨格を崩さず自然な日本語に整え、自由英作文・和文英訳は「平易で文法ミスのない文」で減点ゼロを狙います。</li>'
            f'<li><strong>数学</strong>：完答できない問題でも、方針の宣言・場合分けの枠組み・途中式を明記して確実に部分点を回収します。</li>'
            f'<li><strong>国語・社会</strong>：設問の要求する要素を箇条書きで洗い出してから字数・解答欄に収める構成手順を徹底します。</li>'
            f'</ul></section>'
            f'<section style="margin:1.5rem 0;"><h2>直前1ヶ月の練習順</h2>{t_month}</section>'
            f'<section style="margin:1.5rem 0;padding:1rem;border:1px dashed #64748b;border-radius:8px;background:#f8fafc;">'
            f'<h2 style="font-size:1.1rem;margin:0 0 .4rem;">2027年度 前期2次試験（2/25〜）当日講評・速報枠</h2>'
            f'<p style="margin:0;font-size:.92rem;line-height:1.7;">2027年2月25日実施の前期日程終了後、{univ}の出題傾向・難易度変化と次年度受験生への対策ポイントを本枠へ追記します。</p>'
            f'</section>'
            f'<section style="margin:1.5rem 0;"><h2>関連ページ（大学ハブ・過去問DB・データDB）</h2><ul style="line-height:1.9;">'
            f'<li><a href="{spec_hub}">{univ} 総合対策ハブ（学部別一覧）</a></li>{sub_li}'
            f'<li><a href="/kakomon-db/">過去問データベース一覧</a> / <a href="/data/">配点・合格最低点データDB</a></li>'
            f'<li><a href="/nijishiken/">国公立 2次試験対策ハブ（上位10大学一覧）</a></li>'
            f'</ul></section>'
            f'<section style="margin:2rem 0;"><h2>よくある質問</h2>{faq_html}</section>'
            f'<section class="card" data-gemini-step="26" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
            f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">45分無料相談・2次過去問添削（公式LINE）</h2>'
            f'<p style="margin:0 0 .8rem;">東大教育学部卒の代表・黒田清友が1対1で{univ}の2次記述対策を設計します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
            f'<p style="margin:0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
            f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
            f"</section></main>{footer_html}</body></html>"
        )
        out_fp.write_text(html, encoding="utf-8")
        created += 1

    # Wire /nijishiken/index.html to all 10 new /nijishiken/{univ}/ pages
    hub_fp = NIJI / "index.html"
    hub_wired = 0
    if hub_fp.is_file():
        htxt = hub_fp.read_text(encoding="utf-8")
        marker = "<!-- gemini-step26-niji10:start -->"
        if marker not in htxt:
            items = "".join(
                f'<li><a href="/nijishiken/{slug}/">{univ}の2次試験対策【2027年度】（配点比率・部分点の型・2/25速報枠）</a></li>'
                for slug, univ, *_ in NIJI_TOP10
            )
            block = (
                f"\n{marker}\n"
                '<section class="card" data-gemini-step="26-niji10" style="margin:1.75rem 0;padding:1.25rem;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc;">'
                '<h2 style="font-size:1.15rem;margin:0 0 .5rem;">【2027年度】大学別 2次試験専用ガイド（上位10校）</h2>'
                f'<ul style="margin:0;padding-left:1.2rem;line-height:1.9;">{items}</ul>'
                '</section>\n<!-- gemini-step26-niji10:end -->\n'
            )
            idx = htxt.rfind("</main>")
            if idx != -1:
                hub_fp.write_text(htxt[:idx] + block + htxt[idx:], encoding="utf-8")
                hub_wired = 1

    return created, hub_wired


def main():
    u19 = step26a_upgrade_19_subjects()
    c10, w10 = step26b_nijishiken_top10()
    print(f"Step 26 complete: kyotsu_19_upgraded={u19}, nijishiken_top10_created={c10}, nijishiken_hub_wired={w10}")


if __name__ == "__main__":
    main()
