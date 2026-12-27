# 共食い（カニバリゼーション）301統合 候補リスト（自動抽出）

抽出日: 2026-12-27 / 対象: サイト全HTMLページ

## 重要ルール（実行前チェック）
- **GSC（Search Console）で直近90日のクリック・表示回数を確認するまで一括301統合を実行しないこと。**
- 同一テーマで複数URLが存在するグループのうち、**クリック・表示・被リンクが強い方を「正本（残すURL）」**とし、弱い方を `public/_redirects` に `301` 統合する。
- 意図が異なるページ（例：`/juku/shakaijin/` と `/online-juku/shakaijin/` のように検索意図が分かれる場合）は統合せず、相互リンクとtitle差別化で棲み分ける。

## 同一スラッグ重複グループ（154 グループ検出）

### `ai-training` (2 URLs)
- `/ai-training/` — 法人向けAI研修｜非エンジニアの生成AI実務と定着支援
- `/business/ai-training/` — 法人向けAI導入支援｜担当者がいない企業の生成AI活用｜黒田塾

### `akahon` (2 URLs)
- `/kakomon-taisaku/akahon/` — 赤本・青本・黒本の違い｜過年度版の中古の注意点｜黒田塾
- `/sankosho-db/akahon/` — 大学入試シリーズ（赤本）の使い方｜レベル・順番・失敗｜黒田塾

### `aoyama-gakuin` (4 URLs)
- `/eiken-riyou/aoyama-gakuin/` — 青山学院大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/aoyama-gakuin/` — 青山学院大学 共通テスト利用｜学部ごとの科目を確認｜黒田塾
- `/specialty/aoyama-gakuin/` — 青山学院大学の入試対策｜青学の方式選びと経済学部の数学｜黒田塾
- `/suisen/aoyama-gakuin/` — 青山学院大学の推薦入試｜自己推薦5学科の出願要件と書類｜黒田塾

### `ashikiri` (2 URLs)
- `/specialty/ashikiri/` — 旧帝大の共通テスト足切り｜基準の確認先と避け方｜黒田塾
- `/terms/ashikiri/` — 足切りとは｜二段階選抜との関係と注意点｜黒田塾

### `bunkei-sugaku` (2 URLs)
- `/kijutsu/bunkei-sugaku/` — 文系数学の記述対策｜答案の5段階と部分点｜黒田塾
- `/sankosho-fukushuu/bunkei-sugaku/` — 文系数学の問題集の進め方｜典型問題と解き直し｜黒田塾

### `butsuri` (2 URLs)
- `/kyotsu/butsuri/` — 共通テスト物理対策｜60分の時間配分・参考書ルートと全体得点戦略｜黒田塾
- `/subject/butsuri/` — 物理の勉強法｜力学・電磁気の立式手順【東大卒が解説】

### `chiba` (2 URLs)
- `/area/chiba/` — 千葉のオンライン塾｜個別指導の選び方｜黒田塾
- `/specialty/chiba/` — 千葉大学対策なら黒田塾｜二次900点・全1,375点の配点

### `chiri` (2 URLs)
- `/kyotsu/chiri/` — 共通テスト地理の対策｜統計・地図問題の読み方と配点｜黒田塾
- `/subject/chiri/` — 地理の勉強法｜統計・地形図から地誌への順【東大卒が解説】

### `chokuzen` (2 URLs)
- `/juku/chokuzen/` — 直前期の塾｜入試前の追い込みと過ごし方｜黒田塾
- `/online-juku/chokuzen/` — オンライン塾 直前期｜過去問と答案で仕上げる｜黒田塾

### `chu1` (2 URLs)
- `/juku/chu1/` — 中1の塾｜中学の勉強のスタートと選び方｜黒田塾
- `/koko-juken/chu1/` — 中1から塾に通う前に決める3つのこと｜高校受験の3年計画｜黒田塾

### `chu2` (2 URLs)
- `/juku/chu2/` — 中2の塾｜中だるみの直し方と塾選び｜黒田塾
- `/koko-juken/chu2/` — 中2から塾に通う目的は苦手の特定｜内申と部活の両立｜黒田塾

### `chugaku-juken` (2 URLs)
- `/chugaku-juken/` — 中学受験の個別指導｜授業・宿題・直しの3層設計｜黒田塾
- `/online-juku/chugaku-juken/` — オンライン塾で中学受験｜東大卒塾長が1対1で指導｜黒田塾

### `chuo` (4 URLs)
- `/eiken-riyou/chuo/` — 中央大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/chuo/` — 中央大学 共通テスト利用｜方式別の必要科目を確認｜黒田塾
- `/specialty/chuo/` — 中央大学の入試対策｜法学部の英語で条件文を読み解くコツ｜黒田塾
- `/suisen/chuo/` — 中央大学の推薦・総合型選抜｜自己推薦と高大接続型｜黒田塾

### `daigaku-juken` (2 URLs)
- `/daigaku-juken/` — 大学受験の塾選び｜志望校の配点から受講科目を決める方法｜黒田塾
- `/kousotsu-nintei/daigaku-juken/` — 高卒認定から大学受験｜共通テストと個別試験の進め方｜黒田塾

