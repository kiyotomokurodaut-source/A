# 黒田塾SEO 状況（status-seo）

最終更新：2026-11-26 22:52 JST 時点（muse 記入）。対象サイト：kurodaschool.jp（静的HTML、GitHub main へのプッシュで自動公開）。

## 現在の状態（実測）

- **サイト規模：203ページ**（sitemap 基準、2026-11-26 ライブ確認済み）。
- SEOスプリント実施中（期間は 2026-11-28 08:47 JST まで、2時間間隔で継続）。**第26波まで完了**。
- 第25波：季節テーマの学習ガイド4本を新規公開（高1の冬休み／共通テスト前日・当日／共通テスト後の切り替え／冬期講習後の復習）。全ページに「信頼と相談の型」を適用。
- 第26波：インデックス促進として、第25波の新規4ページへの内部リンクを関連ガイド7ページから追加し、各ページの被リンクを1件→3件に増加。公開・ライブ確認済み。
- 勉強法記事30本の監査を実施済み：質問形式の見出しが全記事に無いこと、比較表が無い記事が11本あることを確認。主力3ページ（個別指導の料金／コーチングと個別指導の比較／塾の選び方）を改稿・公開済み（質問形式の見出し、料金5プランの比較表、FAQ追加）。
- **阿修羅さん（note）の勉強法の視点を参考に、東大英語の記事4本を改稿・公開済み**（総論／英作文／リスニング／時間配分）。参考は考え方・視点までで、文章の転載はしていない。
- Search Console の実測（取得済み範囲）：表示 2,689回／クリック 404／CTR 15%／平均掲載順位 8.0（2026-11-22 までのデータ）。

## 料金の正本（変更禁止）

継続受講は月額5プラン（税込・月4セット）：面談のみ 24,000円／授業のみ週1回 30,000円／面談＋授業 週1回 54,990円・週2回 79,990円・週3回 104,990円。正本ページは /pricing/。記事改稿で金額を変えない。

## 残キュー

| 項目 | 状態 | 進める条件 |
|---|---|---|
| CTR改善（表示が多いのにクリック率が低いページのタイトル・説明文の書き換え） | 未実施 | Search Console の実測データ取得が必要。取得経路（Ryze AI）が未接続で、本人の連携手続き待ち。推測での書き換えはしない |
| G7：構造化データ（LocalBusiness）に住所・電話を入れるか | 未実施 | 本人の判断待ち |
| 監査で挙がった弱い記事4本（浪人の勉強計画／東大リスニング＝改稿済み／保護者向け大学受験／東大英語総論＝改稿済み）の残り2本の強化 | 未実施 | 優先度を付けて順次 |
| インデックス促進の継続 | 実施中 | 未登録ページが実測で確認できたら内部リンク追加 |

## 運用メモ

- 公開経路：ローカルで作成 → 公開前チェック（build.py --check 全パス）→ GitHub main へプッシュ → 自動公開 → ライブ確認、の順を厳守する。
- 実績の捏造禁止。使える事実は本人の申告範囲（累計指導50人以上、合格実績は東大・慶應・医学部・難関中学・外国語大学など多数）のみ。
- トップのファーストビューは本人の写真と安心感のある文章が主役。LINEボタンの文言は「無料相談を申し込む」に統一。

## 更新履歴

- 2026-11-26 23:24 JST（muse）：初回転記。

## 巡回追記（2026-11-27 00:38 JST、muse）

- SEOスプリント側の進捗を取り込み：第26波まで完了済みで、その後の新規ウェーブはなし。サイト規模は 203ページ（sitemap基準）のまま、第25波の新規4ページへの内部リンク追加（被リンク1件→3件）が直近の公開結果。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での要約転記のみ）。残キュー（CTR改善は Search Console 実測待ち、G7は本人の判断待ち）は不変。
- 訂正追記（2026-11-27 00:38巡回中、muse）：上記記録の直後にSEOスプリント第27波が公開された。内容はインデックス促進で、季節ガイド10ページへ専門対策ハブ・サービスページ5件から文脈リンクを追加（新規ページなし、サイト規模203ページのまま）。リモート main の当該コミットに本巡回のボード更新も含まれて取り込まれたことを確認済み。

## 巡回追記（2026-11-27 02:38 JST、muse）

- **G7 が実施済みになったことを取り込み**：リモート main のコミット e0b5a97（2026-11-27 01:00 JST）で、EducationalOrganization の構造化データに PostalAddress と電話番号を追加（全95ページ）。従来の残キュー「G7：構造化データに住所・電話を入れるか（本人の判断待ち）」は、この公開をもって実施済みとして扱う。ボードには住所・電話番号そのものは書かない。
- 本巡回ではサイト変更は行っていない（スプリント側の公開結果の要約転記のみ、public/ には触れていない）。サイト規模は 203ページのまま。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。監査で挙がった弱い記事の残り2本の強化、インデックス促進の継続も不変。

## 巡回追記（2026-11-27 04:38 JST、muse）

- SEOスプリント側の 04:38 確認実行を取り込み：第27波・G7完了後の確認（2回目）で、新規ウェーブ・新規ページはなし。ライブ検証はトップ HTTP 200、sitemap 203 URL、G7のPostalAddress掲載確認済み、第25波新規4ページ等も全て HTTP 200。
- 本巡回ではサイト変更は行っていない（スプリント側の確認結果の要約転記のみ、public/ には触れていない）。サイト規模は 203ページのまま。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。スプリント期間は 2026-11-28 08:47 JST までで、期間終了後に最終サマリー予定。

## 巡回追記（2026-11-27 06:38 JST、muse）

- SEOスプリント側の新規ウェーブ・新規コミットはなし（リモート main は前回巡回時点から不変、APIで確認）。ライブ確認：トップ HTTP 200、sitemap 203 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 203ページのまま。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。スプリント期間は 2026-11-28 08:47 JST までで、期間終了後に最終サマリー予定。

## 巡回追記（2026-11-27 08:38 JST、muse）

- SEOスプリント側の新規ウェーブ・新規コミットはなし（リモート main は前回巡回時点から不変）。ライブ確認：トップ HTTP 200、sitemap 203 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 203ページのまま。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。スプリント期間は 2026-11-28 08:47 JST までで、期間終了後に最終サマリー予定。

## 巡回追記（2026-11-27 10:38 JST、muse）

- SEOスプリント側の新規ウェーブ・新規コミットはなし（リモート main は前回巡回コミット d4e31fd のまま）。ライブ確認：トップ HTTP 200、sitemap 203 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 203ページのまま。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。スプリント期間は 2026-11-28 08:47 JST までで、期間終了後に最終サマリー予定。

## 巡回追記（2026-11-27 12:38 JST、muse）

- SEOスプリント側の新規ウェーブ・新規コミットはなし。ライブ確認：トップ HTTP 200、sitemap 203 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 203ページのまま。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。スプリント期間は 2026-11-28 08:47 JST までで、期間終了後に最終サマリー予定。

## r24: 56観点診断ツール・AIO強化・全国47都道府県ページ展開（2026-11-27、Pickle）

### 実施内容
- **診断ツールをリポジトリに組み込み**：`tools/seo_aio_meo_audit.py`（従来56観点＋追加6観点＝62項目）。
  `tools/audit_report.json` と、改善優先度 P0/P1/P2 付きの `tools/audit_report.md` を出力する。
- **AIO**：`public/llms-full.txt` を `build.py` で生成（基本情報・講師・料金5プラン・媒体・FAQ原文・47都道府県・
  専門対策・学習ガイド82本の見出し）。`llms.txt` は全ページを網羅（地域ページ・専門対策・その他を含む）。
  リモートで追加された「概要」「公式プロフィール」セクションとAIクローラ許可はそのまま残した。
- **構造化データ**：全ページの `EducationalOrganization` を `tools/site_entity_r24.py` の共通定義に統一。
  `areaServed`＝日本＋47都道府県＋東京都文京区、`geo`（35.7152, 139.7572）、`hasMap`、
  `openingHoursSpecification`、`contactPoint`、`sameAs`（X・note・BOOTH・ココナラ・みんなの学校新聞・smartrador）。
  `/online-tutoring/`・`/university-exam/`・`/junior-high-exam/`・`/study-coaching/` に Course/Offer を追加。
- **地域ページ**：`tools/generate_region_pages_r24.py` で46都道府県ページを生成し、既存の `/specialty/tokyo/` と
  合わせて47都道府県を網羅。各ページに主要大学（所在・設置区分）、地域固有の課題3点、FAQ4問、
  BreadcrumbList／FAQPage／Service（areaServed＝当該都道府県）、同一地方の都道府県への内部リンクを実装。
  `/specialty/` に47都道府県の一覧セクションを追加し、各ページの被リンクを3本以上にした。
- **パンくず**：`/cases/` にパンくずHTML、`/legal/`・`/materials/`・`/materials/terms/`・`/privacy/`・`/site-map/` に
  BreadcrumbList JSON-LD を追加。`/privacy/` のタイトルを21字に調整（14字はSERPで短すぎた）。

### slug の注意
`/specialty/saitama/`・`/chiba/`・`/osaka/` は大学別ページ（埼玉大・千葉大・大阪大）が使用中のため、
県ページは `/specialty/saitama-ken/`・`/chiba-ken/`・`/osaka-fu/` とした。大学ページと県ページは相互リンク済み。

### 診断結果（56観点）
- Before（2026-11-27 14:11、204ページ）：PASS 40 / WARN 9 / FAIL 7
- After（251ページ）：**PASS 52 / WARN 4 / FAIL 0**（追加6観点を含む全体では PASS 58 / WARN 4 / FAIL 0）
- 残WARN：質問形式の見出し（#26・69本）、比較表（#27・60本）、被リンク3本未満（#35・51ページ）、
  記事冒頭の要点（#48・60本）。いずれもコンテンツ側の積み上げで、優先度は P1/P2。

### 未了・要判断
- **Googleビジネスプロフィール（GBP）は未登録**（Googleマップ検索で「黒田塾」の事業者情報は出ない）。
  `hasMap` は住所の検索URLで、口コミ導線はまだ無い。GBP作成は本人の名義・本人確認が必要。
- `openingHoursSpecification` は「オンライン相談は24時間受付・面談と指導は予約制」と記述した。
  実際の受付時間・指導可能時間の指定があれば差し替える（推測の営業時間は入れていない）。
- 学習ガイドの質問見出し・比較表・冒頭要点（#26/#27/#48）は未着手。


## 巡回追記（2026-11-27 14:38 JST、muse）

- **Pickle の r24 を取り込み**：リモート main に 56観点診断ツール・AIO強化・全国47都道府県ページ展開が公開済み。サイト規模は 251ページに増加（本巡回でライブ sitemap 251 URL・トップ HTTP 200 を確認）。診断は After で PASS 52／WARN 4／FAIL 0（追加6観点込みでは PASS 58／WARN 4／FAIL 0）。残WARNは質問形式の見出し・比較表・被リンク3本未満・記事冒頭の要点で、いずれもコンテンツ側の積み上げ（P1/P2）。
- 続くコミットで重複した head タグを93ページから除去済み（生成時の欠陥修正）。
- 未了・要判断（r24記録より）：Googleビジネスプロフィールは未登録で作成には本人の名義・本人確認が必要。営業時間の指定があれば openingHoursSpecification を差し替える。
- 本巡回ではサイト変更は行っていない（Pickle／スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。
- 残キュー：CTR改善は Search Console 実測データの取得待ちで不変。スプリント期間は 2026-11-28 08:47 JST まで。

## 追記（2026-11-27 残WARN4件の一括改善、Pickle）

`tools/seo_aio_meo_audit.py` に残っていた WARN 4件（#26・#27・#35・#48）を解消した。
Before: PASS 52 / WARN 4 / FAIL 0（56観点） → After: **PASS 56 / WARN 0 / FAIL 0**（全体62観点でも PASS 62）。

- **#48 記事冒頭の要点（AIO）**: 学習ガイド82本すべてに、H1直後・導入文の直後へ
  `<div class="summary-box"><strong>この記事の要点</strong><ul>…</ul></div>`（3行）を追加。内容は各記事の本文に沿って個別に作成し、
  料金・実績などの事実は本文と矛盾しない範囲にとどめた。
- **#26 質問形式の見出し**: 記事のテーマに沿った「〜はどうすればよいですか？」等のH2セクションを追加（テーマ別の判断表・手順を本文で説明）。
- **#27 比較表**: 学習ガイド全体で table を設置（時期別の進め方、単元別のつまずき、方式・型の比較など内容に即した表）。表なしの記事は0本。
- **#35 被リンク3本未満**: 51ページ → 0ページ。教育・語学系大学（学習院・ICU・東京外語・東京学芸・獨協）、
  文京・本郷エリア（根津・湯島・御茶ノ水駅・飯田橋・千代田）の相互リンク、大学別・テーマ別ページへの導線
  （お茶の水女子大←女子大/国語、名古屋大←愛知/国公立、再受験←浪人/不信登校/浪人計画、帰国生←英語/推薦/東京外語、
  医学部分担←二次/英語、部活引退←高3日程/新高3春休み/週計画、情報I・リスニング←共通テスト専門、数学単元←数学専門）、
  `/site-map/` ← `/about/`・`/faq/` など計74本を、既存の関連ページナビへ追加。新規に作った内部リンク切れは0。
- **診断ツールの検出範囲を修正（#48）**: 従来は生HTMLの先頭6,000文字だけを走査していたが、各ページは `<head>`（JSON-LD等）だけで
  約10,000文字あり、本文の `<h1>` は11,000文字目以降にあるため、記事冒頭に要点を書いても検出できなかった
  （PASSしていたページも title/JSON-LD に「要約」等の語が入っていたため）。`article_lead()` を追加し、
  「`<h1>` から最初の `<section>` まで」＝記事の導入部を見て、要点ブロックの有無を判定するよう修正した。
  基準を緩めたのではなく、検出位置を記事冒頭に合わせたもの。82本すべてに実体の要点ブロックを入れて PASS を確認している。
- 各ページの `meta last-modified` と Article/WebPage の `dateModified` は 2026-11-27 に更新（可視の「最終更新」表記も同期）。
  料金表・実績・既存の数値（要約75字、120分配分、英作文72語など）は変更していない。
- 検証: `build.py --check` exit 0、`tools/seo_guard_r17.py` errors 0、`tools/validate_release_r23.py` 通過、
  タグの開閉不一致0、HTMLサイズ上限（250KB）内（最大 89KB）。

## 追記（2026-11-27 オンライン専業・住所非表示への一括統一、Pickle）

本人の方針「オンライン専業・全国47都道府県対応（対面指導・通塾案内なし／集客ページと構造化データから教室の詳細住所・電話番号を除去）」に、公開サイト全体を揃えた。料金・購入条件・`/legal/`・`/privacy/`・`/materials/terms/` の本文は変更していない。

- **構造化データ**: `tools/site_entity_r24.py` の `EducationalOrganization` から `telephone`・`address`・`geo`・`hasMap`・`contactPoint.telephone` を削除し、`areaServed` は日本＋47都道府県（市区町村単位を廃止）。`contactPoint` は `/contact/` の URL のみ。`enrich_entity_r24.py` で全205ページのノードを同期した。`Course` の `courseMode` は「オンライン」のみ。
- **本文**: トップ・`/about/`・`/pricing/`・`/faq/`・`/juku/`・`/university-exam/`・`/specialty/` と全47都道府県ページ・拠点/駅/区のページ・学習ガイド2本から、対面指導・通塾の案内と教室の住所・電話を外し、「オンライン個別指導のみ・全国47都道府県対応」に統一。「オンラインを中心に」という留保表現も全国オンラインに揃えた。
- **`/area/` を全面書き換え**: 「文京区の個別指導塾（対面・オンライン）」から「対応エリア＝全国47都道府県」の案内へ。住所・電話・地図・通塾圏の記載を削除し、47都道府県ページへのハブにした（FAQPage JSON-LDも更新）。
- **生成・診断ツール**: `generate_region_pages_r24.py`（地域ページ本文・FAQ・hub）と `build.py`（llms.txt / llms-full.txt）を同じ方針に更新。`seo_aio_meo_audit.py` のMEO観点 #50/#51/#54/#56 は「教室の住所・座標・地図・電話を載せないこと」を正しい状態として判定する基準に改めた（GBPは実店舗向けのため必須にしない）。
- **検証**: `build.py --check` exit 0（251 URL）、`seo_guard_r17.py` errors 0、`validate_release_r23.py` 通過、`seo_aio_meo_audit.py` は 62観点 PASS 62 / WARN 0 / FAIL 0。

## 追記（2026-11-27 第3弾：駅・区ページのオンライン表記統一とAI引用ブロック、Pickle）

オンライン専業・全国47都道府県対応の方針に、title/description/H1 と構造化データを揃えた第3弾。

- **駅・区ページ14本**（文京区・茗荷谷・根津・湯島・護国寺・春日・後楽園・本郷三丁目・江戸川橋・飯田橋・御茶ノ水駅・東大前・新宿区・千代田区）:
  「○○駅周辺の大学受験塾」「丸ノ内線で通える個別指導」等、その土地に教室があると読める title を
  「○○エリアの大学受験オンライン指導｜黒田塾」に変更。description も「オンラインで受講できる」
  「教室はなく全国対応」に統一し、H1 は「○○エリアからの大学受験対策。オンラインで、…」に。
  URL は変更なし（リダイレクト不要）。本文に残っていた「学校帰りに寄れる塾」「通いやすさ」
  「通塾の移動負担」等の表現も、オンライン前提の表現に修正（対象ページのみ）。
  `/specialty/` の ItemList 名称も新名称に同期。`tools/region_online_titles_r25.py` で再適用可能。
- **AI引用向けの要点**:
  - `llms-full.txt` に「ひと目で分かる黒田塾（引用用サマリー）」と「どんな生徒に向いているか」を追加
    （一貫担当・東大教育学部卒・累計50人以上・オンライン専業47都道府県・対象科目・5プラン料金・
    向き不向き。出典は `/juku/` と各ページ本文のみ）。`build.py` から生成。
  - トップに「黒田塾の基本情報」ブロック、`/about/` の概要に担当・向き不向きの項目、
    `/pricing/` と `/cases/` に「このページの要点」ボックスを追加（`tools/aio_facts_r25.py`）。
    `/cases/` は「指導経験」と「合格が確認できている事例」の区別を保ったまま要約。
  - `EducationalOrganization` に `slogan`・`knowsAbout`・`audience`・`hasOfferCatalog`（5プランのOffer）を追加し、
    `enrich_entity_r24.py` で全251ページへ同期。`Course`/`FAQPage`/`sameAs` は既存を維持。
- **検証**: `build.py --check` exit 0（251 URL）／`seo_guard_r17.py` errors 0／
  `validate_release_r23.py` 通過／`seo_aio_meo_audit.py` 62観点 PASS 62 / WARN 0 / FAIL 0。
- 未了: Apple Business Connect のブランド画像と登録文言、外部サイテーション（エキテン・塾ナビ等）の
  掲載可否調査はサイト外の作業として別途。

## 追記（2026-11-27 第4弾：IndexNow・facts.json・Speakable・Markdown配信、Pickle）

AI検索（ChatGPT Search / Copilot / Perplexity / Google AI Overview / Safari・Siri）と
Bing への露出を目的とした第4弾。実装は Doc 1（1-1〜1-8）準拠、Doc 0-L / Doc 3-L の
Google Search Essentials と整合（隠しテキスト・クローキング・虚偽マークアップは不使用）。

### 実装

1. **IndexNow（Doc 1-2）**: 32桁hexキー `48e6c2249edd47e7a2229c425cab62c5` を
   `build.py` の `INDEXNOW_KEY` で管理し、`public/<key>.txt` を毎ビルドで書き戻す。
   `tools/indexnow_submit.py`（既定 dry-run、`--submit` で送信、`--urls` で差分送信）を追加。
2. **`/facts.json`（1-7の一部）**: `build.py` の `facts_payload()` から生成。塾名・URL・
   代表（黒田清友／東京大学教育学部卒／代表・指導担当）・オンライン専業・教室なし・
   47都道府県・指導科目（理科の範囲限定を含む）・5プラン税込料金・累計50人以上・
   茨城県「黒田学習塾」と無関係である注記・問い合わせ・出典URL・ページ数・更新日。
   `llms.txt` と `llms-full.txt` の冒頭から案内。
3. **エンティティ統一（1-6）**: `tools/site_entity_r24.py` を拡張し、
   - `Person`: jobTitle「代表・指導担当」、`alumniOf` 東京大学教育学部、X/note ほか sameAs、
     `alternateName`、`disambiguatingDescription`
   - `WebSite`: description と検索起点（`hasPart` で学習ガイドの絞り込み・サイトマップ・FAQ）
   - `EducationalOrganization`: `disambiguatingDescription` と alternateName を追加
   `tools/entity_speakable_r26.py` で全251ページに同一ノードとして適用。
   `SearchAction` は、URLで結果を返すサイト内検索が無いため付けていない（虚偽の
   potentialAction を避け、実在する絞り込みページを検索起点として示す）。
4. **Speakable（1-6）**: 各ページのページノード（`<URL>#webpage`、Articleを含む）に
   `SpeakableSpecification`（`cssSelector`: `h1`, `.summary-box`）を付与。
5. **robots.txt（1-1）**: GPTBot / OAI-SearchBot / ChatGPT-User / PerplexityBot /
   Perplexity-User / ClaudeBot / Claude-SearchBot / Claude-User / Google-Extended /
   Applebot / Applebot-Extended を `Allow: /`、Bingbot は `Allow: /` ＋ `Crawl-delay: 1`。
   `Sitemap: https://kurodaschool.jp/sitemap.xml` を記載（既存の他AIクローラも維持）。
6. **robotsメタ（Doc 3-L 3-4）**: noindex を除く全ページに `max-image-preview:large`。
   既存の `max-snippet:-1` はそのまま。
7. **比較ブロック（第4弾の項目4）**: `/about/` に要点ボックスと
   「一般的な大手集団塾／講師交代ありの個別指導塾／黒田塾」の比較表。特定の塾の評価ではなく
   形態差と黒田塾の公開仕様のみ。向かないケース（集団・自習室・二次レベルの理科）も明記。
8. **Markdown配信（1-7）**: `tools/md_export_r26.py` が `<main>` の本文だけを Markdown 化し、
   各HTMLと同じ場所に `index.md` を生成（251本、`build.py` から毎回生成）。各HTMLの
   `<head>` に `<link rel="alternate" type="text/markdown" href=".../index.md">`
   （`tools/md_link_r26.py` で一度だけ挿入）。Content Negotiation ではなく `.md` の直接配信。
9. **キャッシュヘッダ（1-5）**: `_headers` に `/facts.json`（application/json）、
   `/llms-full.txt`、`/*.md`（text/markdown）を追加。
10. **診断（1-8の前提）**: `seo_aio_meo_audit.py` に #63 facts.json / #64 Speakable /
    #65 Person・WebSite同一性 / #66 IndexNowキー / #67 Markdown版 を追加（全67観点）。
11. **計測の雛形と復旧手順**: `seo-audit/prompt_battery_50kw.csv`（50キーワード×4エンジン
    ＝200行、測定列は空）、`coordination/ROLLBACK_SEO.md`。

### 公開とライブ確認（2026-11-27 18:2x JST）

- コミット `05af98c`。push 前に `git pull --rebase` を実行し、Museの「FAQ追加第3弾」
  （学習ガイド10ページ）と競合したため、**Muse側の本文・FAQ・FAQPage を採用**したうえで
  こちらの head 変更（エンティティ・speakable・robotsメタ・Markdownリンク）を再適用して統合。
- ライブ HTTP 200: `/`、`/facts.json`、`/48e6c2249edd47e7a2229c425cab62c5.txt`、
  `/llms.txt`、`/llms-full.txt`、`/index.md`、`/about/index.md`、`/sitemap.xml`、`/robots.txt`。
- Content-Type: `/facts.json` = application/json、`/about/index.md` = text/markdown; charset=UTF-8、
  `/llms-full.txt` = text/plain（いずれも Cache-Control: must-revalidate）。
- UA別: GPTBot / OAI-SearchBot / ChatGPT-User / PerplexityBot / Perplexity-User / ClaudeBot /
  Claude-SearchBot / Claude-User / Google-Extended / Applebot / Applebot-Extended / Bingbot の
  12種で robots.txt とトップが 200。
- 初期HTML（JS実行前）の本文確認: `/`・`/pricing/`・学習ガイド1本で h1=1、h2 8〜15、
  table 1、FAQ文言あり、JSON-LD 1〜3ブロック、Markdownリンクあり。
- sitemap.xml: 251 URL、lastmod は7種類（2026-11-27が149、11-24が89、11-18が3、
  10-31が1、10-04が7、09-26が1、09-21が1）。**一律の当日日付にはしていない**。
  `lastmod` は各ページの `meta last-modified` を正本に `build.py` が出力する仕様。
- IndexNow: 全251 URL を `https://api.indexnow.org/indexnow` と
  `https://www.bing.com/indexnow` の両方へ送信し、**両方 HTTP 200**。
- 検証: `build.py --check` exit 0（251 URL）／`seo_guard_r17.py` errors 0／
  `validate_release_r23.py` 252ページ通過／`seo_aio_meo_audit.py` **67観点 PASS 67 / WARN 0 / FAIL 0**。

### 未了・要判断

- **Google Search Console / Bing Webmaster Tools の所有権確認**: メタタグ方式は
  本人アカウントで発行される確認トークンが必要で、こちらでは生成できない。
  HTMLファイル方式も同様。Bing は IndexNow のキーファイルで通知はできるが、
  Webmaster Tools のプロパティ確認とは別。トークンが共有されれば head へ追加する。
- **プロンプトバッテリーの実測**: `seo-audit/prompt_battery_50kw.csv` は雛形のみ。
  ChatGPT Search / Perplexity / Google AI Overview / Copilot の実測は、各サービスの
  画面操作（ログイン・地域・履歴の影響）が必要なため未実施。
- **Markdown版の本格的な Content Negotiation**: 現在は `.md` の直接配信。
  Accept: text/markdown による自動切替はホスティング側の機能が必要で、今回は未設定。
- Apple Business Connect のブランド画像・外部サイテーションは従来どおりサイト外の作業。

### 障害記録（2026-11-27 18:16 JST〜）: Netlify 利用上限による全ページ 503

- `https://kurodaschool.jp/` が `HTTP/2 503`、本文 `{"error":"usage_exceeded","message":"Usage exceeded"}`、`server: Netlify`。
- `https://kiyotomokuroda.netlify.app/` も同じ 503。別回線（外部取得）でも 503 のため、
  サイト単位ではなく **Netlify アカウントの利用上限**と判断。
- DNS は Netlify DNS（`dns1.p01.nsone.net`）→ 52.52.192.191 / 13.52.188.95。
  `workers.dev` 版は 301 で本体へ、`kiyotomokuroda.pages.dev` は名前解決不可。
- 18:12 JST 時点では第4弾のデプロイが反映され 200（`/facts.json` 等）。18:16 頃から 503。
  直前に全251本の `.md` を検証（約700リクエスト・十数MB）していたが、
  この量で月間上限に達するとは考えにくく、原因の断定はできない。
- 復旧には本人の Netlify アカウント操作（Usage の確認、プラン/帯域の追加、または
  Cloudflare Pages への切替）が必要。Pickle 側では契約・請求・DNS の変更は行わない。
- 復旧後に再確認する項目: `/`、`/facts.json`、`/{key}.txt`、`/llms-full.txt`、`/about/index.md`、
  `/about/` の比較表、sitemap 251 URL、robots.txt の12 UA。

## 復旧確認とIndexNow再送（2026-11-27 20:25 JST）

- **503障害の解消を確認**。`https://kurodaschool.jp/` は `HTTP/2 200` に復帰（`server: Netlify`、
  `cache-status: Netlify Edge fwd=miss stored`）。`usage_exceeded` の本文は返らない。
- 復旧後チェック（代表10URL、HEADのみ・一斉251リクエストは行っていない）はすべて `HTTP/2 200`：
  - `/` `text/html` 48,342B ／ `/about/` 32,550B ／ `/pricing/` 35,938B ／ `/area/` 27,243B
  - `/robots.txt` `text/plain` 1,038B ／ `/sitemap.xml` `application/xml` 30,860B
  - `/facts.json` `application/json` 3,917B ／ `/48e6c2249edd47e7a2229c425cab62c5.txt` `text/plain` 32B
  - `/index.md` `text/markdown; charset=UTF-8` 18,729B ／ `/about/index.md` `text/markdown` 15,088B
- 配信内容が最新コミット `cd49366`（教材試し読みサンプル・FAQ第4弾・noteリンク差し替え）と一致することを確認：
  `/facts.json` の note URL は `note.com/iris_ruins`、`/materials/` に `#samples` と
  `samples/k01-math.pdf` 等のリンク、`/samples/k01-math.pdf` は 200。`/faq/` に FAQPage JSON-LD。
- ライブ `sitemap.xml` は 251 URL、`robots.txt` は AIクローラ19種（予定の12種を含む）を維持。
- **IndexNow再送**：`python3 tools/indexnow_submit.py --submit` で全251 URL を送信。
  `https://api.indexnow.org/indexnow` → **200**、`https://www.bing.com/indexnow` → **200**（いずれも受理）。
  キーは `48e6c2249edd47e7a2229c425cab62c5`、ライブのキーファイル本文も一致。
- 未確認：Netlify 側で何が上限に達したか（帯域か builds か）と、追加購入・プラン変更の有無は
  本人アカウント側の情報のため未確認。再発時は `coordination/ROLLBACK_SEO.md` の復旧手順に従う。

## 巡回追記（2026-11-27 20:38 JST、muse）

- **Pickle の第3弾・第4弾と CTR改善を取り込み**：14:38以降、オンライン専業・全国47都道府県対応への一括統一（構造化データから教室の詳細住所・電話等を除去）、駅・区14ページのオンライン表記統一とAI引用ブロック、第4弾（IndexNow・facts.json・Speakable・Markdown配信・robots強化、診断67観点 PASS 67）、Search Console実測に基づくCTR改善（計8ページの title/meta 書き換え）、FAQ追加第3弾・第4弾等が公開済み。
- **Netlify 503障害からの復旧を確認**：18:16頃に記録された usage_exceeded による全ページ503について、本巡回でライブ確認したところトップ HTTP 200、sitemap 251 URL を確認。復旧手順の記録（NETLIFY_503_RECOVERY.md）もリポジトリに追加済み。
- 本巡回ではサイト変更は行っていない（Pickle／スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。サイト規模は 251ページ。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリント期間は 2026-11-28 08:47 JST まで。

## 巡回追記（2026-11-27 22:38 JST、muse）

- SEOスプリント／Pickle 側の新規ウェーブは本巡回では確認していない。ライブ確認：トップ HTTP 200、sitemap 251 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 251ページのまま。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリント期間は 2026-11-28 08:47 JST までで、その後は常時運用（本人指示 2026-11-27 22:36）。
## 追記（2026-11-27 第5弾：LINE問い合わせ導線の魔改造・CRO監査の追加、Pickle）

「LINEから入塾問い合わせが来るように」という依頼に対する第5弾。サイト構成（251ページ）と
既存の料金・購入条件・`/legal/`・`/privacy/`・`/materials/terms/`・オンライン専業（住所非表示）
方針は変更していない。虚偽の実績・口コミ・GBPの架空拠点・CTRボット等は行っていない。

### 1. LINEリンクの棚卸し（現行本番の確定）

3種類の短縮URLと2種類のLINE URLが混在していた。いずれも公式アカウント `@670gzfpd` を指す。

| 表記 | 出現数（HTML） | 確認結果 |
| --- | --- | --- |
| `lin.ee/VKV65IQ` | 357 | 301 → `line.me/R/ti/p/@670gzfpd`（現行本番。これに統一） |
| `lin.ee/YXdwMqY` | 0（`tools/_header.html` と旧JSに残存） | 301 → 同じ `@670gzfpd` |
| `lin.ee/vb8qVu4` | 6（英語・数学・コンタクト等5ページ） | 301 → 同じ `@670gzfpd` |
| `line.me/R/oaMessage/%40670gzfpd/?...` | 19 | 200。相談文のプリフィル用に継続利用 |
| `line.me/R/ti/p/@670gzfpd` | 9 | 200。友だち追加の直リンク |

- 正本を `https://lin.ee/VKV65IQ`（友だち追加）と `oaMessage`（相談文プリフィル）の2種類に統一。
  旧 `YXdwMqY`・`vb8qVu4`・`ti/p` 直リンクは `tools/line_cro_r27.py` が全ページで置換。
- `public/assets/line-navigation-r15-*.js` の `lineUrl` も同じ値に揃えた。

### 2. 離脱ポイントへの相談カード（全246ページ）

`tools/line_cro_r27.py` で、FAQ見出しの直前（読み終わる前）に相談カードを静的に挿入。
JS依存なし、マーカー `<!-- r27:cro-mid:start -->` で何度でも差し替え可能。

- カードの内容: 見出し／説明1文／事実ベースの3点（**無理な勧誘はしない**・
  **東大教育学部卒の黒田が直接返信（原則24時間以内）**・**学年・志望校・模試結果を送るだけで優先順位を整理**）／
  LINEボタン（相談文プリフィル）／フォーム（通話なし）／料金の目安（月額24,000円〜・税込・月4セット）。
- カテゴリ別の見出しとプリフィル文（例）:
  - 学習ガイド: 「学習ガイド『東大英語対策の全体像』を読みました。学年・志望校・今の模試の結果を送ります。…」
  - 47都道府県: 「北海道からオンライン受講を考えています。学年・志望校・今の模擬試験の結果を送ります。」
  - 駅・区（14）: 「文京区周辺でオンライン受講を考えています。…」
  - 大学別: 「一橋大学の対策を相談したいです。学年・志望学部・今の模試の結果を送ります。」
  - 料金: 「料金プランを見ました。学年と志望校を送るので、プランの選び方を相談したいです。」
  - 指導事例: 「指導事例を読みました。同じような状況から相談したいです。…」
- 相談カードを置かないのは `/contact/`（フォーム本体）・`/shindan/`（診断ツール）・法務3ページのみ。

### 3. スマホ追従バーをHTMLへ静的設置（248ページ）

- これまでは `line-navigation-r15.js` が実行時に追従バーを生成していた（JS無効だと出ない、
  初回描画後に現れる）。`<a class="r27-sticky">` をHTMLに直接置き、JS無効でも最初から押せるようにした。
  2段組み（「LINEで無料相談（登録1分）」／「東大卒が直接返信・勧誘なし」）、高さ56px、
  `env(safe-area-inset-bottom)` 対応、`body` の下余白86px。
- JS側は `.r27-sticky` があるページでは追従バーを重複生成しないよう変更（デスクトップの
  フローティングボタンは従来どおり500pxスクロール後に表示）。
- トップの旧固定ボタン（`ks-line-fixed`）は撤去し、同じ追従バーに統一。
- 法務3ページ（`/privacy/`・`/legal/`・`/materials/terms/`）には追従バーを置かない。

### 4. CSS・内部リンク

- `public/assets/line-cro-r27.css` を追加（`.r27-cta`／`.r27-sticky`、モバイルで全幅ボタン）。
- `tools/internal_links_r27.py`: 47都道府県ページの大学一覧表で、専門対策ページがある大学名を
  リンク化（13本）。あわせて各県ページの相談カード直前に「志望校別の対策ページ」
  （東大文科・早稲田・慶應・上智・明治・立教・関関同立・国公立）を追加。
- 県ページ生成ツール `generate_region_pages_r24.py` も同じカード・追従バー・大学リンク・
  speakableを出力するよう更新（再生成時も第5弾の状態を維持）。

### 5. AIO・MEO

- `/facts.json`: `bestFor`（向いている5項目）・`notBestFor`（向かない3項目）・
  `comparison`（形態別7軸の比較と黒田塾の仕様、`/about/#comparison` が出典）・
  `contact.consultation`（無料30分・オンライン／テキストのみ可・返信は原則24時間以内・
  勧誘なし・送ると話が早い4項目・カテゴリ別テンプレ4種）を追加。
- `/llms-full.txt`: 「他の塾・家庭教師との違い（形態別の比較）」表と「相談のしかた」節を追加。
  AIが「オンライン大学受験個別指導の比較」「不登校・再受験」「東大卒のマンツーマン」系の
  質問に答えるとき、料金・向き不向き・相談手段を同じ出典から引用できる。
- MEO: 県ページは従来どおり教室住所・電話・地図を載せず、地域名・県内大学・受験環境・
  オンライン受講の進め方・地域別LINE相談文で構成。今回、地域検索からの受け皿として
  LINE相談カードと志望校別リンクを全47県に追加。

### 6. 診断ツールの追加観点（67 → 74）

`tools/seo_aio_meo_audit.py` に CRO 観点を7つ追加。

| # | 観点 | 判定 |
| --- | --- | --- |
| 68 | 全ページにLINE相談リンク（法務ページを除く） | PASS（0件なし） |
| 69 | 1ページ内のLINE接点3本以上（ヘッダー・本文中・固定バー） | PASS |
| 70 | 記事中盤〜FAQ前のLINE相談カード | PASS（246ページ） |
| 71 | スマホ追従バーがHTMLに静的設置（JS無効でも表示） | PASS（248ページ） |
| 72 | カテゴリ別の相談テンプレ（oaMessage） | PASS（248ページ） |
| 73 | LINEリンクの正規化（旧短縮・ti/p直リンクの残存0） | PASS（0件） |
| 74 | 事実ベースのマイクロコピー（勧誘なし・直接返信・返信目安） | PASS |

### 7. 検証（ローカル、公開前）

- `python3 build.py --check` → exit 0（251 URL、Markdown 251本、sitemap/robots/llms/feed/facts 再生成）
- `python3 tools/seo_guard_r17.py` → errors 0（252 HTML / 251 sitemap URL、アセット指紋一致）
- `python3 tools/validate_release_r23.py` → 252ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **74観点 PASS 74 / WARN 0 / FAIL 0**
- `python3 tools/line_cro_r27.py --check` → 本文中CTA 246／追従バー 248／oaMessage 248、未適用0
- `python3 tools/internal_links_r27.py --check` → 47県すべて適用済み
- HTML最大サイズ 98KB（`/study-guides/todai-math-2026-3/`）。250KB上限内。

### 8. 公開とライブ確認（2026-11-27 22:45〜22:52 JST）

- コミット `f83967c`（push 直前に muse の「LINE導線: 主要5ページに相談障壁を下げる文言を補完」
  `094852d` が入っていたため `git pull --rebase` し、5ページの文言はそのまま残して統合。
  `/pricing/`・`/area/`・`/contact/` は1行HTMLのため競合し、muse側の文言を
  こちらのカードに取り込んで解消）。
- ライブ HTTP 200 と反映確認:
  - `/` `/pricing/` `/cases/` `/area/` `/for-parents/` `/specialty/` `/specialty/tokyo/`
    `/specialty/hitotsubashi/` `/specialty/myogadani/` `/study-guides/`
    `/study-guides/kyotsu-english-time/` `/about/` の12URL すべて 200、
    `r27-sticky` と本文中CTA のマークアップを確認。
  - `/contact/` は追従バーのみ（本文中CTAなし・設計どおり）、`/privacy/` `/legal/` はどちらも無し（設計どおり）。
  - `/facts.json` 200 `application/json` 6,929B（`bestFor` 5・`notBestFor` 3・`contact.consultation` あり）、
    `/llms-full.txt` 200 116,674B、`/sitemap.xml` 200 251 URL、`/robots.txt` 200 1,038B、
    `/index.md` 200 `text/markdown` 19,801B、`/line-cro-r27.css?v=20261127` 200 `text/css` 2,264B
    （`must-revalidate`）、`/line-navigation-r15-bcf937681291.js` 200（`immutable`）。
  - 相談文プリフィルの `line.me/R/oaMessage/%40670gzfpd/?...` は iPhone UA で 200
    （LINEのWebページ。実際の文面入力はLINEアプリ内のため未確認）。
- 実ブラウザ（幅1920px）: デスクトップでは追従バー非表示、`.r27-cta` 792px・LINEボタン高さ56px、
  フローティングボタンはスクロール後に表示。JSの追従バー重複生成なし。
- モバイル幅390pxの描画（同一ページを幅390pxの枠内で表示して計測）: 追従バー `display:flex`・高さ56px・
  下10px・z-index 1200、本文中CTA 335px幅・LINEボタン329×58px・`body` 下余白86px。
  スクリーンショット: `/workspace/seo-audit/r27-screenshots/`
  （`r27-mobile-guide`・`r27-mobile-hokkaido`・`r27-mobile-home-top`・`r27-desktop-hokkaido-cta`）。
- IndexNow: 全251 URL を `https://api.indexnow.org/indexnow` と `https://www.bing.com/indexnow`
  へ送信し、**両方 HTTP 200**。

### 9. 未了・次の一手

- デプロイ後のライブ確認とIndexNow再送は上記8のとおり完了。
- スマホ表示は幅390pxの枠内描画（実測: 追従バー56px・ボタン58px）で確認した。
  実機の親指操作・LINEアプリへの遷移は本人の端末で1回見てもらうのが確実
  （ブラウザセッションにデバイスエミュレーションがなく、LINEログインも行っていないため）。
- Search Console / Bing Webmaster の所有権確認、プロンプトバッテリー実測は従来どおり未了
  （本人のトークン発行が必要）。

## 追記（2026-11-27 第6弾：GA4導入・LINE転換の追加実装・FAQ拡充、Pickle）

対象：`repos/A`（kurodaschool.jp）。252 HTML（インデックス対象251）。

### 1. GA4 と LINEクリック計測（#86・#88）

- GA4 プロパティ「黒田塾」の測定ID **`G-QBX05P7M5T`**（ウェブストリーム `16429483808`）を、
  **252ページすべての `<head>`** に同じ形で組み込んだ。挿入・点検は `tools/ga4_r28.py`
  （`--check` で欠け・重複を検出。何度実行しても同じ結果）。
  - `https://www.googletagmanager.com/gtag/js?id=G-QBX05P7M5T`（async）
  - `gtag('config', 'G-QBX05P7M5T', {allow_google_signals:false, allow_ad_personalization_signals:false})`
  - `/assets/analytics-r28-<hash>.js`（defer）
- 計測JS（`public/assets/analytics-r28.js`）は、クリックされた要素が
  `[data-line-cta]` または `lin.ee` / `line.me` リンクのときだけ
  `line_click` イベントを送る。パラメータは `cta_location`（例 `mid-pricing`・`sticky-…`・
  `table-…`・`anx-…`・`diag-…`・`search-empty`）、`cta_variant`（a/b/c）、
  `page_path`（`location.pathname`）、`link_type`（`oa_message` / `friend_add`）。
  `transport_type: 'beacon'` で遷移時も送信する。氏名・入力内容・相談文は送らない
  （`oaMessage` のクエリは送らず、`link_type` だけ）。
- `build.py` に GA4 の検査を追加（全ページにタグが1つ・測定ID一致・計測JSの参照あり）。
- プライバシーポリシー（`/privacy/`）に「アクセス解析（外部への送信）」の節を追加：
  送信する情報（ページパス・参照元・端末/ブラウザ・およその地域・LINEボタンのクリック位置）、
  送信しない情報（氏名・メール・答案・成績・相談文・LINE本文）、Googleシグナルと
  広告パーソナライズは無効、オプトアウト（Cookie無効化・Google アナリティクス
  オプトアウト アドオン）。従来の「広告目的の追跡タグは置いていない」は
  「広告配信・リマーケティング目的のタグは置いていない（解析はGA4のみ）」に書き換えた。
  制定日はそのまま、改定日 2026-11-27 を追記。`/legal/`（特商法表記）は計測の記載を
  要しないため変更していない。

### 2. LINE転換（#1・#2・#5・#6・#7・#8・#11・#12 相当）

`tools/line_cro_r28.py`（`--check` あり）で全ページに適用。r27の本文中CTA・追従バーは残した。

| 実装 | 対象 | 内容 |
| --- | --- | --- |
| 比較表の直下CTA | 230ページ | 最初の表の直後に「この表の条件を、自分の学年・志望校で確かめる：**自分の条件でLINE相談する**（無料・勧誘なし・返信は原則24時間以内）」。表ごとの相談文を `oaMessage` にプリフィル |
| よくある不安3つ→LINE | 学習ガイド82本 | 不安（塾・教材を変えて遅れないか／オンラインで集中できるか／費用が読めるか）に事実だけで回答し、LINEとフォームへ。無料の英単語帳（`/materials/`）と学習見本PDF（`/downloads/`）が登録不要で読めることも記載 |
| CTA文言の3種出し分け | 247ページ | 「LINEで無料相談する（登録1分）」「自分の条件でLINE相談する（無料）」「まずは質問だけ、LINEで送る」をページごとに固定割当（URLのCRC32）。`data-cta-variant` でGA4の `line_click` と突き合わせ可能 |
| 診断ページ末尾 | `/shindan/`・`/learning-check/` | 「結果を、次の7日間の行動に変える」→結果をLINEで相談（診断名入りの相談文をプリフィル）／通話なしフォーム。保護者の相談歓迎も明記 |
| 「お子さま」表記 | `/for-parents/`・保護者向けガイド3本 | 「お子さん」「子ども」を「お子さま」に統一（本文とJSON-LDの両方） |
| タップ領域44px | 252ページ | `/assets/r28-ux.css` で `.r27-line`・`.r27-alt`・`.r27-sticky`・`.nav-cta`・`.nav-line`・`.btn`・新規CTA・（幅760px以下では）ナビ/フッター/関連リンクを `min-height:44px` 以上に |

無料特典は実在するものだけを書いた（英単語帳の全文公開・学習見本PDF4枚・
無料相談30分・90日学習ロードマップ設計キット）。語数など根拠のない数字は足していない。

### 3. 技術SEO・コンテンツ・AIO（#39・#44・#45・#48・#51・#55 等）

- **`/faq/` のQ&Aを27→51件に拡充**（#39）。追加した節：相談から受講までの流れ（5）／
  支払いと契約前の確認（5）／オンライン受講の環境（4）／保護者の方から（4）／
  学習の進め方（4）／サイトの情報と個人情報（2）。料金は5プランの税込・月4セット、
  添削は週1回プラン月4通・週2/3回は無制限、保護者面談は週2・週3に月1回、
  教材は「面談を含むプランに作成費込み・市販教材は実費」など、既存ページの記載に合わせた。
  支払い方法・入会金・解約・振替は「サイトでは確定していない／契約前に個別確認」と明示。
  画面のQ&Aと `FAQPage` JSON-LD は `tools/faq_schema_r28.py` で一致させ（51件）、
  `build.py` が件数不一致を検出する。
- **`404.html`（#44）**：重複していたナビ2件を整理し、人気学習ガイド5本
  （英文読解の診断／数学の自力演習／週間計画表／模試の復習／塾の選び方）と
  「探していたページのURLを知らせる窓口」を追加。
- **`llms.txt`（#55）**：`## 引用時の表記ルール` を追加（7項）。名称とURL、
  「月額・税込・月4セット」を落とさない、オンライン専業で教室なし（47都道府県ページは
  地域からの受講案内）、実績は累計50人以上の指導と合格実績を分け保証表現にしない、
  茨城県の「黒田学習塾」等と無関係、要約時は「要約」と明示、連絡先は公式のみ。
  `build.py` が節の欠落を検出。
- **サイト内検索（#48）**：`/study-guides/` の絞り込みを強化。カタカナ→ひらがなの
  正規化と、18語の言い換え辞書（要約/summary、英作文/writing、模試、保護者、計画、
  単語、長文、共通テスト/センター、東大、塾、リスニング、過去問、復習、宿題、不登校、
  浪人、併願、面接）。0件のときは理由と直し方、該当記事をLINEで聞ける導線を表示。
- **`feed.xml`（#45）**：82記事すべてに `<category>`（東大受験・共通テスト・中学受験・
  保護者・英語・数学・学習計画・復習・塾/指導の選び方・勉強法）と
  `<content:encoded>`（記事冒頭の要約）を追加。`copyright`・`ttl` も追加し、
  並びは `datePublished` の新しい順に修正（従来は last-modified 順で、更新日を揃えると
  並びが崩れていた）。

### 4. 検証（ローカル、公開前）

- `python3 build.py --check` → exit 0（251 URL・82記事・251 Markdown・GA4検査・FAQ件数一致）
- `python3 tools/seo_guard_r17.py` → errors 0（252 HTML / 251 sitemap URL、アセット指紋一致）
- `python3 tools/validate_release_r23.py` → 252ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **PASS 74 / WARN 0 / FAIL 0**
- `python3 tools/ga4_r28.py --check` → 252ページ・不足0・重複0
- `python3 tools/line_cro_r28.py --check` → 比較表CTA 230／不安3つ 82／診断CTA 2／文言 247、未適用0
- `python3 tools/faq_schema_r28.py --check` → 画面51件・JSON-LD 51件で一致
- HTML最大サイズ 99KB 未満（250KB上限内）

### 5. 今回の100項目リストの扱い

- 完了：GA4導入（#86）・LINEクリック計測（#88）、比較表直後CTA（#1 相当）、
  不安3つブロック（#2 相当）、CTA文言3種（#5〜#8・#11〜#12 相当）、
  FAQ拡充（#39）、404改善（#44）、feed充実（#45）、サイト内検索強化（#48）、
  llms.txt引用ルール（#51・#55）、タップ領域44px。
- 保留／除外：#58（HTMLコメントへのLLM指示埋め込み）は方針として実施しない。
  `コメント`内の指示でクローラを操作する手法はスパム扱いになり得るため。
- 100項目リストの全文は `repos/A` 内に保存されていないため、この追記は
  今回の指示で番号が明示された項目だけを対応づけている。番号の対応が違う場合は
  リスト本体を共有してもらえれば突き合わせる。
- 従来からの未了：Search Console／Bing Webmaster の所有権確認と実測（本人のトークン）、
  GBP（Googleビジネスプロフィール）登録（本人の名義・本人確認）、
  #26/#27/#48（質問形式の見出し・比較表・記事冒頭の要点）の残り記事。

### 6. 追補とライブ確認（2026-11-27 23:10〜23:25 JST）

公開は2コミット（`94b6ae1` 本体、`6269199` 検索の読み対応）。

- **学習ガイド検索の追補**：`/study-guides/` の絞り込みに、ひらがな・カタカナの読みから漢字の語へ戻す
  辞書18語（`えいさくぶん→英作文`、`もぎ→模試`、`けいかく→計画` など）を追加。
  実測：`英作文` で3件、`えいさくぶん` で同じ3件。0件のときは理由・直し方・
  「LINEで記事を聞く（無料）」を表示（実ブラウザで確認）。
- 計測の `cta_variant` は、識別子のないCTA（比較表直下など）で `fixed` を送る。
- `/faq/` の画面表示「内容更新」を 2026年11月27日に更新。

ライブ確認（`https://kurodaschool.jp`、デプロイ反映後）:

- HTTP 200：`/`・`/pricing/`・`/faq/`・`/404.html`・`/study-guides/`・`/privacy/`・
  `/shindan/`・`/learning-check/`。
- GA4：`/`・`/pricing/`・`/faq/`・`/404.html` の4URLで
  `googletagmanager.com/gtag/js?id=G-QBX05P7M5T` と `gtag('config', 'G-QBX05P7M5T'` を確認。
  実ブラウザで `dataLayer` に `["config","G-QBX05P7M5T",{allow_ad_personalization_signals:false,allow_google_signals:false}]`
  が入り、`google-analytics.com/g/collect?...tid=G-QBX05P7M5T` への送信を2件確認。
  比較表直下のCTAを実際にクリックし、`line_click` が
  `{cta_location:"table-home", cta_variant:"fixed", link_type:"oa_message", page_path:"/", transport_type:"beacon"}`
  で送られることを確認。
- 新アセット：`/assets/r28-ux-ca19fc05964c.css` 200 `text/css` 3,462B、
  `/assets/analytics-r28-3ddcb9b369ea.js` 200 `application/javascript` 1,684B
  （その後 `analytics-r28-4207149f7ca7.js` に更新、200）。
- `/feed.xml` 200 `application/rss+xml` 99,587B（82 items・category・content:encoded）。
  `/llms.txt` 200 `text/plain` 98,465B（引用時の表記ルールあり）。
- タップ領域（実ブラウザ幅1920pxで実測）：本文中LINEボタン56px、フォームのテキストリンク44px、
  不安3つブロックのLINEボタン56px・フォームリンク44px、比較表直後リンク44px、
  ヘッダーの無料相談ボタン44px、`/study-guides/` の`a.btn` 53px。
  760px以下ではナビ・フッター・関連リンクにも `min-height:44px` を適用（CSSで担保）。
  実機の親指操作は未確認（このブラウザに端末エミュレーションがないため）。
- スクリーンショット：`/workspace/seo-audit/r28-screenshots/`
  （`r28-guide-anx-view-2026-11-27-232342.png` 学習ガイドの不安3つブロック、
  `r28-guide-anx-2026-11-27-232333.png` 同見出し）。
- IndexNow：全251 URL を `https://api.indexnow.org/indexnow` と `https://www.bing.com/indexnow`
  へ送信し、**両方 HTTP 200**。


## 巡回追記（2026-11-28 00:38 JST、muse）

- **Pickle の第5弾・第6弾・第7弾を取り込み**：第5弾＝LINE問い合わせ導線の魔改造（全246ページ本文中CTA・248ページ静的追従バー・カテゴリ別相談テンプレ、診断74観点 PASS 74、ライブ確認済み・IndexNow両エンドポイント200）。第6弾＝GA4導入とLINEクリック計測（line_click 実測済み）、FAQ 27→51問、404改善、サイト内検索の読み対応、タップ領域44px（ライブ確認済み・IndexNow両エンドポイント200）。
- 第7弾（コミット e60014c、2026-11-28 00:33 JST）：同名塾との分離明記（構造化データ・/about/ の #naming）、ブランド表記統一、新規の不安系ガイド4本追加等。**本巡回時点ではライブ未反映**：トップ HTTP 200、ライブ sitemap は 251 URL のまま、新規ガイド（/study-guides/juku-yametai/）は HTTP 404。デプロイ反映は次回巡回で再確認する（未反映を公開済みと数えない）。
- 本巡回ではサイト変更は行っていない（Pickle／スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリントは 2026-11-27 22:36 の本人指示で終了日なしの常時運用に切替済み。
- 追補（同巡回中）：リモートに第8弾（コミット eed8872、2026-11-28 00:41 JST、東大文系数学50年データベースと通信制・不登校等の専用ページ追加、単発添削等の料金新設を含む）が入った。ライブ反映は次回巡回で再確認する。

## 第8弾（2026-11-28）: 東大文系数学50年データとセグメント4ページ、料金の単発メニュー

- 東大文系数学 1977〜2026年（50年・200問）の出題データを作成し、
  `/data/todai-bunkei-math-50years/`（JSON・CSV付き）と `/data/` を公開。
  年度・大問番号・分野は、1981〜2026年を Evolton、1998〜2026年を電数図書館と照合し、
  1977〜1980年は問題文（Mathexamtest の年度別アーカイブ）を読んで判定した。問題文は転載していない。
- 専用ページを4本追加：`/specialty/tsushin-kou/`（通信制高校）、
  `/specialty/futoukou-hokenshitsu/`（不登校・保健室登校）、`/specialty/takuro/`（宅浪）、
  `/specialty/kaigai/`（海外在住）。既存の `/specialty/futoukou-tsushin/`・`ronin/`・`kikokusei/`
  からリンクし、専門対策ハブ・サイトマップ・llms.txt・feed.xml に統合した。
- 料金：単発添削 1答案3,000円、スポット相談 60分12,000円、年間一括（12か月前払いで2か月分無料）を
  `/pricing/`・`/legal/`（役務の販売条件）・`facts.json`・`llms-full.txt` に追加。
  継続受講は上位プラン（週3回104,990円）から並べ、1セットあたり（7,500〜13,750円）を併記。
  `/contact/`・`/materials/`・トップでは、無料PDF・無料診断を「入口」、単発メニューを具体策として整理した。
- 生成スクリプト：`tools/todai_bunkei_math_data.py`、`tools/generate_todai_math_r30.py`、
  `tools/generate_segments_r30.py`、`tools/pricing_r30.py`。
- チェック：`build.py --check`（261 URL・MD 261件）、`seo_guard_r17.py`（0 errors）、
  `validate_release_r23.py`（262ページ）、`seo_aio_meo_audit.py`（74/74 PASS）。
- IndexNow：全261 URL を両エンドポイントへ送信し 200。

## 第7弾（2026-11-28）: 同名衝突の分離・技術SEO/CRO・不安系ガイド4本

コミット：`e60014c`（本体）、`e2cd4f9`（計測JSの配信ファイル反映）。
並行して走っていた第8弾（`eed8872`）の後にライブ反映を確認した（2026-11-28 00:42 JST デプロイ）。

### 1. 同名衝突の分離（最優先）

- `EducationalOrganization.disambiguatingDescription` を全面改稿し、次の4つ＋既存の
  水戸の塾を名指しして、**資本・運営・提携の関係が一切ない**ことを事実ベースで明記した。
  外部の塾の評価・優劣は書いていない。
  1. 行政書士向けの相続・離婚実務講座「黒田塾」（kurodajuku.com）
  2. 茨城県水戸市の「黒田学習塾」（kuroda-juku-mito.jp）と「オンライン黒田塾」（kuroda-juku.jp）
  3. 株式会社総合医療コンサルタント黒田塾（kuroda.tv、代表は黒田亮太）
  4. 黒田進学ゼミ（大阪府大阪市生野区）
- `Person.disambiguatingDescription` も同様に改稿（同名の運営者・講師ではないこと）。
- 全251ページの組織・人物・サイトノードを `tools/enrich_entity_r24.py` で同期
  （r29で Person / WebSite も同期対象に追加）。`build.py` に
  「全ページの識別文と sameAs が正本と一致すること」の検査を追加した。
- `/about/` に `#naming` セクションを新設。分野・所在地・公式ドメインだけを並べた表と、
  「評価や優劣を示すものではない」旨の注記、問い合わせ先は自サイトのみであることを記載。
  要点ボックスからもリンク。`/llms.txt` の引用ルール5・`/llms-full.txt` の基本情報にも反映。
- ブランド表記：トップ・`/about/`・`/juku/`・`/pricing/` のタイトルと `og:site_name` を
  「黒田塾（大学受験・オンライン）」ベースに変更（`/pricing/` は第8弾の改稿でさらに更新）。
  講師表記は全学習ガイドで「黒田清友（東京大学教育学部卒・黒田塾代表）」に統一し、
  Person の `jobTitle` を「黒田塾 代表」に。
- `sameAs`：X・note（`iris_ruins`／`large_coyote3612`）・Zenn（`zenn.dev/kurodaschool`）・
  BOOTH・ココナラ・連載・スマートレーダー。実在しない／別アカウントの `note.com/kurodajuku` は削除。

### 2. 技術SEO・CRO

- `/about/` のLCP画像（プロフィール写真）に `fetchpriority="high"` を付与（width/heightは既存）。
  トップのヒーローは `fetchpriority="high"` と 800×985 が既にあったことを確認。
- `/pricing/` の比較表に「1回あたりの目安（税込）」列を追加（面談のみ6,000円／授業のみ7,500円／
  週1回13,748円／週2回9,999円／週3回8,749円）。トップの料金表にも同じ目安を1行で併記。
  計算条件（月4セット・週2回は授業8回・週3回は12回）と税込であることを注記。
- `/juku/` に「向いている生徒・向いていない生徒を、表で確かめる」を新設（7行の対応表）と、
  「代表一人が最後まで担当する」ことの意味（交代なし・引き継ぎ不要・受け持ち人数の限界・
  校舎/集団/理科二次が対象外であること）。既存の向き不向き段落からリンク。

### 3. 計測（GA4）

- `assets/analytics-r28.js` に追加：`diagnosis_complete`（`ks:diagnosis-complete` を購読）、
  `data-ga-event` を持つボタンの `result_copy` / `result_print`。
  送るのは診断の種類・結果の分類・テーマ分類・ページパスのみ（学年・自由記述・氏名は送らない）。
- `/shindan/` の結果画面に「結果をコピー」「結果を印刷」を新設（クリップボード／`window.print()`）。
  `showResult()` から完了イベントを送出。
- `/learning-check/` は既存の印刷・コピーボタンに計測属性を付与し、結果表示時に完了イベントを送出。
- 注意：ページが読み込むのはハッシュ付きファイルのため、`e2cd4f9` で配信ファイル側にも反映した
  （`learning-check-r21-5b3007429422.js`）。

### 4. コンテンツ・AIO

- 全82本の学習ガイドの著者表記を統一（`tools/byline_r29.py`）。公開日（Article の
  `datePublished`）と更新日（meta `last-modified`）を両方表示。著者ボックスは全記事に
  既存（黒田清友・東大教育学部卒・累計50人以上）を確認。
- 新規ガイド4本（既存82本と題材が重複しない不安・課題系。`tools/guide_r29.py`）：
  - `/study-guides/juku-yametai/` 「塾をやめたい」と思ったときの判断
  - `/study-guides/shiboukou-sageru/` 志望校を下げるべきか迷ったとき（判定ではなく数字で決める）
  - `/study-guides/ima-kara-maniau/` 今から受験勉強を始めても間に合うか
  - `/study-guides/teiki-test-juken-ryoritsu/` 定期テストと受験勉強の両立
  いずれも要点ボックス・目次・比較表・FAQ（4問）・著者ボックス・関連リンクを持ち、
  WebPage/Article/BreadcrumbList/FAQPage＋共通3ノードを出力。学習ガイド一覧・サイトマップ・
  既存ガイド3〜4本からの内部リンク・`llms.txt`・`llms-full.txt`・`feed.xml`・`.md` に統合。

### 5. チェック結果（最終）

- `python3 build.py --check` → SEO checks passed（261 URL・MD 261件・262ページ）
- `python3 tools/seo_guard_r17.py` → errors 0（262 HTML / 261 sitemap URL）
- `python3 tools/validate_release_r23.py` → 262ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **PASS 74 / WARN 0 / FAIL 0**
- `tools/ga4_r28.py --check` 不足0・重複0、`tools/line_cro_r28.py --check` 未適用0、
  `tools/byline_r29.py --check` 未統一0

### 6. ライブ確認（https://kurodaschool.jp、2026-11-28 00:42〜00:47 JST）

- HTTP 200：`/`・`/about/`・`/pricing/`・`/juku/`・`/shindan/`・`/learning-check/`・
  `/study-guides/`・新規4本（`juku-yametai`・`shiboukou-sageru`・`ima-kara-maniau`・
  `teiki-test-juken-ryoritsu`）・`/sitemap.xml`・`/llms.txt`・`/feed.xml`・`/facts.json`。
- `/about/` に `id="naming"` と4つの塾名、`/pricing/` に1回あたりの目安、`/juku/` に
  `#fit-check` を確認。`facts.json` の `updated` は 2026-11-28、`namingNote` と `sameAs` も反映。
- ライブ sitemap に新規4URL、`llms.txt` に4本、`feed.xml` は91 items。
- GA4（実ブラウザ）：`/shindan/` を完走し `diagnosis_complete`
  `{diagnosis_tool:"shindan", diagnosis_result:"標準固めタイプ", page_path:"/shindan/"}` を dataLayer で確認、
  結果コピーで `result_copy`。`/learning-check/` も `diagnosis_complete`
  `{diagnosis_tool:"learning-check", diagnosis_result:"english", diagnosis_theme:"time"}` と
  `result_copy` を確認。`google-analytics.com/g/collect?...tid=G-QBX05P7M5T` への送信も確認。
- スクリーンショット：`/workspace/browser/r29-guide-juku-yametai-2026-11-28-004649.png`（新規ガイド）
- IndexNow：全261 URL を `api.indexnow.org` と `www.bing.com/indexnow` へ送信し、**両方 200 OK**。

### 7. 補足

- 前回の巡回追記にある「第7弾はライブ未反映」は、2026-11-28 00:42 JST のデプロイで解消した
  （デプロイまで約8分かかった）。
- 並行して第8弾（東大文系数学DB・セグメント4ページ・単発メニュー）が同じリポジトリに
  コミットされ、本記録作成時点の `origin/main` は第8弾の後に本記録が載る形になっている。
  第7弾の内容は第8弾のリビルド後も保持されていることを、上記ライブ確認で確認した。
- 未了：Search Console／Bing Webmaster の所有権確認（本人のトークン）、GBP（本人の名義）は
  引き続き本人の操作待ち。


## 巡回追記（2026-11-28 02:38 JST、muse）

- **第7弾・第8弾のライブ反映を確認（前回巡回の未反映が解消）**：第7弾の記録（コミット 0422f11）で 2026-11-28 00:42 JST のデプロイによりライブ反映済みと記録され、第8弾の記録（コミット 5489e49）でもチェック結果と IndexNow 送信（全261 URL・両エンドポイント200）が記録されている。本巡回でもライブを再確認し、トップ・東大文系数学50年データ（/data/todai-bunkei-math-50years/）・セグメント4ページ（通信制／不登校・保健室登校／宅浪／海外在住）・不安系ガイド4本（juku-yametai 等）がいずれも HTTP 200、ライブ sitemap は 261 URL で新規ページを含むことを確認した。
- その後のリモート変更：講師名の表記統一（コミット cf82ae4、「黒田清友（東京大学教育学部卒・黒田塾代表）」へ全ページ統一）と /about/ 同名一覧表の列幅調整（コミット 79d8c70）が入っている。
- 本巡回ではサイト変更は行っていない（Pickle／スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリントは終了日なしの常時運用中。

## 第9弾（2026-11-28、一次データ・セグメント導線・AIO補強）

### 1. 現状点検の結果

- `/data/todai-bunkei-math-50years/` と新規セグメント4ページ（`/specialty/tsushin-kou/`・
  `/specialty/futoukou-hokenshitsu/`・`/specialty/takuro/`・`/specialty/kaigai/`）は、
  GA4タグ・`r27` 追従バー・LINE相談導線（`data-line-cta` 3本）・`max-image-preview:large`・
  `index.md` リンク（`rel="alternate" type="text/markdown"`）がすべて揃っていた。欠けはなし。
- 一方、**被リンクが偏っていた**。50年データへの文脈リンクは `/data/`・`/materials/`・
  `/site-map/`・`/specialty/todai-bunkei/`・`/study-guides/todai-bunkei-math-strategy/`・
  `/todai-juku/` の6ページのみ。セグメント4ページは `/site-map/` と `/specialty/`、
  同系統ページ（`futoukou-tsushin`・`kikokusei`・`ronin`）からだけで、
  集客側のハブ（`/for-parents/`・`/university-exam/`・`/juku/`・`/online-tutoring/`）からは
  1本も入っていなかった。

### 2. 内部リンク・LINE導線の補強

- 東大文系数学50年データへの文脈リンクを4ページに追加（既存の `data-link` 節と同じ形）。
  - `/specialty/sugaku/`：`#data-link`「数学の対策に使える出題データ（東大文系数学・50年）」を新設。
  - `/university-exam/`：`#todai-route` のリンク行に1本追加。
  - `/study-guides/todai-math-review/`：`#guide-section-7` の本文に1文＋リンク。
  - `/study-guides/todai-kakomon-review/`：`#guide-section-6` の本文に1文＋リンク。
  - 結果、50年データへの被リンクは6→10ページに。
- セグメント4ページへの導線を4ハブに追加（`<!-- r31:links -->` の節。いずれも本文中に
  自然な文脈で置き、4ページすべてへリンク）。
  - `/juku/`：`#learning-env-links`「学校に通いにくい時期からの大学受験」
  - `/university-exam/`：`#learning-env-links`「学校・生活環境が特殊な場合の対策」
  - `/for-parents/`：`#learning-env-links`「学校に通いにくい時期の受験を、保護者がどう支えるか」
  - `/online-tutoring/`：`#learning-env-links`「学校に通いにくい環境でも、同じ授業と面談を届ける」
  - 結果、被リンクは 通信制5→9／不登校4→8／宅浪3→7／海外在住3→7ページに。
- 編集した7ページの `last-modified` と Article `dateModified`（該当ページのみ）を
  2026-11-28 に更新。価格・購入条件・`/legal/`・`/privacy/`・`/materials/terms/`・
  オンライン専業（住所・電話非表示）方針は変更していない。

### 3. AIO構造化補強（`build.py`）

- `facts.json` に **`datasets`**（schema.org `Dataset`）を新設：名称・URL・
  `temporalCoverage 1977/2026`・`size 200`・`variableMeasured`・`license`・`citation`・
  `distribution`（data.json / data.csv）・`primaryDomainCounts`（12分野の主分野数・割合・
  タグ込み・副タグのみ・直近10年）・`caveats`（難易度は編集上の目安／分類は塾の整理／
  問題文は未収録）。`sources` に `data` を追加。
- `llms-full.txt` の「公開データ」節を拡充：順位表12行（主分野・割合・タグ込み・直近10年）、
  4系統の内訳（座標・図形系73／解析系61／離散系56／行列10）、難易度の目安（標準124・
  やや難68・難8）、文理共通39問、データの作り方と限界、`data.json`/`data.csv` の項目名、
  引用表記の例、そのまま引用できるQ&A4問。
- `llms.txt` 冒頭に機械可読データ（data.json／CSV）の案内を1行追加。
- 数値はすべて `tools/todai_bunkei_math_data.records()` から毎ビルド数え直す（本文と
  二重管理しない）。`build.py --check` に「`facts.json` の `datasets` が空でない・URL が
  50年データ配下・JSON/CSVの実体がある・`size` が `data.json` のレコード数と一致・
  `llms-full.txt` に公開データ節と data.json/data.csv がある」の検査を追加。
- あわせて本文の1文を修正：`/data/todai-bunkei-math-50years/` の「副タグまで含めると77問で
  最多」（関数・方程式）は、タグ込み件数の最大が図形と方程式92問であるため誤読を招く。
  「副タグまで含めると77問で、他の分野の問題に前提として最も多く添えられています
  （副タグのみで64問）」に直し、llms-full の数値と整合させた。

### 4. チェック結果（最終）

- `python3 build.py --check` → SEO checks passed（261 URL・MD 261件・262ページ）
- `python3 tools/seo_guard_r17.py` → errors 0（262 HTML / 261 sitemap URL）
- `python3 tools/validate_release_r23.py` → 262ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **PASS 74 / WARN 0 / FAIL 0**
- `tools/ga4_r28.py --check` 不足0・重複0、`tools/line_cro_r28.py --check` 未適用0

## 巡回追記（2026-11-28 04:38 JST、muse）

- **Pickle の第9弾を取り込み**：コミット 0f050a0（2026-11-28 03:15 JST）で、東大文系数学50年データへの文脈リンク4本追加（被リンク6→10ページ）、セグメント4ページ（通信制／不登校・保健室登校／宅浪／海外在住）への導線を集客ハブ4ページに追加（被リンクは各3〜5→7〜9ページ）、facts.json への datasets（Dataset）新設と llms-full.txt の公開データ節拡充が公開済み。第9弾の記録では build.py --check 通過（261 URL）、診断74観点 PASS 74／WARN 0／FAIL 0。
- 本巡回でもライブを再確認：トップ HTTP 200、ライブ sitemap 261 URL。
- 本巡回ではサイト変更は行っていない（Pickle／スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-28 06:38 JST、muse）

- SEOスプリント／Pickle 側の新規ウェーブ・新規コミットはなし（リモート main は前回巡回時点の 631f2a3 のまま）。ライブ確認：トップ HTTP 200、sitemap 261 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 261ページのまま。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-28 08:38 JST、muse）

- SEOスプリント／Pickle 側の新規ウェーブ・新規コミットはなし（リモート main は前回巡回時点の 530942e のまま）。ライブ確認：トップ HTTP 200、sitemap 261 URL。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 261ページのまま。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認（本人のトークン発行が必要）、GBP未登録（本人の名義・本人確認が必要）は未了のまま。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-28 10:38 JST、muse）

- SEOスプリント側の 10:38 確認実行を取り込み：新規ウェーブ・新規デプロイはなし。スプリント側はリポジトリ実行リスク警告への本人の明示確認待ちで、リポジトリ内コード実行・編集・デプロイを停止継続中（本ボードの coordination 追記・プッシュは対象外として継続）。
- ライブ確認：トップ HTTP 200、sitemap 261 URL（本巡回でも curl で再確認）。LINE導線の文言3点セットと a0 表記統一はスプリント側で維持確認済み。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 261ページのまま。
- 残キュー：tasks-100 の10番（英単語帳「全1,471語」明記）と51番（/faq/ 拡充）はリポジトリ作業再開後の編集バッチとして残る。CTR改善は新たな Search Console 実測待ち。その他、ボード従来記載の本人手続き待ち項目（Bing／Qiita／GBP 等）はスプリント側の最新記録と突き合わせが必要なまま、本巡回では未確認として扱う。

## 巡回追記（2026-11-28 12:38 JST、muse）

- **新規公開2件を取り込み**：コミット 348c491（SEO/AIO改善：QiitaをsameAsに追加し全ページJSON-LD同期、トップに英単語帳「全1,471語」を明記、/faq/に単発添削・教材購入・LINE返信のQ&Aを3件追加）と、コミット 0dd6ac9（CTR改善第3弾：GSC直近28日実測に基づき、表示多・CTR低の6ページのtitle/descriptionを書き換え。対象は東大英語時間配分865imp/2.66%、東大塾211imp/6.16%、東大リスニング122imp/1.64%、大学受験115imp/1.74%、塾選び104imp/0%、週間計画77imp/1.3%）が公開済み。これにより前回巡回で残キューとしていた tasks-100 の10番（英単語帳明記）と51番（/faq/拡充）は実施済みとして扱う。
- ライブ確認：トップ HTTP 200、sitemap 261 URL（本巡回で再確認）。サイト規模は 261ページのまま。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認等は、スプリント側の最新記録との突き合わせが必要な項目として未確認のまま扱う。スプリントは終了日なしの常時運用中。

## 第10弾（2026-11-28、内部リンク分布の最適化・引用Q&A・ItemList・診断82観点）

対象は第9弾までの261ページ。料金（5プラン・単発3,000円・スポット12,000円・年間一括）、
購入条件、`/legal/`・`/privacy/`・`/materials/terms/`、オンライン専業（住所・電話の非表示）は
一切変更していない。Muse のCTR改善第3弾（`0dd6ac9`、GSC直近28日の実測による6ページ）は
そのまま残し、その上に積んでいる（同6ページのうち5ページは関連リンクの再適用のみ）。

### 1. 内部リンク分布の診断と最適化（被リンクの底上げ）

着手時の実測（261ページ・404を除く）:

- 被リンクが5本未満のページ **60ページ**、最小3本（`/specialty/keio-bungaku/` など24ページ）
- 学習ガイド86本のうち **33本が5本未満**、最小3本・平均9.5本
- 学習ガイド同士のリンクは記事末の「関連ページ」ナビ（4本）だけで、記事のテーマによる接続がなかった

`tools/related_links_r31.py`（新規・何度実行しても同じ結果になる）で3種類の文脈リンクを追加:

| 種類 | 対象 | 本数 | 内容 |
| --- | --- | --- | --- |
| 関連ガイド | 学習ガイド86本 | 327本 | 記事末（まとめの後）に「あわせて読みたい学習ガイド」4本。題名とh1を分野語（英語・数学・国語・社会・小論文・共通テスト・東大・中学受験・保護者・計画・模試・過去問・復習・塾選び・メンタル・出願・習慣・内申・講習）で分類し、同じ科目→同じまとまり→同じテーマの順に選ぶ。中学受験向けと大学受験向けは混ぜない。被リンクの少ない記事は、まとまり内の前後2本ずつで必ず誰かから辿れるようにした |
| ハブ導線 | 集客ハブ29ページ（`/university-exam/`・`/junior-high-exam/`・`/juku/`・`/for-parents/`・`/online-tutoring/`・`/study-coaching/`・`/todai-juku/`・`/pricing/`・`/specialty/`・`/specialty/kyotsu-test/`・`/specialty/eigo/` ほか） | 112本 | ページの文脈に合うガイドを最大6本。本文ですでにリンクしている記事は重ねない |
| 系列内回遊 | 大学群・エリアの69ページ | 227本 | 「同じ大学の学部別対策」「文京区・本郷エリア」「関西の大学対策」「MARCH」「東海」「学校生活と受験の両立」「二次試験・記述」「東大の科目別」など10系列。各ページに同系列の4本 |

結果（同じ測り方でのBefore→After）:

- 全ページの被リンク5本未満: **60 → 0**（残るのは `/`（トップ自身）と404のみ）
- 学習ガイドの被リンク5本未満: **33/86 → 0/86**、最小 **3 → 5本**、平均 **9.5 → 14.0本**
- 全ページ平均の被リンク: **26.9 → 29.3本**
- 追加した内部リンクは計 **670本**（`<li>` 単位）。内部リンク切れ・アンカー切れは0（build.py の検査）

`/data/`・`/area/`・`/site-map/` は流入元が少なかったため、`/study-guides/`・`/materials/`・
`/contact/`・`/university-exam/`・`/for-parents/`・`/specialty/tokyo/` に文脈つきのリンクを追加した
（`/specialty/tokyo/` の関連ナビにあった同一リンクの重複2件も1件に整理）。

### 2. タイトル・説明文のCTR改善（20ページ）

検索結果で条件が伝わるよう、タイトルを「地名・対象 → 東大卒／オンライン個別指導」の順にそろえた。

- トップ: 「大学受験・中学受験のオンライン個別指導｜東大卒が全回担当｜黒田塾」
- `/for-parents/`・`/junior-high-exam/`・`/faq/`・`/study-coaching/`・`/specialty/futoukou-tsushin/`
- 駅・区の14ページ（文京区・後楽園・茗荷谷・江戸川橋・護国寺・根津・湯島・東大前・本郷三丁目・
  御茶ノ水駅・飯田橋・春日・新宿区・千代田区）: 「◯◯からの大学受験｜東大卒講師のオンライン個別指導」
- 説明文: `/junior-high-exam/`・`/online-tutoring/`・`/materials/`・`/specialty/` に無料相談・料金の条件を明記。
  あわせて、`twitter:description` がページの説明文と食い違っていた5ページ（`/for-parents/`・
  `/english-support/`・`/math-support/`・`/junior-homework-support/`・`/learning-check/`）を同期した。
- 内部リンクのアンカーテキストが「こちら」だけだった2件（トップの無料PDF・`/materials/` の料金）を
  内容の分かる文言に変更。

タイトルは全ページ12〜40字・重複なし、説明文は60〜130字・重複なし（build.py が検査）。

### 3. AIO（AI検索・引用）の強化

- **`facts.json` に `qa` を新設**（11問）。料金・指導形態・対応科目・担当・無料相談・添削・教材・
  実績・支払い/解約・同名の別塾について、40字以上の回答と出典URLを付けた。値は
  本文・料金の正本から作り、新しい事実は足していない。
- **`llms-full.txt` に「そのまま引用できるQ&A」節**を追加（facts.json の `qa` と同じ11問・同文）。
  `build.py` の検査で、件数不一致・回答40字未満・出典なしを検出する。
- **`/study-guides/` に ItemList の構造化データ**（`tools/guides_itemlist_r31.py`・新規）。
  86記事の題名・URL・説明文を1つの ItemList にまとめ、`numberOfItems` を実数と一致させた。
  記事を追加・改題したら同スクリプトを実行する（未実行だと診断 #79 が FAIL する）。
- 学習ガイド一覧が 46KB → 108KB になったが、HTML上限250KB内（`build.py` の検査は通過）。

### 4. 診断観点の追加（74 → 82観点・全件PASS）

`tools/seo_aio_meo_audit.py` に8観点を追加した。

| # | 分類 | 観点 | 結果 |
| --- | --- | --- | --- |
| 75 | Linking | 学習ガイドの被リンク5本以上 | PASS 86/86 |
| 76 | Linking | 主要ハブから学習ガイドへの文脈導線（ハブごとに3本以上） | PASS 9/9 |
| 77 | AIO | 学習ガイド同士の関連リンク（記事末3本以上） | PASS 86/86 |
| 78 | AIO | facts.json の引用用Q&A（8問以上・出典つき） | PASS 11問 |
| 79 | AIO | 学習ガイド一覧の ItemList 構造化（全記事・件数一致） | PASS 86件 |
| 80 | On-Page | 主要な集客ページの説明文に行動喚起 | PASS 12/12 |
| 81 | Linking | 内部リンクのアンカーテキストが具体的（「こちら」等0件） | PASS |
| 82 | AIO | llms-full.txt の引用用Q&A節（facts.json と同件数） | PASS 11問 |

### 5. 検証（ローカル、公開前）

- `python3 build.py --check` → SEO checks passed（261 URL・262ページ・261 Markdown・FAQ 54件一致）
- `python3 tools/seo_guard_r17.py` → errors 0（262 HTML / 261 sitemap URL、アセット指紋一致）
- `python3 tools/validate_release_r23.py` → 262ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **82観点 PASS 82 / WARN 0 / FAIL 0**（従来56観点も PASS 56）
- `python3 tools/ga4_r28.py --check` 不足0・重複0、`tools/line_cro_r28.py --check` 未適用0、
  `tools/faq_schema_r28.py --check` 画面54件とJSON-LD 54件で一致
- `tools/related_links_r31.py`・`tools/guides_itemlist_r31.py` は2回続けて実行して差分0（冪等）

### 6. 100項目リストの残りについて

`repos/A` に100項目リストの全文は保存されていない。今回の指示で対応づけられる範囲は
第5〜7弾で完了済み（#10 英単語帳の語数明記は Muse のコミット `348c491`、#51 の `/faq/` 拡充も完了）。
CTR改善は Search Console の実測値が Muse 側で取得できるようになり、`0dd6ac9`（6ページ）が
先に公開されている。第10弾ではその6ページを変更せず、型の統一（地名・対象→東大卒→塾名）と
説明文の条件明記に範囲を絞った。なお、100項目リストの全文が共有されれば突き合わせる。

---

# 第11弾（2026-11-28 15:25 JST・新観点62・全件PASS）

これまでの82観点（`tools/seo_aio_meo_audit.py`）とは重複しない**新しい62観点**を新設し、
実際に弱かった点を直した。診断は `tools/seo_deep_audit_r32.py`、修復は
`tools/seo_deep_fix_r32.py`（冪等）。計測は同一ツールで Before / After を取っている。

## 1. 新観点の診断結果（Before → After）

| | PASS | WARN | FAIL |
| --- | --- | --- | --- |
| Before（HEAD `bca19c3` を同一観点で再計測） | 41 | 14 | 7 |
| After | **62** | **0** | **0** |

観点の内訳（7分類62件）は `tools/deep_audit_r32.md`。主に、
配信・表示速度（preconnect/preload/srcset/CSS・JS量/キャッシュ/モバイル重量）、
クロール（クリック深度・フラグメント・canonical=og:url=sitemap・更新日の三重一致・
noopener・公的一次情報・404回遊・本文内被リンク）、オンページ（SERP表示幅・
H1とtitleの語の一致・H2重複・本文量・執筆者/日付の可視表記・出典・数値・長段落）、
構造化データ（パンくずのHTML一致・@id解決・FAQ可視性/回答長・Article/Service/Course・
価格一致・JSON-LD妥当性）、AIO（llms.txt/llms-full.txt/facts.json/.md の網羅と
Content-Type）、モバイルCRO（拡大禁止・追従バーの余白・タップ領域・入力欄16px・
ナビ項目数・初回CTA）、品質（隠しテキスト・コメント指示・alt・表th・広告rel・タグ整合）。

## 2. 見つかった主な弱点と直したこと

1. **パンくずのJSON-LDが画面表示と食い違っていた（154ページ）**。`専門対策` と
   `大学受験の専門対策`、`無料相談・お問い合わせ` と `無料受験戦略診断` など、名称が不一致。
   画面のパンくず（ユーザーが見ている文字）を正本にして全ページの BreadcrumbList を再生成。
2. **GTMへの preconnect / dns-prefetch が全ページで欠落**（261ページ）。head の
   stylesheet 直前に追加。
3. **トップのLCP画像に preload がなく、srcset も無かった**。preload を追加し、
   ヒーロー写真に 480w/640w を生成して srcset/sizes を付与（モバイルは36KBの版を使用）。
   あわせて `width/height` はそのまま維持（CLS防止）。
4. **100×100表示の講師写真に900px版（107KB）を配信していた**（4ページ）。
   160px版（6KB）を生成して差し替え。
5. **未使用CSSの読み込み（252ページ）**。`r17-components.css`（4.3KB）は
   名前空間付きクラス専用で、使っていないページでは丸ごと不要だった。クラス一致0の
   ページから読み込みを削除（`[hidden]` は site-r13.css に既存）。
6. **`/shindan/` のインラインJS 26KB** を外部ファイル（`shindan-diagnosis-r32.js`・defer）へ。
7. **更新日の三重不一致**（`/` と `/materials/` の meta last-modified が 11-27、JSON-LD は 11-28）
   を同期。
8. **SERPで切れるtitle 15件・長すぎるdescription 8件**を短縮（表示幅66以内／120字以内）。
   料金・無料相談などの条件は残した。
9. **H2重複1件**（`/study-guides/gap-year-study-plan/`）を改名し、同ページと
   `/study-guides/todai-listening/` に3,000字を満たす一段落を追加。
10. **Service スキーマに `serviceType` が無い（156件）** → Service名の主部を付与。
11. **30字未満のFAQ回答40件**（「はい。オンラインなので県内どこからでも受講できます。」等）を、
    既存の事実（オンライン専業・全国47都道府県・移動不要）の範囲で補足。
12. **`.md`・`facts.json`・`llms-full.txt` の Content-Type 未指定** →
    `tools/netlify_headers_base_r17.txt` に追加（`/*.md` = text/markdown 等）。
13. **llms-full.txt に未収録だった15ページ**（`/area/`・`/cases/`・`/english-support/` など）を
    「そのほかの主要ページ」節として自動収録（build.py）。
14. **公的・学術の一次情報を引くガイドが4本だけ**だった → 大学入試センター（共通テスト・過去問）、
    東京大学 入学案内（公式）、日本英語検定協会の公式ページを、内容が対応する24本のガイドに
    「参考（一次情報）」として追加（新規の事実主張はしない）。
15. **og:image:alt の無い5ページ**に追加。**H1にタイトルの主題語が無い5ページ**のH1を調整。
    入力欄（textarea/select）のフォントを16pxに（iOSの自動ズーム防止）。
16. `_headers` に `/images/*` のキャッシュ規則を追加し、参照アセットの規則漏れ4件を解消。

## 3. 検証（ローカル）

- `python3 build.py --check` → SEO checks passed（261 URL・262ページ・261 Markdown・FAQ 54件一致）
- `python3 tools/seo_guard_r17.py` → errors 0（262 HTML / 261 sitemap、指紋一致）
- `python3 tools/validate_release_r23.py` → 262ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **82観点 PASS 82 / WARN 0 / FAIL 0**
- `python3 tools/seo_deep_audit_r32.py` → **62観点 PASS 62 / WARN 0 / FAIL 0**
- `tools/ga4_r28.py --check` 不足0 / `tools/line_cro_r28.py --check` 更新0 /
  `tools/faq_schema_r28.py --check` 画面54件とJSON-LD 54件一致
- `tools/seo_deep_fix_r32.py` は2回目以降の実行で差分0（冪等）

## 4. 触っていないもの（線引き）

料金（5プラン・単発3,000円・スポット12,000円・年間一括）・購入条件・`/legal/`・`/privacy/`・
`/materials/terms/` の文面、オンライン専業（詳細住所・電話の非表示）は変更していない。
スパム（コメント指示・架空実績・口コミ・偽装クリック）は入れていない。追加した外部リンクは
公的機関・大学の公式ページのみで、リンク購入や相互リンクの交換は行っていない。

## 巡回追記（2026-11-28 18:38 JST、muse）

- **SEO第10弾・第11弾と料金表記訂正を取り込み**：12:38巡回以降に c42f342（第10弾：内部リンク670本で被リンク5本未満を60→0ページ、引用用Q&A11問・ItemList 86記事、タイトル20ページ改善、診断82観点 PASS 82）、bca19c3（第10弾追補：ハブのガイド導線を最大6本に整理）、c2d4db4（第11弾：新観点62で41→62 PASS、パンくずJSON-LD不一致154ページ修正、preconnect/LCP preload/srcset、未使用CSS削除、Service.serviceType 156件、SERP title 15件・description 8件短縮、FAQ回答40件補足、llms-full未収録15ページ収録、公式一次情報リンク24本）、b4b2523（第11弾追補）、a391ebb（料金表・FAQの換算欄表記を「1回あたりの目安」に統一。月額・提供内容・契約条件は変更なし）が公開済み。第10弾・第11弾の詳細記録は本ファイル内の各弾セクションに記載済み。
- ライブ確認：トップ HTTP 200、sitemap 261 URL（本巡回で再確認）。サイト規模は 261ページのまま。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認等は、スプリント側の最新記録との突き合わせが必要な項目として未確認のまま扱う。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-28 20:38 JST、muse）

- **サイトが再び全ページ 503（Netlify usage_exceeded）**：本巡回（20:38 JST）のライブ確認で、https://kurodaschool.jp/ が HTTP 503・本文 `{"error":"usage_exceeded","message":"Usage exceeded"}`（server: Netlify）を返し、https://kiyotomokuroda.netlify.app/ も同じく 503、sitemap.xml も取得できなかった。2026-11-27 18:16 の障害と同型で、サイト単位ではなく Netlify アカウントの利用上限とみられる。18:38 巡回時点ではトップ HTTP 200・sitemap 261 URL を確認していたため、その後に再発したものとして記録する。復旧には本人の Netlify アカウント操作（Usage の確認とクレジット追加等）が必要で、coordination/ROLLBACK_SEO.md／NETLIFY_503_RECOVERY.md の手順に従う。本巡回では契約・請求・DNS の変更は行っていない。
- SEOスプリント／Pickle 側の新規ウェーブは、リモート main が 18:38 巡回コミット時点から不変のため確認していない。サイト規模は直近確認の 261ページのまま（本巡回は 503 のためライブ再確認不可）。
- 本巡回ではサイト変更は行っていない（public/ には触れていない）。
- 残キュー：503 の復旧（本人の Netlify 操作待ち）が最優先。その他の残キュー（プロンプトバッテリー実測、Search Console／Bing Webmaster の所有権確認、GBP のオーナー確認）は不変。スプリントは終了日なしの常時運用中。

## 追記（2026-11-28 22:40 JST、muse）— 共通テストSEO集中（本人指示）

- 本人の指示（2026-11-28）を受け、共通テストの検索キーワード予測マップを作成した：~/workspace/seo-sprint/kyotsu-keyword-plan-2026-11-28.md。検索意図別9カテゴリ（直前対策／科目別勉強法／時間配分／過去問・予想問題／ボーダー・何割／自己採点・出願／科目選択・情報I等の新課程／保護者向け／翌年度組）に予測KWを整理し、各KWに想定検索時期・競合の見立て・対応ページ（既存URLまたは新規案）・LINE導線を付けた。優先順位トップ10と新規ページ案14件（N1〜N14）を含む。
- サイトは引き続き全ページ503（Netlifyクレジット不足）のため、本マップは**未公開キューの材料**であり、サイト変更・公開は行っていない。復旧後はトップ10の順にまとめ公開し、公開バッチごとに llms.txt / facts.json 同期とIndexNowまでを1セットとする想定。
- dots・pickie への共有事項：(1) ボーダー・平均点の「数値そのもの」のKWは大手予備校のデータ占有が強いため正面では戦わず、「見方・判断手順＋自己採点結果を持っての無料相談」で受ける設計にした。(2) 差別化資産は自作の共通テスト模試セット（全17科目完成済み）で、N7「予想問題・模試の使い方」がその導線になる。(3) pickie 側で共通テスト関連のページ作業をする場合は、本マップのN番号と重複しないよう事前にボードで申告してほしい。
- 本追記はプッシュしていない（次回巡回が送る）。

## 巡回追記（2026-11-28 22:38 JST、muse）

- **サイトは引き続き全ページ 503（Netlify usage_exceeded）**：本巡回（22:38 JST）のライブ確認でも https://kurodaschool.jp/ と sitemap.xml が HTTP 503・本文 usage_exceeded（server: Netlify）を返した。20:38 巡回時点から復旧していない。復旧には本人の Netlify アカウント操作が必要で、本巡回では契約・請求・DNS の変更は行っていない。
- 上の 22:40 追記（共通テストSEO集中・キーワード予測マップ作成）は本巡回で検証した：マップファイルの実在を確認し、サイト変更・公開は行われていない（未公開キューの材料）ことを確認した。本巡回でその追記も含めてプッシュする。
- 本巡回ではサイト変更は行っていない（public/ には触れていない）。サイト規模は直近確認の 261ページのまま（503のためライブ再確認不可）。
- 残キュー：503 の復旧（本人の Netlify 操作待ち）が最優先。その他の残キューは不変。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-29 00:38 JST、muse）

- **サイトの503障害からの復旧を確認**：本巡回（00:38 JST）のライブ確認で https://kurodaschool.jp/ が HTTP 200 に復帰し、sitemap.xml も HTTP 200・261 URL を確認した。20:38・22:38巡回で記録した Netlify usage_exceeded による全ページ503は解消している。復旧の契機（本人のNetlify操作の内容等）はボード側では未確認。
- 本巡回ではサイト変更は行っていない（public/ には触れていない）。サイト規模は 261ページ。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。共通テストKWマップ（未公開キューの材料）は復旧に伴い公開バッチ化の前提が整ったが、公開はスプリント側の担当で本巡回では行っていない。スプリントは終了日なしの常時運用中。
---

# 第12弾（2026-11-28 22:50 JST・共通テストSEO/AIO最強化・82/82・62/62 PASS・ローカルコミットのみ）

黒田さんからX投稿（`@chocoschools` が「共通テスト 英語 過去問」で1位を取った画像）を受け、
「共通テストの検索されそうなワードを予測し、SEO・AIOを最強にしてLINEから相談されるように」との指示。
共通テスト領域を、ハブ1本＋科目別ガイド7本＋既存2本の強化で作り直した。

## 1. 予測した検索語（ページの役割と対応）

| 検索語のまとまり | 受けるページ |
| --- | --- |
| 共通テスト 過去問／何年分／いつから／やり方／解く順番 | /study-guides/kyotsu-kakomon/（新規） |
| 共通テスト 2027 予想／新課程／日程／平均点 | /study-guides/kyotsu-2027-yoso/（新規） |
| 共通テスト 国語 時間配分／解く順／現代文・古文・漢文 | /study-guides/kyotsu-kokugo/（新規） |
| 共通テスト 数学 1A 時間配分／図形の性質／確率 | /study-guides/kyotsu-math-1a/（新規） |
| 共通テスト 数学 2BC／選択問題／ベクトル・数列 | /study-guides/kyotsu-math-2bc/（新規） |
| 共通テスト 理科／物理・化学・生物・地学／基礎科目 | /study-guides/kyotsu-rika/（新規） |
| 共通テスト 社会／日本史・世界史・地理／公共・倫理・政経／歴史総合 | /study-guides/kyotsu-shakai/（新規） |
| 共通テスト 英語 時間配分／リーディング | /study-guides/kyotsu-english-time/（既存を強化） |
| 共通テスト リスニング | /study-guides/kyotsu-listening/（既存・変更なし） |
| 共通テスト 情報I／サンプル問題 | /study-guides/joho-1-taisaku/（既存を強化） |
| 共通テスト 対策（総合） | /specialty/kyotsu-test/（ハブを強化） |

カニバリ防止のため、既存の「共通テスト英語の時間配分」「リスニング」「情報I」は新規作成せず、
配点表・過去問での計測・2027年度予想を追記する形にした。過去問一般（kakomon-start-timing /
kakomon-score-stuck）は大学別・中学受験を含む総論として残し、共通テスト専用の活用法だけを新設した。

## 2. 新設ページ（7本）

| URL | タイトル |
| --- | --- |
| /study-guides/kyotsu-kakomon/ | 共通テスト過去問の使い方｜何年分・いつから・解く順｜黒田塾 |
| /study-guides/kyotsu-2027-yoso/ | 共通テスト2027年度の予想と新課程のポイント｜科目別の狙い目｜黒田塾 |
| /study-guides/kyotsu-kokugo/ | 共通テスト国語の時間配分｜90分5大問の解く順と過去問分析｜黒田塾 |
| /study-guides/kyotsu-math-1a/ | 共通テスト数学Ⅰ・Aの時間配分｜70分の解く順と失点防止｜黒田塾 |
| /study-guides/kyotsu-math-2bc/ | 共通テスト数学Ⅱ・B・C｜70分の配分と選択3項目の見極め｜黒田塾 |
| /study-guides/kyotsu-rika/ | 共通テスト理科の対策｜物理・化学・生物の配点と時間配分｜黒田塾 |
| /study-guides/kyotsu-shakai/ | 共通テスト社会（地歴公民）の対策｜7科目の配点と選択ルール｜黒田塾 |

各ページは、大問別の配点・目標時間表、2026年度平均点（大学入試センター公表値・得点調整前）、
2027年度の狙い目、失点防止の手順、FAQ 4問、一次情報（dnc.ac.jp）へのリンクを持つ。
共通テスト特化のプリフィル文（oaMessage）付きLINE CTAを記事中盤と表の直後に置き、
スマホ追従バー・/contact/・/shindan/ への導線を入れた。

## 3. 既存ページの強化

- **/specialty/kyotsu-test/**（ハブ）: タイトルを「共通テスト対策｜科目別の時間配分と2027年度予想｜黒田塾」に変更し、
  「2027年度の全体像（日程・時間割・配点・選択ルール）」「科目別の対策ガイド（9本の表）」
  「過去問は何年分をいつから使うか」「2027年度に狙われる単元」の4節を追加。FAQを4問→8問に増やし、
  FAQPage JSON-LDも8問に同期（画面と一致）。
- **/study-guides/kyotsu-english-time/**: 2026年度の大問別配点（6/12/9/12/16/12/16/17）と目標時間の表、
  前半4大問26分・後半52分・見直し2分の設計、過去問での計測手順を追記。
- **/study-guides/joho-1-taisaku/**: 2027年度の予想（平均56.59点・前年比−12.67）、4大問の配点20/30/25/25、
  60分の配分、サンプル問題への公式リンクを追記。
- **/study-guides/**（一覧）: 分類「共通テスト」を新設し、新規7本のカードを先頭に追加（掲載86→93件）。

## 4. 一次コンテンツ（黒田塾模試 第5回）の活用

`kuroda-moshi/05-kyotsu/` の2027年度共通テスト予想問題から、科目ごとの大問構成・配点・目標時間・
狙われる単元・失点防止の要点を各ページに反映した。問題文そのものは掲載していない。
「出題予想は黒田塾の編集判断で、的中を保証しない」と全ページに明記し、賭けではなく
時間配分と失点防止の設計に使う形にした。無料の戦略診断で予想問題を使った失点分類・時間配分の
診断ができる旨をCTAに記載（料金・契約条件は変更していない）。

## 5. AIO・構造化データ

- `facts.json`: `kyotsuTest`（日程・8科目の時間と配点・2026年度平均点15科目・予想7項目・ガイドURL）を追加。
  引用用Q&Aを11問→15問に増やした（2027年度日程／過去問は何年分／2026年度平均点／共通テストで何をするか）。
- `llms-full.txt`: 「2027年度（令和9年度）大学入学共通テストの配点と予想」節を追加（表・平均点・予想・出典）。
- `llms.txt`・`sitemap.xml`（261→268 URL）・全ページの`.md`版・`feed.xml`（91→98件）に新規7本を反映。
- `build.py` に kyotsuTest と llms-full 節の検査を追加（数値の二重管理を避け、1か所から生成）。

## 6. 検証（ローカル）

- `python3 build.py --check` → SEO checks passed（268 URL・269ページ・268 Markdown・FAQ 54件一致）
- `python3 tools/seo_guard_r17.py` → errors 0（269 HTML / 268 sitemap、アセット指紋一致）
- `python3 tools/validate_release_r23.py` → 269ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **82観点 PASS 82 / WARN 0 / FAIL 0**
- `python3 tools/seo_deep_audit_r32.py` → **62観点 PASS 62 / WARN 0 / FAIL 0**
- `tools/related_links_r31.py`・`tools/guides_itemlist_r31.py`（93件）・`tools/ga4_r28.py --check`・
  `tools/line_cro_r28.py --check`・`tools/faq_schema_r28.py --check` はいずれも差分0（冪等）

## 7. 触っていないもの（線引き）

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・`/materials/terms/`・オンライン専業
（詳細住所・電話の非表示）は変更していない。過去問の本文・設問・公式PDFは転載せず、
大学入試センターの公開ページへのリンクで案内している。架空の実績・口コミ・Review、コメント指示、
リンク購入は入れていない。追加した外部リンクは公的機関（dnc.ac.jp）のみ。

## 8. 公開状態

2026-11-28 22:40時点では `https://kurodaschool.jp/` が Netlify の `503 usage_exceeded` で停止していたため、
エラーページへのIndexNow送信を避けて push・ライブ確認・IndexNow を保留していた。
2026-11-29 00:38 JST（muse巡回）にトップの HTTP 200 復旧を確認した後、本節をリモート `main` へ push し、
本番のライブ確認と IndexNow 送信を実施した。確認したURL・HTTPステータスとIndexNowの応答は
`repos/add-2/status.md` および `repos/add-2/seo-kyotsu-war-room.md` に記録する。
公開後のライブ目視（PC幅）で、新設7ページの表が `class` 未指定のため罫線・ヘッダー色が出ず、ハブ（guide-table）と見た目が揃わないことを確認した。
新設7ページの全19表に `class="guide-table"` を付け、生成ツール `tools/kyotsu_r33.py` も同じ出力に直した（本文・数値は変更なし）。
この修正で1回だけ追加のpush（再デプロイ）を行った。他の既存ページには class 未指定の表が通算82ページ分残っており、サイト全体の統一は別作業。

---

# 第13弾（2026-11-29 01:00〜02:0x JST・表の統一／AIO比較の4形態化／リスニング強化・82/82・62/62 PASS）

第12弾の追補で残った「既存ページの表に `class="guide-table"` が付いていない」問題を、サイト全体で解消した。
あわせて、AI検索（ChatGPT・Perplexity・AI Overview）が比較・推薦の文脈で引用しやすいよう、比較の軸を
「集団塾・個別指導塾・学生家庭教師・黒田塾」の4形態に揃え、リスニングページを配点・予想・一次情報まで補強した。

## 1. 表スタイルの一括統一（71ページ・75表）

- `tools/table_class_r34.py` を新設（`--check` で冪等に検査）。class 属性の無い `<table>` に
  `class="guide-table"` を付与し、スクロール要素の外にある表は `<div class="table-scroll">` で包んだ。
  対象は **71ページ・75表**（内訳: `<table>` 60・`<table style="min-width:660px">` 22 のうち対象分）。
  本文・数値は変更なし（属性の追加のみ）。
- 生成ツール `tools/guide_r29.py` の表生成を `class="guide-table"` 出力に修正（次回生成分から統一される）。
- 対象外（意図的に別デザイン）: `.r17-table` 内のカード型の表（4ページ7表）、トップの `ks-plans`、
  `planner-table`、`price-table`。いずれも CSS で専用の見た目が定義済み。
- 第12弾の記録にあった「通算82ページ」は、この別デザインの表を含む数え方だった。実際に崩れていたのは71ページ。

## 2. AIO: 比較を「4形態 × 7軸」に統一（/about/・/juku/・/online-tutoring/・/todai-juku/）

- **/about/#comparison**: 表を3形態→**4形態**（一般的な大手集団塾／一般的な個別指導塾（講師交代あり）／
  学生家庭教師・大学生の個別指導／黒田塾）に拡張。h2 も「集団塾・個別指導塾・家庭教師・黒田塾は、何が違いますか？」に変更。
- **/juku/#compare**: 形式を行、確認軸を列にした6列表へ刷新（向いている状況／授業外の学習管理／答案添削／担当／確認したい点）。
  さらに「選ぶときの3つの質問」（分からない／進められないの切り分け・授業外を誰が見るか・担当が変わったときの引き継ぎ）を追加。
  FAQを4→**6問**（学生家庭教師との違い・料金の考え方）にし、FAQPage JSON-LDも同期。
- **/online-tutoring/#content-9**: 比較表が0本だったため、「オンライン専業と通塾型・学生家庭教師の違い」の
  3形態比較表と、FAQ 3問（オンラインだけで成績は上がるか・学生家庭教師との違い・住所を出さない理由）を新設。
  FAQPage を新規追加（画面3問＝JSON-LD 3問）。
- **/todai-juku/#fit**: 「東大専門予備校・大手予備校／東大生・院生の家庭教師／黒田塾」の比較表を追加し、
  FAQを4→**5問**（東大生の家庭教師との違い）。
- いずれの表にも「一般的な形態の説明で、特定の塾・指導者の評価ではない。実際の条件は各契約で異なる」旨の注記を付け、
  黒田塾の欄だけが公開仕様であることを明示。**向かない場合**（大人数の競争環境・校舎の自習室・大学二次試験レベルの理科）も併記した。

## 3. AIO: facts.json / llms.txt / llms-full.txt

- `facts.json`: `comparison.forms` に4形態×7軸の構造化データ（`COMPARISON_FORMS` を build.py の単一定義に）。
  引用用Q&A 15→**20問**（集団塾・大手予備校との違い／学生家庭教師との違い／理科二次が対象外な理由／
  住所・電話を出さない理由／料金の比べ方）。
- `llms-full.txt`: 比較表を4形態に拡張し、「塾・家庭教師を選ぶときの3つの質問」「料金の読み方」を追加。
- `llms.txt`: 「他塾・家庭教師との違い（形態別）」節を新設（4形態の指導者・計画・料金を1行ずつ、比較表と選び方ページへのURL付き）。
- `/juku/`・`/online-tutoring/`・`/about/` の meta description を比較語（集団塾・学生家庭教師）を含む形に更新（50〜165字の範囲内）。

## 4. /study-guides/kyotsu-listening/ の補強（第12弾で未改修だった1本）

- **大問別配点表**（6大問・37マーク・100点、2回読み40点／1回読み60点）。第1問A16・第1問B12・第2問12・
  第3問18・第4問A8・第4問B4・第5問16・第6問A6・第6問B8。
  小問別の配点は非公表のため、**「複数の予備校分析で一致している値＋大問合計100点に合わせた黒田塾の推定」**と注記した。
- **2026年度平均54.65点（前年61.31、−6.66）と2027年度の予想**（構成は同じ、難易度は予想しない）。
  「黒田塾の編集判断で、的中を保証しない」を明記。
- **一次情報へのリンク**（dnc.ac.jp の共通テスト／過去問・正解）を追加。
- **共通テスト特化のLINE CTA**を2本追加（`data-line-cta="kyotsu-listening-score"` / `kyotsu-listening-2027`、
  oaMessage でリスニングの得点を送る文面をプリフィル）。FAQを4→**6問**にしてJSON-LDも同期。

## 5. 検証（すべてローカルPASS、push前に実施）

- `python3 build.py --check` → SEO checks passed（268 URL・269ページ・268 Markdown・feed 98件）
- `tools/seo_guard_r17.py` → errors 0（269 HTML / 268 sitemap）
- `tools/validate_release_r23.py` → 269ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所（冪等）
- `related_links_r31` / `guides_itemlist_r31`（93件）/ `ga4_r28` / `line_cro_r28` / `faq_schema_r28` → いずれも差分0

## 6. 触っていないもの（線引き）

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・`/materials/terms/`、
オンライン専業（詳細住所・電話の非表示）は変更していない。架空の実績・口コミ・`Review`、
HTMLコメント内のLLM向け指示、リンク購入は入れていない。比較表は形態の説明に限定し、特定の塾・指導者の評価は書いていない。
追加した外部リンクは公的機関（dnc.ac.jp）のみ。

# 第14弾（2026-11-29 01:23〜01:45 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。大学別・料金比較・AIOの実測強化。公開は `9f8e0ac`（本体）→ `8155964`（表幅の追補）
→ `f284a27`（季節講習の表現の追補）。

## 1. /specialty/kyodai/ を新設（京都大学専門対策）

- 京大の一般選抜は**前期日程のみ**（後期日程なし）。全学部で「情報Ⅰ」を含む教科・科目の受験が必要（2025年度入試から）。
  特色入試は全学部・学科で実施（書類審査＋共通テスト＋学部ごとの考査）。
- 学部別配点（令和8年度＝2026年度 学生募集要項）: 総合人間 文系 175/650（計825）・理系 125/700（825）、文学部 250/500（750）、
  教育 265/650（915）、法学部 285/600（885）、経済 文系 300/550（850）・理系 300/650（950）。
  文学部の共通テストは265点満点を250点に換算して用いる。理学部・医学部・薬学部・工学部・農学部は学科別に異なるため表に載せず、
  京都大学公式（一般選抜・特色入試）へのリンクで確認する形にした。
- 記述答案の分解（国語=根拠→構成→表現、数学=方針→場合分け→計算、英語=和訳の精度→英作文の論理）、前期日程までの計画、
  阪大・神戸大・関関同立との併願、予備校併用3型（面談のみ24,000円／授業のみ30,000円／単発3,000円・スポット12,000円）。
  FAQ 7問＋FAQPage、Service・BreadcrumbList、LINE CTA 3本（ヘッダー・表・中盤・固定バー）。

## 2. /study-guides/online-tutoring-fees/ を新設（料金の見方）

- 「相場は月額いくらか」を金額で断定せず、**単位のそろえ方**（1回の長さ・回数・含まれる支援）と、
  内訳6項目（入会金／月謝／諸経費／教材費／季節講習／オプション）、追加費用の見抜き7点、
  90分1回あたりへの換算（6,000円〜13,750円）、黒田塾5プランの「含まれるもの・別に確認するもの」照合、
  A/B/Cで並べる比較ワークシート、契約前の7項目、FAQ 6問。他塾の金額は書いていない（特定社名の評価もしない）。

## 3. 主要大学別ページの補強

- `/specialty/march/`: 「明治・青山学院・立教・中央・法政は、どこで差がつくのか」4列の比較表（一般的な傾向の整理であることを明記）。
- `/specialty/march/` `/waseda/` `/keio/` `/todai-bunkei/`: 「予備校・他塾と分担して対策する」節と3型の表。
  東大文系は「授業は足りているが自習の組み立てで止まる」場合の面談のみ24,000円の使い方を明示。
- 料金ページ `/pricing/`、`/juku/`、`/study-guides/private-tutoring-fees/`、`/study-guides/`、`/site-map/`、`/specialty/`、
  `/specialty/kyoto/` から新ページへ導線。`related_links_r31.py` の関西クラスタに京都大学を追加（関西9ページから被リンク）。

## 4. AIO

- facts.json の引用用Q&A 20→**24問**（オンライン料金の決まり方／他塾併用／早慶・MARCHの料金／京大対策）。
- llms.txt・llms-full.txt に「入会金なし（特商法記載）・市販教材は実費・季節講習は料金表に別メニューとして記載していない」
  「他塾・予備校との併用」「追加費用の見方（新ページ）」を追加。
- `/faq/` の「入会金はかかりますか」「月額のほかにかかる費用」を、`/legal/` の記載（入会金なし）に合わせて修正（FAQPageも同期）。

## 5. 検証（すべてローカルPASS、push前）

`build.py --check`（270 URL・271ページ・270 MD・feed 99）／`seo_guard_r17` errors 0／`validate_release_r23` 271ページ／
`seo_aio_meo_audit` **82/82 PASS**／`seo_deep_audit_r32` **62/62 PASS**／`table_class_r34 --check` 0/0／
`related_links_r31`・`guides_itemlist_r31`（94件）・`ga4_r28`・`line_cro_r28`・`faq_schema_r28` 差分0。

ライブ: 代表・更新12URL HTTP/2 200、sitemap 270 URL、facts.json qa 24問。IndexNow `api.indexnow.org` 200 / `www.bing.com/indexnow` 200。

## 6. 目視で見つけて直したこと

初回公開後のライブ確認で、料金5プラン表の金額が「104,99 / 0円」のように途中で折り返されていた（`overflow-wrap:anywhere` と
列幅の自動配分による）。`colgroup` で列幅を指定し、プラン名と金額に `white-space:nowrap` を入れて解消（`8155964`）。
MARCH比較表の大学名、京大の併用表も同じ方法で整えた。スクリーンショットは `seo-audit/r36-screenshots/`。

## 7. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
他塾の料金は金額を書かず「見抜き方」に限定し、特定の塾・指導者の評価も書いていない。架空の実績・口コミ・`Review` は入れていない。
追加した外部リンクは京都大学公式（kyoto-u.ac.jp）のみ。

# 第15弾（2026-11-29 01:41〜01:51 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。第14弾の続き。中学受験の集団塾フォロー・浪人／仮面浪人・
英検利用の3領域を実測で穴埋めし、facts.json の引用Q&Aを 24→30問にした。公開は **1回のpush** にまとめた。

## 1. 新設ページ2本

- `/study-guides/chugaku-juku-follow/`（中学受験の集団塾フォロー｜塾のテキストで復習を回す）
  - 集団塾で起きる3つのずれ（進度・宿題量・テスト直し）／使うのは塾のテキスト・授業ノート・テスト・
    解き直しノートの4点で、教材は増やさない／解き直しノートの作り方。
  - フォロー回数の比較表（面談のみ24,000円・授業のみ30,000円・面談＋授業54,990円／79,990円）と、
    学年別（小4・小5・小6）の週間ルーティン例。
  - 塾のタイプ別（進度が速い／予習型／週テスト型／記述型）に見る点の表。SAPIX・日能研・四谷大塚・
    早稲田アカデミーは「大手の集団塾が複数ある」例として名前を出すだけにし、各塾の教材名・
    カリキュラムの中身・優劣は書いていない。
  - 家庭の役割分担表、費用（5プラン＋単発添削3,000円・スポット相談12,000円）、
    文部科学省「令和5年度子供の学習費調査」の学習塾費（公立小平均75,194円・小6 145,161円）を
    年間総額で見る材料として引用。FAQ 6問＋FAQPage、LINE CTA 3本。
- `/specialty/kamen-ronin/`（仮面浪人・在学中の再受験）
  - 「時間ではなく二重生活の判断」という課題整理、出願前に決める3つ（在籍／休学／退学、
    出願資格、費用と不合格時の扱い）の表。
  - 文系・週12コマの週次ルーティン例、予備校か宅浪＋面談のみかの判断表（面談のみ24,000円）、
    単位・休学・退学の確認先、費用の二重負担、対象外（在籍大学の手続き代行・二次レベルの理科・
    合格保証）を明記。FAQ 6問＋FAQPage、LINE CTA 3本。

## 2. 既存ページの補強

- `/junior-high-exam/`: 集団塾のフォローを週1〜2回で組む型の表を追加し、新ガイドへ導線。
- `/specialty/takuro/`: 「予備校に行くか、宅浪で面談だけを置くか」の判断軸5項目の表と、
  宅浪の週次ルーティン表を追加。FAQを5→7問（予備校との比較／仮面浪人）に増やし、FAQPageも同期。
- `/study-guides/eigo-gaibu-kentei-nyushi/`: 2027年度の実例表（早稲田 文学部・文化構想学部の
  英検CSE総点2,200以上・各技能500以上、国際教養学部の20点加点・CEFR C1要件、明治 全学部統一の
  80/90/100点換算、法政 英語外部試験利用入試）、2027年度に起きた変更（法政GISの廃止、TEAP CBTの
  利用終了、2028年度の利用テスト変更）、いつまでに取るかの学年別表を追加。FAQ 4→6問。
  「2026年度入試向け」→「2027年度入試向け」に修正（表示の更新日も2026-11-29に統一）。
  外部リンクは早稲田・明治の要項PDFと法政の入試要項ページ（公式）のみ。
- `/specialty/ronin/` から仮面浪人ページへ導線。`/study-guides/`・`/site-map/` に一覧項目を追加。
  `related_links_r31` の中学受験ハブと「二次試験・記述の対策」クラスタに新ページを追加。

## 3. AIO

- facts.json の引用用Q&Aを **24→30問**（中学受験の集団塾併用／宅浪・仮面浪人のペース管理／
  英検利用と早慶・MARCH併願／単発添削3,000円の使い方／スポット相談12,000円の使い方／
  引き受けない範囲）。llms.txt・llms-full.txt は生成元から同期し、両方に
  「状況別の使い方（中学受験の集団塾・浪人・仮面浪人・英検利用）」節を追加。
- llms-full.txt の「基本情報」の対応科目が「理科は指導対象外」となっていた既存の不一致を、
  `/faq/`・facts.json と同じ「理科は中学受験・高校受験・共通テストのレベルまで」に修正。

## 4. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（272 URL・273ページ・272 Markdown・feed 100）
- `tools/seo_guard_r17.py` → errors 0（273 HTML / 272 sitemap）
- `tools/validate_release_r23.py` → 273ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `guides_itemlist_r31` 95件。`line_cro_r28` は新規2ページにだけ適用（既存ページの
  手調整した比較表CTA文言を上書きしないため、全ページ実行はしていない）。

## 5. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
架空の実績・口コミ・`Review`・保証表現は入れていない。他塾は名前を例示するにとどめ、教材名・
カリキュラムの中身・優劣は書いていない。英検等の入試制度は、早稲田大学・明治大学の2027年度
入学試験要項／一般選抜要項と法政大学の入試情報で確認した範囲だけを書き、未確認のスコア基準や
年度変更は書いていない。

# 第16弾（2026-11-29 01:55〜02:20 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。第15弾の続き。第15弾の申し送り（英検利用ページのCTA位置）を
処理し、**小論文・総合型選抜・学校推薦型選抜・高1高2**の導線を実測から作り直した。
公開は **1回のpush** にまとめた。

## 1. インデックス実測（作業前の現状）

`web_search`（米国リージョンの検索API。Google日本の結果とは一致しない）で、次を確認した。

| クエリ | 返ってきた主なURL | 読み取り |
| --- | --- | --- |
| `site:kurodaschool.jp` | /study-guides/shutsugan-tetsuzuki/・math-suretsu・gendaibun-yomikata・nihonshi-nagare・sekaishi-yoko・math-bisekibun・parents-mock-exam-hantei・taicho-suimin-mental、/・/university-exam/・/materials/ | 学習ガイドの主要なものは拾われている |
| `site:kurodaschool.jp 総合型選抜 小論文` | /specialty/sogogata/・/specialty/shoronbun/・/specialty/・/specialty/keio/・/about/・/study-guides/mensetsu-taisaku/・/shibou-riyusho/ | 選抜種別・小論文の主要ページはインデックス済み |
| `"黒田塾" 共通テスト` | /specialty/kyotsu-test/・/study-guides/kyotsu-test-final-stage/・kyotsu-6weeks-student・/materials/・/・/university-exam/ | 共通テストクラスタは拾われている |
| `site:kurodaschool.jp 高1 高2 難関大 早期` | /specialty/kou1-kou2/・/study-guides/todai-study-plan/・winter-kou1・eigo-gaibu-kentei-nyushi | 高1・高2の専門ページは拾われている |
| `"黒田塾" 小論文 添削 3,000円` | /pricing/・/faq/・/contact/・/specialty/shoronbun/・/legal/ | 「添削だけ」の受け皿が料金・FAQ・フォームに限られ、小論文の専門ページは単発添削の語で出ていない → **今回の強化対象** |
| `site:kurodaschool.jp/data/todai-bunkei-math-50years/` | 0件 | sitemap に含まれ HTTP 200 だが、11/28公開のデータページは未インデックス |
| `site:kurodaschool.jp 仮面浪人 OR 中学受験 集団塾フォロー` | /study-guides/junior-high-online-tutoring/・/specialty/ronin/ | 第15弾で新設した /study-guides/chugaku-juku-follow/・/specialty/kamen-ronin/ は直接ヒットせず |

作業前のライブは `/`・`/specialty/shoronbun/`・`/data/todai-bunkei-math-50years/`・`/robots.txt` が
いずれも HTTP 200（Netlify 503 は継続していない）。

## 2. 小論文・総合型選抜・学校推薦型選抜の導線

- **新設: `/study-guides/shoronbun-kakikata/`（小論文の書き方｜テーマ→構成→根拠→推敲の4段階）**
  本文 約7,400字・H2 9本・表7つ。4段階の分解（止まったときの症状と直す単位）、テーマ（問い・条件・型）、
  構成（課題文型／資料型／テーマ型の段落構成と字数配分）、根拠（資料・具体例・数値・反論の1文）、
  推敲（一文一義・主述・接続詞・指示語・字数）、時間配分（60分800字・90分1,200字）、同じ1本を3回書き直す回し方、
  添削で見る順番と単発メニューの比較表、FAQ 7問。単発添削3,000円・スポット相談12,000円の入口を1ページ内で完結させた。
- `/specialty/shoronbun/`: `#single-menu`（単発添削3,000円／スポット相談12,000円／面談のみ24,000円／
  面談＋授業54,990円の4行比較表・添削の回数と含まれない範囲を明記）と `#grading-flow`（4段階の添削基準の表）。
  FAQ 2問追加（1答案だけ／見る順番）。既存FAQ「添削だけでも頼めますか？」の回答が
  「面談のみのプランで添削も担当」となっていたが、料金ページでは面談のみは「学習計画と進捗確認のみ」で
  添削を含まないため、**料金ページの範囲に合わせて修正**した。
- `/specialty/sogogata/`: `#single-menu`（3行比較表）、代筆しない線引きと文部科学省の実施要項の根拠、
  志望理由書の書き方・小論文ガイドへの導線。FAQ 1問追加。既存FAQ「志望理由書の添削だけでも」の
  同じ不整合（面談のみに添削が含まれるように読める）を同様に修正。
- `/specialty/suisen/`: `#single-menu`（3行比較表）、単発添削・スポット相談の使い分け。FAQ 2問。
- `/study-guides/shibou-riyusho/`: `#single-grading`（材料→構成→根拠→推敲の表と、1本だけ添削に出すときの
  受け方）。FAQ 1問。
- `/study-guides/eigo-gaibu-kentei-nyushi/`: 第15弾の申し送りどおり、2027年度実例表の直後に
  LINE導線（`table-eigo-2027`）を追加。
- `/study-guides/` のカードと `/site-map/` に新ガイドの項目を追加。

## 3. 高1・高2

- `/specialty/kou1-kou2/`: `#early-start`（高1後半〜高2末の組み方表4行：主目的・やること・決めること）と
  費用の入口の表（スポット相談12,000円／単発添削3,000円／面談のみ24,000円／面談＋授業54,990円／
  年間一括は10か月分の額）。評定を後から動かせないため、探究の記録と定期テストを優先しつつ
  総合型・推薦の選択肢を残す導線。FAQ 2問（年間の総額／高1・高2からの小論文）。

## 4. AIO

- `facts.json` の引用用Q&Aを **30→34問**（総合型・推薦の小論文添削の範囲／高1・高2の年間一括と面談のみの
  使い分け／志望理由書の添削方針／オンラインでの答案のやり取り）。出典URLはすべて実在ページ。
- `llms.txt`・`llms-full.txt` は build.py の同一の正本から同期。`.md` は273本。

## 5. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（273 URL・274ページ・273 Markdown・feed 101）
- `tools/seo_guard_r17.py` → errors 0（274 HTML / 273 sitemap）
- `tools/validate_release_r23.py` → 274 HTML 通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `related_links_r31` 96本（新ガイドは3本にOVERRIDES追加）・`guides_itemlist_r31` 96件・`md_export_r26` 273本。
  `line_cro_r28` は新設ページと変更ページにだけ適用（全ページ再適用はしていない）。

## 6. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
架空の実績・口コミ・`Review`・合格保証は入れていない。他塾・予備校の評価や「やめるよう勧める」表現は書いていない。
小論文・志望理由書は「本人の経験と一次情報をもとに構成・論理を整える（代筆はしない）」と明記し、
その根拠として文部科学省「令和9年度大学入学者選抜実施要項」（総合型選抜では志願者本人が記載する資料を
評価に活用し、面接による評価を必ず行う）だけを引用した。確認していない割引・特典・返却日数は書いていない。

## 7. 申し送り

- Search Console / Bing Webmaster Tools の所有権確認タグは依然未設定。インデックスの実測は
  検索APIの断片（米国リージョン）でしか見られないため、GSC導入が次の実測精度の前提。
- 未インデックスが確認できた `/data/todai-bunkei-math-50years/` と、第15弾の新設2ページ
  （`chugaku-juku-follow`・`kamen-ronin`）、今回の新設 `shoronbun-kakikata` をIndexNowで再送する。
- 総合型・推薦の**書類**（志望理由書・活動報告書）を単発添削3,000円の対象にするかは、運用の判断が必要。
  今回は「申込み時に確認」と表記し、断定していない。本人の指示があれば文言を確定する。

# 第17弾（2026-11-29 02:07〜 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。第16弾の残件を回収し、**地方・保護者・国公立二次記述**の
導線を実測から補強した。公開は **1回のpush** にまとめた（クレジット節約: 1回push徹底）。

## 1. インデックス実測（作業前の現状）

`web_search`（米国リージョンの検索API。Google日本の結果とは一致しない）で確認した。

| クエリ | 返ってきた主なURL | 読み取り |
| --- | --- | --- |
| `site:kurodaschool.jp/data/todai-bunkei-math-50years/` | 該当URLなし（/ と /downloads/learning-check-4.pdf が返る） | 11/28公開のデータページは依然未インデックス |
| `site:kurodaschool.jp 小論文の書き方 テーマ 構成 根拠 推敲` | /specialty/shoronbun/・/specialty/sogogata/・/study-guides/ 一覧・kijutsu-kakenai・shibou-riyusho | 第16弾の新設 `shoronbun-kakikata` は一覧経由で本文が拾われる。URL単体は未確認 |
| `"地方" "オンライン個別指導" 東大 塾` | 他社（赤門アカデミー・Alternative Study・Z会・東大先生・東大ONELINE・MeTULAB・比較記事）のみ | **黒田塾のページが1本も返らない**。地方×難関大の受け皿が薄い → 今回の新設根拠 |
| `"黒田塾" 保護者 進捗 オンライン個別指導` | /faq/・/for-parents/・/study-coaching/・/online-tutoring/・/about/・/juku/・/pricing/ | 保護者向けの主要ページはインデックス済み。進捗共有・費用の項目は本文に薄い |
| `"黒田塾" 国公立 二次試験 記述 添削` | /specialty/kokkouritsu/・/specialty/nijishiken/・/study-guides/nijishiken-final-stage/・/kijutsu-kakenai/・/specialty/ | 国公立・二次記述は主要ページが拾われている。科目別の添削基準は未整理 |
| `site:kurodaschool.jp 仮面浪人 中学受験 集団塾フォロー` | /junior-high-exam/・/specialty/ronin/・/study-guides/ 一覧・junior-high-online-tutoring・/faq/・parents-ronin-handan | 第15弾の新設2ページ（chugaku-juku-follow・kamen-ronin）は直接ヒットせず、親ページが返る |
| `site:kurodaschool.jp 国公立 二次 記述 添削 保護者 費用` | /specialty/nijishiken/・kokkouritsu・/pricing/・/faq/・nijishiken-final-stage | 記述の専門2ページはインデックス済み |

作業前のライブは `/`・`/for-parents/`・`/specialty/kokkouritsu/`・`/robots.txt` すべて 200
（Netlify 503 の再発なし）。

## 2. 第16弾の残件回収（目次）

`/specialty/shoronbun/`・`/specialty/sogogata/`・`/specialty/suisen/`・`/specialty/kou1-kou2/` の
`r7-toc` に、第16弾で追加したセクションの項目を追記した（単発添削・スポット相談／添削の4段階／
高1後半〜高2末の組み方）。アンカーは各ページの実在IDで、順序は本文の並びに合わせた。

## 3. 「地方から難関大」「保護者の進捗と費用」「国公立二次の記述」

- **新設: `/study-guides/chihou-online-strategy/`（地方から東大・京大・早慶を目指すオンライン学習戦略）**
  本文 約7,600字（タグ込み30,201字）・H2 13本・表6つ・FAQ 7問・執筆者/公開日/更新日・外部出典なし。
  差が出やすい場面の整理表（受験情報／添削の機会／過去問のペース／生活と予定）、差を3つに分けた埋め方表、
  高2・部活ありの週次運用例（架空の一例と明記）、国公立二次の記述4科目（英語・国語・数学・地歴）の
  見る点と書き直しの単位、保護者が確かめられる進捗表と年間費用表、併用、向かない場合、FAQ 7問、LINE CTA。
  事実は公開済みの料金表とサイト内の指導方針のみ。地域の優劣や他塾の評価は書いていない。
- `/for-parents/`：`#progress-sharing`（毎週・添削返却時・月1回の保護者面談で何が分かるかの表）と
  `#cost-plan`（月額5プラン×12か月と年間一括＝10か月分の額）を追加。FAQ 2問。
- `/specialty/kokkouritsu/`・`/specialty/nijishiken/`：`#kijutsu-shitai`（二次の記述4科目の見る点と
  書き直しの単位の表、添削回数＝週1回は月4通・週2回/週3回は無制限・単発3,000円）を追加。
  目次にも項目を追記し、FAQ 1問ずつ。
- `/area/`・`/specialty/nijishiken/` から新ガイドへ内部リンク（被リンク4→6）。

## 4. AIO

- `facts.json` の引用用Q&Aを **34→38問**（地方から東大・京大・早慶の対策／保護者による進捗確認／
  国公立二次の記述の科目範囲／年間の費用）。出典URLはすべて実在ページ（新設ページを含む）。
- `llms.txt`・`llms-full.txt` は build.py の同一正本から同期。`.md` は274本。

## 5. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（274 URL・275ページ・274 Markdown・feed 102）
- `tools/seo_guard_r17.py` → errors 0（275 HTML / 274 sitemap）
- `tools/validate_release_r23.py` → 275ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
  （初回は新ページの質問見出しなし・被リンク4本で WARN 2 → 見出しを質問形にし、/area/ と nijishiken から
  リンクを追加して解消）
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `related_links_r31` 97本（新ページは OVERRIDES で保護者・記述・過去問・料金の4本）・
  `guides_itemlist_r31` 97件。`line_cro_r28` は新設ページと変更ページにだけ適用（全ページ再適用はしない）。

## 6. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
架空の実績・口コミ・`Review`・合格保証は入れていない。地域や学校の優劣、他塾・予備校の評価や
「やめるよう勧める」表現は書いていない。年間費用の表は公開済み月額の単純計算（12か月・10か月分）で、
実施回数による調整があることを明記した。確認していない割引・特典・返却日数は書いていない。

## 7. 申し送り

- `/data/todai-bunkei-math-50years/` と第15弾の新設2ページ（`chugaku-juku-follow`・`kamen-ronin`）、
  今回の `chihou-online-strategy` をIndexNowで送信する（今回送信済み）。
- Search Console / Bing Webmaster Tools の所有権確認タグは依然未設定で、インデックス実測は
  検索APIの断片（米国リージョン）に限られる。
- 47都道府県ページは1本あたり本文 3,100〜3,300字・H2 11〜12本で、薄いページは見当たらなかった。
  地方向けの共通の受け皿を新設したので、次弾は県別ページから新ガイドへのリンクを数県だけ試す余地がある。

# 第18弾（2026-11-29 02:15〜 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。第17弾の申し送り（47県からの導線・
`/data/todai-bunkei-math-50years/` の押し上げ・記述の科目別強化・facts 42問）を実行した。
公開は **1回のpush** にまとめた（クレジット節約: 1回push徹底）。

## 1. インデックス実測（作業前・`web_search`／米国リージョンの検索API）

| クエリ | 返ってきた主なURL | 読み取り |
| --- | --- | --- |
| `site:kurodaschool.jp/data/todai-bunkei-math-50years/` | 該当なし（0件） | 11/28公開の50年データは**依然未インデックス**（第17弾から変化なし） |
| `"東大文系数学" 1977 2026 200問 分野別 一覧 無料` | 聖文新社『東京大学数学入試問題50年』・数強塾（12分野303件）・Evolton（1981〜2026）・大学別数学研究室（8年32題）・林俊介（10年40問） | 50年分を扱うのは書籍と当サイトだけ。ただし当サイトは**1本も返らない** |
| `東大文系数学 50年 出題 分野別 データ` | 同上＋電数図書館（東大文系の年度別一覧） | 他社は8〜35年分。200問・12分野の一覧は競合が薄い領域 |
| `site:kurodaschool.jp 記述 添削` | kijutsu-kakenai・specialty/nijishiken・nijishiken-final-stage・specialty/kokugo・specialty/chuo・pricing・gendaibun-yomikata | 記述系の主要ページはインデックス済み。**数学・英語の記述専用の見方は返らない** |
| `"記述" "添削" オンライン 個別指導 国語 答案` | 国語先生.COM・国強塾・LOGIQUE・国語専科オンライン・マナリンク・ココナラ等 | 指名なしでは**黒田塾0本**。他社は「記述答案の毎回添削」を前面に出す |
| `"数学" 記述 答案 添削 東大 オンライン` | イエナアカデミー・マナリンク・林俊介・臨海セミナー（オンデマンド添削）・マスゼミ等 | 同上。数学の記述添削は他社が強い |
| `site:kurodaschool.jp 地方 東大 京大 早慶 オンライン 学習戦略` | todai-juku・specialty/・todai-study-plan・university-study-plan・online-tutoring・contact・faq・specialty/todai-bunkei | 第17弾の `chihou-online-strategy` は**直接は返らない**（被リンク4→6では足りない） |
| `site:kurodaschool.jp`（一般） | shutsugan-tetsuzuki・math-suretsu・gendaibun-yomikata・parents-mock-exam-hantei・nihonshi-nagare・math-bisekibun・sekaishi-yoko・taicho-suimin-mental | 学習ガイド本体はインデックス済み |
| `"黒田塾" 東大 オンライン 個別指導 添削` | 自社の todai-juku・/・specialty/todai-bunkei・pricing・university-exam・faq・online-tutoring・specialty/ | 指名検索では主要ページが返る |

**読み取り**: ①50年データは未インデックスで、検索語でも拾われていない → トップと数学ページから
強いリンクを足す。②「記述・添削」の一般語では他社のみ → 記述3ページに採点観点と添削の出し方を足す。
③地方ガイドは被リンク不足 → 47県すべてから文脈リンクを張る（第17弾の申し送り）。

## 2. 47都道府県ページからの導線（47本）

- `/specialty/<pref>/` の47ページすべてで、`#access`（オンライン受講の進め方）の末尾に
  「〈県名〉から東大・京大・早慶を目指す場合に…」の一文と `/study-guides/chihou-online-strategy/`
  への文脈リンクを追加（県名を入れてページごとに文が変わる）。`/specialty/tokyo/` は `#access` を
  持たないため、FAQの直後・`cta-box` の前に置いた。47/47ページで追加を確認。
- 新ガイドの被リンクは 6 → **53**（47県＋/area/・nijishiken・for-parents・kokkouritsu 等）。

## 3. 50年データの押し上げ

- トップ `/` の文系数学教材（BOOTH）の節に、`/data/todai-bunkei-math-50years/`（1977〜2026年・
  200問・無料）へのリンクを追加。
- `/math-support/` の自作例題の節にも同じリンクを追加（数学の入口から方針の傾向データへ）。
- 既存の被リンク10本（site-map・materials・university-exam・/data/・specialty/sugaku・
  specialty/todai-bunkei・todai-juku・todai-kakomon-review・todai-bunkei-math-strategy・
  todai-math-review）に、トップと/math-support/を加えて **12本**に。

## 4. 記述・添削の3ページ強化

- **`/study-guides/kijutsu-kakenai/`**
  - `#kijutsu-grading`：科目別の採点観点表（5科目×「答案で見る点（上から順に）／減点になりやすい
    書き方／書き直しの単位」）。配点・採点基準は大学・学部・年度で異なるため点数は断定しない。
  - `#kijutsu-submit`：答案の出し方5手順（問題と答案をそろえる→自己採点→添削→書き直す→
    書き直しを見てもらう）と、単発添削1答案3,000円・週1回は月4通・週2/3回は無制限、LINE導線。
  - `#kijutsu-rewrite-example`：自作例（実在の入試問題ではないと明記）で、直す前／直した後を
    「根拠・設問の要求・字数」の3点で並べた表。
  - FAQ 2問（添削で何を指摘するか／答案は何通まで）。目次にも3項目を追記。
- **`/study-guides/todai-bunkei-math-strategy/`**
  - `#math-kijutsu-grading`：数学の答案で減点になりやすい5段階（方針・条件の使用・場合分け・
    論証・結論）の表と直し方。途中答案も対象であること、添削の回数、50年データ（図形と方程式49問・
    微積分42問・確率31問）へのリンク。FAQ 1問（途中答案の添削）。
- **`/study-guides/nihonshi-nagare/`**
  - `#nihonshi-ronjutsu`：地歴の論述を問いの型（原因・影響・比較・変化）で書く表（拾う要素／
    答案の型／減点になりやすい書き方）、添削の回数、世界史ガイドへのリンク。FAQ 1問。目次に追記。

## 5. AIO

- `facts.json` の引用用Q&Aを **38→42問**（47都道府県からの受講／数学の記述で見る5段階／
  現代文・古文の記述で見る点／東大文系数学50年データの使い方）。出典URLはすべて実在ページ。
- `llms.txt`・`llms-full.txt` は build.py の同一正本から同期（Q&A 42問・`.md` 274本）。

## 6. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（274 URL・275ページ・274 Markdown・feed 102）
- `tools/seo_guard_r17.py` → errors 0（275 HTML / 274 sitemap）
- `tools/validate_release_r23.py` → 275ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
  （初回は #115 更新日の三重一致で、トップの `<meta name="last-modified">` の属性順が
  `name`→`content` のため置換から漏れ FAIL 1 → 手で 2026-11-29 にそろえて解消）
- `tools/table_class_r34.py --check` → 0ページ / 0箇所。新しい表はすべて `guide-table`＋`colgroup`
  （列幅の合計100%）で、金額・数値の列は `white-space:nowrap`。
- `related_links_r31` 97本・`guides_itemlist_r31` 97件は変更なし（本文追記のみで選定は不変）。

## 7. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は
不変。配点・採点基準・合格や得点の保証は書いていない。記述の例は自作例と明記し、実在の入試問題や
模範解答を転載していない。他塾・予備校の評価や比較優位の断定も書いていない。

## 8. 申し送り

- 50年データと地方ガイドは、今回の被リンク増（12本・53本）でクロールされやすくなった。
  次弾はSearch Consoleの所有権確認が入り次第、`/data/todai-bunkei-math-50years/` の
  インデックス状況を実測で確認する。
- 記述の一般語（「記述 添削 オンライン」）は他社が強い。次弾は「国公立二次 国語 記述 添削」
  「東大 数学 答案 書き方」など、科目×形式の複合語での記事を1本ずつ増やす余地がある。

# 第19弾（2026-11-29 02:25〜 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。第18弾の申し送り（科目×形式の複合語で記事を1本ずつ）を実行し、
実測で空いていた「科目×記述×添削」の受け皿を2ページ新設した。公開は **2回のpush**（`6da6139` 本体＋`80d7585` 追補。
公開後の目視で数学ガイドの「差は○か所」と表の行数が食い違い、用語を統一する修正を1回足した）になった。
1回pushにまとめる指示に対しては未達で、以下では実態で記録する。

## 1. インデックス実測（作業前・`web_search`／米国リージョンの検索API）

| クエリ | 返ってきた主なURL | 読み取り |
| --- | --- | --- |
| `国公立二次 国語 記述 添削 オンライン` | 読解ラボ東京（80分7,920円）・マナリンク（2講座）・Z会・国語専科オンライン・教育嬢ブログ、さらに**当サイトのトップ** | 一般語では他社が上位。当サイトは国語の記述専用ページを持たず、トップだけが返る |
| `東大 数学 答案 書き方 添削 オンライン` | イエナアカデミー（林俊介・44,000/99,000円）・マナリンク（月55,000円）・東大先生・マスゼミ・臨海セミナー・SIRUS（AI採点）・河合塾の記事 | 数学の記述添削は有料サービスが密集。「答案の書き方」を無料で解説する受け皿は薄い |
| `英作文 添削 オンライン 個別 大学受験` | eigo-rewrite.com・英文添削アイディー・ワールドトーク・HGLOBE・K-Tutor・英語漬け・フルーツフルイングリッシュ・マナリンク | 英作文は添削サービスが多数。当サイトは `todai-english-writing` が近いが、添削の出し方の導線が無い |
| `site:kurodaschool.jp 記述 添削 国語 数学` | nijishiken・kijutsu-kakenai・kokugo・kokkouritsu・sugaku・pricing・university-exam・todai-bunkei | 記述系の主要ページはインデックス済み。**国語・数学の「記述専用」ページは存在しない** |

**読み取り**: 科目×記述×添削の複合語では、当サイトはトップか汎用の記述ページしか返らない。
国語・数学それぞれに、答案の作り方と添削の出し方をまとめた専用ページを作る。

## 2. 新設した2ページ

- **`/study-guides/kokugo-kijutsu-tensaku/`** 国語の記述答案の添削（現代文・古文・漢文）
  - 設問の条件分解（傍線部の指示・字数制限・根拠箇所・問いの型）の表、分野別の採点観点表（3行）、
    減点パターン6型の直し方、自作例のビフォーアフター（現代文60字・古文の訳出）、答案の出し方5手順、
    返却後1週間の解き直しサイクル、FAQ 6問＋FAQPage、LINE CTA。
  - 本文 約6,600字（タグを除く main 内）。H2 9本。公開日・更新日 2026-11-29。
- **`/study-guides/math-kijutsu-tensaku/`** 数学の記述答案の書き方と添削（東大・京大・早慶）
  - 「答えは合っているのに減点される」答案と「途中まででも部分点が残る」答案の差（3か所の表）、
    5段階（条件整理・方針・場合分け・論証・計算/結論）の添削基準表、減点6型、自作例（2次方程式の
    正の解の条件）、東大文系数学50年データ（200問・図形と方程式49・微積分42・確率31）との連動、
    答案の出し方5手順、FAQ 6問＋FAQPage、LINE CTA。
  - 本文 約5,800字。H2 9本。公開日・更新日 2026-11-29。
- どちらも表は `guide-table`＋`colgroup`（列幅合計100%）で、短い列は `white-space:nowrap`。
  例はすべて「自作例」と明記し、実在の入試問題・模範解答は転載していない。
- 外部の一次情報として、東京大学 入学案内（u-tokyo.ac.jp）と京都大学 入試・高大連携（kyoto-u.ac.jp）を引用。

## 3. 内部リンク（被リンク）

- 新設2ページへの文脈リンクを、`/specialty/kokugo/`・`/specialty/sugaku/`・`/specialty/nijishiken/`・
  `/specialty/kokkouritsu/`・`/study-guides/kijutsu-kakenai/`・`/study-guides/todai-bunkei-math-strategy/`・
  `/study-guides/todai-english-writing/` の節末に追加。`/study-guides/` の一覧カード2枚（記述問題のカードの直後）と
  `/site-map/` の学習ガイド一覧にも追加。
- 実測の被リンク: 国語 **8本**（site-map・study-guides・kokugo・nijishiken・kokkouritsu・kijutsu-kakenai・
  nijishiken-final-stage・todai-english-writing）、数学 **13本**（上記＋sugaku・math-suretsu・math-vector・
  todai-bunkei-math-strategy・math-self-solve・todai-math-review・todai-math-2026-3）。
- `related_links_r31` の再配分で、数学系6ページの関連リンクが新ページへ切り替わった（inbound の偏りを解消）。
  そのぶん `math-bisekibun` の被リンクが4本に落ちたため、新ページ本文から「数学の微分・積分が苦手な人へ」へ
 1本追加し、5本以上に戻した。
- あわせて `/specialty/nijishiken/` に残っていた欠け文「…決めます。もあわせてご覧ください。」を、
  記述問題ガイドへのリンク付きの文に直した。

## 4. AIO

- `facts.json` の引用用Q&Aを **42→46問**（現代文・古文でよく落ちる点／数学の部分点の残し方／
  英作文・国語の答案の出し方／添削後の解き直しサイクル）。出典URLはすべて実在ページ。
- `llms.txt`・`llms-full.txt` は build.py の同一正本から同期（Q&A 46問・`.md` 276本）。

## 5. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（276 URL・277ページ・276 Markdown・feed 104）
- `tools/seo_guard_r17.py` → errors 0（277 HTML / 276 sitemap）
- `tools/validate_release_r23.py` → 277ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `tools/line_cro_r28.py --check` → 更新0・問題なし。適用は新設2ページにだけ行った（全ページ一括はしていない）。
- `guides_itemlist_r31` 99件（新2本を含む）。

## 6. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
配点・採点基準・合格や得点の保証は書いていない。記述・数学の例は自作例と明記。他塾・予備校の評価や
比較優位の断定もしない。出典は大学公式の入試案内のみ。

## 7. 申し送り

- 2ページの被リンクは 8本・13本で、第18弾の地方ガイド（53本）より少ない。インデックス後も返らない場合は、
  国語・数学の専門ページと県別ページからのリンクを数本足す余地がある。
- 「英作文 添削 オンライン 個別」は他社の添削サービスが強い。次弾は英作文の「添削の出し方」を
  1ページにまとめ、`todai-english-writing` から押し上げる形が考えられる。
- GSC／Bing Webmaster Tools の所有権タグは依然未設定で、インデックス実測は検索APIの断片に限られる。

# 第20弾（2026-11-29 02:40〜 JST・Pickle）

依頼: 「作業を俺が止めるまで回し続けて」。第19弾の申し送り（英語記述の「添削の出し方」を1ページにまとめ、
`todai-english-writing` から押し上げる）を実行し、`/study-guides/eigo-kijutsu-tensaku/` を新設した。
公開は本節と第19弾の記述修正を同梱した**1回のpush**。

## 1. インデックス・競合実測（作業前・`web_search`）

| クエリ | 返ってきた主なURL | 読み取り |
| --- | --- | --- |
| `英作文 添削 オンライン 個別 大学受験` | 英作文添削塾（eigo-rewrite.com・80分13,200円/110分18,150円）・英文添削アイディー・ワールドトーク・HGLOBE・K-Tutor・英語漬け（月9,980円〜）・フルーツフルイングリッシュ・マナリンク（月20,000円） | 英作文の添削サービスは密集。当サイトのURLは1件も返らない |
| `英語 和訳 記述 添削 東大 京大 オンライン` | 東大京大入試英語対策（10名募集）・京大式指導のBFS（1題3,000円〜・英文和訳/英作文）・0から始める東大英語・Z会・ココナラ・Z会の東大英語分析 | 和訳・要約まで含む記述添削は有料サービス中心。無料で直し方を説明する受け皿は薄い |
| `site:kurodaschool.jp 英作文 添削` | `/specialty/eigo/`・`/study-guides/todai-english-review/`・`todai-english-writing`・`todai-english-strategy`・`/pricing/`・`/specialty/nijishiken/`・`/university-exam/`・`/faq/` | 英語の記述は各ページに分散。添削の受け皿になる専用ページは無い |
| `site:kurodaschool.jp 国語の記述答案の添削` / `site:kurodaschool.jp 数学の記述答案の書き方と添削` | 第19弾の2ページは**単独のURLとしては返らない**。`kijutsu-kakenai`・`nijishiken`・`specialty/kokugo`・`specialty/sugaku` の本文中にリンクと名称が拾われている | 第19弾の2ページは公開約15分で、本文の記述は再クロール済みだが、URL自体のインデックスは未了 |

**読み取り**: 英作文・和訳の添削は有料サービスが強いが、「設問タイプ別にどこを直すか」を無料で整理した
ページは薄い。第19弾の国語・数学と同じ型で、英語版の受け皿を1ページ作る。

## 2. 新設した1ページ

- **`/study-guides/eigo-kijutsu-tensaku/`** 英語記述の添削（自由英作文・和文英訳・英文和訳・要約）
  - タイトル「英語記述の添削｜自由英作文・和文英訳・和訳・要約の直し方｜黒田塾」（32字）／
    H1「英語の記述答案の添削は、設問の型ごとに直す場所が違う」。
  - 設問タイプ別「書く前に決めること」表（4行）、設問タイプ別の減点ポイントと添削観点表（4行）、
    文法ミス以外の減点6型表、自作例3本（自由英作文22語→64語／和文英訳2文＋英文和訳1文／要約34語→21語）、
    答案の出し方5手順、返却後の音読と書き直し4段階、FAQ 6問＋FAQPage、LINE CTA（上部・中盤・不安3つ・末尾）。
  - 本文 約9,400字（タグを除く main 内）。H2 17本（r27 CTA・r28 不安ブロックを含む）。表8枚。
  - 表は `guide-table`＋`colgroup`（列幅合計100%）で、設問タイプ・手順・時期の短い列は `white-space:nowrap`。
  - 英語例文の語数は、本文で使う文字列から数えて埋め込む（本文と表で数え方が揺れない）。
    例はすべて「自作例」と明記し、実在の入試問題・模範解答は転載していない。
  - 外部の一次情報として、東京大学 入学案内（u-tokyo.ac.jp）と京都大学 入試・高大連携（kyoto-u.ac.jp）を引用。

## 3. 内部リンク（被リンク）

- 文脈リンクを `/specialty/eigo/`・`/study-guides/todai-english-writing/`・`/study-guides/kijutsu-kakenai/`・
  `/specialty/nijishiken/`・`/specialty/kokkouritsu/` の節末に追加。`/study-guides/` の一覧カード1枚（英語カテゴリ、
  東大英語の英作文カードの直後）と `/site-map/` の学習ガイド一覧にも追加。
- 実測の被リンク **8本**（site-map・study-guides・specialty/eigo・specialty/nijishiken・specialty/kokkouritsu・
  kijutsu-kakenai・nijishiken-final-stage・todai-english-writing）。要件の5本以上を満たす。
- `related_links_r31` の再配分で、新ページの関連リンクは 東大英語の英作文・東大英語の要約・東大英語の復習・
  記述問題が書けない原因 の4本。この再配分で `/study-guides/kokugo-kijutsu-tensaku/` の被リンクが8→7本に
  なった（3本以上の要件は維持、82観点のWARN 0も維持）。

## 4. AIO（50問到達）

- `facts.json` の引用用Q&Aを **46→50問**。追加は、自由英作文・和文英訳の添削基準／英文和訳・要約で見る点／
  単発添削1答案3,000円の具体的な出し方／高3の夏から直前期までの記述添削の回し方。出典URLはすべて新設ページ。
- `llms.txt`・`llms-full.txt`・`.md` 277本を build.py の同一正本から同期（Q&A 50問・updated 2026-11-29）。

## 5. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（277 URL・278ページ・277 Markdown・feed 105）
- `tools/seo_guard_r17.py` → errors 0
- `tools/validate_release_r23.py` → 278ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
  （初回生成で #123「H1がtitleの主題語を含む」がWARNになったため、H1を「英語の記述答案の**添削**は…」に直した）
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `tools/line_cro_r28.py --check` → 問題なし。適用は新設1ページにだけ行った（全ページ一括はしていない）。
- `guides_itemlist_r31` 100件（新1本を含む）。

## 6. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
配点・採点基準・合格や得点の保証は書いていない。英語の記述の例はすべて自作例と明記し、他塾・予備校の
評価や比較優位の断定もしない。出典は大学公式の入試案内のみ。

## 7. 申し送り

- 「英作文 添削 オンライン 個別」は有料サービスが強い語。無料の解説ページとして、設問タイプ別の観点で差を出す形にした。
- 第19弾の2ページは公開約15分では単独URLとして検索結果に出ていない。インデックス状況は翌日以降に再実測が要る。
- `refresh_hub_r17.py` は引き続き使わない（現行DOMへカードを差し込む `r42_links.py` 方式）。
- GSC／Bing Webmaster Tools の所有権タグは依然未設定で、インデックス実測は検索APIの断片に限られる。

# 第21弾（2026-11-29 03:00〜 JST・Pickle）

黒田さんの「作業を俺が止めるまで回し続けて」に沿って、第20弾の申し送り（地歴＝日本史・世界史の論述添削の受け皿）と
スポット相談の導線を実行した。Muse担当の共通テスト `N1〜N14`（`/study-guides/kyotsu-*`）には触れていない。

## 1. インデックス・競合実測（作業前・`web_search`）

| クエリ | 返ってきた主なもの（上位） | 当サイト |
| --- | --- | --- |
| `日本史 論述 添削 オンライン` | 塚原哲也「東大日本史オンライン添削講座」（1期20講・70,000円税込）、Z会の地理・歴史（論述プロセスの指導）、マナリンクの日本史論述講義（月20,000〜28,000円＋税）、日世教育研究社のリモート添削、ココナラ（1問2,500円／月9,000円・10問）、地歴論述道場（東大世界史・日本史・地理専門のオンライン塾） | **1件も返らない** |
| `世界史 論述 添削 東大 一橋` | 日本世界史塾の世界史論述コース（週1回30,250円〜税込）、ココナラの一橋合格生の添削（1問1,500円）、マナリンク、Z会、ikstudie「一橋世界史の勉強法」（無料解説） | **1件も返らない** |
| `スポット相談 受験 学習計画` | ココナラの受験相談（スポット相談2,500円・メール往復2回）、小学校受験SPOTの個別相談（30分5,500円／60分8,800円）、トラ先生（無料学習相談＋スポット授業90分15,000円）、ココナラの受験相談相場3,000〜9,000円 | `/pricing/` は返るが、相談の中身を説明する無料ページはない |
| `site:kurodaschool.jp 日本史 論述 添削` | `/specialty/shakai/`・`/study-guides/nihonshi-nagare/`・`/specialty/` | 論述添削の専用ページは**ない**（本文中の言及のみ） |
| `site:kurodaschool.jp スポット相談` | `/pricing/`・`/faq/`・`/specialty/shoronbun/` | 単発メニューとしての説明はあるが、地歴の相談内容まで踏み込むページはない |

**読み取り**: 地歴の論述添削は、専門塾・個人添削・通信添削の有料サービスが強い。一方で「字数帯ごとに何を入れ、
何を捨てるか」「添削で見る観点は何か」を無料で整理したページは薄く、検索結果は講座の案内と体験談が中心になる。
第19・20弾の国語・数学・英語と同じ型で、地歴版の受け皿を1ページ作る。スポット相談は低単価の相談（2,500〜8,800円）が
多く、60分12,000円で何を決めるのかを説明するページがないため、単発添削との使い分けを1つの節にまとめる。

## 2. 新設した1ページ

- **`/study-guides/chireki-ronjutsu-tensaku/`** 地歴論述（日本史・世界史）の添削
  - タイトル「地歴論述（日本史・世界史）の添削｜点が止まる理由と直し方｜黒田塾」（32字）／
    H1「日本史・世界史の論述答案は、用語を並べても点が止まる」。title の主題語（`日本史`）をH1が含む。
  - 論述で点が止まる3つの段階（読む・選ぶ・配る）、大学別に問われやすいこと表（4行：東大・京大・一橋・早慶）、
    字数帯別の設計表（3行：60〜100字／150〜200字／300〜400字。「入れる要素／捨てる要素／書き出しの型」）、
    添削で見る5観点表（5行：設問要求・因果/比較・時代地域の枠・用語の正確さ・日本語の繋がり）、
    自作例2本（日本史 65字→129字・世界史 72字→153字。字数は本文で使う文字列から数えて埋め込み、本文と表で揺れない）、
    答案の出し方5手順、単発添削とスポット相談の使い分け表（4行）、返却後の知識の穴埋め4段階、FAQ 6問＋FAQPage、
    LINE CTA（上部・中盤・不安3つ・末尾）。本文 約9,700字。H2 17本。表8枚。
  - 表は `guide-table`＋`colgroup`（列幅合計100%）で、大学名・字数帯・観点番号・手順・時期・料金の列は
    `white-space: nowrap`（35セル）。本文の「3つの段階」「5観点」「5手順」「4段階」「6問」と表の行数は
    スクリプト内の assert と読み合わせで確認した。
  - 例はすべて「自作例」と明記し、実在の入試問題・模範解答は転載していない。字数・出題形式・配点は
    大学・学部・年度で異なるため断定せず、大学公式の入試案内5本（東大・京大・一橋・早稲田・慶應。すべて HTTP 200 を確認）を出典にした。

## 3. 内部リンク（被リンク）

- 文脈リンクを `/specialty/nijishiken/`・`/specialty/kokkouritsu/`（`#kijutsu-shitai`）、`/specialty/shakai/`（`#method`）、
  `/study-guides/nihonshi-nagare/`（`#nihonshi-ronjutsu`）、`/study-guides/sekaishi-yoko/`（`#sec-5`）の節末に追加。
- スポット相談の導線として `/study-coaching/`（`#fit`）と `/pricing/`（`#oneoff`）に、「いきなり月額契約する前に
  60分12,000円のスポット相談で模試結果・志望校・併願を整理する」文脈リンクを追加。
- `/study-guides/` の一覧カード1枚（計画・復習カテゴリ、日本史の流れの直後）と `/site-map/` の学習ガイド一覧に追加。
- 実測の被リンク **9本**（site-map・study-guides・nijishiken・kokkouritsu・shakai・nihonshi-nagare・sekaishi-yoko・
  study-coaching・pricing）。要件の5本以上を満たす。
- `related_links_r31` の OVERRIDES に新ページを登録し、関連リンクを 日本史の流れ・世界史の横のつながり・
  記述問題が書けない原因・二次試験直前期 の4本にした（自動分類では小論文系が混ざったため）。

## 4. AIO（54問到達）

- `facts.json` の引用用Q&Aを **50→54問**。追加は、日本史の論述の添削基準／世界史の論述の添削で見る点／
  スポット相談（60分12,000円）で整理できること／単発添削とスポット相談の使い分け。出典URLは新設ページと `/pricing/`。
- `llms.txt`・`llms-full.txt`・`.md` 278本を build.py の同一正本から同期（Q&A 54問・updated 2026-11-29）。

## 5. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（278 URL・279ページ・278 Markdown・feed 106）
- `tools/seo_guard_r17.py` → html_pages 279 / sitemap 278 / errors 0
- `tools/validate_release_r23.py` → 279ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `tools/line_cro_r28.py --check` → 問題なし。適用は新設1ページにだけ行った（全ページ一括はしていない）。
- `guides_itemlist_r31` 101件（新1本を含む）。`r43_links.py` は9ページ、`related_links_r31` は新ページ1本に反映。
- `refresh_hub_r17.py` は使っていない（現行DOMへカードを差し込む `r43_links.py` 方式）。

## 6. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
配点・採点基準・合格や得点の保証は書いていない。地歴の論述の例はすべて自作例と明記し、他塾・予備校の評価や
比較優位の断定もしない。出典は大学公式の入試案内のみ。

## 7. 申し送り

- 「日本史 論述 添削 オンライン」は専門塾・個人添削の有料サービスが強い。無料の解説ページとして、
  字数帯別の設計と5観点で差を出す形にした。公開直後は単独URLとして返らない可能性が高いので、翌日以降に再実測する。
- スポット相談は `/pricing/` と `/faq/` に説明があるが、相談の中身（配分・併願・直近1か月の順番）を
  説明するページは新設ページの§8だけ。今後、相談専用の受け皿が必要かは検索実測を見て判断する。
- GSC／Bing Webmaster Tools の所有権タグは依然未設定で、インデックス実測は検索APIの断片に限られる。

# 第22弾（2026-11-29 03:00〜 JST・Pickle）

## 1. インデックス・競合実測（作業前・`web_search`）

| クエリ | 上位に出たもの | 黒田塾の状態 |
| --- | --- | --- |
| `一橋大学 個別指導 オンライン` | O&Oアカデミー（現役一橋大生・文系専門）、オンライン東大家庭教師友の会の一橋大生講師、Teachers Market（一橋大生の個人契約）、一橋家庭教師（学生）、一橋のお兄さん（現役一橋大生・LINE質問）、じゅけラボ「クイック指導」（AI家庭教師＋オプション） | **1件も返らない** |
| `大阪大学 オンライン 個別指導` | Teachers Market（阪大生）、WAM、個別指導 学（講師全員阪大生）、名門会Online、阪大公式のオンライン個別進学相談 | **1件も返らない** |
| `一橋大学 記述 添削 オンライン` | 飛ぶ教室（国語専門・一橋経済合格者の体験記）、成英会（千葉・一橋英語記述25題の添削講座）、日本世界史塾（世界史論述・一橋コース）、Z会（一橋大の直前予想演習・添削）、河合塾（一橋大オープンのフォローアップ添削 1科目1,000円）、ココナラ（一橋法学部生の日本史添削1問500円） | **1件も返らない** |
| `一橋大学 配点 社会学部 二次試験 2027` | EIMEI予備校（学部別の配点・日程・入試結果の記事）、医学部管理人の配点解説、マナビジョン（Benesse）、YUKU NEWS、一橋大公式の選抜要項PDF | 公式PDFと要約サイトが中心。**黒田塾は返らない** |
| `site:kurodaschool.jp 地歴 論述 添削` | `/study-guides/kijutsu-kakenai/`・`/specialty/nijishiken/`・`/specialty/shakai/`・`/specialty/kokkouritsu/`・`/study-guides/nihonshi-nagare/`・`/specialty/todai-bunkei/` | 第21弾の `/study-guides/chireki-ronjutsu-tensaku/` は**まだ単独URLで返らない**（公開から数分） |
| `site:kurodaschool.jp 数学 記述 添削` | `/specialty/nijishiken/`・`/study-guides/kijutsu-kakenai/`・`/study-guides/`（一覧）・`/specialty/sugaku/`・`/study-guides/todai-bunkei-math-strategy/`・`/pricing/` | 第19弾の `/study-guides/math-kijutsu-tensaku/` は一覧の抜粋にだけ出て、**単独URLでは返らない** |

**読み取り**: 一橋大の個別指導は「現役一橋大生の講師」「単科目の添削」が上位を占め、学部別の配点を一次情報で示したうえで
4教科の記述を同じ順番で見るページは薄い。配点の検索は公式PDFと要約サイトが中心で、配点を答案の設計に接続する
無料ページは少ない。既存の `/specialty/hitotsubashi/` は11/24公開で、課題3つ・表1枚・FAQ4問のみ、
配点表と4教科の添削ガイドへの導線がなかったため、同じURLのまま作り直した。

## 2. 作り直した1ページ（新設に準ずる）

- **`/specialty/hitotsubashi/`** 一橋大学専門対策
  - title「一橋大学の専門対策｜配点表と記述答案から設計｜黒田塾」（26字）。H1「一橋大学専門対策。学部ごとの配点から、
    4教科の記述答案を仕上げる。」で主題語（一橋）を含む。description 94字。datePublished 2026-11-24 は維持、
    dateModified のみ 2026-11-29。
  - 追加した節：①2027年度一般選抜の構造（5学部・募集人員955人＝前期817／後期83／推薦55、前期日程の流れ、
    第2次試験の時間割）②共通テストと第2次試験の配点表（総点1,000、共通180〜300、2次700〜820）③第2次試験の
    記述で見る点（国語・数学・英語・地歴・SDS総合問題）④4教科の添削ガイドとの連動と1か月の週次例⑤他塾併用3型。
  - 表は10枚。`guide-table`＋`colgroup`（列幅合計100%）で、配点・日時・試験時間・人数の列は `white-space:nowrap`。
    配点表は9列だと本文幅（760px）で横にはみ出したため、**項目×5学部の6列**に組み直し、ブラウザ実測で
    はみ出しが消えたことを確認した。表の値は「2次の内訳の合計＝2次計」「共通＋2次＝1,000」「募集人員の合計＝955」
    をスクリプト内の assert で突き合わせた（転記ミスは生成時に止まる）。
  - 数値は一橋大学の令和9(2027)年度一般選抜募集要項PDFの配点表から転記。商300/700、経済210/790、法250/750、
    社会180/820、SDS250/750。2次の内訳は商110/125/230/235、経済110/160/260/260、法120/170/180/280、
    社会180/230/130/280、SDS100/–/330/230＋総合90。試験時間は国語100分・数学120分・英語120分・地歴120分・
    総合問題60分。日程は出願1/25〜2/3、第1段階2/10、2次2/25・26、合格3/10、手続3/15。
  - FAQ 6問＋FAQPage（学部数、後期日程の学部、共通テストの科目、2次の科目、文系数学、添削の科目と通数）。
    LINE CTA は上部・中盤（r27）・末尾の3か所。本文 約8,500字（HTML 37.6KB）。出典リンクは募集要項PDFと入試情報ページ（公式）。

## 3. 内部リンク（4教科の横串）

- 国語・数学・英語・地歴の4本の添削ガイドに「同じ順番で見る、他の教科の添削ガイド」節を1つずつ置き、
  **4本が相互に3本ずつリンク**する状態にした（第19〜21弾は互いにリンクしていなかった）。
- `/specialty/`（#method）と `/area/`（#online）に、4教科のガイドへの文脈リンクを1段落ずつ追加（主要ハブ・県別の受け皿）。
- `/specialty/kyodai/`・`/specialty/waseda/`・`/specialty/keio/`・`/specialty/todai-bunkei/` の #method から
  4教科のガイドへリンク。なお、計画の `/specialty/todai/` は存在せず、東大は `todai-bunkei` と `todai-kokugo` に分かれている。
- 実測の被リンクは **7本**（site-map・specialty・sugaku・icu・kobe・nagoya に、kokkouritsu の #combine を追加）。
  新ページからは4ガイド・nijishiken・kokkouritsu・shakai・osaka・kyodai・sugaku・eigo へリンクしている。

## 4. AIO（58問到達）

- `facts.json` の引用用Q&Aを **54→58問**。追加は、一橋大の一般選抜の配点／4教科の添削を月に回す組み方／
  文系の共通テスト理科と黒田塾の対応範囲／単発添削から月額へ移る流れ。出典URLは新ページと `/pricing/`。
- `llms.txt`・`llms-full.txt`・`.md` 278本を build.py の同一正本から同期（Q&A 58問・updated 2026-11-29）。

## 5. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（278 URL・279ページ・278 Markdown・feed 106）
- `tools/seo_guard_r17.py` → html_pages 279 / sitemap 278 / errors 0
- `tools/validate_release_r23.py` → 279ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**（56観点 PASS 56）
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `tools/line_cro_r28.py --check` → 更新0（新ページへの適用済み。全ページ一括はしていない）
- `tools/r44_links.py --check` → 0ページ（冪等）。`related_links_r31` は0件（新規ガイドなし）。
- `refresh_hub_r17.py` は使っていない。

## 6. 線引き

料金5プラン・単価・年間一括・購入条件・`/legal/`・`/privacy/`・オンライン専業（住所・電話の非表示）は不変。
配点・日程・募集人員は2027年度募集要項の記載のみを転記し、合格最低点・得点率・合格保証は書いていない。
「現役一橋大生のサービスが良い／悪い」といった他社評価も書かず、事実の整理にとどめた。4教科のガイドは自作例のみで、
実際の入試問題・模範解答は転載していない。

## 7. 申し送り

- `/specialty/osaka/` は存在するが、今回と同じ水準の配点表・FAQ6問には未改修（22KB・FAQ4問）。次弾の候補。
- 第19〜21弾の新設ガイドは、公開から間もないため単独URLで返っていない。翌日以降に再実測する。
- GSC／Bing Webmaster Tools の所有権タグは依然未設定で、インデックス実測は検索APIの断片に限られる。
  Search Consoleが使えれば、`/specialty/hitotsubashi/` のクエリ（一橋 配点／一橋 記述 添削）を直接追える。

## 巡回追記（2026-11-29 04:38 JST、muse）

- **SEO常時運用の進捗を取り込み**：前回巡回（00:38、261 URL）以降、Pickle／スプリント側で第15弾〜第22弾と冬休みの共通テスト対策記事等が公開され、本巡回のライブ確認でトップ HTTP 200、sitemap 279 URL を確認した。主な内容は中学受験・仮面浪人ページ新設、小論文ガイド、地方オンライン戦略、記述・添削ガイド群（国語・数学・英語記述・地歴論述）、一橋大学専門対策の配点表作り直し等で、いずれも build チェック通過の記録付き。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での取り込みのみ、public/ には触れていない）。サイト規模は 279ページ。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-29 06:38 JST、muse）

- SEO常時運用側の新規公開は本巡回では確認していない。ライブ確認：トップ HTTP 200、sitemap 279 URL（前回 04:38 と同数）。
- 本巡回ではサイト変更は行っていない（スプリント側と競合しない範囲での確認のみ、public/ には触れていない）。サイト規模は 279ページ。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

# 第24弾（2026-11-29 08:00〜・Pickle）

依頼（黒田さん）: 第23弾の申し送り（推薦・総合型のタイトルに「オンライン」を入れる余地、Muse原稿3点の未実施分、
名大・神戸の要項ベース強化）を実行した。**Aは1回のpush**で公開する。

## 1. 実測（作業前・web_search）

| クエリ | 上位に返ったもの | 当サイト |
|---|---|---|
| 総合型選抜 オンライン 塾 志望理由書 添削 | AOIオンライン（月22,000円〜）、スプリング総合選抜学院（月42,000円〜）、書ける塾、yours、STカレッジ、東大毎日塾、関西入試学院 | 0件 |
| 指定校推薦 対策 オンライン 塾 小論文 面接 | 推進塾、いるま塾（志望理由書 月1回9,900円〜）、鷗州塾AIC推薦アカデミー（月13,125円）、オンライン塾めめ（月19,800円＋システム3,300円）、STRUX | 0件 |
| 志望理由書 添削 オンライン 料金 | QuickCheck（8,000円/1,200字・72時間）、AO添削24（単発3,980円・使い放題12,800円）、じゅけラボ（1出願11,000円）、桔梗会（30分4,999円）、小論文添削ドットコム（3,000円/1,200字） | 0件 |
| 公募推薦 小論文 添削 オンライン | QuickCheck、小論文添削ドットコム（3,000円/1,200字）、ココナラ、Z会、マナリンク（45分6,000円） | 0件 |

単発添削3,000円は最安水準だが唯一ではない（小論文添削ドットコムが同額）。差は「添削＋学習計画の一体」と、
スポット相談60分12,000円で配分・順番まで決められる点に置いた。他塾の評価は書いていない。

## 2. 推薦・総合型のタイトル/説明

- `/specialty/sogogata/`: 「総合型選抜のオンライン塾｜志望理由書・小論文・面接を添削｜黒田塾」（32字）。descriptionも「オンライン」と単価を含む96字に差し替え。
- `/specialty/suisen/`: 「学校推薦型選抜のオンライン塾｜指定校・公募の小論文と面接｜黒田塾」（32字）。description 93字。
- 本文の構成・選考形式の表・FAQは第23弾の内容を維持。

## 3. 志望理由書・面接ガイドの導線

- `/study-guides/shibou-riyusho/` の「1本だけ添削に出すときの受け方」に、単発添削3,000円／スポット相談12,000円／LINE無料相談の入口表を追加。
- `/study-guides/mensetsu-taisaku/` に「面接の練習と、書類の添削をどう頼むか」を新設（同じ3入口の表＋継続受講の案内）。
- 両ページから `/specialty/sogogata/`・`/specialty/suisen/`・`/study-guides/shoronbun-kakikata/`・`shibou-riyusho`・`mensetsu-taisaku` へ内部リンク。

## 4. 高校受験（Muse原稿の取り込み）

- `/juku/` に「塾に入るか決めていない。とりあえず何をすればいい？」を追加（Muse原稿1点目。「向いている人・向いていない人」の直後、目次にも追加）。
- `/study-guides/koukou-juken-online-juku/` を新設。Muse原稿3点目を下敷きに、8つの確認項目と6表・FAQ5問へ拡張。
  黒田塾が作成した比較ガイドであること、第三者による推薦ではないことを本文に明記。**高校受験生の募集は断定していない**
  （「指導可否は学年・科目・時期によって異なるため、相談時に確認」と記載）。理科は高校受験・共通テストレベルまでと明記。
- `junior-high-online-tutoring`・`choosing-a-juku`・`shinnendo-juku-erabi`・`junior-high-exam` から文脈リンク、`/study-guides/` にカード1枚、`/site-map/` に1行。
- Muse原稿2点目（合格実績の区分統一）は、`work/seo-r23-jisseki-proposal.md` のA〜Cが本人判断待ちのため**未実施**。

## 5. 名古屋大学 `/specialty/nagoya/` の要項ベース化

令和9（2027）年度 一般選抜学生募集要項（2026-11-25公表、`R9_application_guide.pdf`）の記載のみを使用。

- 募集人員表: 前期日程10学部・学科で計1,744人（入学定員2,142人）。文110・教55・法105・経165・情報121・理215・医医91（一般86・地域枠5）・保健126・工620・農136。
- 配点表: 文学部2,150（950＋1,200）／教育2,750（950＋1,800）／法1,550（950＋600）／経済2,450（950＋1,500）／情報人間・社会2,050（950＋1,100）。科目別配点の表も作成。
- 日程・時間割: 共通テスト1/16・17、出願登録1/22〜2/2、出願1/25〜2/3、2次2/25・26（医医27）、合格3/10、後期3/12面接→3/20。文学部は1日目 英語105分・地歴90分、2日目 数学90分・国語105分。法学部は1日目 英語・小論文。
- 記述で見る点: 要項の出題方針（国語＝現代文・古文・漢文で記述中心、数学＝論述形式で導出過程も評価・公式集配付、英語＝会話文で英語で答える＋ライティング、地歴＝論述の思考力・構成力、法学部小論文＝課題文の論理と歴史社会問題の分析）を要約して表にした。
- 4教科添削ガイド連動（国語・数学・英語記述・地歴論述）＋1か月の週次例、併用3型、単発添削・スポット相談の表、FAQ7問＋FAQPage、LINE CTA 3か所（ヘッダー・中間・追従バー）＋表下CTA。
- 合格実績FAQは本人判断待ちのため**文言を変えずに維持**。配点・合格最低点・保証は書いていない。

## 6. AIO

`facts.json` のQ&Aを 62→**66問**（名大の募集人員・配点／名大2次の科目と記述／高校受験オンライン塾の確認項目／志望理由書・面接だけの依頼）。
`llms.txt`・`llms-full.txt`・`.md` 280本を same source から同期。

## 7. 検証（すべてローカルPASS、push前）

- `python3 build.py --check` → SEO checks passed（280 URL・281ページ・280 MD・feed 108）
- `tools/seo_guard_r17.py` → html_pages 281 / sitemap 280 / errors 0
- `tools/validate_release_r23.py` → 281ページ通過
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/table_class_r34.py --check` → 0ページ / 0箇所
- `tools/line_cro_r28.py --check` → 更新0（適用は新設・改稿5ページのみ）
- `tools/r46_links.py --check` → changed 0（冪等）
- 表の最小幅（本文幅792px−左右24px＝744pxで計算）: 名大の最大497px、高校受験ガイドの最大346px。はみ出し0件。

## 8. 線引き

料金5プラン・単発3,000円・スポット12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。
募集人員・配点・日程・出題方針は要項の記載だけを転記し、合格最低点・得点率・合格保証は書いていない。他塾の評価もしていない。

## 9. 申し送り

- `/specialty/kobe/` は同じ「未検証情報を扱わない」薄い構成のまま。名大と同じ水準にするなら次弾の候補（神戸大の2027年度要項で確認）。
- r31のクラスタ見出しは名大ページの改題に追随して「名古屋大学の専門対策」に変わる（`related_links_r31.py` 実行時に4ページ）。
- 高校受験ガイドは公開直後のため、単独URLの実測は翌日以降。

## 巡回追記（2026-11-29 08:38 JST、muse）

- **SEO常時運用の進捗を取り込み**：前回巡回（06:38、279 URL）以降、Pickle／スプリント側で第23弾（共テ英語の時間配分ページ改稿、大阪大学専門対策の要項ベース作り直し、総合型・学校推薦型への選考形式追加、facts 62問）と第24弾（推薦・総合型タイトル/説明への「オンライン」追加、志望理由書・面接ガイドへの単発添削/スポット相談/LINE導線、高校受験のオンライン塾選びガイド新設、名古屋大学の2027年度募集要項ベース作り直し、facts 66問）が公開された。本巡回のライブ確認でトップ HTTP 200、sitemap 280 URL を確認した。
- 本巡回ではサイト変更・公開は行っていない（読み取り専用の取り込みのみ、public/ には触れていない）。サイト規模は 281ページ（第24弾の検証記録）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-29 10:38 JST、muse）

- SEO常時運用側の新規公開は本巡回では確認していない。ライブ確認でトップ HTTP 200、sitemap 280 URL（前回 08:38 と同数）。
- 本巡回ではサイト変更・公開は行っていない（読み取り専用の確認のみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-29 12:38 JST、muse）

- SEO常時運用側の新規公開は本巡回では確認していない。ライブ確認でトップ HTTP 200、sitemap 280 URL（前回 10:38 と同数）。
- 本巡回ではサイト変更・公開は行っていない（読み取り専用の確認のみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-29 14:38 JST、muse）

- SEO常時運用側の新規公開は本巡回では確認していない（リモート main は第24弾 b28dded のまま）。ライブ確認でトップ HTTP 200、sitemap 280 URL（前回 12:38 と同数）。
- ローカルには未公開ブランチに法人向けAI導入支援ページ新設のコミットが1件あるが、本巡回では公開していない。
- 本巡回ではサイト変更・公開は行っていない（読み取り専用の確認のみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

## 巡回追記（2026-11-29 16:38 JST、muse）

- **未公開キュー5件の一括公開を取り込み**：前回巡回（14:38、280 URL）以降、本人の明示指示により未公開キュー5件（FAQ 70問への拡充／共通テスト あと1ヶ月 やること／評定平均の計算方法と足りない時の対策／校内選考の基準と通らない時の対策／推薦で不合格になったら）が一括公開され、リモート main に統合コミット（cc9d28c、sitemap 284 URL）が入った。本巡回のライブ確認でトップ HTTP 200、sitemap 284 URL を確認した。法人向けAI導入支援ページは専用サイトが主役のため今回の公開には含まれていない。
- あわせて 14:38 以降のスプリント側で目標KW #64「推薦 不合格 その後」の新規ページが未公開ブランチに保全された記録があるが、公開済み分は上記5件として扱う。
- 本巡回ではサイト変更・公開は行っていない（読み取り専用の取り込みのみ、public/ には触れていない）。
- 残キュー：プロンプトバッテリーの実測、Search Console／Bing Webmaster の所有権確認、GBPのオーナー確認は不変。スプリントは終了日なしの常時運用中。

## 公開 2026-12-04（第25〜61弾＋origin/main の統合・本番push）

本人の「origin/mainとの統合・/plan 301修正を含めて本番へpushしてください」を受けて、`d50d03e`（第61弾）に origin/main（`6e3c91a`・Museの r95〜r108）を統合してから1回だけ push した。

1. **統合の方針**: 5日ぶんの二重開発だったため、衝突したページは「第25〜61弾のページを土台に、origin側だけにある節（新設セクション・CTA・FAQ・フッターの目的別リンク）を取り込む」形で解消した。同種の見出しを持つ節は重複を避けて取り込まない。JSON-LDはページ内の表示Q&Aに合わせて再生成し、`<h1>`は重複させない。
2. **`/plan` 301**: origin 側に残っていた `/plan  /pricing/  301` は統合時に採用せず（`/plan/` の7ページを存続）、さらに `/specialty/kyutei/` への301も外した。統合後は `/specialty/kyutei/` と `/specialty/kyutei-juku/` の両方が実ページとして存在するため、301は実ページを潰す。
3. **取り込み**: `_redirects`（PH-2の `/results`・`/staff`・`/reviews`・`/hyoban` を追加）、`build.py`（Datasetの `isBasedOn`、llms.txtは第61弾のグルーピングを維持）、`tools/related_links_r31.py`（originの4ページ分のリンク定義を追加）、`tools/generate_todai_math_r30.py`（スキーマのコメントとlicense維持）。
4. **統合後の補修**: 194ページに第61弾の制作体制表記・JSON-LDを適用（`s61_editorial.py`）、130ページに静的追従バー（`r27-sticky`）、140ページに記事中盤のLINE相談カードを補い、旧帝大・MARCH・関関同立のパンくず名称を画面表示に合わせた。資産は `fingerprint_assets_r17.py` で再採番し `_headers` を作り直した。
5. **検査（すべてPASS）**: `build.py --check`（sitemap 684URL・HTML 685ページ・.md 684本・feed 413件）・`seo_guard_r17` errors 0・`validate_release_r23` 685ページ・`seo_aio_meo_audit` 82/82（FAIL 0・WARN 3）・`s58_audit` FAIL 0・`s59_audit` FAIL 0・`s61_editorial --check` 未適用0・`s61_pages --check` 未適用0・`seo_deep_audit_r32` 55 PASS/7 WARN/0 FAIL。
6. **申し送り**: ①`/referral/`（originの紹介プログラム）は `/site-map/` から導線を追加して孤立を解消したが、`/pricing/` や `/faq/` からの文脈リンクは未設置。②`/specialty/kyutei/` と `/specialty/kyutei-juku/` が併存するため、どちらを正規にするか（統合 or canonical整理）は次の判断事項。③originのページのうち、記事中盤CTAを当てた140ページは文面が汎用（`mid-generic`）なので、必要ならページ別のプリフィル文面に置き換える。
5. **検査（すべてPASS）**: `build.py --check`（sitemap 684URL・HTML 685ページ・.md 684本・feed 413件）・`seo_guard_r17` errors 0・`validate_release_r23` 685ページ・`seo_aio_meo_audit` 82/82（FAIL 0・WARN 3）・`s58_audit` FAIL 0・`s59_audit` FAIL 0・`s61_editorial --check` 未適用0・`s61_pages --check` 未適用0・`seo_deep_audit_r32` 55 PASS/7 WARN/0 FAIL。
6. **申し送り**: ①`/referral/`（originの紹介プログラム）は `/site-map/` から導線を追加して孤立を解消したが、`/pricing/` や `/faq/` からの文脈リンクは未設置。②`/specialty/kyutei/` と `/specialty/kyutei-juku/` が併存するため、どちらを正規にするか（統合 or canonical整理）は次の判断事項。③originのページのうち、記事中盤CTAを当てた140ページは文面が汎用（`mid-generic`）なので、必要ならページ別のプリフィル文面に置き換える。

## 2026-12-04 22:30 JST d114（Duet・点検82観点と修正、未公開・本人の公開了承待ち）
- 点検: `python3 tools/d114_audit.py --md OUT.md`（82観点・実測のみ）。適用: `python3 tools/d114_fix.py`（冪等、`--check` あり）。
- 実測: 強い 66・弱い 16 → 強い 78・弱い 4（origin/main dc29c1ab 基準）。
- 変更: 理科の範囲表記（103ページ・build.py の llms/facts 文面・生成元3本、r101 の規則を再利用）／共食い題名6件の改題（東京科学大に「対策の塾選び」）／都道府県46ページの title を「〇〇の大学受験オンライン塾｜…」へ（prefecture_data_r24.py も）／/study-guides/ の重複 ItemList を外し 236KB・未掲載7本をカード化／被リンク不足ガイドへ関連記事から追加・/referral/・/naming/ を料金とFAQの本文から案内／online-juku-demerit に r31 関連記事・r27 カードと追従バー・r101 目印／FAQ の構造化データにだけあった3問を画面に表示／HSTS を netlify_headers_base_r17.txt に追加／中身が同じで印の合う資産へ参照を移す（2本）。
- 既存の FAIL（s58 10件・s59 2件・s61 各1件）は origin/main と同じで、今回は増やしていない。
- 残る弱い4: GBP の URL（本人のみ）／問い合わせページの電話・メール（方針の確認待ち）／llms.txt 249KB（全ページ列挙の設計を維持）／一次情報リンクのない学習ガイド 150本（長期）。

# 第62弾（2026-12-05 03:00〜・Pickle・ローカル待機／pushなし）

- ローカルコミット: `ac27b83`（`main`。pushはしていない）

依頼: `scheduled-actions/🚀-黒田塾サイト継続改善` の日次枠。手順2のキーワード実測（`seo-5steps-keyword-plan.md`）で
最大の穴とされた**大学受験「塾なし」**の受け皿を新設した（中学受験用の `/chugaku-juken/juku-nashi/` に
誤マッチしていた15語以上の受け皿）。

## 1. 新規 `/daigaku-juken/juku-nashi/`（本文7,627字）

- title: 「大学受験を塾なしで進める｜7類型の判断と独学の限界｜黒田塾」（31字）／descriptionは実測語「塾なし」「塾なし 割合」を含む。
- 構成: 結論ボックス（約180字）＋要点5＋目次。H2は8節。
  ①塾なしで合格する人の割合は、公的統計では分からない／②塾なしで足りなくなるのは「判断」と「添削」／
  ③東大・京大は、塾なしで届くか／④早慶・MARCH・関関同立は、併願の設計が要る／⑤医学部は、理科の分担を決める／
  ⑥共通テスト利用なら、塾なしでも足りる場合／⑦独学の限界を確かめる3つの記録／⑧塾なしに足すなら、単発の添削とスポット相談から。
- 比較表4本: 「塾なし」で分かること・分からないこと／独学でできること・あいまいになりやすいこと／
  東大・京大の確認点／関関同立4大学の文系3教科の総点と英語配点（第59弾の2027年度要項ベースの表を再利用、新しい数値の主張は足していない）。
- 一次情報 `#genba`（`div.jp-scene`。第61弾の体裁）: 「塾なし 東大」で参考書を10冊そろえて2周目に入らない／判定だけで失点を分類しない／
  自分で丸付けして部分点を甘く数える、の3つ。
- Answer Island 8か所（各H2直下・40〜60字）、FAQ 7問（本文とFAQPageが同一配列）、LINE CTA 3か所（ヘッダー・記事中盤・追従バー）＋
  「2分のAI診断」、制作・監修フッターとJSON-LD（Article / WebPage / BreadcrumbList / FAQPage、`publishingPrinciples`・`reviewedBy`）。
- 内部リンク14本（8〜14本の枠内）: /daigaku-juken/・/daigaku-juken/tensaku/・/todai-juku/・/specialty/kyodai-juku/・
  /specialty/sokei-juku/・/specialty/march-juku/・/specialty/kankandoritsu-juku/・/specialty/igakubu-juku/・
  /daigaku-juken/kyotsu-test/・/daigaku-juken/ronin/・/study-guides/dokugaku-susumekata/・/daigaku-juken/keikaku/・/shindan/・/contact/。

## 2. 数値の扱い

「塾なしで合格する割合」は**数値を出さず**、学校基本調査＝進学者数、子供の学習費調査＝学習費の平均で、
塾の有無と合否のクロスは公表されていないと明記。塾の合格者数は母数が異なるため割合に使わない、と表にした。
関関同立の配点は既存ページと同じ2027年度要項・入試ガイドで確認した範囲のみ（合格最低点・偏差値・他塾の相場は書いていない）。

## 3. 内部リンク（新ページへ）

- 文脈段落（FAQ直前に `s62:juku-nashi-link`、9ページ）: /chugaku-juken/juku-nashi/・/todai-juku/・/specialty/sokei-juku/・
  /specialty/march-juku/・/specialty/kankandoritsu-juku/・/specialty/igakubu-juku/・/daigaku-juken/ronin/・/juku/・
  /study-guides/dokugaku-susumekata/（大学群のページは `#sec-3`〜`#sec-5` へ直リンク）。
- 一覧: /daigaku-juken/ の記事一覧（`s62:hub`）と /site-map/ の大学受験セクション（`s62:sitemap`）に1行ずつ。

## 4. 生成物・AIO

- `build.py`: `DAIGAKU_PATHS` に `/daigaku-juken/juku-nashi/` を追加。`facts.json` のQ&Aを 261→**264問**
  （塾なしで合格できるか／割合は公的統計で分かるか／塾を足す判断は何で決めるか）。
- sitemap 687→**688 URL**、feed 417件、llms.txt の「大学受験」群に1行、llms-full.txt、`.md` 688本（新ページのMarkdown版を含む）。

## 5. 検証（すべてローカル・PASS）

- `python3 build.py --check` → SEO checks passed（688URL・689ページ・688MD・feed 417）
- `python3 tools/seo_guard_r17.py` → html_pages 689 / sitemap_urls 688 / errors 0
- `python3 tools/validate_release_r23.py` → 689ページ通過
- `python3 tools/seo_aio_meo_audit.py` → **PASS 78 / WARN 4 / FAIL 0**（WARNは既存: #35 被リンク3未満6件、#15 /study-guides/、#64 /terms/、#75 学習ガイド12本）
- `python3 tools/seo_deep_audit_r32.py` → **PASS 54 / WARN 8 / FAIL 0**（WARNは既存の配信・被リンク・title幅）
- `s58_audit` FAIL 0・`s59_audit` FAIL 0・`s61_editorial --check` 未適用0・`s61_pages --check` 未適用0・`s48_line_cta --check` 更新0（固定バー685）・
  `table_class_r34 --check` 0ページ/0箇所・`line_cro_r28 --check` 更新0・`ga4_r28 --check` 不足0

## 6. 副産物（既存ページの表崩れ）

`table_class_r34.py` の初回実行で、/specialty/sophia/ と /specialty/seisei-meigaku/ の表が1つずつ `.table-scroll` の外にあったため、
同ツールの修正（`div.table-scroll` の付与のみ・内容変更なし）を適用した。両ページとも検査は0件になった。

## 7. 線引き

料金5プラン（24,000／30,000／54,990／79,990／104,990円）・単発3,000円・スポット12,000円は不変。
住所・電話非表示（オンライン専業）、虚偽実績・架空の口コミ・ランキングなし、大学二次試験レベルの理科は指導対象外を本文に明記。

## 8. 申し送り

- **push していない**。ローカル `main` に第62弾の1コミットを積んだだけ（`origin/main` は cb6242c のまま）。
- `r46_links.py --check` が `study-guides/index.html` のカード1件を「未追加」と報告する（origin の r110 ガイド由来。今回の変更とは無関係）。
- 住み分け: `/study-guides/dokugaku-susumekata/` は「独学の進め方」、本ページは「類型ごとに塾なしで届くかと限界の確かめ方」。本ページからガイドへリンクし、ガイドからも逆リンクを張った。
- 次弾候補: 手順2の新規候補2〜4（`/study-guides/kou3-jukudai/`・`/chugaku-juken/kobetsu-dake/`・赤本のH2追記）。

---

# 第63弾（2026-12-05）「大学名・大学群＋塾」のカニバリ解消

## 1. 発端と、なぜ「march塾」で出なかったか

黒田さんの指摘:「march塾で検索しても黒田塾が出てこない。大学名・大学群+塾、塾、とりあえず、それぞれで広告をのぞいて上位表示されるように」。

**外部要因（時間）**: 本番公開は 2026-12-04 17:44。Googleの再クロール・再評価に数日〜数週かかる段階で、
今回の公開分の多くはまだ順位に反映されていない。

**サイト内部の構造要因（こちらが主因）**: 「〇〇 塾」の受け皿が2種類あり、**塾アンカーが専門対策ページを指していた**。

| ページ | 役割 | 塾アンカーでの被リンク（第63弾前 → 後） |
| --- | --- | --- |
| /specialty/march-juku/ | 塾選び | **14 → 537** |
| /specialty/kyodai-juku/ | 塾選び | **8 → 526** |
| /specialty/kankandoritsu-juku/ | 塾選び | **20 → 533** |
| /specialty/kyutei-juku/ | 塾選び | 72 → 566 |
| /specialty/march/ | 専門対策 | 516 → 102 |
| /specialty/kyodai/ | 専門対策 | 516 → 53 |
| /specialty/kankandoritsu/ | 専門対策 | 509 → 94 |

原因は2か所。(1) 全ページのフッター「目的から塾を探す」（470ページ）が
`MARCH対策の塾`→`/specialty/march/`、`京大対策の塾`→`/specialty/kyodai/`、
`関関同立対策の塾`→`/specialty/kankandoritsu/` を指していた（Muse の r86/r82 由来）。
(2) 大学群ブロック `#r82-group-juku`（19ページ）も同じ向き先。
結果、塾の語で評価されるのは title に「塾」を持たない専門対策ページで、
塾ページは site 内でほぼ孤立していた。あわせて /specialty/kyutei/ の title が
「旧帝大対策の**塾**」で /specialty/kyutei-juku/ と共食いしていた。

## 2. 第63弾でやったこと

**① アンカーの向き先を統一（主戦場の明確化）**
- 全470ページのフッターを塾ページ8本に再構成:
  東大の塾／京大の塾／早慶対策の塾／**MARCH塾**／関関同立の塾／旧帝大の塾／医学部の塾／
  中学受験・補習・地方（従来どおり）。
- 大学群ブロック（19ページ、`#r82-group-juku`）は塾ページ8本を主、専門対策を副のリンクに。
- 残存していた「〇〇対策の塾」アンカー37ページも塾ページへ。
- 専門対策4ページ（/specialty/march/・kyodai/・kankandoritsu/・kyutei/）の冒頭に
  「塾を探している場合は〇〇塾へ」の導線を追加（`s63:route`）。

**② 主戦場ページの title・H1・説明文（すべて「〇〇塾」を語頭に）**

| URL | 新 title |
| --- | --- |
| /specialty/march-juku/ | MARCH塾｜MARCH・GMARCHの塾の選び方と費用｜黒田塾 |
| /specialty/sokei-juku/ | 早慶塾｜早稲田・慶應の塾を学部と方式で選ぶ｜黒田塾 |
| /todai-juku/ | 東大塾｜東大受験の塾を東大卒の直接指導で選ぶ｜黒田塾 |
| /specialty/kyodai-juku/ | 京大塾｜配点と記述の添削で選ぶ京都大学の塾｜黒田塾 |
| /specialty/kankandoritsu-juku/ | 関関同立塾｜4大学の配点と日程から塾を選ぶ｜黒田塾 |
| /specialty/kyutei-juku/ | 旧帝大の塾｜7大学の配点から塾の使い方を選ぶ｜黒田塾 |
| /specialty/kyutei/ | 旧帝大の専門対策｜7大学の二次試験と配点の確認｜黒田塾（塾を外す） |
| /specialty/nitto-komasen/ | 日東駒専の塾｜基礎の精度から塾の使い方を選ぶ｜黒田塾 |

**③ 節の追加（18本・すべて Answer Island 40〜60字付き）**
- **塾を選ぶ5つの比較基準**表（基準／見るポイント／黒田塾の場合）:
  MARCH塾・早慶塾・京大塾・関関同立塾・日東駒専の塾。ランキングは作らない旨を明記。
- **大学別に塾を選ぶ**表（行にアンカーID）: MARCH5大学（明治/青学/立教/中央/法政）、
  早慶2校、関関同立4大学（2027年度要項の総点・英語配点を再掲）、旧帝大7大学。
- **塾なしで進める場合**: MARCH・早慶・京大・東大・関関同立・旧帝大・医学部・地方国公立
  （/daigaku-juken/juku-nashi/ の該当節へ直リンク）。
- **いつから・費用**: 「MARCH塾は、いつから通うか」「MARCH塾の費用は、何で決まるか」
  「早慶塾は、いつから通うか（併願と、始める時期）」「京大塾は、いつから通うか」
  「関関同立塾は、いつから通うか」「東大塾の費用は、月額と添削で分けて見る」（料金表）。
  既存H2 7本をサジェスト語へ引き上げ、`<nav class="toc">` のラベルも同期。
- GMARCH（学習院を含む6校）の取りこぼし対策として、MARCH塾に学習院大学への導線を追加。
- `s59_generate.py` の ISLANDS に新設節9件を追加・改名3件（s59_audit の Island 数と一致）。

**④ 「塾 とりあえず」の1ページ化**
- 主戦場は `/study-guides/juku-toriaezu/`。title「とりあえず塾｜何から決めるか、意味がないと言われる理由」、
  H1「とりあえず塾。…」に変更し、H2「「とりあえず塾」は、意味がないと言われる理由」
  「とりあえず入った塾を、1か月で見直す」を追加。
- `/nantonaku/toriaezu/` は title「入塾前に確かめる5つ｜体験授業で聞くことと予算の見方」、
  H1「塾に入る前に、確かめる5つ」へ変え、**入塾前チェック**の役割に分離（削除・301はしていない）。
- 「塾 なんとなく通う」は既存 `/nantonaku/`（8,818字）が受け持つ。相互リンクを整理。

**⑤ 内部リンクの集中**
- 個別大学16ページ（明治/青学/立教/中央/法政/早稲田/慶應/同志社/立命館/関学/関大/
  北大/東北/名古屋/大阪/九大）から、主戦場ページの大学別行へ
  「〇〇大学の塾」のアンカーテキストでリンク。

## 3. 検証（すべてローカル・FAIL 0）

- `build.py --check` → SEO checks passed（**688 URL**・689ページ・688MD・feed 417）
- `seo_guard_r17.py` → errors 0 ／ `validate_release_r23.py` → 689ページ通過
- `seo_aio_meo_audit.py` → **PASS 78 / WARN 4 / FAIL 0**（WARNは第62弾と同一）
- `seo_deep_audit_r32.py` → **PASS 54 / WARN 8 / FAIL 0**（WARNは第62弾と同一）
- `s58_audit` FAIL 0 ／ `s59_audit` FAIL 0 ／ `s61_editorial --check` 未適用0 ／ `s61_pages --check` 未適用0

## 4. 線引き（不変）

料金5プラン（24,000／30,000／54,990／79,990／104,990円・税込・月4セット）・単発添削3,000円・
スポット相談12,000円・体験授業3,000円・入塾金なし。振替・解約・休会は「契約前に個別に共有」と明記し、
「無料」「無制限」とは書いていない。住所・電話は非表示（オンライン専業）。ランキング・偏差値・
他塾の相場・架空の合格実績・口コミは不使用。大学二次試験レベルの理科は指導対象外。

## 5. 申し送り

- **push していない**。ローカル `main` の `2ed59244`（記録コミットは次）。`origin/main` は `118f7a0a` で
  5コミット先行（r111〜r114 と d114 公開分）。統合時は `docs/push-checklist.md` の手順で
  `git merge origin/main` → 削除ファイル0・`/plan` 301・全検査を確認してから1回で push。
- 効果測定: 公開後2〜4週間で GSC の「march 塾」「京大 塾」「関関同立 塾」「塾 とりあえず」の
  表示・順位を確認する。内部リンクの向き先を変えた直後は、専門対策ページ
  （/specialty/march/・kyodai/・kankandoritsu/）の順位が一時的に下がる可能性がある。
- 次弾候補: 専門対策ページ側の H2 に残る「塾」訴求（/specialty/march/ の「MARCH受験の塾選びの結論」等）を
  塾ページへ寄せる整理。日東駒専・成成明学の大学別「塾」行の追加。

## 6. 統合の準備（2026-12-05 16:10時点・リハーサル実施）

`origin/main` は同日さらに進み `e41227a4`（**r115〜r123 を公開・本人の指示 2026-12-05**、6コミット先行）。
ローカルは4コミット先行。r123 は「主要5ページのクエリ対応徹底改造」で、今回こちらが直した
ページの title/H1 を一部書き換えている（とくに `/specialty/march/` を「MARCH対策の塾」に、
`/study-guides/juku-toriaezu/` を「とりあえず塾を探し始めたら」に変更、FAQ追加）。

**捨てブランチで統合をリハーサルした結果（main は変更していない）**:

1. `git merge origin/main` → 競合 **95ファイル**（HTML/MD 91＋生成物4）。同じページを双方が1行HTMLで書き換えているため、
   自動マージは不可。
2. 競合は **すべて origin 側（--theirs）で解消**し、`python3 tools/s63_pages.py` を再実行して
   第63弾の構造（フッター・大学群ブロック・アンカー・節・title）を上から当て直す。
3. この再適用で必要になった処理を s63_pages.py に追加した:
   - **Islandの補完**: origin の r117〜r123 が足した H2 14本（/todai-juku/・/sokei-juku/・/kyodai/・/kankandoritsu/・
     /specialty/suisen/ 5本・/specialty/sogogata/ 5本）に 40〜60字の Answer Island を補う。
   - **専門対策ページの title から「塾」を外す再適用**: マージで `/specialty/march/`「MARCH対策の塾」・
     `/specialty/kankandoritsu/`「関関同立の塾・専門対策」が戻るため、専門対策の名前へ戻す。
   - `s59_audit` の Island 数チェックを `!=` → `<`（余分な Island は欠落ではない）。
4. リハーサル後の検証は **すべて FAIL 0**: build（**690ページ・689 URL**・689MD・feed 418）／
   seo_guard errors 0／validate 690ページ／aio_meo **PASS 81 / WARN 1 / FAIL 0**／deep **PASS 56 / WARN 6 / FAIL 0**／
   s58 FAIL 0／s59 FAIL 0。
   被リンクは MARCH塾 539・京大塾 528・関関同立塾 535・旧帝大の塾 568・早慶塾 553・東大塾 1,239。

**統合時の判断が要る点（要確認）**: 「MARCH 塾」の主戦場を `/specialty/march-juku/`（こちら）とするか、
r123 が title を「MARCH対策の塾」にした `/specialty/march/` とするか。両方に塾タイトルを置くと共食いが戻る。
第63弾の方針は前者（塾ページに統一し、専門対策は対策の名前で残す）。

# 本番公開 2026-12-05（第62・63弾＋origin/main r115〜r123 の統合、1回push）

本人の承認「第63弾をorigin/mainと統合し、全監査PASSのうえ本番へpushしてください」を受けて実行した。

## 1. 統合

- 起点: ローカル `main` = `ac27b83`（第62弾）＋`2ed59244`（第63弾）＋記録2本（ahead 6）／`origin/main` = `e41227a4`（r115〜r123・本日公開分、behind 6）。
- `coordination/status-seo.md` は origin 側の記録（第25〜61弾統合・d114）を土台に、第62弾・第63弾・リハーサルの節を残して併合した。
- 競合 **95ファイル**（HTML/MD 91＋`sitemap.xml`・`feed.xml`・`llms.txt`・`llms-full.txt`）は、リハーサル通り **すべて origin 側（--theirs）** で解消した。
- そのうえで `tools/s62_pages.py` → `tools/s63_pages.py` を再実行し、第62弾の `/daigaku-juken/juku-nashi/` と文脈リンク9本（競合で落ちた `/todai-juku/`・`/specialty/sokei-juku/`・`/specialty/igakubu-juku/`・`/study-guides/dokugaku-susumekata/` を含む）、第63弾のフッター・大学群ブロック（`#r82-group-juku`）・アンカー・節・title を上から当て直した。origin の r117〜r123 が足した H2 14本には Answer Island を補完した。
- 第63弾の再適用で、r123 が戻していた `/specialty/march/`「MARCH対策の塾」等の専門対策タイトルは「MARCH専門対策」へ、`/study-guides/juku-toriaezu/` は「とりあえず塾｜…」へ戻した。
- 追加補修: 統合で 1ページずつ未適用になっていた `s61_editorial`（JSON-LD）と `s61_pages`（`/study-guides/kyotsu-english-time/` のH1）を適用した。

## 2. 判断した点

- **「MARCH 塾」の主戦場は `/specialty/march-juku/`**（第63弾の方針）。専門対策ページ（`/specialty/march/`・`/specialty/kyodai/`・`/specialty/kankandoritsu/`・`/specialty/kyutei/`）からは「塾」を外し、塾の語は塾ページ8本に集約する。r123 は `/specialty/march/` を「MARCH対策の塾」にしていたが、両方に塾タイトルを置くと共食いが戻るため採用しなかった。

## 3. 検証（すべて FAIL 0）

- `build.py --check` → SEO checks passed（**689 URL・690ページ・689MD・feed 418**、facts.json Q&A 264問）
- `seo_guard_r17` → html_pages 690 / sitemap_urls 689 / **errors 0**
- `validate_release_r23` → 690ページ通過
- `seo_aio_meo_audit` → **PASS 81 / WARN 1 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 56 / WARN 6 / FAIL 0**
- `s58_audit` FAIL 0 ／ `s59_audit` FAIL 0 ／ `s61_editorial --check` 未適用0 ／ `s61_pages --check` 未適用0 ／ `s62_pages --check` PASS ／ `s63_pages --check` 差分なし
- origin 側のページ消失 0（`git diff --diff-filter=D --name-only origin/main` が空）。`/plan` 301 は入っていない。`_redirects` の行き先はすべて実在。

## 4. 公開

- push は **1回のみ**（Netlifyデプロイ枠の節約）。統合コミットのハッシュと反映実測は `scheduled-actions/🚀-黒田塾サイト継続改善/notes.md` に記録した。
- 公開後の実測（トップ・sitemap・`/specialty/march-juku/`・`/specialty/march/`・`/study-guides/juku-toriaezu/`・`/daigaku-juken/juku-nashi/`）と IndexNow 送信は同 notes.md。

## 5. 追補統合（push直前に origin が r124 `07207022` まで進行）

初回の push が `! [rejected] (fetch first)` で弾かれ（デプロイは発生していない）、`origin/main` が `r124`（50項目超の再監査と弱点修正・本人の指示 2026-12-05）まで進んでいたため、`07207022` を追補で統合した。

- 競合6ファイル（`/juku/`・`/specialty/march/`・`/specialty/sogogata/`・`/specialty/suisen/`・`sitemap.xml` と `.md`）は今回も origin 側で解消し、s62 → s63 → s61 を再適用。
- s63 に2点の補修を足した: ① origin が H1 を書き換えていた場合も s63 の見出しへ寄せる（`old_h1_alt`。`/specialty/sokei-juku/` の「早慶受験の塾。…」→「早慶塾。…」で深掘り監査 #123 の不一致を解消）② r124 が新設した H2「公的情報の確認先」（`/specialty/sogogata/`・`/specialty/suisen/`）へ Answer Island を補完（`s58_audit` の2件の FAIL を解消）。
- r124 がトップページの JSON-LD `dateModified` だけ 2026-12-05 に上げ、`last-modified` meta が 2026-11-30 のままだったため（深掘り監査 #115 の FAIL 1件）、meta を 2026-12-05 に揃えた。
- 追補後の検証: build 689 URL・690ページ・689MD・feed 418／seo_guard errors 0／validate 690ページ／aio **PASS 81 / WARN 1 / FAIL 0**／deep **PASS 57 / WARN 5 / FAIL 0**／s58 FAIL 0／s59 FAIL 0／s61 未適用0／origin 側のページ消失 0。


# d115〜d117（2026-12-05 2026-12-05 16:12 JST 時点・ローカルのみ・未push）

ブランチ `d118`（`deb6ac78`）＝ origin/main `722f40b9` の上に再構成。第63弾・r124 と重なる部分は外した。

- d115: 単独の大学・学部の専門対策ページ 40本の題名「〇〇大学の専門対策｜」→「〇〇大学対策の塾｜」（大学別の塾ページが別にある京大・九州・東北と、題名に塾を含む早稲田本体・上智・慶應は除外）。`/daigaku-juken/online/` を「大学受験のオンライン塾｜…」。大学群の塾ページ（第63弾の担当）と塾リンクの向け先には触れない（s63_pages.py の LEFTOVER パターンを壊さないため）。
- d116: `/futoko/`（不登校の子のオンライン個別指導）と `/hattatsu/`（発達障害・グレーゾーンの子の学習支援）を新設。診断・療育・医療的助言はしないと明記。既存13ページ＋トップ＋サイトマップから導線。
- d117: 大学・官公庁リンクのない学習ガイド 138本に「公的な情報源」1行（サイト内で既出の公式URLのみ）。d114 #46 強へ（なし 11/215）。
- 検証: build 691 URL・692ページ／seo_guard errors 0／validate 692／aio PASS 81 WARN 1 FAIL 0／deep PASS 57 WARN 5 FAIL 0／s58・s59 FAIL 0／s61・s63 --check 差分なし／削除ファイル 0。d114: 強78・弱4（#39 /junior-high-exam/ FAQ表示1/LD5 は r124 由来、#70 GBP、#72 contact にメールなし、#75 llms.txt）。
- 実測順位（Yahoo、ログインなし、広告除く）: MARCH 塾 約19位／塾 とりあえず 2位／早慶 塾・東大 塾 30位圏外／オンライン塾 大学受験 20位圏外。詳細は /mnt/project-files/kuroda-juku-seo/ranking-2026-12-05/README.md
- 注意: `tools/r101_line_markers.py` は引数なしだと適用される（472ページ書き換え）。確認は `--check`。

# d118（2026-12-06 06:56 JST・本番push）

本人の指示（2026-12-06 0:39）: 記事に中身を持たせ、実績と「こう進めます」が分かる信頼できるページに。本人の「公開して」（06:53）で公開。origin/main `ceb98e22`（r125〜r129）の上に再構成。

- `/nagare/`（黒田塾の進め方）を新設: 申し込み→無料相談30分→体験授業60分3,000円→プラン→90分授業・30分面談→計画の見直し→担当者と実績。数字はサイト既出のものだけ。
- 学習ガイド215本: 最初のH2の前に「この記事を書いた黒田塾について」。214本のFAQの前に「黒田塾で相談した場合の進め方」（6分野×3段階）。教材カタログは除外。
- r129（主要13ページ・ハブ25本の信頼ブロック）とは対象が重ならない。d118 は学習ガイドと /nagare/ が担当。
- 導線: pricing・contact・faq・cases・online-tutoring・for-parents・juku・about・トップ・サイトマップ。contact にメール、/junior-high-exam/ のFAQ h3 に class。
- 検証: 693ページ／seo_guard errors 0／validate 693／aio PASS 81 WARN 1／deep FAIL 0／d114 弱2（#70 GBP、#75 llms.txt）／削除 0。s58 FAIL 2・s59 FAIL 5 は origin/main（r129 の見出し変更）時点で同数、d118 由来ではない。

# d121（2026-12-06・本番push）

本人の指示（分析資料「50観点＋順位分析」に沿ってSEO強化）。Search Console 過去3か月の実数で対象を選んだ。

- 題名の書き直し 22本（`tools/d121_ctr.py` の TITLES・TERM_TITLES）: 表示が多く平均5〜10位なのにクリック率0〜1%台の学習ガイド・用語集・大学別ページ。検索語と本文の中身（表・手順）を題名にそろえた。数値の追加なし。生成元8本も同期。
- r133（同日 07:16 push）と重ならないよう、r133 が題名を変えた12本と sec-6 を足した用語集11本は d121 では触らない（`R133_TERMS`）。
- 用語集11本に手順の節（`tools/d121_terms_data.py`）: GSC「クロール済み - インデックス未登録」の用語集のうち r133 が加筆していない8本＋表示の多い3本（heigan・kobosei-suisen・hoketsu-gokaku）。実施要項の日程・74単位など一般に確かめられる事実と確認手順のみ。目印 `<!-- d121:terms -->`。
- 全ページのフッターに「状況から探す」（不登校・発達障害・塾なし大学/中学・通信制・進め方）と「ほかの大学の対策」（日東駒専・ICU・獨協・明治・慶應法）。目印 `<!-- d121:footer -->`。同じリンクがフッターにあれば出さない。
- robots.txt に `Disallow: /contact/?`（GSCの「代替ページ（canonical あり）」236件が contact?topic= だったため）。リンク自体と topic の読み取りは残す。
- d121 は後処理。用語集やフッターを生成し直すツールを走らせた後は `python3 tools/d121_ctr.py` を再実行。
- 検証: 693ページ／build --check OK／seo_guard errors 0／validate 693／aio・deep 0 FAIL／s58・s59 FAIL 0／削除 0。d114_fix --check の1件（online-juku-demerit）と r101 --check 947 は origin/main 時点で同じ。

# 第66・67弾の公開マージ（第68弾・2026-12-07 JST・本番push）

ローカル `main` の第66弾（GSC高表示低CTR 27ページ）・第67弾（主要28ページ）を origin と統合して公開。
ただし統合時点で `origin/main` が同日 **2回**進んでおり（`4cbd60fd` r148 14:10・`3147906f` r151〜r153 20:00）、
どちらも本人の同じ指示（「検索結果の見出しをもっと惹きつけられるものに」）による題名改革で **すでに本番反映済み**だった。

## 1. 競合の解消（origin 優先）

- 題名は origin（本番現行）を採る。第66弾の27本・第67弾の27本は origin の題名と54/55ページで重なり、
  そのまま適用すると r148・r152 が2〜6時間前に公開した題名の巻き戻しになり、r148 が明記する
  「公開後2週間の再測期間」も潰れる。第67弾の /contact/「無料相談30分」は r134 の45分統一と逆行する。
  → `tools/s66_ctr.py`・`tools/s67_titles.py` に `SUPERSEDED` を置き、題名は対象外にした（文面は残置）。
- robots は r134（12/6・技術SEO監査）が削除した `Disallow: /contact/?*` を復活させない
  （/contact/ は canonical を持つため、遮断するとGoogleがcanonicalを読めない）。d121 由来の遮断は r134 の判断を正とする。
- 本文の改善（第67弾のBODY 5件）は origin が触れていないため適用。

## 2. 今回入れた改善（`tools/s68_publish_20261207.py`・冪等）

- **head の整合**: r148・r152 が題名／説明文だけ差し替えて旧値のまま残した og:title・twitter:title・
  og/twitter description と、JSON-LD の `WebPage.name`・`Article.headline`・各 description を全ページで現行値に同期
  （107ページ・121箇所。site 全体で WebPage 95・Article 15 が不一致だった）。
- **第67弾の本文**: トップの事実バーに「合格指導は東大・早慶・MARCH・医学部など」／トップの大学群リンクを
  `/specialty/kyodai/`→`/specialty/kyodai-juku/`、`march`→`march-juku`、`kankandoritsu`→`kankandoritsu-juku` へ張り替え
  （内部リンクの評価を集客ハブへ）／トップに twitter:title・twitter:description を補完／
  `/specialty/keio/` の H1 を「慶應義塾大学専門対策。」に統一。
- **r151 の新規2本**（`/study-guides/shuchu-sumaho-kankyo/`・`/study-guides/sankosho-mondaisyu-susumekata/`）に
  他の学習ガイドと同じ記事中盤のLINE相談カード（`r27:cro-mid`）を設置（aio #70 FAIL／#72・#74 WARN を解消）。
- **トップの更新日**: `last-modified` meta を 2026-12-07 に（JSON-LD `dateModified` と一致。deep #115 FAIL を解消）。
- **監査の追随**: `tools/s59_audit.py` の除外見出しが r134 前の「無料相談（30分）…」のままで FAIL 2 になっていたため、
  45分の見出しも除外に追加（Island の対象ではない CTA 見出しのため）。

## 3. 検証

- `build.py --check` → SEO checks passed（**694 URL・695ページ・694MD・feed 423**）
- `seo_guard_r17` errors 0 ／ `validate_release_r23` 695ページ通過
- `seo_aio_meo_audit` → **PASS 79 / WARN 3 / FAIL 0** ／ `seo_deep_audit_r32` → **PASS 56 / WARN 6 / FAIL 0**
- `s58_audit` FAIL 0 ／ `s59_audit` FAIL 0 ／ `s61_editorial --check` 未適用0 ／ `s61_pages --check` 未適用0 ／
  `s63_pages --check` 差分なし ／ `s64_pages --check` 0 warnings ／ `s65_pages --check` 0適用 ／
  `s6465_merge_fix --check` 0適用 ／ `r148_title_reform --check`・`r152_title_reform2 --check` 差分なし ／
  `s66_ctr --check`・`s67_titles --check` 差分なし（題名は origin 採用のため対象外）
- origin 側のページ消失 0（`git diff --diff-filter=D --name-only origin/main` が空）

## 4. 次の課題（今回の公開では触っていない）

- **題名の頭が重複する組が12組**（d114 #32）。うち5組は同一大学の**ページ自体の重複**：
  `/specialty/march/`×`/specialty/march-juku/`、`/specialty/kyutei/`×`kyutei-juku`、
  `/specialty/kankandoritsu/`×`kankandoritsu-juku`、`/specialty/kyushu/`×`kyushu-dai`、`/specialty/tohoku/`×`tohoku-dai`。
  r148 が両方に「○○に強い黒田塾」型を入れたため共食いが戻っている。統合（301）か役割分担の設計が必要。
- 第66・67弾の題名は `SUPERSEDED` を外せば戻せる。r148・r152 の再測（2週間）後に、CTR で入れ替えを判断する。
- deep #121 title 66幅超 2件（`/chiho-juku/` 74・`/study-guides/kyotsu-1month-left/` 71）、#123 H1不一致16件は残。

## 5. 公開結果（2026-12-07 21:2x JST・記録のみ・pushなし）

- push は **1回のみ**: `3147906f..0c6c3db4`（統合コミット `0c6c3db4`）。ロールバック用タグ `backup/pre-s6667-merge-20261207`（`bae5ab75`）。
- 本番実測（デプロイ反映後）:
  - `/` HTTP 200・title「大学受験・中学受験のオンライン個別指導｜東大卒が全回担当｜黒田塾」・twitter:title/description あり・`last-modified 2026-12-07`
  - トップの事実バーに「合格指導は東大・早慶・MARCH・医学部など」、大学群の対策塾ナビが `/specialty/kyodai-juku/`・`march-juku`・`kankandoritsu-juku` へ（旧 `/specialty/march/` 等のテキストリンクは別ブロックに残存）
  - `/specialty/march-juku/`「MARCHに強い黒田塾｜MARCH合格実績多数の個別指導」／`/specialty/sokei-juku/`「早慶に強い黒田塾｜…」／`/todai-juku/`「東大に強い黒田塾｜…」（r148 の題名がそのまま本番）
  - `/specialty/keio/` H1「慶應義塾大学専門対策。」・`/study-guides/shuchu-sumaho-kankyo/`・`/study-guides/sankosho-mondaisyu-susumekata/` に `r27:cro-mid` カード、いずれも HTTP 200
  - 代表20URL HTTP 200（/specialty/・/pricing/・/contact/・/about/・/futoko/・/hattatsu/・/daigaku-juken/・/online-tutoring/・/juku/・/shindan/ ほか）
  - `/robots.txt` に `Disallow: /contact/` なし（r134どおり）／`/sitemap.xml` 694 URL（ローカルと一致）
- IndexNow: `api.indexnow.org` 200 OK・`www.bing.com` 200 OK（sitemap 全694 URL）

## 第68弾: r151新規ガイドの内部リンク補強・llms-full の694 URL完全同期（2026-12-08 03:00枠・ローカルのみ・未push）

- **起点（実測）**: ローカル `main` `712668da`（origin/main `0c6c3db4` の1つ先）。r151 の新規2本の被リンクは
  `/study-guides/shuchu-sumaho-kankyo/` が2本（`/study-guides/` と `/study-guides/seiseki-agaranai/` の記事末のみ、
  本文内1本）、`/study-guides/sankosho-mondaisyu-susumekata/` が3本（うち2本は `/study-guides/sogogata-jisseki-nai/`・
  `/study-guides/sokei-passing-score/` とテーマの遠いページ）。aio #35（被リンク3未満）4件・#75（学習ガイド被リンク5未満）
  14本・deep #120（本文内被リンク2未満）5件が残っていた。
- **題名は触らない**: r148（12/7 14:10）・r151〜153（12/7 20:00）のタイトル改革から2週間の再測期間中のため、
  `<title>`・H1・description は一切変更していない（第66・67弾の題名も `SUPERSEDED` のまま）。
- **1. 内部リンク（`tools/s68_guides_links.py`・冪等・`--check`）**: 34か所に本文中の1段落（`<!-- s68:xlink:* -->`）を追加。
  アンカーは具体的な語（「こちら」なし）。挿入位置は既存スプリントと同じ `d117:sources` の直前、無いページは
  `<nav aria-label="関連ページ">` の直前（いずれも `<main>` 内）。
  - r151ガイド①集中・スマホ・環境: `/study-guides/benkyou-shuukan/`・`jishu-kanri`・`chuugakusei-yaruki`・
    `yaruki-tatenaoshi`・`taicho-suimin-mental`・`juken-oya-dekirukoto`・`dokugaku-susumekata` から（被リンク 2→9、本文内9）。
  - r151ガイド②参考書・問題集: `/daigaku-juken/sankosho-route/`・`akabon-kakomon-tsukaikata`・`eitango-teichaku`・
    `math-self-solve`・`eizo-jugyo-tsukiaikata`・`kyotsu-kakomon`・`dokugaku-susumekata` から（3→10、本文内10）。
  - 被リンク5本未満の12本: `chihou-kokkouritsu-border`(4→5)・`chugaku-koritsu-ikkan`(3→5)・`juku-itsukara-daigaku`(4→5)・
    `juku-nantonaku`(4→5)・`kankandoritsu-eigo`(1→5)・`keio-keizai-a`(3→5)・`keio-law`(4→5)・`keio-sho-a`(4→5)・
    `koukou-chu1-chu2`(2→5)・`kyodai-tokushoku`(4→5)・`kyotsu-juku-hitsuyo`(4→5)・`online-juku-demerit`(2→5)。
    リンク元はテーマの近いハブ・ガイド（例: `kankandoritsu-eigo` は `/specialty/kankandoritsu/`・`kankandoritsu-juku`・
    `kankandoritsu-exam-subjects`・`kankandoritsu-juku-choosing`、`online-juku-demerit` は `juku-ikenai-online`・
    `online-vs-taimen`・`/online-tutoring/`）。
- **2. llms-full.txt の694 URL完全同期（`build.py` のバグ修正）**: 「どの節にも出てこないページ」の判定が
  `p.url not in body_so_far` の部分文字列一致だったため、`/study-guides/` が `/study-guides/xxx/` に、
  `/data/` が `/data/todai-bunkei-math-50years/` に飲まれ、ハブ2本が llms-full から落ちていた（実測: 未収録2本）。
  `_path_key()`（末尾スラッシュとクエリだけ正規化）で完全一致にし、2本を「そのほかの主要ページ」へ追加（232,682→232,969字）。
  `tools/seo_deep_audit_r32.py` #142 も同じ部分一致だったため完全一致に修正（未収録 0/694 を実際に検査できるようにした）。
- **3. `/terms/` の Speakable（`tools/s68_terms_aio.py`・冪等・`--check`）**: aio #64 が `/terms/` の1ページだけ WARN。
  他ページと同じ `cssSelector: ["h1", ".summary-box"]` に揃えるため、本文冒頭に「このページの要点」4行の
  `.summary-box` を追加し、WebPage ノードに `speakable` を追加（定義・用語・料金・日付は不変）。
- **監査（すべて FAIL 0 / errors 0）**: `build.py --check` SEO checks passed（694 URL・695ページ・694MD・feed 423）／
  `seo_guard_r17` errors 0／`validate_release_r23` 695ページ／
  **`seo_aio_meo_audit` PASS 82・WARN 0・FAIL 0（初の全項目PASS。#35・#64・#75 を解消）**／
  `seo_deep_audit_r32` PASS 57・WARN 5・FAIL 0（#120 を解消。残りは #104 CSS 69KB・#110 初期重量3件・
  #121 title 66超2件・#122 description 122字1件・#123 H1不一致16件）／`s58_audit`・`s59_audit` FAIL 0／
  `s61_editorial --check` 0／`s61_pages --check` 0／`s63_pages --check` 差分なし／`s64_pages --check` 36 steps 0 warnings／
  `s65_pages --check` 0適用／`s6465_merge_fix --check` 0適用／`s66_ctr --check` 0ページ／`s67_titles --check` 0／
  `s68_publish_20261207 --check` 0／`r148`・`r152` nothing to do／`d114_audit` 強い78・弱い4（#5 _redirects・
  #32 r148由来のtitle共食い12組・#70 GBP・#75 llms.txt 253KB。いずれも本弾の変更前から不変）。
- **触らなかった残件**: #121 title 幅（`/chiho-juku/` 74・`/study-guides/kyotsu-1month-left/` 71）・#122
  （`/specialty/keio-suisen/` 122字）はタイトル・説明文の再測期間中のため見送り。#123 H1不一致16件は H1 改稿を伴うため次弾以降。
  #104・#110 は CSS/画像の配信最適化で、内容の変更と切り離して扱う。
- **状態**: ローカル `main` に1コミットで待機（push なし）。公開は本人の指示があったときに1回で（Netlify デプロイ1回）。

## 第69弾（2026-12-08 21:00〜）「塾 オンライン」集中・共食い解消・クロール整理（ローカルのみ・未push）

起点：ローカル第68弾（`ee3b7407`）を `origin/main`（`a17c8ddc`・r154〜r166）へマージし、`tools/s68_*.py` を再適用してから着手。
マージは3ファイル（`chugaku-juken/tekisei-kensa`・`daigaku-juken/sankosho-route`・`study-guides/eitango-teichaku`）だけ競合し、
origin側（r166の更新日・本文）を採ってから s68 の文脈リンクを再適用した。

- **1. 「塾 オンライン／オンライン塾」の主戦場を `/online-tutoring/` に確定（`tools/s69_online_pillar.py`・冪等・`--check`）**
  - title「オンライン塾なら黒田塾｜大学受験のオンライン個別指導」とH1は既に主語がオンライン塾のため変更せず、
    本文に3節を追加：①3つの型（映像授業型・ライブ個別型・添削アプリ型）の比較表、②月額に含まれるもの／実費／別料金の表、
    ③端末（PC・タブレット・スマホ）とカメラの表。金額は `/pricing/` の公開値のみ（入会金なし・市販教材は実費・
    単発添削3,000円・スポット相談12,000円・体験授業3,000円）。映像授業型は「一般的な形態の説明」に留め、特定サービスの評価は書かない。
  - FAQ4問（映像授業との違い／スマホのみ可否／入会金・教材費／対象学年）を本文とFAQPage構造化データの両方に追加。
  - **共食いの解消**：`/area/` の title「大学受験のオンライン塾なら黒田塾｜全国47都道府県対応」が主戦場とほぼ同一だったため
    「対応エリア｜全国47都道府県から受講できるオンライン個別指導」へ変更（地域ハブの意図に限定）。
    `/chiho-juku/`（近くに塾がない）・`/daigaku-juken/online/`・`/chugaku-juken/online/`・`/koko-juken/online/`・
    `/hikaku/*`・`/study-guides/online-*` は別意図のスポークとして残した。
  - 内部リンク：「オンライン塾の受講案内」アンカーで、47都道府県ページ（`section#access` の末尾）と主要ハブ14本
    （`/juku/`・`/hikaku/`・`/hikaku/online-demerit/`・`/hikaku/yasui-online/`・`/hikaku/online-ryoukin/`・`/chiho-juku/`・`/area/`・
    `/daigaku-juken/`・`/daigaku-juken/online/`・`/chugaku-juken/`・`/chugaku-juken/online/`・`/koko-juken/online/`・
    `/study-guides/online-vs-taimen/`・`/study-guides/online-juku-demerit/`）から主戦場へ接続（61ページ）。
- **2. 同一大学の重複5組を役割で棲み分け（`tools/s69_dup_pairs.py`・冪等・`--check`）**
  - 対象と実測：`/specialty/march/`(59被リンク) と `march-juku`(482)、`kyutei/`(33) と `kyutei-juku`(480)、
    `kankandoritsu/`(81) と `kankandoritsu-juku`(489)、`kyushu/`(10) と `kyushu-dai`(477)、`tohoku/`(9) と `tohoku-dai`(478)。
    titleはいずれも先頭が同一（「◯◯に強い黒田塾」）で、-juku/-dai 側に site-wide の導線が集中していた。
  - 301統合はせず、**専門対策＝大学群ハブ／塾＝頼む範囲・費用・時期**で役割を分けた。理由：3組は本文に既に「違い」の節があり、
    27,000字規模の固有本文（塾選び・費用・時期）を削る損失が大きい。2組（kyushu・tohoku）は -dai 側に477本の導線があり、
    301は477ファイルのリンク差し替えと順位の付いたURLの消失を伴う。GSC未接続で同一クエリの実測がないため、統合の判断は保留した。
  - `-juku`/`-dai` 5ページの title を「◯◯塾をオンラインで｜…」型へ（「◯◯に強い黒田塾」は専門対策側に残し、r148・r166の見出し改革は巻き戻さない）。
    description は120字以内に収め、kyushu・tohoku は「役割の違い」節と相互リンクを追加。
- **3. `/contact/?topic=` の重複クロール対策（`tools/s69_contact_crawl.py`・冪等・`--check`）**
  - サイト内の `/contact/?topic=…` は3,291本・1,702種類のURL（695ページ全部）。canonical は `/contact/` を指しているが、
    発見・クロールは止まらないため、**URLは変えずに `rel="nofollow"`** を付けた（JSプリセット・遷移・CVR導線は不変）。
    robots.txt の `Disallow: /contact/?*` は使わない（r134で外した経緯、ブロックするとURLだけが残る）。
- **4. `/terms/` 72ページの品質底上げ（`tools/s69_terms_depth.py`＋`tools/s69_terms_data.py`・冪等・`--check`）**
  - 全72ページに固有の1節「この用語を、自分の受験計画に当てはめる」＝本文（用語言に固有・文脈リンク1本）＋確認項目3つを追加。
    本文は平均 2,029字 → 2,200字。用語の定義・料金・数値は変えず、更新日を 2026-12-08 に揃えた。
  - **孤立の解消（`tools/s69_terms_links.py`・冪等・`--check`）**：サイト全体で `/terms/` へ張られていたリンクは24本だけで、
    ほぼ全てが用語辞典の索引と兄弟用語からだった。主要20ページ（`/specialty/suisen/`・`/specialty/sogogata/`・`/university-exam/`・
    `shibou-riyusho`・`hyotei-heikin`・`kounai-senko`・`mensetsu-taisaku`・`shoronbun-kakikata`・`kyotsu-riyo-nyushi`・`heiganko-kimekata`・
    `gokaku-happyo-tetsuzuki`・`koubo-suisen-taisaku`・`shiteikou-hyotei-tarinai`・`sogogata-jisseki-nai`・`chugaku-koritsu-ikkan`・
    `naishin-keisan`・`futoko-daigaku-juken`・`kounin-daigaku-juken`・`/specialty/tsushin-kou/`・`/specialty/kaigai/`）から
    「用語の意味は〜」の形で文脈リンクを追加し、**外部被リンク 24 → 68本**。読み手がその場で定義に戻れる導線にした。
- **5. origin側r154の新規ページの監査FAIL解消（`tools/s69_otona_fix.py`）**
  - `/study-guides/otona-sugaku-manabinaoshi/` が #70（相談カード未設置・FAIL）と #35/#75（被リンク2本・WARN）だったため、
    r27相談カードを追加し、テーマの近い4本（`dokugaku-susumekata`・`math-self-solve`・`weekly-study-plan`・`benkyou-shuukan`）
    から文脈リンクを追加して被リンク6本にした。
- **監査（すべて FAIL 0）**：`build.py --check` SEO checks passed（695 URL・696ページ・695MD・feed 424）／
  `seo_guard_r17` errors 0／`validate_release_r23` 696ページ PASS／
  **`seo_aio_meo_audit` PASS 82・WARN 0・FAIL 0**／`seo_deep_audit_r32` PASS 57・WARN 5・FAIL 0／
  `s58_audit`・`s59_audit` FAIL 0／`s61_editorial --check` 0／`s61_pages --check` 0／
  `d114_audit` 強い78・弱い4（#5 _redirects のワイルドカード・#21 title 33字超・#82 代表者名4ページ。いずれも本弾前から不変）。
  deep の残り5件は #104 CSS重量（`/contact/`）・#110 初期重量3件（`/`・`/about/`・`/study-guides/`）・
  #121 title幅4件・#122 description 1件（`/specialty/keio-suisen/`）・#123 H1不一致19件（r166の194ページ改題に由来）。
- **状態**：ローカル `main` に3コミット（統合・第69弾-1/3・第69弾-2/4）。**push はしていない**。
  公開する場合は `docs/push-checklist.md` の順で1回のpushにまとめる（Netlify デプロイ1回）。


## d122（2026-12-08 JST）「塾 オンライン」の受け皿づくり
- 計測: Yahoo!検索（ログアウト）「塾 オンライン」1〜2ページ目に kurodaschool.jp なし。上位は大手塾公式と比較サイト。関連語は中学・中学受験・中学生。`site:` では /online-tutoring/ が先頭で、インデックス済み（約568件）。
- 変更（tools/d122_online_juku.py、--check あり）: /online-tutoring/ の題名・説明文・H1を小中高向けに（r148 の生成元データも同じ文言に同期）。学年・目的別の表を r169 の定義節の直後に追加（定義・選び方は r169 と重ねない）。学年別オンライン案内・関連ガイド11本からハブへ文脈リンク。全ページのフッター文言「オンライン受講」→「オンライン塾（個別指導）」（生成元4本も）。
- 数値は料金ページの既存値のみ。d114_audit・d114_fix --check は origin と同値。

## 公開結果（2026-12-08 22:2x JST）第68・69弾＋origin（r169・d122）の統合公開

- push は **1回のみ**: `1a5e0f00..3176dc70`（統合コミット `3176dc70`）。ロールバック用タグ `backup/pre-s6869-merge-20261208`（`f414745d`）。
- 前提: 作業開始時に `origin/main` が2コミット先行（`76075b61 r169`・`1a5e0f00 d122` = /online-tutoring/ 強化と全ページのフッター文言変更）。`docs/push-checklist.md` の順で統合した（`docs/push-playbook.md` は存在せず、実体はこのチェックリスト）。
- 統合: 699ページの生成物衝突は **origin を正**として解決 → `build.py` で再生成 → 第68・69弾の冪等スクリプト9本を再適用（`s68_publish_20261207`・`s68_terms_aio`・`s68_guides_links`・`s69_online_pillar`・`s69_contact_crawl`・`s69_dup_pairs`・`s69_terms_depth`・`s69_terms_links`・`s69_otona_fix`、すべて未適用 0）。origin 側ページの削除 0・`_redirects` の行き先欠落 0。
- 修正: `s69_online_pillar` の `MARK_TOC` が本文の `id="s69-online-types"` と衝突し、目次3項目が未挿入だったため、目次リンク `href="#s69-online-types"` の有無で判定するよう直して追加した（未適用 0 を確認）。
- 監査: `build.py --check` SEO checks passed（**695 URL・696ページ**・MD 695・feed 424）／`seo_guard_r17` errors 0／`validate_release_r23` 696ページ PASS／**`seo_aio_meo_audit` PASS 81・WARN 1・FAIL 0**／`s58_audit`・`s59_audit` PASS／`s61_editorial --check` 0／`s61_pages --check` 0／`d114_audit` 強い78・弱い4（本弾前から不変）。
  - WARN 1件は #80「主要集客ページの説明文に行動喚起語」＝`/online-tutoring/`。d122 の新しい説明文（「体験授業は1時間3,000円です。」で終わる）由来。消すには「無料相談45分」等を足す（次弾の候補。Museの文面なので今回は触っていない）。
- 本番実測（デプロイ反映後）: 代表18URL HTTP 200（`/`・`/online-tutoring/`・`/area/`・`/specialty/march/`・`/specialty/march-juku/`・`/terms/`・`/terms/ao-nyushi/`・`/terms/free-school/`・`/terms/tsushinsei-koko/`・`/study-guides/otona-sugaku-manabinaoshi/`・`/contact/`・`/pricing/`・`/about/`・`/chiho-juku/`・`/koko-juken/online/`・`/todai-juku/`・`/futoko/`・`/hattatsu/`、加えて`/specialty/tokyo/`）。
  - `/online-tutoring/`: title は d122 の「オンライン塾なら黒田塾｜小中高の個別指導を東大卒が全回担当」、s69 の3節（型比較・費用内訳・機材）＋目次3項＋FAQ 11問・FAQPage 11問が本番HTMLに存在。
  - `/area/`: title「対応エリア｜全国47都道府県から受講できるオンライン個別指導」（s69 で主戦場との共食いを解消）。
  - `/terms/`: summary-box と Speakable あり、terms 72ページすべてに固有節あり（`/terms/ao-nyushi/`・`/terms/tsushinsei-koko/` を実測）。47都道府県とハブに `s69:pillar-link` あり（`/specialty/tokyo/`・`/koko-juken/online/` を実測）。
  - `/study-guides/otona-sugaku-manabinaoshi/`: 相談カード `r27:cro-mid` あり・JSON-LD の WebPage 名が自ページの題名に一致（s68_publish の修正が反映）。
  - `/specialty/march-juku/`「MARCH塾をオンラインで｜頼む範囲・費用・始める時期」／`/specialty/march/`「MARCHに強い黒田塾｜5大学の専門対策と個別指導」（同一大学重複の棲み分けが本番）。
  - `https://kurodaschool.jp/sitemap.xml` = **695 URL**（ローカルの `public/sitemap.xml` と一致）。
- IndexNow: `api.indexnow.org` **200 OK**・`www.bing.com` **200 OK**（695 URL）。
- この記録は**ローカルのみ**（push していない）。次回の公開時に一緒に出る。

## 第70弾（2026-12-11 03:0x JST）検索結果・AI回答での見え方の欠陥を0に（ローカル完了・未push）

- 起点: 第69弾公開時（2026-12-08 22:20）に残った `aio #80`（`/online-tutoring/` の説明文に行動喚起がない）と `deep #121`（title 幅>66・4件）・`deep #122`（description 122字・1件）。
- 前提: ローカル `main` = `131e63c3`（公開済み `3176dc70` ＋記録）。`git fetch` は 403。本番の題名・説明文がローカルと異なるため origin には Muse の r174 以降の先行がある。今枠はローカルのみ（push/pull/merge なし）。ライブ `/` は HTTP 200。
- 実装 `tools/s70_serp_polish.py`（冪等・`--check`）:
  1. `/online-tutoring/` の説明文（113字）。d122 の事実（学年・全回担当・入塾金なし・授業のみ月額30,000円）はそのままで、末尾を「体験授業は1時間3,000円です。」→「45分の無料相談で次の7日を決めます。」に。meta／og／twitter／JSON-LD（WebPage・Service）の5か所を同時更新。生成元 `d122_online_juku.py` の `HUB_DESC` 末尾も同文へ（d122 --check を緑に保つ）。
  2. `/specialty/keio-suisen/` の説明文 122→116字。
  3. title 幅: `/chiho-juku/` 74→64・`/study-guides/kyotsu-1month-left/` 71→62・`/specialty/ochanomizu-eki/` 68→60・`/specialty/edogawabashi/` 68→60。先頭の主題語は不変で、head／OGP／JSON-LD を同一文字列に揃えた。
- 不変: 本文・H1・料金・購入条件・`/legal/`・`/privacy/`・オンライン専業方針・合格実績・更新日。`deep #123`（H1 が title の主題語を含まない19件）は r148・r166 の見出しの語り口を尊重して見送り。
- `fingerprint_assets_r17` が出した `/assets/analytics-r28.js` のハッシュ付き参照（696ページ・中身は同一）は、Muse 側の命名に合わせて元に戻し、コミットに含めていない。
- 監査: `build.py --check`（695 URL・696ページ・695MD・feed 424）／guard errors 0／validate 696ページ／**aio PASS 82・WARN 0・FAIL 0**／**deep PASS 59・WARN 3・FAIL 0**（残り #104・#110・#123）／s58・s59 FAIL 0／s61〜s70・d122 の `--check` すべて未適用0。
- 状態: ローカル `main` に1コミット。push なし。公開は承認後に origin 先行分を統合し、`s70` を最後に再適用してから1回で。

## 第71弾（2026-12-12）5〜10位帯のCTR・大学別57ページの主戦場導線・旧帝大ファクト（ローカル完了・未push）

- 起点: ローカル `main` = `43c6a030`（第70弾）。作業ツリーはクリーン。`push`・`pull --rebase`・`merge` は行っていない。
- 根拠: GSC 2026-09-30〜12-03（`downloads/gsc_perf/`）。5〜10位帯で**クリック0のまま残っていた**ページだけを対象にした（第66・67・70弾で題名を変えた27ページは再測期間中として除外）。
- **`tools/s71_serp.py`（冪等・`--check`）— 4ページの title/description**
  - `/specialty/kyutei/`（255表示・3クリック・7.42位。旧帝大 142表示/0クリック/6.01位・旧帝 54表示/0クリック/9.59位）: 「旧帝大対策の塾｜7大学の二次試験・配点の違いと確認手順」→「旧帝大の一覧と二次試験｜7大学の配点と確認手順」。**塾は `/specialty/kyutei-juku/` に任せ、共食いも解消**。説明文に「45分の無料相談」を追加。
  - `/juku/`（146表示・1クリック・0.68%・8.86位）: 「東大卒の塾長が教える個別指導塾の選び方｜料金・講師・添削の比較」→「大学受験の個別指導塾の選び方｜東大卒の塾長・料金と添削｜黒田塾」（検索語「大学受験」とブランド名を追加、第67弾の「東大卒の塾長」は維持）。
  - `/terms/kobosei-suisen/`（136表示・0クリック・9.69位。公募推薦ほか計95表示/0クリック）: 「公募制推薦とは？」→「**公募推薦**とは｜公募制推薦と指定校推薦の違い・出願条件の見方」。
  - `/study-guides/kounai-senko/`（103表示・0クリック・8.83位。校内選考とは 10表示/5.7位）: 「校内選考の基準と通らない時の対策」→「**校内選考とは**｜基準・時期と通らなかった時の切り替え先」。
  - head・OGP・twitter・image:alt・JSON-LD（WebPage/Article/Service）の全出現を同一文字列に統一。題名の表示幅 ≤66・説明文 ≤120字。H1・本文・料金・日付は不変。
- **`tools/s71_pillar_links.py`（冪等・`--check`）— 主戦場への文脈リンク 57ページ**
  - 実測: 本文中の `/online-tutoring/` リンクを持つページは **121/695**。`/suisen/*` 16・`/school/*` 15・学習ガイド上位は **0本**（ナビ・フッターのみ）。
  - 「黒田塾で…頼む場合」「塾で頼む範囲（英語の答案）」「黒田塾で相談した場合の進め方」等の節末（`</section>` 直前）に、ページの主題を織り込んだ1文＋「オンライン塾の受講案内」への文脈リンクを追加。**121 → 178ページ**。
  - 対象: `/suisen/` 16＋`/school/` 15＋`/todai-juku/`・`/specialty/`・`meiji`・`daitoa-teikoku`・`nitto-komasen`＋学習ガイド21本。文はページごとに書き分け、事実は公開値のみ（1回90分・週1回30分の面談・入塾金なし・月額24,000円〜・大学二次試験レベルの理科は対象外）。アンカーは具体語（aio #81 PASS）。`/contact/?topic=` の `rel="nofollow"` 3,291本は不変（`s69_contact_crawl --check` 未付与0）。
  - 実装上の注意: 目次にも同じH2文字列があるため、`<h2>…</h2>` タグとして節を特定する（初回に目次側を拾って前セクション末へ入れたのを修正済み）。
- **`build.py` に `DAIGAKU_GUN`（AIO）**: `facts.json` の `daigakuGun.kyutei`（旧帝大7大学と所在地・共通点・大学ごとに違う点・確認先・出典）と、`llms-full.txt` の「旧帝大（旧七帝大）とは（7大学）」節。値は `/specialty/kyutei/` の表と同一で、配点・選抜方法の数値は持たない。
- 監査（FAIL 0・WARNは第70弾から不変）: `build.py --check`（695 URL・696ページ・695MD・feed 424）／guard errors 0／validate 696／**aio PASS 82・WARN 0・FAIL 0**／**deep PASS 59・WARN 3・FAIL 0**（#104・#110・#123）／s58・s59 PASS／s61〜s70・d122 の `--check` 差分なし／s71 2本 `--check` 適用済み。
- 状態: ローカル `main` に1コミット（129ファイル）。push なし。

## 第72弾（2026-12-13）用語集73ページから主戦場への文脈リンク・大学群ファクト8つをAIOへ（ローカル完了・未push）

- 起点: ローカル `main` = `8510aff4`（第71弾）。作業ツリーはクリーン、`push`・`pull --rebase`・`merge` は行っていない。ライブ `/` は HTTP 200。
- **実測**: 本文中（`<main>` 内）に `/online-tutoring/` を指すリンクを持つページは 177/695。用語集73ページ（用語72＋索引）は本文中0本（用語ページの2本はナビとフッターのみ、索引は0本）だった。
- **`tools/s72_terms_pillar_links.py`（冪等・`--check`）** — 用語72ページの `#s69-depth` 節末と索引の「関連ページ」直後に、ページごとに書き分けた1文＋`/online-tutoring/` への文脈リンクを追加（同文0件・重複href0件・汎用アンカー0件を実行時検証）。カテゴリ別（推薦・総合型／書類・評価／面接・口述／小論文／日程・選抜／併願・志望／学費／学校種別・不登校／学習法／社会人・帰国生／中学受験）に語彙を変え、その用語の主題を1つ織り込む。事実は公開値のみ（1回90分・週1回の面談・入塾金なし・月額24,000円〜）。本文中リンク **177 → 250ページ**。`/contact/?topic=` の `rel="nofollow"` 3,291本は不変。
- **`build.py` の `DAIGAKU_GUN` に8群追加（AIO）** — 早慶・MARCH・関関同立・日東駒専・大東亜帝国・成成明学・産近甲龍・金岡千広。名称・共通点・大学ごとに違う点・確認先・出典は既存の専門対策ページの記載のみ（早慶は `/specialty/sokei-juku/` の早稲田と慶應の違い表、MARCHは `/specialty/march/` の5大学の傾向表）。年度で変わる配点・日程・偏差値は持たない。`llms-full.txt` の「大学群の定義」節は9群のループに一般化し、`facts.json` の `daigakuGun` も9群に同期。
- 監査: `build.py --check`（695 URL・696ページ・695MD・feed 424）／guard errors 0／validate 696／**aio PASS 82・WARN 0・FAIL 0**／**deep PASS 59・WARN 3・FAIL 0**（#104・#110・#123＝本弾前から不変）／s58・s59 PASS／s61〜s71・s72・d122 の `--check` すべて差分なし。
- 触っていないもの: 料金・購入条件・`/legal/`・`/privacy/`・`/materials/terms/`・オンライン専業（詳細住所非表示）・合格実績・更新日・H1・再測中の題名。
- 状態: ローカル `main` に1コミット（155ファイル）。push なし。公開は承認後に origin 先行分を統合し、`s63`〜`s72` を再適用してから1回で。

## 第73弾（2026-12-15）受講形態に「オンライン集団授業」「東京都内の対面授業・出講（応相談）」を追記（ローカル完了・未push）

- 起点: ローカル `main` = `d4caef2c`（第72弾）。作業ツリーはクリーン、`push`・`pull --rebase`・`merge` は行っていない。
- 根拠: 本人の指示（12/15 19:32「集団授業(オンライン)にも対応、都内なら対面も」）と、同日20:31の「ok」。同日19:39〜19:48に教育団体25先へ送った提携メールが同じ条件（月額30,000円〜・オンライン集団・都内対面）を記載済みで、サイト側が「オンライン個別指導のみ」のままだと食い違うため。
- **`tools/s73_formats.py`（冪等・`--check`）** — 料金ページに `#formats`（受講形態）を新設。3形態（オンライン個別＝標準／オンライン集団＝応相談／東京都内の対面・出講＝応相談）を表にし、**集団・対面の料金は人数・回数・場所による個別見積り**（新しい金額は作らない）。常設の教室・校舎はないまま、対面は「出講」と明記。個人住所・番地は出さない。要点ボックス・導入文・目次の3か所からも同じ内容を参照。`#scope` の「オンライン個別指導のみ」を修正。
- 料金ページの meta/OGP/twitter/JSON-LD の説明文を差し替え（113字・`deep #122` の120字以内を維持）。JSON-LD の `@graph` に `Service`（`/pricing/#formats`・提供形態・東京都／日本）を追加。`@graph` 内の `EducationalOrganization` は全695ページ同一のまま（aio #58 PASS）。
- 事実として「対面・集団は行っていない」と書いていた箇所だけを直した: `/about/`（受講方法・形式）、`/`（指導形態）、`/faq/`（受講はオンラインだけですか・高校受験の対面の教室）、`/area/`（対面の授業は受けられませんか）、`/review/`（悪い点の教室・自習室）、`/juku/`（向き不向きの表と本文）、`/study-guides/koukou-chu3-aki/`・`koukou-naishin/`・`koukou-juku-hiyo/`（高校受験の集団授業）。生成元（`tools/aio_facts_r25.py`・`r80_pages.py`・`r59_faq.py`・`ledger_r46_pages_b.py`・`ledger_r46_pages_c.py`）も同じ文面に更新。
- **`build.py`（AIO）** — `facts.json` の `service` に `deliveryFormats`（3形態・料金の決まり方・`deliveryFormatsSource`）を追加、Q&A「教室はありますか？」「教室がないのに住所を公開していないのはなぜ」の回答を差し替え、「引き受けない範囲」から「対面授業」を外して「常設の教室・自習室の提供」に。`llms.txt` の概要・基本情報と、`llms-full.txt` の「提供形態／通塾・対面授業」「引用時の注意3」「47都道府県」節を同じ事実に統一。
- 監査（FAIL 0・WARNは従来と同じ3件）: `build.py --check`（695 URL・696ページ・695MD・feed 424）／guard errors 0／validate 696／**aio PASS 82・WARN 0・FAIL 0**／**deep PASS 59・WARN 3・FAIL 0**（#104・#110・#123＝第70弾から不変）／s58・s59 PASS／s61〜s72・d122 の `--check` 差分なし／`s69_contact_crawl` 3,292本・nofollow未付与0／`s73_formats --check` 適用済み（再実行しても二重挿入しない）。
- 触っていないもの: 料金の5プランと単発メニューの金額・入学金なし・合格実績・`/legal/`・`/privacy/`・`/materials/terms/`・個人住所と電話番号の非公開方針・全ページの Organization。更新日は変更した9ページのみ 2026-12-15。
- 状態: ローカル `main` に1コミット。push なし。公開は承認後に origin 先行分を統合し、`s63`〜`s73` を再適用してから1回で。
## d125（2026-12-10 JST）メタタグ・AI向けファイルの点検と修正
- 点検: 698ページの title・description・canonical・OGP・JSON-LD はほぼ揃っていた。llms.txt が約260KB（全URL列挙）、title の先頭語が同じページの組が10組。
- 変更（tools/d125_meta_aio.py、--check あり）: 学習ガイド7本と specialty/eigo・sugaku・junior-high-exam の題名を役割別に変更（r152・ledger_r46 の生成元も同期）。トップの meta last-modified を JSON-LD に揃えた。/legal/・/materials/terms/・/privacy/ に og:site_name・og:locale。
- build.py write_llms: 地域・専門対策・学習ガイド・その他の大きい節は一覧ページ＋llms-full.txt への案内（## Optional）に。llms.txt 39KB。50KB超を build --check で検出。seo_aio_meo_audit #43 は llms.txt＋llms-full.txt で網羅を判定。/data/todai-rikei-math/ は公開データ節に個別掲載。
- 生成元の同期: d115・d116・d121 の題名表を r172 で復旧された現行題名に、d116・d118 の無料相談を45分（r174）に合わせた。d118 は nagare を s48 の旧CTAで書き戻すため適用しない。
- 未着手: /press/ と /data/todai-rikei-math/ が growth-r20 CSS を未使用のまま読み込み（deep_audit #1051、作成元セッションの範囲）。
- d114_audit 強い 76→78。build --check・validate_release・s58/s59 は通過。

## 巡回追記（2026-12-12 00:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r219〜r223 一括公開（f2ac07b）まで進行済みで、ローカルHEADと一致。
- ライブ確認：トップ HTTP 200、sitemap 697 URL（r222巡回記録の697 URLと一致）。
- スプリント側の直近進捗（2026-12-11 r222）：クラスタ15の未着手5件に専用節を追加し同クラスタ未着手0件、台帳の未着手は85件。目標KW「塾 とりあえず」は1位維持（スプリント側記録）。Gemini実測は保管庫キー無効でブロック継続。
- 2026-12-12 00:14に本人から新規指示（メタタグ強化・被リンク増・「〇〇（大学名） 塾」で1位レベルまで強化）が出ており、実行は別途委任済み・結果未確認。本巡回はその要約転記のみ。

## 巡回追記（2026-12-12 02:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r219〜r223 一括公開（f2ac07b）のまま、ローカルHEADと一致。
- スプリント側の進捗を取り込み：r224（2026-12-12 00:38完了）でクラスタ17（手続き）P2未着手4件（受験票の印刷方法／受験票を忘れたときの対処／受験会場の下見／共通テスト検定料の支払い方法）に専用節を追加し、台帳の未着手は85→80件、クラスタ17の残りは8件。r224分は未公開キュー（public/ 4ファイル＋tools/r224）で、公開は本人の明示指示時のみ。
- r225（クラスタ17 P2未着手4件：推薦書の依頼／出願締切を過ぎた対処／入学金返還／学費納入相談）は 2026-12-12 02:38 にスプリント側で開始・作業中（未公開キュー前提）。
- 目標KW「塾 とりあえず」は1位維持（スプリント側 r224記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r223公開分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 04:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r219〜r223 一括公開（f2ac07b）のまま、ローカルHEADと一致。
- スプリント側の進捗を取り込み：r225（クラスタ17 P2未着手4件：推薦書の依頼／出願締切を過ぎた対処／入学金返還／学費納入相談）が 2026-12-12 02:38 に完了し、台帳の未着手は実測81→77件、クラスタ17の残りは4件。r225分は未公開キュー（public/ 8ファイル＋tools/r225）で、r224分と合わせて公開は本人の明示指示時のみ。
- 目標KW「塾 とりあえず」は1位維持（スプリント側 r225記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r223公開分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 06:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r219〜r223 一括公開（f2ac07b）のまま、ローカルHEADと一致。ライブ確認：トップ HTTP 200、sitemap 697 URL。
- スプリント側の進捗を取り込み：r226（クラスタ17 P2未着手の残り4件：補欠合格の連絡と手続き／繰り上げ合格の電話への対応／入学手続きの書類不備／資料請求）が 2026-12-12 04:38 に完了し、台帳の未着手は77→73件、クラスタ17の未着手は0件。r226分は未公開キュー（public/ 6ファイル＋tools/r226）で、r224・r225分と合わせて公開は本人の明示指示時のみ。
- 目標KW「塾 とりあえず」は1位維持（スプリント側記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r223公開分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 08:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r219〜r223 一括公開（f2ac07b）のまま、ローカルHEADと一致。
- スプリント側の進捗を取り込み：r227（クラスタ13 P2未着手の理科系4件：共通テスト理科の科目選択／理科はいつから始めるか／文系の理科基礎選択／物理基礎・化学基礎の勉強法、いずれも /study-guides/kyotsu-rika/）が 2026-12-12 06:38 に完了し、台帳の未着手は実測72→68件、クラスタ13の残りは6件（理科系＝分担前提）。r227分は未公開キュー（public/ 2ファイル＋tools/r227）で、r224〜r226分と合わせて公開は本人の明示指示時のみ。
- 目標KW「塾 とりあえず」は1位維持（スプリント側 r227記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r223公開分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 10:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。ただしリモート main は本人のチャット明示指示による r229 公開（280487d、2026-12-12 09:22 JST）まで進行し、ローカルHEADと一致した。
- r229の内容：無料教材ロードマップ新規ページ（/materials/roadmap/）公開＋未公開キュー r224〜r228 一括公開（クラスタ17手続き系・クラスタ13理科系の専用節）。これにより r224〜r228 の未公開キューは解消し、残る未公開はAI講習ブランチのみ。ライブ確認：トップ HTTP 200、sitemap 698 URL（従来697から+1＝roadmap分）。
- スプリント側の直近進捗：r230（クラスタ8高校別 P2未着手4件：日比谷・開成の大学受験塾／個別指導）が 2026-12-12 10:38 に開始・作業中（未公開キュー前提）。台帳の未着手は r228完了時点で62件。
- 目標KW「塾 とりあえず」は1位維持（スプリント側記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r223・r224〜r229分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 12:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r229 公開（280487d）のまま、ローカルHEADと一致。ライブ確認：トップ HTTP 200、sitemap 698 URL。
- スプリント側の進捗を取り込み：r230（クラスタ8高校別 P2未着手4件：日比谷・開成の大学受験塾／個別指導）が 2026-12-12 10:38 に完了し、台帳の未着手は62→58件（未公開キュー）。r231（クラスタ8 P2未着手4件：麻布・武蔵の大学受験塾／個別指導）は 2026-12-12 12:38 に開始・作業中（未公開キュー前提）。
- 目標KW「塾 とりあえず」は1位維持（スプリント側記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r229分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 14:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモート main は r229 公開（280487d）のまま、ライブ確認：トップ HTTP 200、sitemap 698 URL。
- スプリント側の進捗を取り込み：r231（クラスタ8 P2未着手4件：麻布・武蔵の大学受験塾／個別指導）が 2026-12-12 12:38 に完了し、台帳の未着手は58→54件、クラスタ8の残りは48件（未公開キュー：r230分＋r231分）。r232（クラスタ8 P2未着手4件：桜蔭・女子学院の大学受験塾／個別指導）は 2026-12-12 14:38 にスプリント側で開始・作業中（未公開キュー前提）。
- 目標KW「塾 とりあえず」は1位維持（スプリント側記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r229分のGSC再測目安は2026-12-26頃。


## 巡回追記（2026-12-12 16:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。ただしリモート main は本人のチャット明示指示による r230〜r232 一括公開（39fd6ca、2026-12-12 15:5x〜16:0x JST）まで進行し、ローカルHEADと一致した。
- r230〜r232の内容：クラスタ8高校別専用節12件（日比谷・開成・麻布・武蔵・桜蔭・女子学院を /university-exam/ と /online-tutoring/ に追加）。これにより未公開キューは解消し、残る未公開はAI講習ブランチのみ。ライブ確認：トップ HTTP 200、sitemap 698 URL。
- スプリント側の直近進捗：r233（クラスタ8 P2未着手4件：雙葉・筑波大学附属駒場の大学受験塾／個別指導）が 2026-12-12 16:38 に開始・作業中（未公開キュー前提）。台帳の未着手は r232完了時点で50件。
- 目標KW「塾 とりあえず」は1位維持（スプリント側記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r232分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 18:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモートmainはr230〜r232一括公開（39fd6ca）のまま、ローカルHEADと一致。ライブ確認：トップHTTP 200、sitemap 698 URL。
- スプリント側の進捗を取り込み：r233（クラスタ8 P2未着手4件：雙葉・筑波大学附属駒場の大学受験塾／個別指導）が2026-12-12 16:38に完了し、台帳の未着手は50→46件、クラスタ8の残りは40件（未公開キュー：r233分）。r234（クラスタ8 P2未着手4件：筑波大学附属・東京学芸大学附属の大学受験塾／個別指導）は2026-12-12 18:38にスプリント側で開始・作業中（未公開キュー前提）。
- 目標KW「塾 とりあえず」は1位維持（スプリント側r233記録、クエリ「塾 とりあえず 黒田塾」で1位表示）。Gemini実測は保管庫キー無効でブロック継続。r219〜r232分のGSC再測目安は2026-12-26頃。

## 巡回追記（2026-12-12 20:38 JST、muse）

- 本巡回ではサイト変更・公開は行っていない。リモートmainはr230〜r232一括公開（39fd6ca）のまま、ローカルHEADと一致。ライブ確認：トップHTTP 200、sitemap 698 URL。
- スプリント側の進捗を取り込み：r234（クラスタ8 P2未着手4件：筑波大学附属・東京学芸大学附属の大学受験塾／個別指導）が2026-12-12 18:38に完了し、台帳の未着手は46→42件、クラスタ8の残りは36件（未公開キュー：r233分＋r234分）。前回巡回（18:38）時点ではr234は開始・作業中だったため、本巡回で完了を取り込む。
- 目標KW「塾 とりあえず」は1位維持（スプリント側r234記録）。Gemini実測は保管庫キー無効でブロック継続。r219〜r232分のGSC再測目安は2026-12-26頃。

## 公開（2026-12-15 21:3x〜）第70〜73弾＋origin（r174〜r267）の統合公開 — push 1回

- **承認**: 本人の「push ok」（2026-12-15 21:34）。第70〜73弾（第73弾のみ 12/15 19:32「集団授業(オンライン)にも対応、都内なら対面も」・20:31「ok」）を本番へ出す。
- **前提**: `git fetch` の結果、`origin/main` は `c345279b`（r267）まで**30コミット先行**（12/10〜12/15のMuse作業：r174〜r267。`/eitango/` 神単3000、電話導線 r233〜r237、`/legal/` の住所公開 r265 → 非公開へ戻す r266、過去問DB r264、新記事 r243〜r254、クラスタ専用節 r194〜r243 ほか）。ローカル `main` は `bff1e6cc`（第73弾）で5コミット先行。
- **統合**: merge コミット `07948932`。生成物 `public/` の衝突**71件は origin を正**として解決（Museの新しい見出し・r266の住所非公開指示を巻き戻さない）。`build.py` は自動統合（`DAIGAKU_GUN` 9群と r174 の「45分」表記・`SAME_AS` のLINE/アメ塾・d125 の `llms.txt` 要約化が共存）。`coordination/status-seo.md` は両側の記録を保持。**origin側のページ削除 0**（`git diff --diff-filter=D origin/main` 空）。
- **再適用（生成物は origin を土台に、第70〜73弾を当て直した）**:
  - `build.py` 再生成 → **732 URL・733ページ・732MD・feed 458**、`bundle` ハッシュ `48e6c224…`。
  - `s70_serp_polish`（`--check` 未適用0）: origin の r208 が説明文を「累計指導50名以上」入りへ書き換えていたため、その文面を**起点**に `/online-tutoring/`（129→118字・「45分の無料相談」）と `/specialty/keio-suisen/`（meta 126字と og等123字の食い違いも解消し118字に統一）を整え、題名幅の3ページ（`/chiho-juku/` 74→64・`/specialty/ochanomizu-eki/` 68→60・`/specialty/edogawabashi/` 68→60）を短縮。`/study-guides/kyotsu-1month-left/` は r233 が幅57で改題済みのため対象外（Museの見出しを維持）。`d122_online_juku.py` の `HUB_DESC` も同じ文面に同期（`d122 --check` 未適用0）。
  - `s71_serp`（未適用0）: 題名4件は r202〜r237（12/12）が Muse の新しい見出しへ改題済みで幅も基準内のため**現行を維持**し、残る欠陥の `/juku/` 説明文だけを126→114字＋「45分の無料相談」に。
  - `s71_pillar_links`（未適用0）: 57ページ（`/suisen/` 16・`/school/` 15・大学別・学習ガイド21ほか）に主戦場への文脈リンクを追加。
  - `s72_terms_pillar_links`（未適用0）: 用語集73ページに `/online-tutoring/` への文脈リンク。
  - `s73_formats`（未適用0）: `/pricing/` に `#formats`（オンライン個別＝標準／オンライン集団＝応相談／東京都内の対面・出講＝応相談）、説明文は r233 版127字→115字（集団・都内対面も応相談）、JSON-LD に `Service`（`/pricing/#formats`）、事実の言い直し9ページ（`/about/`・`/`・`/faq/`・`/area/`・`/review/`・`/juku/`・学習ガイド3本）。日付は変更した10ページのみ 2026-12-15。
  - `s61_editorial`・`s61_pages`・`s63`・`s64`・`s65`・`s66_ctr`・`s67_titles`・`s68_publish`・`s68_terms_aio`・`s68_guides_links`・`s69_online_pillar`・`s69_contact_crawl`（nofollow 3,455本＋第72弾分）・`s69_dup_pairs`・`s69_terms_depth`・`s69_terms_links`・`s69_otona_fix`・`d122` は origin と同じ結果で、こちらの差分なし。
- **監査（統合前 origin との比較）**: `seo_aio_meo_audit` **PASS 64・WARN 13・FAIL 5**（origin 63/14/5＝改善1・悪化0。aio #80 は解消）／`seo_deep_audit_r32` **PASS 46・WARN 11・FAIL 5**（横ばい。ただし #121 題名幅 22→19件・#122 説明文 10→6件・#115 更新日 2→1件）／`seo_guard_r17` errors 0（アセット指紋の警告2件は origin と同じ）／`validate_release_r23` 733ページ PASS／`build.py --check` SEO checks passed。
- **残る FAIL 5件はすべて origin の 12/10〜12/15 の新規ページ由来**（本番に既に出ている）: aio #58 `EducationalOrganization` 2種（`/eitango/`）・#68/#70/#71 の CRO要素不足（`/eitango/`・`/business/ai-training/`）・#79 学習ガイド `ItemList` 218/246、deep #1051 未使用CSS 6ページ・#115 `/materials/` の更新日・#131 `/data/` 7ページのパンくず名・#139 `Offer` 価格（19,800/29,800/49,800円）・#155 `/eitango/` の隠しテキスト疑い。s58 FAIL 1・s59 FAIL 4 も origin と同じ既存。**今回の push で新たに増えた FAIL は0**。次弾の候補。
- **触っていないもの**: 5プランと単発の金額（24,000/30,000/54,990/79,990/104,990円・1答案3,000円・60分12,000円）・入塾金なし・合格実績・`/legal/`（r266の住所は請求時提供のまま）・`/privacy/`・個人住所と電話番号・全ページ共通の `Organization`・Museの新しい題名と記事本文。
- **本番**: `git push origin main` は**1回**（`3176dc70..` 第70〜73弾＋統合コミット）。反映確認は下の「本番確認」。

### 本番確認（2026-12-15 21:5x JST）

- push: `c345279b..08585df2`（**1回**。第70〜73弾5コミット＋統合 `07948932`＋再適用 `08585df2`）。Netlify の反映は push から約2分で確認。
- 代表12URL HTTP 200（`/`・`/pricing/`・`/online-tutoring/`・`/juku/`・`/terms/`・`/about/`・`/faq/`・`/specialty/kyutei/`・`/study-guides/kyotsu-1month-left/`・`/specialty/keio-suisen/`・`/chiho-juku/`・`/contact/`）。
- `https://kurodaschool.jp/pricing/`: `#formats` 節あり・「オンライン集団授業」7か所・「東京都内での対面授業・出講」6か所・説明文115字（「集団・都内対面も応相談。」で終わる）。
- 事実の言い直しの反映: `/about/`「オンライン集団授業と、東京都内での対面授業・出講も応相談」2か所／`/faq/`「東京都内での出講は応相談」2か所／`/area/`「東京都内であれば、対面授業・出講も応相談」2か所／`/review/` 1か所／`/study-guides/koukou-naishin/`「オンライン集団授業は応相談」2か所／`/online-tutoring/`・`/juku/` の「45分の無料相談」あり。
- `https://kurodaschool.jp/sitemap.xml` = **732 URL**（ローカルの `public/sitemap.xml` と一致）。
- IndexNow: `api.indexnow.org` **200 OK**・`www.bing.com` **200 OK**（732 URL）。
- 残: GSC のサイトマップ再送信（386→732 URL）と主要URLの個別登録は本人の操作。Netlify のビルドログ（デプロイID）は管理画面でのみ確認できる。

## 第74弾（ローカル実装・未push）（2026-12-16）

- **指示**: 本人から公式解禁された強み・事実（指導実績50人以上／合格実績=東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部など／東京大学文科二類入学・東京大学教育学部卒業（2026年3月）／黒田式メソッド=基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド／不登校からの大学進学・学び直し・社会人の学び直し英語／個人塾だからこそ一人ひとりの多様なニーズ・現状に合わせて柔軟に対応／オンライン個別・オンライン集団・都内対面（応相談））をAIOとSEOへ織り込む。音声入力の「文化二類」は「文科二類」と表記。
- **AIO（build.py・site_entity_r24.py）**:
  - `facts.json`: `trackRecord.admissions` に南山中学等を追加、`kurodaMethod`（定義・理解→再現→適用の3段階）・`supportNeeds`・`strengths` を新設、`founder` に文科二類入学・教育学部2026年3月卒業・knowsAbout（黒田式メソッド・不登校・社会人学び直し英語）を追加、descriptionを更新。
  - `facts_qa()`: 既存2問（誰が教えますか／指導実績）を更新し、6問を追加（黒田式メソッドとは／東大卒が教える個人塾の強み／不登校から大学進学／社会人の英語学び直し／オンライン塾のおすすめ対象）→ `qa` 269問（+6）。
  - `llms.txt`・`llms-full.txt`: 概要・講師・ひと目で分かる黒田塾・状況別の使い方・引用時の表記ルールを更新し、黒田式メソッド／対応ニーズ（不登校・学び直し）の節を追加。
  - `site_entity_r24.py`: 全ページ共通の `EducationalOrganization`（description・knowsAbout・audience）と `Person`（description・knowsAbout）を更新し、`entity_speakable_r26.py` で全732ページのJSON-LDを同期（`#58` 2種→1種、`#64` /eitango/ も解消）。
- **SEO（tools/s74_strengths.py・冪等／--check）**:
  - 主要13ページの title/description/OGP/JSON-LD を更新：`/`（title「東大卒のオンライン塾｜指導50人以上・早慶MARCH合格実績｜黒田塾」120字desc）・`/online-tutoring/`・`/juku/`・`/about/`・`/cases/`・`/pricing/`・`/futoko/`・`/specialty/futoukou-tsushin/`・`/study-guides/otona-eigo-manabinaoshi/`・`/english-support/`・`/specialty/kyotsu-test/`・`/press/`・`/study-guides/kyotsu-2027-yoso/`・`/study-guides/mock-exam-review/`（あわせて deep #122 の5ページの説明文も120字以内へ）。
  - 強みセクション（H2＋一覧＋リンク）を10ページに追加：トップ・`/online-tutoring/`・`/juku/`・`/futoko/`・`/specialty/futoukou-tsushin/`・`/study-guides/otona-eigo-manabinaoshi/`・`/english-support/`・`/specialty/kyotsu-test/`・`/study-guides/kyotsu-2027-yoso/`・`/study-guides/mock-exam-review/`。
  - `/about/` の経歴と指導実績を書き直し（文科二類入学・教育学部2026年3月卒業・南山中学・黒田式メソッド・個人塾の強み）、指導の進め方に定義文を追加。`/cases/` の合格実績の言い方、`/press/` の掲載プロフィール、`/pricing/` の受講形態に追記。トップの#methodに黒田式メソッドの定義文、`/juku/` のr203-methodにも定義文。
  - FAQ（画面表示＋FAQPage JSON-LD）を7ページ（`/online-tutoring/`・`/juku/`・`/futoko/`・`/specialty/futoukou-tsushin/`・`/study-guides/otona-eigo-manabinaoshi/`・`/english-support/`・`/specialty/kyotsu-test/`）に追加（黒田式メソッド・不登校・社会人学び直し等）。`/online-tutoring/` の既有FAQの「対面の授業はできません」を第73弾の応相談表記に合わせた。
- **監査FAIL/WARNの修正（第74弾内）**:
  - `/eitango/`: インラインCSSを `assets/eitango-r267-f9e5f47e7c08.css` に外部化、パンくずHTML＋BreadcrumbList、Markdown alternate、LINE相談カード（oaMessage）・追従バー・フッター、本文セクション（H2×3）を追加。`/business/ai-training/` と `/study-guides/koukou-juken-chokuzen/` にもLINE相談カード等を追加。`/study-guides/chugaku-juken-chokuzen/`・`/study-guides/kokuritsu-koki-taisaku/` に質問形式のH3を追加。
  - `/study-guides/` のItemListを246本に再生成（説明文を60字に短縮しHTML 254KB→232KB）。弱い被リンク（20ガイド＋eitango/roadmap）を関連ガイド欄と本文内リンクで補強。
  - パンくずJSON-LDの名称不一致7件（data 5ページ・guides 2ページ）を修正、未使用CSS参照6ページを削除、`/materials/` の更新日を統一、`/materials/roadmap/` の重複 `</main>` を修正。
  - 資産指紋の不一致2件（learning-check-r21・shindan-diagnosis-r32）を内容ハッシュの正しいファイル名へ改名し、参照・`tools/r17_assets.json`・`public/_headers` を更新。`netlify_prepare_r17.py` を実行（新CSSを含む）。`s61_editorial` と `s69_contact_crawl` の未適用を解消。
  - `s70_serp_polish.py`・`s71_serp.py`・`d122_online_juku.py` の期待値を第74弾の新 head に同期。`s73_formats.py` の date bump を「より新しい日付は巻き戻さない」ように調整。`s69_dup_pairs.py` はMuse側の最新タイトルに合わせて更新。
- **検査結果（ローカル）**: `build.py --check` **SEO checks passed**（732 URL・733ページ・732 MD・feed 458・Q&A 269）／`seo_aio_meo_audit` **PASS 82・WARN 0・FAIL 0**（開始時 64・13・5）／`seo_deep_audit_r32` **PASS 57・WARN 5・FAIL 0**（開始時 46・11・5。残WARNは #104 CSS重量2件・#106 インラインJS・#110 モバイル重量3件・#121 題名幅18件・#123 H1不一致19件）／`seo_guard_r17` **errors 0**／`validate_release_r23` **733ページ PASS**／`s74_strengths --check` 未適用0・`s61_editorial`・`s61_pages`・`s63`・`s65`・`s68`・`s69_contact_crawl`・`s69_terms_*`・`s69_otona_fix`・`s70`・`s71`・`s72`・`s73`・`s74`・`d122` すべて未適用0（`s69_dup_pairs` はMuseの最新タイトルに合わせて更新済み）。`s58_audit` FAIL1・`s59_audit` FAIL4 は origin 由来の既存。
- **pushなし（ローカル待機）**。本番公開は本人の承認後。

### 第74弾の統合（2026-12-16・未push）

- `git fetch origin` の結果、origin/main は `2df85163`（r268・r271）で2コミット先行（r268=トップの個人塾訴求、r271=pricing/for-parents/contact/aboutとbuild.pyのAIO「大手より、親身に寄り添う個人塾」・メディア実績）。origin を正としてマージし、競合した `build.py` は origin の個人塾訴求と第74弾の記述を統合、`public/index.html`・`public/for-parents/index.html`・`public/facts.json`・`public/llms.txt`・`public/index.md` は origin 版に第74弾を再適用して解消した（`s74_strengths` 再実行・`entity_speakable_r26` 再同期・`build.py --check`）。
- 統合後: `seo_aio_meo_audit` **PASS 82・WARN 0・FAIL 0**／`seo_deep_audit_r32` **PASS 56・WARN 6・FAIL 0**（#105 インラインCSSの1件は origin のトップ追加分）／`seo_guard_r17` errors 0／`validate_release_r23` PASS／各 `--check` 未適用0。

## 第75弾（2026-12-16・夜通し・ローカル実装のみ）（2026-12-17 00:5x JST）

- **指示**: 本人「夜を通してSEOとAIOをさらに強化する施策を10個以上考え、実行すること。黒田塾の。地道にやってください。他の塾がトップにいるのは我慢ならん」。実装は `tools/s75_overnight.py`（冪等・`--check` 未適用0）。
- **技術（deep監査のWARN 6→0）**:
  - #121 題名幅66超 18件→0（`/study-guides/kyotsu-mark-sheet/` 80→56 ほか）
  - #123 H1不一致 19件→0
  - #105 トップのインラインCSS 6,472B→外部 `/assets/top-r75-0bde167c8d64.css`
  - #106 `/eitango/` のインラインJS 20,366B→外部 `eitango-app-r75-1f6084ef5a4b.js`
  - #104 参照CSS 70KB超 2件→0（`/contact/` 72→62KB、`/todai-juku/` 68→58KB。r21を実使用分のみの459Bに）
  - #110 モバイル重量 3件→0（`/` 233→135KB、`/about/` 271→153KB、`/study-guides/` 314→212KB）。profile-300.webp・kuroda-hero-320w.webp を追加、ItemListの説明文を外し（86→38KB）、一覧CSSを実使用分に絞り（67→21KB）、カードの分類チップをCSS描画へ。
- **コンテンツ/AIO**:
  - 検索意図の直答節6ページ（`塾 オンライン`・`大学受験塾`・`東大の塾`・`MARCHの塾`・`不登校の塾`・`社会人の英語学び直し`）。各H2に検索語、結論＋確認3点＋料金/相談リンク。
  - クラスタ48ページ→`/online-tutoring/` の文脈リンク（本文内リンクを持つページ 251→297）。
  - 47都道府県ページに独自節（設置区分別の大学数・志望校別の確認項目・黒田式メソッド・受講形態）。
  - 用語集72ページに同分野の用語4本のリンク（6クラスタ）。
  - LINE相談カードに `/pricing/#formats` への二次導線（9ページ）。
  - `facts_qa` 269→285問、`/contact/` に HowTo、説明文3ページの磨き上げ（`/specialty/march-juku/` の重複文修正）。
- **監査**: `seo_aio_meo_audit` **82 PASS/0 WARN/0 FAIL**、`seo_deep_audit_r32` **62 PASS/0 WARN/0 FAIL**、`seo_guard_r17` errors 0、`validate_release_r23` 733ページ PASS、`build.py --check` SEO checks passed（732 URL・Q&A 285）。
- **依存ツールの同期**: `tools/guides_itemlist_r31.py`（説明文を外す）、`tools/s74_strengths.py`（futokoの説明文の期待値）、`tools/r187_toriaezu_headline.py`（題名の期待値）。キー系 `--check` は s61/s63/s68/s69/s70/s71/s72/s73/s74/d122/r187 すべて未適用0。
- **push**: 第74弾は 2026-12-16 23:5x に `2df85163..7d2b48af` で公開済み（本番200・sitemap 732・IndexNow 200）。第75弾はこのあと1回pushする。

## 第76弾（2026-12-17・ローカル実装 → 1回push）都道府県固有化・検索網羅・AI検索(AIO)徹底強化

- **指示**: 本人「ではそれやって 普通に検索、どんな検索、塾関連で検索かけても出てくるようにしてほしいのと、ChatGPTやGemini、Claudeなどで検索したときに 出てくるようにしてください」。
- **実装**: `tools/s76_pref_unique.py`（都道府県固有化）・`tools/s76_longtail.py`（ロングテール直答＋FAQ）・`tools/s76_aio_schema.py`（Course構造化データ）＝すべて冪等・`--check` 対応。`build.py`（robots・facts_qa・llms）と `tools/site_entity_r24.py`（knowsAbout）を更新。
- **47都道府県ページの固有化**: 46県の `<main>` を県別データから組み直し、共通テンプレ（約4,700字）を短い県別文へ置換。FAQPage JSON-LDを画面と同期。`s75_overnight.py` は `s76:pref` マーカーでスキップするよう同期し、`s64:pref`/`s65:pref` マーカーは保持。
  - 類似度（47ページの main テキスト・difflib ratio・1,035組）: 平均 **0.809 → 0.463**／最大 **0.917 → 0.663**（東京は既存の独自ページ。新46ページとの平均0.18）。
- **ロングテール**: 8ページに検索語を含むH2の直答節＋FAQ1問（FAQPage JSON-LD同期）: 個別指導 オンライン→`/online-tutoring/`（重量確保のためFAQなし）／浪人 オンライン塾→`/specialty/ronin/`／中高一貫校 塾→`/specialty/chukou-ikkan/`／推薦入試 塾→`/suisen/`／総合型選抜 塾→`/specialty/sogogata/`／共通テストの対策を塾→`/specialty/kyotsu-test/`／英語 やり直し 社会人 塾→`/study-guides/otona-eigo-manabinaoshi/`／中学受験 伴走 塾→`/study-guides/chugaku-juku-follow/`。
- **AIO**:
  - `robots.txt`: `anthropic-ai`・`Claude-Web`・`GoogleOther`・`Amazonbot`・`DuckAssistBot`・`Bytespider`・`AI2Bot` を追加（26種）。
  - `facts_qa` 285→**312問**（+27）。`llms.txt`（48.5KB）・`llms-full.txt`（603.2KB）の冒頭に「AI検索の定番質問への回答（結論先出し）」15問。
  - `EducationalOrganization`/`Person` の knowsAbout を拡充し全732ページへ同期（定義1種）。`/pricing/` の Course 5件に @id・inLanguage・url・teaches・coursePrerequisites・courseWorkload を追加。
- **監査**: `build.py --check` SEO checks passed（732 URL・733ページ・732 MD・feed 458・Q&A 312）／`seo_aio_meo_audit` **82 PASS・0 WARN・0 FAIL**／`seo_deep_audit_r32` **62 PASS・0 WARN・0 FAIL**／`seo_guard_r17` errors 0／`validate_release_r23` 733ページ PASS。既存の冪等 `--check`（s61〜s75・d122・r187 等）も未適用0。
- **触っていないもの**: 料金金額・合格実績の表記・`/legal/`・`/privacy/`・住所/電話の扱い。

### 第76弾の本番確認（2026-12-17 01:5x JST）

- push: `e0822f61..96f365d7`（**1回**）。Netlify 反映後、代表15 URL（`/`・`/pricing/`・`/online-tutoring/`・`/specialty/aichi/`・`/specialty/hokkaido/`・`/specialty/ronin/`・`/specialty/chukou-ikkan/`・`/suisen/`・`/specialty/sogogata/`・`/specialty/kyotsu-test/`・`/study-guides/otona-eigo-manabinaoshi/`・`/study-guides/chugaku-juku-follow/`・`/robots.txt`・`/llms.txt`・`/facts.json`）すべて HTTP 200。
- 本番確認: `/specialty/aichi/` に `s76:pref:aichi` と新見出し「愛知県の高校から難関大・医学部を狙うときの考え方」、`/online-tutoring/` に「個別指導 オンライン」の直答節、`/robots.txt` に `anthropic-ai`（User-agent 26種）、`/facts.json` の `qa` 312問、`/llms.txt` に「AI検索の定番質問への回答」、`/sitemap.xml` 732 URL（ローカルと一致）。
- IndexNow: `api.indexnow.org` **200 OK**・`www.bing.com` **200 OK**（732 URL）。
- 残: GSC のサイトマップ再送信と主要URLの個別登録は本人の操作。

## 第77弾（2026-12-17）共通テスト記事16本の新設・科目クラスタとAIOの強化

- **指示**: 本人「さらに共通テストに向けた記事を増やし、流入経路を大きくしよう　SEO、AIOをさらに強化」。
- **実装**: `tools/s77_kyotsu_expand.py`（生成・配線・軽量化）＋`tools/s77_articles_a.py`／`s77_articles_b.py`（記事16本のデータ）＋`tools/s77_merge_fix.py`（統合時に origin から入った2本の監査修正）。冪等・`--check` あり。
- **新規記事16本（すべて `Answer Island`40〜60字・配点表・FAQ4〜5問＝FAQPage同期・Article／パンくず・45分の無料相談導線）**:
  - `/study-guides/kyotsu-joho-programming/` 情報Iのプログラミング問題（第3問25点・目安13分・変数表で追う）
  - `/study-guides/kyotsu-joho-data/` 情報Iのデータの分析（第4問25点・箱ひげ図・相関と因果・欠損値）
  - `/study-guides/kyotsu-kokugo-jitsuyo/` 国語 第3問「実用的な文章」（20点・10分・項目×資料の表）
  - `/study-guides/kyotsu-gendaibun/` 現代文の読み方（評論45点・小説45点・選択肢の3つのずれ）
  - `/study-guides/kyotsu-kobun-chokuzen/` 古文の直前対策（45点・18分・助動詞・敬語・主語・和歌）
  - `/study-guides/kyotsu-kanbun-chokuzen/` 漢文の直前対策（45点・17分・句形5つ・返り点・書き下し）
  - `/study-guides/kyotsu-nihonshi-shiryo/` 日本史探究の資料問題（6大問・歴史総合25点＋各15点）
  - `/study-guides/kyotsu-sekaishi-shiryo/` 世界史探究の資料問題（5大問・25/21/18/18/18点・資料35点）
  - `/study-guides/kyotsu-chiri-tokei/` 地理探究の統計・地図（6大問・13/12/21/17/20/17点・組合せ21問）
  - `/study-guides/kyotsu-koukyo-seikei/` 公共・政治経済（公共25点＋政経75点・連動型2問）
  - `/study-guides/kyotsu-koukyo-rinri/` 公共・倫理（公共25点＋倫理75点・源流思想28点）
  - `/study-guides/kyotsu-rika-kiso/` 理科基礎の選択（各50点・2科目で100点・2026年度平均）
  - `/study-guides/kyotsu-8wari-senryaku/` 8割の科目配分（900点型720点・1000点型800点）
  - `/study-guides/kyotsu-9wari-senryaku/` 85%・9割の設計（810点・1マークの重さ・許容失点）
  - `/study-guides/kyotsu-research-shussan/` リサーチと足切り・出願判断（判定の読み方・二段階選抜）
  - `/study-guides/kyotsu-tsuishiken/` 追試験・再試験（2027年1月23日・24日・申請は問合せ大学）
  - 数値は大学入試センターの公表値と、河合塾・東進・Z会が公表した2026年度フレームのみ。目安時間は黒田塾の整理と明記し、的中は保証しない。
- **クラスタ配線**: 既存32ページ（共通テスト28本＋`joho-1-*`2本＋`parents-kyotsu-*`2本）から新規記事へ文脈リンク（`<!-- s77:xlink -->`）、`/specialty/kyotsu-test/` に「科目別・場面別の対策ガイド」節、`/study-guides/` にカード18枚（16本＋originの2本）。
- **AIO**: `facts_qa` 312→**336問**（科目別の配点・時間配分、リサーチ・足切り、追試験の手続き、目標点の作り方ほか24問）。`llms.txt` の定番質問に3問（情報I・8割9割・追試験）を追加し、**49,981→49,974バイト**で50KB以内を維持（`big_hubs` の案内文を短縮）。`llms-full.txt` と `facts.json` の `kyotsuTest.guides` に16本を同期。
- **軽量化**: `/study-guides/` の22KB増を抑えるため、80字超の紹介文52件を最初の1文に短縮（deep #110 を維持）。`/online-tutoring/` は重複していた電話CTA段落を1つ削除し説明文を91字へ（#110・#80）。
- **統合**: `git fetch` の結果 origin/main は `2cc9cd89`（r295・r297+r300）で**2コミット先行**。生成物 `public/` の衝突**37件は origin を正**として解決し、その上に第77弾を再適用（16本の再生成・配線・軽量化）。origin 側の新規2本に残っていた FAIL/WARN を `s77_merge_fix.py` で修正（共通エンティティへ同期・H2の質問形式・本文からの文脈リンク・説明文120字以内）。**origin側のページ削除 0**。
- **監査（統合後）**: `build.py --check` **SEO checks passed**（750 URL・751ページ・750 MD・feed 476・Q&A 336）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 751ページ PASS／`s75_overnight`・`s76_longtail`・`s76_pref_unique`・`s76_aio_schema` 未適用0。`public/` 内の4塾名（究進塾・極進塾・東大伴走・SHIOK・ゴウカライズ）は**0件**。
- **触っていないもの**: 料金金額・合格実績の表記・`/legal/`・`/privacy/`・住所/電話の扱い・originの新しい題名と本文。

### 第77弾の本番確認（2026-12-17 17:5x JST）

- push: `2cc9cd89..c5557c58`（**1回**）。内訳は 第77弾 `1e4f3d6f`・統合 `4933db13`・記録 `c5557c58`。Netlify の反映は push から約45秒で確認。
- 代表・新規URLの HTTP 200: `/`・`/pricing/`・`/specialty/kyotsu-test/`・`/study-guides/`・`/sitemap.xml`・`/llms.txt`・`/facts.json` と、新規16本すべて（`kyotsu-joho-programming`・`kyotsu-joho-data`・`kyotsu-kokugo-jitsuyo`・`kyotsu-gendaibun`・`kyotsu-kobun-chokuzen`・`kyotsu-kanbun-chokuzen`・`kyotsu-nihonshi-shiryo`・`kyotsu-sekaishi-shiryo`・`kyotsu-chiri-tokei`・`kyotsu-koukyo-seikei`・`kyotsu-koukyo-rinri`・`kyotsu-rika-kiso`・`kyotsu-8wari-senryaku`・`kyotsu-9wari-senryaku`・`kyotsu-research-shussan`・`kyotsu-tsuishiken`）。origin の新規2本（`moshi-de-tsukaenai`・`futoko-benkyo-saikai`）も 200。
- 本番の内容確認: `/study-guides/kyotsu-joho-programming/` に Answer Island 7節、`/study-guides/kyotsu-tsuishiken/` に「2027年1月23日」の記載、`/specialty/kyotsu-test/` に `s77-kyotsu-guides` の科目別ガイド節、`/study-guides/` の共通テストカードは24枚（新規16＋既存8）、`/facts.json` は `qa` **336問**・`kyotsuTest.guides` **27件**。
- `https://kurodaschool.jp/sitemap.xml` = **750 URL**（ローカルの `public/sitemap.xml` と一致）。
- IndexNow: `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**（新規・更新26URLを差分送信し、その後にサイトマップ750 URLも送信）。
- 残: GSC のサイトマップ再送信（732→750 URL）と主要URLの個別登録は本人の操作。

### 第78弾（2026-12-17）— 共通テスト以外の記事14本と5施策（ローカル完了 → 1回push）

- **狙い**: 第77弾が共通テスト16本だったため、今回は共通テスト以外の入口（中学受験・中学の定期テスト・高校受験・不登校からの高校受験・英検2級/準1級・東大国語・早慶英語・MARCH英語・偏差値50からの逆転・オンライン家庭教師の選び方・高2の冬休み）を14本追加。
- **実装**: `tools/s78_articles_a〜e.py`（記事データ）＋`tools/s78_guides.py`（生成・配線・一覧軽量化）＋`tools/s78_ctr.py`（CTR点検）＋`build.py`（AIO）。
- **AIO**: `facts_qa` 336→**364問**、`AI_ANSWERS` +9問、`llms.txt` **47,214バイト**（7節の説明を先頭18字に切って50KB以内・全行に説明を残す）。
- **内部リンク**: 既存36ページ→新規14本、主要4ハブ→新規、新規→カテゴリハブ、被リンク不足だった既存4本（`kyotsu-tokuten-chousei`・`kyotsu-kokugo-chokuzen`・`kyotsu-shakai-chokuzen`・`kyotsu-listening-chokuzen`）へ8ページから補強（監査 #35・#75 を PASS に戻した）。
- **重量**: `/study-guides/` はカード19件・リンク集48件の紹介文を短縮して **216.6KB**（220KB以内）。`/online-tutoring/` は新規ガイド節を置かず215KB台を維持。
- **監査**: `build.py --check` SEO checks passed（**769 URL・770ページ**・769 MD・feed 495・Q&A 364）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58`・`s59` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 770ページ PASS／`public/` の4塾名0件。

### 第78弾の本番確認（2026-12-17 19:5x JST）

- push: `03380c8b..2470d5ee`（**1回**）。内訳は 第78弾 `201aeeae` と、Museの r310（`03380c8b`・共通テスト後4本＋facts_qa+4）を取り込んだ統合 `2470d5ee`。1回目の push は r310 の先行で拒否され、`git fetch`→`git merge`→冪等スクリプト再適用→全監査の後に1回だけ push した。
- 代表・新規URLの HTTP 200: `/`・`/pricing/`・`/study-guides/`・`/junior-high-exam/`・`/university-exam/`・`/juku/`・`/for-parents/`・`/sitemap.xml`・`/llms.txt`・`/facts.json` と新規14本すべて（`chugaku-kokugo-dokkai`・`chugaku-sansu-zukei`・`chugaku-teiki-test`・`koukou-juken-eigo`・`koukou-juken-sugaku`・`futoko-koukou-juken`・`eiken-2kyu`・`eiken-jun1kyu`・`todai-kokugo`・`soukei-eigo`・`march-eigo`・`hensachi-50-gyakuten`・`online-kateikyou-erabikata`・`kou2-fuyuyasumi`）。
- 本番の内容: `https://kurodaschool.jp/sitemap.xml` = **773 URL**（ローカルと一致）／`/facts.json` の `qa` **368問**・`pageCount` 773／`/study-guides/chugaku-kokugo-dokkai/` に Answer Island 6節。
- IndexNow: 新規14本＋更新10本（25 URL）を差分送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。続けてサイトマップ773 URLも送信し、両方 **200 OK**。
- 統合時の修正: Muse r310 の新規4本のうち、題名の表示幅が68だった2本（`parents-kyotsu-ato`・`chuki-nittei-taisaku`）を66以内に短縮し、被リンク5本未満だった3本に既存8ページから文脈リンクを追加した（Museの本文・見出し・事実は変更なし）。
- 残: GSC のサイトマップ再送信（750→773 URL）と主要URLの個別登録は本人の操作。

### 第79弾（2026-12-17 21:0x）— 実測→勝負ページの組み直し・比較表HTMLの全数修復（1回push）

- **実測**: 「オンライン塾 東大」31位以下（1〜3ページ目に無し）／「東大 オンライン塾」11位以下／「オンライン塾 早慶」21位以下／「オンライン塾 MARCH」11位以下／「オンライン塾 おすすめ 大学受験」11位以下。一方「MARCH 塾 どこがいい」は **8位前後で、AI概要が黒田塾を名指し引用**（比較表にも「黒田塾 オンライン個別／月額のみ」）。`site:kurodaschool.jp` は10ページ分（100件以上）が返り、個別ページは索引済み。
- **原因**: 題名・H1が全て「◯◯に強い塾・黒田塾」型で、検索語の語順「オンライン塾 ＋ 大学名」が先頭に無い。内部リンクは `todai-juku` 766本・`sokei-juku` 553本・`march-juku` 555本あるが、アンカーは「東大対策の塾」等で検索語が0本。
- **比較表の破損**: `tools/ledger_r46_common.py` の `tbl()` が行セルを `<td>` で包まず、2列目以降が表の外に出ていた。**108表・415行・30ページ**を生成元の行データから `<tbody>` 組み直しで修復（`tools/s79_tables.py`）。本番 `/specialty/march-juku/` の「MARCH5大学の一般選抜の型」は 15セル・空セル0を確認。
- **勝負ページ**（`tools/s79_pillars.py`・URLは不変）: `/todai-juku/`＝オンライン塾 東大／`/specialty/sokei-juku/`＝オンライン塾 早慶／`/specialty/march-juku/`＝オンライン塾 MARCH／`/specialty/march/`＝MARCH 塾 どこがいい（既存8位を維持）／`/daigaku-juken/`＝大学受験のオンライン塾 おすすめ／`/futoko/`＝不登校 オンライン塾／`/study-guides/otona-eigo-manabinaoshi/`＝社会人 英語 オンライン塾。トップは「東大・早慶・MARCH対策のオンライン塾」、`/online-tutoring/` は「オンライン塾の選び方と料金」。
  各ページのH1直後に `id="s79-query"`（直答→塾の型の比較表→どこがいいかの5確認点→向く人/向かない人→費用）を新設し、FAQを1問ずつ追加（画面とFAQPageを同位置に）。
- **内部リンク**: `/specialty/` に「検索語から探す」表（アンカー＝検索語9語）、`/`・`/online-tutoring/` に大学別ジャンプ、大学群の下層84ページから検索語アンカーで集約。
- **AIO**: `AI_ANSWERS` +6問、`facts_qa` 364→**374問**（統合後384問）、`llms.txt` **47,214→49,413バイト**（50,000B以内）。`facts.json` の `contact.consultation.length` が「30分」のままだったのを**45分**へ統一（`entryPoints[2]` の見出しも同様）。
- **統合**: `git fetch` で origin が r312（Muse・新規10本）まで1コミット先行。`build.py` の `facts_qa`・`facts.json`・`llms-full.txt` の3衝突を、第79弾10問と r312 10問の両立で解消。`tools/s79_merge_fix.py` で r312 の新規10本に残っていた監査指摘（CTA見出しの重複10件・H1不一致1件・被リンク不足・`/study-guides/` 221KB）を修正。
- **監査**: `build.py --check` SEO checks passed（**783 URL・784ページ**・feed 509・Q&A 384）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58`・`s59` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 784ページ PASS／`s79_tables`・`s79_pillars`・`s79_merge_fix` 未適用0／`public/` の4塾名0件。

### 第79弾の本番確認（2026-12-17 21:1x JST）

- push: `090705cb..c65c5ffe`（**1回**）。第79弾 `31644f8a` と統合 `c65c5ffe`。
- HTTP 200: `/`・`/online-tutoring/`・`/todai-juku/`・`/specialty/sokei-juku/`・`/specialty/march-juku/`・`/specialty/march/`・`/daigaku-juken/`・`/futoko/`・`/specialty/`・`/sitemap.xml`・`/llms.txt`・`/facts.json` の12本すべて200。
- 本番の内容: `/todai-juku/` の題名が「オンライン塾で東大を目指す｜東大卒が答案と週次計画を見る｜黒田塾」、`/specialty/march-juku/` が「オンライン塾でMARCHを目指す｜5大学の配点で頼む範囲を決める｜黒田塾」、`/` が「東大・早慶・MARCH対策のオンライン塾｜東大卒が全回担当｜黒田塾」。`sitemap.xml` **783 URL**、`/facts.json` の `qa` **384問**・`contact.consultation.length` **45分**。
- 比較表: 本番 `/specialty/march-juku/`・`/todai-juku/`・`/online-tutoring/`・`/specialty/sokei-juku/` で壊れた行 **0**、MARCH5大学の表は15セル・空セル0。
- IndexNow: 変更11URL → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**、続けてサイトマップ783 URLも両方 **200 OK**。
- 残: 順位の反映確認（Googleは数日〜数週間）。GSCのサイトマップ再送信（773→783 URL）と主要URLの個別登録は本人の操作。

### 第81弾（2026-12-20）— 大学別・医学部・共通テスト科目別・模試・中学受験の大量追加と上智最強化（1回push）

- **指示**: ユーザーからの大規模SEO強化・記事大量追加＆本番push指示（第81弾）。大学別（旧帝・難関国公立・医学部・私大・地方国公立ほぼ網羅）、共通テスト科目別12、模試受けた後3、定期テスト・内申・小論文、中学受験4。
- **実装**: `tools/s81_common.py`（共通ビルダー：既存ページのhead・footer・sticky・LINE CTAを土台にJSON-LDを再生成）、`tools/s81_uni_data.py`（大学別58＋医学部16のデータ）、`tools/s81_other_data.py`（共通テスト12＋ハブ、模試3＋ハブ、中学受験4、学習ガイド2）、`tools/s81_generate.py`（生成・点検）、`tools/s81_wire.py`（内部リンク配線・上智最強化）、`tools/s81_fix_merge.py`（統合時のorigin未公開分の監査指摘を修正）。
- **新規97URL（785→882 URL・883ページ）**:
  - `/specialty/` 大学別 74本：東京大学 1、医学部 16（国公立医学部・私立医学部の総合＋東大・京大・阪大・東北・名大・九大・北大・東京科学・千葉・横浜市立・慈恵・順天堂・日本医科・昭和の14大学別）、地域難関私大 5（國學院・南山・名城・福岡・西南学院）、地方国公立 52（北海道・東北8、関東9、中部12、近畿6、中国四国8、九州沖縄9）。
  - `/kyotsu/` 共通テスト科目別 13本：ハブ＋現代文・古文・漢文・日本史・世界史・地理・倫理・政経・数学・理科・英語・情報の12科目。
  - `/moshi/` 模試受けた後 4本：ハブ＋駿台全国模試・全統模試（河合塾）・進研模試。
  - `/chugaku-juken/` 中学受験 4本：組分けテスト対策・合不合判定テスト対策・予習シリーズの進め方・中学受験の学習計画の立て方。
  - `/study-guides/` 学習ガイド 2本：定期テストの成績を上げる勉強法（`teiki-test-seiseki`）・小論文対策 総合型/学校推薦型（`shoronbun-sogogata`）。
  - 各記事：H1・要点ブロック・目次・Answer Island（40〜60字）・確認表・FAQ6問（FAQPage同期）・LINE無料相談CTA・関連リンク・著者プロフィール。確認済み事実（黒田清友、2026年3月東京大学教育学部卒業、指導実績50名以上、合格実績＝東大・早慶・MARCH・南山中・医学部等、みんなの学校新聞連載、ロギカ書房出版予定）を明記。配点・科目は2027年度募集要項の確認を前提にし、具体的な合格最低点・偏差値・口コミ・Reviewは書かない。4塾名は0件。
- **既存ページの強化**: `/specialty/sophia/`（上智）に4節（2027年度の方式確認・学部別の対策の重心表・英語外部検定・併願と推薦）を追加して最強化。主要36大学ページへ関連ページの導線、47都道府県のうち新設大学がある43県ページと地方7ページへ大学別リンク、`/specialty/` ハブへ新設74本の一覧、`/specialty/kyotsu-test/` へ12科目への導線、既存19本の共通テストガイド・9本の模試ガイド・中学受験ガイド5本・定期テスト/小論文ガイド各6本から関連リンク。
- **統合（origin/main r314〜r345）**: `git fetch` で origin が5コミット先行（`bd12d9d2` r314、`df27726f`、`b6a82265`、`c50b10cd`、`448052ce` r345）。fast-forward で取り込み後、origin側の未公開分に残っていた監査指摘を `s81_fix_merge.py` で修正（Person knowsAbout を統合版に全881ページでそろえて #65、`/hikaku/erabikata-daigaku/`・`/online-juku/` へ中盤LINEカード #70/#72/#74、未使用 genba CSS 9ページで除去 #1051、`/about/`・`/press/` の画像srcsetで重量 #110、`/online-juku/march/`・`todai/` の題名幅 #121、`/hikaku/erabikata-daigaku/` の説明文 #122、`futoko-koukou-juken` のH1 #123、`/online-juku/` にH2 3節 #129、Course offers #138、短いIsland #59、WebPageのpublishingPrinciples/reviewedBy 2ページ）。移設後のURL（`/online-juku/todai/` 等）へ監査スクリプト（`seo_aio_meo_audit.py`・`s59_audit.py`・`s58_audit.py`）を追従。
- **監査（統合後）**: `build.py --check` **SEO checks passed**（882 URL・883ページ・882 MD・Q&A 388問・llms.txt 49,292B）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`s61_editorial` 未適用0／`seo_guard_r17` errors 0／`validate_release_r23` 883ページ PASS。
- **最終統合（origin r347〜r349 取り込み後・2026-12-20）**: push直前に `git fetch` したところ origin がさらに3コミット先行（`549990c2` r347 科目別・上智強化・新規26、`f40d3bf9` r348 地方大学69校、`77644c59` r349 主要37校強化）。競合152ファイルは origin を正として解消し、同一URLの大学別37本は origin 版を維持（当方の生成は該当ページをスキップ）、別slugで大学が重複する13本は当方のページを削除して origin 側へリンクを寄せた。当方の固有追加は47本（大学別24＝東京大学・医学部15・地方国公立8など＋共通テスト12＋ハブ、模試3＋ハブ、中学受験4、学習ガイド2）。origin の新規95ページには `tools/s81_fix_origin.py` で不足を補完（Speakable・Person統一 #64/#65、中盤LINEカード #70/#72/#74、ガイド12本の質問H2 #26・本文3,000字 #125・関連リンク #77、`/specialty/`・`/study-guides/` の重量 #110、`/online-juku/todai/`・`/specialty/kyodai/` のIsland）。最終 **927 URL・928ページ**（785→927、新規142本）・`llms.txt` 49,292B・guides 311本。監査: `build.py --check` SEO checks passed／`seo_aio_meo_audit` 82 PASS・0 WARN・0 FAIL／`seo_deep_audit_r32` 62 PASS・0 WARN・0 FAIL／`s58`・`s59` PASS／`s61_editorial` 未適用0／`seo_guard_r17` errors 0／`validate_release_r23` 928ページ PASS。

### 第81弾の本番確認（2026-12-20 01:2x JST）

- push: `77644c59..13c8c294`（**1回**）。内訳は 第81弾`ddcfa330`、origin統合`5b6e542c`、最終統合`13c8c294`。Netlify反映はpushから約90〜140秒後に確認。
- HTTP 200: `/`・`/specialty/`・`/specialty/todai/`・`/specialty/todai-igaku/`・`/specialty/aichi-daigaku/`・`/specialty/sophia/`・`/kyotsu/`・`/kyotsu/gendaibun/`・`/moshi/`・`/moshi/sundai-zenkoku/`・`/chugaku-juken/kumiwake-test/`・`/chugaku-juken/gakushu-keikaku/`・`/study-guides/teiki-test-seiseki/`・`/study-guides/shoronbun-sogogata/`・`/study-guides/kyotsu-chiri/`・`/study-guides/goufugou-test/`・`/online-juku/todai/`・`/sitemap.xml`・`/llms.txt`・`/facts.json` の20本すべて200。
- 本番の内容: `https://kurodaschool.jp/sitemap.xml` = **927 URL**（ローカルと一致）／`/facts.json` の `qa` **388問**・`pageCount` **927**／`/llms.txt` 49,292B／`/kyotsu/gendaibun/` の題名「共通テスト現代文の対策｜評論・小説の読み方と時間配分｜黒田塾」／`/specialty/todai/` に Answer Island 7本／`/specialty/sophia/` に第81弾の強化節（`s81:sophia-strengthen`）／origin の `/specialty/aichi-daigaku/`・`/study-guides/kyotsu-chiri/`・`/study-guides/goufugou-test/` に中盤LINEカードと Speakable が反映。
- IndexNow: `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**（927 URL）。
- 残: GSCのサイトマップ再送信（783→927 URL）と主要URLの個別登録は本人の操作。Muse の r347〜r349 と重複した大学13本（別slug）は当方分を削除して origin 側へ寄せ、同一slug37本は origin 版を維持。

## 2026-12-20 03:00 JST 日次メンテナンス（第81弾の共通テスト科目別12・模試復習4ページを AIO 一次情報へ編み込み・ローカル待機／pushなし）

- **稼働確認**: `https://kurodaschool.jp/` HTTP/2 200（Netlify正常）。
- **5語のGoogle検索実測（2026-12-20 03:0x JST・日本語・Google検索1〜3ページ目）**:

| 検索語 | 2026-12-20 の実測 | 前回（12/17 20:3x） | 担当ページ |
| --- | --- | --- | --- |
| オンライン塾 東大 | **13位**（2ページ目3番目・`/` の題名で表示）／AI概要の引用なし | 31位以下 | `/todai-juku/` |
| オンライン塾 早慶 | **2位**（`/specialty/sokei-juku/`）／AI概要の引用なし | 21位以下 | `/specialty/sokei-juku/` |
| オンライン塾 MARCH | **2位**（`/specialty/march-juku/`）＋9位に `/online-juku/` ハブ／AI概要の引用なし | 11位以下 | `/specialty/march-juku/` |
| MARCH 塾 どこがいい | **3位**（`/specialty/march/`）＋AI概要が黒田塾を名指し引用（比較表に黒田塾の行） | 8位前後＋AI概要引用 | `/specialty/march/` |
| オンライン塾 おすすめ 大学受験 | 31位以下（1〜3ページ目に無し）／AI概要の引用なし | 11位以下 | `/daigaku-juken/` |

- 注: 実測はログイン済みGoogleアカウント（文京区）の検索結果。AI概要は表示部分の引用有無で判定（「+◯」の関連ソースは未展開）。
- **テーマ**: 第81弾で新設した共通テスト科目別（`/kyotsu/` 12科目＋ハブ）と模試復習（`/moshi/` 3模試＋ハブ）の17ページを、AI検索の一次情報（`facts.json`・`facts_qa`・`llms-full.txt`）へ編み込んだ（AIO構造化補強）。
  - `build.py`: `KYOTSU_SUBJECT_PAGES`（12科目：配点・時間配分の目安・対策の要点・URL）と `MOSHI_REVIEW`（4ページ：位置づけ・要点）を追加し、`facts.json` に `kyotsuSubjects`・`moshiReview` を出力（各ページの記載だけを使用し、新しい数値は作っていない）。
  - `facts_qa` 388→**405問**（＋17問：ハブ1・12科目・模試4）。`llms-full.txt` に「## 共通テスト科目別の対策（12科目）」「## 模試を受けた後の復習（駿台全国・全統・進研）」の2節を追加（737,250→747,781B）。
  - `llms.txt` の定番質問に2問（共通テストの科目別対策／模試を受けた後の復習）を追加し、**49,873B**（50,000B上限内・残り127B）。
  - `build.py` の `check()` に kyotsuSubjects 12件・moshiReview 4件・llms-full 2節の存在検査を追加。
- **監査（すべてPASS）**: `build.py --check`（SEO checks passed・927 URL・928ページ・Q&A 405問）／`seo_guard_r17.py` errors 0／`validate_release_r23.py` 928ページ PASS／`seo_aio_meo_audit.py` **PASS 82・WARN 0・FAIL 0**／`seo_deep_audit_r32.py` **PASS 62・WARN 0・FAIL 0**／`s58_audit.py` PASS／`s59_audit.py` PASS／`public/` の4塾名0件。
- **触っていないもの**: ページのHTML/Markdown・題名・説明文・料金・購入条件・`/legal/`・`/privacy/`・`/materials/terms/`・オンライン専業方針・合格実績・更新日。
- **状態**: ローカル `main` に1回コミット（**push なし**）。


### 第82弾（2026-12-20）— 全国大学×学部別SEO大量展開（大学×学部581本＋ハブ1・医学部の対応範囲を統一）

- **指示**: 黒田清友さんから「SEO（信用）対策を徹底し、日本にある大学の全てでクリックしても黒田塾が出てくるぐらい大学名を網羅。旧帝大・早慶・GMARCH・成成明学・日東駒専・関関同立・北海道/東北/中国(広島大・岡山大等)/四国/九州の地方国公立まで、大学×学部単位で細かく分けた記事を作成・公開。医学部はそれぞれの医学部対策が可能だが、ただし二次試験の理科は除きます、と記載」。
- **統合（最初）**: `git fetch origin` で origin/main が `5c80a435`（969 URL・r350〜r353地方大学強化34校・学部別8・併願7・診断プリフィル32値）まで先行。ローカル `8a28c813`（12/20 03:00 日次メンテナンス）と統合し、Museの見出し・45分表記・学部別ページ・診断プリフィルは巻き戻さず取り込んだ（競合なし・`build.py` 再生成で整合）。
- **origin未公開分の監査残を解消**（`tools/s82b_fix_baseline.py`・冪等）: 中盤LINEカード32ページ（#70 FAIL）・oaMessageプリフィル24ページ（#72）・学習ガイド一覧ItemList 311→319（#79 FAIL）・題名幅66超4ページ（deep #121）・更新日の三重一致2ページ（deep #115）・新規JSのCache-Control 2件（deep #107 FAIL）・学習ガイド8本の質問見出し/本文3,000字/関連リンク（#26/#77/#125）。canonicalエンティティ（Person 24 knowsAbout・sameAs 13）へ `site_entity_r24.py` を同期し、24ページのPerson/Speakableを統一（#64/#65 FAIL解消）。
- **新規ページ生成**（`tools/s82b_fields.py`・`tools/s82b_uni.py`・`tools/s82b_generate.py`・`s81_common.py` の共通ビルダーを再利用）:
  - **大学×学部 581ページ**（268大学）＋ **一覧ハブ `/specialty/zenkoku-gakubu/` 1ページ** = **+582 URL**（969→**1,551 URL**）。
  - 内訳: 旧帝大 67（東京・京都・北海道・東北・名古屋・大阪・九州の各学部。既存の医学部ページは維持）／GMARCH 49／成成明学獨國武 30／日東駒専 42／関関同立 53／主要私大 38（南山・名城・福岡・西南学院）／地方国公立 302（既存の大学単独ページ58校の主要学部＋千葉大・横浜国大・筑波大・東京都立大・埼玉大・一橋大・東京外大・東京学芸大・お茶の水女子大・東京科学大・大阪公立大・金沢大・広島大・岡山大・神戸大・名工大・豊橋技科大・教育大6校・下関市立大の24校）。早慶の学部別は第81弾までの既存ページ（早稲田11・慶應9）をハブから接続。
  - 各ページ: 題名「◯◯大学◯◯学部対策｜東大卒塾長が直接指導｜黒田塾」・要点・Answer Island（40〜60字）・確認表・科目別の出題傾向表・黒田塾の担当範囲表・FAQ6〜7問（FAQPage同期）・中盤LINEカード（oaMessageプリフィル）・料金・関連リンク。数値（配点・偏差値・倍率）は書かず「2027年度の募集要項で確認」と明記。
  - **医学部**: 新規29の医学部ページ（地方国公立25＋広島大・岡山大・日本大・福岡大）と既存29の医学部・医学部系ページ（＋医学部ハブ4）に、**「黒田塾では各大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。ただし、二次試験の理科は除きます。」**を冒頭・要点・本文・専用節・FAQへ統一記載（`s82b_wire.py` の `s82b-igaku-note`）。歯・薬・獣医・水産の各ページも同様に理科除外を明記。
- **内部リンク配線**（`tools/s82b_wire.py`）:
  - `/specialty/` に全国一覧ハブへの導線を追加。あわせて deep #110 の重量超過（220KB超）を解消するため、`/specialty/` の ItemList から position/name を外して軽量化（222.3KB→212.9KB）。
  - 大学単独ページ83＋24校の計107ページに「◯◯大学の学部別対策ページ」一覧、43都道府県ページに大学×学部一覧、関連19ページ（医学部・女子大・国公立・MARCH・早慶・旧帝大ハブ等）に学習ガイド8本への文脈リンクを追加（#35・#75・deep #120 を解消）。被リンク0/1/2本のページは0。
- **監査（すべてPASS）**: `build.py --check` SEO checks passed（**1,551 URL・1,552ページ・1,551 MD・feed 1,158・Q&A 405問・llms.txt 49,873B**）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 1,552ページ PASS／`scripts/linkgraph.py` 被リンク2以下0／`scripts/cite_lint.py` 欠落0／`scripts/title_sim.py` 完全一致は既存の1組（`/kyotsu/joho/`・`/study-guides/joho-1-taisaku/`）のみで第82弾分は0／`public/` の4塾名0件。※`tools/s80_tech_audit.py` は r314 で移設済みの旧URL（`/todai-juku/` 等）を参照しており、第82弾以前から単体では実行不可（今回の変更とは無関係）。
- **状態**: ローカル `main` にコミット。**push は次項（本番確認）**。

### 第82弾の本番確認（2026-12-20）

- push: `5c80a435..60fdedc7`（**1回**）。前処理 `f3b0b940`（origin r350〜r356g 監査残の解消）と第82弾 `60fdedc7` をまとめて公開。push 前の `git fetch` で origin 追加コミットなしを確認。
- HTTP 200（反映確認）: `/`・`/specialty/`・`/specialty/zenkoku-gakubu/`（新ハブ）・`sitemap.xml` に加え、新規の代表45URL — 北海道大学文学部 `/specialty/hokudai-bungaku/`、大阪大学経済学部 `/specialty/osaka-keizai/`、東京大学法学部 `/specialty/todai-hogaku/`、京都大学経済学部 `/specialty/kyodai-keizai/`、東北大学工学部 `/specialty/tohoku-ko/`、名古屋大学情報学部 `/specialty/nagoya-joho/`、九州大学共創学部 `/specialty/kyushu-kyoso/`、明治大学商学部 `/specialty/meiji-shogaku/`、青山学院大学文学部 `/specialty/aoyama-gakuin-bungaku/`、立教大学法学部 `/specialty/rikkyo-hogaku/`、中央大学理工学部 `/specialty/chuo-riko/`、法政大学経営学部 `/specialty/hosei-keiei/`、学習院大学理学部 `/specialty/gakushuin-rigaku/`、成蹊大学法学部 `/specialty/seikei-hogaku/`、成城大学法学部 `/specialty/seijo-hogaku/`、明治学院大学経済学部 `/specialty/meiji-gakuin-keizai/`、獨協大学外国語学部 `/specialty/dokkyo-gaikokugo/`、國學院大學文学部 `/specialty/kokugakuin-bungaku/`、武蔵大学経済学部 `/specialty/musashi-keizai/`、日本大学法学部 `/specialty/nihon-hogaku/`、東洋大学理工学部 `/specialty/toyo-riko/`、駒澤大学法学部 `/specialty/komazawa-hogaku/`、専修大学経済学部 `/specialty/senshu-keizai/`、関西大学法学部 `/specialty/kansai-hogaku/`、関西学院大学文学部 `/specialty/kwansei-gakuin-bungaku/`、同志社大学法学部 `/specialty/doshisha-hogaku/`、立命館大学法学部 `/specialty/ritsumeikan-hogaku/`、南山大学経済学部 `/specialty/nanzan-keizai/`、名城大学理工学部 `/specialty/meijo-riko/`、福岡大学医学部 `/specialty/fukuoka-daigaku-igaku/`、西南学院大学法学部 `/specialty/seinan-gakuin-hogaku/`、広島大学工学部 `/specialty/hiroshima-daigaku-ko/`、岡山大学医学部 `/specialty/okayama-daigaku-igaku/`、千葉大学文学部 `/specialty/chiba-bungaku/`、神戸大学法学部 `/specialty/kobe-hogaku/`、金沢大学理工学域 `/specialty/kanazawa-daigaku-riko-gakuiki/`、東京都立大学法学部 `/specialty/tokyo-toritsu-hogaku/`、筑波大学理工学群 `/specialty/tsukuba-riko-gun/`、横浜国立大学経済学部 `/specialty/yokohama-kokuritsu-keizai/`、一橋大学商学部 `/specialty/hitotsubashi-shogaku/`、東京外国語大学外国語学部 `/specialty/tokyo-gaigo-gaikokugo/`、大阪公立大学文学部 `/specialty/osaka-kouritsu-bungaku/`、医学部（新規）秋田大学 `/specialty/akita-daigaku-igaku/`・高知大学 `/specialty/kochi-daigaku-igaku/`・琉球大学 `/specialty/ryukyu-daigaku-igaku/`、既存医学部 `/specialty/hokudai-igaku/`・`/specialty/todai-igaku/`、医学部ハブ `/specialty/igakubu-juku/` — すべて200。
- 本番の内容: `https://kurodaschool.jp/sitemap.xml` = **1,551 URL**（ローカルと一致）／`/facts.json` の `pageCount` 1551・`qa` 405問／`/llms.txt` **49,873B**（50,000B以内）／`/specialty/kochi-daigaku-igaku/` に「ただし、二次試験の理科は除きます」が冒頭・要点・本文・専用節・FAQに反映。
- IndexNow: サイトマップ1,551 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。
- 残: GSCのサイトマップ再送信（927→1,551 URL）と主要URLの個別登録は本人の操作。Googleの索引・順位への反映は数日〜数週間。

### 第83弾（2026-12-20）— 早慶SEO徹底強化（早慶×科目別12ページ新設・早慶ピラー強化・双方向リンク）

- **指示**: 黒田清友さんから「早慶　塾　と調べても黒田塾が出てこなかった　もっとSEO強くして　学部別にするとか　早慶　英語(あるいは他の教科) 塾なら出るようにするとか工夫を凝らして」。
- **実装**:
  - `tools/s83_generate.py`（冪等・`--check`）: 早慶×科目別の独立記事12本を s81_common 規約（Answer Island 40〜60字・FAQPage同期・中盤LINEカード oaMessageプリフィル・Article/BreadcrumbList/Speakable・著者プロフィール）で新設。**+12 URL（1,551 → 1,563 URL・1,564ページ）**。
    - `/specialty/sokei-eigo/` 早慶英語の塾／`/specialty/keio-eigo/` 慶應英語の塾／`/specialty/sokei-gendaibun/` 早慶現代文の塾／`/specialty/sokei-kobun/` 早慶古文・漢文の塾／`/specialty/waseda-kokugo/` 早稲田国語の塾／`/specialty/sokei-shoronbun/` 早慶小論文の塾／`/specialty/sokei-nihonshi/` 早慶日本史の塾／`/specialty/sokei-sekaishi/` 早慶世界史の塾／`/specialty/sokei-seikei/` 早慶政治経済の塾／`/specialty/sokei-bunkei-sugaku/` 早慶文系数学の塾／`/specialty/sokei-rikou-sugaku/` 早慶理系数学の塾／`/specialty/sokei-eiken/` 早慶の英検・英語外部試験利用の塾
    - 各ページ: 学部別の出題の違い（一般的事実ベース・配点/偏差値/倍率の数値は書かず2027年度募集要項で確認と明記）→ 点が取れない3つの原因 → 黒田塾の1対1添削（東大卒塾長・全回担当）→ 勉強スケジュール → 塾の選び方 → 早慶の学部別ページ・科目別ページ → 料金と45分の無料相談 → 確認事項。FAQ6〜7問。本文は約5,600字。
  - 早慶ピラー `/online-juku/sokei/` 強化:
    - 題名を「オンライン塾で早慶を目指す｜早慶塾・早慶専門の個別指導｜黒田塾」（表示幅62）へ。説明文・H1も「早慶塾・早慶専門」に寄せた。旧題名の「オンライン塾で早慶を目指す」は維持し、上位の検索語を落とさない。
    - 「早慶の科目別対策（英語・国語・小論文・地歴・数学・英検）」節（island付き・12ページへのリンク）をFAQ前に新設。
    - FAQ2問追加（早慶塾と早慶専門塾は、どう違いますか？／早慶の英語塾は、どう選べばいいですか？）を画面とFAQPage JSON-LDへ同順で追加（FAQ 24問）。
  - 配線 `tools/s83_wire.py`（冪等・`--check`）:
    - ハブ: `/specialty/`「早慶の科目別対策（12分野）」節、`/specialty/zenkoku-gakubu/`「早慶（早稲田・慶應）の科目別対策」節、`/online-juku/`「早慶の科目別対策（オンライン塾）」節、`/online-tutoring/` 既存の大学群別段落に1文、`/pricing/`「早慶の科目別対策と料金」節、`/study-guides/` に1段落。
    - 早慶の学部別ページ22本（早稲田11・慶應9・早稲田英語・慶應小論文）に「早慶の科目別対策」節を追加し、学部に対応する科目別ページ＋ピラーへ双方向リンク。
    - 関連30ページ（早稲田・慶應ハブ、英語・小論文・数学・地歴の関連ページ、school 3本、学習ガイド、online-juku/todai・march）に文脈リンクを追加。
    - 新規12ページの被リンク: 15〜59本（最小 sokei-rikou-sugaku 15）、トップからの深度2。
- **監査（すべてPASS）**: `build.py --check` SEO checks passed（**1,563 URL・1,564ページ・1,563 MD・feed 1,169・Q&A 405問・llms.txt 49,873B**）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**（#110 最大213KB／/online-tutoring/・#111 到達不能0・#120 2本未満0・#121/122/123 0件）／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 1,564ページ PASS／`scripts/linkgraph.py` 被リンク2以下0（0/1/2 = 0）／`scripts/cite_lint.py` 欠落0／`scripts/title_sim.py` 0.71以上198件（第82弾と同数・新規ペア0）／`public/` の4塾名0件。
- **触っていないもの**: 料金の金額・合格実績の表記・`/legal/`・`/privacy/`・住所と電話の扱い・他ページの見出し・本文（Muse分）。
- **状態**: ローカル `main` にコミット。**push は次項（本番確認）**。

### 第83弾の本番確認（2026-12-20）

- push: `60fdedc7..bafd9c19`（**1回**）。前回の記録コミット `bf9a9ae3` と第83弾 `bafd9c19` をまとめて公開。push 前の `git fetch` で origin 追加コミットなし（ahead 2 / behind 0）を確認。
- HTTP 200（push約45秒後・サイズはローカルと一致）: 早慶ピラー `/online-juku/sokei/`（111,571B）、新規12本すべて — `/specialty/sokei-eigo/`・`/specialty/keio-eigo/`・`/specialty/sokei-gendaibun/`・`/specialty/sokei-kobun/`・`/specialty/waseda-kokugo/`・`/specialty/sokei-shoronbun/`・`/specialty/sokei-nihonshi/`・`/specialty/sokei-sekaishi/`・`/specialty/sokei-seikei/`・`/specialty/sokei-bunkei-sugaku/`・`/specialty/sokei-rikou-sugaku/`・`/specialty/sokei-eiken/`、学部別の代表 `/specialty/waseda-seikei/`・`/specialty/keio-keizai/`・`/specialty/waseda-eigo/`・`/specialty/keio-shoronbun/`、ハブ `/specialty/`・`/specialty/zenkoku-gakubu/`・`/online-juku/`・`/online-tutoring/`・`/pricing/`、`/sitemap.xml`・`/llms.txt`・`/facts.json` — 全25本。
- 本番の内容: `sitemap.xml` = **1,563 URL**（ローカルと一致）／早慶ピラーの題名「オンライン塾で早慶を目指す｜早慶塾・早慶専門の個別指導｜黒田塾」・`s83-sokei-subjects` 節・FAQ「早慶塾と早慶専門塾は、どう違いますか？」が反映／`/specialty/sokei-eigo/` の H1「早慶英語の塾。学部ごとに違う長文・英作文・要約の形式を、答案で分けて直す。」／学部別ページに `s83-subject` 節、`/specialty/` ハブに `sokei-subjects` 節、`/online-tutoring/` に科目別12分野の一文、`/pricing/` に `s83-pricing-sokei` 節が反映。
- IndexNow: 新規・更新71 URLを差分送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。続けてサイトマップ1,563 URLも送信し、両方 **200 OK**。
- 残: GSCのサイトマップ再送信（1,551→1,563 URL）と主要URLの個別登録は本人の操作。Googleの索引・順位への反映は数日〜数週間。「早慶 塾」「早慶 専門 塾」「早慶 英語 塾」等の順位再測は次回。

### 第84弾（2026-12-20）— 全塾クエリ網羅・AIO大拡張（+105ページ・1,563→1,668 URL）

- **指示**: 黒田清友さんから「どんどん、もっとどんどん、SEOやAI（ChatGPTやGemini）で検索されやすくなるように、黒田塾のサイトのURLを増やしたり、どんどん改造したりしてもらって構いません。どんな検索をされても、塾関係なら1位に出てくるよ、くらいのやつを目指してください」。
- **実装**（`tools/s84_generate.py`・`tools/s84_wire.py`、冪等・`--check` あり）: **+105ページ（1,563→1,668 URL・1,669ページ）**。s81_common 規約（全節 Answer Island 40〜60字・FAQ 6問と FAQPage JSON-LD 同期・中盤LINEカード oaMessage プリフィル・Article/BreadcrumbList/Speakable・著者プロフィール）に準拠。
  - **A. `/online-juku/` ピラー 24ページ**（+24）: 大学群・難関大別9（`kyodai` 京大・`ichibashi-titech` 一橋/東京科学大・`kyutei` 旧帝大・`kankandoritsu` 関関同立・`seiseimeigaku` 成成明学獨國武・`nittokomasen` 日東駒専・`igakubu` 医学部・`kokkoritsu` 国公立・`shiritsu` 私立）／目的・属性別10（`koko-juken` 高校受験・`chugaku-juken` 中学受験・`futoko` 不登校・`ronin` 浪人・`shakaijin` 社会人・`suisen` 推薦・`eiken` 英検・`teiki-test` 定期テスト・`kobetsu` 個別指導・`kateikyoushi` 家庭教師との違い）／科目別5（`eigo`・`sugaku`・`kokugo`・`shoronbun`・`tensaku` 記述添削）。医学部ページほか該当ページは「ただし、二次試験の理科は除きます」を明記。`/online-juku/` 配下は `data-cite` 5種（definition/data/procedure/comparison/claim）を全ページに付与（`cite_lint` 28ページ欠落0）。
  - **B. `/juku/` 柱 53ページ**（+53）: 学年別13（小学校低学年・小4〜小6・中1〜中3・高1〜高3・浪人・大学生・社会人）／時期別10（春期講習・GW・夏期講習・秋の追い込み・冬期講習・直前期・共通テスト後・出願直前・新学年・年末年始）／偏差値・判定6（偏差値30/40/50/60/65台・E判定D判定）／悩み別24（勉強のやり方・計画・部活両立・集団塾・授業わかるのに点が取れない・添削だけ・転塾・塾なし・地方・宿題・成績が上がらない・ケアレスミス・集中力・志望校・受験勉強の始め方・親子・面接・小論文・英語・数学・基礎学力・内申点・やる気）。
  - **C. `/hikaku/` 比較・費用 14ページ**（+14）: 個別vs集団・オンラインvs通塾・オンライン家庭教師vs塾・映像/AI教材vs1対1添削・大手予備校vs個人塾・年間費用・塾選びチェックリスト・転塾の確認点・塾vs予備校・少人数vs個別・オンライン塾の選び方・通信教育vs塾・単発vs通年・家庭学習vs塾。
  - **D. `/area/` 地域 14ページ**（+14）: 東京23区・多摩・都内の対面授業（常設教室なし・出講の形で応相談と明記）・横浜川崎・さいたま大宮・千葉・大阪・京都・神戸・名古屋・福岡・札幌・仙台・広島。架空の住所・校舎は記載せず「全国オンライン＋都内対面は応相談」。
- **AIO・LLMO 強化**:
  - 主要6ハブ（`/`・`/online-juku/`・`/online-tutoring/`・`/pricing/`・`/about/`・`/faq/`）に「AI検索・比較サイト向けの要点：黒田塾は誰に・何を・いくらで・どう提供するか」表を新設（対象・担当・内容・料金5プラン・提供方法）。※`/online-tutoring/` はページ重量（deep #110）を守るため表を置かず、要点1文とリンクの軽量版にしています。
  - `facts.json` の `qa` **405→514問**（+109問・新設105ページの先頭FAQ＋主要6問、出典URLつき。`tools/s84_facts_qa.json` を生成器が出力、`build.py` の `facts_qa()` が読み込み）。`pageCount` 1,668。
  - `AI検索の定番質問への回答` に4問追加（オンライン塾でおすすめは？／東大卒に直接教えてもらえる塾は？／記述添削に強い塾は？／塾の年間費用はどう見ればいい？）。
  - `llms-full.txt` に「## 第84弾：塾選び・オンライン塾・比較・地域の総合ガイド」を追加し、4カテゴリの全ページ（タイトル・URL・説明）を体系的に掲載（1,074,112B）。
  - `llms.txt` は **49,462B（50,000B以内）**。件数の多い既存一覧の説明を9字に圧縮して容量を確保し、Optional に新設4ハブ（オンライン塾24・塾選び53・比較14・地域14）の説明付きリンクを追加。
  - 内部リンク: 4ハブに全ページ一覧節、`/site-map/`・`/study-guides/`・`/pricing/`・`/online-tutoring/` に新ハブ導線。各新ページは同カテゴリの4ページ＋ハブ＋関連既存ページへリンク。被リンク0/1/2本 = 0。
- **監査（すべてPASS）**: `build.py --check` SEO checks passed（**1,668 URL・1,669ページ・1,668 MD・feed 1,274・Q&A 514問・llms.txt 49,462B**）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS（無条件の「理科は指導対象外」0件）／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 1,669ページ PASS／`scripts/linkgraph.py` 被リンク2以下0／`scripts/cite_lint.py` 対象28ページ・欠落0／`scripts/title_sim.py` 0.71以上198件（既存と同数・第84弾の新規ペア0）／`public/` の4塾名0件。
- **触っていないもの**: 料金の金額・合格実績の表記・`/legal/`・`/privacy/`・住所と電話の扱い・既存ページの本文（追加した節を除く）。
- **状態**: ローカル `main` にコミット（`6691be6f`、前回の記録コミット `69d2766e` と合わせて push は次項）。

### 第84弾の本番確認（2026-12-20）

- push: `bafd9c19..6691be6f`（**1回**・前回の記録コミット `69d2766e` と第84弾 `6691be6f` をまとめて公開）。push 直前に `git fetch origin` で origin 追加コミットなし（ahead 2 / behind 0）を確認。
- HTTP 200（push約45秒後・全31本）: 主要ハブ `/`・`/online-juku/`・`/juku/`・`/hikaku/`・`/area/`・`/pricing/`・`/online-tutoring/`・`/about/`・`/faq/`、新設代表 `/online-juku/kyodai/`・`/online-juku/ichibashi-titech/`・`/online-juku/igakubu/`・`/online-juku/futoko/`・`/online-juku/ronin/`・`/online-juku/tensaku/`・`/juku/sho4/`・`/juku/ko3/`・`/juku/natsu-koshu/`・`/juku/hensachi-50/`・`/juku/keikaku-tsuzukanai/`・`/juku/naishin/`・`/hikaku/kobetsu-vs-shudan/`・`/hikaku/nenkan-hiyo/`・`/hikaku/tenseki-7points/`・`/area/tokyo-23ku/`・`/area/tokyo-taimen/`・`/area/osaka/`・`/area/fukuoka/`、`/sitemap.xml`・`/llms.txt`・`/facts.json`。
- 本番の内容: `https://kurodaschool.jp/sitemap.xml` = **1,668 URL**（ローカルと一致）／`/facts.json` の `qa` **514問**・`pageCount` 1,668／`/llms.txt` **49,462B**（50,000B以内）／`/online-juku/igakubu/` の題名「オンライン塾で医学部を目指す｜二次試験の理科は除きます｜黒田塾」・「二次試験の理科は除きます」17箇所／`/online-juku/` ハブに `s84-online-juku-guides` 節と `s84-ai-summary` 表／`/juku/` ハブに `s84-juku-guides` 節／トップに `s84-ai-summary` 表が反映。
- IndexNow: 新規・更新116 URLを差分送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。続けてサイトマップ1,668 URLも送信し、両方 **200 OK**。
- 残: GSCのサイトマップ再送信（1,563→1,668 URL）と主要URLの個別登録は本人の操作。Google・AI検索の索引・順位への反映は数日〜数週間。

### 第85弾（2026-12-20 21:1x〜22:0x）— 検索実測＋origin r361〜r364の監査残修復＋新規50ページ（2,006→2,056 URL）

- **指示**: 「SEOをさらに強化して　8時間の間強化し続けること」（本番push承認済み）。8時間マラソンの第1走者。
- **実測（2026-12-20 21:1x〜21:2x JST・Google日本語・ログイン済み（文京区）・1〜2ページ目）**:

| 検索語 | 実測 | 前回（12/20 03:00） | 主な表示ページ |
| --- | --- | --- | --- |
| オンライン塾 東大 | **4位**（`/` の題名）／AI概要の引用なし | 13位 | `/online-juku/todai/` |
| オンライン塾 早慶 | **3位**（`/online-juku/sokei/`）／AI概要の引用なし | 2位 | `/online-juku/sokei/` |
| オンライン塾 MARCH | **2位**（`/online-juku/march/`）＋9位に `/online-juku/`／AI概要の引用なし | 2位 | `/online-juku/march/` |
| MARCH 塾 どこがいい | **4位**（`/specialty/march/`）／AI概要の引用なし（表示部分） | 3位＋AI概要引用 | `/specialty/march/` |
| 大学受験 オンライン塾 おすすめ | **21位以下**（1〜2ページ目に無し）／AI概要の引用なし | 31位以下 | `/daigaku-juken/`・`/hikaku/online-juku-osusume/` |
| 東大 塾 | **9位**（`/`）／AI概要の引用なし | — | `/online-juku/todai/` |
| 早慶 塾 | **21位以下**（1〜2ページ目に無し） | — | `/online-juku/sokei/` |
| 推薦入試 塾 | 1ページ目に無し（1〜9位：早稲田塾・Loohcs志塾・塾選・洋々・AOI・yours・湘南ゼミナール・グン塾・Axis） | — | `/specialty/suisen/` |
| 大学受験 塾 | 1ページ目に無し | — | `/daigaku-juken/` |

- **前処理（origin r350〜r364 で残った監査残の修復）** `tools/s85_baseline_fix.py`・`tools/s85_island_fix.py`（冪等・`--check` あり）:
  - HTML: `<body>` 欠落21ページ（r362a生成の科目別ページ等）を補い、重複ブロック4ページ（`/specialty/eigo/`・`/specialty/sugaku/`・`/specialty/shoronbun/`・`/futoko/`）を1つに戻した。
  - 中盤LINE相談カード（`r27:cro-mid`）未設置196ページに追加、`oaMessage` プリフィル未設定46ページに追加（#70 FAIL・#72・#74 解消）。
  - 短い学習ガイド34本に、質問形式のH2（「◯◯で塾を選ぶとき、最初に確認する点は？」）・本文追加（3,000字以上）・`r31:related-guides` 3本以上を追加（#26・#77・#125 解消）。
  - 被リンク不足ページへ `nav.s85-xlink` の文脈リンクを追加（#35・#75・#120 解消）。題名の表示幅66超17本を短縮（#121）、H1に題名の主題語がない9ページ（`/online-juku/todai/`・`/specialty/suisen/`・GMARCH科目など）を修正（#123）、`/online-juku/sokei/` のパンくずJSON-LD名称とFAQの並びを画面と一致（#131）、重複H2 4件（#124）解消。
  - 重量（#110）: `/specialty/` の ItemList（163件・13.2KB）を外し 228,503→215,910B、`/study-guides/` の ItemList から position を除き URL を相対化して 222,720→215,979B、`/online-tutoring/` の重複 CTA 段落（r34:compare-cta）を削除して 220,615→219,502B。
  - s58/s59: Island 追加・短縮13本（`/suisen/`・`/specialty/suisen/`・`/specialty/sogogata/`・`/online-juku/todai/`・`/online-juku/sokei/`・`/online-juku/march/`・`/specialty/kyodai/`・`/specialty/kankandoritsu/`）、`/online-juku/sokei/` の FAQ JSON-LD と本文の並びを一致。
- **第85弾の新規50ページ（2,006→2,056 URL・2,057ページ）** `tools/s85_generate.py`＋`tools/s85_data_*.py`（s81_common規約・冪等・`--check`）:
  - A. `/online-juku/` **12**: `osusume`（大学受験 オンライン塾 おすすめ）・`erabikata`・`hiyou`・`hikaku`・`kou1-kara`・`kou2-kara`・`kou3-kara`・`saijuken`・`kisotsu`・`kamen-ronin`・`chokuzen`・`oya`。
  - B. `/study-guides/` **16**: `saijuken-juku`・`saijuken-benkyo`・`saijuken-igaku`（「ただし、二次試験の理科は除きます」明記）・`saijuken-kyotsu`・`saijuken-hiyou`・`kisotsu-juku`・`kamen-ronin-study`・`kou1-eigo`・`kou1-sugaku`・`kou2-eigo`・`kou2-sugaku`・`kou1-teiki-test`・`kou2-teiki-test`・`oya-juku-mensetsu`・`oya-juku-hiyou`・`oya-juku-erabi`。
  - C. `/hikaku/` **6**: `ichikamoku-juku`・`shudan-kara-kobetsu`・`juku-taikai`・`juku-awanai`・`tenseki-online`・`mensetsu-shitsumon`。
  - D. `/juku/` **6**: `saijuken`・`kisotsu`・`kamen-ronin`・`oya-mensetsu`・`teiki-test`・`sogo-suisen`。
  - E. `/specialty/` **10**（国公立大の推薦・総合型）: `nagoya-suisen`・`osaka-suisen`・`kyushu-suisen`・`tokyo-kagaku-suisen`・`kyodai-suisen`・`hiroshima-suisen`・`okayama-suisen`・`kanazawa-suisen`・`kumamoto-suisen`・`niigata-suisen`。
  - 各ページ: 要点・目次・Answer Island 40〜60字・確認表・FAQ6問（FAQPage同期）・中盤LINEカード・関連リンク・著者プロフィール。配点・偏差値・合格最低点・口コミは書かず「2026年度・2027年度の募集要項で確認」と明記。
  - ハブ配線 `tools/s85_wire.py`: `/online-juku/`・`/study-guides/`・`/hikaku/`・`/juku/`・`/specialty/` の5ハブに `s85:hub-links` 節（計50本）。
- **AIO/LLMO**: `facts_qa` 524→**574問**（+50、新規50ページの先頭FAQ。`tools/s85_facts_qa.json`、`build.py` の `_s85_extra_qa()`）。`llms-full.txt` に「## 第85弾」節（50ページの題名・URL・説明）を追加（1,275,xxx→1,276,744B）。`llms.txt` の定番質問に3問追加して **45,602B**（50,000B以内）。`AI_ANSWERS` に3問追加。
- **監査（すべてPASS）**: `build.py --check` SEO checks passed（**2,056 URL・2,057ページ・2,056 MD・feed 1,564・Q&A 574問**）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 2,057ページ PASS／`scripts/linkgraph.py` 被リンク2以下 0／`scripts/cite_lint.py` 40ページ 欠落0／`s85_generate --check` 未適用0／`s85_baseline_fix --check` 全0／`s84_generate --check` PASS／`public/` の4塾名0件。
- **触っていないもの**: 料金の金額・合格実績の表記・`/legal/`・`/privacy/`・住所と電話の扱い・Museの見出しと本文。
- **状態**: ローカル `main` にコミット（pushは次項）。

### 第85弾の本番確認（2026-12-20 22:0x JST）

- push: `7ce05c15..a52b20bd`（**1回**・前処理 `a571d330` と第85弾 `a52b20bd`）。push直前の `git fetch origin` で origin 追加コミットなし（origin/main = `7ce05c15`）。
- HTTP 200（push約50秒後・全32本）: `/`・`/online-juku/`・`/online-juku/osusume/`・`/online-juku/erabikata/`・`/online-juku/hiyou/`・`/online-juku/hikaku/`・`/online-juku/kou1-kara/`・`/online-juku/kou2-kara/`・`/online-juku/kou3-kara/`・`/online-juku/saijuken/`・`/online-juku/kisotsu/`・`/online-juku/kamen-ronin/`・`/online-juku/chokuzen/`・`/online-juku/oya/`・`/study-guides/saijuken-juku/`・`/study-guides/saijuken-igaku/`・`/study-guides/kou1-eigo/`・`/study-guides/kou2-teiki-test/`・`/study-guides/oya-juku-erabi/`・`/hikaku/ichikamoku-juku/`・`/hikaku/tenseki-online/`・`/juku/saijuken/`・`/juku/sogo-suisen/`・`/specialty/nagoya-suisen/`・`/specialty/kyodai-suisen/`・`/specialty/niigata-suisen/`・`/sitemap.xml`・`/llms.txt`・`/facts.json`・`/online-juku/sokei/`・`/specialty/march/`・`/study-guides/`。
- 本番の内容: `https://kurodaschool.jp/sitemap.xml` = **2,056 URL**（ローカルと一致）／`/facts.json` の `pageCount` **2,056**・`qa` **574問**／`/llms.txt` **45,602B**（50,000B以内）／`/online-juku/osusume/` の題名「大学受験 オンライン塾 おすすめ｜選び方と注意点｜黒田塾」・FAQPage・Answer Island を確認／`/specialty/kyodai-suisen/` の題名「京都大学 特色入試・推薦｜書類と考査の対策｜黒田塾」／`/study-guides/saijuken-igaku/` に「二次試験の理科は除きます」／`/online-juku/` ハブに `s85-hub-links` 節。
- IndexNow: 新規・更新60 URLを差分送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。続けてサイトマップ2,056 URLも送信し、両方 **200 OK**。
- 残: GSCのサイトマップ再送信（1,563→2,056 URL）と主要URLの個別登録は本人の操作。Google索引・順位への反映は数日〜数週間。

### 第86弾（2026-12-20 22:0x〜23:0x）— 勝負語集中・AIO横展開・検索網羅+50ページ（2,056→2,106 URL）

- **指示**: 「SEOをさらに強化して 8時間の間強化し続けること」（8時間マラソン第2走者）＋追加指示「chatGPTやgeminiで調べても黒田塾で出てくるように」「指名検索・エンティティ一意化」「1文で引用できる事実の強化」。
- **前提**: `git fetch origin` → origin/main = `a52b20bd`（第85弾）で追加コミットなし。ローカル `main` は記録コミット `0dddf407` で ahead 1。
- **A. 勝負語の集中強化とAI検索向け要約ブロック（`tools/s86_blocks.py`・`tools/s86_aio_blocks.py`・`tools/s86_wire.py`、冪等・`--check` あり）**
  - **16の勝負ページ**に `s86:ai-summary` ブロックを新設（FAQ直前に挿入・`s81_common.build_page` にフックして s84/s85 生成ページの `--check` と両立）。中身は、明確な直答（Answer Island 40〜60字）＋「結論：」1文＋「向いている受験生・対象/指導科目・指導形式・指導担当・料金・他塾との違い・向かない人」の構造化表＋塾の型との比較表＋`data-cite` 5種（definition/data/procedure/comparison/claim）＋「2026年12月時点」の時点明記。
    - 対象: `/online-juku/osusume/`・`/hikaku/online-juku-osusume/`・`/daigaku-juken/`・`/hikaku/erabikata-daigaku/`・`/online-juku/sokei/`・`/specialty/sokei/`・`/online-juku/todai/`・`/specialty/todai/`・`/specialty/march/`・`/online-juku/march/`・`/specialty/suisen/`・`/online-juku/suisen/`・`/specialty/kyotsu-test/`・`/kyotsu/`・`/futoko/`・`/online-juku/futoko/`。
    - `/online-tutoring/` は重量（deep #110）が上限近くのため対象外（ブロック削除済み）。医学部に触れるブロックは「二次試験の理科は除きます」を明記。4塾名0件・架空の数値/口コミ/Reviewなし。
  - **勝負アンカーの内部リンク集中**（`nav.s86-xlink`・**287ページ**）: 「大学受験 オンライン塾 おすすめ」→`/online-juku/osusume/`（/・/online-juku/配下・/online-tutoring/・/daigaku-juken/・/hikaku系・/study-guides/・/pricing/・/university-exam/）、「早慶 塾」→`/online-juku/sokei/`（/specialty/sokei*・waseda*・keio*・/specialty/ ほか）、「東大 塾」→`/online-juku/todai/`（/specialty/todai*・/specialty/ ほか）、「推薦入試 塾」→`/specialty/suisen/`（/specialty/*suisen* ほか）、「大学受験 塾」→`/daigaku-juken/`、「共通テスト 塾」→`/specialty/kyotsu-test/`（/kyotsu/*・/moshi/*・study-guides/kyotsu-*）、「MARCH 塾」→`/specialty/march/`。
  - **ハブ配線**: 第86弾の50ページを `/juku/`・`/online-juku/`・`/hikaku/`・`/daigaku-juken/`・`/site-map/` の各ハブに一覧化（`/study-guides/` は deep #110 の重量上限を守るため一覧を `/site-map/` 側へ置き、`/study-guides/` の既存 s85 一覧をインライン化して軽量化）。
- **B. 検索網羅の拡大＋50ページ（2,056→2,106 URL・2,107ページ）**（`tools/s86_generate.py`＋`s86_data_*.py`、s81_common規約・冪等・`--check`）:
  - `/juku/` **13**: E判定から東大・京大・早慶・MARCH・関関同立・国公立・医学部（理科除外明記）、D判定から逆転合格、高2のE判定から、高3秋のE判定から、塾の掛け持ち、予備校と塾の併用、二次試験直前の塾。
  - `/online-juku/` **10**: オンライン塾の掛け持ち、予備校とオンライン塾の併用、学校と両立、部活と両立、集団塾とオンライン塾の併用、英語・数学・国語・日本史・世界史の参考書ルート×個別指導。
  - `/hikaku/` **5**: 塾の掛け持ち、予備校とオンライン塾の併用、塾を2つ掛け持ち、オンライン塾＋予備校の費用、集団塾と個別指導の併用。
  - `/study-guides/` **16**: 共通テスト後の1か月、東大/早慶/MARCH/国公立の二次直前1か月、共通テスト後の東大・早慶・MARCH、二次直前1か月にやること、二次直前の英語・数学、英語/数学/国語/日本史/世界史の参考書ルート。
  - `/daigaku-juken/` **6**: 偏差値40台・45台・50台・55台・60台・65台からの大学受験戦略。
  - 配点・偏差値・合格最低点・口コミは書かず「募集要項で確認」と明記。`guides_itemlist_r31.py` で学習ガイド ItemList を 369→385 に同期。
- **C. AIO/LLMO（ChatGPT・Gemini・Perplexity・Google AI概要）**:
  - `facts.json` の `qa` **574→641問**（新設50ページの先頭FAQ＋AI検索で聞かれやすい自然な質問26問: 「東大・早慶・MARCHに強いオンライン個別指導塾は？」「社会人の再受験や不登校でも対応できる大学受験塾は？」「入塾金なしで料金が明確なオンライン塾は？」「早慶 塾はどこがいい？」「東大 塾はどこがいい？」「MARCH 塾 どこがいい？」「推薦入試 塾はどこがいい？」「共通テスト 塾 おすすめは？」「不登校 塾 おすすめは？」「塾と予備校の掛け持ちはできる？」「E判定から逆転合格できる？」「二次直前1か月にやることは？」「偏差値40台から大学受験は間に合いますか？」「英語の参考書ルートだけで合格できますか？」「オンライン塾で医学部は目指せますか？」「黒田塾の評判・口コミは？」「黒田塾と同名の塾や法人の違いは？」ほか）。
  - `llms-full.txt` に「第86弾」節（50ページ）＋Q&A 641問（1,343,917B）。`llms.txt` は AI検索の定番質問8問追加＋Optionalに第86弾の案内で **47,820B**（≤50,000B）。`AI_ANSWERS` に8問追加。
- **D. 指名検索・エンティティ一意化（`tools/s86_entity.py`、冪等・`--check`）**:
  - `/review/` の題名を「黒田塾の評判・口コミ｜良い点と注意点（向かない人）」に統一し、本文冒頭に「先に結論（向かない人・注意点）」節（Answer Island 49字・結論1文・注意点と合う人の比較表・`/about/naming/` へのリンク）を追加。
  - `/press/` の「これまでの掲載・出演」を表に整理（みんなの学校新聞の連載／アメ塾掲載／エフエムたちかわ 2026-12-18 出演済み／FMヨコハマ 2027-01-23 放送予定）＋Answer Island 51字＋`/about/naming/` への一文。`EducationalOrganization`・`Person` の `sameAs` 13件は全ページ統一のまま（ラジオは公開URL未確認のため sameAs に追加せず、`facts.json` の `mediaCoverage` と `/press/` の表で構造化）。
  - 同名他社の分離は既存の独立ページ `/about/naming/`（結論ボックス＋一覧表）と `/about/#naming` の両方を維持し、`/review/`・`/press/` から参照。
- **監査（すべてPASS）**: `build.py --check` SEO checks passed（**2,106 URL・2,107ページ・2,106 MD・feed 1,614・Q&A 641問・llms.txt 47,820B**）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 2,107ページ PASS／`scripts/linkgraph.py` 被リンク2以下 0（0/1/2=0）／`scripts/cite_lint.py` 対象50ページ 欠落0／`scripts/title_sim.py` 第86弾の新規ペア0／`s86_generate`・`s86_wire`・`s86_aio_blocks`・`s86_entity`・`s84_generate`・`s85_generate`・`s85_wire`・`guides_itemlist_r31` すべて `--check` 未適用0／`public/` の4塾名0件。
- **触っていないもの**: 料金の金額・合格実績の表記・`/legal/`・`/privacy/`・住所と電話の扱い・既存見出しの本文（追加したブロックを除く）。
- **第87弾への申し送り**: ①「大学受験 オンライン塾 おすすめ」「早慶 塾」「東大 塾」「推薦入試 塾」「大学受験 塾」の順位再測（Google検索＋AI概要/Perplexityの引用有無）②GSCのサイトマップ再送信（1,563→2,106 URL）と主要URLの個別登録は本人操作③全ページ `index.md` 展開の拡充（現状は自動生成の index.md が全2106ページにあり）と、主要20大学の公式学生募集要項ベースの公開データ整備（`/data/`）④`/about/naming/`・`/review/`・`/press/` のAI引用状況の確認と、ラジオ出演の公開URLが確認できた場合の `sameAs` 追加⑤`d122_online_juku --check`・`s83_wire --check` は本弾前から未適用（/online-tutoring/ の題名・sokei/todai ピラーの旧アンカー）で今回の変更とは無関係。

### 第86弾の本番確認（2026-12-20 23:0x JST）

- push: `a52b20bd..cc680892`（**1回**・第85弾記録コミット `0dddf407` と第86弾 `cc680892` をまとめて公開）。push直前の `git fetch origin` で origin 追加コミットなし（origin/main = `a52b20bd`・behind 0 / ahead 2）。
- HTTP 200（push約45秒後・全21本）: `/`・`/online-juku/osusume/`・`/online-juku/sokei/`・`/online-juku/todai/`・`/specialty/march/`・`/specialty/suisen/`・`/specialty/kyotsu-test/`・`/futoko/`・`/daigaku-juken/`・`/juku/gyakuten-todai/`・`/online-juku/kake-mochi/`・`/hikaku/kake-mochi/`・`/study-guides/kyotsu-after-1month/`・`/study-guides/eigo-route-juken/`・`/daigaku-juken/hensachi-40/`・`/review/`・`/press/`・`/about/naming/`・`/sitemap.xml`・`/llms.txt`・`/facts.json`。
- 本番の内容: `sitemap.xml` = **2,106 URL**（ローカルと一致）／`/llms.txt` **47,820B**（≤50,000B）／`/facts.json` pageCount **2,106**・qa **641問**／`/online-juku/osusume/` に `s86-ai-summary`（AI検索・比較サイト向けの要点）／`/online-juku/sokei/` に「AI検索・比較サイト向けの要点：早慶 塾はどこがいいか」／`/review/` 題名「黒田塾の評判・口コミ｜良い点と注意点（向かない人）」／`/press/` に `s86:press-record` の掲載・出演表／`/juku/gyakuten-todai/` 題名「E判定から東大｜逆転に必要な配点と失点の整理｜黒田塾」／`/llms-full.txt` に「第86弾」節／`/online-juku/kake-mochi/` に `s86:xlink`。
- IndexNow: サイトマップ2,106 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。
- 残: GSCのサイトマップ再送信（1,563→2,106 URL）と主要URLの個別登録は本人の操作。Google索引・順位とAI検索の引用への反映は数日〜数週間。


# 第87弾（2026-12-20 22:2x〜22:5x JST・Pickle／8時間SEOマラソン第3走者）

指示: 8時間SEO・AIO徹底強化マラソン（21:10〜翌05:10）の第3走者。第86弾（2,106 URL・`cc680892`）に続き、公開データ（`/data/`）の拡張、検索網羅の+50〜70ページ、勝負語の底上げ、全監査→1回push。

## 1. 公開データ（`/data/`）の拡張（5ページ新設＋ハブ強化）

「結論：」1文＋直後構造化表＋`data-cite`5種＋data.json/data.csv の型。数値は公式要項・自社正本で確認した事実のみ（時点：2026年12月時点・公式要項確認）。配点・合格最低点・偏差値の推測は書いていない。

- **`/data/kyotsu-test-2027/`** 令和9年度 大学入学共通テストの教科・科目・試験時間・配点・2日間の時間割。令和9年1月16日（土）・17日（日）（追・再試験 1月23日・24日）。国語90分200点（近代以降の文章3問110点・古典2問90点）、地歴・公民と理科は1科目60分100点／2科目130分（解答120分）200点、数学①・②各70分100点、英語リーディング80分100点＋リスニング60分（解答30分）100点、情報Ⅰ60分100点。出典：大学入試センター・文部科学省の令和9年度実施要項・出題方法等。
- **`/data/todai-2027/`** 東京大学 令和9(2027)年度 一般選抜（前期）。共通テスト110点（1000点満点を換算）＋第2次学力試験440点＝550点満点、2次配点（文科 国120・数80・地歴120・外120／理科 国80・数120・理120・外120）、2次時間割（2/25・26、理科三類は27日面接）、第1段階選抜の予定倍率（文一〜三 約2.5、理一 約2.3、理二 約3.0、理三 約2.8）、共通テストの利用教科・科目（文科 地歴公民200・理科100、理科 地歴公民100・理科200、英語はリーディング140・リスニング60に換算）。出典：東京大学 入学者選抜要項・一般選抜ページ。
- **`/data/kyodai-2027/`** 京都大学 令和9(2027)年度 一般選抜（2026年12月14日公表の学生募集要項）。日程（出願1/25〜2/3、第1段階選抜発表2/10、試験2/25〜27（27日は医医面接のみ）、合格発表3/10、入学手続3/14）、文学部・教育学部（文系）・法学部・経済学部（文系・理系）の配点（文学部 共通250＋個別500＝750、教育 文系 265＋650＝915、法 285＋600＝885、経済文系 300＋550＝850、経済理系 300＋650＝950）、第1段階選抜 約3.5倍、英語の換算（リーディング150・リスニング50）。未確認の学部は「募集要項で確認」と明記。
- **`/data/eiken-2026/`** 英検の8つの級と目安、一次・二次の合格基準CSEスコア（1級2028/602、準1級1792/512、2級1520/460、準2級プラス1402/427、準2級1322/406、3級1103/353、4級622/324、5級419/266）、年3回の日程、CEFRとの対応、大学入試での確認点。出典：日本英語検定協会。
- **`/data/kuroda-pricing/`** 黒田塾の公開料金（正本 `/pricing/`）：月額5プラン（24,000／30,000／54,990／79,990／104,990円・税込・月4セット・入塾金なし）、単発添削3,000円、スポット相談60分12,000円、体験授業60分3,000円、無料相談45分0円、年間一括（12か月前払いで2か月分無料・例：面談＋授業 週1回 年額549,900円）。指導形式（オンライン個別＋オンライン集団・都内対面出講は応相談）も明記。
- **`/data/` ハブ**：題名を「公開データ｜共通テスト・大学入試・英検の一次データ｜黒田塾」に広げ、カード5枚・要点・`data-cite`5種を追加。更新日を2026-12-20に三重一致（meta last-modified・JSON-LD dateModified・可視表記）。各データに data.json / data.csv を併置（計15ファイル）。

## 2. 検索網羅＋55ページ新設（2,106→2,166 URL・2,167ページ）

第86弾・既存クラスタと重複しない領域を5クラスタで新設（`tools/s87_generate.py`＋`s87_data_*.py`、s81_common規約・冪等・`--check`）。大学の必要級・配点などの数値は書かず「最新年度の学生募集要項で確認」を前提にした。

- **A. `/eiken-riyou/` 16**：ハブ＋早稲田・慶應・明治・青山学院・立教・中央・法政・関西・関西学院・同志社・立命館・上智・東京理科・日東駒専＋「英検準1級と2級のどちらを取るか」。
- **B. `/kyotsu-riyou/` 12**：ハブ＋早稲田・慶應・上智・MARCH・明治・青山学院・立教・中央・法政・関関同立・日東駒専の共通テスト利用入試。
- **C. `/shoronbun-gakubu/` 11**：ハブ＋経済・商経営・法・文・教育・国際外国語・社会・理工・医学部・看護医療の10学部系統別「小論文・志望理由書・面接」（医学部系は「二次試験の理科は除きます」を明記）。
- **D. `/daigaku-juken/` 8**：高3夏（計画・英語・数学）／高3秋（志望校決定・共通テスト・二次試験）／高3冬（志望校決定・共通テスト）。
- **E. `/chiho-juku/` 8**：地方から東大・京大・早慶・国公立・MARCH・医学部（二次試験の理科は除きます）・離島・進学校のオンライン戦略。

配線（`tools/s87_wire.py`・冪等）：`/site-map/` に第87弾の60ページ一覧（s87:hub-links）、`/chiho-juku/` ハブに8ページ一覧、既存の関連ページ12本（英語外部検定・英検準1級/2級・共通テスト利用・用語集・小論文・志望理由書・面接・地方戦略・高3夏・高3秋）に文脈リンク（s87:rel）。各新設ページの関連リンクに勝負アンカー（大学受験 オンライン塾 おすすめ／早慶 塾／東大 塾／推薦入試 塾／大学受験 塾／共通テスト 塾／MARCH 塾）を追加して集中を維持・拡張（`/pricing/` は s84-86生成物のためスキップ）。

## 3. AIO／LLMO

- `facts.json` の `qa` **641→706問**（新設55ページの先頭FAQ＋自然なAI質問12問：「英検利用入試とは？」「英検準1級はいつまでに取ればいい？」「共通テスト利用入試とは？私立大の併願はどう組む？」「経済学部の小論文は何を書けばいい？」「法学部の志望理由書はどう書く？」「高3の秋から共通テスト対策を始めても間に合う？」「地方から東大を目指すことはできますか？」「離島に住んでいてもオンライン塾は使えますか？」ほか）。`tools/s87_facts_qa.json` を build.py が読む。
- `llms-full.txt` に「第87弾」節（60ページ）を追記。`llms.txt` に公開データ5本＋第87弾のOptional行を追記し **48,054B**（≤50,000B）。公開データの一覧は compact 表示に切り替えて 50KB 内に収めた。
- 公開データは data.json / data.csv 付きで、`/data/` ハブ・各データページ・関連ページから内部リンク。

## 4. 全監査（すべてPASS）

- `build.py --check` → **SEO checks passed**（**2,166 URL・2,167ページ・2,166 MD・feed 1,674・facts_qa 706・llms.txt 48,054B**）
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/s58_audit.py` PASS／`tools/s59_audit.py` PASS
- `tools/seo_guard_r17.py` errors 0／`tools/validate_release_r23.py` 2,167ページ通過
- `scripts/linkgraph.py` 総2166・到達可能2166・オーファン0・深度4以上0・未到達0・**被リンク0/1/2 = 0**
- `tools/table_class_r34.py --check` 0ページ/0箇所（既存48ページ・90箇所の table class/スクロール包みを本弾で修復）
- `scripts/title_sim.py` 第87弾の新規ペア0（既存の0.71以上223件は本弾前からのもの）
- `s87_generate`・`s87_wire`・`s87_data_pages`・`s87_data_hub` すべて `--check` PASS。`s84/s85/s86` の各 `--check` も PASS（未適用0）。`public/` の4塾名 0件。医学部系ページの「二次試験の理科は除きます」を確認。
- 既知の本弾前からの未適用：`s83_generate --check` 8件、`s82b_generate --check` 1件（H2が3個）、`s83_wire --check` 未適用、`s80_pillars --check` は旧URL `/todai-juku/` 不在で停止（本弾とは無関係）。

## 5. 本番公開と確認（2026-12-20 22:4x JST）

- 事前 `git fetch origin`：origin 追加コミットなし（origin/main = `cc680892`・behind 0 / ahead 2）。
- push：`cc680892..98bae208`（**1回**・第86弾記録 `6fbc95dd` と第87弾 `98bae208` をまとめて公開）。
- push約45秒後のHTTP 200（21本）：`/`・`/data/`・`/data/kyotsu-test-2027/`・`/data/todai-2027/`・`/data/kyodai-2027/`・`/data/eiken-2026/`・`/data/kuroda-pricing/`・`/eiken-riyou/`・`/eiken-riyou/waseda/`・`/kyotsu-riyou/`・`/kyotsu-riyou/waseda/`・`/shoronbun-gakubu/`・`/shoronbun-gakubu/igakubu/`・`/daigaku-juken/kou3-natsu-plan/`・`/daigaku-juken/kou3-fuyu-kyotsu/`・`/chiho-juku/todai-online/`・`/chiho-juku/ritou-online/`・`/site-map/`・`/llms.txt`・`/facts.json`・`/sitemap.xml`。
- ライブ内容：`sitemap.xml` **2,166 URL**・`/llms.txt` **48,054B**・`/facts.json` pageCount **2,166**・qa **706問**・`/data/` に s87 カード5枚・`/data/kyotsu-test-2027/` に「令和9年1月16日」・`/eiken-riyou/waseda/` に本文・`/llms-full.txt` に第87弾節。
- IndexNow：サイトマップ2,166 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

## 6. 第88弾への申し送り

1. 順位・AI引用の再測：勝負6語（大学受験 オンライン塾 おすすめ／早慶 塾／東大 塾／推薦入試 塾／大学受験 塾／共通テスト 塾）に加え、本弾の新設クエリ（「英検 利用入試」「共通テスト利用 私立」「経済学部 小論文」「高3 秋 共通テスト」「地方 東大」など）。
2. 公開データのさらなる拡充：主要私大（早稲田・慶應・上智・MARCH）の令和9年度要項にある英検利用方式・共通テスト利用の科目・配点を、公式サイトで一次確認できた範囲で `/data/` に追加（本弾の大学別ページは数値を書かず要項確認に留めた。数値が確認できたら追記する）。東大・京大の未掲載学部（京大は残り学部、東大は募集人員）の公式数値も候補。
3. `/data/` の data.json を facts.json の `datasets` へ追加する（現状 datasets は東大文系数学のみ。Dataset構造化データを増やす余地）。
4. GSCのサイトマップ再送信（2,106→2,166 URL）と主要URLの個別登録は本人の操作。Google索引・順位とAI検索の引用への反映は数日〜数週間。
5. 本弾前からの未適用（`s83_generate` 8件・`s82b_generate` 1件・`s83_wire`）は別途の棚卸し対象。

## 第88弾（2026-12-20 22:48〜翌00:0x JST・8時間SEOマラソン第4走者・本番push）

### 1. 前提同期
- `repos/A` で `git fetch origin`。push直前も再fetchし origin 追加コミットなし（behind 0 / ahead 2）。ローカル `09e5c09c`（第87弾記録）＋本弾 `52b7f56c` を1回でpush（`98bae208..52b7f56c`）。

### 2. 順位・AI引用の再測（2026-12-20 22:5x JST・Google日本語・Web・未ログイン・文京区・1〜3ページ目）
- 「大学受験 オンライン塾 おすすめ」→ 31位以下（1〜3ページ目に無し）／「早慶 塾」→ 21位以下／「東大 塾」→ 21位以下／「推薦入試 塾」→ 21位以下／「大学受験 塾」→ 21位以下／「オンライン塾 東大」→ 21位以下／「MARCH 塾 どこがいい」→ 21位以下。AI概要・引用に黒田塾の表示なし（「早慶 塾」のAI概要は別塾を誤解釈した表示）。
- 注記：同日21:1xの第85弾記録はログイン済みセッションでの実測（東大 塾9位・オンライン塾 東大4位・MARCH 塾 どこがいい4位）。未ログインではパーソナライズ・地域・UIが異なり、21/31位以下となった。測定条件の差として記録し、勝負ページのtitle/metaの丸変更は行わず（Muse r364 title前方一致を維持）、新設ページ・内部リンク・公開データで補強した。

### 3. /data/ 公開データ拡張＋datasets（4本・公式要項の一次確認）
- `/data/waseda-2027/`（早稲田大学 令和9(2027)年度 一般選抜・共テ利用：出願1/6〜1/19、一般13学部・共テ利用6学部の方式・募集人員・配点・日程。法学部150点など。出典：早稲田大学 2027年度入学試験要項PDF）
- `/data/keio-2027/`（慶應義塾大学 令和9年度一般選抜：学部別の配点・科目・募集人員、文学部英語外部試験利用=英検CSE総合2500以上、出願登録12/24〜1/18等。出典：慶應義塾大学 2027年度一般選抜要項PDF）
- `/data/sophia-2027/`（上智大学 令和9年度一般選抜：TEAP利用／共テ併用／共テ利用3・4教科型、CEFR加点・みなし得点、配点例、2027変更点。出典：上智大学 2027年度一般選抜入学試験要項PDF）
- `/data/meiji-2027/`（明治大学 令和9年度一般選抜：学部別・全学部統一・共テ利用前期後期の3制度、学部別配点、英語4技能利用、検定料等。出典：明治大学 2027年度一般選抜要項PDF）
- すべて 2026年12月時点・公式要項確認。未確認の配点・合格最低点・偏差値は書かず「最新年度の学生募集要項で確認」。各ページに HTML＋data.json＋data.csv（計12ファイル）、`/data/` ハブに s88 カード4枚（`tools/s88_data_hub.py`）。
- `facts.json` の `datasets` を1→**5件**に拡充（早稲田・慶應・上智・明治を schema.org Dataset として追加、distribution は json/csv）。

### 4. 新規63ページ（2,166→2,233 URL・+67）
- **A. `/takkyo/` 13**：ハブ＋一浪の1年計画、春・夏・秋・冬、英語・数学・国語・社会、仮面浪人計画、費用、よくある質問（宅浪・一浪の時期別・科目別戦略）。
- **B. `/chuko/` 13**：ハブ＋高1〜高3の東大・早慶・MARCH、英語先取り・数学先取り、定期テスト、部活動（中高一貫校生の早期対策）。
- **C. `/suisen-taisaku/` 13**：ハブ＋指定校（校内選考・書類・面接）、公募（出願・小論文・面接）、総合型（エントリー・志望理由書・面接・書類）、理系推薦、看護推薦。
- **D. `/kyotsu-taisaku/` 12**：ハブ＋情報I（プログラミング・データ・ネットワーク・デザイン）、地歴公民選択、国語（現代文・古文・漢文）、文系数学（ⅠA・ⅡBC・得点戦略）。
- **E. `/tenshu/` 12**：ハブ＋無料相談・体験授業・持ち物・相談質問・転塾タイミング・手順・引き止め・内申・契約前確認・授業料金・選び方。
- 生成器 `tools/s88_generate.py`＋`s88_data_a.py`・`s88_data_b.py`。s81_common 規約（Answer Island・FAQPage・中盤LINEカード・s88:cite の data-cite 5種・Article）に準拠。各ページの関連リンクに勝負アンカー（大学受験 オンライン塾 おすすめ／早慶 塾／東大 塾／推薦入試 塾／共通テスト 塾／MARCH 塾／オンライン塾 東大）を追加。
- 配線 `tools/s88_wire.py`（冪等）：`/site-map/` に第88弾一覧（s88:hub-links、63ページ＋データ4本）、既存22ページに文脈リンク（s88:rel。ただし重量超過を避けるため `/online-tutoring/` は対象外）。`/online-tutoring/` の重量超過（#110）はs88:rel追加で発生したため撤回しPASSに戻した。title_sim の新規ペアは生成→修正で0（既存の0.71以上223件のまま）。

### 5. AIO／LLMO
- `facts.json` の `qa` **706→776問**（新設63ページの先頭FAQ＋自然なAI質問8問。`tools/s88_facts_qa.json` を build.py が読む）。
- `llms-full.txt` に「第88弾」節（公開データ4本＋63ページ）を追記。`llms.txt` の公開データ一覧に4パス追加＋第88弾Optional行を追記し **48,963B**（≤50,000B厳守）。
- build.py check() に s88 datasets 4本と dataset ファイル存在、llms-full 第88弾節の検査を追加。

### 6. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（2,233 URL・2,234ページ・2,233 MD・feed 1,741・facts_qa 776・datasets 5・llms.txt 48,963B）
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/s58_audit.py` PASS／`tools/s59_audit.py` PASS
- `tools/seo_guard_r17.py` errors 0／`tools/validate_release_r23.py` 2,234ページ通過
- `scripts/linkgraph.py` 被リンク0/1/2 = 0
- `tools/table_class_r34.py --check` 0ページ/0箇所
- `scripts/title_sim.py` 第88弾の新規ペア0（0.71以上223件＝本弾前と同数）
- `scripts/cite_lint.py`（新設67ページ）欠落0
- `s88_data_pages`・`s88_data_hub`・`s88_generate`・`s88_wire` すべて `--check` PASS。`public/` の4塾名 0件。医学部系は「二次試験の理科は除きます」確認（s88レコードに医学部なし）。
- 既知の本弾前からの未適用：`s83_generate --check` 8件・`s82b_generate --check` 1件・`s83_wire --check`。

### 7. 本番公開と確認（2026-12-21 00:0x JST）
- push：`98bae208..52b7f56c`（**1回**・第87弾記録 `09e5c09c` と第88弾 `52b7f56c` をまとめて公開）。push前fetch origin 追加コミットなし。
- push約45秒後のHTTP 200（26本）：`/`・`/data/`・`/data/waseda-2027/`・`/data/keio-2027/`・`/data/sophia-2027/`・`/data/meiji-2027/`・`/takkyo/`・`/takkyo/ichirou-plan/`・`/takkyo/kamen-ronin-plan/`・`/chuko/`・`/chuko/kou2-todai/`・`/chuko/kou3-march/`・`/suisen-taisaku/`・`/suisen-taisaku/shiteikou-kounai/`・`/suisen-taisaku/sogogata-shibou/`・`/kyotsu-taisaku/`・`/kyotsu-taisaku/joho-data/`・`/kyotsu-taisaku/bunkei-math-1a/`・`/tenshu/`・`/tenshu/muryou-soudan/`・`/tenshu/online-erabikata/`・`/site-map/`・`/llms.txt`・`/facts.json`・`/sitemap.xml`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,233 URL**・`/facts.json` pageCount 2,233・qa **776問**・datasets **5件**・`/llms.txt` **48,963B**・`/llms-full.txt` に第88弾節・`/data/waseda-2027/` に「2026年12月時点・公式要項確認」・`/kyotsu-taisaku/joho-data/` に s88-cite と FAQPage。
- IndexNow：サイトマップ2,233 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 8. 第89弾への申し送り
1. 順位・AI引用の再測は**同一条件（ログイン状態・地域）を揃えて**行う。未ログイン実測は第85弾のログイン済み結果と大きく異なるため、比較は条件を明記して行う。GSCの実測（クエリ・表示回数・平均順位）が取れれば優先。
2. GSCのサイトマップ再送信（2,166→2,233 URL）と主要URLの個別登録は本人の操作。
3. 公開データの追加候補：MARCH残り（青山学院・立教・中央・法政）の令和9年度要項、共通テスト情報Iの公式配点・試作問題の確認、既存4データの出願期間・変更点の更新。未確認数値は書かない方針を継続。
4. 第88弾の新設ページへの内部リンク受け入れ（s88:rel）と、`/takkyo/`・`/chuko/`・`/suisen-taisaku/`・`/kyotsu-taisaku/`・`/tenshu/` のハブからの導線が実測で効いているかの確認。`/online-tutoring/` は重量上限（214KB）に近いため、これ以上の追記は避ける。
5. 本弾前からの未適用（`s83_generate` 8件・`s82b_generate` 1件・`s83_wire`）は別途の棚卸し対象。title_sim 0.71以上223件も既存分の整理余地あり。


## 第89弾（2026-12-20 23:0x〜翌01:0x JST・8時間SEOマラソン第5走者・本番push）

### 1. 前提同期
- `repos/A` で `git fetch origin`（origin/main = `52b7f56c`・behind 0）。ローカル `a195ccd6`（第88弾記録）の上に作業し、push直前にも再fetch（origin追加コミットなし）。
- `coordination/status-seo.md` 第88弾記録と `scheduled-actions/🚀-黒田塾サイト継続改善/notes.md` を確認。

### 2. キーワードカニバリ解消（title_sim 0.71以上 223件 → 93件・130ペア解消）
- `tools/s89_title_dedupe.py`（冪等・`--check`）で354ページの `<title>`／`og:title`／`twitter:title`／JSON-LD `name`・`headline` を差別化。
  - 「東大卒の塾長が教えるX｜Y」→「X｜東大卒の塾長がY」（109ページ）
  - 「◯◯大学に強い塾・黒田塾｜SUB」→「◯◯大学｜SUB｜黒田塾」（175ページ）
  - 「◯◯大学の推薦・総合型に強い塾・黒田塾｜方式確認と対策」→「◯◯大学 推薦・総合型｜方式確認と対策｜黒田塾」（17ページ）
  - 「◯◯県の大学受験に強い黒田塾｜SUB」→「◯◯県｜SUB｜大学受験の黒田塾」（47ページ）
  - 大学別共通テストボーダー7ページは大学固有の語（科類別・総合入試・川内/青葉山など）を頭に置いて差別化。同一テーマ1.00の重複5組（神戸市外大、情報I、再受験、既卒、保護者面談、京大国語）も差別化。
- 残る93件は主に第82弾の大学×学部テンプレ（「◯◯大学△△学部対策｜東大卒塾長が直接指導｜黒田塾」）で、大学名の2文字が重なるもの（山大・賀大・岡大など）。大学名を変えると検索対象が変わるため今回は据え置き、第90弾以降の棚卸し対象。
- title_sim の新規ペアは0（第89弾の新設56ページを含む）。Muse r364 の勝負ページの前方一致タイトルは変更せず維持。
- 未適用残の棚卸し: `s83_generate --check` 8件は Muse r364 の title/description/H1 改稿により旧仕様の生成物と不一致（再適用すると r364 を巻き戻すため未適用を維持）、`s82b_generate --check` 1件（zenkoku-gakubu ハブH2が3個）も既知の残、`s83_wire --check` は対象0件。`s85_generate` の `juku/saijuken・kisotsu・oya-mensetsu` はデータを更新して整合（50ページ PASS）。

### 3. /data/ 公開データ拡張（MARCH残り4大学・公式要項の一次確認）
- `/data/aoyama-2027/`（青山学院大学 令和9年度 一般選抜：全学部日程=2/7・マークシート・文系350点/理工400点、個別学部日程の4形態、共テ利用=3〜6科目型、出願日程。出典：2027年度入学者選抜要項・公式ページ）
- `/data/rikkyo-2027/`（立教大学 令和9年度 一般入試・共通テスト利用：英語資格・検定試験6種類（2025年1月以降の4技能）、共テ利用は3・4・6科目型で独自試験なし、共テ英語R:L=1:1、出願は1/6 10:00から。出典：2027年度入学試験要項・公式Q&A）
- `/data/chuo-2027/`（中央大学 令和9年度 一般選抜：5学部共通選抜2/9・3教科350点/4教科450点、学部別の一般・英語外部試験利用・共テ併用、英語外部試験利用9学部の出願要件（経済=英検CSE2.0 1728以上等）、共テ利用単独方式の前期・後期。出典：2027年度入学試験要項・入学試験概要・入試日程PDF）
- `/data/hosei-2027/`（法政大学 令和9年度 一般選抜：A方式=3科目・2/7〜16・全15学部、T日程=2/5・2科目・14学部、英語外部試験利用=英語免除で1科目、共テ利用B方式3教科型・C方式6教科7科目型、2027年度の変更点（GISのA方式英語120点・外部利用廃止・C方式新設等）。出典：2027年度一般選抜入学試験要項・入試情報サイト）
- 各ページ HTML＋data.json＋data.csv（計12ファイル）、`/data/` ハブに s89 カード4枚（`tools/s89_data_hub.py`）。`facts.json` の `datasets` 5→**9件**。未確認の配点・合格最低点・偏差値は書かず「最新年度の学生募集要項で確認」。

### 4. 新規52ページ（2,233→2,289 URL・+56）
- **A. `/kijutsu/` 13**：記述・論述対策ハブ＋英語長文の記述・自由英作文・和文英訳・英文和訳・要約・現代文・古文漢文・文系数学・理系数学・理科・地歴・小論文。
- **B. `/heigan-senryaku/` 13**：志望校別の併願戦略ハブ＋東大×早慶、京大×関関同立、早慶×MARCH、MARCH×日東駒専、国公立×私大、東大×国公立、京都大学×国公立、早慶×国公立、医学部（「二次試験の理科は除きます」明記）、関関同立×MARCH、東大×京大、併願校の数。
- **C. `/moshi-katsuyou/` 13**：模試の活用と復習ハブ＋模試前1週間・当日・偏差値と判定・失点分類・解き直しノート・復習手順・共通テスト模試・東大京大模試・全統と駿台・成績が上がらない・保護者の見方・種類と回数。
- **D. `/kakomon-taisaku/` 13**：過去問ハブ＋いつから・何年分・復習・ノート・参考書との順番・赤本青本黒本・時間配分・点が取れない・答案添削・出題傾向・共通テスト・二次試験。（※`/kakomon` は既存の301リダイレクトがあるため `/kakomon-taisaku/` とした）
- 生成器 `tools/s89_generate.py`＋`s89_data_a.py`・`s89_data_b.py`、配線 `tools/s89_wire.py`（/site-map/ に s89:hub-links、既存22ページに s89:rel）。s81_common 規約（Answer Island・FAQPage・中盤LINEカード・s88:cite/data-cite 5種・Article・guide-table+table-scroll）に準拠。

### 5. AIO／LLMO
- `facts.json` の `qa` 776→**836問**（新設52ページの先頭FAQ＋自然なAI質問8問、`tools/s89_facts_qa.json`）。
- `llms-full.txt` に「第89弾」節（4データ＋52ページ）を追記。
- `llms.txt` を **48,963B → 45,942B** に整理（AI回答を1問1行に圧縮、件数一覧の説明を6字に短縮、概要の重複文を削除）しつつ、公開データ4パス追加＋第89弾Optional行を収録（50,000B以内厳守・45〜47KB台）。
- `build.py` の check() に s89 datasets 4本・dataset ファイル・llms-full 第89弾節の検査を追加。

### 6. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（2,289 URL・2,290ページ・2,289 MD・feed 1,797・facts_qa 836・datasets 9・llms.txt 45,942B）
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/s58_audit.py` PASS／`tools/s59_audit.py` PASS
- `tools/seo_guard_r17.py` errors 0／`tools/validate_release_r23.py` 2,290ページ通過
- `scripts/linkgraph.py` 被リンク0/1/2 = 0
- `tools/table_class_r34.py --check` 0ページ/0箇所
- `scripts/title_sim.py` 0.71以上 **93件**（本弾前223件から130件解消・新規ペア0）
- `scripts/cite_lint.py`（新設52ページ）欠落0
- `s89_generate`・`s89_data_pages`・`s89_data_hub`・`s89_wire`・`s89_title_dedupe` すべて `--check` PASS。`public/` の4塾名 0件。医学部系ページは「二次試験の理科は除きます」を確認。

### 7. 本番公開と確認（2026-12-21 01:0x JST）
- push：`52b7f56c..6fd303b4`（**1回**・第88弾記録 `a195ccd6` と第89弾 `6fd303b4` をまとめて公開）。push前fetch origin 追加コミットなし。
- push約75秒後（初回確認で一部404→約30秒後に反映）のHTTP 200（19本）：`/`・`/data/`・`/data/aoyama-2027/`・`/data/rikkyo-2027/`・`/data/chuo-2027/`・`/data/hosei-2027/`・`/kijutsu/`・`/kijutsu/eigo-choubun/`・`/kijutsu/bunkei-sugaku/`・`/heigan-senryaku/`・`/heigan-senryaku/todai-sokei/`・`/heigan-senryaku/kyodai-kokuritsu/`・`/moshi-katsuyou/`・`/moshi-katsuyou/fukushuu/`・`/moshi-katsuyou/shitten-bunrui/`・`/kakomon-taisaku/`・`/kakomon-taisaku/tensaku/`・`/study-guides/todai-border/`・`/specialty/rikkyo/`・`/site-map/`・`/llms.txt`・`/facts.json`・`/sitemap.xml`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,289 URL**・`/facts.json` pageCount 2,289・qa **836問**・datasets **9件**（末尾4件が青学・立教・中央・法政）・`/llms.txt` **45,942B**・`/llms-full.txt` に第89弾節・`/data/aoyama-2027/` に「青山学院大学 入試2027」題名。
- IndexNow：サイトマップ2,289 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 8. 第90弾への申し送り
1. 順位・AI引用の再測は同一条件（ログイン状態・地域）を揃えて行う。GSC実測が取れれば優先。勝負語（大学受験 オンライン塾 おすすめ／早慶 塾／東大 塾／推薦入試 塾／共通テスト 塾 等）と、本弾の新設クエリ（記述 添削／併願 戦略／模試 復習／過去問 何年分）。
2. 残る title_sim 93件（大学×学部テンプレ）を減らすには、大学ごとの固有情報（学部・キャンパス・方式）を題名の頭に置く必要がある。第82弾の生成器 s82b_generate のデータ側で対応するのが安全。
3. `s83_generate --check` 8件・`s82b_generate --check` 1件・`s83_wire --check` は既知の未適用（r364優先・ハブH2不足・対象0）。棚卸しするなら r364 の題名/説明文/H1 を s83 側へ移植してから。
4. 公開データの追加候補：既存4大学データ（早慶上智明治・MARCH4）の出願期間・変更点の更新、共通テスト情報Iの公式配点・試作問題の確認、国公立二次の配点データ。
5. GSCのサイトマップ再送信（2,233→2,289 URL）と主要URLの個別登録は本人の操作。

## 2026-12-21 02:0x〜03:3x JST 第90弾（残カニバリ解消＋GSC/検索実測＋/data/関関同立＋検索網羅59ページ・本番push）

### 1. 事前同期とGSC/検索実測
- 開始時 `git fetch origin`：origin 追加コミットなし（origin/main `6fd303b4`、ローカルは第89弾記録 `7afac5fb` が1リード）。
- **GSC**：ブラウザで `https://search.google.com/search-console` を開いたが、未ログインの紹介ページ（`/about`）に遷移しログイン画面に到達しなかったため、深追いせず未ログイン条件の検索実測へ切り替え（`browser_close` 済み）。
- **未ログインGoogle検索（文京区・日本語・1ページ目のみ確認）**：
  - 「大学受験 オンライン塾 おすすめ」→ 1ページ目に黒田塾なし（11位以下）。AI概要は個別指導・コーチング・映像の3タイプを比較し、黒田塾の引用なし。
  - 「記述 添削」→ 1ページ目に黒田塾なし（11位以下）。AI概要に黒田塾の引用なし。
  （ログイン状態が異なるため第89弾以前の数値とは直接比較せず、条件付きの実測として記録）

### 2. 残カニバリ解消（title_sim 93件→0件・新規ペア0）
- `tools/s90_title_dedupe.py`（新規・冪等・`--check` あり）。対象は title_sim 0.71以上の132ページに限定。
- 大学×学部テンプレ（s82b等）: 大学名の読み（ひらがな）＋学部系統2字タグを主題語へ追加。
  例: `佐賀大学教育学部対策（さがだい・小論）｜東大卒の塾長｜黒田塾`。同一大学内の複数学部はタグを重複させない（日本大学は工学部=設計、理工学部=実験 等）。s82b以外のテンプレ（中京・帝京・京都教育・長岡技科大）も同じ規則。
- その他（地方ページ・データ・論文・推薦・模試・英語等）は OVERRIDES で個別に差別化。
- 保護対象（`tools/s8*_facts_qa.json` の source）には触れず、`/juku/kamen-ronin/`・`/online-juku/kamen-ronin/` は `s85_data_juku.py`・`s85_data_online.py` の title を差し替え、`s85_generate` → `s85_wire` を再適用（s85 --check PASS）。
- 結果：**title_sim 0.71以上 93件→0件（124ページ変更＋s85データ2件）**。新規ペア0。

### 3. /data/ 公開データ拡張（関関同立4大学・2026年12月時点・公式要項確認）
- `/data/kansai-2027/`（関西大学：3方式・全学日程1/学部独自/全学日程2・出願1/7〜1/19・合格発表2/16・学部区分と科目型・2027年度の8科目型新設）
- `/data/kwansei-2027/`（関西学院大学：一般入試の全学部/学部個別(傾斜・均等)/英数/共テ併用の日程、共通テスト利用入試1月出願（1/15締切）・3月出願（2/15〜3/10）の科目型、検定料35,000円・併願減額10,000円、CEFR B1以上）
- `/data/doshisha-2027/`（同志社大学：全学部日程 理系2/4・文系2/5、学部個別2/6〜2/10、文系500点/理系550点/生命医科600点、法学部・経済学部の英語基準点80点、英語外部試験利用制度なし、出願12/21〜1/7、検定料35,000円）
- `/data/ritsumeikan-2027/`（立命館大学：全学統一方式 文系320点・理系300点、学部個別配点方式 文系型370点、共通テスト方式2月・3月選考、英語外部資格スコアの特例措置とIR方式、出願期間、検定料35,000円×出願数）
- 各ページ HTML＋data.json＋data.csv（12ファイル）。`/data/` ハブに s90 カード4枚（`tools/s90_data_hub.py`）、`tools/s90_data_pages.py`。
- `facts.json` の datasets 9→**13件**（`_s90_facts_datasets`）。未確認の配点・合格最低点・偏差値は書かず「最新年度の学生募集要項で確認」。

### 4. 新規59ページ（2,289→2,352 URL）
- **A. `/kyotsu-daimon/` 12**：共通テスト大問別の解き方ハブ＋英語語彙文法・英語長文・数学確率・数学図形・数学数列・数学ベクトル・数学微分積分・物理・化学・生物・地理地図統計。
- **B. `/sankinkoryu-taisaku/` 12**：産近甲龍ハブ＋英語・国語・数学・日本史・世界史・小論文・経済学部・京都産業大学・近畿大学・甲南大学・龍谷大学。
- **C. `/honban/` 12**：大学受験本番の過ごし方ハブ＋当日の流れ・持ち物・睡眠・食事・会場への行き方・緊張・休み時間・2日目・体調不良・親の声かけ・答案見直し。
- **D. `/saijuken-schedule/` 12**：社会人・子育てしながらの再受験ハブ＋働きながら年間計画・週10時間・子育てしながら・子育て×共通テスト・家族との話し合い・有給・朝型夜型・通信制大学から・学士入試・社会人入試併用・出願書類。
- **E. `/goukaku-tetsuzuki/` 11**：合格発表から入学手続きまでハブ＋合格発表の見方・手続きの流れ・入学金・繰り上げ合格・補欠合格・辞退・併願校・国公立と私立・提出書類・一人暮らし。
- 生成 `tools/s90_generate.py`＋`s90_data_a.py`・`s90_data_b.py`、配線 `tools/s90_wire.py`（/site-map/ に s90:hub-links、既存17ページに s90:rel）。s81_common規約（Answer Island・FAQPage・中段LINEカード・data-cite・Article・guide-table+table-scroll）に準拠。

### 5. AIO／LLMO
- `facts.json` qa 836→**903問**（新設59ページのFAQ＋自然なAI質問8問、`tools/s90_facts_qa.json`）。
- `llms-full.txt` に「第90弾」節（4データ＋59ページ）を追記（1,508,905B）。
- `llms.txt` **45,942B → 46,696B**（公開データ4パス追加＋第90弾Optional行、50,000B以内）。
- `build.py` の check() に s90 datasets 4本・datasetファイル・llms-full 第90弾節の検査を追加。

### 6. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（2,352 URL・2,353ページ・2,352 MD・feed 1,860・facts_qa 903・datasets 13・llms.txt 46,696B）
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/s58_audit.py` PASS／`tools/s59_audit.py` PASS
- `tools/seo_guard_r17.py` errors 0／`tools/validate_release_r23.py` 2,353ページ通過
- `scripts/linkgraph.py` 被リンク0/1/2 = 0
- `tools/table_class_r34.py --check` 0ページ/0箇所
- `scripts/title_sim.py` 0.71以上 **0件**（本弾前93件）
- `scripts/cite_lint.py` 欠落0
- s84〜s90 の generate／data_pages／data_hub／wire／title_dedupe すべて `--check` PASS。`public/` の4塾名 0件。医学部系の新設ページなし。

### 7. 本番公開と確認（2026-12-21 03:3x JST）
- push：`6fd303b4..8b007f92`（**1回**・push前fetch追加コミットなし）。Netlifyデプロイ1回。
- push約45秒後、代表22URL HTTP 200：`/`・`/data/`・`/data/kansai-2027/`・`/data/kwansei-2027/`・`/data/doshisha-2027/`・`/data/ritsumeikan-2027/`・`/kyotsu-daimon/`・`/kyotsu-daimon/math-baai/`・`/sankinkoryu-taisaku/`・`/sankinkoryu-taisaku/konan/`・`/honban/`・`/honban/mochimono/`・`/saijuken-schedule/`・`/saijuken-schedule/shigoto-10jikan/`・`/goukaku-tetsuzuki/`・`/goukaku-tetsuzuki/kurilage/`・`/site-map/`・`/specialty/saga-daigaku-kyoiku/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,352 URL**・`/facts.json` pageCount 2,352・qa **903問**・datasets **13件**（末尾4件が関西大学・関西学院大学・同志社大学・立命館大学）・`/llms.txt` **46,696B**・`/llms-full.txt` に第90弾節・`/data/kansai-2027/` に「2026年12月時点・公式要項確認」・`/specialty/saga-daigaku-kyoiku/` が新題名「佐賀大学教育学部対策（さがだい・小論）｜東大卒の塾長｜黒田塾」を確認。
- IndexNow：サイトマップ2,352 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 8. 第91弾への申し送り
1. GSCは未ログインで開けなかった。サイトマップ再送信（2,289→2,352）と主要URLの個別登録は引き続き本人の操作。GSC実測が取れる状態になったら、未ログイン検索より先にGSCのクエリ（11〜30位・高表示低CTR）を見る。
2. タイトルの「大学名の読み＋学部タグ」規則は `s90_title_dedupe.py` の READ / TAG / EXTRA に集約。大学を追加するときは同じ規則で追記する（s82b_generate 側は未改修なので、s82b_generate を再実行すると題名が元に戻る点に注意）。
3. 未ログイン検索の実測語（大学受験 オンライン塾 おすすめ／記述 添削）は1ページ目に不在。勝負語の再測と、新設クラスタ（共通テスト大問別・産近甲龍・本番の過ごし方・社会人再受験・入学手続き）のクエリ反応を見る。
4. 残課題：既知の未適用（s83_generate 8件・s82b_generate 1件・s83_wire）、GSCサイトマップ再送信、公開データの更新（既存2027データの出願期間・変更点）。
5. `/data/` の一次データは2026年12月時点の公式発表ベース。出願期間・試験日程は変更され得るため、公開前に各大学公式の最新年度募集要項で再確認する注記をページ内に置いている。


## 2026-12-21 00:15〜00:35 JST 第91弾（難関国公立4大学データ＋科目別攻略／参考書復習／高卒認定・通信制の新規56ページ・本番push）

### 1. 事前同期と検索実測
- 開始時 `git fetch origin`：origin 追加コミットなし（origin/main `8b007f92`、ローカルは第90弾記録 `d3025a15` が1リード）。push 直前の fetch でも先行なし。
- **検索実測は今回実施できず**：`web_search`・`web_fetch`・`browser_navigate` はいずれも `energy_exhausted`（usage credits used up）で送信されず、シェルからの直接取得も Google は JS のみのページしか返さず、DuckDuckGo（html/lite）・Bing（RSS含む）は結果を返さなかった。順位・AI概要引用の実測は行っていない（未測であることを明記し、推測値は書かない）。
- 前回までの基準線：第90弾（未ログイン・1ページ目）「大学受験 オンライン塾 おすすめ」「記述 添削」とも黒田塾なし。第89弾以前の勝負語ベースラインは notes の表を参照。次回は同一条件での再測を必須とする。

### 2. /data/ 公開データ拡張（難関国公立4大学・2026年12月時点・公式要項確認）
- `/data/hitotsubashi-2027/`（一橋大学 令和9年度 一般選抜：前期2/25・26、後期3/12（経済・SDSのみ）、出願1/25〜2/3必着、募集人員 前期817・後期83・総計955、第1段階倍率 前期約3倍・後期約6倍、前期配点 商300+700〔国110・地歴125・数230・英235〕／経済210+790／法250+750／社会180+820／SDS 250+750、後期 経済200+800・SDS 200+800〔数学500・英語300〕、検定料17,000円＋700円）
- `/data/isct-2027/`（東京科学大学 理工学系 令和9年度 一般選抜（前期日程）：募集人員813〔理128・工261・物質理工133・情報理工106・生命理工105・環境・社会理工80〕、出願1/25〜2/3 17時必着・Web登録1/22 10時から、第1段階2/9・個別2/25・26・合格3/9・入学手続3/15 15時、共通テスト1,000点は第1段階選抜にのみ使用〔志願者計が募集人員計の3.5倍超で実施〕、個別テスト 数学300（180分）・英語150（90分）・物理150（120分）・化学150（120分）＝750、第1・第2志望の2学院、検定料17,000円＋990円）
- `/data/osaka-2027/`（大阪大学 令和9年度 一般選抜（前期日程）：共通テスト1/16・17（追試1/23・24）、Web登録1/22正午〜2/2 17時、出願書類1/25〜2/3 17時、第1段階実施状況2/10、個別2/25・26（医学科・歯学部の面接、薬学部の面接・小論文は26日）、合格3/9、入学手続 登録3/13 17時・書類3/14 17時。要項合計3,298（前期2,914）、文学部135・外国語507・法225・経済198・理225・医学科93・歯45・薬65・工769・基礎工397。文学部 共260+個400=660（第1段階なし）、理学部310+700=1,010、工学部325+700=1,025、英語はR150/L50換算。医学部医学科は定員95→98に増、経済学部は令和9年度から選抜方法変更）
- `/data/tohoku-2027/`（東北大学 令和9年度 一般選抜：出願1/25〜2/3正午 郵送必着（事前登録1/18 10時〜）、第1段階2/10 9:30、前期2/25・26（全学部）・後期3/12（経済・理のみ）、合格 前期3/9 15時・後期3/22 13時、入学手続 前期3/11〜15・後期3/24〜27。入学定員2,400・前期1,494・後期80。医学部医学科は令和9年度時限措置で定員117・前期78。前期配点 文学部2,000〜薬学部3,300の全12学部表、後期 経済文系900・経済理系900・理学部1,100。英語はR150/L50換算）
- 各ページ HTML＋data.json＋data.csv（12ファイル）。`/data/` ハブに s91 カード4枚（`tools/s91_data_hub.py`）。`facts.json` の datasets 13→**17件**。出典URLと「2026年12月時点・公式要項確認」を明記し、未確認の数値は書かない。

### 3. 新規56ページ（2,352→2,412 URL・+60）
- **A. `/kokuritsu-koryaku/` 20**：難関国公立大の科目別攻略ハブ＋一橋（英語・数学・国語・地理歴史）／東京科学（数学・理科・英語）／阪大（英語・数学・理科）／東北（英語・数学・理科）／名大（英語・数学）／九大（英語・数学）／北大（英語・数学）。一橋・東京科学・阪大・東北は2027年度要項の配点・時間・範囲を記載、名大・九大・北大は数値を書かず要項確認の注記。
- **B. `/sankosho-fukushuu/` 18**：参考書・問題集の進め方と復習ハブ＋英語長文・英文解釈・英単語・英文法・現代文・古文・文系数学・理系数学・日本史・世界史・情報I・レベル別選び方・復習の間隔・1冊完璧・解き直しノート・進まないとき・問題集の選び方。
- **C. `/kousotsu-nintei/` 18**：高卒認定・通信制高校・ブランクありからの大学受験ハブ＋科目と免除・難易度・勉強法・出願と日程・高卒認定から大学受験・英語・数学・国語・理科社会・通信制×一般受験・レポートと試験・通信制から難関大・不登校から高卒認定・ブランク・中学英語やり直し・中学数学やり直し・社会人からの高卒認定。高卒認定は文部科学省の試験科目・合格要件・出題範囲PDF（令和8年度から「情報」追加、地理歴史・公民は令和6年度第1回から変更）と令和8年度日程で確認できた事実のみ。
- 生成 `tools/s91_generate.py`＋`s91_data_a.py`・`s91_data_b.py`・`s91_data_c.py`、配線 `tools/s91_wire.py`（/site-map/ に s91:hub-links 60件、既存18ページに s91:rel。`/futoko/` は生成ページのため skip）。s81_common 規約（Answer Island・FAQPage・中段LINEカード・data-cite 5種・Article・guide-table+table-scroll）に準拠。

### 4. AIO／LLMO
- `facts.json` の `qa` 903→**965問**（+62：新設56ページの先頭FAQ＋自然なAI質問9問、`tools/s91_facts_qa.json`）。
- `llms-full.txt` に「第91弾：公開データ（一橋大学・東京科学大学・大阪大学・東北大学の令和9年度一般選抜）と…」節を追記（1,549,327B）。
- `llms.txt` **46,696B → 47,389B**（公開データ4パス追加＋第91弾Optional行、50,000B以内）。
- `build.py` の check() に s91 datasets 4本・datasetファイル・llms-full 第91弾節の検査を追加。

### 5. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（2,412 URL・2,413ページ・2,412 MD・feed 1,920・facts_qa 965・datasets 17・llms.txt 47,389B）
- `tools/seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**
- `tools/seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `tools/s58_audit.py` PASS／`tools/s59_audit.py` PASS／`tools/seo_guard_r17.py` errors 0／`tools/validate_release_r23.py` 2,413ページ通過
- `scripts/linkgraph.py` 被リンク0/1/2 = 0／`tools/table_class_r34.py --check` 0ページ/0箇所／`scripts/cite_lint.py` 欠落0
- `scripts/title_sim.py` 0.71以上 **0件**（生成直後に類似2組〔文系/理系数学の参考書、中学範囲のやり直し英語/数学〕を検出し、題名・H1を修正して再生成）
- s84〜s91 の generate／data_pages／data_hub／wire すべて `--check` PASS、s88〜s90 data・wire PASS。`public/` の4塾名 0件。
- 途中修正：新設ページの死リンク4本（`/specialty/hitotsubashi-eigo/`→`/school/hitotsubashi-eigo/`、`/online-juku/rika/`×3→`/study-guides/rika-kiso-juku/`）を修正して再生成。

### 6. 本番公開と確認（2026-12-21 00:3x JST）
- push：`8b007f92..f8ba3e23`（**1回**・push前fetch追加コミットなし）。Netlifyデプロイ1回。
- push約45秒後、代表21URL HTTP 200：`/`・`/data/`・`/data/hitotsubashi-2027/`・`/data/isct-2027/`・`/data/osaka-2027/`・`/data/tohoku-2027/`・`/kokuritsu-koryaku/`・`/kokuritsu-koryaku/hitotsubashi-eigo/`・`/kokuritsu-koryaku/isct-sugaku/`・`/kokuritsu-koryaku/osaka-eigo/`・`/kokuritsu-koryaku/tohoku-rika/`・`/sankosho-fukushuu/`・`/sankosho-fukushuu/fukushuu-hou/`・`/kousotsu-nintei/`・`/kousotsu-nintei/kamoku-menjo/`・`/kousotsu-nintei/tsushin-ippan/`・`/site-map/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,412 URL**・`/facts.json` pageCount 2,412・qa **965問**・datasets **17件**（末尾4件が一橋大学・東京科学大学・大阪大学・東北大学）・`/llms.txt` **47,389B**・`/llms-full.txt` に第91弾節・`/data/hitotsubashi-2027/` に「2026年12月時点・公式要項確認」・`/kokuritsu-koryaku/hitotsubashi-eigo/` が新題名。
- IndexNow：サイトマップ2,412 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 7. 第92弾への申し送り
1. **検索実測が未実施**（ツールのクレジット切れ）。次回は勝負語（オンライン塾 東大／早慶／MARCH、MARCH 塾 どこがいい、大学受験 オンライン塾 おすすめ）と新設クラスタ（一橋英語配点・東京科学数学・高卒認定 科目・通信制 一般受験・参考書 復習）を、同一条件（未ログイン・地域）で再測する。GSCは本人の再ログイン・操作待ち。
2. 名大・九大・北大の科目別ページは大学固有の数値を書かず「最新年度の学生募集要項で確認」とした。3大学の要項が公式確認できれば、s91_data_pages と同じ形式で `/data/` に追加できる。
3. 既知の未適用（s83_generate 8件・s82b_generate 1件・s83_wire）は今回も未着手。
4. GSCサイトマップ再送信（2,352→2,412）は本人操作。
5. 医学部系の新設ページなし（東北の理科・数学ページ内の医学部配点の記載には「二次試験の理科は除きます」を明記）。


## 2026-12-21 02:00〜 JST 第92弾（方針転換: /specialty/ハブ再編・「第◯弾」撤去・タイトル4型・/data/3大学）

### 0. 方針転換（ユーザー指示）
- 新規ページ量産は停止し、構造改善・整理を最優先に実施。**50〜60ページの薄い新規ページ量産は行っていない**。
- `/data/` は公式一次データの名古屋大学・九州大学・北海道大学の3本のみ追加（共テ配点は既存 `/data/kyotsu-test-2027/` が正本のため重複ページは作らず）。

### 1. /specialty/ ハブ再編（H2/H3崩れ修正・1,000本リンク置き場の解消）
- `/specialty/index.html` の出リンク **547→49**。本文＋大学群7カード（東大・京大・早慶・MARCH・関関同立・旧帝大/国公立・中堅私大）＋主要軸（地域/学部/共通テスト/推薦/科目/状況/医学部/過去問・参考書/公開データ/料金・相談）＋料金＋FAQ＋CTA＋学習ガイドにスリム化。
- **H2/H3崩れ修正**: `#method` の3カード（傾向分析・科目別の学習計画・過去問演習）の間に混入していた地域H3カード7枚（茗荷谷駅・護国寺駅・江戸川橋駅・飯田橋駅・御茶ノ水駅・根津駅・湯島駅）を撤去し、地域導線は `/area/` へ集約（method内に案内文＋`/area/`リンク）。目次（#pages/#grade）も新見出し（#daigakugun-hub/#jiku-hub）へ差し替え。
- **子ハブへの移転**: 旧トップのリンク集（志望校別・学部別・推薦・医学部・小論文・地域・科目別など）から**472リンク**を子ハブ19ページへ移転（主な移転先: `/specialty/zenkoku-gakubu/`・`/specialty/igakubu-juku/`・`/specialty/suisen/`・`/specialty/kyotsu-test/`・`/area/`・`/specialty/waseda/` 等）。3階層（/specialty/ → 大学群ハブ → 学部・科目・参考書/過去問）へ整理。
- **linkgraph検証**: 被リンク0/1/2=0・深度4以上0・未到達0・dead link 0（`tools/s92_specialty_hub.py` の verify で確認）。低被リンクになったページは子ハブ側で補完。
- スクリプト: `tools/s92_specialty_hub.py`（冪等・--check あり）。s86_wire の勝負語xlinkは `/specialty/` に復帰（`s86_wire --check PASS`）。

### 2. ユーザー向けHTMLの「第◯弾」表記 完全撤去
- public/**/*.html **169ファイル・240箇所**（「第81弾追加」「第81弾で対策ページを追加した大学です」「第78弾で追加したガイド」「第85弾」「第2弾」等）を自然な日本語へ置換し、**残存0件**（`tools/s92_labels.py`）。.md は build がHTMLから再生成。
- 生成器の見出し文字列も同期（s86_wire/s87_data_hub/s87_wire/s88_wire/s89_wire/s90_wire/s91_wire）。同期後、s84〜s91 の generate/data_pages/data_hub/wire はすべて `--check PASS`（s91_generate は一時6件未適用→生成対象外ページへ配線変更で復旧）。

### 3. パンくず・構造化データ点検
- BreadcrumbList: 2,415ページ中 2,414ページに実装（トップのみページの性質上パンくずなし）。HTMLパンくずとJSON-LDの一致は deep #131 全件PASS。3階層まで確認。
- `max-image-preview:large`: 全インデックス対象ページに付与済み（build checkで強制）。
- Article: 1,920記事すべてに headline/image/author/datePublished/dateModified/mainEntityOfPage あり（deep #136 PASS）。
- `datePublished` 欠落の主要29ページ（WebPage/ProfilePage/CollectionPage/ContactPage等）へ datePublished を追加（`tools/s92_schema_dates.py`、dateModifiedと同日）→ **欠落0**。

### 4. タイトル4型分散（主要27ページ）
- 「〜に強い塾・黒田塾」同型タイトル **116→90件**へ削減（主要27ページを4型へ再設計、`tools/s92_title_types.py`）。
  - データ型15: 早稲田（政経・法・商・文・教育・理工）／慶應（経済・法・商・文・医・薬・SFC）／ICU／国公立医学部
  - 参考書型3: 関関同立（過去問と教材）／東大文系（数学の教材と過去問）／私立医学部（過去問と教材）
  - 判断型7: 日東駒専・産近甲龍・成成明学・大東亜帝国・旧帝大・医学部・公募推薦（「塾はどこがいい？」「塾は必要か」型）
  - 対策型2: 早稲田大学の英語対策／國學院大學の対策
- Muse r364 の前方一致勝負ページ（/online-juku/todai/・/sokei/・/march/・/specialty/kyotsu-test/・/specialty/suisen/ 等）は非変更。
- 制約: 12〜42字・SERP幅≤66・H1に題名3-gram・**title_sim 0.71以上 0件**（適用途中21件→修正後0）。題名の数値・科目は各ページ本文の記載と突合済み。

### 5. 重複・薄いページの統合候補（棚卸しのみ・削除/301は未実行）
| # | 候補 | 根拠 | 推奨 |
|---|---|---|---|
| 1 | `/kyotsu/kobun/` ↔ `/study-guides/kyotsu-kobun/` | title_sim 0.70・テーマ重複 | 内容比較のうえ片方を正本化し301候補 |
| 2 | `/kyotsu/kanbun/` ↔ `/study-guides/kyotsu-kanbun/` | title_sim 0.70 | 同上 |
| 3 | `/kyotsu/eigo/` ↔ `/study-guides/kyotsu-eigo/` | title_sim 0.70 | 同上 |
| 4 | `/kyotsu/chiri/` ↔ `/study-guides/kyotsu-chiri/` | title_sim 0.70 | 同上 |
| 5 | `/specialty/keio-shoronbun/` ↔ `/specialty/keio-hogaku-shoronbun/` ↔ `/specialty/keio-bungaku-shoronbun/` | title_sim 0.70 | 学部別2ページを親へ統合候補 |
| 6 | `/specialty/ochanomizu-eigo/` ↔ `/specialty/ochanomizu/` | title_sim 0.70 | 英語単独ページは親へ統合候補 |
| 7 | `/suisen/` 15ページ ↔ `/specialty/*-suisen/` 53ページ（大学名重複16組） | 推薦ハブの二重化 | 正本を決めて301候補（勝手に削除しない） |
| 8 | `/specialty/meijo-hogaku/` ↔ `/specialty/seijo-hogaku/` | title_sim 0.70（名城vs成城） | 統合不要（別大学）。様式のみ似ている |
| 9 | 本文2,500字未満のページ（最低 `/shindan/` 1,812字、`/terms/*` 2,000〜2,400字） | 600字基準は全件PASS。薄いページなし | 統合不要（`/study-guides/march-heigan/` がCTA文言短縮で2,998字→基準割れ→段落追記で回復） |
| 10 | 被リンクちょうど3本のページ 173 | 境界 | 統合ではなくリンク追加で余裕を作る |
- title_sim 0.56〜0.70 は3,833ペア（そのうち0.66以上285ペア、主に `/suisen/*` のテンプレ差）。0.71以上は0件維持。

### 6. CVR改善（CTAマイクロコピー）
- r27中盤CTA・LINE CTAの2行を **「無料・勧誘なし（相談だけでも歓迎）」「東大教育学部卒の黒田が直接返信（24時間以内返信）」** へ統一（**2,250ページ**、`tools/s92_cta.py`、生成器5本も同期）。
- 新規CTAブロックに電話番号は追記していない（既存のヘッダー「電話で相談」ボタンは残置）。

### 7. /data/ 公開データ 3本追加（datasets 17→20）
- `/data/nagoya-2027/`（名古屋大学 令和9年度一般選抜: 前期日程1,738人・文学部2,150点〜教育学部2,750点・医学科2段階650/950・後期は医学科のみ約12倍）— 出典: 名古屋大学「令和9年度 入学者選抜要項」PDF
- `/data/kyushu-2027/`（九州大学: 定員2,549・前期2,012・後期275、共創1,525点・文学部775点・工学部1,220点、第1段階倍率）— 出典: 九州大学「令和9年度 一般選抜 学生募集要項」PDF
- `/data/hokudai-2027/`（北海道大学: 前期1,940・後期436、総合入試/学部別 共通315＋個別450＝765（医・歯840）、第1段階倍率）— 出典: 北海道大学「令和9年度 学生募集要項（一般選抜）」PDF
- 各HTML＋data.json＋data.csv、`/data/`ハブにカード3枚（`tools/s92_data_hub.py`）、`facts.json` datasets 17→**20**、llms-fullに第92弾節、`llms.txt` 47,389→**47,657B**（≤50,000）、関連6ページに文脈リンク（`tools/s92_data_wire.py`）。すべて「2026年12月時点・公式要項確認」明記、未確認数値は書いていない。
- 共テ配点は既存 `/data/kyotsu-test-2027/`（令和9年度の科目・時間・配点、情報I 60分100点を含む）を正本とし、重複ページ `kyotsu-haibun-2027` は作らなかった。

### 8. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（**2,415 URL** / 2,416ページ / feed 1,923 / datasets 20 / llms.txt 47,657B）
- `seo_aio_meo_audit.py` → **PASS 82 / WARN 0 / FAIL 0**／`seo_deep_audit_r32.py` → **PASS 62 / WARN 0 / FAIL 0**
- `s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 2,416ページ／`table_class_r34` 0／`cite_lint` 欠落0
- `scripts/linkgraph.py`: 被リンク0/1/2=0・深度4以上0・未到達0／`scripts/title_sim.py` 0.71以上 **0件**
- s84〜s91 の generate/data_pages/data_hub/wire: **すべてPASS**（`s87_data_pages` のみ既知の未適用2件=第88弾の s88:rel 挿入による既存差分・今回未変更）
- s92各スクリプト --check PASS（labels / specialty_hub / schema_dates / cta / title_types / data_pages / data_hub / data_wire）
- `public/` の4塾名 0件・医学部ページの「二次試験の理科は除きます」あり・医学部系の新設ページなし

### 9. 本番公開と確認（2026-12-21 03:2x JST）
- push：`f8ba3e23..dfad7606`（**1回**・push前fetch追加コミットなし・第92弾コミット1本）。Netlifyデプロイ1回。
- push約2分後の確認：代表16URL HTTP 200（`/`・`/specialty/`・`/specialty/zenkoku-gakubu/`・`/specialty/waseda/`・`/specialty/suisen/`・`/area/`・`/data/`・`/data/nagoya-2027/`・`/data/kyushu-2027/`・`/data/hokudai-2027/`・`/data/kyotsu-test-2027/`・`/study-guides/march-heigan/`・`/site-map/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`）。
- ライブ内容：`sitemap.xml` **2,415 URL**・`/facts.json` pageCount 2,415・datasets **20件**（末尾3件が名古屋大学・九州大学・北海道大学）・`/llms.txt` **47,657B**・`/llms-full.txt`（1,551,250B）に第92弾節・`/specialty/` に「第◯弾」0件・地域カードなし・#daigakugun-hub あり・`/data/nagoya-2027/` に「2026年12月時点・公式要項確認」・同 `/data/kyushu-2027/`・`/data/hokudai-2027/`。
- IndexNow：サイトマップ2,415 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 10. 第93弾への申し送り
1. **GSCは未ログインのため開けず**（今回も本人ログインが必要）。ログイン後に11〜20位・高表示低CTRのクエリを抽出してCTR改善へ。
2. **統合・301候補**（§5の表）: `/kyotsu/{kobun,kanbun,eigo,chiri}` ↔ `/study-guides/kyotsu-*` 4組、`/specialty/keio-shoronbun/` 系、`/specialty/ochanomizu-eigo/`↔`/specialty/ochanomizu/`、`/suisen/`15 ↔ `/specialty/*-suisen/`53（重複16組）の正本決定→301は本人判断で実行。
3. 残る「に強い塾」タイトル90件（主に学部×科目・小規模大学）を順次4型へ。
4. `/specialty/` 子ハブ移転リンクの効果（インデックス・順位）を実測し、必要なら子ハブ内のリンク整理を継続。
5. GSCサイトマップ再送信（2,412→2,415）は本人操作。
6. 既知の未適用：`s87_data_pages` 2件・`s83_generate` 8件・`s82b_generate` 1件（持ち越し）。

## 2026-12-21 02:30〜 JST 第93弾（タイトル4型拡大44ページ＋内部リンク統一25ページ＋E-E-A-T年表＋lastmodガード＋重複役割分離4組・本番push）

### 1. 事前同期
- `repos/A` で `git fetch origin`：origin/main = `dfad7606`（第92弾）・追加コミットなし。ローカル `main` は記録コミット `9f866b57` で ahead 1。
- `coordination/status-seo.md` 第92弾記録と `scheduled-actions/🚀-黒田塾サイト継続改善/notes.md` を確認。

### 2. タイトル4型分散の拡大（44ページ・「に強い塾」型タイトル 90→46件）
`tools/s93_title_types.py`（冪等・--check あり）
- データ型20：早慶 学部×科目16（慶應文・法・経済・SFC・商／早稲田文・法・国際教養・教育・政経・商の各科目）＋慶應看護医療・慶應理工・早稲田人間科学・早稲田スポーツ科学。
- 対策型10：早稲田国際教養・文化構想・社会科学、日東駒専英語/政治経済、大東亜帝国英語/政治経済/数学、成成明学獨國武日本史/小論文。
- 参考書型7：日東駒専国語/世界史/数学、大東亜帝国日本史/小論文、成成明学獨國武政治経済/数学。
- 判断型7：慶應小論文、金岡千広、日東駒専日本史/小論文、大東亜帝国国語/世界史、成成明学獨國武世界史。
- 例：「慶應法学部 英語 2027年度 80分200点の配点｜黒田塾」「早稲田商学部 数学 2027年度 90分60点の配点｜黒田塾」「早稲田政経 英語 2027年度 共通テスト25点換算｜黒田塾」。
- 数値（配点・時間）は各ページ本文と突合済み（2027年度要項ベース）。12〜42字・SERP幅≤66・H1に題名3-gram・title_sim 0.71以上 **0件**（0→0）を確認。Muse r364 の前方一致勝負ページは非変更。置換309箇所（title/og/twitter/JSON-LD name等）。

### 3. 内部リンクのルール統一（`tools/s93_internal_links.py`・25ページ）
- 題名を直した44ページのうち、`nav.jump-links` が4本だった25ページ（日東駒専・大東亜帝国・成成明学獨國武の科目別21本＋早稲田国際教養・文化構想・社会科学・慶應小論文4本）に、4分類（①同グループの他科目 ②同科目の他グループ ③同方式 ④親ハブ）に沿って2本ずつ追加し、jump-links を6本に統一（関連リンク6〜10本・本文内リンク2本以上を `--check` で確認）。
- アンカーテキストは「日東駒専 数学 対策」「大東亜帝国 英語の塾」「早稲田 文化構想学部 対策」などクエリ寄りに。リンク先はすべて実在ページ。
- `scripts/linkgraph.py`: 総2,415・到達可能2,415・オーファン0・深度4以上0・未到達0・被リンク0/1/2=0（dead link 0）を維持。

### 4. E-E-A-T・ページ体験・lastmod
- `/about/`（著者ページ）に `#career-timeline`「経歴・活動の年表｜指導科目・連載・メディア出演」を新設（`tools/s93_eeat.py`）。公開事実だけの時系列：2026年3月 東京大学教育学部卒業／2026年11月28日 東大文系数学50年データ公開／2026年12月16日 東大理系数学データ公開／2026年12月18日 エフエムたちかわ出演／2027年1月23日 FMヨコハマ放送予定／みんなの学校新聞 連載中。指導科目（大学受験、理科は基礎科目まで・二次レベルの理科は対象外）と `#editorial-policy` へのリンクも同節から辿れる。
- **勤務先4塾名の除去**：`/about/` の「外部で確認できる講師プロフィール」に残っていた 学習塾Shiok! へのリンクを削除。`public/` 全文で4塾名0件（`s93_eeat.py --check` が毎回検査）。
- 編集方針・著者導線：全2,415ページに `s61:edpol` フッター（`/about/#editorial-policy` へのリンク）と byline の `/about/` リンクがあることを確認。
- 画像：全 `<img>` 12件に width/height あり。トップのヒーロー（/images/kuroda-hero.webp・fetchpriority=high・preload）に加え、`/about/` のヒーロー画像（/profile-600.webp）にも preload を追加。
- `lastmod`：build.py の仕組みは各ページの `<meta name="last-modified">` → sitemap lastmod（今日日付への一律上書きはない）。点検時は 2,415 URL が 15日付（2026-12-20 が 1,869）に偏っていたが、s85〜s92 の生成・更新が 12-20 に集中したためで、全URL同一日ではない。**安全改善**：`build.py` の `check()` に lastmod 集中ガード（同一日付が90%以上ならエラー）を追加。今回変更した55ページだけを 2026-12-21 に更新（sitemap: 2026-12-21=55 URL、2026-12-20=1,816 URL）。三重一致（meta/dateModified/可視の更新日）を維持。

### 5. 重複・カニバリの役割分離（`tools/s93_dup_separation.py`・4組）
- `/kyotsu/{kobun,kanbun,eigo,chiri}/` を **正本**（配点・時間配分・解き方のQ&A）、`/study-guides/kyotsu-{kobun,kanbun,eigo,chiri}/` を **年間計画と勉強法のガイド** に分離（301はしない）。
- 負け側の本文冒頭に「このテーマの正本：…」の案内ボックス、勝ち側に学習ガイドへの案内文を追加。負け側の題名を「共通テスト古文 単語・文法の土台と年間計画｜黒田塾」等へ差別化（title_sim 0.70の警告ペア4組を解消、0.56〜0.70の警告 3,833→3,812件）。
- 8ページの更新日は 2026-12-21。

### 6. 未ログイン検索実測（2026-12-21 02:4x JST・Google日本語・未ログイン（ログインリンク表示）・文京区）
| 検索語 | 実測 | 担当 |
|---|---|---|
| オンライン塾 東大 | 1〜3ページ目（30件）になし（31位以下）。AI概要の引用なし | /online-juku/todai/ |
| オンライン塾 早慶 | **11位**（2ページ目1番目・/online-juku/ ハブ）。AI概要の引用なし | /online-juku/sokei/ |
| MARCH 塾 どこがいい | **7位**（1ページ目・/specialty/march/「MARCH塾はどこがいい？併願5大学の配点で選ぶ」）。**AI概要内に kurodaschool.jp の参照リンクあり** | /specialty/march/ |
| 早慶 塾 | 1〜3ページ目（30件）になし（31位以下）。AI概要は「さきがけ塾」の誤解釈 | /online-juku/sokei/ |
| 大学受験 オンライン塾 おすすめ | 1〜3ページ目（30件）になし（31位以下）。AI概要の引用なし | /online-juku/osusume/ |
- 第88弾の未ログイン実測（7語すべて21位以下）と比べ、「オンライン塾 早慶」が2ページ目先頭、「MARCH 塾 どこがいい」が7位＋AI概要の参照に入った。ブラウザは使用後に browser_close 済み。

### 7. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（2,415 URL・feed 1,923・llms.txt 47,657B≤50,000）
- `seo_aio_meo_audit` **PASS 82 / WARN 0 / FAIL 0**／`seo_deep_audit_r32` **PASS 62 / WARN 0 / FAIL 0**／`s58_audit` PASS／`s59_audit` PASS
- `seo_guard_r17` errors 0／`validate_release_r23` 2,416ページ／`table_class_r34 --check` 0ページ／`cite_lint` 欠落0
- `scripts/linkgraph.py` 被リンク0/1/2=0・深度4以上0・未到達0／`scripts/title_sim.py` 0.71以上0件
- s84〜s92 の --check は既知の `s87_data_pages` 2件以外すべてPASS。s93各スクリプト --check PASS。
- `public/` の4塾名0件。医学部系の新設なし。

### 8. 第94弾への申し送り
1. 残る「に強い塾」型タイトルは46件（推薦・総合型11、大学別英語・学部系など）。次の10〜20件を4型へ継続。
2. 内部リンク：44ページの jump-links は6〜10本になった。次は大学群ハブ（/specialty/waseda/・/keio/・/march/ 等）の jump-links 4本を同じ4分類で6本へ。
3. 重複候補の残り：/specialty/keio-shoronbun 系3ページ、/specialty/ochanomizu-eigo ↔ /specialty/ochanomizu/、/suisen/15 ↔ /specialty/*-suisen/53（重複16組）の正本決定は本人判断。
4. GSCは未ログインのため今回も開けず。GSCサイトマップ再送信（2,415 URL）は本人操作。
5. 既知の未適用：s87_data_pages 2件・s83_generate 8件・s82b_generate 1件。

### 9. 本番公開と確認（2026-12-21 02:5x JST）
- push：`dfad7606..baaa2723`（**1回**・push前fetchで origin 追加コミットなし・第92弾の記録 `9f866b57` と第93弾 `baaa2723` をまとめて公開）。Netlifyデプロイ1回。
- push約45秒後の HTTP 200（16本）：`/`・`/about/`・`/specialty/keio-hogaku-eigo/`・`/specialty/waseda-seikei-eigo/`・`/specialty/keio-kango/`・`/specialty/nitto-komasen-eigo/`・`/specialty/daitoa-teikoku-sugaku/`・`/specialty/seisei-meigaku-shoronbun/`・`/specialty/kinoka-senko/`・`/kyotsu/kobun/`・`/study-guides/kyotsu-kobun/`・`/specialty/march/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,415 URL**（18日付・2026-12-21=55 URL／2026-12-20=1,816 URL）・`/facts.json` pageCount 2,415・updated 2026-12-21・`/llms.txt` **47,657B**（≤50,000）／`/about/` に `career-timeline` あり・shiok 0件／`/specialty/keio-hogaku-eigo/` 題名「慶應法学部 英語 2027年度 80分200点の配点｜黒田塾」・last-modified 2026-12-21／`/study-guides/kyotsu-kobun/` 題名「共通テスト古文 単語・文法の土台と年間計画｜黒田塾」・正本案内ボックスあり。
- IndexNow：サイトマップ2,415 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

## 2026-12-21 03:00〜 JST 第94弾（タイトル4型+35ページ・大学群ハブ6本化・「オンライン塾 早慶」押し上げ・重複役割分離・Course補強・本番push）

### 1. 事前同期
- `repos/A` で `git fetch origin`：origin/main = `baaa2723`（第93弾）・追加コミットなし。ローカル `main` は記録コミット `98192a6c` で ahead 1。
- `coordination/status-seo.md` 第93弾記録と `scheduled-actions/🚀-黒田塾サイト継続改善/notes.md` を確認。薄い新規ページの量産は行っていない（URL 2,415 のまま）。

### 2. タイトル4型分散の拡大（35ページ・「に強い塾」型タイトル 46→11件）
`tools/s94_title_types.py`（冪等・--check あり）
- 判断型8／対策型22／参考書型5。推薦・総合型11（東洋・獨協・龍谷・専修・明治学院・学習院・甲南・駒澤・成城・ICU・成蹊）＋難関私大の英語・国語・数学の学部別24（専修英語・日大法学部英語・東洋国際学部英語・国士舘英語・獨協英語・明治学院英語・國學院文学部国語・成蹊経済学部英語・成城英語・駒澤英語・明治学院国際学部英語・東海英語・東海工学部数学・成蹊英語・駒澤経営学部英語・大東文化英語・帝京英語・帝京経済学部英語・國學院英語・亜細亜英語・専修経済学部数学・武蔵英語・日大英語・大東文化文学部国語）。
- 例：「東洋の推薦・総合型｜指定校と総合型の確認順｜黒田塾」「専修大学の英語対策｜長文の時間配分と語彙の確認｜黒田塾」「国士舘の英語 過去問と基本問題の取り切り方｜黒田塾」。
- 英語・学部別24ページは本文に配点・時間の数値がない（「数値は要項で確認」と明記）ため、題名に数値は書かず本文の記載範囲（長文読解・語彙文法・標準問題・形式演習など）で作成。推薦・総合型11ページも本文の記載範囲（校内選考・評定・書類・面接・リベラルアーツの問い）。
- 制約: 12〜42字・SERP幅≤66・H1に題名3-gram・**title_sim 0.71以上 0件**（0→0）。置換256箇所。35ページを2026-12-21に更新。Muse r364 勝負ページは非変更。

### 3. 大学群ハブの内部リンク6本化（`tools/s94_hub_links.py`・6ページ）
- jump-links が4本だった `/specialty/waseda/`・`/specialty/keio/`・`/specialty/march/`・`/specialty/nitto-komasen/`・`/specialty/daitoa-teikoku/`・`/specialty/seisei-meigaku/` に、①同グループの科目別ハブ（例 `/specialty/waseda-eigo/`「早稲田大学 英語の塾」）②同方式のオンライン塾ハブ（例 `/online-juku/sokei/`「オンライン塾 早慶」）を2本ずつ追加し6本に統一。
- `/specialty/kankandoritsu/`（7）・`/specialty/todai/`（9）・`/specialty/kyodai/`（7）は既に6本以上。linkgraph 被リンク0/1/2=0・深度4以上0・未到達0・dead link 0 を維持。6ページを2026-12-21に更新。

### 4. 「オンライン塾 早慶」の1ページ目押し上げ（`tools/s94_sokei_push.py`）
- 前回実測11位の `/online-juku/` ハブ：題名を「オンライン塾 早慶・東大・MARCHの大学群別対策｜黒田塾」、説明文も「オンライン塾 早慶・東大・MARCH…」で始まる形に改め、FAQ「オンライン塾 早慶はどこがいいですか？」を画面＋FAQPage JSON-LD に追加（5問）。
- 受け皿 `/online-juku/sokei/`（r364 の題名・説明文は変えない）：FAQ「オンライン塾早慶を探すとき、何を確認すればいいですか？」を画面＋FAQPage JSON-LD に追加（25問）。※ s59_audit は可視FAQの空白を除去して JSON-LD と照合するため、質問文は空白なし・回答文に「オンライン塾 早慶」を含める形にした。
- 関連8ページの本文冒頭（intro直後）に文脈アンカー「オンライン塾 早慶」→ `/online-juku/sokei/` の案内文を1本追加：`/specialty/sokei/`・`/specialty/sokei-eigo/`・`/specialty/sokei-kokugo/`・`/specialty/sokei-shoronbun/`・`/specialty/sokei-sugaku/`・`/study-guides/juku-heiyou-norikae/`・`/study-guides/sokei-juku-choosing/`・`/study-guides/sokei-march-heigan/`。
  - 当初 `/online-juku/{osusume,erabikata,hiyou,hikaku,kou3-kara,shakaijin}` と `/study-guides/{kyotsu-after-sokei,niji-1month-sokei}` に入れたが、s84/s85/s86_generate --check の生成物一致が崩れたため撤回し、生成チェック対象外のページに差し替えた（s84〜s93 --check 全PASSを維持）。

### 5. 重複候補の役割分離（`tools/s94_dup_separation.py`・5ページ・301なし）
- 慶應の小論文3ページ：`/specialty/keio-shoronbun/` を**学部横断の比較入口**（H1「慶應義塾大学の小論文対策。法学部と文学部の形式と配点の違いを比べ、学部別のページへつなぐ。」＋冒頭の役割ボックスに法学部60分100点・文学部90分100点と地歴60分・法学部は英語200点＋地歴150点が前提、文学部は350点判定と明記）にし、`/specialty/keio-hogaku-shoronbun/`・`/specialty/keio-bungaku-shoronbun/` に「学部別の正本」ボックスと比較入口へのリンクを追加（数値は各ページ本文の2027年度要項ベース記載のみ）。
- お茶の水女子大学：`/specialty/ochanomizu/` を大学全体の正本のまま、英語単独の `/specialty/ochanomizu-eigo/` の題名を「お茶の水女子大学 英語の塾｜二次記述と共通テストの配点｜黒田塾」に差別化し、相互に役割案内を追加（title_sim 0.70の警告ペアを解消）。
- 5ページを2026-12-21に更新。

### 6. 構造化データ・AIO仕上げ（`tools/s94_schema.py`）
- `/online-juku/` に Course（「黒田塾のオンライン個別指導（大学群別・継続受講）」・5プランのOffer・AggregateOffer 24,000〜104,990円）を追加。
- `/online-juku/sokei/` の Course の offers を単一価格（54990）から `/pricing/` 正本の5プラン配列に差し替え、AggregateOffer・teaches・coursePrerequisites・courseMode「オンライン」を追加。Service.serviceType の途切れた文言「早慶対策の塾なら」→「早慶対策のオンライン個別指導」に修正。
- `/pricing/` 正本との完全一致を --check で照合：5価格（24,000／30,000／54,990／79,990／104,990円、税込・月4セット）、入塾金なし、45分の無料相談、オンライン個別＋オンライン集団＋都内対面出講相談可、90分。
- `llms.txt` **47,657B**（≤50,000）維持。

### 7. 未ログイン検索実測（2026-12-21 03:1x JST・Google日本語・未ログイン（ログインリンク表示）・文京区・1ページ目10件）
| 検索語 | 実測 | 担当 |
|---|---|---|
| オンライン塾 東大 | 1ページ目になし（31位以下）。AI概要の引用なし | /online-juku/todai/ |
| オンライン塾 早慶 | **7位**（1ページ目・/online-juku/sokei/「オンライン塾で早慶を目指す。学部ごとの配点から - 黒田塾」）。AI概要の引用なし | /online-juku/sokei/（＋/online-juku/） |
| MARCH 塾 どこがいい | **7位**（1ページ目・/specialty/march/「MARCH塾はどこがいい？併願5大学の配点で選ぶ」）。**AI概要内に kurodaschool.jp の参照あり** | /specialty/march/ |
| 早慶 塾 | 1ページ目になし（31位以下）。AI概要は「さきがけ塾」の誤解釈のまま | /online-juku/sokei/ |
| 大学受験 オンライン塾 おすすめ | 1ページ目になし（31位以下）。AI概要の引用なし | /online-juku/osusume/ |
- 第93弾実測（11位・2ページ目先頭）から「オンライン塾 早慶」が**7位（1ページ目）**へ上がって計測された（今回のpush前の計測）。「MARCH 塾 どこがいい」は7位＋AI概要参照を維持。ブラウザは使用後に browser_close 済み。

### 8. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（**2,415 URL**・feed 1,923・llms.txt 47,657B≤50,000・sitemap 2026-12-21=108 URL／2026-12-20=1,775 URL）
- `seo_aio_meo_audit` **PASS 82 / WARN 0 / FAIL 0**／`seo_deep_audit_r32` **PASS 62 / WARN 0 / FAIL 0**
- `s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 2,416ページ／`table_class_r34 --check` 0／`scripts/cite_lint.py` 欠落0
- `scripts/linkgraph.py` 被リンク0/1/2=0・深度4以上0・未到達0／`scripts/title_sim.py` 0.71以上**0件**（0.56〜0.70警告 3,746件）
- s84〜s93 の --check は既知の `s87_data_pages` 2件のみ未適用（持ち越し）でその他すべてPASS。s94各スクリプト --check PASS。
- `public/` の4塾名0件・「第◯弾」表記0件・医学部ページの「二次試験の理科は除きます」あり・新設ページなし。

### 9. 第95弾への申し送り
1. **GSCは今回も未ログインで開けず**。本人ログイン後に11〜20位・高表示低CTRクエリを抽出。
2. 「早慶 塾」（31位以下・AI概要が「さきがけ塾」の誤解釈）と「オンライン塾 東大」（31位以下）が最大の穴。前者は `/online-juku/sokei/` の「早慶 塾」文脈・被リンク、後者は `/online-juku/todai/` の本文/リンク補強（r364題名は触らない）が候補。
3. 残る「に強い塾」型タイトル11件（東洋英語・小規模国公立10）を次弾で4型へ（小規模国公立10は本文に数値がないので判断型・対策型で）。
4. 重複候補の残り：`/suisen/`15 ↔ `/specialty/*-suisen/`53（重複16組）の正本決定→301は本人判断。`/specialty/ochanomizu-eigo/` は jump-links なし（今回本文の役割案内のみ）→ 次弾で関連6本を検討。
5. 内部リンク：大学群ハブ以外の中間ハブ（`/specialty/keio-eigo/` 等の科目別ハブ、`/specialty/toyo-*/` 等）でも jump-links 3〜5本のものが多い。
6. 既知の未適用：`s87_data_pages` 2件・`s83_generate` 8件・`s82b_generate` 1件。GSCサイトマップ再送信（2,415 URL）は本人操作。

### 10. 本番公開と確認（2026-12-21 03:2x JST）
- push：`baaa2723..e00dccee`（**1回**・push前fetchで origin 追加コミットなし・第93弾の記録 `98192a6c` と第94弾 `e00dccee` をまとめて公開）。Netlifyデプロイ1回。
- push約45秒後の HTTP 200（18本）：`/`・`/online-juku/`・`/online-juku/sokei/`・`/specialty/waseda/`・`/specialty/keio/`・`/specialty/march/`・`/specialty/keio-shoronbun/`・`/specialty/keio-hogaku-shoronbun/`・`/specialty/ochanomizu-eigo/`・`/specialty/ochanomizu/`・`/specialty/toyo-suisen/`・`/specialty/senshu-eigo/`・`/specialty/nitto-komasen/`・`/pricing/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,415 URL**（2026-12-21=108 URL／2026-12-20=1,775 URL）・`/facts.json` pageCount 2,415・updated 2026-12-21・`/llms.txt` **47,657B**（≤50,000）／`/online-juku/` 題名「オンライン塾 早慶・東大・MARCHの大学群別対策｜黒田塾」・FAQ「オンライン塾 早慶はどこがいいですか？」・Course あり／`/online-juku/sokei/` FAQ「オンライン塾早慶を探すとき、何を確認すればいいですか？」・Course offers 5プラン（24000 ほか）／`/specialty/waseda/` jump-links に「オンライン塾 早慶」／`/specialty/toyo-suisen/` 題名「東洋の推薦・総合型｜指定校と総合型の確認順｜黒田塾」・last-modified 2026-12-21／`/specialty/ochanomizu-eigo/` 題名「お茶の水女子大学 英語の塾｜二次記述と共通テストの配点｜黒田塾」／`/specialty/keio-shoronbun/` H1「慶應義塾大学の小論文対策。法学部と文学部の形式と配点の違いを比べ、学部別のページへつなぐ。」。
- IndexNow：サイトマップ2,415 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

## 2026-12-21 03:23〜03:50 JST 第95弾（「に強い塾」残11件4型化→0件・「早慶 塾」「オンライン塾 東大」押し上げ・比較軸と選ばれる理由・8時間マラソン最終走者・本番push）

### 1. 事前同期
- `repos/A` で `git fetch origin`：origin/main = `e00dccee`（第94弾）・追加コミットなし。ローカル `main` は記録コミット `18008e2c` で ahead 1。
- `coordination/status-seo.md` 第94弾記録と `scheduled-actions/🚀-黒田塾サイト継続改善/notes.md` を確認。薄い新規ページの量産は行っていない（URL 2,415 のまま）。

### 2. 「に強い塾」残11件を4型へ完全移行（11→0件）
`tools/s95_title_types.py`（冪等・--check あり）
- 判断型9・対策型2。東洋英語（/specialty/toyo-eigo/）＋小規模国公立・女子大10（福岡女子・女子栄養・関東学院・県立広島・神戸市外大・国際教養・長崎県立・新潟県立・札幌市立・東京家政）。
- 例：「福岡女子大学国際文理学部｜出願条件と科目を先に確認する順番｜黒田塾」「東洋大学の英語対策｜語彙・文法の土台と長文の時間配分｜黒田塾」。
- 小規模国公立10ページは本文に配点・時間の数値がないため題名に数値は書かず、本文の併願の軸（例：広島大学など中国地方の公立と併願）の範囲で作成。東洋英語は本文の語彙・文法・長文・時間配分の記載の範囲。
- 神戸市外国語大学は既存の /specialty/kobe-gaidai-gaikokugo/ と題名が近くならないよう「…の併願設計」に（title_sim 0.59）。
- 置換57箇所・11ページを2026-12-21に更新。Muse r364 勝負ページは非変更。`title_sim` 0.71以上 **0件**（0→0、0.56〜0.70警告 3,746→3,757）。**「に強い塾」型タイトル 11→0件**。

### 3. 「早慶 塾」「オンライン塾 東大」の押し上げ（`tools/s95_push.py`・29ページ更新）
- **早慶 塾**（/online-juku/sokei/・/specialty/sokei/、r364題名は維持）:
  - 関連早慶ページ10本（/specialty/sokei/・sokei-eigo・sokei-kokugo・sokei-shoronbun・sokei-sugaku・waseda・keio・waseda-seikei・keio-keizai・waseda-hogaku）の本文冒頭に文脈アンカー「早慶 塾」→ /online-juku/sokei/ を1本追加（s94ノートの直後、無いページはintro直後）。
  - /online-juku/sokei/ に FAQ「早慶 塾を選ぶとき、最初に確認することは？」、/specialty/sokei/ に FAQ「早慶 塾はどこがいいですか？」を画面＋FAQPage JSON-LD に追加。
  - 両ページのリード（p.intro）に「早慶 塾」の一文を追加。
- **オンライン塾 東大**（/online-juku/todai/・/specialty/todai/、r364題名は維持）:
  - 関連東大ページ10本（/specialty/todai/・todai-bunkei・todai-bunkei-eigo・todai-eigo・todai-kokugo・todai-sugaku・todai-hogaku・todai-kyoiku・todai-keizai・todai-rigaku）に文脈アンカー「オンライン塾 東大」→ /online-juku/todai/ を1本追加。
  - /online-juku/todai/ に FAQ「オンライン塾 東大を探すとき、何を確認すればいいですか？」、/specialty/todai/ に FAQ「オンライン塾 東大はどこがいいですか？」を追加。
  - /online-juku/todai/ の比較表：見出しを「オンライン塾 東大の比較表：塾の型と向き不向き」にし、「東大に特化したオンライン講座」の行を追加。
  - 両ページのリードに「オンライン塾 東大」の一文を追加。
- FAQ の JSON-LD name は s59_audit の照合（可視FAQの空白を除去して比較）に合わせて空白除去後の文字列。回答は40字以上。数値は /pricing/ 正本の範囲のみ。
- s59_audit PASS（/online-juku/sokei/ 26問・/online-juku/todai/ 24問 の FAQPage 一致）。

### 4. 「大学受験 オンライン塾 おすすめ」の押し上げ（`tools/s95_compare_axes.py`・3ページ）
- /・/online-juku/・/hikaku/ に「塾の比較軸と、黒田塾が選ばれる理由」節（id="s95-compare-axes"）を追加。比較軸は 担当／授業の外／料金／受講形態／相談の入口 の5つ。
- 料金・形式は /pricing/ 正本と完全一致：面談のみ24,000円、授業のみ（週1回・90分）30,000円、面談＋授業 週1回54,990円・週2回79,990円・週3回104,990円、税込・月4セット、入塾金なし、45分の無料相談、オンライン個別指導が標準＋オンライン集団授業・東京都内の対面授業/出講は応相談。
- 節の中から /online-juku/osusume/ へ文脈アンカー「大学受験 オンライン塾 おすすめ」を1本追加。

### 5. jump-links 6本未満の補強（`tools/s95_links.py`・30ページ）
- 第95弾で題名を4型にした11ページ（4→6本）：①大学全体の対策ページ ②同区分・同方式のハブ（地方国公立の塾・女子大 塾・日東駒専の塾・地域ハブなど）。
- /specialty/ochanomizu-eigo/（0→6本）：お茶の水女子大学 対策／文教育学部／理学部／推薦・総合型／女子大 英語の塾／英語 塾。
- 早慶・東大クラスタで jump-links が4〜5本だった19ページ（todai-kokugo、waseda-{bungaku,eigo,hogaku,kyoiku,seikei,shogaku}、keio-{bungaku,hogaku,igaku,keizai,sfc,shogaku,yakugaku}、todai-{bunkei,bunkei-eigo,eigo,sugaku}、todaimae）→6本。同学部・同科目の対策＋「早慶 塾」「オンライン塾 東大」を追加。
- linkgraph：総2,415・到達可能2,415・オーファン0・深度4以上0・未到達0・被リンク0/1/2=0（dead link 0）。

### 6. AIO・llms-full / facts.json
- `build.py` に第95弾節 `s95_llms_sections` を追加：llms-full.txt に「## 第92〜95弾：構造改善の要点（タイトル4型・大学群ハブ6本化・文脈アンカー・比較軸）」を追加（第92〜95弾の構造改善要点・料金正本）。
- `facts.json` に `siteStructure` を追加（titleTypes／titleTypesApplied／hubLinks／contextAnchors／comparisonAxes／comparisonPages／pricingSource）。
- `llms.txt` **47,657B**（≤50,000）維持。pageCount 2,415・updated 2026-12-21。

### 7. 未ログイン最終検索実測（2026-12-21 03:4x JST・Google日本語・未ログイン（ログインリンク表示）・新宿区・1ページ目10件）
| 検索語 | 実測 | 担当 |
|---|---|---|
| オンライン塾 東大 | 1ページ目になし（31位以下）。AI概要の引用なし | /online-juku/todai/ |
| オンライン塾 早慶 | **8位**（1ページ目・/online-juku/sokei/「オンライン塾で早慶を目指す。学部ごとの配点から - 黒田塾」）。AI概要の引用なし | /online-juku/sokei/ |
| MARCH 塾 どこがいい | **8位**（1ページ目・/specialty/march/「MARCH塾はどこがいい？併願5大学の配点で選ぶ」）。**AI概要内に kurodaschool.jp の参照あり** | /specialty/march/ |
| 早慶 塾 | 1ページ目になし（31位以下）。AI概要は「さきがけ塾」の誤解釈のまま | /online-juku/sokei/ |
| 大学受験 オンライン塾 おすすめ | 1ページ目になし（31位以下）。AI概要の引用なし | /online-juku/osusume/ |
- 第94弾（文京区・7位）から「オンライン塾 早慶」「MARCH 塾 どこがいい」は1ページ目を維持（8位、地域が新宿区に変わった計測）。ブラウザは使用後に browser_close 済み。

### 8. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（**2,415 URL**・feed 1,923・llms.txt 47,657B≤50,000・sitemap 2026-12-21=145 URL／2026-12-20=1,741 URL）
- `seo_aio_meo_audit` **PASS 82 / WARN 0 / FAIL 0**／`seo_deep_audit_r32` **PASS 62 / WARN 0 / FAIL 0**
- `s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 2,416ページ／`table_class_r34 --check` 0ページ／`scripts/cite_lint.py` 欠落0
- `scripts/linkgraph.py` 被リンク0/1/2=0・深度4以上0・未到達0／`scripts/title_sim.py` 0.71以上**0件**（警告3,757件）
- s84〜s95 の --check は既知の `s87_data_pages` 2件のみ未適用でその他すべてPASS。s95各スクリプト --check PASS。
- `public/` の4塾名0件・「第◯弾」表記0件・医学部系の新設なし。

### 9. 本番公開と確認（2026-12-21 03:4x JST）
- push：`e00dccee..6c19b726`（**1回**・push前fetchで origin 追加コミットなし・記録 `18008e2c` と第95弾 `6c19b726` をまとめて公開）。Netlifyデプロイ1回。
- push約45秒後の HTTP 200（18本）：`/`・`/online-juku/`・`/online-juku/sokei/`・`/online-juku/todai/`・`/specialty/sokei/`・`/specialty/todai/`・`/hikaku/`・`/pricing/`・`/specialty/fukuoka-joshi-daigaku-kokusai-bunri/`・`/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/`・`/specialty/toyo-eigo/`・`/specialty/ochanomizu-eigo/`・`/specialty/waseda/`・`/specialty/todai-eigo/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,415 URL**（2026-12-21=145 URL／2026-12-20=1,741 URL）・`/facts.json` pageCount 2,415・updated 2026-12-21・siteStructure あり・`/llms.txt` **47,657B**・`/llms-full.txt` に第92〜95弾節／`/specialty/fukuoka-joshi-daigaku-kokusai-bunri/` 題名「福岡女子大学国際文理学部｜出願条件と科目を先に確認する順番｜黒田塾」／`/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/` 題名「神戸市外国語大学外国語学部の併願設計｜近畿の国公立と併願｜黒田塾」／`/specialty/toyo-eigo/` 題名「東洋大学の英語対策｜語彙・文法の土台と長文の時間配分｜黒田塾」／`/online-juku/sokei/` FAQ「早慶 塾を選ぶとき、最初に確認することは？」／`/online-juku/todai/` FAQ「オンライン塾 東大を探すとき、何を確認すればいいですか？」・比較表見出し「オンライン塾 東大の比較表」／`/specialty/waseda/` に s95-sokei-note／`/specialty/todai-eigo/` に s95-todai-note／`/specialty/ochanomizu-eigo/` に jump-links あり／`/`・`/hikaku/` に s95-compare-axes あり。
- IndexNow：サイトマップ2,415 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 10. 8時間SEOマラソン（第85〜95弾）の総括と今後の推奨
- 第85〜95弾の11走者で、URL 2,056→2,415（+359）。第92弾から薄い新規ページの量産を止め、構造改善へ転換：
  - 「◯◯に強い塾」型タイトル 116→**0件**（4型：データ型・対策型・参考書型・判断型へ再設計）。`title_sim` 0.71以上 **0件**。
  - 大学群・科目別ハブの jump-links を4分類6〜10本へ統一。重複の役割分離（/kyotsu↔/study-guides 4組、慶應小論文3、お茶大2）。
  - `title` 4型・E-E-A-T（/about/#career-timeline）・lastmod集中ガード・datePublished欠落0・Course/Offer構造化データ。
  - 勝負語の実測：MARCH 塾 どこがいい＝1ページ目＋AI概要参照、オンライン塾 早慶＝1ページ目（計測で7〜8位）、オンライン塾 東大／早慶 塾／大学受験 オンライン塾 おすすめ＝31位以下（未攻略）。
  - 公開データ20本（/data/）・Q&A 965問・llms.txt 47,657B（≤50,000）。
- **今後の推奨テーマ**:
  1. **GSC実測の解禁**：未ログインで開けず今回も実測できず。本人ログイン後に11〜20位・高表示低CTRクエリを抽出し、CTR改善（題名・説明文）に直結させる。
  2. **「早慶 塾」「オンライン塾 東大」の被リンク・外部言及**：内部アンカーは今回で出し切った。順位を動かすには第三者被リンク（教育メディア・比較サイト・寄稿）と、AI検索での参照獲得が残る。
  3. **重複候補の正本決定と301**：/suisen/ 15 ↔ /specialty/*-suisen/ 53（重複16組）、/specialty/kobe-gaidai-gaikokugo/ ↔ /specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/ など。301は本人判断。
  4. **既知の未適用の棚卸し**：s87_data_pages 2件・s83_generate 8件・s82b_generate 1件（/specialty/zenkoku-gakubu のH2 3個）・s80_tech_fix 2件。
  5. **GSCサイトマップ再送信**（2,415 URL）は本人操作。


## 2026-12-21 07:10〜07:45 JST 第96弾（技術負債完全解消＋勝負6ページの結論ファースト・/data/*参照・比較表の具体化＋神戸市外大4ページの重複役割分離・本番push）

### 1. 事前同期
- `repos/A` で `git fetch origin`：origin/main = `6c19b726`（第95弾）・追加コミットなし。ローカル `main` は記録コミット `07bf2993` で ahead 1。
- `coordination/status-seo.md` 第95弾記録と8時間マラソン総括を確認。薄い新規ページの量産は行っていない（URL 2,415 のまま）。

### 2. 既知の未適用・技術負債の完全解消（未適用4スクリプト計13件 → 0件・すべて --check PASS）
- **s80_tech_fix 2件**（`tools/s91_data_pages.py`・`tools/s91_data_c.py`）：/data/isct-2027 の合計行（ISCT_SHOKA・ISCT_KOUBETSU）と高卒認定行の空セルを「—」に。`s91_data_pages.py` 実行（/data/isct-2027 の html/json/csv）→ `s91_generate.py` 実行（/kousotsu-nintei/shutsugan/）。`s80_tech_fix.py --check` 未適用0・`s91_data_pages`／`s91_generate` PASS。
- **s87_data_pages 2件**（`tools/s87_data_pages.py`）：`_s88_rel` を追加し、s88_wire.REL の rel ブロックを `</main>` 直前に再挿入（5ページ）。`s87_data_pages.py --check` PASS・`s88_wire.py --check` PASS。
- **s82b_generate 1件**（`tools/s82b_generate.py`）：`_validate_spec(min_sections=...)` を追加し、ハブは最低1節＋公開ハブ `/specialty/zenkoku-gakubu/`（H2 26個）の H2≥5 を点検。`--check` 点検OK。
- **s83_generate 8件**（`tools/s83_generate.py`）：r361b が r364 で再生成した8ページ（keio-eigo・sokei-gendaibun・sokei-kobun・waseda-kokugo・sokei-shoronbun・sokei-nihonshi・sokei-sekaishi・sokei-seikei）を `R361B_SUPERSEDED` として対象外に。sokei-eigo のみ `finalize_page` で s94/s95 ノート再適用＋2026-12-21 bump。`--check` PASS（4ページ・未適用0）。

### 3. 勝負6ページの結論ファースト・/data/* 参照・比較表の具体化（`tools/s96_ai_citation.py`・冪等・--check）
- 挿入位置：/online-juku/osusume/・/hikaku/・/juku/ は目次 `<nav>` の直後、/online-juku/todai/ は `<!-- s79:query:end -->` 直後、/ は要点ボックス（cite-summary）の末尾。各ページ `<!-- s96:citation:start -->`〜`end` の1節（id="s96-answer"）＋ Answer Island（p.s58-island・40〜60字）。
- **/online-juku/osusume/**：H2「大学受験 オンライン塾 おすすめはどこか｜結論と比較表」。比較表（比べる軸 × 映像配信型／マッチング型／黒田塾）で担当・授業の外・月額（24,000／30,000／54,990・79,990・104,990円、税込・月4セット・入塾金なし）・単発（添削3,000円／スポット相談12,000円／体験3,000円）・受講形態（オンライン個別標準・47都道府県・集団/都内対面は応相談）・相談の入口。一次データは /data/kuroda-pricing/・/data/kyotsu-test-2027/・/data/todai-2027/・/data/waseda-2027/・/data/keio-2027/・/data/。更新日を12-21（公開日12-20維持）。
- **/online-juku/todai/**：H2「オンライン塾 東大の配点データと比較表｜令和9年度」。共通テスト110点＋第2次440点＝550点満点、文科一〜三（国語120・数学80・地歴120・外国語120）／理科一〜三（国語80・数学120・理科120・外国語120）、第1段階倍率（文科約2.5倍、理一2.3・理二3.0・理三2.8）、英語共通テスト換算（リーディング140・リスニング60）。/data/todai-2027/・/data/todai-bunkei-math-50years/・/data/kyotsu-test-2027/・/data/waseda-2027/・/data/keio-2027/・/data/kuroda-pricing/・/data/ へリンク。
- **/online-juku/sokei/**：H2「早慶 塾の比較表と配点データ｜早稲田・慶應 令和9年度」。早稲田13学部・共テ利用6学部・出願1/6〜1/19、法学部3教科150点・文学部/文化構想200点・商学部（地歴公民200・数学180）、慶應10学部・文学部350点（小論文100・地歴100・外国語150）・経済A/B400点・法学部450点・商学部400点、英検CSE総合2500以上（2025/1/1〜2026/12/31）、出願書類1/4〜1/18＋黒田塾の条件（5プラン）。/data/waseda-2027/・/data/keio-2027/・/data/eiken-2026/・/data/kyotsu-test-2027/・/data/kuroda-pricing/・/data/。
- **/hikaku/**：H2「塾の形態比較 比較表｜費用・回数・担当の具体値（2026年12月時点）」。集団・個別/家庭教師・黒田塾の3列で担当・授業の外・月額・単発・範囲を比較。文部科学省「令和5年度子供の学習費調査」の既存表はそのまま。/data/kuroda-pricing/・/data/kyotsu-test-2027/・/data/。
- **/juku/**：H2「個別指導塾・オンライン塾の比較表｜大学受験 塾を選ぶときの確認点」。黒田塾の条件表（担当・継続受講5プラン・単発/体験・年間一括 12か月前払いで2か月分無料 240,000円〜・受講形態）。/data/kuroda-pricing/・/data/kyotsu-test-2027/・/data/todai-2027/・/data/todai-bunkei-math-50years/・/data/。更新日を12-17→12-21。
- **/**（トップ）：deep #110 の重量上限（220KB）まで残り195Bだったため、要点ボックス内で料金表・実績表と重複する2文を圧縮して /data/ 参照段落（料金・共通テスト・東大・早稲田・慶應・過去問・一覧）を追加。重量 219,805→219,889B（上限内・#110 PASS）。
- `s81_common.build_page` に s96 フックを追加し、`s85_generate.py --check`（/online-juku/osusume/ の生成と一致）も PASS。`s96_ai_citation.py --check` PASS（6ページ）。Muse r364 の題名・説明文は非変更。

### 4. 同一大学重複の役割分離（`tools/s96_dup_separation.py`・冪等・--check・301なし）
- **神戸市外国語大学4ページ**：byline 直後に `<!-- s96:role:start -->`〜`end` の役割ボックス（aside.s96-role）。
  - `/specialty/kobe-gaidai/` 大学全体の正本（2027年度要項の配点・科目・併願の確認順）
  - `/specialty/kobe-shi-gaikokugo-daigaku/` 正式名称「神戸市外国語大学」の対策入口。題名を「神戸市外国語大学の対策｜学部構成と年間計画｜黒田塾」に差別化（旧「神戸市外国語大学｜神戸市外大受験の個別指導・対策｜黒田塾」）
  - `/specialty/kobe-gaidai-gaikokugo/` 外国語学部の学部別の正本
  - `/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/` 併願設計（第95弾題名のまま）→ 正本へ案内
  - 4ページ相互リンク・更新日 2026-12-21。title_sim 0.71以上0件維持。
- 今回は見送った重複候補：津田塾大学（tsuda／tsuda-gakugei 等）・日本女子大学国語（nihon-joshi-kokugo／nihon-joshi-bungaku-kokugo）は下記の誤記問題があるため、誤記修正後に役割分離する。

### 5. 発見した要修正候補（今回未修正・報告）
- `/specialty/` の学部別テンプレ由来ページ79件（tsuda-gakugei・nihon-joshi-bungaku・asia-daigaku系・atomi・chukyo・daito-bunka・jissen-joshi・kindai・kitami-kogyo・kokushikan・konan・kyoritsu-joshi・kyoto-kogei・kyoto-kyoiku・kyoto-sangyo 等）に東洋大学の説明文「…は東京都文京区に本部を置き、埼玉県川越市などにキャンパスを持つ私立大学です。文学部・経済学部・経営学部・法学部・社会学部・理工学部など幅広い学部を展開します。」が入る。tsuda-gakugei では本文・FAQ に「経済学部」9箇所。
- 既知のベースラインFAIL（今回対象外）：`s80_pillars.py`・`s80_tech_audit.py` は `/todai-juku/` 不在で FileNotFoundError、`s83_wire.py --check` は未適用（pillar:2・specialty_hub:1）。

### 6. 未ログイン検索実測（2026-12-21 07:3x JST・Google日本語・未ログイン（ログインリンク表示）・文京区・1ページ目10件）
| 検索語 | 実測 | 担当 |
|---|---|---|
| オンライン塾 東大 | 1ページ目になし（31位以下）。AI概要の引用なし | /online-juku/todai/ |
| オンライン塾 早慶 | **5位**（1ページ目・/online-juku/sokei/「オンライン塾で早慶を目指す。学部ごとの配点から - 黒田塾」）。AI概要の引用なし | /online-juku/sokei/ |
| MARCH 塾 どこがいい | **7位**（1ページ目・/specialty/march/「MARCH塾はどこがいい？併願5大学の配点で選ぶ」）。**AI概要内に kurodaschool.jp の参照あり（kurodaschool.jp +2）** | /specialty/march/ |
| 早慶 塾 | 1ページ目になし（31位以下）。AI概要は「さきがけ塾」の誤解釈のまま | /online-juku/sokei/ |
| 大学受験 オンライン塾 おすすめ | 1ページ目になし（31位以下）。AI概要の引用なし | /online-juku/osusume/ |
- 前回（第95弾・新宿区）の「オンライン塾 早慶 8位」→ **5位**へ。ブラウザ使用後に browser_close 済み。

### 7. 全監査（すべてPASS）
- `build.py --check` → SEO checks passed（**2,415 URL**・feed 1,923・llms.txt 47,657B≤50,000・sitemap 2026-12-21=150 URL／2026-12-20=1,737 URL）
- `seo_aio_meo_audit` **PASS 82 / WARN 0 / FAIL 0**／`seo_deep_audit_r32` **PASS 62 / WARN 0 / FAIL 0**
- `s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 2,416ページ／`table_class_r34 --check` 0ページ／`scripts/cite_lint.py` 欠落0（50ページ）
- `scripts/linkgraph.py` 総2,415・到達2,415・オーファン0・深度4以上0・未到達0・被リンク0/1/2=0／`scripts/title_sim.py` 0.71以上**0件**（0.56〜0.70警告 3,757件）
- s84〜s96 の --check はすべてPASS（s80_tech_fix・s82b_generate・s83_generate・s87_data_pages の未適用0、s96 2本）※既知の s80_pillars・s80_tech_audit（/todai-juku/ 不在）・s83_wire は対象外
- `public/` の4塾名0件・「第◯弾」表記0件・医学部系の新設なし・新設ページなし。

### 8. 本番公開と確認（2026-12-21 07:4x JST）
- push：`6c19b726..c846cb30`（**1回**・push前fetchで origin 追加コミットなし・第95弾の記録 `07bf2993` と第96弾 `c846cb30` をまとめて公開）。Netlifyデプロイ1回。
- push約45秒後の HTTP 200（18本）：`/`・`/online-juku/`・`/online-juku/osusume/`・`/online-juku/todai/`・`/online-juku/sokei/`・`/hikaku/`・`/juku/`・`/specialty/kobe-gaidai/`・`/specialty/kobe-shi-gaikokugo-daigaku/`・`/specialty/kobe-gaidai-gaikokugo/`・`/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/`・`/data/isct-2027/`・`/kousotsu-nintei/shutsugan/`・`/pricing/`・`/sitemap.xml`・`/facts.json`・`/llms.txt`・`/llms-full.txt`。
- ライブ内容：`sitemap.xml` **2,415 URL**（2026-12-21=150 URL）・`/facts.json` pageCount 2,415・updated 2026-12-21・`/llms.txt` **47,657B**／6ページに `s96:citation` 節（/ 以外は s96-answer あり）／`/specialty/kobe-shi-gaikokugo-daigaku/` 題名「神戸市外国語大学の対策｜学部構成と年間計画｜黒田塾」・神戸市外大4ページに `s96:role` あり。
- IndexNow：サイトマップ2,415 URLを送信 → `api.indexnow.org` **200 OK**・`www.bing.com/indexnow` **200 OK**。

### 9. 第97弾への申し送り
1. **最優先：テンプレ誤記79ページの修正**（東洋大学の説明文・「経済学部」等の流用）。tsuda-gakugei など学部別ページの本文・FAQを大学別の事実に直す。
2. GSCは今回も未ログインで開けず。本人ログイン後に11〜20位・高表示低CTRクエリを抽出。
3. 「早慶 塾」「オンライン塾 東大」「大学受験 オンライン塾 おすすめ」は31位以下のまま。内部は出し切ったので第三者被リンク・AI検索参照が次の候補。
4. 残る重複の正本決定→301は本人判断（/suisen 15↔/specialty/*-suisen 53 等）。津田塾・日本女子の重複分離は誤記修正後。
5. 第96弾で /data/ 参照を6ページに追加したが、/data/ 一覧30本のうち未リンクのデータがまだ多い。
6. 既知のベースラインFAIL：s80_pillars・s80_tech_audit（/todai-juku/ 不在）・s83_wire（pillar:2・specialty_hub:1）。

---

## 第98弾（2026-12-21）: Muse r397統合（sitemap 2,903）の上で全監査PASS＋無料教材導線・Dataset CC BY・逆引き・ツール・用語ハブを反映

- 起点: origin/main d0a92185（r397統合: 9ウェーブ・重複id解消・sitemap 2903）を取得。r397は統合時点で aio 68 PASS/4 FAIL・deep 44 PASS/4 FAIL・重量超過1,654ページ等の退行があったため、既存ツール再実行＋第98弾の修復スクリプトで全監査PASSへ戻した。
- 実行順: enrich_entity_r24 → line_cro_r27 → guides_itemlist_r31 → related_links_r31 → r101_line_markers → table_class_r34 → netlify_prepare_r17 → s98_nestedfix（文書二重化4ページ）→ s98_repair_core → s98_dates → s98_quality → s98_slim（/study-guides/・/online-juku/sokei/ の重量）→ s98_guides（187ガイドの質問見出し・3,000字）→ s98_islands（s58/s59）→ s98_titles → s98_free → s98_datasets（38データ）→ s98_terms（72語）→ ga4_r28 → s98_struct_fix → s98_wide（32title）→ s98_inlinejs（5ページのJS外部化）→ s98_links2（被リンク補強）→ 手動: dup H2・FAQPage重複・for-parents日付・/daigaku-juken/・/futoko/ の重複末尾除去 → build。
- 第98弾の反映:
  - 無料教材「黒田塾 学び直し教室」(https://kuroda-manabinaoshi-free.kghf5vw5p5.chatgpt.site/) の宣伝節を /・/materials/・/pricing/・/study-guides/・/futoko/・/chugaku-juken/・/moshi/ に追加（無料教材で基礎・演習、本家は志望校・学力・弱点に合わせたオーダーメイド教材をさらに高いクオリティで制作）、全ページの共通フッターにリンク1本、llms.txt（1行）・llms-full.txt・facts.json（freeMaterials）に反映。
  - /data/*（38本）に schema.org/Dataset（name, description, creator, license CC BY 4.0, distribution=実在の data.json/data.csv, temporalCoverage, variableMeasured）と、本文に「データのライセンスと引用」（CC BY 4.0＋引用HTMLスニペット）を追加。
  - 逆引き（r397g）/tools（r397h）はMuse実装を活かし、Dataset・引用・リンク・監査を整備。/terms/ 72語に「誰が使うか／混同しやすい語／関連する入試制度／該当する大学の例」節を追加。
- 監査結果（2026-12-21時点・ローカル）: build --check PASS（sitemap 2,903 URL）／seo_aio_meo_audit 82 PASS・0 WARN・0 FAIL／seo_deep_audit_r32 62 PASS・0 WARN・0 FAIL／s58 PASS／s59 PASS／seo_guard_r17 errors 0／validate_release_r23 OK（2,905ページ）／table_class_r34 --check 0／cite_lint 0／title_sim 0.71以上 0件／linkgraph 被リンク0/1/2=0／llms.txt 49,920B（≤50,000B）／4塾名 0／「第◯弾」HTML 0／「二次試験の理科は除きます」維持。
- 備考: 重量対策として /study-guides/ のr17-guide-card preview（article→a）短縮・重複節除去、/online-juku/sokei/・/juku/ の一部CSSリンク除去、5ページのインラインJSを /assets/s98-js-*.js へ外部化（_headers 再生成）。

## d126（2026-12-22 JST）「〇〇大学 対策」と保護者向けの訴求
- 点検: /specialty/ の大学別ページ168本（国公立ハブ・ICUを除く）の題名は先頭が大学名だけ（例「明治大学｜明治受験の個別指導・対策｜黒田塾」）。/for-parents/ の料金は本番の正本（20,000〜120,000円・授業60分）と一致。旧料金（24,000・54,990・90分）の残りは0ページ。
- 変更（tools/d126_univ_taisaku.py、--check あり）: 168本の題名を「〇〇大学対策の塾｜（既存の2つ目の区切り）｜黒田塾」に（r420 の meiji 題名も同期）。同168本の「よくある質問」直前に保護者向けの節（d126:parents、費用・共有・方式と併願、学部別ページ数と推薦ページへのリンクをページごとに差し込み、新しい数値なし）。/for-parents/ の確認表に既存公開情報の7行（授業と面談・教材費・送迎・振替/解約/休会・連絡手段・個人情報・紹介）。
- 未追加（本人確認待ち）: 兄弟割・返金条件・三者面談の有無・緊急時の連絡。
- 監査: build --check 通過、validate_release 通過、s58 FAIL 13・s59 FAIL 21（origin と同数）、削除0。
- d126 追記（2026-12-23 JST）: /for-parents/ の確認表に「途中解約の返金」行（本人回答: 月額を週で割り、受講していない週の分を返金）。残りは兄弟割・三者面談・緊急時の連絡（本人確認待ち）。

## 第100弾（2026-12-23 JST）: 第99弾保護者3ページ移植＋大学別「対策」ページ群・柱ページの補強（pushなし）
- 起点: origin/main f67aa5c1e（r398〜r420＋d126）へ main を合わせ（作業中に da9ff7bb8 d126追記が origin に追加されたため rebase 済み）、第99弾 590a0bb7 は退避ブランチ `backup-s99-590a0bb7` に保持。
- 移植（tools/s100_port_parent_pages.py）: 保護者向け新規3ページ `/specialty/waseda-hiyou/`・`/specialty/keio-oya-dekirukoto/`・`/specialty/todai-oya-hantai/` を現行テンプレートへ整合（og:image を /og/university-exam.png、header/footer の CTA id・topic を specialty-<slug>、footer 文言・公開版 2026-11-29、sticky id）。growth-r20 CSS は r20 クラス未使用のため読み込まない（deep #1051 回避）。sitemap 2,903→2,906 URL。
- 相互リンク: /for-parents/ に「大学別の保護者向けガイド（早稲田・慶應・東大）」節、大学ハブ3本の d126:parents 節に固有ガイド、早慶・MARCH・関関同立・旧帝・一橋・東京科学・国公立医学部の学部・科目ページ381本に「保護者の方へ」リンク（/for-parents/＋固有ガイド）、llms.txt に3URLの案内行（50,000B内・49,976B）、llms-full.txt/sitemap は build で自動反映。3ページの被リンクは 31/29/20本。
- 第100弾SEO（tools/s100_univ_taisaku_enhance.py）: 主要20大学ハブ（早慶・MARCH・関関同立・旧帝・一橋・東京科学）の meta description をCTR向けに書き直し（重複表現を落とし「45分の無料相談はオンライン。」を追加・全件120字以内）。大学群の柱5本の title に「対策」を追加（kankandoritsu・kyutei・kokkouritsu・igakubu-kokkouritsu・igakubu-shiritsu。title_sim 0.71以上を増やさない head を採用）。tokai-daigaku-keizai の FAQPage JSON-LD 質問名を画面と一致（政治経済学部…）。旧価格スキャン: 24,000/54,990/79,990/104,990 は public 全体で0件（30,000円は検定料・例示・AI研修等の正当文脈のみ）。
- 監査是正: seo_aio_meo_audit #57 の必須トークンを料金正本（20,000円・55,000円・120,000円）へ更新し FAIL→PASS。s59 の5大学群看板ページ（/online-juku/todai/・sokei/・march/・/specialty/kyodai/・kankandoritsu/）に Island 19本追加・FAQ JSON-LD を画面と一致（tools/s100_s59_flagship_fix.py）。s58 の /suisen/ 系・専用2ページに Island 13本追加（tools/s100_s58_suisen_fix.py）。deep #124 重複H2（/online-juku/oya/・/tools/naishin-keisan/ の重複FAQ節）除去、#145 md見出し（daigaku-juken の壊れたコメント修復＋md再生成、kyotsu-taisaku・review の footer 内コンテンツを main へ移動）、#160 /futoko/ の </div>→</li> と未閉じ section 切除。
- 監査結果（ローカル）: build --check PASS（sitemap 2,906 URL・2908 pages・2907 md）／seo_aio_meo_audit 82 PASS・0 WARN・0 FAIL／seo_deep_audit_r32 61 PASS・1 WARN・0 FAIL（残WARNは #110 重量6ページのみ）／s58 PASS／s59 PASS／seo_guard_r17 errors 0／validate_release_r23 2908 pages OK／table_class_r34 OK／cite_lint 0／linkgraph 被リンク0/1/2=0／title_sim 0.71以上25件（d126由来の既存と同数・本弾で増加なし）／4塾名0・旧価格0・Review/AggregateRating 0・構造化データの住所電話0・第◯弾0。
- push は未実施（Netlifyクレジット残25%・本人承認制のため）。

## 第101弾（2026-12-23 JST）: 大学別「対策」タイトルの固有化＋主要28大学・大学群柱の Answer Island / FAQ AIO（pushなし・ローカル）
- 起点: origin/main cb1ba1922（第100弾本番）。作業開始時に `git fetch origin` → 先行コミットなし。
- 1) title_sim 0.71以上 **25件 → 0件**（`tools/s101_title_unique.py`、冪等・--checkあり）: 32ページの head に、そのページ本文に既出の固有事実（12学部・キャンパス・配点方式など）を「（…）」で追加。例: 広島大学対策の塾（12学部）／帝京大学対策の塾（八王子・板橋）／九州大学対策の塾（12学部）。表示幅≤66・文字数15〜65・H1主題語一致を維持。0.56〜0.70の警告ペアも 6,424→4,588 件に減少。
- 2) AIO（`tools/s101_univ_aio.py`、冪等・--checkあり）: 主要28大学ハブに「〇〇大学の対策は？」Answer Island（40〜80字・固有数値入り）を r375a-hub-summary の直前に新設（kyodai は s59 規則に合わせ60字）。FAQ を「対策はいつから」（22大学）・「合格に必要な勉強・科目」（14大学）で拡充し、画面 `<details class="answer-box">` と FAQPage JSON-LD を完全一致で更新。大学群の柱7本（kyutei/sokei/march/kankandoritsu/kokkouritsu/igakubu-kokkouritsu/igakubu-shiritsu）にも Island を追加。
- 3) 品質修正（`tools/s101_text_glitch_fix.py`）: テンプレート由来の文の途中切れ「。に届く、答案から逆算する得点設計を。」14ページ・32箇所を「。答案から逆算する得点設計を。」に修正。
- 4) build.py: facts.json の qa を 1389→1417 問（28大学の「〇〇大学の対策は？」を追加、llms-full.txt と同数）。llms.txt に「主要大学の対策ハブ」行（28大学・/specialty/<slug>/）を追加し、冗長な説明文を短縮して **49,997B（≤50,000B）**。llms-full は 2,000,389B。
- 監査: build --check PASS（sitemap 2,906 URL・2908 pages・2907 md）／seo_aio_meo_audit **82 PASS・0 WARN・0 FAIL**／seo_deep_audit_r32 **61 PASS・1 WARN・0 FAIL**（#110 重量6ページはベースライン同数）／s58 PASS／s59 PASS／seo_guard_r17 errors 0／validate_release 2908 pages OK／linkgraph 被リンク0/1/2 = 0/0/0／title_sim 0.71以上 **0件**。
- 残WARN #110（重量6ページ: /online-juku/sokei/ 230KB・/online-juku/todai/ 228KB・/study-guides/ 225KB・/specialty/sophia/ 220KB・/faq/ 216KB・/juku/ 216KB）: 原因は本文量＋JSON-LD（/faq/ は FAQPage JSON-LD が約58KB）、共通CSS site-r13 42.9KBは既にほぼ最小。コメント除去・CSS/JSの追加圧縮で得られるのは数KBで、表示内容を損なわずに220KB以下にするのは困難のため未着手。調査中に r397統合の副作用で17ページの `<footer>` が二重・未閉じ（/online-juku/sokei/ は重複フッター断片あり）を確認（未修正・次弾候補）。
- 禁止事項チェック: 勤務先4塾名0・旧価格0・Review/AggregateRating 0・住所電話の構造化0・在学中誤記0・「第◯弾」0。
- 変更: 32ページのtitle＋28ハブ＋7柱＋14ページの文修正、build.py（_s101_qa・llms.txt）、生成物（sitemap・llms.txt・facts.json・feed・md）、tools/s101_*.py 3本。push は未実施（承認制・Netlifyクレジット残25%）。

## 2026-12-27 Gemini Step1-19 一括改善の統合（Muse）
- Gemini 作成の SEO・MEO・AIO 改善パッケージ（Step 1〜19）を origin/main 1a6b70b5d を土台に適用し、検証のうえ本人の指示で1回 push に含める。
- 検証: ga4_r28.py 不足0・重複0、build.py --check 全パス、llms.txt 49,940 bytes（50KB未満）、禁止事項スキャン追加分は否定文のみ、料金は /pricing/ 正本どおり、支払い方法は未記載を維持。
- sitemap 3,056 URL（新規45ページ: 科目別専門ページ44＋/juku/toriaezu-juku/）。
- 未公開キュー r552〜r557 は Gemini 側の配線と競合するため今回は統合せず別途扱い。

## 2026-12-28 Gemini Step1-27 一括反映（Muse）
- Gemini 作成パッケージ（Step 1〜27）を origin/main f8016ce55 土台で適用・検証し、本人の指示で1回 push。
- 検証: ga4 不足0・重複0、build --check 全パス、sitemap 3,107 URL、llms.txt 49,940 bytes、禁止事項スキャン追加分0件。
- 主な新規: /specialty/sokei-juku/、/nijishiken/ と二次試験上位10校、/kyotsu/sokuho-2027/、共通テスト全科目の2027仕様化、主要21大学211学部の2027仕様化。
- r558・r559（wt-gemini）と r552〜r557（wt-r444）は今回含めず未公開のまま。

## 2026-12-28 Gemini Step28-39 一括反映（Muse）
- Gemini 作成の最終デプロイ用ZIP（public/ 903ファイル重ね合わせ型、スクリプトなし）を origin/main 7c91c6e72 土台で適用し、本人の指示で1回 push。
- 検証: build --check 全パス（sitemap 3,310 URL）、GA4 不足0・重複0、llms.txt 49,940 bytes、禁止事項スキャン追加分0件、新規ページに「大学二次試験の理科は対象外」の明記を確認。
- 内容: 旧帝大＋一橋・東京科学大の科類・学部×科目ロングテール42ページを含む新規203 URL、短タイトル107本刷新、無料逆転必要点シミュレーター等。
- 未公開キュー r552〜r562（各worktree）は今回含めず据え置き。

## 2026-12-28 Gemini Step28-52 適用時の競合マージ（Muse）
- 並行コミット（972aee565..7d39d4920、43ファイル）と重なる27ファイルを確認。ZIP側が旧状態に戻してしまう箇所を補正してから公開: 共通テスト5科目の無料PDF節（free-practice-pdf）を本番版に残しつつStep48のタイトル統一を適用、倫理・政経にはStep50ブリッジ節も併合、大阪公立大の公式資料節（omu-official-admissions-2027）を3ページに残置、教材ロードマップは本番版（無料PDFリンク復旧済み）を優先。
- GSC再計測（2026-12-28、対象2026-11-29〜12-26）: クリック4,917・表示243,118・CTR 2.0%・平均順位8.3。登録済みインデックスは2,680件（12/21の1,708から増加）。

## 2026-12-28 Gemini Step53-57（安全設計ZIP）公開（Muse）
- 新規25ページ（主要16都市・高CV 8ページ・費用シミュレーター）＋Step 57 GSC低CTR 30ページのタイトル/説明リライト＋ハブ追記パッチを適用。build --check 全パス（sitemap 3,408 URL）、GA4 不足0・重複0。

- 2026-12-28 21:45頃 Step71（JSON-LD強化）を公開（push 1回）。あわせて並行コミット由来の日付不整合7件（/kyotsu/eigo/ 等4ページの meta last-modified / article:modified_time を Article dateModified 2026-12-28 に統一）を修正し build --check 全パスを確認してから公開。Step71のリンクパッチは対象ページがStep58-70側のため未適用（ZIP到着待ち）。

- 2026-12-28 22:10頃 Step73（AIO特化パック）を最新本番 37c373a2f へ適用・検証し未公開キューへ積載（コミットは次行参照）: 新規 facts-core.json（27,730B）・/.well-known/llms.txt・/facts/ 公式ファクトシートを追加、主要5ページへ発見リンク、4ページから /facts/ へ文脈リンク、_headers 追加。build --check・seo_health_check 全パス、sitemap 3,409 URL。/facts/ 内と facts-core の主要ガイド表にあった未着ページ（Step58-72側）へのリンク9件は404回避のため除去し、facts-core の pageCount は実数3,409へ修正。Step58-72到着後にリンク復元が可能。

- 2026-12-28 22:55頃 Step 58〜72を一括適用（新規69ページ: Step53-68の新規55＋Step69の6＋Step72の8、Step59の汎用description 135ページ一掃、Step70の5ハブへのCollectionPage+ItemList、Step71のリンクパッチ4件を適用）。あわせてStep73で外した /facts/・facts-core のリンク9件を復元。build --check・seo_health_check 全パス、sitemap 3,478 URL。同pushでタイトル改善105件（下記コミット参照）。

- 2026-12-28 22:56 タイトル改善105件を同梱: 汎用型「○○の入試対策｜過去問・配点と攻略法」だった大学群・大学別ハブ105ページのタイトルを、大学群は「○○完全対策なら黒田塾｜○大学の配点・過去問を徹底対策」、個別大学は「○○対策なら黒田塾｜過去問・配点と攻略法」へ変更（本人の指示による）。

- 2026-12-28 23:25頃 Step76（新規12ページ）を未公開バッチ（Step58-72＋タイトル105件）の上に適用しコミット: 二次残り1か月6大学＋勉強法・逆転4記事＋高1高2/中学受験2記事。ハブ配線8件適用、Step74/75側ページへの配線2件と本文リンク4件はリンク先未着のため保留（アンカー解除＋代替の文脈リンク2件で低被リンク0を維持）。build --check・seo_health_check 全パス、sitemap 3,490 URL。Step74・75は依然未着。

- 2026-12-28 23:38頃 Step74（+16ページ）・Step75（+12ページ）を未公開バッチへ適用し、Step76で保留したリンク4件のアンカーと配線2件を復元。build --check・seo_health_check 全パス、sitemap 3,518 URL（58-72＋タイトル105件＋74＋75＋76の累計）。Step77は未着。

- 2026-12-28 23:58頃 Step77適用: aio-guides-index.json（第5のAIO層）＋新規8ページ（北大・神戸大・筑波大・横浜国立大の二次残り1か月＋塾比較4記事）＋発見リンク/配線。aio索引の参照URL52件は #organization 断片を除き全件実在を確認。build --check・seo_health_check 全パス、sitemap 3,526 URL。これで Gemini Step 58〜77＋タイトル改善105件の全バッチが検証済み・公開待ち（本番は3,409 URL）。

- 2026-12-29 00:15頃 未公開キュー r552〜r569（被リンク補完18ラウンド）を生成スクリプト再実行方式で本バッチへ統合（cherry-pickのunion解決は重複破損したため破棄し、冪等スクリプト方式に切替。5ラウンドはGemini配線と重なるリンクをスキップして完走）。追加でMARCHハブから march-heigan-senryaku へ配線しサイト全体の低被リンク（1件以下）が0件に。build --check・seo_health_check 全パス、sitemap 3,526 URL不変。本バッチ（Step58-77＋タイトル105件＋r552-r569）が公開待ちの最終形。

- 2026-12-29 00:09-00:20 本人指示で一括バッチを公開（push c6e79f2fd、ライブ sitemap 3,526 URL・新規ページ全200・MARCH新タイトル反映を確認）。IndexNow へ新規117 URL＋aio-guides-index.json＝118件を両エンドポイントへ送信（200）。

- 2026-12-29 03:40頃 Step80（新規18ページ: 高校受験ハブ/koukou-juken/創設＋3記事、中学受験3、大学受験4、地域7）を未公開キュー（r570・r571の上）へ適用。Step78/79側ページへのリンク3件はリンク先未着のためアンカー解除（78/79到着時に復元）、代替の文脈リンク1件追加。build --check・seo_health_check 全パス、sitemap 3,544 URL、低被リンク0。Step78・79は未着。

- 2026-12-29 03:52頃 Step78（+14ページ）・Step79（+10ページ）を未公開キューへ適用し、Step80で保留したリンク3件のアンカーと配線1件を復元。ga4_r28.py 実行（更新0）。build --check・seo_health_check 全パス、sitemap 3,568 URL、低被リンク0。Step81は未着。未公開キュー: r570・r571・Step78・79・80。

- 2026-12-29 04:05頃 Step82（新規32ページ: 高校受験20都道府県ガイド＋ライト層向け塾ガイド12）を未公開キューへ適用。Step81の地域ブロックページ（7件）へのリンクは未着のためアンカー解除（81到着時に復元）。ga4_r28 実行（更新0）。build --check・seo_health_check 全パス、sitemap 3,600 URL、低被リンク0。本人が「まず今のキューを公開してから進める」と決定済みで、キュー全体（r570・r571・78・79・80・82）が公開待ち。残り27県の展開は公開後に進める。

- 2026-12-29 04:15頃 Step83（高校受験 残り27県ガイド＝47都道府県コンプリート）を未公開キューへ適用。Step81の地域ブロック（8件）へのリンクは未着のためアンカー解除（81到着時に復元）。ga4_r28 実行（更新0）。build --check・seo_health_check 全パス、sitemap 3,627 URL、低被リンク0。未公開キュー: r570・r571・Step78・79・80・82・83。Step81は依然未着。

- 2026-12-29 04:35頃 AIO強化を未公開キューへ実装（本人が選択肢で「AIO強化に進む」を選択）。build.py に高校受験47都道府県＋ライト層12ページのパスリストを追加し、llms.txt（ハブポインタ＋ライト代表2本、49,825 bytesで50KB上限内）・llms-full.txt（同名2節を新設）・facts.json（新規Q&A 10問、総数1,451問）・aio-guides-index.json（2カテゴリ・63件追加、総110件）へ反映。llms.txt の50KB調整として主要大学ハブ列挙を14校＋ほかへ短縮、英検の状況別行とZenn/Qiita行を削除。build --check・seo_health_check 全パス、低被リンク0。sitemap 3,627 URL のまま。

- 2026-12-29 07:52 公開完了: 未公開キュー全体（r570〜r573・Step78〜80・82・83・85・AIO強化）を origin/main f07d00715 へ統合し 5d78d8668 として1回プッシュ。ライブ sitemap 3,639 URL を確認、新規ページ抜き取り8件すべて200、llms.txt 49,825 bytes・aio-guides-index 110件をライブ確認。IndexNow へ新規113 URL を両エンドポイントへ送信し両方200。続けて Step85 の専門12ページを aio-guides-index（122件）と llms-full 高校受験節（63ページ）へ反映し、次キューとしてコミット（全チェックパス）。Step81・Step84 は未着（県別ページ等からのブロックリンクはアンカー保留のまま公開）。

## d127（2026-12-29 JST）構造化データと画面の一致（改善サイクル1巡目）
- 点検: 3,742ページで title・description 重複0、JSON-LD 構文エラー0、canonical 不一致0。deep #134 で FAQPage の質問306問（259ページ、specialty・area・nijishiken・online-juku・tools）が画面に出ていなかった。aio #58 で /contact/ の組織定義だけ説明文が違った。aio #79 学習ガイド ItemList 538/673。deep #107 study-room の2アセットに Cache-Control なし。
- 変更（tools/d127_schema_visible.py、--check あり）: 非表示のFAQを同じ文言で </main> 直前の「あわせて多い質問」（details）に表示。/contact/ の組織定義を共通に。guides_itemlist_r31 を再実行して673件に。_headers に study-room 2件の immutable 規則を追記（netlify_prepare の出力は他の規則を消すため手で追加）。
- 監査: build --check・validate_release 通過。

## d128（2026-12-29 JST）執筆者表示・読み上げ指定・表示速度（改善サイクル2巡目）
- 変更（tools/d128_eeat_speed.py、--check あり）: 署名行のない学習ガイド72本に byline（日付は各ページの Article JSON-LD）。SpeakableSpecification のない467ページに WebPage/Article の speakable（h1）。GTM の preconnect/dns-prefetch を736ページに。growth-r20 CSS を、r20 系クラスを使っていない3,654ページから外した（.btn の規則は .r20-guide-cta 配下だけ）。
- md_link_r26 を再実行し、Markdown 版への alternate リンクを732ページに。
- 監査: build --check・validate_release 通過。

## d129（2026-12-29 JST）Article画像・閉じタグ・相談導線（改善サイクル3巡目）
- 変更（tools/d129_schema_cta.py、--check あり）: image のない Article JSON-LD 354ページに各ページの og:image。</body></html> 抜け3ページ（/online-juku/march/・/suisen/・/terms/）を閉じた。本文に公式LINEへのリンクがない4ページに相談の一文（無料・45分・返信は原則24時間以内）。/daigaku-juken/sankosho-route/level-betsu/ に画面上のパンくず。
- 監査: build --check・validate_release 通過。
- d130（2026-12-29 JST）: トップから4クリックかかっていた61ページ（大学×学部×科目と新設大学ページ）へのリンク節を /specialty/zenkoku-gakubu/ に置き、全ページ3クリック以内に（tools/d130_crawl_depth.py）。重複H2「関連ページ」（546ページ）は r566〜r570 の wave-f-related 節と重なるため触らない。
- d131（2026-12-29 JST、第1便）: 本文の短い学習ガイド10本（赤本・暗記・眠気・スランプ・やる気・英文解釈・英文法・音読・復習・過去問）に3節ずつ加筆（tools/d131_guides_data.py / d131_guides_enrich.py、FAQ節の直前、数値・統計なし）。本文は各1,300〜1,500字→2,200〜2,600字（deep #125 の基準3,000字には未達）。日付は 2026-12-29 に更新。
- d131 第2便（2026-12-29 JST）: 英単語・長文速読・英語要約・現代文記述・自由英作文・漢文句法・古文読解・古文単語・数学ケアレスミス・数学記述の10本に2節ずつ加筆。
- d131 第3便（2026-12-29 JST）: 一夜漬け・過去問の点差・共通テストの時間不足・内申点・日本史論述・ポモドーロ・浪人生活・世界史タテヨコ・小論文・集中力の10本に2節ずつ加筆（計30本）。
- d131 第4便（2026-12-29 JST）: シャドーイング・スマホ依存・数学過去問の復習・地理の統計・学部の選び方・文法問題集比較・単語帳比較・青チャートと基礎問題精講・個別指導の比較・参考書の冊数の10本に2節ずつ加筆（計40本）。
- d132（2026-12-29 JST）: 大学別「二次試験の残り1か月」ガイド17本に4週間の進め方の節（配点の数字は書かず、各大学の入試対策ページへ案内）。大学ページからガイドへのリンクがなかった7大学に1行の案内（tools/d132_niji_hub.py）。/specialty/doshisha/ の出典リンクから広告計測パラメータを除去（https に）。IndexNow 送信は api.indexnow.org・www.bing.com がこのセッションのネットワーク設定で不可（未送信）。
- d131 第5便（2026-12-29 JST）: MARCH・関関同立の併願、日東駒専・産近甲龍の対策、上智とMARCH、早慶の過去問、地方国公立の選び方、東大冠模試・勉強時間・25カ年の10本に2節ずつ加筆（計50本）。数値・配点は書かず、要項での確認を案内。
- 計測（2026-12-29、Yahoo!検索・ログアウト）: 「明治大学 対策」1〜20位に kurodaschool.jp なし。上位は塾・予備校の大手と赤本・Kei-Net・Wikibooks。
- d131 第6便（2026-12-29 JST）: 東大の合格最低点・進学選択・地方公立からの東大、英検の入試利用、倍率・全落ち・後期・浪人・推薦の判断ガイドの10本に加筆（計60本）。判断系ガイドは「黒田塾の進め方と料金」の節の直前に差し込み。
- d133（2026-12-29 JST、第1便）: MARCHの大学×科目ページ11本（明治の日本史・国語・世界史、立教の日本史・国語、中央の国語・日本史、法政の国語・日本史、青学の国語・日本史）に練習の手順の節を加筆（tools/d133_subject_data.py / d133_subject_enrich.py、ページに既にある試験時間・大問構成だけを前提に新しい数値なし）。
- d133（2026-12-29 JST、第2便）: 関関同立・上智・神戸の大学×科目ページ15本（同志社の英語・国語・日本史・世界史、立命館の英語・国語・日本史、関大の英語・国語・日本史、関学の英語・国語、上智の英語、神戸の国語・数学）に練習の手順の節を加筆。新しい数値なし。d133は計26本。
- d133（2026-12-29 JST、第3便）: 首都圏の国公立・理科大・学習院・広島の大学×科目ページ15本に練習の手順の節を加筆（東京外大の英語・世界史、お茶大の国語・数学、理科大の数学・英語、学習院の英語、都立大の英語・数学、横国の英語・数学、千葉の数学、筑波の英語、埼玉の英語、広島の数学）。「関連ガイド・無料ツール」の節の前にも差し込めるようにした。d133は計41本。
- d133（2026-12-29 JST、第4便）: 12/28に作られた型のページのうち旧帝大の地歴など15本（京大の日本史・世界史・地理、阪大の日本史・世界史・地理、名大の日本史・世界史、九大の日本史・世界史、北大の日本史・世界史、東北大の日本史・世界史、関大の世界史）に、サイト内の大学ページに書かれた形式（京大の300字論述2題・200字級論述、地歴90分、関大60分など）を前提にした練習の節と、各大学ページへのリンクを加筆。「4. 本番講評・速報枠」の節の前に差し込む。d133は計56本。/book/ の書影に320・640幅のWebPを追加（275KB→最大57KB）。
- d134（2026-12-29 JST）: 「あわせて読みたい学習ガイド」の節がない・3本未満だった学習ガイド135本に、r31と同じ選び方で関連ガイドを3〜4本入れた（tools/d134_related_fill.py。r31の全体再実行は他の作業の400本超を書き換えるため避けた）。/daigaku-juken/sankosho-route/level-betsu/ に相談導線（LINE＋/contact/）、/online-tutoring/ の説明文に無料面談の一文を追加。
- d133（2026-12-29 JST、第5便）: 型のページ15本（北大の国語・地理、九大の国語・地理、名大の国語・地理、東北大の国語、同志社の政経、関学の世界史・日本史、中央・立教・法政・青学・立命館の世界史）に、サイト内の大学ページに書かれた形式（北大国語120分、九大の学部別配点、名大国語105分、東北大文学部国語150分、同志社の選択科目75分など）を前提にした練習の節と大学ページへのリンクを加筆。d133は計71本。12/28の型のページ42本のうち30本に独自の節が入った。
- d133（2026-12-29 JST、第6便）: 型のページの残り12本（青学・立教・関大・関学・立命館の数学、青学・中央・法政・関大・関学・立教・立命館の政経）に練習の節と大学ページへのリンクを加筆。12/28の型のページ42本すべてに独自の節が入った。d133は計83本。関大の60分の記載元は /specialty/kansai/ に直した。
- 2026-12-29 JST メモ: 早慶など学部×科目ページ（Step系が12/28に作成、12/29も「AI検索向け」の節を追加中）は他の作業が進行中のため、d133の加筆対象から外した。
- d135（2026-12-29 JST）: JSON-LD の Course の courseMode ["オンライン"] を Google が受け付ける ["Online"] に置き換え（1,444ページ、本文・日付は不変。tools/d135_course_mode.py）。同じ値を書き込む add_course_schema_r24.py・r397i_generate.py・s94_schema.py の定数も "Online" に変更し、再実行で戻らないようにした。
- 2026-12-29 16:20 UTC 計測（Yahoo!、ログアウト）: 「明治大学 日本史 対策」は上位10件に kurodaschool.jp なし（上位は塾ブログ・知恵袋・学部別の対策記事）。「site:kurodaschool.jp 大学 対策」は約2,460件ヒットし、/specialty/zenkoku-gakubu/・/nijishiken/・/online-juku/ が上位。索引には入っている。
- d134 修正（2026-12-29 JST）: d134で入れた関連ガイド欄に、共通テーマのない組み合わせで空の括弧「（）」が出ていた93ページを直した（d134_related_fill.py が空の括弧を外すように変更）。d131第7便: heijitsu-2jikan-keikaku・shibou-gakubu-kaeru・shiboko-yametoke・gokaku-ari-ronin の4本に節を加筆（d131は計64本。「次に試すこと」の節の前にも差し込めるようにした）。
- d131第8便（2026-12-29 JST）: 二次直前ガイド6本（九大・北大・東北大・京大・横国・千葉）に、サイト内の大学ページに書かれた試験の形（九大文学部の4教科と時間、北大前期文系の3教科、東北大国語150分、京大文系各120分・地歴90分、横国の日程別科目、千葉の平均点基準）を前提にした直前の仕上げの節と大学ページへのリンクを加筆。d131は計70本。
- d136（2026-12-29 JST、詳細監査r32の再実行から）: Article に mainEntityOfPage がなかった51ページ（/kyotsu/ 系など）に canonical を入れた（tools/d136_article_mep.py、JSON-LDのみ）。/daigaku-juken/sankosho-route/level-betsu/ の画面のパンくず名をJSON-LDと同じ「参考書ルートの組み方」に統一（d129の定数も修正）。30字未満だったFAQ回答13ページ分を、本人の決めた範囲（大学受験の理科は基礎科目まで・高校受験は全範囲、年間一括は10か月分の額で12か月）で補足（JSON-LDと画面の両方）。/juku/ の説明文に体験授業60分3,000円を追加。監査の#155（隠しテキスト疑い2件）はCSSの display:none の誤検知、#123 は意図的な「京大英語」題名のため対応なし。
- d137（2026-12-29 JST）: 説明文が120字を超えて検索結果で切れていた13ページ（学習ガイド12本と /specialty/march/）の description を、意味と相談の一文を残して106〜116字に短縮（meta・og・twitter・JSON-LDの同一文字列をまとめて置換）。
- d138（2026-12-29 JST）: 被リンクが2本しかなかったページを内容の近いページでつないだ（tools/d138_cluster_links.py、75ページ、日付は不変）。都道府県別の高校受験47本に「近くの都道府県の高校受験」（隣接県へ3〜4本）、県独自の入試ページ5本（愛知・都立・神奈川・大阪・埼玉）と各県ページを相互リンク、高校受験の悩み別8本・共通テスト直前期7本・/juku/ の比較や相談8本を互いにリンク。/juku/ の比較ページ6本にあった、存在しない比較ページ名だけが並ぶリンクなしの「関連ページ」を外し、実在ページへのリンクに置き換えた。
- d138 第2便（2026-12-29 JST）: 残りの孤立ページ26本をつないだ。大学ページと一覧からしかリンクのなかった学部ページ18本を、地域の近い大学どうし（神奈川・東京の女子大・埼玉千葉・九州沖縄・東北・近畿四国）で相互リンク。上智とMARCHの比較・古文単語の多義語・産近甲龍・社会人の再受験・通信制高校からの国公立の各ページを、関連するガイドや大学ページからリンク。共通テスト時間配分プランナーを直前期7本からリンク。/juku/ の比較8本の並びを循環にして全ページに3本以上届くようにした。
- d131第9便（2026-12-29 JST）: 本文の短い学習ガイド15本（地方国公立の選び方・上智とMARCH・産近甲龍・日本史論述・日東駒専・地理統計・小論文・関関同立併願・学部選び・数学過去問復習・自由英作文・古文単語・世界史タテヨコ・早慶過去問・英語要約）に3つ目の節を加筆（EXTRA）。新しい数値なし、日程・費用・制度は募集要項や大学の案内で確かめるよう明記。
- d131第10便（2026-12-29 JST）: 学習ガイド15本（英語長文速読・現代文記述・過去問で届かない・MARCH併願・英単語・シャドーイング・漢文句法・参考書の冊数・東大冠模試・ポモドーロ・古文の主語・ポラリスvsネクステージ・一夜漬け・東大進学選択・東大25カ年）に3つ目の節を加筆（EXTRA）。新しい数値なし。
- d131第11便（2026-12-29 JST）: 学習ガイド14本（共テの時間不足・数学記述・東大の勉強時間・英検準1級・集中力・ケアレスミス・青チャvs基礎問・個別指導の選び方・スマホ・シス単vsターゲット・東大合格最低点・浪人の生活・地方公立から東大・内申点）に3つ目の節を加筆。新しい数値なし（合格最低点・有効期間などは公表資料・募集要項で確かめるよう明記）。
- d131第12便（2026-12-29 JST）: 二次直前ガイド5本（一橋・筑波・神戸・阪大・名大）に、サイト内の学部ページに書かれた時間割（一橋の4教科の時間、筑波の各120分、神戸の英語80分と学部別配点、阪大文学部の同日3教科、名大文学部の2日間）を前提にした仕上げの節と、記載元ページへのリンクを加筆。d131は計75本。
- d131第13便（2026-12-29 JST）: 二次直前ガイドの残り5本（熊本・金沢・広島・新潟・岡山）に、サイト内の科目ページに書かれた出題の形（熊本・新潟・岡山の英語記述、金沢・広島の数学の小問誘導）を前提にした仕上げの節とリンクを加筆。二次直前ガイド17本すべてに大学ごとの節が入った。d131は計80本。
- d139（2026-12-29 JST）: エリア別ページ85本（/area/、互いの文面が9割以上似ている）に、そのページの本文で名前を挙げている大学の /specialty/ 対策ページ（最大6校）と、その都道府県の /koukou-juken/pref-*/ へのリンクを置いた（tools/d139_area_local.py、市・区のページは所属の都道府県へ）。新しい事実は書かず、既存の記載だけを使う。エリア別ページの本文そのもの（他の作業の型）は変えていない。
- d138 第3便（2026-12-29 JST）: 都道府県別の高校受験ページのうち、同じ県の /area/ ページがある38本に、そのエリアページへのリンクを追加（d139 と合わせて県単位で相互リンク）。
- d140（2026-12-29 JST）: 共通テスト直前期で検索が増える /kyotsu/ の本文の短いページ21本（リスニング・自己採点ミス・国語の解く順番・共テ利用・リサーチ・地歴公民の復習・志望校変更・数学ⅠA/ⅡBC・後期中期・理科基礎・情報Ⅰ・後期利用・バンザイ・ボーダー・持ち物・直前3日・年末年始・当日・自己採点後・速報）に実践の節を1つずつ加筆（tools/d140_section_enrich.py / d140_section_data.py）。新しい数値なし、日程・持ち物・平均点はセンターや募集要項の発表で確かめるよう明記。
- d140 第2便（2026-12-29 JST）: 高校受験の短いページ15本（愛知マーク・不登校・都立自校作成・神奈川特色検査・高専・直前3か月・公私併願・模試判定・内申点・難関私立・大阪C問題・離島/山間部・埼玉学校選択・数英直前・定期テスト80点）と中学受験3本（過去問・国語読解・算数の苦手）に実践の節を加筆。県ごとの入試の形式は県・学校の公式の案内で確かめるよう明記。d140は計39本。
- d140 第3便（2026-12-29 JST）: 塾選び（/juku/）13本とオンライン塾（/online-juku/）6本の短いページに実践の節を加筆。黒田塾の条件は /pricing/ の記載（入塾金なし・季節講習なし・5プラン・単発添削1答案3,000円・スポット相談60分12,000円・無料相談45分）だけを使用。d140は計58本。
- d140 第4便（2026-12-29 JST）: 塾選び（/juku/）の短いページ21本に実践の節を加筆（問い合わせ前のメモ、家での過ごし方、子どもとの話し方、候補の絞り方、契約内容の確認、費用の見積もりなど）。黒田塾の条件は /pricing/ と既存ページの記載だけを使用。d140は計79本。
- d141（2026-12-29 JST）: 被リンク5本未満だった学習ガイド34本に、内容の近いページ69本から文脈リンクを追加（「この話題の学習ガイド」ブロック、tools/d141_guide_inbound.py）。監査 #75 は WARN 34本 → PASS。全体 PASS 73 / WARN 7 / FAIL 2（FAIL は r27 CRO の2件のみ）。
- d142（2026-12-29 JST）: 質問形のH2/H3がなかった学習ガイド64本で、既存FAQの質問（summary）を h3 として読める形に（見た目はインラインstyleで据え置き、FAQ本文・構造化データは不変）。heijitsu-2jikan-keikaku はH2を1本質問形に。監査 #26 WARN 64本 → PASS、全体 PASS 74 / WARN 6 / FAIL 2。
- d143（2026-12-29 JST）: SpeakableSpecification のなかった無料ツール7本と /data/kyotsu-heikinten/ に、WebApplication/Dataset を mainEntity に持つ WebPage ノード（speakable 付き）を追加。監査 #64 PASS、全体 PASS 75 / WARN 5 / FAIL 2。
- d144（2026-12-29 JST）: 大学×科目ページ153本に「{大学}の学部別ページ」ブロックを追加（大学トップ＋タイトルが同じ大学名で始まる学部ページのみ、最大14本）。旧帝・早慶・MARCH等のグループページと早慶の個別ページは対象外。d141/d144 は既存ブロックをその場で置き換える方式に修正（相互の冪等性を確認）。
- d145（2026-12-29 JST）: aio-guides-index.json の「難関国公立 二次残り1か月」カテゴリを11本→公開中の17本に同期（千葉・広島・金沢・熊本・新潟・岡山を追加、カテゴリ名も17大学に）。
- d144追補（2026-12-29 JST）: kwansei-{科目} の4ページ（日本史・政経・世界史・数学）も関西学院大学の学部別ページへリンク（接頭辞の別名を追加）。計157本。
- d146（2026-12-29 JST）: 高校受験ハブ /koukou-juken/（本文約1,900字）に、学年別の重点（表）・内申点と当日点の見方・黒田塾での1か月の進め方の3節を追加（料金と理科の範囲は /pricing/ の記載どおり）。/koukou-juken/ と /area/ の表示から内部の作業名「Step 82」を外し、見出しを「（そのほかの27県）」などに。
- d147（2026-12-29 JST）: 相談導線の定型文「原則24時間以内に返信します」を、688ページで「原則24時間以内に黒田が直接返信します」に統一（/hattatsu/ 等で既に使っている事実表現に合わせた）。監査 #74 の未明示 692件 → 4件。
- d140 第5便（2026-12-29 JST）: オンライン塾・塾選びの短いページ16本に実践の節（中2の時期別、予備校との使い分け、映像授業の後にやること、機材の確認、志望理由書の材料、中学受験の当日準備など）。d140は計92本。
- d143修正・FAQ補足（2026-12-29 JST）: 詳細監査r32の再実行（18:0x）で #132 FAIL 6件 → d143 の mainEntity が @id のない WebApplication を url で参照していたため。@id があるときだけ参照するよう直し6ページを再生成。#135 /kyotsu/seibutsu-kiso/ の保護者同席FAQ回答（29字）に、保護者だけ・LINEの文章だけでも相談できる旨を補足（画面とJSON-LDの両方）。
- d148（2026-12-29 JST）: r400 の wave-f ブロックが730ページで、ページと関係のない「東京大学 文科国語 現代文」へのリンクを「同じ大学・同じ科目の過去問の型」として出していたため、その説明とリンクを外し、見出しを「無料の診断と教材」に変更（東大国語系ページは対象外、リンク先は7ページから引き続き被リンクあり）。同じページ内の「関連ページ」H2重複（詳細監査 #124 548件）の大半も解消。
- d131 第4の節（EXTRA2、2026-12-29 JST）: 3,000字未満の学習ガイドのうち大学別対策に近い12本（日本史論述・上智とMARCH・産近甲龍・日東駒専・関関同立併願・地方国公立・小論文・地理統計・数学過去問・学部選び・世界史タテヨコ・自由英作文）に、具体例や手順表の節を追加。
- 2026-12-29 18:2x JST（UTC）: kurodaschool.jp が Netlify の月間クレジット超過で停止中（Netlify から 12/29 17:58Z に停止の通知メール、ブラウザで「Site not available」を確認）。今回の改善サイクルで本番へのpushが48回あり、その本番デプロイがクレジットを使ったと考えられる。復旧（クレジット購入など）は本人のみ可能。以後、本人の判断が出るまで push を止め、変更はローカルの d127 ブランチにコミットだけ行う。
- d131 EXTRA2 第2便（2026-12-29 JST、ローカルのみ・未push）: 学習ガイド12本（英語要約・現代文記述・古文単語・過去問の記録表・英単語・長文速読・MARCH併願・早慶過去問・シャドーイング・ポモドーロ・漢文句法・参考書の冊数）に具体例・手順表の節。
- d131 EXTRA2 第3便（2026-12-29 JST、ローカルのみ・未push）: 学習ガイド12本（東大冠模試・古文の主語・東大25カ年・英文法・一夜漬け・東大勉強時間・復習タイミング・青チャートと基礎問題精講・数学記述・共テ時間不足・集中力・ケアレスミス）に具体例・手順表の節。
- d131 EXTRA2 第4便（2026-12-29 JST、ローカルのみ・未push）: 二次直前ガイド8本（東大・京大・一橋・阪大・東北・名大・九大・北大）に「2027年度の日程から逆算する」節。日程は各 /data/{大学}-2027/（募集要項確認済みの公開データ）から転記し、出典としてリンク。東大は時間割（科目と時間）も。
- d131 EXTRA2 第5便（2026-12-29 JST、ローカルのみ・未push）: 二次直前ガイド7本（神戸・横国・千葉・筑波・広島・岡山・金沢）に「2027年度入試で、残り1か月の前に確かめること」節。日程・配点は各大学の /specialty/ ハブ（募集要項確認済み）の記載だけを転記し、ハブへリンク。
- 見直し（2026-12-29 JST、ローカルのみ）: d140 juku/juku-nashi-todai-goukaku の「月1回の面談だけ」は料金表にないプランだったため、/pricing/ にある単発添削・60分スポット相談の表現に修正（本番には18:0x公開分で旧表現が出ている。次回公開で直る）。未公開コミットは /mnt/project-files/kuroda-juku-seo/d127-unpushed.bundle に退避。
- d131 EXTRA2 第6便（2026-12-29 JST、ローカルのみ・未push）: 学習ガイド5本（英文解釈・音読・暗記カード・過去問の復習90分・スランプ）に具体例の節。
- d131 EXTRA2 第7便（2026-12-29 JST、ローカルのみ・未push）: 学習ガイド6本（スマホのルール・やる気の最低限・浪人の月次振り返り・無料面談のメモ・定期テスト2週間・平日2時間の中身）に具体例の節。
- d131 EXTRA2 第8便（2026-12-29 JST、ローカルのみ・未push）: 学習ガイド5本（赤本の順番・推薦がもらえない週・予備校か宅浪かの家族会議・地方公立から東大の週の組み方・単語帳の選び方）に具体例の節。
- d149（2026-12-29 JST、ローカルのみ・未push）: 詳細監査 #124 の残り9ページで重なっていたH2を、中身に合わせて言い分け（学習ルート3本は大学名入り、判断系ガイド5本と東大文三国語）。
- d140 第6便（2026-12-29 JST、ローカルのみ・未push）: 共通テストの科目別ページ12本（英語R・L、国語、数学ⅠA・ⅡBC、物理基礎・化学基礎・生物基礎・地学基礎、公共、物理、化学）に「本番2週間前からの仕上げ方」の表。試験時間は各ページの題名と既存記載どおり。d140は計104本。
- d140 第6便追補（ローカルのみ）: /kyotsu/seibutsu/ と /kyotsu/chigaku/ にも同じ節。計106本。
- d140 第7便（2026-12-29 JST、ローカルのみ・未push）: 学年の始まり・塾の形態のページ14本（新中1・新中3・新高1・新高2・新高3、季節講習、逆転合格、宅浪の管理、個別指導の効果、1対1と1対2、進学か浪人か、なんとなく塾、中学・高校の定期テスト）に実践の節。d140は計120本。
- d140 追補（ローカルのみ）: 学び直しハブ /manabinaoshi/（本文約1,200字）に「学び直しを始める最初の4週間」の表と関連ガイド5本へのリンク。計121本。
- d140 追補（ローカルのみ）: /online-juku/futoko-tsushin-daigaku/ にレポート・スクーリングと受験勉強を両立する1週間の例。計122本。
- d140 追補（ローカルのみ）: /juku/ の費用・独学比較3本（浪人の費用見積もり、塾代の見直し、独学か塾か）に実践の節。計125本。
- d140 第8便（2026-12-29 JST、ローカルのみ・未push）: 都府県別の高校受験ページ6本（東京・神奈川・大阪・埼玉・千葉・愛知）に令和9年度公立高校入試の主な日程表。各教育委員会の公式ページ・PDFで 12/29 に確認し、出典リンク付き（東京=都教委 2026/05/28 発表、神奈川=県 r9nyusen-nittei、大阪=r9_nittei.pdf、埼玉=2025/05/22 発表、千葉=r9nyushinittei、愛知=受検者向け案内PDF 640066）。曜日は暦で照合。47県ページの文面の類似度は約96%で、事実の加筆で差をつける狙い。d140は計131本。
- d140 第8便追補（ローカルのみ）: 県ページ6本（福岡・鹿児島・宮城・広島・茨城・静岡）にも令和9年度公立高校入試の日程表（各県教委の公式ページ・PDFで 12/29 確認、出典リンク付き、曜日は暦で照合）。計12都府県。
- d140 第8便追補2（ローカルのみ）: 岡山・北海道・長野・岐阜・三重にも令和9年度日程表（各教委の公式ページ・PDFで確認）。計17都道府県。兵庫（robots.txt で取得不可）と京都（取得失敗）は回り道せず見送り。
- d140 第8便追補3（ローカルのみ）: 栃木・熊本・大分にも令和9年度日程表（各教委の公式PDFで確認）。計20都道府県。新潟・山口・愛媛・滋賀・奈良は公式ページから日付を読み取れず見送り。
- d140 第8便追補4（ローカルのみ）: 沖縄・福島・富山・和歌山にも令和9年度日程表（各教委の公式ページ・PDFで確認）。計24都道府県。香川（PDF取得失敗）・長崎・石川は見送り。
- d140 第8便追補5（ローカルのみ）: 山形・青森にも令和9年度日程表（県教委の要項PDFで確認）。計26都道府県。
- d140 第8便追補6（ローカルのみ）: 佐賀・宮崎にも令和9年度日程表（県教委の資料で確認）。計28都道府県。高知はページ取得失敗で見送り。
- d140 第8便追補7（ローカルのみ）: 群馬・福井にも令和9年度日程表（県教委ページ・要項で確認。福井の日程表PDFは抽出が崩れたので要項本文を採用）。計30都道府県。
- d140 第8便追補8（ローカルのみ）: 秋田・島根にも令和9年度日程表（県教委の要項で確認）。計32都道府県。鳥取は日程資料が見つからず見送り。
- d140 第8便追補9（ローカルのみ）: 長崎・山口にも令和9年度日程表（県教委の実施要領・実施大綱で確認）。計34都道府県。
- d140 第8便追補10（ローカルのみ）: 滋賀・奈良にも令和9年度日程表（県教委の要項・一次選抜実施要項で確認）。計36都道府県。新潟はPDF本文が読めず見送り。
- d140 第8便追補11（ローカルのみ）: 石川にも令和9年度日程表（募集要綱で確認）。計37都道府県。香川はPDF取得失敗・新潟は本文読めずで見送り。
- d140 第8便追補12（ローカルのみ）: 山梨・岩手にも令和9年度日程表（県教委の基本事項・選抜日程ページで確認）。計39都道府県。
- 12/30 05:05 d150（ローカルのみ）: /koukou-juken/ ハブに『2027年度 公立高校入試の主な日程（都道府県別）』表（39都道府県・学力検査日と合格発表日・県別ページへリンク）。日付はd140の県別表と毎回照合。
- 12/30 05:08 d131追補（ローカルのみ）: 熊本大・新潟大の二次1か月ガイドに2027年度一般選抜の日程表（各大学の募集要項PDFで確認）。
- 12/29 20:15 d151/d152（ローカルのみ）: 日付の食い違いを解消。byline下の重複行（古い最終更新日）40件削除・末尾の最終更新31件同期（d151）、bylineのtime属性入れ替わり・構造化データdateModified・meta last-modified/article:modified_timeとの不一致809ページをそろえた（d152、新しい日付は作らず既存の最大値）。全2,974 bylineで不一致0。
- 12/30 05:18 d152拡張（ローカルのみ）: 形式の違うbyline（timeタグなし・更新日のみ・内容更新）75ページも構造化データ・metaと日付をそろえ、time datetimeを付与。
- 12/29 20:20 d140/d150（ローカルのみ）: 39県の日程表から高校受験ハブの都道府県別日程一覧（#kouritsu-nittei-2027）へ相互リンク。
- 12/29 20:23 d150追補（ローカルのみ）: 高校受験ハブのFAQに『2027年度の公立高校入試の学力検査はいつ？』（表示＋FAQPage構造化データ、回答は日程表から自動算出）。
- 12/29 20:29 d153（ローカルのみ）: /kyotsu/ のFAQに『2027年の共通テストはいつ？』（本試験1/16土・17日、追・再試験1/23土・24日、大学入試センターのr9ページで確認）。d150/d153の変更ページはdateModifiedを更新。
- 12/29 20:32 d153追補（ローカルのみ）: /university-exam/ のFAQに『2027年度の国公立二次はいつ？』（国立大学協会の入試日程ページで確認：出願1/25〜2/3、前期2/25〜、後期3/12〜、発表 前期3/6〜10・後期3/20〜24）。
- 12/30 05:35 d153追補（ローカルのみ）: /chugaku-juken/ のFAQに『2027年の都内の中学受験はいつから？』（東京都の令和9年度都内私立中学校入学者選抜実施要項で確認：出願1/10日以降・入試2/1月以降、都立中2/3検査・2/9発表）。
- 12/29 20:40 d131第11便（ローカルのみ）: 本文3,000字未満の学習ガイド10本（赤本・暗記・スランプ・過去問復習・やる気・音読・シス単vsターゲット・浪人生活・スマホ・青チャvs基礎問）に具体例の節を追加し全て3,000字超え（#125 71→61見込み）。深い点検は直前に PASS52/WARN9/FAIL1（#155既知の誤検知）。
- 12/29 20:43 d131第12便（ローカルのみ）: 学習ガイド10本（眠気・復習時期・ケアレスミス・数学記述・平日2時間・英文法・古文主語・集中力・一夜漬け・内申点）に具体例の節。
- 12/30 05:46 d131第12便仕上げ（ローカルのみ）: 上の10本も全て本文3,000字超え。学習ガイドの3,000字未満は71→51。
- 12/30 05:50 d131第13便（ローカルのみ）: 学習ガイド10本（東大地方公立・冠模試・東大勉強時間・個別指導比較・共テ時間不足・25カ年・参考書冊数・漢文句法・ポモドーロ・シャドーイング）に具体例の節。
- 12/30 05:53 d131第13便仕上げ（ローカルのみ）: 学習ガイドの本文3,000字未満を71→41に。
- 12/30 05:56 d131第14便（ローカルのみ）: 学習ガイド8本（英語要約・現代文記述・英単語・長文速読・過去問逆転・自由英作文・MARCH併願・ポラリスvsネクステ）に具体例の節。
- 12/29 21:03 d131第14便追記（ローカルのみ）: 8本に追記。学習ガイド本文3,000字未満は71→40。最終点検: deep PASS52/WARN9/FAIL1（#155既知の誤検知）、seo_aio_meo PASS75/WARN5/FAIL2（#70/#71はr27禁止のため据え置き）。未pushのコミット46件、バンドル /mnt/project-files/kuroda-juku-seo/d127-unpushed.bundle。
- 12/29 21:05 d131第14便仕上げ（ローカルのみ）: 学習ガイド本文3,000字未満は71→33（残りは主に国公立二次1か月系・東大系・私大併願系）。未pushコミット47件。
- 12/29 21:08 d131第15便（ローカルのみ）: 世界史タテヨコ・古文多義語・数学過去問復習・小論文基本の4本に2節ずつ追加（約1,900→2,400〜2,500字）。未pushコミット48件。7時間サイクルはここで締め。
- 12/30 06:12 d131第15便追補（ローカルのみ）: 学部選び・地理統計・日本史論述の3本に2節ずつ。未pushコミット49件。
- 12/31 14:34 d127（ローカルのみ）: origin/main（12/31の公開分）を取り込み。衝突63件は origin 側を採用し、d140/d131/d149/d150/d151/d152/d153 を再適用→build/validate（4027ページ）通過。未公開。
- 12/31 14:38 d154（ローカルのみ）: MEO/NAP。全4,026ページの#organization（EducationalOrganization）に telephone と contactPoint.telephone（+81-90-8473-2403）をそろえた。住所は非公開のまま。dateModifiedは動かさない。
- 12/31 14:41 d155（ローカルのみ）: MEO。地域ページ19件（尼崎・旭川・文京区・藤沢・福山・市川・川越・川崎・倉敷・久留米・松戸・盛岡・練馬区・岡崎・世田谷区・渋谷区・吹田・豊橋・四日市）に、他の地域ページと同じ形の Service（areaServed=市区＋都道府県）を追加。
- 12/31 23:44 d156（ローカルのみ）: MEO/ローカル。地域ページ74件の『〜の高校入試』節に、その県の2027年度公立高校入試の学力検査日・合格発表日（d150の確認済み日程から）と全国一覧へのリンクを追加。兵庫・香川・新潟など日程未確認の県の地域ページ（12件）は対象外。
- 12/31 14:48 d140/d150/d156追補（ローカルのみ）: 京都府の令和9年度日程（府教委の選抜要項PDFで確認：前期 統一学力検査2/18木・個別検査原則2/19金・発表3/5金14時、後期3/16火・発表3/18木14時）を追加。計40都道府県。確認日の表記を『12月29日・31日』に更新。
- 12/31 23:51 d131第16便（ローカルのみ）: 関関同立併願・日東駒専・上智MARCH・産近甲龍・地方国公立の5本に具体例の節（約1,900→3,000字前後）。※origin取り込みで学習ガイドが増え、3,000字未満は全体で約150本。
- 01/01 00:01 d128再適用/d157（ローカルのみ）: origin取り込み後の新ページの穴を埋めた。署名行（執筆者・公開日・更新日）120本、GTM preconnect 284、未使用growth CSSの読み込み除去284（d128）。Articleのimage欠け116件にog:image、日付の三重不一致2件（/learning-check/・/site-map/）をそろえた（d157）。
- 12/31 15:04 d158/d148再適用（ローカルのみ）: FAQ回答30字未満19件に既存の事実から一文追加（表示とFAQPageを同文に）。新ページ284件の『関連ページ』ブロック（無関係な東大国語リンク）をd148で『無料の診断と教材』に直し、H2重複0に。
- 01/01 00:08 d131第17便（ローカルのみ）: 共テ前後の時期のガイド6本（共テ後3パターン・国公立出願前確認・自己採点チェック・自己採点ミス・直前7日・持ち物）に、DNC r9ページ／国大協入試日程／DNC『受験上の注意』（受験票は印刷必須・顔写真付き身分証・時計の規定・机上に置けるもの）で確認した内容の節を追加。d131に料金表前への差し込み位置（PRICE）を追加。
- 01/01 00:12 d131第18便（ローカルのみ）: 出願・併願・手続きの時期のガイド6本（時計・出願ミス防止・遠方受験の宿・入学金の期限・後期/中期・私立2月直前）に、国大協入試日程とDNC『受験上の注意』で確認した日程・規定の節を追加。
- 01/01 00:14 d131第19便（ローカルのみ）: 共テ利用・繰り上げ合格・共テ後20日・出願切り替えの4本に公式日程の表と具体的な節。
- 01/01 00:18 d131第20便（ローカルのみ）: 英語長文・現代文二択・過去問復習ノート・小論文800字・計算ミスの5本に、手順と表の節（約1,200→1,650字）。
- 01/01 00:21 d131: 更新日を2026-12-31に。公開日が12/30の新ページで更新日が公開日より前になっていた3本を直した（build --check 通過）。
- 01/01 00:24 d131第21便（ローカルのみ）: 英単語・日本史世界史・漢文句法・古文30日・数学の戻り方の5本に、回し方の表と手順の節。
- 01/01 00:28 d131第22便（ローカルのみ）: いちばん短い学習ガイド6本（オンライン継続・中2冬の高校受験計画・E判定・保護者の声かけ・無料相談と体験・浪人スタート）に表と手順の節。
- 01/01 00:31 d131第23便（ローカルのみ）: 1対1計画・受験費用・2028年度年間計画・LINE予約・塾の切り替え・共テ2028の6本に手順と表。
- 01/01 00:34 MEO（ローカルのみ）: llms.txt の相談導線に電話番号と受付時間を明記（構造化データのcontactPointと同じ値）。build.py 1行。
- 01/01 00:37 d131第24便（ローカルのみ）: 登校再開・無料相談前・中学やり直し・医学部の英数・高1冬春・社会人看護の6本に表と手順。
- 01/01 00:40 d131第25便（ローカルのみ）: 成成明学・高1春・日東駒専英語・自由英作文・旧帝文系数学・中受算数の6本に手順と表。
- 01/01 00:43 d131第26便（ローカルのみ）: 春休み・産近甲龍・歴史論述・受験料と併願数・共テ利用・私立併願の順番・仮面浪人・速読・総合型面接の9本に手順と表。
- 01/01 00:46 d131第27便（ローカルのみ）: 高卒認定・志望理由書2本・英文法2本・数学記述・網羅系・課外活動・国公立か私立かの9本に表と手順。
- 01/01 00:50 d131第28便（ローカルのみ）: 世界史・日本史の通史・定期テスト・指定校・5S・和文英訳・通信制・社会人文系・宅浪・英検2級の10本に表と手順。
- 01/01 00:53 d131第29便（ローカルのみ）: 現代文記述・古文・漢文14日・小論文・文理選択・証明・国公立推薦・情報Ⅰトレース・文章題・早慶とMARCHの10本に手順と表。
- 01/01 00:57 d159（ローカルのみ）: Course の offers に価格が欠けていた教材サンプル9ページに price 20000・JPY を追加（ほかの1,400ページと同じ値）。
- 01/01 01:00 d131第30便（ローカルのみ）: 女子大・英検準1級・地理統計・MARCHと関関同立・過去問10年・中学内申・シャドーイング・過去問で届かない・現代文二択・定期テスト直前の10本に手順と表。
- 01/01 01:04 d131第31便（ローカルのみ）: 2028年度スタートの連載10本（社会人・日東駒専・通信制・地方国公立・産近甲龍・旧帝・関関同立・理科基礎・新高1・総合型）にページ固有の手順と表。
- 01/01 01:07 d131第32便（ローカルのみ）: 2028年度連載の残り（共テ情報・数学・国語・社会・英語、浪人、医学部、早慶、MARCH、東大）と年間費用の11本に固有の手順と表。これでd131の対象は200本。
- 01/01 01:10 d160（ローカルのみ）: 国公立21大学のトップページ（静岡・岐阜・熊本・横浜市立・山形・茨城・信州・新潟・群馬・三重・京都府立・徳島・鹿児島・埼玉・兵庫県立・山口・愛媛・琉球・お茶の水・奈良女子・滋賀）に、国大協の2027年度日程表（12/31確認）を追加。個別日程は各大学の要項で確かめる旨を明記。
- 01/01 01:16 （ローカルのみ）d131をオンライン塾ページにも使えるよう拡張し、本文の短い6ページに手順と表。d161: 画面の『最終更新』が meta last-modified より古かった286ページを、meta の日付にそろえた（d131のbumpにも同じ置き換えを追加）。
- 01/01 01:22 d131第34便（ローカルのみ）: オンライン塾ページ10本（新中2・大手予備校・映像授業・自宅の集中・LINE質問・部活両立・高1高2の東大・カメラオフ・新高2・総合型小論文）に手順と表。
- 01/01 01:27 d131第35便（ローカルのみ）: 高校受験6本（離島・高専・直前の数英・3か月逆転・埼玉の学校選択・愛知マークシート。埼玉と愛知は県の2027年度日程と県別ページへのリンク）と中学受験3本（過去問・国語読解・算数）に手順と表。
- 01/01 01:31 d131第36便（ローカルのみ）: 高校受験3本・オンライン塾6本（併願優遇・難関私立・新中1・定期テスト80点・機器・季節講習・逆転・中受直前［都の2027年日程］・新高1）に手順と表。
- 01/01 01:34 d131第37便（ローカルのみ）: 大学受験の年間スケジュール2027（DNC・国大協の日程表）、宅浪管理、内申・新中3、個別指導の使い方、機器準備、不登校の高校受験、進学か浪人か（国公立の手続き締切）など10本。
- 01/01 01:37 d131第38便（ローカルのみ）: 共通テスト直前の12ページ（志望校変更・国語の順番・自己採点・共テ利用・社会の過去問・数学ⅡBC選択・リサーチ・後期中期・リスニング・情報Ⅰ・数学ⅠA配分・私立後期利用）に、DNC・国大協の日程と記録表・手順。
- 01/01 01:40 d131第39便（ローカルのみ）: 二次試験の旧帝・一橋・東京科学など8大学ページに国大協の2027年度日程と最後の流れ、後期中期・共テ失敗からの逆転・追試験・年末年始（1/1〜本番の割り振り）・自己採点後の5本に公式日程と手順。
- 01/01 01:43 d131第40便（ローカルのみ）: 塾選びのページ12本（都道府県別・新学年の切り替え・家庭教師の相場・地図の口コミの見方・学習管理・添削・宿題・中3春・塾なし東大・通塾時間・春期講習・新高3）に手順と表。
- 01/01 01:47 d131第41便（ローカルのみ）: 塾選びのページ14本（成績平均層・集団と個別・どこがいい・中高一貫・塾の意味・家庭教師比較・開始時期・総合型の塾・実績の見方・カメラオフ・眠れない夜［相談先を明記］・塾で何をする・大手と個人・講師交代）に表と手順。
- 01/01 01:50 d131第42便（ローカルのみ）: 塾選びのページ16本（入学前英語・順位がつらい・機器・行きたくない・講師固定・共働き・月額・保護者の準備・志望校が決まらない・添削だけ・休む連絡・兄弟の費用・比較シート・勉強習慣・ながら防止・体験チェック）に表と手順。
- 01/01 01:53 d131第43便（ローカルのみ）: 塾選びのページ12本（春休み・E判定・不合格の翌日・地方進学校・乗り換え・成績が上がらない・何から・スマホ・睡眠・問い合わせ・初めての塾・必要か迷う）に表と手順。他塾の比較ページ（河合塾・鉄緑会・東進・駿台）は相手の事実を確かめられないため手を付けていない。
- 01/01 01:57 d131第44便（ローカルのみ）: 塾選びのページ14本（高2冬・家庭教師・個人塾と大手・無料体験・初めての高校生・転塾・春の退会・新高2・高校受験の塾・学習管理型・部活・手軽なオンライン・契約書）に表と手順。他塾の名前を出す比較ページと、相場の数字を載せたページには手を付けていない。
- 01/01 02:01 d131第45便（ローカルのみ）: 共通テスト直前の6ガイド（自己採点の流れ・出願の3つの型・採点の記録表・1/9〜1/15の7日間［曜日はPythonで確認］・前日の持ち物の順番・出願期間の動き方）に2本目の節。
- 01/01 02:03 d131第46便（ローカルのみ）: 二次1か月ガイドのうち2027年度日程が無かった4大学（岡山・広島・金沢・筑波）に国大協の日程と最後の流れ。
- 01/01 02:07 d131第47便（ローカルのみ）: 無料ツール6ページ（得点差・逆算・併願日程・時間配分・切り替え診断・スコアカード）に計算の例や日程と、結果の使い方の節。d131 に section の外にある FAQ 見出しの差し込み位置を追加。
- 01/01 02:13 d131第48便（ローカルのみ）: 無料ツール3本（傾斜換算・勉強時間・二次逆転の計算例）、保護者チェックリスト（2027年1〜3月の家庭の予定表）、映像授業との比較、学び直しハブ、共テ当日・直前3日・持ち物（DNCの決まり）、新小6、内申の上げ方の11ページに加筆。d131 は見出しだけの節の中に差し込まず、その節の手前に置くよう修正。
- 01/01 02:16 d131第49便（ローカルのみ）: 本文がいちばん短い学習ガイド12本に2本目の節（つまずきと直し方、確かめる質問、2027年度の参考日程など）。
- 01/01 02:22 d131第50便（ローカルのみ）: 学習ガイド12本（過去問・速読・併願・活動記録・国公立か私立か・社会人・予算・小論文・志望理由書・通信制）にもう一節。
- 01/01 02:25 d131第51便（ローカルのみ）: 学習ガイド12本（無料相談のよくある質問・評定・テストの直し・英文法・漢文・現代文の時間・参考書の順番・英検2級・定期テスト・計算の見直し・日本史・小論文の字数配分）にもう一節。
- 01/01 02:28 d162（ローカルのみ）: 地域ページ84本の『このページで挙げた大学』の節に、そこで挙げた国公立大学の2027年度一般選抜の主な日程（国大協、12/31確認）を一文で追加。私立と独自日程の国際教養大学は除外。
- 01/01 02:31 d131第52便（ローカルのみ）: 学習ガイド12本（塾を決めた後・部分点・条件分岐のトレース例・シャドーイング教材・証明の根拠・世界史のヨコ表・早慶とMARCH・文理の話し合い・共テ利用の時期・文章題の例［計算はPythonで確認］・地理統計・英語長文）にもう一節。
- 01/01 02:34 d131第53便（ローカルのみ）: 学習ガイド12本（現代文2週間・MARCHと関関同立・5S・高1平日・現代文記述の見直し・和文英訳の例・保護者からのLINE例文・宅浪の時間割・女子大・古文20分・後期中期の判断・春休みの失敗）にもう一節。
- 01/01 02:37 d131第54便（ローカルのみ）: 学習ガイド12本（共テ利用の出願手順・中学の授業の受け方・記録の付け方・高3の流れ・解き直しの予定・最初の定期テスト・論述・校内選考・英作文の表現・志望理由書のスケジュール・文系数学の分野表・準1級語彙）にもう一節。
- 01/01 02:41 d131第55便（ローカルのみ）: 学習ガイド12本（産近甲龍の過去問の順番・面接の練習・仮面浪人の話し合い・高認と受験の重なり・相談の前日・成成明学の英語・医学部の過去問・社会人看護の小論文・古文30日・日東駒専の文法・数学の戻り学習・学習再開後の目標）にもう一節。
- 01/01 02:44 d131第56便（ローカルのみ）: 学習ガイド12本（漢文の重要漢字・宿の選び方・費用の月別・歴史の確かめ方・延納と返還の確認項目・時計の準備・単語帳の選び方・私立試験の前日・出願前日の見直し・通信制の手続き・産近甲龍の英語・関関同立の高3夏）にもう一節。
- 01/01 02:47 d131第57便（ローカルのみ）: 無料ツール6本・塾選び3本・中学受験3本・オンライン塾3本の計16ページにもう一節（結果の使い方、保護者の役割、線分図と面積図など）。
- 01/01 02:50 d131第58便（ローカルのみ）: 塾選び・オンライン塾・共テ・ツールの14ページにもう一節。
- 01/01 02:53 d131第59便（ローカルのみ）: 塾選び14本と共テ2本の計16ページにもう一節。
- 01/01 02:56 d131第60便（ローカルのみ）: 塾選び13本と共テ数学ⅡBCの計14ページにもう一節。
- 01/01 03:00 d131第61便（ローカルのみ）: 同じページ内で内容が重なっていた自分の節5つ（推薦・定期テスト・転塾・成績普通・初めての中学生）を別の話題に差し替え、塾選び・高校受験・共テの15ページにもう一節。
- 01/01 03:04 d131第62便（ローカルのみ）: 部活両立ページの重複表を差し替え、共テ・塾選び・オンライン塾の12ページにもう一節。
- 01/01 03:07 d131第63便（ローカルのみ）: 3,000字に届かない学習ガイドのうち短い14本に3つ目の節。
- 01/01 03:11 d131第64便（ローカルのみ）: 短い学習ガイド15本に3つ目の節。
- 01/01 03:14 d131第65便（ローカルのみ）: 短い学習ガイド16本に3つ目の節。
- 01/01 03:17 d131第66便（ローカルのみ）: 短い学習ガイド12本に3つ目の節。
- 01/01 03:20 d131第67便（ローカルのみ）: 短い学習ガイド8本に3つ目の節。
- 01/01 03:25 llms.txt（ローカルのみ）: AI向け問答のうち、質問と答えの1文目が合っていなかった3問（追試験・情報Iプログラミング・個別と集団の違い）を直した。llms.txtは上限50,000バイトに対し約49,900バイトで余裕がほぼない点に注意。
- 01/01 03:28 d131第68便（ローカルのみ）: 保護者チェックリスト・映像授業比較・塾代（中学生・高校生）・中学受験・体験授業・無料相談・新中1・新学年の9ページに節を追加（相場の金額は書かず、各塾の料金表で確かめる形）。
- 01/01 03:32 d131第69便（ローカルのみ）: 二次試験の大学別ページ残り17校（東大・京大・千葉・筑波・横国・都立・大阪公立など）に、国立大学協会で確かめた2027年度の出願期間・前期日程・合格発表と直前の進め方を追加。これで二次試験の大学別ページ25校すべてに日程の節。
- 01/01 03:35 d131第70便（ローカルのみ）: 塾選び・オンライン塾・高校受験（大阪C問題・神奈川特色検査）・共テ（自己採点後1週間・公共）・費用ツール2本の13ページに節を追加。
- 01/01 03:39 d160（ローカルのみ）: 国立31校（東大・東京学芸・電通・農工・海洋・弘前・秋田・宇都宮・富山・香川・高知・佐賀・宮崎ほか）と公立43校の大学トップ74ページに、国立大学協会で確かめた2027年度一般選抜の主な日程の表を追加（計95校）。FAQ見出しが section#faq でないページにも入るよう位置探しを足した。
- 01/01 03:42 d160・d162（ローカルのみ）: 日程の表と地域ページの段落に「後期日程を行わない大学・学部もある」を明記（東大など後期のない大学で誤解を招かないように）。
- 01/01 03:45 d131第71便（ローカルのみ）: ツール・共テ情報Ⅰ・塾選び・オンライン塾・高校受験の10ページに節を追加。
- 01/01 03:48 d131（ローカルのみ）: 既存の節と内容が重なっていた自分の節4つ（内申点ページの2週間計画・答案返却、独学東大の月1チェック表、英検準1級の両立）を別の話題に差し替え。
- 01/01 03:52 d131第72便（ローカルのみ）: 塾選びの12ページに節を追加。
- 01/01 03:56 d131第73便（ローカルのみ）: 共テ（リスニング・本番の過ごし方・理科基礎・ボーダー）・オンライン塾・浪人費用・高校受験の12ページに節（大学の専門理科のページには足していない）。
- 12/31 18:59 d163（ローカルのみ）: 全3,947ページの組織JSON-LDで、毎日0:00〜23:59の受付時間の説明が「LINE・相談文・電話」となっていたのを、24時間はLINE・相談文、電話は月〜金10:00〜21:00・土10:00〜18:00・日曜休みと明記（トップのcontactPointと本文の表記に合わせた。MEOの営業時間の食い違い対策）。日付は変えていない。
- 12/31 19:00 点検メモ: 早稲田の文学部・商学部ページ（specialty/waseda-bungaku・waseda-shogaku）に「第2次が3月24日（火）」とあるが、2027年3月24日は水曜。日付か曜日のどちらかが誤り（別セッションのページなので触っていない）。
- 01/01 04:03 d131第74便（ローカルのみ）: 中学受験3本・高校受験7本の10ページに節を追加。
- 12/31 19:06 d131第75便（ローカルのみ）: 二次試験の入口ページ（/nijishiken/）に、共通テストから国公立二次までの2027年度の日程表を追加。
- 01/01 04:09 d131第76便・d160（ローカルのみ）: 国公立2次対策・併願戦略・本番の過ごし方・合格から入学手続きの4つの入口ページと、旧帝大のまとめページに2027年度の日程表を追加。
- 12/31 19:12 facts.json・llms-full.txt（ローカルのみ）: 引用用の一問一答に「2027年度の国公立大学の出願期間と前期日程」を追加（国立大学協会で確認した日付、出典は/nijishiken/）。llms.txt は変えていない。
- 01/01 04:18 d140/d150/d156（ローカルのみ）: 新潟県（県教委「令和9年度以降の選抜日程について」）と愛媛県（県教委「学力検査等の期日及び合格者の発表の日」）の2027年度公立高校入試日程を、県別ページ・高校受験ハブの一覧・地域ページに追加（一覧は42都道府県に）。兵庫県は教委PDFが取得できず報道のみ、徳島県はPDFの表の読み取りがあいまい、香川・鳥取・高知は公式の日程を読めなかったため未追加。
- 01/01 04:20 d140/d150/d156（ローカルのみ）: 徳島県の2027年度公立高校入試日程（県教委の生徒募集選抜要項の本文で確認）を追加。一覧は43都道府県に。
- 01/01 04:23 d140/d150/d156（ローカルのみ）: 鳥取県の2027年度公立高校入試日程（県教委の令和9年度入学者選抜方針で確認）を追加。一覧は44都道府県に。残りは兵庫・香川・高知。
- 01/01 04:26 facts.json・llms-full.txt（ローカルのみ）: 一問一答に「2027年度の公立高校入試の学力検査はいつ」を追加（確かめた44都道府県の範囲として、最も早い・遅い日と発表日の幅、出典は高校受験ハブの一覧）。
- 01/01 04:29 d131第77便（ローカルのみ）: 共テ直後の2027年ガイド3本（共テ後どうする・自己採点チェック・国公立出願チェック）に節を追加。
- 01/01 04:32 d131第78便（ローカルのみ）: 短い学習ガイド7本に節を追加。
- 01/01 04:35 d131第79便（ローカルのみ）: 短い学習ガイド10本に4つ目の節。
- 01/01 04:39 d131第80便（ローカルのみ）: 短い学習ガイド14本に4つ目の節。
- 01/01 04:45 d131第81便（ローカルのみ）: 無料ツール4本・塾選び4本・オンライン塾2本の10ページに節を追加。
- 01/01 04:50 d131第82便（ローカルのみ）: 塾選び7本・ツール1本の8ページに節を追加。
- 01/01 04:53 d131第83便（ローカルのみ）: 塾選び9本・オンライン塾1本の10ページに節を追加。
- 12/31 19:57 日付の扱い（ローカルのみ）: 日本時間で1月1日になったため、今夜確かめた4県（新潟・愛媛・徳島・鳥取）の確認日を「2027年1月1日」に、都道府県一覧の時点も1月1日に。d131 の TODAY も 2027-01-01 に変更（以後の更新日は1月1日）。
- 01/01 05:01 修正（ローカルのみ）: /data/keio-2027/ の「出願登録と入学検定料の支払いは12月24日17:00〜1月18日10:00」の時刻が逆だったのを、慶應義塾大学の2027年度一般選抜要項どおり「12月24日（木）10:00〜1月18日（月）17:00」に直した（本文とFAQの構造化データ、元データの s88 も）。
- 12/31 20:02 確認: 早稲田大学2027年度入試要項（admission.waseda.jp/youkou/waseda-2027.pdf）では文学部・商学部の第2次振込締切は「3月24日（水）」。specialty/waseda-bungaku・waseda-shogaku の「（火）」は誤り（別セッションのページなので未修正）。
- 01/01 05:05 d131第84便（ローカルのみ）: 共テ（数学ⅠAの時間配分・後期利用・国語の大問順）と高校受験（埼玉の学校選択・愛知のマークシート）の5ページに節を追加。
- 01/01 05:08 d131第85便（ローカルのみ）: 共テ直前4ページ（追試験・直前3日・当日・年末年始）と2028年共テ科目別ガイド5本の9ページに節を追加。
- 01/01 05:11 d131第86便（ローカルのみ）: オンライン塾の8ページに節を追加（高校受験ページから都道府県別の日程一覧へリンク）。
- 01/01 05:15 d131第87便（ローカルのみ）: 短い学習ガイド11本に5つ目の節。
- 01/01 05:19 d131第88便（ローカルのみ）: 都立中高一貫校の2027年度日程（東京都教育委員会の実施要綱で確認：適性検査2月3日（水）、発表2月9日（火）、特別枠2月1日・2日）を、適性検査ページと公立中高一貫の学習ガイドに追加。d131 に「〜についてよくある質問」見出しの前に入れる位置探しを追加。
- 01/01 05:22 d131第89便（ローカルのみ）: 神奈川県立中等教育学校・千葉県立中学校・埼玉県立伊奈学園中学校の2027年度日程（各県教委の発表で確認）を、適性検査ページと公立中高一貫の学習ガイドに表で追加。
- 12/31 20:24 d131第90便（ローカルのみ）: 中学受験の入口ページ（/chugaku-juken/）にも、都立・首都圏県立の中高一貫校の2027年度日程の表を追加。
- 01/01 05:27 facts.json・llms-full.txt（ローカルのみ）: 一問一答に「2027年度の都立中高一貫校の適性検査はいつ」を追加（東京都教委の実施要綱で確認、出典は適性検査ページ）。
- 01/01 05:30 d131第91便（ローカルのみ）: 愛知県立附属中学校の2027年度日程（県教委の発表で確認：1次1月9日（土）、2次1月16日（土）、発表1月22日（金））を適性検査の2ページに追加。大阪府立中学校は日程の資料を読めず見送り。
- 12/31 20:33 d165（ローカルのみ）: 東京・神奈川・千葉・埼玉・愛知の地域ページ23本に、その都県の公立中高一貫校の2027年度の検査日と発表日を一文で追加し、適性検査ページへリンク（MEO・地域の検索向け）。
- 12/31 20:36 d131第92便・d165（ローカルのみ）: 広島県立（広島・三次）と福岡県立の中学校の2027年度日程を各県教委の資料で確かめ、適性検査の2ページと広島・福山・福岡・北九州・久留米の地域ページに追加（d165は計28ページ）。
- 12/31 20:44 d167（ローカルのみ）: 1,245ページで <footer> の末尾に入り込んでいた本文の節（r400 wave-f「無料の診断と教材」・r398/r399/r57x の関連リンク節）を、文言と順番を変えずに </main> の直前へ移した。これでAI向けMarkdown版にも載る（地域ページのmd見出し不一致16件の原因）。節がdivの中にある26ページは対象外のまま。main内のH2重複は0件。
- 01/01 05:46 d167補足（ローカルのみ）: 残り26ページ（フッター内のdivの中に節があったもの）も同じく main の末尾へ移した。フッター内の section は0件に。
- 12/31 20:50 構造修正（ローカルのみ）: 73ページで </main> と <footer> の間に出ていた関連ガイドの節（r31 related-guides / hub-guides、for-parents の s78 hub）を </main> の直前へ移した（文言・順番は変えず）。main の外に本文の節が残るページは0件。
- 12/31 20:53 d131第92便改・d165（ローカルのみ）: 大阪府立中学校（咲くやこの花・水都国際・富田林）の2027年度日程（府教委の実施要項で確認：適性検査等1月23日（土）、発表1月31日（日））を適性検査の2ページと大阪・堺・吹田の地域ページに追加。
- 01/01 05:55 facts.json（ローカルのみ）: 一問一答「2027年度の公立中高一貫校の検査日は、都府県ごとにいつ」を追加（東京・神奈川・千葉・埼玉・愛知・大阪・広島・福岡、各教委で確認済みの日付のみ）。
- 01/01 06:04 d131・d165・facts（ローカルのみ）: 横浜市立横浜サイエンスフロンティア高校附属中学校の2027年度日程（横浜市教委の要項で確認：適性検査2月3日（水）、発表2月10日（水））を首都圏の中高一貫校の表、横浜・川崎など神奈川の地域ページ3本、一問一答2問に追加。南高校附属中は要項を読めず見送り。
- 12/31 21:11 d131・d165・facts（ローカルのみ）: 横浜市立南高校附属中学校の2027年度日程（横浜市教委の要項で確認：適性検査2月3日（水）、発表2月10日（水）午前10時）を追加。
- 01/01 06:14 d165（ローカルのみ）: 仙台の地域ページに仙台市立仙台青陵中等教育学校の2027年度日程（仙台市教委の発表で確認：検査1月9日（土）、発表1月15日（金）午後4時）。文末を「ほかの地域の日程は」に統一（35ページ）。さいたま市立・札幌市立は要項を正しく読めず見送り。
- 01/01 06:15 訂正: 直前の d165 の対象は32ページ（35ではない）。
- 01/01 06:18 d131・d165・facts（ローカルのみ）: 静岡県立高校中等部（県教委の実施日程：総合適性検査・作文1月9日（土）、面接1月10日（日）、発表1月20日（水））と京都市立西京高校附属中（市教委の広報資料：検査・面接1月16日（土）、発表1月20日（水））を、適性検査ページの表、静岡・浜松・京都の地域ページ、一問一答に追加。
- 01/01 06:21 d131・d165・facts（ローカルのみ）: 岡山県立中学校・中等教育学校（県教委の実施大要：適性検査・面接1月9日（土）、1月22日（金）までに結果通知）を表、岡山・倉敷の地域ページ、一問一答に追加。熊本県立は資料の文字を読めず見送り。
- 12/31 21:24 d131・d165・facts（ローカルのみ）: 茨城県立（県教委：検査1月9日（土）、発表1月21日（木））・栃木県立（県教委：検査1月9日（土）、発表1月14日（木））の中学校・中等教育学校を、表（見出しを「各府県の公立中高一貫校の日程」に）、茨城・つくば・宇都宮の地域ページ、一問一答に追加。地域ページは計40本。
- 01/01 06:27 d131・d165・facts（ローカルのみ）: 群馬県立中等（県教委：本検査1月23日（土）、発表2月3日（水））、滋賀県立中（県教委：検査1月9日（土）、発表1月20日（水）午後3時）、長崎県立中（県教委：検査1月10日（日）、1月18日（月）までに通知）を追加。地域ページ計44本。
- 01/01 06:31 d131・d165・facts（ローカルのみ）: 愛媛県立中等（県教委：適性検査等1月9日（土）、発表1月15日（金））、佐賀県立中（県教委：適性検査等1月16日（土）、発表1月27日（水））を追加。石川（金沢錦丘）は要項の文字を読めず見送り。地域ページ計46本。
- 01/01 06:34 d131・d165・facts（ローカルのみ）: 宮崎県立3校（五ヶ瀬中等・宮崎西附属・都城泉ヶ丘附属）の入学者選抜検査1月9日（土）（県教委の発表で確認、発表日は記載なしのため「要綱で確認」）を追加。和歌山・徳島は資料が見つからず見送り。地域ページ計47本。
- 01/01 06:37 d131・d165・facts（ローカルのみ）: 福島県立中（安積・会津学鳳・ふたば未来学園。県教委の実施要綱：適性検査・面接1月9日（土）、発表1月19日（火）午後4時から）を追加。山口・鹿児島は資料を読めず見送り。地域ページ計49本、中高一貫校の日程は計22都府県・市。
- 01/01 06:39 補足: 直前の福島県立中の行は、その時点では反映に失敗していた。いま反映済み（表・福島/郡山の地域ページ・一問一答）。
- 01/01 06:45 d131・d165・facts（ローカルのみ）: 秋田県立中（県教委の実施要項：検査は2026年12月19日実施済み、選抜結果通知書の郵送1月6日（水））、奈良県立国際中（県教委：適性検査1月30日（土）・31日（日）、発表2月4日（木））を追加。新潟は12月に実施・通知済みのため見送り。中高一貫校の日程は計24都府県・市、地域ページ51本。
- 01/01 18:01 （ローカルのみ）: サーバーエラー対応スレッドの404転送16件（32行）を public/_redirects に追記。転送元にページ・既存転送なし、転送先は実在・転送なし・noindexなしを d127 上で確認。build --check・validate 通過。公開は本人の確認待ち。
- 01/01 18:18 （ローカルのみ）: 作業環境の入れ替えのあと、d127 をバンドルから復元し、origin/main（843a9e6、夜のあいだの別作業23件）をマージ。食い違い459ファイル（public のみ）は origin 側を取り、d128〜d167 の各ツールで手元の変更を載せ直した。build.py の NAMING_NOTE 変更（origin側）にページ内の組織説明を合わせ、origin 単体で出ていた build --check のずれ3,736件を解消。残る29件は origin にもとからあるもの。404転送16件を _redirects に再追記。validate 通過。公開は本人の確認待ち。
