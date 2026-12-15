# 黒田塾 深掘りSEO/AIO診断（第11弾・新観点）

- 実行日: 2026-12-15
- 対象: インデックス対象 732ページ（総HTML 733）
- 観点: 62（既存82観点とは重複しない新観点。PASS 46 / WARN 11 / FAIL 5）

## カテゴリ別

| カテゴリ | PASS | WARN | FAIL |
| --- | --- | --- | --- |
| Delivery | 6 | 4 | 1 |
| Crawl | 7 | 2 | 1 |
| On-Page | 7 | 4 | 0 |
| Schema | 8 | 0 | 2 |
| AIO | 8 | 0 | 0 |
| CRO | 6 | 0 | 0 |
| Quality | 4 | 1 | 1 |

## P0 — FAIL（検索・AI検索への流入に直結）（5件）

- **#1051 [Delivery] 未使用スタイルシートを読み込まない（安全に外せるもの）** — 未使用CSSのあるページ 6/733（growth-r20-669164207105.css×6ページ）（例: growth-r20-669164207105.css: 6ページ）
- **#115 [Crawl] 更新日の三重一致（last-modified・sitemap・dateModified）** — 不一致 1件（例: /materials/ (JSON-LD ['2026-12-10'] / meta 2026-11-28)）
- **#131 [Schema] パンくずの JSON-LD が画面の名称・URLと一致** — 不一致 7件（例: /data/hitotsubashi-math/ (一橋大学 数学の出題データ / 一橋大学 数学 出題データ（2019〜2026年）)／/data/kyoto-rikei-math/ (京大理系数学の出題データ / 京都大学 理系数学 出題データ（1998〜2026年）)／/data/osaka-rikei-math/ (阪大理系数学の出題データ / 大阪大学 理系数学 出題データ（2019〜2026年）)）
- **#139 [Schema] 構造化データの料金が料金ページの本文と一致** — Offer価格 8種 / 本文にない額 3件（例: 19800／29800／49800）
- **#155 [Quality] 隠しテキスト・キーワード詰め込みがない** — 疑い 1件（例: /eitango/）

## P1 — WARN（改善余地）（11件）

- **#104 [Delivery] 1ページの参照CSS合計 ≤ 70KB** — 超過 2件（中央値 64KB）（例: /contact/ (72KB)／/todai-juku/ (68KB)）
- **#105 [Delivery] インラインCSS ≤ 6KB/ページ** — 超過 1件（例: /eitango/ (9115 bytes)）
- **#106 [Delivery] インラインJS（JSON-LD以外）≤ 1KB/ページ** — 超過 1件（例: /eitango/ (20366 bytes)）
- **#110 [Delivery] モバイルでの初期表示の総重量 ≤ 220KB（srcsetの最小版で見積り）** — 超過 3件（最大 323KB / /study-guides/、中央値 130KB）（例: /about/ (269KB)／/ (227KB)／/study-guides/ (323KB)）
- **#111 [Crawl] トップから3クリック以内に全ページ** — 4クリック以上 1件 / 到達不能 0件 （最大深度 4）（例: /study-guides/shiritsu-ippan-chokuzen/ (depth 4)）
- **#120 [Crawl] 本文（main）内からの被リンク2本以上（ナビ・フッター依存の解消）** — 2本未満 18/732（例: /eitango/ (0)／/materials/roadmap/ (1)／/study-guides/chihou-kokuritsu-exam-guide/ (0)）
- **#121 [On-Page] title の表示幅 ≤ 66（SERPで切れない）** — 66超 19件（最大 80）（例: /study-guides/kyotsu-mark-sheet/ (80) 共通テストのマークミスを防ぐ｜塗り方・確認のタイミング・ずれたときの／/study-guides/sokei-exam-guide/ (76) 早慶受験対策の全体像｜早稲田と慶應でまったく違う入試方式と科目別対策／/study-guides/chihou-kokuritsu-exam-guide/ (74) 地方国立大学の受験対策｜共通テストと二次の配点から逆算する学習設計｜）
- **#122 [On-Page] description ≤ 120字（読み切れる長さ）** — 120字超 6件（最大 130字）（例: /for-parents/ (130字)／/ (127字)／/todai-juku/ (126字)）
- **#123 [On-Page] H1 が title の主題語（3文字n-gram）を含む** — 不一致 21件（例: /area/ (大学受験のオンライン塾なら黒田塾 / 対応エリアは全国47都道府県。教)／/chugaku-juken/sho4/ (東大卒の塾長が教える小4からの中 / 小4の1年は、点数より「型」を作)／/english-support/ (英語に強い黒田塾 / 単語は分かる。でも、長文になると)）
- **#129 [On-Page] 本文の H2 が5つ以上（構造化された本文）** — 5未満 1件（例: /eitango/ (2)）
- **#160 [Quality] 主要タグの開閉が揃っている** — 不備 2件（例: /materials/roadmap/ (</main> が余る)／/materials/roadmap/ (未閉じ: html,body)）