### `doshisha` (3 URLs)
- `/eiken-riyou/doshisha/` — 同志社大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/specialty/doshisha/` — 同志社大学対策なら黒田塾｜文系500点・英語200点
- `/suisen/doshisha/` — 同志社大学の推薦・総合型選抜｜AOと自己推薦の違い｜黒田塾

### `doshisha-eigo` (2 URLs)
- `/school/doshisha-eigo/` — 同志社英語の対策｜東大卒の塾長が100分200点の解き方
- `/specialty/doshisha-eigo/` — 同志社大学の英語対策｜長文2題＋会話＋和訳・英訳記述の100分攻略｜黒田塾

### `eigo-choubun` (4 URLs)
- `/kijutsu/eigo-choubun/` — 英語長文の記述対策｜和訳・内容説明・要約の型｜黒田塾
- `/kyotsu-daimon/eigo-choubun/` — 共通テスト英語長文｜第3〜8問の読み方と順番｜黒田塾
- `/sankosho-fukushuu/eigo-choubun/` — 英語長文の参考書の進め方｜レベル別と復習の手順｜黒田塾
- `/subject/eigo-choubun/` — 英語長文の勉強法｜精読から速読への順序【東大卒が解説】

### `eigo-listening` (2 URLs)
- `/koko-juken/eigo-listening/` — 高校受験英語リスニング｜聞き取りと復習の手順｜黒田塾
- `/kyotsu/eigo-listening/` — 共通テスト英語リスニング対策｜1回読み後半・先読みの攻略法｜黒田塾

### `erabikata` (2 URLs)
- `/online-juku/erabikata/` — 大学受験 オンライン塾 選び方｜確認する5点｜黒田塾
- `/pricing/erabikata/` — 面談のみ・授業のみ・両方のどれを選ぶ？受講プランの選び方｜黒田塾

### `fukuoka` (2 URLs)
- `/area/fukuoka/` — 福岡から受ける大学受験のオンライン塾｜九大英語と私大併願｜黒田塾
- `/specialty/fukuoka/` — 福岡県｜九大と九州私大の併願｜大学受験の黒田塾

### `fukushuu` (2 URLs)
- `/kakomon-taisaku/fukushuu/` — 過去問の復習｜解き直しと失点分類の順番｜黒田塾
- `/moshi-katsuyou/fukushuu/` — 模試の復習手順｜返却後1週間で回す順番｜黒田塾

### `futoko` (4 URLs)
- `/futoko/` — 不登校の子の塾｜自宅から再開する1対1の支援｜黒田塾
- `/koko-juken/futoko/` — 不登校の高校受験で先に確認する手続き｜出席扱いと調査書の3点
- `/online-juku/futoko/` — オンライン塾で不登校の子の大学受験を支える｜黒田塾
- `/terms/futoko/` — 不登校とは？定義と、高校・大学への進学の道筋｜黒田塾

### `gendaibun` (3 URLs)
- `/kijutsu/gendaibun/` — 現代文の記述対策｜根拠を拾い字数に収める順番｜黒田塾
- `/kyotsu/gendaibun/` — 共通テスト現代文の対策｜評論・小説の読み方と時間配分｜黒田塾
- `/subject/gendaibun/` — 現代文の勉強法｜読み順と記述の根拠取り【東大卒が解説】

### `heigan` (2 URLs)
- `/koko-juken/heigan/` — 高校受験の併願パターン｜東大卒の塾長が日程から組む5型
- `/terms/heigan/` — 併願とは｜何校受けるのが普通？専願との違いと失敗しない決め方｜黒田塾

### `hensachi` (2 URLs)
- `/chugaku-juken/hensachi/` — 中学受験の偏差値の上げ方｜東大卒の塾長が理由と順番
- `/terms/hensachi/` — 偏差値とは｜平均50の物差しと模試での読み方｜黒田塾

### `hensachi-40` (3 URLs)
- `/daigaku-juken/hensachi-40/` — 偏差値40台 大学受験｜志望校と科目の絞り方｜黒田塾
- `/juku/hensachi-40/` — 偏差値40台からの塾｜成績の上げ方と選び方｜黒田塾
- `/study-guides/hensachi-40/` — 偏差値40からの勉強法｜伸ばす科目と捨てる単元の決め方

### `hensachi-50` (2 URLs)
- `/daigaku-juken/hensachi-50/` — 偏差値50台 大学受験｜志望校の上げ方と科目｜黒田塾
- `/juku/hensachi-50/` — 偏差値50台からの塾｜逆転の計画と選び方｜黒田塾

### `hensachi-60` (3 URLs)
- `/daigaku-juken/hensachi-60/` — 偏差値60台 大学受験｜難関校の配点と記述対策｜黒田塾
- `/juku/hensachi-60/` — 偏差値60台からの塾｜難関大への伸ばし方｜黒田塾
- `/study-guides/hensachi-60/` — 偏差値60からの伸ばし方｜難関大の合格点への詰め方

### `hensachi-65` (2 URLs)
- `/daigaku-juken/hensachi-65/` — 偏差値65台 大学受験｜最難関の配点と答案｜黒田塾
- `/juku/hensachi-65/` — 偏差値65以上の塾｜難関大の記述と配点設計｜黒田塾

### `hikaku` (2 URLs)
- `/hikaku/` — 集団塾・個別指導・オンライン塾・家庭教師の違いと選び方｜黒田塾
- `/online-juku/hikaku/` — 大学受験 オンライン塾 比較｜3つの型で比べる｜黒田塾

### `hiroshima` (2 URLs)
- `/area/hiroshima/` — 広島のオンライン塾｜個別指導の選び方｜黒田塾
- `/specialty/hiroshima/` — 広島県｜広島大と県内私立の設計｜大学受験の黒田塾

### `hitotsubashi-eigo` (2 URLs)
- `/kokuritsu-koryaku/hitotsubashi-eigo/` — 一橋大学の英語攻略｜長文読解と自由英作文の手順｜黒田塾
- `/school/hitotsubashi-eigo/` — 一橋英語の参考書ルート｜120分・自由英作文の仕上げ｜黒田塾

### `hitotsubashi-shakai` (2 URLs)
- `/kokuritsu-koryaku/hitotsubashi-shakai/` — 一橋大学の地理歴史攻略｜論述の書き方と配点｜黒田塾
- `/specialty/hitotsubashi-shakai/` — 一橋社会学部の参考書ルート｜2次試験対策・英語280点地歴230点｜黒田塾

### `hitotsubashi-sugaku` (2 URLs)
- `/kokuritsu-koryaku/hitotsubashi-sugaku/` — 一橋大学の数学攻略｜文系数学の記述と配点｜黒田塾
- `/school/hitotsubashi-sugaku/` — 一橋数学対策｜120分・学部で変わる130〜260点｜黒田塾

### `hosei` (4 URLs)
- `/eiken-riyou/hosei/` — 法政大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/hosei/` — 法政大学 共通テスト利用｜学部ごとの科目と配点｜黒田塾
- `/specialty/hosei/` — 法政大学の入試対策｜T日程の併願と2科目の勉強時間｜黒田塾
- `/suisen/hosei/` — 法政大学の推薦・総合型選抜｜自己推薦入試の読み方｜黒田塾

