# 黒田塾 深掘りSEO/AIO診断（第11弾・新観点）

- 実行日: 2026-12-23
- 対象: インデックス対象 2906ページ（総HTML 2908）
- 観点: 62（既存82観点とは重複しない新観点。PASS 61 / WARN 1 / FAIL 0）

## カテゴリ別

| カテゴリ | PASS | WARN | FAIL |
| --- | --- | --- | --- |
| Delivery | 10 | 1 | 0 |
| Crawl | 10 | 0 | 0 |
| On-Page | 11 | 0 | 0 |
| Schema | 10 | 0 | 0 |
| AIO | 8 | 0 | 0 |
| CRO | 6 | 0 | 0 |
| Quality | 6 | 0 | 0 |

## P0 — FAIL（検索・AI検索への流入に直結）（0件）


## P1 — WARN（改善余地）（1件）

- **#110 [Delivery] モバイルでの初期表示の総重量 ≤ 220KB（srcsetの最小版で見積り）** — 超過 6件（最大 230KB / /online-juku/sokei/、中央値 146KB）（例: /faq/ (216KB)／/juku/ (216KB)／/online-juku/sokei/ (230KB)）

## 全項目

| # | 分類 | 観点 | 判定 | 詳細 |
| --- | --- | --- | --- | --- |
| 101 | Delivery | サードパーティ（GTM）への preconnect / dns-prefetch | PASS | 全ページで事前接続あり |
| 102 | Delivery | LCP画像の preload（トップのヒーロー画像） | PASS | preload あり |
| 103 | Delivery | 大きい画像の srcset（モバイルへの過大配信を避ける） | PASS | srcset なし 0件 |
| 104 | Delivery | 1ページの参照CSS合計 ≤ 70KB | PASS | 超過 0件（中央値 64KB） |
| 1051 | Delivery | 未使用スタイルシートを読み込まない（安全に外せるもの） | PASS | 未使用CSSのあるページ 0/2908（） |
| 105 | Delivery | インラインCSS ≤ 6KB/ページ | PASS | 超過 0件 |
| 106 | Delivery | インラインJS（JSON-LD以外）≤ 1KB/ページ | PASS | 超過 0件 |
| 107 | Delivery | 参照アセット全てに Cache-Control 規則 | PASS | 規則なし 0件 |
| 108 | Delivery | ハッシュ付きCSS/JSは immutable キャッシュ | PASS | immutable でない 0件 |
| 109 | Delivery | レンダリングを止める外部JSがない（defer/async） | PASS | ブロッキング 0件 |
| 110 | Delivery | モバイルでの初期表示の総重量 ≤ 220KB（srcsetの最小版で見積り） | WARN | 超過 6件（最大 230KB / /online-juku/sokei/、中央値 146KB） |
| 111 | Crawl | トップから3クリック以内に全ページ | PASS | 4クリック以上 0件 / 到達不能 0件 （最大深度 3） |
| 112 | Crawl | ページ内アンカー（#id）の到達性 | PASS | 行き先なし 0件 |
| 113 | Crawl | canonical = og:url（厳密一致） | PASS | 不一致 0件 |
| 114 | Crawl | canonical が sitemap.xml の loc と一致 | PASS | 不一致 0件 |
| 115 | Crawl | 更新日の三重一致（last-modified・sitemap・dateModified） | PASS | 不一致 0件 |
| 116 | Crawl | sitemap の lastmod が ISO 形式・未来日なし | PASS | 不備 0件 |
| 117 | Crawl | target=_blank の外部リンクに rel=noopener | PASS | noopener なし 0件 |
| 118 | Crawl | 公的・学術ドメイン（go.jp/ac.jp）への一次情報参照 | PASS | 170ドメイン: ac.tsukuba.ac.jp, adm.sophia.ac.jp, admission.ritsumei.ac.jp, admissions.isct.ac.jp, admissions.tohoku.ac.jp, gakubunyushi.doshisha.ac.jp, juken.hit-u.ac.jp, kaisoku.kawai-juku.ac.jp, kyoto-u.ac.jp, muroran-it.ac.jp, nyushi.fukuoka-u.ac.jp, nyushi.hirosaki-u.ac.jp, nyushi.hosei.ac.jp, osaka-kyoiku.ac.jp, www.aichi-edu.ac.jp, www.aichi-pu.ac.jp, www.akita-u.ac.jp, www.aomori-u.ac.jp, www.aoyama.ac.jp, www.asia-u.ac.jp, www.atomi.ac.jp, www.chiba-u.ac.jp, www.chukyo-u.ac.jp, www.chuo-u.ac.jp, www.cus.ynu.ac.jp, www.daito.ac.jp, www.dnc.ac.jp, www.dokkyo.ac.jp, www.doshisha.ac.jp, www.ehime-u.ac.jp, www.fukuoka-edu.ac.jp, www.fukuoka-u.ac.jp, www.fukushima-u.ac.jp, www.gakushuin.ac.jp, www.gifu-u.ac.jp, www.gunma-u.ac.jp, www.hirosaki-u.ac.jp, www.hiroshima-u.ac.jp, www.hit-u.ac.jp, www.hokkyodai.ac.jp, www.hokudai.ac.jp, www.hosei.ac.jp, www.hyogo-u.ac.jp, www.ibaraki.ac.jp, www.icu.ac.jp, www.isct.ac.jp, www.iwate-u.ac.jp, www.jasso.go.jp, www.jichi.ac.jp, www.jikei.ac.jp, www.jissen.ac.jp, www.juntendo.ac.jp, www.jwu.ac.jp, www.kagawa-u.ac.jp, www.kagoshima-u.ac.jp, www.kaiyodai.ac.jp, www.kanazawa-u.ac.jp, www.kansai-u.ac.jp, www.kawai-juku.ac.jp, www.keio.ac.jp, www.kindai.ac.jp, www.kit.ac.jp, www.kitakyu-u.ac.jp, www.kitami-it.ac.jp, www.kitasato-u.ac.jp, www.kobe-cufs.ac.jp, www.kobe-u.ac.jp, www.kochi-tech.ac.jp, www.kochi-u.ac.jp, www.kokugakuin.ac.jp, www.kokushikan.ac.jp, www.komazawa-u.ac.jp, www.konan-u.ac.jp, www.kpu-m.ac.jp, www.kpu.ac.jp, www.kumamoto-u.ac.jp, www.kwansei.ac.jp, www.kyokyo-u.ac.jp, www.kyoritsu-wu.ac.jp, www.kyoto-su.ac.jp, www.kyoto-u.ac.jp, www.kyushu-u.ac.jp, www.kyutech.ac.jp, www.md.tsukuba.ac.jp, www.meiji.ac.jp, www.meijigakuin.ac.jp, www.meijo-u.ac.jp, www.mext.go.jp, www.mie-u.ac.jp, www.miyakyo-u.ac.jp, www.miyazaki-u.ac.jp, www.mod.go.jp, www.musashi.ac.jp, www.nagano.ac.jp, www.nagaokaut.ac.jp, www.nagasaki-u.ac.jp, www.nagoya-cu.ac.jp, www.nagoya-u.ac.jp, www.nanzan-u.ac.jp, www.nara-wu.ac.jp, www.nihon-u.ac.jp, www.niigata-u.ac.jp, www.nitech.ac.jp, www.nms.ac.jp, www.nyusi.icho.osaka-u.ac.jp, www.nyusi.kansai-u.ac.jp, www.obihiro.ac.jp, www.ocha.ac.jp, www.office.kobe-u.ac.jp, www.oita-u.ac.jp, www.okayama-u.ac.jp, www.omu.ac.jp, www.osaka-u.ac.jp, www.otaru-uc.ac.jp, www.otsuma.ac.jp, www.rikkyo.ac.jp, www.ritsumei.ac.jp, www.ryukoku.ac.jp, www.s.u-tokyo.ac.jp, www.saga-u.ac.jp, www.saitama-u.ac.jp, www.seijo.ac.jp, www.seikei.ac.jp, www.seinan-gu.ac.jp, www.senshu-u.ac.jp, www.shiga-u.ac.jp, www.shimane-u.ac.jp, www.shimonoseki-cu.ac.jp, www.shinshu-u.ac.jp, www.shizuoka.ac.jp, www.showa-u.ac.jp, www.sundai.ac.jp, www.swu.ac.jp, www.tcue.ac.jp, www.teikyo-u.ac.jp, www.tmu.ac.jp, www.tohoku-gakuin.ac.jp, www.tohoku.ac.jp, www.tokushima-u.ac.jp, www.tokyo-med.ac.jp, www.tottori-u.ac.jp, www.toyo.ac.jp, www.tsuda.ac.jp, www.tsukuba.ac.jp, www.tsuru.ac.jp, www.tuat.ac.jp, www.tufs.ac.jp, www.tus.ac.jp, www.tut.ac.jp, www.twcu.ac.jp, www.u-aizu.ac.jp, www.u-fukui.ac.jp, www.u-gakugei.ac.jp, www.u-hyogo.ac.jp, www.u-ryukyu.ac.jp, www.u-shizuoka-ken.ac.jp, www.u-tokai.ac.jp, www.u-tokyo.ac.jp, www.u-toyama.ac.jp, www.uec.ac.jp, www.univ.gakushuin.ac.jp, www.uoeh-u.ac.jp, www.utsunomiya-u.ac.jp, www.wakayama-u.ac.jp, www.yamagata-u.ac.jp, www.yamaguchi-u.ac.jp, www.yamanashi.ac.jp, www.ynu.ac.jp, www.yokohama-cu.ac.jp, www2.kwansei.ac.jp |
| 119 | Crawl | 404ページの noindex と回遊リンク（20本以上） | PASS | noindex=あり / 内部リンク 67本 |
| 120 | Crawl | 本文（main）内からの被リンク2本以上（ナビ・フッター依存の解消） | PASS | 2本未満 0/2906 |
| 121 | On-Page | title の表示幅 ≤ 66（SERPで切れない） | PASS | 66超 0件（最大 0） |
| 122 | On-Page | description ≤ 120字（読み切れる長さ） | PASS | 120字超 0件（最大 0字） |
| 123 | On-Page | H1 が title の主題語（3文字n-gram）を含む | PASS | 不一致 0件 |
| 124 | On-Page | 1ページ内で H2 が重複しない | PASS | 重複 0件 |
| 125 | On-Page | 学習ガイド本文 3,000字以上 | PASS | 不足 0/538 |
| 126 | On-Page | ガイドに執筆者・公開日・更新日が画面上で読める（E-E-A-T） | PASS | 不足 0/538 |
| 127 | On-Page | ガイドに外部の出典リンクがある | PASS | 出典なし 0/538本 |
| 1271 | On-Page | 公的・学術の一次情報を引くガイドが10本以上 | PASS | 公式参照あり 244/538本 |
| 128 | On-Page | 主要ページの説明文に具体数値（料金・分数・回数） | PASS | 数値なし 0/12 |
| 129 | On-Page | 本文の H2 が5つ以上（構造化された本文） | PASS | 5未満 0件 |
| 130 | On-Page | 400字超の長段落が3つ以下（読みやすさ） | PASS | 超過 0件 |
| 131 | Schema | パンくずの JSON-LD が画面の名称・URLと一致 | PASS | 不一致 0件 |
| 132 | Schema | JSON-LD の @id 参照が同一ページ内で解決する | PASS | 未解決 0件 |
| 133 | Schema | JSON-LD の @id が重複しない | PASS | 重複 0件 |
| 134 | Schema | FAQPage の質問が画面上にも表示されている | PASS | 非表示 0件 |
| 135 | Schema | FAQ回答が30字以上（AIが引用できる完結した文） | PASS | 30字未満 0件（40字未満は 68件） |
| 136 | Schema | Article の必須6プロパティ | PASS | 2874記事中 不足 0件 |
| 137 | Schema | Service に serviceType / provider / areaServed | PASS | 287件中 不足 0件 |
| 138 | Schema | Course の offers に price / priceCurrency | PASS | 1616件中 不足 0件 |
| 139 | Schema | 構造化データの料金が料金ページの本文と一致 | PASS | Offer価格 8種 / 本文にない額 0件 |
| 140 | Schema | 全JSON-LDがパースでき @context を持つ | PASS | @context欠 0件 / パース不能 0件 |
| 141 | AIO | llms.txt の各リンク行に説明文 | PASS | 210行中 説明なし 0件 |
| 142 | AIO | llms-full.txt が全ページのURLを網羅 | PASS | 未収録 0/2906 |
| 143 | AIO | facts.json のQ&A 出典URLが実在ページ | PASS | 1389問中 不達 0件 |
| 144 | AIO | facts.json の料金が料金ページと一致 | PASS | facts 5件 / 料金ページにない額 0件 |
| 145 | AIO | 全ページの .md があり見出し数が一致（±2） | PASS | 不備 0件 |
| 146 | AIO | .md に title / description / updated のフロントマター | PASS | 不足 0件 |
| 147 | AIO | .md・facts.json・llms-full.txt の Content-Type 明示 | PASS | 未設定 0件 |
| 148 | AIO | Markdown版のカバレッジ（全インデックス対象ページ） | PASS | 2906/2906ページ |
| 149 | CRO | viewport でピンチズームを禁止していない | PASS | 禁止 0件 |
| 150 | CRO | スマホ追従バーと本文の重なりを回避（bodyの下余白） | PASS | body padding-bottom あり |
| 151 | CRO | 主要CTAのタップ領域44px以上（CSS） | PASS | min-height 44px以上の宣言 82件 |
| 152 | CRO | 入力欄のフォント16px以上（iOSの自動ズーム防止） | PASS | 16px未満の指定 0件（入力欄のあるページ 25） |
| 153 | CRO | ヘッダーの主要ナビが7項目以下 | PASS | 7項目超 0件 |
| 154 | CRO | 主要ページのファーストビュー内にCTA | PASS | 4,000文字以降 0件 |
| 155 | Quality | 隠しテキスト・キーワード詰め込みがない | PASS | 疑い 0件 |
| 156 | Quality | HTMLコメントに検索/AI向けの指示がない | PASS | 疑い 0件 |
| 157 | Quality | 画像 alt が内容を説明している | PASS | 不備 0件 |
| 158 | Quality | 表に th 見出しがある（読み上げ・構造理解） | PASS | th なし 0件 |
| 159 | Quality | 広告・アフィリエイトリンクに rel=sponsored | PASS | rel なし 0件 |
| 160 | Quality | 主要タグの開閉が揃っている | PASS | 不備 0件 |