## 全項目

| # | 分類 | 観点 | 判定 | 詳細 |
| --- | --- | --- | --- | --- |
| 101 | Delivery | サードパーティ（GTM）への preconnect / dns-prefetch | PASS | 全ページで事前接続あり |
| 102 | Delivery | LCP画像の preload（トップのヒーロー画像） | PASS | preload あり |
| 103 | Delivery | 大きい画像の srcset（モバイルへの過大配信を避ける） | PASS | srcset なし 0件 |
| 104 | Delivery | 1ページの参照CSS合計 ≤ 70KB | WARN | 超過 2件（中央値 64KB） |
| 1051 | Delivery | 未使用スタイルシートを読み込まない（安全に外せるもの） | FAIL | 未使用CSSのあるページ 6/733（growth-r20-669164207105.css×6ページ） |
| 105 | Delivery | インラインCSS ≤ 6KB/ページ | WARN | 超過 1件 |
| 106 | Delivery | インラインJS（JSON-LD以外）≤ 1KB/ページ | WARN | 超過 1件 |
| 107 | Delivery | 参照アセット全てに Cache-Control 規則 | PASS | 規則なし 0件 |
| 108 | Delivery | ハッシュ付きCSS/JSは immutable キャッシュ | PASS | immutable でない 0件 |
| 109 | Delivery | レンダリングを止める外部JSがない（defer/async） | PASS | ブロッキング 0件 |
| 110 | Delivery | モバイルでの初期表示の総重量 ≤ 220KB（srcsetの最小版で見積り） | WARN | 超過 3件（最大 323KB / /study-guides/、中央値 130KB） |
| 111 | Crawl | トップから3クリック以内に全ページ | WARN | 4クリック以上 1件 / 到達不能 0件 （最大深度 4） |
| 112 | Crawl | ページ内アンカー（#id）の到達性 | PASS | 行き先なし 0件 |
| 113 | Crawl | canonical = og:url（厳密一致） | PASS | 不一致 0件 |
| 114 | Crawl | canonical が sitemap.xml の loc と一致 | PASS | 不一致 0件 |
| 115 | Crawl | 更新日の三重一致（last-modified・sitemap・dateModified） | FAIL | 不一致 1件 |
| 116 | Crawl | sitemap の lastmod が ISO 形式・未来日なし | PASS | 不備 0件 |
| 117 | Crawl | target=_blank の外部リンクに rel=noopener | PASS | noopener なし 0件 |
| 118 | Crawl | 公的・学術ドメイン（go.jp/ac.jp）への一次情報参照 | PASS | 38ドメイン: ac.tsukuba.ac.jp, adm.sophia.ac.jp, admission.ritsumei.ac.jp, admissions.isct.ac.jp, admissions.tohoku.ac.jp, gakubunyushi.doshisha.ac.jp, juken.hit-u.ac.jp, kaisoku.kawai-juku.ac.jp, nyushi.hosei.ac.jp, www.aoyama.ac.jp, www.chuo-u.ac.jp, www.dnc.ac.jp, www.doshisha.ac.jp, www.hiroshima-u.ac.jp, www.hit-u.ac.jp, www.hosei.ac.jp, www.jasso.go.jp, www.kanazawa-u.ac.jp, www.keio.ac.jp, www.kobe-u.ac.jp, www.kwansei.ac.jp, www.kyoto-u.ac.jp, www.kyushu-u.ac.jp, www.meiji.ac.jp, www.mext.go.jp, www.nagoya-u.ac.jp, www.nyusi.kansai-u.ac.jp, www.office.kobe-u.ac.jp, www.okayama-u.ac.jp, www.omu.ac.jp, www.osaka-u.ac.jp, www.rikkyo.ac.jp, www.s.u-tokyo.ac.jp, www.tmu.ac.jp, www.tohoku.ac.jp, www.tus.ac.jp, www.u-tokyo.ac.jp, www.univ.gakushuin.ac.jp |
| 119 | Crawl | 404ページの noindex と回遊リンク（20本以上） | PASS | noindex=あり / 内部リンク 67本 |
| 120 | Crawl | 本文（main）内からの被リンク2本以上（ナビ・フッター依存の解消） | WARN | 2本未満 18/732 |
| 121 | On-Page | title の表示幅 ≤ 66（SERPで切れない） | WARN | 66超 19件（最大 80） |
| 122 | On-Page | description ≤ 120字（読み切れる長さ） | WARN | 120字超 6件（最大 130字） |
| 123 | On-Page | H1 が title の主題語（3文字n-gram）を含む | WARN | 不一致 21件 |
| 124 | On-Page | 1ページ内で H2 が重複しない | PASS | 重複 0件 |
| 125 | On-Page | 学習ガイド本文 3,000字以上 | PASS | 不足 0/246 |
| 126 | On-Page | ガイドに執筆者・公開日・更新日が画面上で読める（E-E-A-T） | PASS | 不足 0/246 |
| 127 | On-Page | ガイドに外部の出典リンクがある | PASS | 出典なし 0/246本 |
| 1271 | On-Page | 公的・学術の一次情報を引くガイドが10本以上 | PASS | 公式参照あり 212/246本 |
| 128 | On-Page | 主要ページの説明文に具体数値（料金・分数・回数） | PASS | 数値なし 0/12 |
| 129 | On-Page | 本文の H2 が5つ以上（構造化された本文） | WARN | 5未満 1件 |
| 130 | On-Page | 400字超の長段落が3つ以下（読みやすさ） | PASS | 超過 0件 |
| 131 | Schema | パンくずの JSON-LD が画面の名称・URLと一致 | FAIL | 不一致 7件 |
| 132 | Schema | JSON-LD の @id 参照が同一ページ内で解決する | PASS | 未解決 0件 |
| 133 | Schema | JSON-LD の @id が重複しない | PASS | 重複 0件 |
| 134 | Schema | FAQPage の質問が画面上にも表示されている | PASS | 非表示 0件 |
| 135 | Schema | FAQ回答が30字以上（AIが引用できる完結した文） | PASS | 30字未満 0件（40字未満は 39件） |
| 136 | Schema | Article の必須6プロパティ | PASS | 458記事中 不足 0件 |
| 137 | Schema | Service に serviceType / provider / areaServed | PASS | 241件中 不足 0件 |
| 138 | Schema | Course の offers に price / priceCurrency | PASS | 19件中 不足 0件 |
| 139 | Schema | 構造化データの料金が料金ページの本文と一致 | FAIL | Offer価格 8種 / 本文にない額 3件 |
| 140 | Schema | 全JSON-LDがパースでき @context を持つ | PASS | @context欠 0件 / パース不能 0件 |
| 141 | AIO | llms.txt の各リンク行に説明文 | PASS | 139行中 説明なし 0件 |
| 142 | AIO | llms-full.txt が全ページのURLを網羅 | PASS | 未収録 0/732 |
| 143 | AIO | facts.json のQ&A 出典URLが実在ページ | PASS | 264問中 不達 0件 |
| 144 | AIO | facts.json の料金が料金ページと一致 | PASS | facts 5件 / 料金ページにない額 0件 |
| 145 | AIO | 全ページの .md があり見出し数が一致（±2） | PASS | 不備 0件 |
| 146 | AIO | .md に title / description / updated のフロントマター | PASS | 不足 0件 |
| 147 | AIO | .md・facts.json・llms-full.txt の Content-Type 明示 | PASS | 未設定 0件 |
| 148 | AIO | Markdown版のカバレッジ（全インデックス対象ページ） | PASS | 732/732ページ |
| 149 | CRO | viewport でピンチズームを禁止していない | PASS | 禁止 0件 |
| 150 | CRO | スマホ追従バーと本文の重なりを回避（bodyの下余白） | PASS | body padding-bottom あり |
| 151 | CRO | 主要CTAのタップ領域44px以上（CSS） | PASS | min-height 44px以上の宣言 60件 |
| 152 | CRO | 入力欄のフォント16px以上（iOSの自動ズーム防止） | PASS | 16px未満の指定 0件（入力欄のあるページ 19） |
| 153 | CRO | ヘッダーの主要ナビが7項目以下 | PASS | 7項目超 0件 |
| 154 | CRO | 主要ページのファーストビュー内にCTA | PASS | 4,000文字以降 0件 |
| 155 | Quality | 隠しテキスト・キーワード詰め込みがない | FAIL | 疑い 1件 |
| 156 | Quality | HTMLコメントに検索/AI向けの指示がない | PASS | 疑い 0件 |
| 157 | Quality | 画像 alt が内容を説明している | PASS | 不備 0件 |
| 158 | Quality | 表に th 見出しがある（読み上げ・構造理解） | PASS | th なし 0件 |
| 159 | Quality | 広告・アフィリエイトリンクに rel=sponsored | PASS | rel なし 0件 |
| 160 | Quality | 主要タグの開閉が揃っている | WARN | 不備 2件 |