### `hyotei-heikin` (2 URLs)
- `/study-guides/hyotei-heikin/` — 評定平均の計算方法（式と手順）｜足りない時の3つの選択肢｜黒田塾
- `/terms/hyotei-heikin/` — 評定平均とは｜計算方法と推薦入試での役割｜黒田塾

### `igakubu` (3 URLs)
- `/heigan-senryaku/igakubu/` — 医学部の併願戦略｜国公立と私立の組み方｜黒田塾
- `/online-juku/igakubu/` — 医学部合格コース｜オンライン個別指導・黒田塾（二次試験の理科は除きます）
- `/shoronbun-gakubu/igakubu/` — 医学部 小論文と面接｜生命倫理の論点｜黒田塾

### `igakubu-mensetsu` (2 URLs)
- `/specialty/igakubu-mensetsu/` — 医学部面接対策｜志望理由と深掘り質問の準備法｜黒田塾
- `/study-guides/igakubu-mensetsu/` — 医学部面接の対策｜質問の型と準備の進め方｜黒田塾

### `igakubu-sugaku` (2 URLs)
- `/school/igakubu-sugaku/` — 医学部数学の対策｜東大卒の塾長が部分点を積む設計
- `/specialty/igakubu-sugaku/` — 大問の取捨と部分点設計｜医学部数学の過去問対策｜黒田塾

### `iminasi` (3 URLs)
- `/chugaku-juken/iminasi/` — 中学受験の塾が意味ないと言われる理由｜東大卒の塾長が確かめる5点
- `/daigaku-juken/iminasi/` — 東大卒の塾長が教える塾が意味ないと言われるときの判定基準
- `/koko-juken/iminasi/` — 高校受験の塾が意味ないと感じたら｜内申に効く見方を東大卒が解説

### `itsukara` (2 URLs)
- `/daigaku-juken/itsukara/` — 予備校はいつから始めるか｜高1・高2・高3・浪人別の時期
- `/kakomon-taisaku/itsukara/` — 過去問はいつから始める｜夏・秋・冬の目安｜黒田塾

### `joho-1` (2 URLs)
- `/sankosho-fukushuu/joho-1/` — 情報Iの参考書の進め方｜共通テスト対策の順番｜黒田塾
- `/subject/joho-1/` — 情報Ⅰの勉強法｜プログラミングとデータ分析【東大卒が解説】

### `juku-itsukara` (2 URLs)
- `/koko-juken/juku-itsukara/` — 高校受験の塾はいつから｜東大卒の塾長が目的別の開始時期
- `/study-guides/juku-itsukara/` — 大学受験の塾はいつから？学年別の判断基準を東大卒が解説

### `juku-nashi` (3 URLs)
- `/chugaku-juken/juku-nashi/` — 塾なし中学受験の条件｜東大卒の塾長が独学の設計と限界
- `/daigaku-juken/juku-nashi/` — 塾なし大学受験｜東大卒の塾長が7類型の判断と独学の限界
- `/juku/juku-nashi/` — 塾なしで合格できるか｜独学の条件と塾の使い方｜黒田塾

### `kagaku` (2 URLs)
- `/kyotsu/kagaku/` — 共通テスト化学対策｜理論・無機・有機の配分と演習計画｜黒田塾
- `/subject/kagaku/` — 化学の勉強法｜理論計算・無機・有機の演習順【東大卒が解説】

### `kake-mochi` (3 URLs)
- `/hikaku/kake-mochi/` — 塾を2つ掛け持ちする場合の比較軸と費用｜黒田塾
- `/juku/kake-mochi/` — 塾の掛け持ち｜2つの塾を併用する前に見る点｜黒田塾
- `/online-juku/kake-mochi/` — オンライン塾を掛け持ちする前に見る確認点｜黒田塾

### `kakomon` (2 URLs)
- `/chugaku-juken/kakomon/` — 中学受験の過去問｜東大卒の塾長がいつから・何年分
- `/terms/kakomon/` — 過去問とは｜使い方と目標点の立て方｜黒田塾

### `kamen-ronin` (3 URLs)
- `/juku/kamen-ronin/` — 仮面浪人の塾｜大学の時間割と両立する計画｜黒田塾
- `/online-juku/kamen-ronin/` — 仮面浪人 オンライン塾｜大学と両立する学習計画｜黒田塾
- `/specialty/kamen-ronin/` — 仮面浪人の判断｜在籍と受験を両立する学習管理｜黒田塾

### `kanbun` (2 URLs)
- `/kyotsu/kanbun/` — 共通テスト漢文の対策｜句形5つと書き下しの手順｜黒田塾
- `/subject/kanbun/` — 漢文の勉強法｜句法・返り点・再読文字の順序【東大卒が解説】

### `kankandoritsu` (3 URLs)
- `/kyotsu-riyou/kankandoritsu/` — 関関同立 共通テスト利用｜4大学の科目を比較して確認｜黒田塾
- `/online-juku/kankandoritsu/` — 関関同立合格コース｜オンライン個別指導・黒田塾
- `/specialty/kankandoritsu/` — 関関同立完全対策なら黒田塾

### `kankandoritsu-eigo` (2 URLs)
- `/specialty/kankandoritsu-eigo/` — 4大学の形式差と配分｜関関同立英語の過去問対策｜黒田塾
- `/study-guides/kankandoritsu-eigo/` — 4大学の形式差と時間配分｜関関同立英語の過去問対策｜黒田塾

### `kansai` (3 URLs)
- `/eiken-riyou/kansai/` — 関西大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/specialty/kansai/` — 関西大学対策なら黒田塾｜450点中の英語配点で決める
- `/suisen/kansai/` — 関西大学 AO入試｜日程と書類の準備｜黒田塾

### `kansai-eigo` (2 URLs)
- `/school/kansai-eigo/` — 関西大学の英語｜90分200点の配点と外部試験利用｜黒田塾
- `/specialty/kansai-eigo/` — 関西大学の英語対策｜会話文・パラグラフ整序・長文2題の90分戦略｜黒田塾

### `keio` (4 URLs)
- `/eiken-riyou/keio/` — 慶應義塾大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/keio/` — 慶應義塾大学 共通テスト利用入試｜方式の有無から確認｜黒田塾
- `/specialty/keio/` — 慶應義塾大学の入試対策｜慶應法学部の小論文と答案の直し方｜黒田塾
- `/suisen/keio/` — 慶應義塾大学の推薦・総合型選抜｜出願条件と入試方式の解説｜黒田塾

### `keio-bungaku-shoronbun` (2 URLs)
- `/kakomon-db/keio-bungaku-shoronbun/` — 慶應義塾大学 文学部 小論文 課題文型（人文学の論考）の対策｜黒田塾
- `/specialty/keio-bungaku-shoronbun/` — 慶應文 小論文の参考書ルート｜90分100点の書き方｜黒田塾

### `keio-eigo` (2 URLs)
- `/school/keio-eigo/` — 慶應英語の時間配分｜東大卒の塾長が学部別の形式一覧
- `/specialty/keio-eigo/` — 慶應英語対策｜学部で違う形式と時間配分の決め方｜黒田塾

### `keio-hogaku-eigo` (3 URLs)
- `/daigaku-juken/sankosho-route/keio-hogaku-eigo/` — 慶應義塾大学 法学部 英語の参考書ルートの確認の確認｜黒田塾
- `/kakomon-db/keio-hogaku-eigo/` — 慶應義塾大学 法学部 英語 全マーク式の読解処理の対策｜黒田塾
- `/specialty/keio-hogaku-eigo/` — 慶應法 英語の過去問対策｜80分200点の解く順番｜黒田塾

### `keio-hogaku-shoronbun` (2 URLs)
- `/kakomon-db/keio-hogaku-shoronbun/` — 慶應義塾大学 法学部 小論文 意見対立＋統計資料型の対策｜黒田塾
- `/specialty/keio-hogaku-shoronbun/` — 慶應法 小論文の方式と採点条件｜60分100点の対策｜黒田塾

### `keio-keizai-sugaku` (2 URLs)
- `/daigaku-juken/sankosho-route/keio-keizai-sugaku/` — 慶應義塾大学 経済学部 数学の参考書ルート｜黒田塾
- `/specialty/keio-keizai-sugaku/` — A方式200点の仕上げ｜慶應経済 数学の参考書ルート｜黒田塾

### `keio-sfc-eigo` (2 URLs)
- `/kakomon-db/keio-sfc-eigo/` — 慶應義塾大学 総合政策学部・環境情報学部 英語 読解の処理｜黒田塾
- `/specialty/keio-sfc-eigo/` — 慶應SFC 英語の方式選択｜第1時限120分の組み方｜黒田塾

### `keio-sfc-shoronbun` (2 URLs)
- `/kakomon-db/keio-sfc-shoronbun/` — 慶應義塾大学 総合政策学部・環境情報学部 小論文 資料・データ型の論
- `/specialty/keio-sfc-shoronbun/` — 慶應SFC 小論文対策｜120分200点・半分を占める配点｜黒田塾

### `keio-shogaku-eigo` (2 URLs)
- `/daigaku-juken/sankosho-route/keio-shogaku-eigo/` — 慶應義塾大学 商学部 英語の参考書ルート｜黒田塾
- `/kakomon-db/keio-shogaku-eigo/` — 慶應義塾大学 商学部 英語 長文読解の処理の対策｜黒田塾

### `keio-shogaku-sugaku` (2 URLs)
- `/kakomon-db/keio-shogaku-sugaku/` — 慶應義塾大学 数学 限定範囲対策｜黒田塾
- `/specialty/keio-shogaku-sugaku/` — 慶應商 数学の参考書ルート｜70分100点の限定範囲｜黒田塾

### `keizai` (2 URLs)
- `/sankinkoryu-taisaku/keizai/` — 産近甲龍の経済学部対策｜入試科目と配点｜黒田塾
- `/shoronbun-gakubu/keizai/` — 経済学部の小論文と志望理由書｜論点の選び方｜黒田塾

### `kisotsu` (2 URLs)
- `/juku/kisotsu/` — 既卒の塾｜学習リズムと出願の整え方｜黒田塾
- `/online-juku/kisotsu/` — オンライン塾 既卒｜高卒後の受験を計画的に｜黒田塾

### `kobe` (2 URLs)
- `/area/kobe/` — 神戸のオンライン塾｜個別指導の選び方｜黒田塾
- `/specialty/kobe/` — 神戸大学対策｜2次試験・共通テストの傾向と勉強法｜黒田塾

### `kobetsu` (4 URLs)
- `/chugaku-juken/kobetsu/` — 中学受験の個別指導｜東大卒の塾長が向く条件と選び方
- `/daigaku-juken/kobetsu/` — 大学受験の個別指導｜講師・添削・記録の5基準｜黒田塾
- `/koko-juken/kobetsu/` — 高校受験の個別指導｜東大卒の塾長が向く条件と確認項目
- `/online-juku/kobetsu/` — オンライン個別指導の塾｜1対1の授業と担当講師の選び方｜黒田塾

### `kobetsu-vs-shudan` (2 URLs)
- `/hikaku/kobetsu-vs-shudan/` — 個別指導と集団塾はどっちがいい？｜比較と選び方｜黒田塾
- `/study-guides/kobetsu-vs-shudan/` — 個別指導と集団塾の違い｜東大卒の塾長が教える向き不向き

### `kobun` (3 URLs)
- `/kyotsu/kobun/` — 共通テスト古文の対策｜助動詞・敬語・主語の解き方｜黒田塾
- `/sankosho-fukushuu/kobun/` — 古文の参考書の進め方｜単語・文法・読解の順番｜黒田塾
- `/subject/kobun/` — 古文の勉強法｜助動詞・敬語・主語補いの順序【東大卒が解説】

### `koko-juken` (2 URLs)
- `/koko-juken/` — 高校受験の塾｜内申点と当日点から逆算する中学生の指導｜黒田塾
- `/online-juku/koko-juken/` — オンライン塾で高校受験｜中学生の塾選びと内申・当日点の対策｜黒田塾

### `kokuritsu-shiritsu` (2 URLs)
- `/goukaku-tetsuzuki/kokuritsu-shiritsu/` — 国公立と私立の入学手続きの違い｜お金と期限｜黒田塾
- `/heigan-senryaku/kokuritsu-shiritsu/` — 国公立と私大の併願戦略｜共通テストと二次の配分｜黒田塾

### `konan` (2 URLs)
- `/sankinkoryu-taisaku/konan/` — 甲南大学の入試対策｜一般選抜の科目と英語｜黒田塾
- `/specialty/konan/` — 甲南大学対策｜入試傾向・過去問・勉強法｜黒田塾

### `kounai-senko` (2 URLs)
- `/study-guides/kounai-senko/` — 校内選考の基準と通らない時の対策｜指定校推薦の仕組み｜黒田塾
- `/terms/kounai-senko/` — 校内選考とは｜指定校推薦の学内選考の仕組み｜黒田塾

### `kumiwake-test` (2 URLs)
- `/chugaku-juken/kumiwake-test/` — 中学受験の組分けテスト対策｜範囲のない実力テストの勉強法｜黒田塾
- `/study-guides/kumiwake-test/` — 組分けテストの対策と受けた後の進め方｜黒田塾

### `kuriage-gokaku` (2 URLs)
- `/study-guides/kuriage-gokaku/` — 繰り上げ合格・補欠合格の仕組み｜連絡の来方と待つ間の判断｜黒田塾
- `/terms/kuriage-gokaku/` — 繰り上げ合格とは｜補欠からの合格の仕組み｜黒田塾

### `kwansei-gakuin` (3 URLs)
- `/eiken-riyou/kwansei-gakuin/` — 関西学院大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/specialty/kwansei-gakuin/` — 関西学院大学対策なら黒田塾｜傾斜と均等、2つの配点型
- `/suisen/kwansei-gakuin/` — 関西学院大学の総合型選抜｜探究評価型の書類と面接｜黒田塾

### `kwansei-gakuin-eigo` (2 URLs)
- `/school/kwansei-gakuin-eigo/` — 関学英語の対策｜東大卒の塾長が傾斜配点から組む順番
- `/specialty/kwansei-gakuin-eigo/` — 関西学院大学の英語対策｜長文3題＋文法・整序・会話の90分戦略｜黒田塾

### `kyodai` (3 URLs)
- `/online-juku/kyodai/` — 京都大学合格コース｜オンライン個別指導・黒田塾
- `/specialty/kyodai/` — 京都大学の入試対策｜2次試験対策・京大英語の英文和訳と答案の見直し方｜黒田塾
- `/suisen/kyodai/` — 京都大学の特色入試対策｜書類と考査を学部から組み立てる｜黒田塾

### `kyodai-eigo` (2 URLs)
- `/school/kyodai-eigo/` — 120分の解く順番と配分｜京大英語の過去問対策｜黒田塾
- `/specialty/kyodai-eigo/` — 京大英語の対策｜2次試験対策・英文和訳と和文英訳・自由英作文の答案添削｜黒田塾

### `kyodai-kokugo` (3 URLs)
- `/school/kyodai-kokugo/` — 京大国語の時間配分｜東大卒の塾長が記述の解答欄設計
- `/specialty/kyodai-kokugo/` — 京大国語の対策｜2次試験対策・現代文・古文の長文記述と根拠の拾い方｜黒田塾
- `/study-guides/kyodai-kokugo/` — 京大国語｜東大卒の塾長が記述答案の進め方

### `kyodai-sugaku` (2 URLs)
- `/school/kyodai-sugaku/` — 京大数学の方式差｜文系120分と理系150分の範囲｜黒田塾
- `/specialty/kyodai-sugaku/` — 京大数学の対策｜2次試験対策・文系・理系の記述証明と部分点の取り方｜黒田塾

### `kyoto` (2 URLs)
- `/area/kyoto/` — 京都から受けるオンライン個別指導｜京大数学の記述と答案添削｜黒田塾
- `/specialty/kyoto/` — 京都府｜京大と関関同立の設計｜大学受験の黒田塾

### `kyoto-sangyo` (2 URLs)
- `/sankinkoryu-taisaku/kyoto-sangyo/` — 京都産業大学の入試対策｜一般選抜の科目と方式｜黒田塾
- `/specialty/kyoto-sangyo/` — 京都産業大学対策なら黒田塾

### `kyotsu` (2 URLs)
- `/kyotsu/` — 共通テスト科目別対策｜12科目の対策と時間配分｜黒田塾
- `/kakomon-taisaku/kyotsu/` — 共通テストの過去問｜時間配分と選択科目｜黒田塾

### `kyotsu-test` (3 URLs)
- `/daigaku-juken/kyotsu-test/` — 共通テストの年間計画｜東大卒の塾長が優先順位を設計
- `/specialty/kyotsu-test/` — 共通テスト 塾｜時間配分と科目別対策を東大卒が直接指導｜黒田塾
- `/terms/kyotsu-test/` — 共通テストとは｜国公立・私立での使われ方｜黒田塾

### `kyushu-eigo` (2 URLs)
- `/kokuritsu-koryaku/kyushu-eigo/` — 九州大学の英語攻略｜長文読解と英作文の対策｜黒田塾
- `/specialty/kyushu-eigo/` — 学部で変わる配点と時間配分｜2次試験対策・九大英語の過去問対策｜黒田塾

### `kyutei` (2 URLs)
- `/online-juku/kyutei/` — 旧帝大合格コース｜オンライン個別指導・黒田塾
- `/specialty/kyutei/` — 旧帝大完全対策なら黒田塾

### `level-betsu` (2 URLs)
- `/daigaku-juken/sankosho-route/level-betsu/` — 志望校別参考書ルート｜日東駒専・MARCH・早慶・旧帝大・東京一工｜黒田塾
- `/sankosho-fukushuu/level-betsu/` — 参考書のレベル別選び方｜基礎・標準・応用の見分け方｜黒田塾

### `march` (3 URLs)
- `/kyotsu-riyou/march/` — MARCH 共通テスト利用入試｜5大学の科目を並べて確認｜黒田塾
- `/online-juku/march/` — MARCH合格コース｜オンライン個別指導・黒田塾
- `/specialty/march/` — MARCH完全対策なら黒田塾

### `march-eigo` (2 URLs)
- `/specialty/march-eigo/` — MARCH英語対策｜5大学で違う長文形式と時間配分｜黒田塾
- `/study-guides/march-eigo/` — MARCH英語の対策｜長文の読み方と順番｜黒田塾

### `meiji` (4 URLs)
- `/eiken-riyou/meiji/` — 明治大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/meiji/` — 明治大学の共通テスト利用｜学部別の科目を確認｜黒田塾
- `/specialty/meiji/` — 明治大学の入試対策｜学部別・全学部統一の英語の勉強法｜黒田塾
- `/suisen/meiji/` — 明治大学の推薦・総合型選抜｜自己推薦の学部別の違い｜黒田塾

### `mensetsu` (3 URLs)
- `/chugaku-juken/mensetsu/` — 中学受験の面接対策｜東大卒の塾長が質問の系統と答え方
- `/subject/mensetsu/` — 面接の勉強法｜志望理由との整合と回答の型【東大卒が解説】
- `/terms/mensetsu/` — 面接とは｜推薦・総合型で聞かれることと役割｜黒田塾

### `mensetsu-shitsumon` (2 URLs)
- `/hikaku/mensetsu-shitsumon/` — 塾の面談で聞くこと｜事前の準備と質問例｜黒田塾
- `/study-guides/mensetsu-shitsumon/` — 大学受験の面接でよく聞かれる質問20｜答え方の型と準備｜黒田塾

### `moshi` (2 URLs)
- `/moshi/` — 模試を受けた後の復習法｜判定と失点の使い方｜黒田塾
- `/koko-juken/moshi/` — 高校受験模試の復習｜判定の読み方と直し方｜黒田塾

### `nagoya` (2 URLs)
- `/area/nagoya/` — 名古屋から受ける大学受験のオンライン塾｜名大と南山大の併願対策｜黒田塾
- `/specialty/nagoya/` — 名古屋大学の入試対策｜2次試験対策・名大文系数学の記述と解答の見直し方｜黒田塾

### `nagoya-sugaku` (2 URLs)
- `/kokuritsu-koryaku/nagoya-sugaku/` — 名古屋大学の数学攻略｜理系数学の証明と計算｜黒田塾
- `/specialty/nagoya-sugaku/` — 90分の論述と公式集の使い方｜2次試験対策・名大数学の過去問対策｜黒田塾

### `naishin-keisan` (2 URLs)
- `/study-guides/naishin-keisan/` — 内申の計算方法｜都道府県で違う調査書点の仕組み｜黒田塾
- `/tools/naishin-keisan/` — 内申点計算ツール｜9教科の合計と評定平均｜黒田塾

### `naming` (2 URLs)
- `/naming/` — 黒田塾（東大黒田塾）と同名・類似名との違い｜見分け方
- `/about/naming/` — 黒田塾 どれ？同名の塾・法人の見分け方｜黒田塾

### `nantonaku` (2 URLs)
- `/nantonaku/` — 塾に通う意味｜東大卒の塾長がなんとなくの4類型と辞める判断
- `/nantonaku/nantonaku/` — なんとなく塾に通っている人へ｜続ける・変えるの判断材料

### `nihonshi` (4 URLs)
- `/kyotsu/nihonshi/` — 共通テスト日本史の対策｜歴史総合と資料問題の読み方｜黒田塾
- `/sankinkoryu-taisaku/nihonshi/` — 産近甲龍の日本史対策｜近現代と用語整理｜黒田塾
- `/sankosho-fukushuu/nihonshi/` — 日本史の参考書の進め方｜通史と一問一答の回し方｜黒田塾
- `/subject/nihonshi/` — 日本史の勉強法｜時代区分・史料・論述の順【東大卒が解説】

### `niigata` (2 URLs)
- `/area/niigata/` — 新潟のオンライン塾｜個別指導の選び方｜黒田塾
- `/specialty/niigata/` — 新潟県｜新潟大と圏域別の計画｜大学受験の黒田塾

### `nijishiken` (2 URLs)
- `/nijishiken/` — 2次試験対策｜国公立上位10大学の記述・論述攻略ハブ｜黒田塾
- `/specialty/nijishiken/` — 二次試験・記述の過去問対策｜答案添削で部分点を積む｜黒田塾

### `nittokomasen` (3 URLs)
- `/eiken-riyou/nittokomasen/` — 日東駒専 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/nittokomasen/` — 日東駒専 共通テスト利用｜4大学の科目を確認｜黒田塾
- `/online-juku/nittokomasen/` — 日東駒専合格コース｜オンライン個別指導・黒田塾

### `nooto` (2 URLs)
- `/kakomon-taisaku/nooto/` — 過去問ノートの作り方｜問題・理由・解き直しの記録｜黒田塾
- `/moshi-katsuyou/nooto/` — 模試の解き直しノート｜作り方と使い方｜黒田塾

### `okayama` (2 URLs)
- `/area/okayama/` — 岡山のオンライン塾｜個別指導の選び方｜黒田塾
- `/specialty/okayama/` — 岡山県｜岡山大と私立併願の設計｜大学受験の黒田塾

### `online` (3 URLs)
- `/chugaku-juken/online/` — 中学受験のオンライン塾の選び方｜東大卒の塾長が見る5点
- `/daigaku-juken/online/` — 大学受験をオンラインで進める方法｜映像授業・個別指導・自習の週間例｜黒田塾
- `/koko-juken/online/` — 高校受験のオンライン完結｜東大卒の塾長が週の設計

### `online-erabikata` (2 URLs)
- `/hikaku/online-erabikata/` — オンライン塾の選び方｜比較の7つの基準｜黒田塾
- `/tenshu/online-erabikata/` — オンライン塾の契約前確認｜選び方で見る5点｜黒田塾

### `osaka` (2 URLs)
- `/area/osaka/` — 大阪から受ける大学受験のオンライン塾｜阪大・大阪公立大と関大の対策｜黒田塾
- `/specialty/osaka/` — 大阪大学の入試対策｜2次試験対策・阪大英語の和文英訳と復習の進め方｜黒田塾

### `osaka-eigo` (2 URLs)
- `/kokuritsu-koryaku/osaka-eigo/` — 阪大英語の攻略｜長文和訳と自由英作文の手順｜黒田塾
- `/specialty/osaka-eigo/` — 和訳英作文の仕上げ順序｜2次試験対策・阪大英語の参考書ルート｜黒田塾

### `rikei-sugaku` (2 URLs)
- `/kijutsu/rikei-sugaku/` — 理系数学の答案の書き方｜論証と場合分け｜黒田塾
- `/sankosho-fukushuu/rikei-sugaku/` — 理系数学の参考書の進め方｜数学Ⅲまでの順番と復習｜黒田塾

### `rikkyo` (4 URLs)
- `/eiken-riyou/rikkyo/` — 立教大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/kyotsu-riyou/rikkyo/` — 立教大学 共通テスト利用｜方式ごとの英語の扱い｜黒田塾
- `/specialty/rikkyo/` — 立教大学の入試対策｜英語の扱いと文学部の現代文の勉強法｜黒田塾
- `/suisen/rikkyo/` — 立教大学の推薦・総合型選抜｜自由選抜とアスリート選抜｜黒田塾

### `rinri` (2 URLs)
- `/kyotsu/rinri/` — 共通テスト公共・倫理の対策｜倫理75点の分野別配分｜黒田塾
- `/subject/rinri/` — 倫理の勉強法｜思想の対比表と読解の優先順【東大卒が解説】

### `ritsumeikan` (3 URLs)
- `/eiken-riyou/ritsumeikan/` — 立命館大学 英検利用入試｜方式と必要級の確認｜黒田塾
- `/specialty/ritsumeikan/` — 立命館大学対策なら黒田塾｜全学統一320点の配点
- `/suisen/ritsumeikan/` — 立命館大学の推薦・総合型選抜｜学部ごとの方式と時期｜黒田塾

### `ritsumeikan-eigo` (2 URLs)
- `/school/ritsumeikan-eigo/` — 立命館英語の対策｜東大卒の塾長が80分120点の解き方
- `/specialty/ritsumeikan-eigo/` — 立命館大学の英語対策｜80分5題（長文・会話・文法語彙）の高速処理｜黒田塾

### `ronin` (4 URLs)
- `/daigaku-juken/ronin/` — 浪人の予備校の選び方｜東大卒の塾長が自宅浪人との比較
- `/juku/ronin/` — 浪人の塾｜宅浪・予備校併用の選び方｜黒田塾
- `/online-juku/ronin/` — 浪人生のオンライン塾｜宅浪と予備校併用の学習管理・添削｜黒田塾
- `/specialty/ronin/` — 浪人 塾なら黒田塾｜浪人生の答案分析と学習管理

### `ryukoku` (2 URLs)
- `/sankinkoryu-taisaku/ryukoku/` — 龍谷大学の入試対策｜一般選抜の日程と科目｜黒田塾
- `/specialty/ryukoku/` — 龍谷大学対策｜入試傾向・過去問・勉強法｜黒田塾

### `saijuken` (3 URLs)
- `/juku/saijuken/` — 再受験の塾｜使える時間から計画を組む｜黒田塾
- `/online-juku/saijuken/` — オンライン塾 再受験｜働きながらでも学べる｜黒田塾
- `/specialty/saijuken/` — 再受験・社会人の大学受験対策｜働きながら進める順番｜黒田塾

### `sansu-nigate` (2 URLs)
- `/chugaku-juken/sansu-nigate/` — 中学受験の算数の苦手克服｜東大卒の塾長が3層の原因
- `/juku/sansu-nigate/` — 数学・算数が苦手な人の塾｜計算から立て直す｜黒田塾

### `seikei` (3 URLs)
- `/kyotsu/seikei/` — 共通テスト公共・政治経済の対策｜政経75点の配点と計算問題｜黒田塾
- `/specialty/seikei/` — 成蹊大学対策｜入試傾向・過去問・勉強法｜黒田塾
- `/subject/seikei/` — 政治・経済の勉強法｜制度比較と計算問題【東大卒が解説】

### `seiseki-agaranai` (3 URLs)
- `/daigaku-juken/seiseki-agaranai/` — 成績が上がらない原因5つ｜東大卒の塾長が塾に通う高校生へ
- `/juku/seiseki-agaranai/` — 塾に行っても成績が上がらない｜原因と塾の見直し｜黒田塾
- `/study-guides/seiseki-agaranai/` — 勉強しても成績が上がらない理由｜原因の切り分け方｜黒田塾
