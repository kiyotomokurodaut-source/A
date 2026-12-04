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

# 第25弾（2026-11-29 08:16〜・Pickle）

依頼（黒田さん）: 第24弾の申し送り（`/specialty/kobe/` の要項ベース化）と、総合型・推薦×一般の両立導線、AIO 70問化。
**Netlifyのクレジット75%通知とデプロイ連発を受け、作業と全検査をローカルで完了し、pushは保留**（ローカルmainへコミットまで）。

## 1. 実測（作業前・web_search）
- `神戸大学 オンライン 個別指導`: 神大研オンライン（個別指導80分 月4回30,250円・自習コンサル22,000円）、じゅけラボ（18,480円＋AI家庭教師2,180円）、河合塾の神大文系オンライン講師個別、イールート、まんてん個別、トライ。**当サイト0件**。
- `東北大学 オンライン 個別指導`: 真友ゼミ仙台校、とんぺい学習会（東北大生・32,780円〜）、じゅけラボ、WAM、STRIX、東北大の進学相談会。**当サイト0件**。
- `国公立 二次試験 記述 添削 オンライン`: 人見読解塾、マナリンク（現代文24,000円）、読解ラボ東京（80分7,920円）、ココナラ等に加え、**`/specialty/nijishiken/` が4件目に返る**（第23弾までは0件）。記述の受け皿は効き始めている。
- `総合型選抜 一般選抜 両立 塾 共通テスト`: AOI（月22,000円）、アガルート、アオマル、KOSSUN、FAST-UP（月59,800円・W対策）、ProofPath、ココミット。**両立の受け皿ページは当サイトになく0件**。

## 2. `/specialty/kobe/` の作り直し（2027年度 入学者選抜要項の一次情報）
- 一次情報: 令和9年度 入学者選抜要項（webパンフレットのPDF＝`web-pamphlet.jp/kobe-u/2027a/book.pdf` 96頁を取得し、配点表31〜37頁を画像で確認）＋「入試の種類と入学定員（募集人員）」＋「入試日程（令和9年度入試）」。
- 募集人員: 前期 **11学部・16募集単位で計1,922人**、後期 **計412人**（文学部77/20、グローバル文化95/35、発達コミュニティ54/10、環境共生 文科系23・理科系30／文科系8・理科系9、子ども教育39/11、法学部117/60、経済学部220（数学30・英数30・総合160）/—、経営学部220/—、理学部113/35、医学部 医学科93・医療創成工25・保健学科121/13、工学部324/119、システム情報110/20、農学部116/32、海洋政策 理系115・文系30／理系40）。
- 配点（文系5学部）: 文学部 前期450+350=800／後期400+400=800、グローバル文化 400+400=800、発達コミュニティ 425+425=850／425+225=650、環境共生文科系 500+500=1,000／400+300=700、子ども教育 425+425=850、法学部 475+375=850／500+250=750、経済学部 450+450=900、経営学部 400+375=775。
- 科目別: 文学部150/75/125、グローバル文化160/80/160、法学部150/75/150、経済 総合150/150/150・英数—/225/225・数学—/450/—、経営125/125/125。試験時間は国語100分（経営80分）、数学（文系）80分、英語80分、理科1科目60分・2科目120分、小論文2時間200点／2時間30分250点。
- 日程: 共通テスト1/16・17、出願1/25〜2/3、前期2/25（医学科・医療創成工・保健看護は26日面接）、前期合格3/10・手続3/15、後期3/12・合格3/23・手続3/27、欠員補充3/28〜31。2段階選抜は前期約4.5倍（医学科約3倍・医療創成工約5倍・保健約6倍・海洋政策約5倍）、後期約10倍。
- 経済学部3選抜の併願関係（英数→数学選抜、総合→英数・数学選抜も判定）、経営学部の共通テスト優先・個別優先 各約30%も要項どおり記載。
- 構成: 本文 H2 10本・表11枚・FAQ8問＋FAQPage・LINE CTA 3か所（ヘッダー／表内／中間・固定バー）。**合格実績FAQは既存文言をそのまま維持**。
- 開始時刻・昼休みは学生募集要項（令和8年12月上旬公表予定）に載るため書かず、「12月上旬の公表後に確認」と明記。

## 3. 新設 `/study-guides/sogogata-ippan-ryoritsu/`（総合型・推薦と一般選抜の両立）
- 一次情報: 文部科学省「令和9年度大学入学者選抜実施要項」（総合型 出願9/1以降・発表11/1以降、推薦 11/1以降・12/1以降（一般の10日前まで）、共通テスト1/16・17、個別2/1〜3/25）と、国立大学協会「国立大学の2027年度入学者選抜についての実施要領」（一般選抜は前期・後期で計2校、総合型合格＋入学手続完了で前期・後期の合格者となれない、2/17までに入学辞退届がなければ同様、推薦も2/17手続）。
- 構成: H2 8本・表7枚・FAQ8問＋FAQPage、月別配分表（4〜6／7〜8／9〜10／11〜12／1〜3）、併願3型、共通練習4組（小論文↔国語記述、志望理由書↔面接ほか）、入口3つ（LINE無料／単発3,000円／スポット12,000円）。
- 神戸大の総合型が学部で時期に開きがあること（発達コミュニティは9/1〜9/7出願・11/26合格、他は9月〜1月出願・2月合格）を要項から例示。
- 被リンク15本（sogogata・suisen・shoronbun-kakikata・kokkouritsu・kou1-kou2・kyotsu-test・nijishiken・university-study-plan・kobe・site-map・/study-guides/＋r31が選んだ出願系4本）。

## 4. 既存ページの両立導線
- `/specialty/sogogata/`・`/specialty/suisen/` に「両立」節（専願/併願・共通テストの有無・入学手続の期日＋国公立ルール）と目次項目を追加。
- `/study-guides/shoronbun-kakikata/` に「小論文と一般入試の記述は同じ練習で回せる」節を追加。
- `tools/related_links_r31.py` を実行（クラスタ11ページ、ハブ1ページ。新設ガイドの記事末4本は出願系が選ばれた）。
- `tools/r47_links.py` 新設（5ページ＋一覧カード＋サイトマップ、冪等）。

## 5. AIO
- `facts.json` のQ&A 66→**70問**（神戸大の募集人員・配点／神戸大の2次科目・時間・小論文／総合型・推薦と一般の両立／国公立の総合型合格後の扱い）。llms.txt・llms-full.txt・`.md` 281本を同一正本から同期。

## 6. 黒田さんの決定の反映
- 合格実績の列挙（95ガイド・トップ・/about/・大学別FAQ）は**現状のまま維持**（変更なし）。
- 第23弾で先行変更した `/specialty/osaka/` の合格実績FAQのみ、他大学と同じ標準表記（「累計50人以上の指導実績があり…大阪大学への合格実績を個別に謳うことはしていません」）へ戻し、FAQPage JSON-LD も同期。`tools/r47_pages.py` の `apply_osaka()` に冪等な形で実装。

## 7. 検証（すべてローカルPASS、push前）
- `build.py --check` → SEO checks passed（281 URL・282ページ・281 MD・feed 109）
- `seo_guard_r17` → html 282 / sitemap 281 / errors 0
- `validate_release_r23` → 282ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ / 0箇所
- `line_cro_r28 --check` → 更新0（適用は新設・改稿の5ページのみ）
- `r46_links --check` → changed 0、`r47_links --check` → changed 0（冪等）
- 表の最小幅（本文幅792px−左右24px＝744pxで計算）: 神戸大の最大**638px**、両立ガイドの最大**601px**。はみ出し0件（名大の推定493pxは前回実測497pxと一致し、計算法を検算済み）。
- 外部リンクは kobe-u.ac.jp・mext.go.jp・janu.jp のみ（追加のログイン・認証なし）。掲載URLはHTTP 200を確認済み。

## 8. 線引き
料金5プラン・単発3,000円・スポット12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。募集人員・配点・日程・試験時間は要項の記載だけを転記し、合格最低点・得点率・合格保証は書いていない。他塾の評価もしていない。小論文・志望理由書は代筆しないと明記。

## 9. 申し送り
- **push・IndexNowは未実施**（Netlifyクレジット75%通知＋02:40以降4回デプロイのため）。黒田さんの承認後に1回でpushし、ライブHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る。
- 次弾候補: `/specialty/tohoku/`・`/specialty/kyushu/` の要項ベース化（今回は神戸大に集中）、両立ガイドの単独URL実測（公開翌日以降）。

# 第26弾（2026-11-29 08:35〜・Pickle）

依頼（黒田さん）: 第25弾の申し送り（`/specialty/tohoku/`・`/specialty/kyushu/` の要項ベース化）とAIO 74問化。
**Netlifyクレジット節約と再停止防止のため、ローカル `main` へのコミットまでで停止**（push・IndexNowなし。未pushの第25弾 `3706e70` の上に積んだ）。

## 1. 実測（作業前・web_search）
- `九州大学 オンライン 個別指導`: 1対1ネッツオンライン（九大生中心・月3回14,200円〜）、じゅけラボ九大コース（月18,480円＋AI2,180円）、関西入試学院（九大の小論文）、武田塾オンライン、STRIX、学問ノススメ、九大共創学部のオンライン相談会。**当サイト0件**（九大の専用ページが存在しなかった）。
- `旧帝大 記述 添削 オンライン`: 読解ラボ東京（現代文5回27,280円）、マナリンク（東北大現代文4回33,000円）、BFS（京大・1題3,000円〜）、旧帝塾、Z会、ココナラ（現代文4題7,500円）。**当サイト0件**。
- `共通テスト 数学 時間配分`: 京都医塾・スタディサプリ・ブックスドリーム・STRUX・アガルート・NiCO塾が大問別の配分表を提示。**一般クエリの上位に当サイトなし**。`site:kurodaschool.jp 共通テスト 数学 時間配分` では `/specialty/kyotsu-test/`・`/study-guides/kyotsu-math-1a/`・`kyotsu-math-2bc/` が返る（インデックス済みで、順位とタイトル一致が課題）。
- `英語 長文 読解 スピード 共通テスト`: 武田塾・文英堂・SP速読学院・ルートアップ・産経。一般クエリは0件だが、`site:` では `kyotsu-english-time`・`english-reading-diagnosis` が返る。

## 2. `/specialty/tohoku/` 新設（令和9年度 一般選抜学生募集要項・2026-11-27公表）
- 一次情報: 東北大学アドミッション機構の募集要項PDF（`2027_ippan.pdf`・40頁）と入試情報ページ（`admissions.tohoku.ac.jp`）。
- 募集人員: 前期**1,494人**（文学139・教育49・法112・経済145+理系12・理185・医学科78・保健74・歯37・薬50・工521・農92）、後期**80人**（経済文25・経済理10・理45）、入学定員2,400人。医学科は臨時増員12を含む117人・前期78人（研究医養成3・地域枠9は別枠）。
- 配点: 文学部700+1,300=**2,000**（個別65%）／教育950+1,750=2,700／法950+1,950=2,900／経済（文系）1,100+1,800=2,900／経済（理系）1,100+1,800／理750+1,600=2,350／医学科550+2,200=2,750／保健1,050+1,650=2,700／歯950+1,800／薬950+2,350=3,300／工950+2,000／農950+2,100=3,050。
- 科目別（文系4学部）: 文学部 国500・数300・英500、教育 国650・数450・英650、法 650×3、経済（文系）600×3。共通テスト内訳は文学部が地理歴史250点、経済（文系）が地理歴史450点。
- 試験時間: 外国語100分（10:00〜11:40）・国語150分（13:30〜16:00）・数学100分（2日目10:00〜11:40）。国語は現代の国語・言語文化・論理国語・文学国語・古典探究の5科目を1科目として出題。
- 日程: 出願1/25〜2/3正午（事前登録1/18）、第1段階選抜2/10 9:30、前期2/25・26、合格3/9 15:00、手続3/11〜15、後期3/12、合格3/22 13:00、手続3/24〜27。
- 後期の配点: 経済（文系）300+600=900（数学300・外国語300）、経済（理系）450+450=900（数学350・面接100）、理学部300+800=1,100（数学400・理科400）。
- 2段階選抜の倍率: 文3.5・教育4.0・法4.0・経済文3.5／理5.8・理4.0・医3.5・保健3.0・歯4.0・薬4.0・工3.0・農4.0、後期は経済文14.0・経済理10.0・理10.0。
- 2027年度の変更: ゲートウェイカレッジ入学者選抜（Ⅰ期88・Ⅱ期90）の新設、グローバル入試Ⅰ期・Ⅱ期と国際学士コース入試の募集廃止。
- その他の事実: 情報Ⅰは全学部で指定、英語はリーディング150点＋リスニング50点に換算、出題意図・試験問題は2027年6月1日公表、成績通知は希望者・300円で前期50点刻み／後期20点刻み。

## 3. `/specialty/kyushu/` 新設（令和9年度 入学者選抜概要）
- 一次情報: 九州大学の入学者選抜概要（募集人員 `R9_gaiyo_2-1.pdf`・選抜方法と配点 `R9_gaiyo_3-4_up2.pdf`・日程 `R9_gaiyo_3-5.pdf`）。**一般選抜の学生募集要項は12月中旬の公表予定**のため、開始時刻・休憩など未公表の値は書かず「12月中旬の公表後に確認」と明記した。
- 募集人員: 計**2,189人**（前期2,012・後期177／入学定員2,549）。共創65、文109/22、教育36、法146/33、経済（経営）93/26・（工学）66/19、理204/27、医229、歯37、薬71/8、工667/20、芸工119、農170/22。
- 配点: 文学775（275+500・個別65%）／教育1,075／法950／経済（経営）1,075／経済（工学）1,225／共創1,525（525+1,000）／理1,175。
- 科目と時間: 文学 国150（120分）・地歴100（90分・1科目選択）・数100（120分）・英150（120分）、教育・法・経済（経営）は200×3（各120分）、経済（工学）は国150（80分）・数300（150分）・英300（120分）、共創は数300・英400・小論文300（180分）。理学部は数250（150分）・理250（150分・2科目）・英200（120分）。
- 後期: 文学285+小論文300=585、法450+理解度確認250=700、経済（経営）200+小論文300=500、経済（工学）300+300=600、農550+300=850、理化学科725+600=1,325。文学部の小論文は「長文を読んでの論述」、経済（経営）は「英文を主とした出題」、農は「英文を含む」と概要に記載。
- 日程: 出願1/25〜2/3（入力・検定料1/22〜）、前期2/25・26（医学科のみ27）、後期3/12、合格3/10・3/21。試験場は伊都（文・法・教育・経済・理・工・農）／病院（医学科・生命科学・保健・薬）／大橋（芸工）。
- 2段階選抜: 前期は文・法・経済・教育・共創・理・工・芸工・農が約4倍、医2.5、生命6、保健4、歯6、薬臨床3（創薬は第1段階なし）、後期は文5・法7・経済7・農7・理10・薬10。
- 出願の注意: 文学部・教育・法・経済（経営）の理科は「物理基礎／化学基礎／生物基礎／地学基礎」から2範囲を第1解答科目で選ぶ必要があり、第2解答科目だと0点。「地理総合／歴史総合／公共」を第1解答科目にすると0点。情報Ⅰは全学部指定（25〜70点）。

## 4. 内部リンク
- `/specialty/` の「大学別単独の専門対策ページ」にカード2枚とItemList 2件（98→**100件**、`numberOfItems`も更新）。
- `/specialty/kokkouritsu/`（#method）と`/specialty/nijishiken/`（#combine）に、旧帝大の2次の比較（東北の国語150分・九州の後期小論文180分）を置いた。
- `/site-map/` に2行。新ページ同士、北海道大学・神戸大学・小論文・社会の各ページへ相互リンク。
- 新規ツール `tools/r48_pages.py`（2ページ生成）・`tools/r48_links.py`（カード・ItemList・site-map・文脈リンク、冪等）。

## 5. AIO
- `facts.json` のQ&A 70→**74問**（東北大学の募集人員・配点／東北大学の2次科目・時間／九州大学の募集人員・配点／九州大学の2次科目と後期小論文）。llms.txt・llms-full.txt・`.md` 283本を同一正本から同期。

## 6. 検証（すべてローカルPASS、push前）
- `build.py --check` → SEO checks passed（283 URL・284ページ・283 MD・feed 109）
- `seo_guard_r17` → html 284 / sitemap 283 / errors 0
- `validate_release_r23` → 284ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ / 0箇所
- `line_cro_r28 --check` → 更新0（比較表CTA 265・不安3つ104・文言出し分け279）
- `r46_links`・`r47_links`・`r48_links`・`related_links_r31` の `--check` → 変更0（冪等）
- 表の最小幅（本文幅792px−左右24px＝744pxで計算）: 東北の最大**425px**、九州の最大**573px**。推定式は神戸625px・名古屋483pxで、前回の実測638px・493pxと整合。はみ出し0件。
- 外部リンクは tohoku.ac.jp・kyushu-u.ac.jp のみ（PDFはHTTP 200を確認）。

## 7. 線引き
料金5プラン・単発3,000円・スポット12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。募集人員・配点・日程・試験時間・試験内容は要項／概要の記載だけを転記し、合格最低点・得点率・合格保証は書いていない。他塾の評価もしない。合格実績FAQは他大学と同じ標準表記（累計50人以上・個別の実績は謳わない）にそろえた。

## 8. 申し送り
- ローカルコミットは `5a41e02`（第25弾 `3706e70` の上、`origin/main` へは未push）。
- **push・IndexNowは未実施**。黒田さんの承認後に1回でpushし、ライブHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る（第25弾 `3706e70` と合わせて1回）。
- 九州大学の一般選抜 学生募集要項が12月中旬に公表されたら、開始時刻・休憩・法学部の理解度確認試験の細目を追記する。
- 実測の示唆: 「共通テスト 数学 時間配分」「英語 長文 読解 スピード」は既存ページがインデックス済みなのに一般クエリで上位に出ていない。次弾は `kyotsu-math-1a`・`kyotsu-math-2bc`・`kyotsu-english-time` のタイトルと構成の再設計が効く可能性がある。
- GSC／Bing Webmaster Tools の所有権タグは未設定のまま。

---

# 第27弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第27弾（ローカル待機）：共テ数学/英語順位強化・北大刷新・AIO78問化」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため、黒田さんの承認までローカル `main` で止める）。

## 0. 指示との差異（1点・技術的な理由で変更）
- 計画は「北海道大学 `/specialty/hokkaido/` の刷新」としていたが、`/specialty/hokkaido/` は**北海道（都道府県）ページ**で、`seo_aio_meo_audit` の検査55（47都道府県の網羅率）・59（1,500字／見出し8以上）・61（タイトルに地域名）がこのURLを前提にしている。ここを北海道大学の内容に置き換えると **82/82が崩れる**。
- 大学別ページは既にslugを分ける方式（大阪大学=`/specialty/osaka/`＋大阪府=`osaka-fu`、埼玉県=`saitama-ken`、千葉県=`chiba-ken`）なので、北海道大学は **`/specialty/hokudai/` に新設**し、`/specialty/hokkaido/` は都道府県ページのまま残した。
- 第26弾が東北大学ページ内に置いた「北海道大学専門対策」リンクが `/specialty/hokkaido/`（都道府県ページ）宛てだったため、`/specialty/hokudai/` 宛てに修正した。

## 1. 共テ数学の順位押し上げ（`kyotsu-math-1a`・`kyotsu-math-2bc`）
- 競合の実測（`web_search`）: 「共通テスト数学の解く順番と時間配分（1A・2BC）」「時間が足りない人の優先順位と大問別の時間配分」「時間配分｜選択3問・マーク・検算の34項目」「2027年最新・70分で解き切る攻略法」などが上位。共通するのは**「時間配分」「解く順番」「時間が足りない」「70分」**の語と、**大問別の通過時刻**の提示。
- 1A: タイトルを「共通テスト数学Ⅰ・Aの時間配分｜70分の目安と**撤退ライン**｜黒田塾」に変更。配分表に**経過（累計）列**（0→18→42→55→65→70分）を追加し、「**撤退ラインを、経過時刻で決めておく**」節を新設（20分で第1問／42分で第2問／55分で第3問／65分で第4問。終わっていなければ最後の設問を捨てる）。FAQを4→6問（捨てる順番・配分の練習法）。
- 2BC: タイトルを「70分の**時間配分と撤退ライン**」に変更。配分表に累計列（3→14→25→39→53→67→70分）を追加し、同じく撤退ライン節（25分で必答／39分で選択1問目／53分で選択2問目／67分で選択3問目）。FAQを4→6問。
- 両ページの description に「共テ」の略記と「時間が足りない」を入れ、keywords に「共テ 数学 時間配分」「共通テスト 数学 時間が足りない」を追加。
- 生成は `tools/kyotsu_r33.py` に `--only` を追加し、この2ページだけを再生成 → `line_cro_r27`・`line_cro_r28` を**この2ページにだけ**適用（他ページの個別CTA文言を壊さないため）。

## 2. 英語長文の読むスピード（`english-reading-diagnosis`）
- タイトルを「**共通テスト英語の長文が読めない｜読むスピードの測り方と原因**｜黒田塾」、descriptionも読むスピード中心に更新（`tools/seo_deep_fix_r32.py` のTITLES表も同じ値に更新）。
- 「正確には読めるが、時間内に終わらない場合」を4節に拡張: (1) 読むスピードを**語/分**で測る（本文700語÷7分＝100語/分の計算例と記録表）、(2) 止まり方から測る値を決める表、(3) 語/分を上げる練習の順番（黙読→音読→時間を計った黙読）、(4) 80分の配分は `kyotsu-english-time` で先に決める。
- FAQを4→6問（スピードの目安／練習の始め方）＋FAQPageも同期。要点ボックスに1行追加。

## 3. `/specialty/hokudai/` 新設（令和9年度 入学者選抜要項）
- 一次情報: 北海道大学「令和9（2027）年度 入学者選抜要項」（`https://www.hokudai.ac.jp/admission/R09_admission.pdf`・96頁・2026年公表）。数値はPDFの表から転記し、合計一致を `assert` で確認。
- 募集人員: 合計**2,528人**（一般選抜 前期**1,940**・後期**436**、フロンティア入試74・私費外国人63・国際総合15）。前期=総合入試（文系95・理系1,034＝数学重点133・物理239・化学240・生物169・総合科学253）＋学部別811（文118・教育20・法140・経済140・医230・歯38・獣医20・水産105）。後期=学部別のみ（文37・教育10・法40・経済20・理53・薬24・工139・農53・獣医10・水産50）。
- 配点: 総合入試（文系）と文系4学部＝共通テスト315＋個別450＝**765**（国150・地歴か数学150・英150。教育・法・経済は数学必須）。総合入試（理系）＝数学重点（数200・理100・英150）／物理・化学・生物重点（数150・理150〔○○100＋他50〕・英150）／総合科学（数150・理150・英150）。医学科・歯学部は面接75を加え840。
- 後期: 文系4学部は**小論文だけ**（文学部200・教育300・法340・経済160、いずれも180分）。理・薬・工・農・獣医・水産は数学・理科の個別（615〜965）。
- 日程: 出願1/25〜2/3 17時必着、前期の第1段階選抜結果2/9 16時、前期2/25・26（医学科・歯学部は26日面接）、合格3/8 16時、後期の第1段階結果2/26 13時、後期3/12、合格3/20 9時。
- 2次の時間: 地歴90分（9:00〜10:30）・数学90分・外国語90分（12:30〜14:00）・国語120分（15:00〜17:00）。国語は現国・言語文化・論理国語・文学国語の4科目（古典探究を含まない）。
- 構成: 表12枚（募集人員・総合入試配点・学部別前期・同後期・試験時間・日程・見る点・4教科ガイド・1か月・進め方・併用3型・入口）、FAQ8問＋FAQPage、LINE CTA 4か所（ヘッダー・比較表下・本文中・追従バー）。合格実績FAQは他大学と同じ標準表記。
- 生成: 新規 `tools/r49_pages.py`（冪等）・`tools/r49_links.py`（カード1枚・ItemList 100→**101件**・`/specialty/kokkouritsu/`#method・`/specialty/nijishiken/`#combine・site-map 1行・北海道ページから北大への導線・誤アンカー修正）。

## 4. AIO
- `facts.json` のQ&A 74→**78問**（北海道大学の募集人員・配点／北海道大学の2次と後期小論文／共テ数学Ⅰ・Aの時間配分／共テ英語長文の読むスピード）。`llms.txt`・`llms-full.txt`・`.md` 284本を同一正本から同期。

## 5. 検証（すべてローカルPASS、push前）
- `build.py --check` → SEO checks passed（284 URL・285ページ・284 MD・feed 109）
- `seo_guard_r17` → errors 0（sitemap 284）
- `validate_release_r23` → 285ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ / 0箇所
- `line_cro_r28 --check` → 更新0（比較表CTA 266・不安3つ104・文言出し分け280）
- `r46_links`・`r47_links`・`r48_links`・`r49_links`・`related_links_r31`・`guides_itemlist_r31` の `--check` → 変更0（冪等）
- PC幅の表はみ出し: 新規・改稿ページの表の推定最小幅は最大**202px**（同じ計算式で東北241px・九州319px・神戸280px・名古屋294px）。本文幅744px（792px−左右24px）に収まり、**はみ出し0件**。
- 外部リンクは hokudai.ac.jp のみ（PDFはHTTP 200を確認）。

## 6. 線引き
料金5プラン・単発添削3,000円・スポット相談60分12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。募集人員・配点・日程・試験時間は要項の記載だけを転記し、不明な値は書いていない。合格最低点・得点率・合格保証は書かず、他塾の評価もしない。合格実績は標準表記のまま。

## 7. 申し送り
- ローカルコミットは `5729c52`（本体）・`87f027e`（追補。学部別前期の2次科目を要項どおり修正＝保健学科・獣医学部・水産学部は数学・理科・英語、歯学部に面接75）・`1b2190d`（追補2。共テ数学1Aの撤退時刻を42分に統一）。第26弾 `5a41e02` の上で、`origin/main` へは未push。確認時点の `origin/main` は `b28dded`（第24弾）で、リモートに新規コミットはなかった（`git ls-remote` で確認。`git fetch` は403で拒否されたため `ls-remote` を使用）。
- **push・IndexNowは未実施**。黒田さんの承認後、第25・26・27弾を1回でpushし、代表URLのHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る。
- 次弾候補: `/specialty/hokudai/` の被リンク（現在は特別区・都道府県ページからの大学一覧が未整備）、共テ数学2ページの内部リンク元（`kyotsu-kakomon`・`kyotsu-2027-yoso`）からのアンカー最適化、北海道ページの大学一覧から北大へのリンク追加の検討。

---

# 第28弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第28弾（ローカル待機）：早慶/筑波強化・北大/共テ導線最適化・AIO82問化」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため、黒田さんの承認までローカル `main` で止める）。確認時点の `origin/main` は `b28dded`（第24弾）で、リモートに新規コミットはない（`git ls-remote` で確認。`git fetch` は403で拒否されたため `ls-remote` を使用）。

## 0. 指示との差異（1点）
- 計画は「`/specialty/waseda/`・`/specialty/keio/`（または `/specialty/tsukuba/`）のうち**薄いページ**を大幅に肉付け」だった。実測すると、早稲田 25,643字・慶應 24,547字（FAQ各5問・表2枚・学部別ページへ9本/6本の導線あり）に対し、**筑波 20,741字・FAQ4問・2027年度の数値ゼロ**（学群の一般論だけ）で最も薄かったため、**筑波を全文作り直し**、早慶は**2027年度の募集人員・日程・配点の節を新設**して肉付けする形にした（早慶の既存本文は残す）。

## 1. 検索行動の実測（`web_search`・2026-11-29）
- 「早稲田 オンライン 個別指導」: 上位は**塾ブランド名**（早稲田アカデミー個別進学館、早稲田アルパス、早稲田アイ・スタディ、早稲田大学専門塾WASE-PASS 月35,000円〜）と大学の学生向け相談窓口。大学受験文脈では「早稲田大学」を明示しないと塾名に埋もれる。
- 「慶應 オンライン 個別指導」: 慶應専門塾K-Tutor（現役慶應生・慶應合格率71.8%表記）、LOGIQA（慶應文学部卒・**月24,000円で1〜2科目の添削**）、じゅけラボ、横浜未来義塾（SFC小論文）など**慶應特化・答案添削型**が上位。料金帯が黒田塾とほぼ同じで、差は「代表が英語・数学・国語・社会の全科目と計画を一人で担当」「通話なしでも可」。
- 「筑波大学 オンライン 個別指導 大学受験」: ツクガク（現役筑波大生・入会費2.0万円）、あかつき塾（つくば市）、じゅけラボ、体育進学センター（体育専門学群の実技）、関西入試学院（小論文）。**「総合選抜／学類選抜」「学群ごとの配点」を扱うページは上位にない**ため、要項ベースの数値で差が付く余地が大きい。

## 2. `/specialty/tsukuba/` の刷新（令和9年度 個別学力検査等 学生募集要項）
- 一次情報: `https://ac.tsukuba.ac.jp/wp/wp-content/uploads/2026/10/R9_kobetu_sec-v2.pdf`（一般選抜・2026.10.30 16:00更新・45頁）。数値は pdfplumber で表を抽出して転記し、`assert` で合計一致を確認。
- 募集人員: 入学定員**2,119人**、一般選抜**1,431人**＝総合選抜**403**（文系125・理系Ⅰ145・理系Ⅱ49・理系Ⅲ84）＋学類・専門学群選抜**901**（医学類は一般枠44＋地域枠13）＋後期**127**。前期と後期は併願可、前期は総合選抜と学類選抜のどちらか1つだけ。
- 配点: 総合選抜4区分は共通テスト950＋個別1,500＝**2,450**（理系Ⅲのみ数学600・理科400・英語500）。学類別は人文学類950＋1,800＝**2,750**（個別65％）から知識情報・図書館学類1,000＋700＝**1,700**（個別41％）まで。教育学類・心理学類・障害科学類は530＋530＝**1,060**。後期は人文学類735＋400＝1,135、物理学類750＋300＝1,050、芸術510＋300＝810など。
- 科目: 学群ごとに前期の個別科目、後期の小論文・論述・面接・実技を一覧化。医学類の適性試験（1）300・（2）200、体育の実技640＋論述100、芸術の実技730、知識情報の小作文600字も記載。
- 日程: Web登録1/22 10:00〜2/3 9:00、書類1/25〜2/3必着（郵送のみ）、第1段階2/10 9:00、前期2/25・26、合格3/9 10:00、後期3/12、合格3/20 10:00。
- 第1段階選抜の倍率（社会学類7倍・物理学類10倍・後期10倍など、人文学類などは実施せず）、情報Ⅰの経過措置（一律25点＋実得点75%）、英語の換算（R1.6＋L0.4＝200点）、「調査書を用いた主体性等の評価は当面行わない」も明記。
- 構成: 表**14枚**・FAQ**8問**＋FAQPage・LINE CTA**4か所**（ヘッダー・比較表下・本文中・追従バー）・要点ボックス・4教科添削ガイド連動・併用3型・単発メニュー。生成は新規 `tools/r50_pages.py`（冪等）。
- 生成後に `line_cro_r27.apply_page`→`line_cro_r28.apply_page` を**このページにだけ**当てた（他ページの個別CTA文言を壊さないため）。

## 3. 早稲田・慶應の2027年度節（`section id="exam2027"`）
- 早稲田: 「2027年度 一般選抜・大学入学共通テスト利用入試 入学試験要項」（`admission.waseda.jp/youkou/waseda-2027.pdf`）から、13学部の**一般選抜の募集人員・大学での試験日・配点**（政経300人・共テ100＋総合問題100＝200点、法350人・150点、教育650人、商540人・200/180点、社科370人・180点、文370人・200点、文化構想475人・200点、理工3学部935人・360点（建築400点）、人間科学385人、スポーツ150人、国際教養170人）と、**併願のルール**（2/16の理工3学部、2/17の創造理工建築と文学部、同一学部内の方式間）。FAQを5→**8問**（日程・政経の配点・文学部と文化構想の配点）。
- 慶應: 「2027年度 一般選抜要項」（`keio.ac.jp/fixed-files/2027_ippan_youkou.pdf`・2026.11.6公開）から、10学部の**募集人員・試験日・合格発表・配点**（文学部350点＝英150・地歴100・小論文100、法学部450点、経済400点、商400点、理工500点、SFC400点＝第1時限200＋小論文200、医学500＋2次小論文・面接、看護医療500＋2次面接、薬350点）。**一般選抜は共テを使わない**こと、小論文の配点が学部で100〜200点と違うことを節として明記。FAQを5→**8問**（日程・共テの扱い・小論文の学部別配点）。
- どちらも目次に1項目を追加し、FAQPage JSON-LD を同じ内容に同期。生成は新規 `tools/r50_early.py`（冪等）。

## 4. 第27弾の申し送り（内部リンク）
- 北海道大学 `/specialty/hokudai/` の被リンク **6→10ページ**: `/specialty/kyodai/`#exam・`/specialty/kobe/`#exam・`/study-guides/chihou-online-strategy/`#sec-2・`/university-exam/`#section-2 から、募集単位と配点の文脈でリンク。
- 筑波 `/specialty/tsukuba/` の被リンク **8→10ページ**（上記のうち chihou-online-strategy と university-exam）。`/specialty/` のカード文も2027年度の数値に更新。
- `/study-guides/kyotsu-kakomon/`#sec-3 と `/study-guides/kyotsu-2027-yoso/`#sec-5 から、`kyotsu-math-1a`「70分の時間配分と撤退ライン」・`kyotsu-math-2bc`「70分の時間配分と撤退ライン」・`english-reading-diagnosis`「読むスピードを語/分で測る方法」へ、検索語に沿ったアンカーテキストで導線。生成物（r31の関連ガイド・jump-links）には触れていない（`--check` の冪等を守るため）。
- 実装は新規 `tools/r50_links.py`。

## 5. AIO
- `facts.json` のQ&A **78→82問**（筑波の募集人員・配点／筑波の総合選抜と学類選抜／早稲田の日程と募集人員／慶應の配点と小論文）。`llms.txt`・`llms-full.txt`・`facts.json`・`.md` 284本を同一正本から同期（`llms-full.txt` の Q. も82）。

## 6. 検証（すべてローカルPASS、push前）
- `build.py --check` → SEO checks passed（284 URL・285ページ・284 MD・feed 109）
- `seo_guard_r17` → errors 0（sitemap 284）
- `validate_release_r23` → 285ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ / 0箇所
- `line_cro_r28 --check` → 更新0（比較表CTA 266・不安3つ104・診断CTA 2・文言出し分け 280）
- `r46_links`・`r47_links`・`r48_links`・`r49_links`・`r50_links`・`r50_early`・`related_links_r31`・`guides_itemlist_r31` の `--check` → 変更0（冪等）
- PC幅の表はみ出し: 改稿・新設ページの表の推定最小幅は筑波**260px**・慶應**198px**・早稲田**184px**（同じ式で北大206px）。本文幅744px（792px−左右24px）に収まり、**はみ出し0件**。
- 外部リンクは ac.tsukuba.ac.jp・waseda.ac.jp・keio.ac.jp のみ（PDFは取得して内容を確認）。

## 7. 線引き
料金5プラン・単発添削3,000円・スポット相談60分12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。募集人員・配点・日程・試験時間・試験科目は要項の記載だけを転記し、不明な値（国際教養学部の細目・各学部の合格発表日の一部）は書いていない。合格最低点・得点率・合格保証は書かず、他塾の評価もしない。合格実績は標準表記（累計50人以上・個別の実績は謳わない）のまま。

## 8. 申し送り
- ローカルコミットは `340261d`（第27弾 `a52434f` の上、`origin/main` へは未push）。
- **push・IndexNowは未実施**。黒田さんの承認後、第25〜28弾を1回でpushし、代表URLのHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る。
- 次弾候補: (1) 早稲田の学部別ページ9枚・慶應の6枚にも2027年度の募集人員・配点を反映（今回は親ページのみ）、(2) 国際教養学部の配点細目（Reading・Writing・Listening の配点）を要項で確認して表に追加、(3) 実測で「慶應 オンライン 個別指導」の上位が添削型（LOGIQA 月24,000円）なので、`/specialty/keio/` のタイトル・descriptionを「答案添削」「小論文」語で再設計する余地、(4) 筑波は「総合選抜 配点」「学類 配点」の語での季度実測（インデックス後）。

---

# 第29弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第29弾（ローカル待機）：慶應Title最適化・早慶学部別・横国強化・AIO86問化」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため、黒田さんの承認までローカル `main` で止める）。確認時点の `origin/main` は `b28dded`（第24弾）で、リモートに新規コミットはない（`git ls-remote origin main` で確認。`git fetch` は環境側の制限で403になるため `ls-remote` を使用）。

## 1. 検索行動の実測（`web_search`・2026-11-29）
- 「慶應 小論文 添削 オンライン 個別指導」: 上位は**答案添削型の専門塾**が占める。国語専科（月26,000円／SFC 30,000円）・湘南藤沢小論文アカデミー（月43,000円〜・SFC特化）・慶應小論文専科・K-Tutor（現役慶應生・英作文/小論文を週2回まで添削）・STUDY FOCUS（1回9,900円）・LOGIQA（月24,000円・1〜2科目4課題）。当サイトは `site:` では返るが、この語での上位には出ていない。
- 「横浜国立大学 オンライン 個別指導 大学受験」: じゅけラボ（月18,480円＋AI 2,180円）・鬼管理横浜国立大学塾・トライ・Z会など。**5学部の配点・偏差値換算を要項ベースで扱う専用ページは上位にない**ため、数値で差を付ける余地が大きい。

## 2. `/specialty/keio/` のTitle・Description（第28弾の申し送り）
- 旧「慶應義塾大学の専門対策｜小論文と英語の個別指導｜黒田塾」→ 新「**慶應義塾大学の答案添削・小論文｜オンライン個別指導｜黒田塾**」。実測で上位が「添削」「小論文」「オンライン個別指導」の語で並ぶため、その3語を先頭に置いた（表示幅66以内・H1との3文字n-gram一致を維持）。
- Descriptionも「小論文と答案添削をオンラインで。文学部・法学部の小論文は100点、SFCは200点で総点の半分…答案1通3,000円から添削」に差し替え（117字・数値入り）。og/twitter/.md/llms も同一値に同期。
- 本文の誤りを1件修正: 見出し「小論文の配点が、学部で**3倍**違う」→「**2倍**」（100点と200点）。同段落に「2027年度から経済学部の小論文は休止され、外国語と数学または地理歴史の2科目（各200点・各100分）」を追記。

## 3. 早慶の学部別4ページに2027年度節（`section id="exam2027"`）
- `/specialty/waseda-seikei/`: 政治学科100・経済学科140・国際政治経済学科60＝300人、共テ3〜4教科4科目100点（国語・数学ⅠA・英語が各25点＋選択25点）、総合問題120分100点＝合計200点、2/20（土）・発表2/28（日）・手続3/8・3/12・3/24。**英語は共テで判定し、本学は総合問題のみ**であることを節にした。FAQ 4→6問。
- `/specialty/waseda-hogaku/`: 350人、外国語90分60点（①英語②ドイツ語③フランス語④中国語。②〜④は共テ200点を60点に換算）・国語90分50点・地歴公民または数学60分40点＝150点、2/15（月）・発表2/24（水）。数学選択は共テ数学ⅠA・ⅡBCの200点を40点に換算。時間割（10:00/13:00/15:30）と、英語以外は第2時限から・数学は第2時限までの扱いも明記。FAQ 4→6問。
- `/specialty/keio-keizai/`: A方式400人・B方式200人、外国語100分200点＋数学（A）または地理歴史（B）100分200点＝400点、2/13（土）・発表2/25（木）。**2027年度から小論文休止**（2024-12-06公表資料: 1999年度に復活した小論文を休止し、数学・地理歴史の時間と配点を拡大）を節にし、履修タイプA/B、二段階採点（前半の足切り）、数学の範囲（Ⅰ・Ⅱ・A・B・C、Ⅱは一般の多項式、Bは数列、Cはベクトル）を記載。課題・対策カード・タイトル/説明（「英語と数学・地歴」）も休止に合わせて修正。FAQ 4→6問。
- `/specialty/keio-sfc/`: 総合政策225・環境情報225、第1時限200点（外国語／数学／外国語および数学／情報および数学の4通り・120分）＋小論文200点（120分・共通問題）＝400点、2/17（水）・2/18（木）・発表2/25（木）。数学の範囲は総合政策がⅠ・Ⅱ・A・B、環境情報がⅢ・Cまで（「情報および数学」「外国語および数学」ではⅢ・Cを除く）。FAQ 4→6問。
- 4ページとも目次に1項目を追加し、FAQPage JSON-LD を同じ内容に同期。生成は新規 `tools/r51_faculty.py`（冪等）。

## 4. `/specialty/yokohama-kokuritsu/` を要項から全文刷新
- 一次情報: 横浜国立大学「令和9年度(2027年度) 一般選抜 学生募集要項」（`ynu.ac.jp/exam/faculty/essential/pdf/senbatsu2027_1102.pdf`・2026-11-02公表・82頁、PDFを取得して配点表は画像で確認）。
- 募集人員: 入学定員1,685人／一般選抜**1,354人**（前期**886**・後期**468**）。教育100（前期のみ）・経済145/90・経営158/82・理工362/247・都市科学121/49。学科・EPの内訳（理工の8EP、都市科学4学科、経済DSEP/LBEEP、経営DSEP）も表にした。合計は assert で検算。
- 配点: 教育1,000＋400（集団面接200＋小論文または実技200）＝**1,400**、経済1,000＋800（数学400・英語400）＝**1,800**／後期900＋800（数学か英語）＝1,700、経営900＋450（数学か英語）＝**1,350**／後期450＋450（数学225・英語225）＝900、理工・建築・都市基盤1,000＋1,200（数学450・理科450・英語300）＝**2,200**／後期700＋900＝1,600、都市社会共生900＋小論文500＝1,400／後期900＋面接200＝1,100、環境リスク共生1,450＋750＝2,200／後期1,150＋650＝1,800。
- **偏差値換算**: 経済は共テと個別をそれぞれ偏差値に換算し**1対1**、経営は前期**2対1**・後期**1対1**（要項の注記どおり）。英語の共テ換算（R×1.6＋L×0.4。経済200点・経営後期100点・理工と建築/都市基盤の後期300点）、地歴・公民2科目受験時の第1解答科目採用も明記。
- 日程: Web出願1/22〜2/2、郵送1/25〜2/3必着、共通テスト1/16・17、個別は前期2/25（木）・後期3/12（金）、合格発表3/6（土）・3/20（土）、手続3/7〜15・3/21〜27。
- 個別科目（前期/後期）を7行の表にし、教育は**全員が集団面接（調査書・自己推薦書の評価を含む）**で、小論文を課すのは言語・文化・社会系・自然・生活系・心理学・特別支援、音楽・美術・保健体育は実技検査であることを明記。経済・経営の数学は**数学Ⅲを含まない**（Aは図形の性質・場合の数と確率、Bは数列、Cはベクトル）、理工・建築・都市基盤・環境リスクは数学ⅢとCの複素数平面まで。
- 構成: 表**5枚**・FAQ**8問**＋FAQPage・LINE CTA（ヘッダー・比較表下・本文中・追従バー）・要点ボックス・4教科添削ガイド連動・併用3型・単発メニュー。H1/H2 14本。生成は新規 `tools/r51_pages.py`（冪等）。
- 生成後に `line_cro_r27.mid_cta` の既存ブロック（第28弾の文面）を再挿入し、`line_cro_r28.apply_page` を**このページにだけ**当てた（ツールを全ページに流すと、他ページの個別CTA文面が汎用文に戻るため）。
- 配点表は当初7列（前期・後期×共テ/個別/合計）で推定最小幅726pxと本文幅744pxに迫ったため、**5列**（前期 共テ／前期 個別＝計／後期 共テ／後期 個別＝計）に組み直した（推定540px）。

## 5. AIO
- `facts.json` のQ&A **82→86問**（横国の募集人員と日程／横国の配点と偏差値換算／慶應経済の小論文休止／早稲田政経・法学部の配点）。`llms.txt`・`llms-full.txt`・`facts.json`・`.md` 284本を同一正本から同期（`llms-full.txt` の Q. も86）。

## 6. 検証（すべてローカルPASS、push前）
- `build.py --check` → SEO checks passed（284 URL・285ページ・284 MD・feed 109）
- `seo_guard_r17` → errors 0（sitemap 284）
- `validate_release_r23` → 285ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ / 0箇所
- `line_cro_r28 --check` → 更新0（比較表CTA 266・不安3つ104・診断CTA 2・文言出し分け 280）
- `related_links_r31 --check` → 変更0（104ガイド・29ハブ・クラスタ0。今回の新規リンクで被リンク数が動いたため1回だけ再配分し、その後は冪等）
- `r49_links`・`r50_links`・`r50_early` の `--check` → 変更0（冪等）
- PC幅の表はみ出し: 改稿・新設ページの表の推定最小幅は横国**540px**・早稲田政経**654px**・早稲田法**654px**・慶應経済**669px**・慶應SFC**669px**。本文幅744px（792px−左右24px）に収まり、**はみ出し0件**。
- 外部リンクは ynu.ac.jp・waseda.ac.jp・keio.ac.jp のみ（PDFは取得して内容を確認）。

## 7. 線引き
料金5プラン・単発添削3,000円・スポット相談60分12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。募集人員・配点・日程・試験科目・採点方法は要項の記載だけを転記し、要項に書かれていない値（政経の合格発表以外の細目など）は書いていない。合格最低点・得点率・合格保証は書かず、他塾の評価もしない。合格実績は標準表記（累計50人以上・個別の実績は謳わない）のまま。

## 8. 申し送り
- ローカルコミットは `b930e38`（第28弾の記録コミット `8f13cb3` の上）。`origin/main` は `b28dded`（第24弾）のままで、pushしない。
- **push・IndexNowは未実施**。黒田さんの承認後、第25〜29弾を1回でpushし、代表URLのHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る。
- 次弾候補: (1) 早稲田の残り学部別ページ（教育・商・社会・文・文化構想・理工・人間科学・スポーツ・国際教養）と慶應の文学部・法学部・商学部・理工・医学部・看護医療にも2027年度節を広げる、(2) 横国の都市科学部を学科別ページに分ける、(3) 「横国 配点」「慶應 小論文 添削」の語で月度実測（インデックス後）、(4) 環境リスク共生学科の配点（共テ1,450点など）は要項の表どおりだが、理科2科目の重み付けの説明を要項の注記まで確認して補う。

# 第30弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第30弾（ローカル待機）：早慶学部別続編・外大/千葉大刷新・AIO90問化」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため）。`git ls-remote origin main` の結果は `b28dded`（第24弾）で、リモートに新規コミットはない。

## 1. 第29弾の申し送り（横浜国大・環境リスク共生学科の理科2科目）

令和9年度 一般選抜 学生募集要項（`senbatsu2027_1102.pdf`・82頁）の都市科学部 環境リスク共生学科のページ（冊子26ページ）を画像で確認した。

- 前期日程: 共通テスト1,450点＝国語200・地歴公民100・数学200・**理科650**・外国語200・情報100／個別テスト750点＝数学450・外国語300（合計2,200点）。
- 後期日程: 共通テスト1,150点＝国語100・地歴公民250・数学100・**理科350**・外国語300・情報50／個別テスト650点＝数学450・小論文200（合計1,800点）。
- 共通テストの理科は「物理」「化学」「生物」「地学」から**2科目を選択**。**個別テストに理科はない**（前期＝数学・外国語、後期＝数学・小論文）。
- 要項の注記は「大学入学共通テストは上記の配点に換算する」「英語はリーディング100点＋リスニング100点を200点満点に換算」の2点だけで、**理科2科目の1科目あたりの内訳は公表されていない**（合計650点・350点のみ）。
- 比較: 同じ都市科学部の建築学科・都市基盤学科の共通テスト理科は200点（2科目）、個別テストは物理・化学の2科目450点。

対応（`tools/r52_yokohama.py`・冪等）: 配点・個別科目・FAQ・要約に「理科2科目650点（前期）・350点（後期）／個別に理科なし」を追記し、共通テスト配点内訳表（前期・後期の8列）を1枚追加。あわせて、理科を二次レベルで指導する対象から環境リスク共生を外し（共通テストの理科2科目のみ）、理工学部FAQの「共通テストの理科は『物理』『化学』から2科目」を要項どおり4科目からの2科目選択に修正した（個別テストは物理・化学のまま）。

## 2. 早慶の学部別4ページ（2027年度要項の反映・`tools/r52_faculty.py`・冪等）

慶應「2027年度 一般選抜要項」と早稲田「2027年度 入学試験要項」の該当ページを画像で確認し、`<section id="exam2027">` を追加（目次＋FAQ各2問＋FAQPage同期）。

- `/specialty/keio-hogaku/`: 法律学科230人・政治学科230人（学科併願不可）。外国語80分200点（10:00〜11:20）・地理歴史90分150点（12:40〜14:10、世界史/日本史）・小論文60分100点（15:00〜16:00）＝450点。**小論文は「外国語＋地理歴史の合計」と「地理歴史」がともに一定点に達した受験生のみ採点**（基準点は非公表）。2/16（火）・発表2/25（木）。
- `/specialty/keio-bungaku/`: 580人。小論文90分100点（10:00〜11:30）・地理歴史60分100点（12:45〜13:45）・外国語120分150点（14:45〜16:45）＝350点。外国語は①英語（独自）②ドイツ語③フランス語④英語（外部試験利用）から1科目。**英検CSE2,500以上（受験級・合否不問・2025-01-01〜2026-12-31受験）を出願期間中に提出すると当日は第1・第2時限のみ**（換算方法は非公表）。2/15（月）・発表2/24（水）。
- `/specialty/waseda-bungaku/`: 一般選抜260人・英語4技能テスト利用方式85人・共通テスト利用方式25人。一般選抜は外国語90分75点・国語90分75点・地歴60分50点＝200点。4技能方式は国語75＋地歴50＝125点（基準は英検CSE2,200・TEAP280・GTEC CBT1,100・ケンブリッジ160・IELTS5.5・TOEFL iBT60/3.5）。共テ方式は50＋75＋75＝150点。**3方式とも同一問題で、併願しても大学の試験は1回**。2/17（水）・発表2/26（金）。
- `/specialty/waseda-shogaku/`: 地歴・公民型390人（外国語80・国語60・地歴公民60＝200点）と数学型150人（外国語60・国語60・数学60＝180点）で、方式の併願不可。**英語は両型で同一問題だが、地歴型80点・数学型は素点80点を60点に調整**。外国語は5言語から選択（②〜⑤は共テ200点を80点/60点に調整）。数学型の数学は文系範囲（数学Bの「数学と社会生活」、数学Cは「ベクトル」のみ）。2/21（日）・発表3/1（月）。

## 3. `/specialty/tokyo-gaigo/` を要項から全文刷新（`tools/r52_pages.py`・冪等）

一次情報: 東京外国語大学「2027年（令和9年）度 入学者選抜要項」（`2027_yoko.pdf`・32頁、2026-06-26掲載。学部一般選抜の募集要項は2026-10-22掲載）。

- 旧ページの誤りを修正: 「外国語学部」→**言語文化学部**（本学に外国語学部はない）。未検証の配点を扱わない方針の記述を、要項の数値に置き換えた。
- 募集人員: 前期＝言語文化290人・国際社会254人・国際日本35人＝**579人**、後期＝国際社会学部のみ**56人**（言語文化・国際社会の入学定員は各335人）。言語文化は学校推薦45人、国際社会は25人、国際日本は推薦10・日本留学20・海外高校推薦10。
- 前期の配点（3学部共通）: 共テ500点（国語100・外国語150・数学①50・数学②50・地歴50・公民または理科50・情報50）＋個別450点（英語スピーキング＋英語300・地歴150）＝**950点**。外国語は計450点で約47%。
- 個別テスト: 英語スピーキング（BCT-S・10:00〜11:10の70分、タブレット端末・解答は十数分）／英語（12:30〜14:30の120分・リスニング含む）／地理歴史（15:30〜17:00の90分・歴史総合が共通問題、世界史探究・日本史探究が選択）。**個別の外国語は英語のみ**（独仏中韓は共テで選択可）。
- 後期（国際社会学部のみ）: 共テ500点（国語200・外国語200・選択1科目100）＋小論文200点（英語の課題文を日本語で解答・120分）＝**700点**。
- 共通テストの制約: 6教科7科目。地歴公民を2科目受験した場合は第1解答科目を利用し、第1解答科目に「地理総合／歴史総合／公共」を置くと**無資格**。理科2科目は第1解答科目のみ。「物理基礎／化学基礎／生物基礎／地学基礎」は4分野から2つ選択。
- 日程: 出願1/25（月）〜2/3（水）必着（Web登録＋簡易書留・速達、2/1以前の消印なら到着遅れも可）、前期2/25（木）・発表3/6（土）・手続3/15（月）、後期3/12（金）・発表3/20（土）・手続3/27（土）。
- **主体性評価**（Web出願で入力）を合否判定ライン上の志願者の選抜に使用、と要項に明記。併願は本学3学部の前期で1つ、他国公立の前期にも出願不可。
- 専攻言語（言語文化・15単位・合計290人＝検算assert）と専攻地域（国際社会・13地域・前期254/後期56＝検算assert）の表を新設。
- 構成: 表**10枚**・FAQ**8問**＋FAQPage・LINE CTA（ヘッダー・比較表下・本文中・追従バー）・要点ボックス・4教科添削ガイド連動・併用3型・単発メニュー。生成後に `line_cro_r27.insert_mid`＋`line_cro_r28.apply_page` を**このページにだけ**当てた。

## 4. AIO

`facts.json` のQ&A **86→90問**（外大の募集人員と配点／外大の個別テストは英語のみ／慶應法学部の小論文の採点条件／早稲田商学部の型ごとの配点）。`llms.txt`・`llms-full.txt`・`facts.json`・`.md` 284本を同一正本から同期（`llms-full.txt` の Q. も90）。

## 5. 検証（すべてローカルPASS、push前）

- `build.py --check` → SEO checks passed（284 URL・285ページ・284 MD・feed 109）
- `seo_guard_r17` → errors 0（sitemap 284）／`validate_release_r23` → 285ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ / 0箇所／`line_cro_r28 --check` → 更新0／`line_cro_r27 --check` → 更新0ページ
- `related_links_r31 --check`・`r49/r50/r50_early/r46/r47/r48/r40〜r44_links --check` → 変更0（冪等）
- PC幅の表はみ出し: 改稿・新設ページの表の最小幅（折り返し可能な最小幅＝各列の最長の分割不能トークン）は外大**158px**・横国**278px**・慶應法/文**74px**・早稲田文**98px**・早稲田商**74px**。本文幅744px（792px−左右24px）に収まり、**はみ出し0件**。
- 外部リンクは ynu.ac.jp・keio.ac.jp・waseda.ac.jp・tufs.ac.jp のみ（PDFは取得して内容を確認）。

## 6. 線引き

料金5プラン・単発添削3,000円・スポット相談60分12,000円・年間一括・特商法・プライバシー・オンライン専業（住所・電話非表示）は不変。募集人員・配点・日程・科目・採点方法は要項の記載だけを転記し、要項に書かれていない値（小論文の採点基準点、スピーキングと英語の内訳など）は「公表されていない」と書いた。合格最低点・得点率・合格保証は書かず、他塾の評価もしない。合格実績は標準表記（累計50人以上・個別の実績は謳わない）のまま。

## 7. 申し送り

- ローカルコミットは `repos/A` の第30弾コミット（第29弾 `b930e38`／記録 `a2cc974` の上）と、`repos/add-2` の記録コミット。**push・IndexNowは未実施**。
- 確認時点の `origin/main` は `b28dded`（第24弾）で、リモートに新規コミットはない（`git ls-remote origin main`）。
- 黒田さんの承認後、第25〜30弾を1回でpushし、代表URLのHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る。
- 次弾候補: (1) 早稲田の残り学部別（文化構想・社会・教育・理工・人間科学・スポーツ・国際教養）と慶應の商学部・理工・医学部・看護医療に2027年度節を広げる（文化構想は要項17ページで数値は取得済み）、(2) 千葉大学 `/specialty/chiba/` の要項ベース刷新、(3) 「東京外国語大学 配点」「外大 スピーキング 対策」の語で月度実測（インデックス後）、(4) 外大の専攻地域ごとの後期募集人員を使った後期日程の専用節。

# 第31弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第31弾（ローカル待機）：推薦100クエリ・5ガイド新設とAIO固定表記」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため）。`git ls-remote origin main` の結果は `b28dded`（第24弾）で、リモートに新規コミットはない。

## 1. 入力

`attachments/2026-11-29/Pasted text-3907be0e4754427fa85d1e13f5c92da1.txt` の推薦100クエリ台帳と10ページ設計。既存の `/specialty/sogogata/`・`/specialty/suisen/`・`/study-guides/shibou-riyusho/`・`shoronbun-kakikata`・`mensetsu-taisaku`・`sogogata-ippan-ryoritsu` と重複しない、ロングテール5本を `/study-guides/` 配下に新設した（台帳の `/hub/suisen/*` は既存ページに読み替え）。

## 2. 新設した5ガイド（`tools/r53_suisen.py`・冪等）

| URL | 主な内容 | 表 | FAQ |
| --- | --- | --- | --- |
| `/study-guides/suisen-hyotei-heikin/` | 評定平均の計算式（合計÷科目数）・算入範囲（高1〜高3の1学期）・基準の確認先・足りないときの3択（基準を下げる／校内選考のない総合型へ／一般と並行）・学年別の上げ方 | 4 | 6 |
| `/study-guides/suisen-kounai-senkou/` | 校内選考の位置づけ、評定平均の順位＋欠席日数・課外活動・面接の重み、4〜11月の流れ、通らないときの切り替え3先 | 4 | 6 |
| `/study-guides/suisen-itsukara/` | 高1・高2春・高2夏・高2秋〜冬・高3春・夏・秋のカレンダー、高3の4月から9月出願までの逆算、足りないもの別の初手 | 4 | 6 |
| `/study-guides/suisen-juku-hikaku/` | 要る人・要らない人、形態別の月額の目安（専門塾3〜8万円・個別2〜4万円・オンライン1〜3万円）、作業別の分解、黒田塾の入口、比較の4点 | 5 | 6 |
| `/study-guides/suisen-fuan-fugoukaku/` | 不合格後の切り替え（時期別）、辞退のルール（専願・国公立2月17日）、合格取消の3条件、発表前に決める4点 | 3 | 6 |

- 各ページに要点ボックス・目次・質問形式のH2・出典（文科省 令和9年度実施要項／国立大学協会 2027年度実施要領／各大学募集要項）・著者欄。
- `line_cro_r27.apply_page`＋`line_cro_r28.apply_page` を**新設5ページにだけ**当てた（本文中CTA・比較表CTA・不安3つ・追従バー）。全ページへの一括実行はしていない。
- growth-r20 のCSSはこの5ページでクラス未使用のため外した（`seo_deep_audit_r32` #1051 対策）。

## 3. AIO固定表記

- 評定平均: 「（各科目の評定の合計）÷（科目数）」、5段階、高1〜高3の1学期、例（4・3・4・5・4→4.0）を、`suisen-hyotei-heikin` の定義表と `/specialty/sogogata/`・`/specialty/suisen/` のハブ導線に固定表記。
- 志望理由書800字: 結論100・具体経験250・大学の学び250・進路200＝800 の表を `/study-guides/shibou-riyusho/` に追加（600字=75・188・187・150、1,000字=125・312・313・250 の按分も明記）。
- `facts.json` に `suisenFacts`（hyoteiHeikin／shibouRiyusho800／kounaiSenkou／schedule／guides）を新設。`llms-full.txt` に「## 推薦・総合型の固定表記（そのまま引用できる定義と表）」を追加。
- Q&Aは **90→95問**（評定平均の計算／足りないときの3択／校内選考の時期と基準／対策を始める時期／不合格・辞退・合格取消）。`llms.txt`・`llms-full.txt`・`facts.json`・`.md` 289本を同一正本から同期。

## 4. 導線

- `/specialty/sogogata/`・`/specialty/suisen/` に「評定・校内選考・時期・費用から探す」ハブ節（5本＋各1行の説明＋評定平均と800字の定義）を新設。
- `tools/related_links_r31.py` の HUBS に5本を追加し、`/specialty/sogogata/`・`/specialty/suisen/` の「あわせて読む学習ガイド」も再生成。新設5本には OVERRIDES で関連4本を固定。
- 学校別5ページ（`/specialty/todai-bunkei/`・`kyodai`・`waseda`・`keio`・`march`）の関連ページ手前に「推薦・総合型での受験も考える場合」の節を追加（`/specialty/sogogata/`・`/specialty/suisen/`・`/study-guides/sogogata-ippan-ryoritsu/` へ）。
- `/study-guides/` の一覧カード5枚と ItemList（109本）、`/site-map/` の学習ガイド一覧5行を追加。

## 5. 検証（すべてローカルPASS、push前）

- `build.py --check` → SEO checks passed（289 URL・290ページ・289 MD・feed 114・llms-full 220,220字）
- `seo_guard_r17` → errors 0／`validate_release_r23` → 290ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**（56観点も 56/56）
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ／0箇所、`line_cro_r28 --check` → 更新0、`line_cro_r27 --check` → 更新0
- `related_links_r31 --check`・`guides_itemlist_r31 --check`（109本）・`r40`〜`r50` の各リンクツール `--check` → 変更0
- PC幅の表はみ出し: 新設5ページの表の推定最小幅（分割不能トークン基準）は最大**152px**（しぼうりゆうしょの800字表）。本文幅744pxに収まり、はみ出し0件。

## 6. 線引き

料金5プラン・単発添削3,000円・スポット相談60分12,000円・年間一括・特商法・プライバシー・オンライン専業は不変。合格実績は標準表記（累計50人以上・個別の実績は謳わない）のまま。合格最低点・得点率・合格保証は書かず、他塾の評価・順位づけもしない。塾費用は「公開料金でよく見られる範囲」として幅で示し、特定の塾名を出していない。

## 7. 申し送り

- ローカルコミットは `repos/A` の第31弾コミット（第30弾 `1b7f950` の上）と `repos/add-2` の記録コミット。**push・IndexNowは未実施**。確認時点の `origin/main` は `b28dded`。
- **注意**: `tools/normalize_seo.py` を全ページに流すと、`last-modified` が2026-09の値に戻り、JSON-LDの並びとFAQ文言が現行ヘッドと食い違う（289ページが差分になる）。今回も一度実行してしまい、`git checkout -- public/` で全戻ししてから作業をやり直した。以後、通常の改稿では流さず、必要な項目だけを個別に直すこと。
- 次弾候補: (1) 推薦の学校別（東大推薦・早慶総合型・MARCH総合型・医学部推薦）の専用節、(2) 「評定平均 足りない」「校内選考 基準」の語で月度実測（インデックス後）、(3) 保護者向けの推薦記事（費用・同意・専願の判断）、(4) 不登校・通信制からの推薦導線（既存セグメントページとの接続）。

# 第32弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第32弾（ローカル待機）：学校別/保護者推薦・千葉大刷新・AIO100問化」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため）。`git ls-remote origin main` の結果は `b28dded`（第24弾）で、リモートに新規コミットはない。

## 1. 千葉大学 `/specialty/chiba/` を要項から全文刷新（`tools/r54_chiba.py`・冪等）

一次情報: 千葉大学「令和9年度 入学者選抜要項」（令和8年7月・82ページ、`R9senbatsuyoukou.pdf`）。PDFを取得し、募集人員（4〜9ページ）、個別学力検査等の出題教科・科目（18〜26ページ）、配点（30〜31ページ）、日程（2ページ）を画像でも確認して転記した。

- 募集人員: 前期**1,715人**・後期**291人**・総合型194人・学校推薦型90人・園芸産業創発学プログラム10人・社会人若干名（入学定員2,300人）。学部別は国際教養83/－、文学125/18、法政経290/65、教育256/－、理学142/50、工407/104、情報70/－、園芸133/29、医学83/15、薬70/10（薬科学科）、看護56/－（前期/後期、検算assert済み）。
- 共通テスト: 11学部とも**475点**（国語100・地理歴史公民50・数学50・理科50・外国語100・情報25）。地歴公民と理科は「1科目＋2科目」の組み合わせで＊印の配点が動く。英語はリーディング160点＋リスニング40点の200点を素点で扱う。
- 個別学力検査（前期）: 文学部の行動科学550点・歴史学600点・国際言語文化550点を除き多くの学部が**900点**（合計1,375点＝二次65%）。国際教養は「国語300または理科300」「数学300または地歴300」＋外国語300。法政経は国・数・英各300。理学は数学600（数学・情報数理）〜理科550（生物）。工は3グループ（物理200/化学100、150＋150、化学200/物理100）。園芸食料資源経済は数学450・外国語450で理科なし。医学部は**1,000点（面接100）**で合計1,475点。看護は理科500・外国語300・面接100。
- 教育学部: 個別1,000点でコース別。小学校＝国300・数300・面接200、国語科＝国300・数150・専門適性300・外250、数学科＝数500・理100・専門適性250・外150、音楽/図工美術/保健体育は実技500/300/300、英語教育はライティング200、養護は保健体育300＋面接100。
- 後期: 文学行動＝小論文400（875）、文学歴史＝小論文300＋面接100（875）、法政経＝総合テスト400（875）、理学＝数学300〜理科450（675〜925）、工＝数学・理科700（1,175）、園芸＝理科400（875）、医学部＝個別1,000（1,475）、薬科学＝理科300（775）。
- 日程: 出願1/25〜2/3、前期2/25・26（26日は教育・医・看護）、後期3/12・13（13日は医）、発表3/9・3/20、手続3/15・3/27。第1段階選抜の発表は2/9・2/27。
- 2段階選抜の予告倍率: 法政経 前期3.5倍・後期13倍、医学部 一般枠3倍・7倍、千葉県地域枠3倍。**教育・工・情報・医学・看護は、個別の教科・科目が受験者平均点未満だと不合格となることがある**（要項の合否判定基準）。同点者は文学部・法政経・工・情報・医学・薬学で個別得点上位を優先。
- 医学部: 一般枠80＋千葉県地域枠3（前期）・後期15・推薦2。地域枠は入学確約・修学資金（月15万円・6年1,080万円・1.5倍勤務で返還免除）・辞退原則不可・地域医療関連科目必修。薬学部は前期70を一括募集し3年次に薬学科40/薬科学科30へ配属、後期は薬科学科のみ10。
- 構成: 表**9枚**・FAQ**8問**＋FAQPage・LINE CTA（ヘッダー・本文中・比較表下・追従バー）・要点ボックス・4教科添削ガイド連動・併用3型・単発メニュー。生成後に `line_cro_r27.apply_page`＋`line_cro_r28.apply_page` を**このページにだけ**当てた。

## 2. 学校別の推薦・総合型セクション（`tools/r54_suisen_r32.py`・冪等）

各ページに `section id="suisen-*"` を追加（表1枚＋FAQへの導線＋推薦5ガイドへの文脈リンク）。

- `/specialty/todai-bunkei/`: 東大の学校推薦型選抜。全体100人程度（法・経済・文各10、教育・教養各5、工30が最大）。3段階（書類→12月の面接等→共テ）で**共テは概ね8割以上が目安**、指定科目を1つでも未受験なら合格者にならない。数字の成績基準は法学部（学年全体で原則上位5%）と経済学部（指定教科で校内上位10%）だけ。出願10/15〜11/6、1次発表12/1、面接等12/12・13、最終2/10、手続2/11〜17。1校4人まで（男女各3）。**推薦に不合格でも一般選抜は受けられるが、前期の出願は1月下旬〜2月上旬で先に締まる**（公式Q&A）。
- `/specialty/waseda/`: 地域探究・貢献入試（旧 新思考入試〈地域連携型〉）＝6学部で各若干名。出願9/1〜9/10、1次書類（課題レポート4枚・5項目）、2次総合試験120分（10/25）、最終は共テ3教科300点で**240点以上**。学部併願不可・専願ではない・生成AI利用は不正行為になり得る。他方式（社会35・創成約25・国際教養AO95・スポーツⅢ群60・FACT・先進理工特別・JCulP15）の表。**2028年度以降の募集停止**を明記。
- `/specialty/keio/`: 総合型は文・法・理工・SFC・看護医療の6学部（経済・商・医・薬はなし）。FIT入試＝法律・政治学科 各A・B合計で最大80人、A方式は実績、B方式は7地域ブロック・評定4.0以上、出願8/3〜9/3、2次9/19（A）・9/20（B）、合格11/2、共テなし。文学部 自主応募制120人・評定4.1・総合考査Ⅰ120分＋Ⅱ60分・11/22。SFC AOは各150人・書類と面接・共テなし。
- `/specialty/march/`: 呼び名の違い（明治＝特別入学試験、青学＝自己推薦、立教＝自由選抜、中央＝特別入試、法政＝自己推薦・公募推薦）と実施学部、2026年の出願期間（9/1〜10/23）。評定・英語資格は方式・学科ごとに違うため要項の一覧から拾う順を書いた。
- `/specialty/igakubu-buntan/`: 医学部の推薦・地域枠。千葉大の千葉県地域枠を実例に、募集人員・出願要件・共テ950点・2段階選考・共テ基準（前期一般枠の平均点／概ね80%）・修学資金・辞退不可・必修単位増を表にし、出願前に確かめる5点を整理。私立医学部の推薦にも触れた。

## 3. 保護者向けガイドの新設 `/study-guides/suisen-hogosha/`

「子ども 推薦 反対」「推薦 塾 費用 保護者」「指定校 取らせる」「推薦 デメリット」「専願の同意」に対応。H1「子どもが推薦を希望したとき。反対する前に、確かめる5点。」で、①推薦4種類と合格後の拘束 ②反対したくなる理由と確かめる事実 ③費用4項目（検定料・入学金・塾・共テ） ④専願の同意 ⑤指定校を取らせる判断 ⑥子どもと決める4点。表3枚・FAQ6問＋FAQPage・出典（文科省／国立大学協会／慶應文学部の検定料35,000円）。`line_cro_r27/r28` をこのページにだけ適用し、`related_links_r31` で関連4本を接続。

## 4. 通信制・不登校からの推薦導線

`/specialty/tsushin-kou/`・`/specialty/futoukou-hokenshitsu/` に「推薦・総合型で受験する場合」の節を追加。評定の計算（履修科目数が少ないと1科目の影響が大きい）、欠席日数の扱い（通信制・不登校で全日制と同じ基準では測られない）、指定校の枠、総合型での活かし方（評定基準のない方式）、体調に合わせた準備を、既存のガイド・専門対策へ接続した。

## 5. AIO

`facts.json` のQ&A **95→100問**（千葉大の募集人員と配点／東大推薦の仕組み／早稲田 地域探究・貢献入試／慶應 FIT入試／医学部の地域枠）。`suisenFacts` に `schoolSuisen`（東大・早稲田・慶應・医学部・MARCH）と `hogosha` を追加。`llms-full.txt` に「### 学校別の推薦・総合型（2027年度の募集要項）」と「### 保護者が推薦・総合型を判断するときの5点」を追加し、`llms.txt`・`llms-full.txt`（228,369字）・`.md` 290本・`facts.json` を同一正本から同期。`/study-guides/` の一覧カード1枚と ItemList（110本）、`/site-map/` 1行を追加。

## 6. 検証（すべてローカルPASS、push前）

- `build.py --check` → SEO checks passed（290 URL・291ページ・290 MD・feed 115・llms-full 228,369字）
- `seo_guard_r17` → errors 0（sitemap 290）／`validate_release_r23` → 291ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**（56観点も 56/56）
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ／`line_cro_r28 --check` → 更新0／`line_cro_r27 --check` → 更新0ページ
- `related_links_r31 --check`・`guides_itemlist_r31`（110本）→ 変更0（冪等）
- PC幅の表はみ出し: 千葉大9枚・保護者ガイド3枚・学校別5節の表は、折り返し可能な最小幅（分割不能トークン基準）で本文幅744pxに収まることを確認（nowrapセルは数字・短い学部名のみ）。長い学部名・方式名は折り返し可にした。

## 7. 線引き

料金5プラン・単発添削3,000円・スポット相談60分12,000円・年間一括・特商法・プライバシー・オンライン専業は不変。募集人員・配点・日程・科目・選考方法は要項の記載だけを転記し、要項にない数値（試験時間、面接の配点や評価の重み、FIT入試の合格者数の内訳など）は書いていない。合格最低点・得点率・合格保証は書かず、他塾の評価もしない。合格実績は標準表記（累計50人以上・個別の実績は謳わない）のまま。

## 8. 申し送り

- ローカルコミットは `repos/A` の第32弾コミット（第31弾 `8162d88` の上）と、`repos/add-2` の記録コミット。**push・IndexNowは未実施**。確認時点の `origin/main` は `b28dded`（第24弾）。
- 黒田さんの承認後、第25〜32弾を1回でpushし、代表URL（`/specialty/chiba/`・`/study-guides/suisen-hogosha/`・学校別5ページ）のHTTP 200・IndexNow両エンドポイント・実ブラウザのスクリーンショットを取る。
- 次弾候補: (1) 早稲田の学部別ページに地域探究・貢献入試の学部別要件を広げる、(2) 千葉大の学部別ページ（文学部・法政経・教育・理学・工・園芸・看護）を要項から新設、(3) 「千葉大学 配点」「東大 推薦 評定」の語で月度実測（インデックス後）、(4) 医学部の地域枠を都道府県別に整理（千葉県以外の1〜2県）。

# 第33弾（2026-11-29・ローカルコミット済み・push待機）

`plan.md`「サイト実測改善 第33弾（ローカル待機）：MARCH5校要項強化・進路指導資料・AIO104問化」の実施記録。**push・IndexNowは未実施**（Netlifyクレジット節約と再停止防止のため）。確認時点の `git ls-remote origin main` は `b28dded`（第24弾）で、リモートに新規コミットはない。

## 1. MARCH5校の個別ページに2027年度要項の要点を新設（`tools/r55_march_r33.py`・冪等）

対象は `/specialty/meiji/`・`/specialty/aoyama-gakuin/`・`/specialty/rikkyo/`・`/specialty/chuo/`・`/specialty/hosei/`。各ページの「対策の進め方」の前に `section id="yousoku"` を置き、目次にも1項目を追加した。表は `guide-table`（`table-scroll` 内）で、要項の記載だけを転記した。

- **明治大学**: 2027年度一般選抜要項（`2027-meiji_guidelines.pdf`・72ページ）を取得し、募集人員（5ページ）と学部別の時間割・配点（8〜10ページ）を転記。学部別は法学部330名（英150・国100・地歴公民100＝350点）、商学部495名＋英語4技能30名（350点）、政治経済105・270・80名（350点）、文学部は専攻ごと20〜70名（国100・英100・地歴100＝300点）、経営学部342名（国100・英150・共通テスト選択100＝350点）、情報コミュニケーション332名（300点）。全学部統一（2月5日）は法学部100名・商学部80名・政治経済20/45/20名・文学部6〜18名・経営27名＋英語4技能3名・情コミ25名。英語4技能は学部別が商・経営・国際日本、全学部統一が農・経営・国際日本・総合数理で、学部別の英検はCSE2.0 1980以上（2級合格相当、合否不問）、全学部統一は2級合格かつ1980以上（準1級以上は基礎得点満点）。経営学部は学科所属が2年次から。
- **青山学院大学**: 2027年度入学者選抜要項（2026年11月11日公開・60ページ）と経営学部の変更告知（2026年9月9日更新）。全学部日程（2月7日）は英語150・国語100・選択100＝350点（文学部の日本文学・史・比較芸術は国語150で400点）。個別学部日程の経営学部はA方式約140名・B方式約30名（マーケA約75・B約15）、**独自問題を「総合問題」90分150点に変更**し、A方式は共テ国語100・選択100・英語50、B方式は数学150・英語50・選択50との合計400点。出願1月6日〜18日（書類21日必着）、発表2月15日、手続2月22日。
- **立教大学**: 2027年度一般入試・共通テスト利用入試の入試要項（2026年11月2日公開・67ページ）から、一般入試の募集人員と配点（30〜34ページ）を転記。文学部550点（国200・選択150・英200）、史学科600点、法学部500点（法173・国際ビジネス43・政治58名、別にグローバル5名）、経営350点、社会300点、観光550点、異文化コミュニケーション550点。英語は資格・検定か共テ英語の高い方（4技能・2025年1月以降・複数可・統計的処理）、**文学部2月11日のみ独自英語**（リスニングなし）、グローバルコースは出願条件（英検2,450点＋speaking557など）と国語・選択200点。選択科目は偏差値法。
- **中央大学**: 2027年度入学試験要項（一般選抜・68ページ）から、5学部共通選抜（2月9日）3教科350点、学部別一般方式（A 2月11日・B 2月13日）法学部350点（国際企業400）・経済350・商350・文350（日本史/心理/学び300、国文400）・総合政策350、理工3学部300点（基幹数学科400、社会理工ビジネスデータ350）。募集人員は法学部457名（法律269・国際企業60・政治128）・経済476・商500・文407・総合政策60・基幹186・社会理工142・先進215、5学部共通は法30・経済80・商70・文44・総合政策50。2027年度から商・文の英語外部試験利用でスコアを150点に換算して加算、経済学部は4→2学科再編・共テ併用廃止・英語外部は1日程。
- **法政大学**: 2027年度一般選抜入学試験要項（2026年11月9日公開）と2027年度入試の変更告知。A方式3科目350点（英150・国100・選択100、法学部国際政治は英200で400点、文学部300点の学科あり、理系は英150・数150・理150＝450点）、T日程2科目250点（2月5日・14学部・文系最大10学部併願）、英語外部試験利用は1科目100点、共テ利用B 400点・C 850点。**物理の出題範囲の限定を撤廃**、日本史・世界史は探究のみ、GISは英語120点・外部利用廃止・C方式新設、航空操縦学専修は募集停止、TOEFL iBTの基準改定。募集人員の例は法律AⅡ186名・T37名、経営AⅠ148名・T30名。

各ページにFAQを2問ずつ追加（計10問）し、画面の `details` から FAQPage の `mainEntity` を作り直して同期した（各ページ6問）。推薦・総合型への導線として `/specialty/march/#suisen-march` と推薦5ガイド・保護者ガイドへ文脈リンクを置いた。出典PDFのURLを各節の末尾に明記し、合格最低点・得点率・合格保証は書いていない。

## 2. 学校関係者・進路指導向け1枚PDF（`tools/make_school_guide_r33.py`）

`public/downloads/kuroda-juku-school-guide-r33.pdf`（A4・1ページ・**62,730バイト**）。概要（東大教育学部卒・黒田清友が全回担当・オンライン専業・教室なし・対象と科目）、指導の内容（90分授業・30分面談・答案添削・小論文/面接）、料金（5プラン24,000〜104,990円、単発添削3,000円、スポット相談12,000円、年間一括2か月分無料）、生徒・保護者からの相談、学校関係者との連携（単発添削から・情報は同意の範囲・教材を大量追加しない）、進路指導でよく聞かれる3点、連絡先と注記。料金は `build.py` の `PRICING` と同じ値のみ。日本語フォントは IPAゴシックを、この1枚で使う文字だけにサブセットして埋め込み、100KB以下に収めた（reportlab・`pageCompression=1`）。`/for-parents/` の「この案内を、必要なご家庭へ伝える」節からリンクした。

## 3. AIO

`facts.json` のQ&A **100→104問**（明治の学部別配点／青学経営の総合問題／立教の英語の扱い／MARCH5校の2027年度変更）。`llms-full.txt` に「### MARCH5校の2027年度一般選抜（募集人員・配点・変更点）」を追加し、5校の表と補足、出典5本を載せた。`llms.txt`・`.md` 290本・`facts.json` を同一正本から同期（llms-full 103,221字）。

## 4. 検証（すべてローカルPASS、push前）

- `build.py --check` → SEO checks passed（290 URL・291ページ・290 MD・feed 115・llms-full 103,221字）
- `seo_guard_r17` → errors 0（sitemap 290）／`validate_release_r23` → 291ページ通過
- `seo_aio_meo_audit` → **PASS 82 / WARN 0 / FAIL 0**（56観点 56/56）
- `seo_deep_audit_r32` → **PASS 62 / WARN 0 / FAIL 0**
- `table_class_r34 --check` → 0ページ／`line_cro_r27 --check` → 更新0／`line_cro_r28 --check` → 更新0
- `related_links_r31 --check` → 0ページ／`guides_itemlist_r31 --check` → 変更0（110本）
- PC幅の表はみ出し: 新設5表の推定最小幅は明治267px・青学169px・立教174px・中央92px・法政105pxで、本文幅744pxに収まる（nowrapは「330名」など短い数値だけ）

## 5. 線引き

料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。募集人員・配点・日程・科目・変更点は要項の記載だけを転記し、要項にない数値（合格最低点、得点率、偏差値法の計算式、換算の詳細）は書いていない。他塾の評価もしない。

## 6. 申し送り

- ローカルコミットは `repos/A` の第33弾コミット（第32弾 `9c28ec7` の上）と `repos/add-2` の記録コミット。**push・IndexNowは未実施**。確認時点の `origin/main` は `b28dded`（第24弾）。
- 黒田さんの承認後、第25〜33弾を1回でpushし、代表URL（`/specialty/meiji/`・`/specialty/aoyama-gakuin/`・`/specialty/rikkyo/`・`/specialty/chuo/`・`/specialty/hosei/`・`/for-parents/`）のHTTP 200、PDFの配信、IndexNow両エンドポイントを確認する。
- 次弾候補: (1) 明治・青学・中央・法政の学部別ページ新設（法学部・経営学部など）、(2) 法政の入試ガイドPDFから学科別募集人員の一次確認、(3) 学校関係者向けPDFの英字版・QR付き版、(4) 進路指導向けに「単発添削の依頼票」1枚。

## 第34弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第34弾-ローカル待機-早稲田学部別推薦追記-併願校と過去問/plan.md`）: 「早稲田学部別推薦追記・併願校と過去問ガイド新設・AIO108問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r56_waseda2027_r34.py`（早稲田8学部＋ハブ修正）と `tools/r57_guides_r34.py`（ガイド2本＋導線）。

1. **指示との差異（1点）**: 計画の例①「`/study-guides/heiganko-erabikata/`（併願校の選び方：チャレンジ・実力相応・安全校の組み方、共テ利用と一般の使い分け、入学金締切）」は、既存の `heiganko-kimekata`（併願校の決め方＝役割3つ・日程・費用・レベルの3手順）、`kyotsu-riyo-nyushi`（共テ利用の仕組みと併願戦略）、`gokaku-happyo-tetsuzuki`（入学金と期限）と内容が重なるため**新設しなかった**。代わりに、同じ大学受験の主要テーマで受け皿がなかった `/study-guides/kou3-nenkan-schedule/`（高3の年間スケジュール）を新設し、併願校の確定時期・入学金の期限の重なりはこのページから既存3ページへ渡す形にした。例②の赤本は計画どおり `/study-guides/akabon-kakomon-tsukaikata/` に新設。
2. **早稲田8学部**（`waseda-hogaku`／`kyoiku`／`bungaku`／`bunka-koso`／`seikei`／`shogaku`／`shakai-kagaku`／`kokusai-kyoyo`）: 各ページに「2027年度の推薦・総合型（学部名）」節＋FAQ2問＋FAQPage同期。`waseda-eigo` は学部別ではなく英語の科目別ページのため対象外。
   - 地域探究・貢献入試（法・教育・文化構想・文）: 出願2026年9月1日〜10日（消印有効）、1次書類10月9日、2次検定料10月9日〜19日、2次選考10月25日12:00〜14:00（120分）、共テ成績請求チケット12月1日〜1月6日、共テ1月16日・17日、最終合格発表（法2月11日・教育2月12日・文化構想と文2月10日）、第1次振込2月18日〜24日、書類提出3月12日、第2次振込3月24日。評定平均の基準なし・既卒可、学部併願不可・専願でない、課題レポートはPC作成4枚以内＋別紙2枚、生成AIは不正行為の可能性、10月25日は国際教養AOと同日。共テ3教科300点で240点以上（各学部の科目・換算を表にした）。
   - 教育学部は**6専修等に限定**（生涯教育学専修・教育心理学専修・初等教育学専攻・国語国文学科・地理歴史専修・地球科学専修）。共テは2パターン（外国語・国語・地歴公民/数学型と、外国語・数学・理科型）で、初等教育学専攻のみ高い方を自動採用。
   - 文化構想: 地域探究に加え**JCulP日本学生入試15名**（出願9月上旬・1次11月中旬・英語面接12月上旬・最終12月、英検CSE2,300／TOEFL iBT 72／IELTS 5.5など）。独自入試でないとJCulPに所属できないこと、2028年度から使える英語テストが英検・IELTS・TOEFL iBTの3つになる点も明記。
   - 政治経済・商: 日本語プログラムに独自の総合型がなく、地域探究も対象外。使える入試制度の表に整理。**商学部は2027年度に大学入学共通テスト利用入試がない**（共テ利用は政経・法・社学・国教・人間科学・スポーツ科学の6学部）ため、その旨と、英語以外の外国語を選んだときだけ共テ得点を使う仕組みを書いた。
   - 社会科学部: 全国自己推薦35名（7ブロック各5名程度）。評定平均4.0以上・欠席45日以内・活動実績1つ以上・英語4技能スコア、出願9月25日〜10月1日、1次11月13日、2次11月22日（小論文・面接）、発表12月11日、第1次手続12月14日〜21日（728,900円）、検定料35,000円。
   - 国際教養: AO4月入学・国内選考95名。TAO入力9月1日10:00〜9月8日15:00、書類郵送9月8日まで、筆記審査10月25日13:00〜16:30（Critical Writing 120分＋日本語エッセイ30分）、発表11月23日、面接なし、検定料35,000円、2027年度から「共通テスト＋英語4技能テスト利用方式」を新設。
3. **早稲田ハブの修正（事実誤り2件＋注記）**: ①「2028年度以降、この入試は募集を停止」→ 募集停止が発表されているのは**スポーツ科学部のみ**（2026年1月13日）。②先進理工学部 特別選抜の対象学科を入学センターの記載（化学・生命化学科・応用化学科・生命医科学科・電気・情報生命工学科）に修正。③スポーツ科学部の総合型Ⅰ群・Ⅱ群（非公募）・スポーツサポート歴入試に触れる注記を追加。
4. **新設ガイド2本**: 赤本（`akabon-kakomon-tsukaikata`）は教学社公式FAQと商品ページから、年度切替が毎年4月下旬・収録1〜7年分・東大文科2027年版が2020〜2026年度／岩手大が2024〜2026年度・難関校過去問シリーズは10〜25年分・総合型と推薦は非掲載・配点は推測しない、を根拠に、何年分・年度の順・復習ノート4欄・添削の回し方・やりっぱなし防止を整理。年間（`kou3-nenkan-schedule`）は共テ出願9月15日〜10月2日（検定料3教科以上18,000円／2教科以下12,000円）、国公立出願1月25日〜2月3日、前期2月25日・発表3月6日〜10日・手続3月15日、後期3月12日以降・発表3月20日〜24日・手続3月27日、追加合格3月28日〜31日、公立中期3月8日以降、推薦・総合型の結果2月10日まで、を軸に月別の表にした。カードと `/site-map/`、ItemList 112本を同期し、`kakomon-start-timing`・`kakomon-score-stuck`・`todai-kakomon-review`・`heiganko-kimekata`・`shutsugan-tetsuzuki`・`kyotsu-2027-yoso`・`university-study-plan`・`/specialty/march/`・`/specialty/todai-bunkei/`・`/specialty/waseda/` からリンク（各ガイドの被リンク8本）。
5. **AIO**: `facts.json` のQ&A 104→**108問**（赤本の収録年数／赤本に推薦・総合型の過去問は載らない／共テの出願期間と検定料／国公立の前期・後期と手続の締切）。`llms.txt`・`llms-full.txt`（104,981字）・`.md` 292本を同期。
6. **検査（すべてローカルPASS）**: `build.py --check`（292 URL・293ページ・292 MD）／`seo_guard` errors 0／`validate_release` 293ページ／`seo_aio_meo_audit` **82/82**／`seo_deep_audit_r32` **62/62**／`table_class` 0件／`line_cro_r27 --check` 0・`line_cro_r28 --check` 0／ItemList 112本。PC幅の表はみ出しは推定最小幅の最大574px（早稲田ハブの既存表）で本文幅744pxに収まる。
7. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書かず、他塾の評価もしない。
8. **申し送り**: ローカル `main` は本コミット（第33弾 `3557340` の上、**push待ち**）。確認時点の `origin/main` は `b28dded`（第24弾）で新規コミットなし（`git ls-remote origin main` と `gh api` の両方で確認）。黒田さんの承認後に第25〜34弾を1回でpushし、代表URL（`/specialty/waseda/`・`/specialty/waseda-shakai-kagaku/`・`/specialty/waseda-kokusai-kyoyo/`・`/study-guides/akabon-kakomon-tsukaikata/`・`/study-guides/kou3-nenkan-schedule/`・`/facts.json`）のHTTP 200とfacts 108を確認する。
9. **作業上の注意（記録）**: 検証中に `tools/line_cro_r28.py` を `--check` なしで1回実行してしまい、無関係な5ページ（`keio`・`nagoya`・`mensetsu-taisaku`・`kyotsu-english-time`・`kyotsu-winter-break`）に差分が出た（うち `mensetsu-taisaku` は既存の節が置き換わる形）。いずれも `git checkout` で元に戻し、今回のコミットには含めていない。以後、全ページ一括の適用は行わず、新設・改稿ページにだけ `apply_page` を当てる。

## 第35弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第35弾-ローカル待機-慶應学部別推薦追記-早稲田人科スポ科/plan.md`）: 「慶應学部別推薦追記・早稲田人科スポ科新設・AIO112問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r58_keio_suisen_r35.py`（慶應5ページ＋ハブ）と `tools/r59_waseda_pages_r35.py`（早稲田2ページ新設＋導線）。

1. **慶應の学部別ページに2027年度の推薦・総合型を追記**（`id="suisen2027"`＋目次＋FAQ2問＋FAQPage同期）
   - 法学部: FIT入試A方式（実績・自己推薦書、評定の数値基準なし）とB方式（外国語・数学・国語・地理歴史・公民と全体がすべて4.0以上、評価書、7地域ブロック各学科最大10名程度）。出願はWeb 8/3 10:00〜9/3 17:00＋郵送9/1〜9/3、1次9/15、2次A 9/19・B 9/20（三田）、発表11/2、手続11/27〜12/11。2次はAが模擬講義50分→論述45分→口頭試問約15分、Bが総合考査Ⅰ・Ⅱ各45分（各400字程度）→面接約10分。2028年度からの新FIT入試（A・B統合、全体3.7以上、地域ブロック廃止）は2025/12/23告知の予告として明記。
   - 文学部: 自主応募制120名、全体4.1以上、現役のみ（既卒・高認不可）、Web 10/1〜10/20・郵送10/16〜10/20、11/22日吉で総合考査Ⅰ120分（小論文形式＋英・独・仏作文）・Ⅱ60分、発表11/27、手続11/27〜12/11。文学部に指定校推薦がないことも明記。
   - SFC: AO入試（2026夏秋AO）総合政策・環境情報各150名（4月・9月・各期合計）、評定基準なし、オンライン8/3〜9/1、郵送9/1〜9/2、1次発表10/8、面接は総合政策10/17・18／環境情報10/24・25で30分程度、発表11/2、手続12/1〜1/7（予定）。書類の構成（志望理由2,000字・自由記述A4 2枚・第三者評価2名など）、同一期の両学部併願不可、冬AO（GIGA）の別枠、1次免除も記載。
   - 経済学部・商学部: 日本語の総合型はなく、学校推薦型は指定校推薦のみ（入試制度一覧）。指定校は非公表で在籍校の進路指導で確認する点、経済はPEARL、商は論文テストが一般選抜の中の方式である点、商は2027年度に共テ利用入試がない点を整理。
2. **慶應ハブ（/specialty/keio/）に10学部の有無一覧を新設**（`id="suisen-all"`）。総合型は文学部・法学部・理工学部・SFC・看護医療学部の6学部、指定校推薦は経済・法・商・理工・薬学科。ページを持たない理工学部（分野志向型入試＝電気情報・数理科学 各最大10名程度、化学 最大4名程度、出願10/1〜10/6、1次10/30、2次12/5、化学は3次12/6、発表12/11、全体4.1以上・数学理科4以上が望ましい）と看護医療学部（AO A方式＝評定基準なし・活動報告書／B方式＝全体4.5以上・志望理由書と学習計画書、出願9/15〜9/17、1次10/16、面接10/24、発表11/2、A・B併願不可）を追記。医学部・薬学部に日本語の総合型がないことも明記。
3. **早稲田の未作成学部2ページを新設**
   - `/specialty/waseda-ningen-kagaku/`: 一般選抜4方式（国英型＝共テ60＋本学英語50・国語40、数英型＝共テ60＋本学英語50・数学40、数学選抜＝共テ140＋数学360、共テ利用500）の募集人員・配点・日程、選択科目の自動採用と第1/第2解答科目の扱い、FACT選抜（3学科で若干名、全体3.9・理国4.1など、出願9/1〜9/8、1次9/25、2次10/10の論述120分・面接20分、最終11/1、検定料1次10,000円・2次25,000円、2027年度の事前課題＝カメラオブスキュラのレポートA4片面5〜10ページ、志望理由書1,200〜1,500字自筆）、地域探究・貢献入試（6学部・学科単位で若干名・共テ240/300）、指定校推薦130名程度（出願11/1〜11/9・面接11/21・発表12/17）。
   - `/specialty/waseda-sports/`: 一般選抜（共テ200＝英語100＋国語または数学ⅠA 100、総合問題120分100、計300、150名、2/23、発表3/3、手続3/10・3/12・3/24。地歴・理科は使えない）、共テ利用2方式（共テのみ400点・20名／共テ＋競技歴＝共テ400＋競技歴150の550点・75名、発表2/16）、総合型Ⅰ群（若干名・事前セミナーと個別面談が必須）・Ⅱ群（非公募）・Ⅲ群（60名、出願9/15〜9/28、2次11/14、評定3.5以上・JOC正加盟/JPC加盟/学部認定種目で全国大会出場以上）・スポーツサポート歴（若干名、出願9/7〜9/11、口述11/14、共テが最終選考、現役〜一浪）、地域探究が2027年度で最後（2028年度以降募集停止・2026/1/13）、指定校推薦なし（13学部で社学とスポ科のみ）。
   - 両ページとも `mid_cta`＋`line_cro_r28.apply_page` を新設ページだけに適用（全ページ一括は未実行）。ハブ `/specialty/waseda/` の学部カードと推薦節、`/specialty/` の早稲田カード、`/site-map/`、ItemList（103件）を同期。
4. **AIO**: `facts.json` 108→**112問**（人間科学部の一般選抜／FACT選抜／スポーツ科学部の一般・共テ利用／スポーツ科学部の総合型）。`llms.txt`・`llms-full.txt`（106,554字）・`.md` 294本を同期。
5. **検査（すべてローカルPASS）**: `build.py --check`（294 URL・295ページ・294 MD・feed 117）、`seo_guard` errors 0、`validate_release` 295ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links` 0、`guides_itemlist` 112件不変。PC幅の表はみ出しは、新設表のnowrapセルの最大が152px（Ⅲ群の方式名）で、列幅164pxに収まり、表の推定最小幅は最大約505px（本文幅744px）。
6. **作業上の修正**: 商学部の追記から `#exam2027`（商学部ページには未設置）への社内リンクが死んでいたため、`/specialty/keio/#exam2027` に付け替えた（`validate_release` の指摘で発見）。慶應5ページの共通リード文が「法学部の記載」に固定されていたため、学部名を差し替える形に直した。
7. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。
8. **申し送り**: ローカル `main` は本コミット（第34弾 `2b8324c` の上、**push待ち**）。確認時点の `origin/main` は `b28dded`（第24弾）で新規コミットなし（`git ls-remote origin main`）。黒田さんの承認後に第25〜35弾を1回でpushし、代表URL（`/specialty/keio/`・`/specialty/keio-hogaku/`・`/specialty/waseda-ningen-kagaku/`・`/specialty/waseda-sports/`・`/facts.json`）のHTTP 200とfacts 112を確認する。次弾は早稲田の理工3学部・政治経済の学部別ページ、慶應の理工・看護医療の単独ページ、スポーツ科学部の2028年度変更の追跡。

## 第36弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第36弾-ローカル待機-早稲田理工-慶應理工ページ新設とai/plan.md`）: 「早稲田理工・慶應理工ページ新設とAIO116問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r60_waseda_keio_rikou_r36.py`（2ページ新設＋導線＋ハブ修正）。

1. **`/specialty/waseda-rikou/` 新設**（早稲田大学 基幹理工・創造理工・先進理工）
   - 3学部共通：2027年度は2月16日に同一問題で実施、併願不可、数学120分120点・理科120分120点（1科目60点）・英語90分120点＝360点、共通テストと英語4技能テストは不使用、出願2027年1月6日〜19日、発表2月27日、手続3月5日・3月12日・3月24日、1科目でも欠席すると合否対象外、時間割9:40/13:00/16:00。
   - 基幹理工：学系1 45名・学系2 140名・学系3 90名・学系4 45名（計320名）。理科パターンは学系1・4がA/B/C、学系2・3はAのみ。2年次の進級先と定員（数学科50・応用数理30／機械科学・航空宇宙140・電子物理システム80・応用数理15／情報理工70・情報通信70・応用数理15／情報理工10・情報通信10・表現工60）、学系4の得意科目選考、学科配属は希望優先で集中時は1年次成績。
   - 創造理工：建築80・総合機械工80・経営システム工70・社会環境工50・環境資源工35（計315名）、理科は物理・化学のみ。建築は2月17日10:00〜12:00の空間表現120分40点で合計400点、欠席は合否対象外、黒鉛筆・消しゴムのみ（シャープペン・定規・スケッチ用具不可、ケント紙は大学用意）。得意科目選考の指定科目を学科別に記載。
   - 先進理工：物理30・応用物理55・化学・生命化学35・応用化学75・生命医科30・電気・情報生命工75（計300名）。理科のパターンと傾斜（物理・応用物理＝物理80/化学40、化学・生命化学＝化学80/物理40、応用化学＝化学80＋他40、生命医科・電気情報生命＝60/60）、第二志望は同一理科パターンのみ、補欠は第一志望学科のみで第二志望合格は取り消し。
   - 特別選抜：2027年度の募集は**応用化学科・生命医科学科の2学科**（2026年度以降、他4学科は募集停止＝2024/3/22の理工学術院公示）。7方式ごとに若干名、出願2026年9月24日〜10月1日、1次（書類）11月3日、2次（学科別面接・西早稲田）11月21日、最終12月18日、手続12月18日〜2027年1月18日、志望理由書2,000字以内、数学Ⅰ〜Ⅲ・A〜Cの履修と学科別の理科履修。
2. **`/specialty/keio-rikou/` 新設**（慶應義塾大学 理工学部）
   - 学門A 130名・B 110名・C 140名・D 140名・E 130名（計650名）、学門の併願不可、全学門で同一問題、合格者は学門別。理科200点（物理100・化学100）・数学150点（120分）・外国語150点（90分）＝500点、共通テスト不使用。第1時限10:00〜12:00理科、第2時限13:20〜15:20数学、第3時限16:10〜17:40外国語。出願登録2026年12月24日10:00〜2027年1月18日17:00、試験2月12日、発表2月24日。
   - 11学科の一覧と、学門A〜Eから2年次に進級できる学科・おおよその割合（A＝物理20/物理情報工40/電気情報工20/機械工20、B＝電気情報工30/情報工25/物理情報工20/システムデザイン工25、C＝情報工30/数理科学30/管理工35/生命情報5、D＝機械工50/システムデザイン工35/管理工15、E＝化学20/応用化学60/生命情報20）、学門を越えた学科配属は各学科約5名まで。
   - 数学の出題範囲（数学Aの図形の性質・場合の数と確率・整数の性質、Bの数列、Cのベクトル・平面上の曲線と複素数平面）、解答用紙の一部マークシート（HB黒鉛筆・プラスチック消しゴム）。
   - 分野志向型入試：電気情報工学科 最大10名程度・数理科学科 最大10名程度・化学科 最大4名程度。出願2026年10月1日〜6日、1次（書類）10月30日、2次（総合審査）12月5日、3次（面接）12月6日、発表12月11日。化学科は2次なしで面接40分、電気情報・数理科学は面接20分。全体4.1以上・数学と理科の全科目4以上が望ましい、数学15単位・理科12単位・英語14単位以上、欠席30日以内、現役（2027年3月卒業見込み）のみ、学科併願と入学後の変更不可、1年次から学科所属。指定校推薦あり（非公表）。フィードバックとして、生物では一般選抜を受けられないことも明記。
3. **導線**: `/specialty/waseda/` の学部カードと `#exam2027` 末、`/specialty/keio/` の学部別リストと `#exam2027` 末、`/specialty/` の早稲田・慶應カード、`/site-map/`、`/specialty/` のItemList（103→105件）を同期。新設2ページだけに `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
4. **ハブの事実修正**: 早稲田ハブの総合型一覧にあった「特別選抜＝化学・生命化学科・応用化学科・生命医科学科・電気・情報生命工学科」を、2027年度の募集学科（応用化学科・生命医科学科。2026年度以降この2学科のみ）に修正した。入学センターの総合型ページには旧4学科の記載が残っているが、2027年度特別選抜要項と2024/3/22の理工学術院公示（物理・応用物理・化学・生命化学・電気・情報生命工は×）を根拠にした。
5. **AIO**: `build.py` の `facts_qa()` に4問を追加し、`facts.json` 112→**116問**。`llms.txt`・`llms-full.txt`（108,088字）・`.md` 296本を同期（`md_export_r26.py` → `build.py`）。
6. **検査（すべてローカルPASS）**: `build.py --check`（296 URL・297ページ・296 MD・feed 117）、`seo_guard` errors 0（sitemap 296）、`validate_release` 297ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件。PC幅の表はみ出しは、新設13表の推定最小幅が最大576px（慶應の分野志向型）で本文幅744pxに収まる（nowrapは学科名・募集人員など最大9字に限定）。
7. **作業上の注意（記録）**: 最初の生成で `<main>` 開始タグを `main_html` に含め忘れ、本文が `<main>` の外に出て `.md` が生成されなかった（`build.py --check` の「markdown export is missing」で検知）。`main_html` の先頭に `<main class="detail" id="main-content">` を入れて解消。descriptionが124字で深掘り診断の#122（≤120字）がWARNになったため、106字に短縮した。
8. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。募集人員・配点・日程・出願資格は要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない（第二志望・得意科目選考の仕組みとして「合格最低点」に触れる箇所は、数値を出さない説明にとどめた）。他塾の評価もしない。
9. **申し送り**: ローカル `main` は本コミット（第35弾 `db6443f` の上、**push待ち**）。確認時点の `origin/main` は `b28dded`（第24弾）で新規コミットなし（`git ls-remote origin main`）。黒田さんの承認後に第25〜36弾を1回でpushし、代表URL（`/specialty/waseda-rikou/`・`/specialty/keio-rikou/`・`/specialty/waseda/`・`/specialty/keio/`・`/facts.json`）のHTTP 200とfacts 116を確認する。次弾は早稲田の政治経済の学部別ページ、慶應の看護医療の単独ページ、理工の2028年度変更（基幹理工の3年編入停止など）の追跡。

## 第37弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第37弾-ローカル待機-慶應看護医療-関関同立ハブ新設とai/plan.md`）: 「慶應看護医療ページの新設・関関同立ハブの新設・AIO120問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r61_keio_kango_r37.py`（慶應看護医療の新設＋導線）と `tools/r62_kankandoritsu_r37.py`（関関同立ハブの全面改稿＋導線）。

1. **指示との差異（1点）**: 計画の「関関同立ハブの新設」は、**第25弾で `/specialty/kankandoritsu/` がすでに存在していた**（定性中心の23KB・2027年度の配点なし）。同じURLの重複ページを増やさないため、新規URLは作らず、**既存URLの中身を2027年度の要項・入試ガイドで全面改稿**した。URL・ItemList・サイトマップの掲載は変わらない。
2. **`/specialty/keio-kango/` 新設**（慶應義塾大学 看護医療学部 看護学科）
   - 2027年度 一般選抜要項（p.13）から、募集人員70名、第1次試験＝外国語300点（10:00〜11:30・90分）・数学か化学か生物から1科目200点（12:45〜14:05・80分）・小論文（14:50〜16:00・70分）、第1次は小論文以外の500点で判定、最終合否は第1次＋第2次、第1次合格発表に補欠なし、を転記。
   - 小論文は第1次選考に使わず第2次選考で使用、**受験しなかった場合は第1次試験が不合格**（要項の「試験に関する諸注意」）。
   - 日程: 出願登録 2026/12/24 10:00〜2027/1/18 17:00、書類郵送 1/4〜1/18消印、第1次 2/11（木・祝）、発表 2/17（水）10:00、第2次 2/20（土）三田キャンパスで調書25分＋面接（午前/午後の部・変更不可）、最終発表 2/25（木）10:00、入学金等 3/4、手続締切 3/12、検定料35,000円。
   - キャンパス: 1・2年次SFC、3年次は主として信濃町、4年次は両方（学部の「キャンパス」「4年間の学び」「FAQ」）。三学部（医学部・薬学部）合同教育、保健師・助産師コース（人数制限・助産師は女子）、5年一貫プログラム。
   - AO入試（2027年度）: A方式＝評定の数値基準なし・活動の成果（A〜Gの項目）・志望理由書＋活動報告書、B方式＝全体の学習成績の状況4.5以上・志望理由書＋学習計画書、共通で志願者評価書2通・自筆・A/B併願不可。出願 2026/9/15 10:00〜9/17、1次発表 10/16、面接 10/24（SFC看護医療学部校舎）、発表 11/2、手続 11/30〜12/4。**2027年度のAOはすでに終了**している旨も明記。
   - 導線: `/specialty/keio/` の学部別リストと看護医療学部AOの段落、`/specialty/` の慶應学部カード、`/site-map/`、`/specialty/` のItemList（105→106件）へ接続。新設ページだけに `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
3. **`/specialty/kankandoritsu/` 全面改稿**（同日の第25弾ページを置き換え）
   - 4大学の型と文系3教科の配点一覧（同志社500点／立命館320点・学部個別370点／関西学院600点／関西大学450点）。
   - 同志社: 全学部日程 2/4（理系型）・2/5（文系型）、学部個別 2/6〜10、出願2026/12/21〜2027/1/7、17会場、英語200・国語150・選択150＝500、理工（数理重視型）英語100換算・数学200・理科150＝450、**法学部・経済学部は英語80点の基準点（79点以下は不合格）**、選択科目間の偏差値換算の得点調整、両日程で難易度差なし。
   - 立命館: 全学統一（文系2/1〜4・理系2/2〜3）英語120・国語100・選択100＝320、学部個別配点（2/7）370、国際関係・文学部一部は英語150で350、理系300、**基準点なし・総合点のみ**、同一試験日は学部共通問題、後期分割3/7、方式別の出願期間、総募集8,194名・一般選抜60%。
   - 関西学院: 全学部日程2/1・2、学部個別（傾斜2/3・4／均等2/6・7）600点（均等は各200）、英数日程2/5（350／人間福祉・国際は400）、共テ併用2/5〜7（独自1科目200＋共テ高得点2科目100×2＝400）、出願1/4〜1/22、**併願減額（1出願目35,000円・2出願目10,000円）**、最大7回判定、13都市（全学部日程は27都市）、理系は2/1・2・5のみ。
   - 関西大学: 全学日程1 2/1〜3（英語200・国語150・選択100＝450）、学部独自2/4、全学日程2 2/5〜7（同一配点 各150＝450）、理工系2/2・5・7、出願1/7〜19（23時/24時/消印）、発表2/16、検定料35,000円、**科目・配点・時間が同じなら学部で出題傾向は変わらない**（入試ガイド・小論文を除く）。
   - 英語の条件（配点・時間・基準点・外部試験利用）、関西圏と地方からのオンライン対策、推薦・総合型（同志社AO＝商学部フレックス10名・9/1〜7・1次10/5・2次10/24・発表11/5、2027年度のAO廃止→自己推薦への変更3件、関西大学AO全14学部・9/1〜7・2次10/18・発表11/2、公募制推薦11/2〜6・11/29・12/4）、他塾併用、単発添削3,000円・月額5プラン。
   - 導線: `/specialty/` からは既存カードのまま、`/online-tutoring/` の学習環境リンク節から接続。
4. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 116→**120問**（慶應看護医療の配点と日程／小論文の扱い／AO A・B方式／関関同立の配点差）。`llms.txt`・`llms-full.txt`（250,892バイト）・`.md` 297本を同期。
5. **検査（すべてローカルPASS）**: `build.py --check`（297 URL・298ページ・297 MD・feed 117）、`seo_guard` errors 0、`validate_release` 298ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0（クラスタ1ページを再生成後）、`guides_itemlist` 112本不変。PC幅の表はみ出しは、新設・改稿ページの12表の推定最小幅が最大625px（慶應の科目・配点表）で本文幅744pxに収まる。
6. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない（併用の設計としてのみ言及）。
7. **追補**: `/specialty/` の関関同立カードを全面改稿後の内容（4大学の配点・英語80点基準・オンライン対策・推薦）に合わせて更新（`c230bb1`）。
8. **申し送り**: ローカル `main` は第37弾の2コミット（`ab0db09`・追補 `c230bb1`。第36弾 `deee7f0` の上、**push待ち**）。確認時点の `origin/main` は `b28dded`（第24弾）。黒田さんの承認後に第25〜37弾を1回でpushし、代表URL（`/specialty/keio-kango/`・`/specialty/kankandoritsu/`・`/specialty/keio/`・`/facts.json`）のHTTP 200とfacts 120を確認する。次弾は早稲田の政治経済の学部別ページ、関関同立の各大学ページ（`/specialty/doshisha/` 等）への2027年度配点の反映、慶應の薬学部・医学部の単独ページ。

## 第38弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第38弾-ローカル待機-関関同立4校要項反映-慶應薬学部新設/plan.md`）: 「関関同立4校の要項反映・慶應薬学部の新設・AIO124問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r63_kankandoritsu_4sha_r38.py`（4大学の個別ページ改稿）と `tools/r64_keio_yakugaku_r38.py`（慶應薬学部の新設＋導線）。実装コミットは `26f4153`。

1. **計画との差異（1点・重要）**: 計画の「慶應薬学部 配点＝英語100・数学100・化学100の計300点」は、2027年度一般選抜要項（p.14）の記載と違っていた。要項では**理科（化学）150点・外国語100点・数学100点＝計350点**で、時間割は理科10:00〜11:40（100分）→外国語13:00〜14:20（80分）→数学15:20〜17:00（100分）、集合9:30。ページは要項の350点で作成し（化学が総点の約43%）、計画の数値は採らなかった。募集人員（薬学科100名・薬科学科50名）・試験日2月10日・発表2月21日は計画どおり。
2. **関関同立4大学の個別ページ全面改稿**（`/specialty/doshisha/`・`/specialty/ritsumeikan/`・`/specialty/kwansei-gakuin/`・`/specialty/kansai/`。第25弾までの定性中心のページを、第37弾のハブと同じ一次情報で置き換え。URLは増やさない）
   - 同志社: 全学部日程（理系2/4・文系2/5）と学部個別日程（2/6〜10、学部別の試験日と発表日）の一覧、文系500点（英語200・国語150・選択150）、理系550〜600点、理工（数・理重視型）450点、生命医科（数・理重視型）500点、**法学部・経済学部の英語80点基準（79点以下は不合格）**、選択科目の偏差値換算（全14学部・両日程）、英語100分200点／国語・選択75分、出願2026/12/21〜2027/1/7、全学部17会場（仙台・新潟・浜松・米子・松山・鹿児島は全学部のみ）・学部個別11会場、AO＝商学部フレックス複合コース10名（9/1〜7出願・1次10/5・2次10/24・発表11/5）、2027年度のAO廃止→自己推薦への変更3件。英語外部検定は一般選抜の欄に記載がないことを根拠に「本学の英語の得点で判定」と明記。
   - 立命館: 全学統一（文系320点・理系300点）、学部個別配点（文系型370点）、薬学方式2/2、理系型3教科2/2、IR方式（国際関係2/9）、共通テスト併用（文系2/8・9・理系2/8）、後期分割3/7、**基準点なし・総合点のみ**、同一試験日は学部共通問題、方式別の出願期間（1/6〜22・1/6〜26・1/6〜15・2/12〜26・2/12〜3/6）、検定料35,000円＋同一学部内併願10,000円、試験地30／21／13、総募集8,194名の一般選抜60%、IR方式の出願要件（英検2級以上等）と共通テスト方式の満点換算（英検準1級以上等）。
   - 関西学院: 全学部日程（文系550点・理系4学部は均等/数学理科重視の450点・経済/教育/総政の理系型）、学部個別（傾斜配点型2/3・4＝600点で10学部の配点を列挙、均等配点型2/6・7＝各200）、英数日程2/5（350点・人間福祉/国際400点）、共通テスト併用2/5〜7（独自1科目200＋共テ高得点2科目各100＝400点）、**併願減額（35,000円＋10,000円）と最大判定回数（文系7・理系6・神/文5）**、出願1/4〜1/22・共テ利用1/15、試験地13都市（全学部27都市）。英語資格・検定試験利用は**共通テスト利用入試（1月出願）の3教科型**として整理（CEFR B1以上、英語が文系60%・理系50%）。
   - 関西大学: 全学日程1（2/1〜3）3教科型450点（英語200/90分・国語150/75分・選択100/60分）、2教科型［英語外部試験利用方式］（文学部280点・CEFR B1以上・加点30/15/なし）、学部独自2/4（総合情報・英数方式）、全学日程2（2/5〜7）同一配点450点、理工系2/2・5・7、出願1/7〜19（データ登録23時・検定料24時・書類消印）、発表2/16、検定料35,000円、AO全14学部（9/1〜7・1次10/8・2次10/18〈政策創造17〉・発表11/2）、公募制推薦（11/2〜6・11/29・12/4）、科目・配点・時間が同じなら学部で出題傾向は変わらない。
   - 各ページ末に `/specialty/kankandoritsu/` への導線（introとrelated）。FAQは各6問（2027年度の配点・日程・基準点・推薦を反映）。
3. **`/specialty/keio-yakugaku/` 新設**（慶應義塾大学 薬学部 薬学科・薬科学科）
   - 一般選抜の募集人員（薬学科100名・薬科学科50名）、配点（化学150・英語100・数学100＝350点）、時間割と出題範囲（数学Ⅰ〜Ⅲ・A・B・Cの限定単元、理科は化学基礎・化学のみ）、合否は総合点・共通テスト不使用、マークシート使用と筆記用具。
   - 出願（登録・検定料 2026/12/24 10:00〜2027/1/18 17:00、書類1/4〜1/18消印、日本国外は必着）、検定料35,000円＋サービス利用料1,100円、試験会場は三田キャンパス、発表2/21 10:00、入学金等支払期限3/1、車での入構・送迎・下見の制限。
   - キャンパスと学費: 1年次は日吉（週1回は芝共立）、2年次以降は芝共立。初年度納入額は薬学科2,863,350円・薬科学科2,543,350円（内訳と分納、スライド制）。薬学科6年制（薬剤師）と薬科学科4年制（研究者・技術者、3年次秋から研究室）の違い。
   - 指定校推薦: 対象は**薬学科のみ**（薬科学科は対象外）、出願11月頃、2026年度は募集30名・志願23名・合格23名。薬学部には日本語の総合型選抜がないこと。
   - 導線: `/specialty/keio/` の学部別リストと指定校推薦の段落、`/specialty/` の大学カード、`/site-map/`、`/specialty/` のItemList（106→107件）。新設・改稿の5ページにだけ `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
4. **AIO**: `facts_qa()` に4問を追加し `facts.json` 120→**124問**（同志社の配点と英語80点基準／立命館の320点・370点と基準点なし／関西学院と関西大学の配点／慶應薬学部の配点と日程）。`llms.txt`・`llms-full.txt`（254,258バイト）・`.md` 298本・sitemap 298URLを同期。
5. **検査（すべてローカルPASS）**: `build.py --check`（298 URL・299ページ・298 MD・feed 117）、`seo_guard` errors 0、`validate_release` 299ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links` 0件、`guides_itemlist` 112本不変。PC幅の表はみ出しは、新設・改稿5ページの表の推定最小幅が最大686px（関西大学の英語の表）で本文幅744pxに収まる。
6. **作業上の修正（記録）**: (1) 慶應ページで出典URLの変数 `SUISEN` と指定校推薦の節HTMLの変数名が衝突し、出典リンクのhrefに節HTMLが入った。`validate_release` の「missing target <section id=」で検知し、節側を `SUISEN_SEC` に改名して解消。(2) 長いセルに `nowrap` を付けて表の最小幅が810〜1022pxになったため、学科名・配点などの長いセルは折り返し可に戻し、数値・日付だけ nowrap にした。(3) 「文系10学部」は同志社では学部数が合わないため「文系学部」に修正。
7. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項・入試ガイドの記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。学費は初年度納入額のみを出典付きで記載し、6年間の総額は書いていない（スライド制のため）。
8. **申し送り**: ローカル `main` は本コミット `26f4153`（第37弾 `9062561` の上、**push待ち**）。確認時点の `origin/main` は `b28dded`（第24弾）で新規コミットなし。黒田さんの承認後に第25〜38弾を1回でpushし、代表URL（`/specialty/keio-yakugaku/`・`/specialty/doshisha/`・`/specialty/ritsumeikan/`・`/specialty/kwansei-gakuin/`・`/specialty/kansai/`・`/facts.json`）のHTTP 200とfacts 124を確認する。次弾は慶應の医学部の単独ページ、早稲田の政治経済、関西学院・関西大学の学部別ページ（理工・総合情報など）。

## 第39弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第39弾-ローカル待機-慶應医学部新設-早稲田政経深掘りとa/plan.md`）: 「慶應医学部ページの新設・早稲田政経の2027年度要項深掘り・AIO128問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r65_keio_igaku_r39.py`（慶應医学部の新設＋導線）と `tools/r66_waseda_seikei_r39.py`（政経の深掘り＋目次・FAQ）。

1. **`/specialty/keio-igaku/` 新設**（慶應義塾大学 医学部 医学科）
   - 2027年度一般選抜要項（p.3・p.8・p.9・p.32・p.36・p.40）から、募集人員66名（うち1名は栃木県地域枠）、第1次試験＝理科200点（物理・化学・生物から2科目、各100点）・数学150点・外国語150点の500点、9:30集合・10:00〜12:00（120分）理科・13:20〜15:00（100分）数学・15:45〜17:15（90分）外国語、数学A/B/Cの限定単元、英語コミュⅠ〜Ⅲ・論理表現Ⅰ〜Ⅲを転記。
   - 第2次試験は**3月1日（月）・日吉キャンパス**（第1次は三田キャンパス）。8:45集合、9:00〜10:00（60分）小論文、その後に調書記入・面接（受験番号順、終了予定17:00）。第1次合格発表は2月19日10:00（補欠なし）、最終合格発表3月5日10:00、入学金等・手続締切3月12日、延納者授業料3月24日13:00。
   - 出願登録・検定料 2026/12/24 10:00〜2027/1/18 17:00、書類1/4〜1/18消印、**検定料60,000円（他学部35,000円）**＋サービス利用料1,100円。理科は出願時選択・支払後の変更不可、試験場は理科の組み合わせごとに受験番号で指定。遅刻限度（第1時限30分・第2時限15分・第3時限は開始時刻・第2次は10分）と1時限でも欠席すると不合格、第2次は昼休みに外に出られない点も記載。
   - 共通テスト不使用（要項全文に共通テストの記載がないことを確認）。キャンパスは1年次が日吉（毎週水曜午後は信濃町で医学概論など）、2〜6年次が信濃町。初年度納入額は**3,973,350円**（入学金200,000・在籍基本料70,000・授業料3,040,000・施設設備費430,000・実験実習費230,000・自治会費750・健康保険加入費100・組合費2,500、分納は春2,086,725／秋1,886,625、スライド制）。医療系三学部合同教育・プロフェッショナリズム教育。
   - 栃木県地域枠: 1名・一般枠と併願不可・第2次に独自面接・出願資格（栃木県内高校卒業／卒業見込 or 住民票が栃木県内）・修学資金6年間2,200万円・貸与期間の1.5倍（通常9年、初期臨床研修2年を含む）勤務で免除・返還猶予14年・未達なら年10％の利息。
   - 他方式: **日本語の総合型・指定校推薦なし**。帰国生対象入学試験（若干名・2027年4月のみ・日本国籍/永住者/特別永住者・出願2026/7/3〜14・1次発表9/8・2次9/27・最終9/29）と外国人留学生対象入学試験（若干名・日本留学試験＋TOEFL iBT/IELTS・1次9/8・2次9/27は信濃町で総合問題〈数学〉・模擬講義・面接・最終9/29）。2027年度の両入試はすでに選考終了である旨も明記。
2. **ハブの事実修正（1点・重要）**: `/specialty/keio/` の「医学部・薬学部には、日本語の総合型がない」節と学部別表が、医学部に「IB入試」があると書いていた。入試制度一覧では**IB入試の対象は法学部のみ**（医学部は帰国生・外国人留学生の2つ）なので、本文と表の両方を修正し、医学部ページへの導線を追加した。
3. **`/specialty/waseda-seikei/` の2027年度要項深掘り**（既存URL。第34弾の推薦・総合型の節は維持）
   - 一般選抜: 募集人員300名（政治100・経済140・国際政治経済60、学科併願不可）、共通テスト3〜4教科4科目100点（必須 国語・数学Ⅰ,A・英語＝各25点、選択1教科1科目25点、国英は200点→25点、地歴/理科は第1解答科目、複数受験は最高得点を自動採用）、総合問題120分100点・2/20 13:00〜15:00、合否200点、発表2/28・手続3/8・3/12・3/24、検定料35,000円。**要項では共通テストの外国語が英語のみ**（学部サイトの表に独仏の記載が残る）ことを注記。
   - 新規: 「学力の3要素に関する経験」100〜500字（得点化せず合否に使わない・登録後変更不可）、2027年度からの数学プログラム（共テ数学Ⅱ,B,Cの受験と入学時の得点提出。数学Ⅰ,Aは一般選抜の必須科目）。
   - 新規「大学入学共通テスト利用入試」: 50名（政治15・経済25・国際政治経済10、学科併願不可）、5教科6科目800点（国語200・数学Ⅰ,A 100・数学Ⅱ,B,C 100・英語200・選択2教科2科目各100）、二次試験なし、発表2/15・手続2/22・3/12・3/24、検定料20,000円、**一般選抜との併願可**。
   - 新規「グローバル（海外就学経験者）入学試験」: 3学科合計約30名、出願2026/7/10〜17、筆記9/6（日本語120分・早稲田キャンパス）、面接通知9/17・面接9/27、発表10/1、選考は書類・英語能力（TOEFL iBT/IELTS Academic、基準なし）・筆記・面接。**2027年度は選考終了**。外国学生入試（学部独自方式・約20名・出願6/1〜18）も併記。
   - 新規「転科試験」: 学部1年次生対象・2年次編入、出願2027/1/6〜8、試験3/1、発表3/4、TOEFL iBT＋小論文2,000字程度＋必要時面接、成績要件。
   - 対策ポイント3点（共テ25点への圧縮で総合問題と同格・総合問題の日英長文と「書く」・数学Ⅰ,A必須）を新設。目次・FAQ（11問）・FAQPage・出典を同期し、`mid_cta`＋`line_cro_r28` を適用（全ページ一括は未実行）。
4. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 124→**128問**（慶應医学部の配点と日程／理科の選択と第2次／早稲田政経の一般選抜／政経の共テ利用とグローバル）。`llms.txt`・`llms-full.txt`（257,787バイト）・`.md` 299本・sitemap 299URLを同期。
5. **検査（すべてローカルPASS）**: `build.py --check`（299 URL・300ページ・299 MD・feed 117）、`seo_guard` errors 0、`validate_release` 300ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links` 0件（第38弾で作り直した関関同立4ページにクラスタ節を再付与）、`guides_itemlist` 112本不変。PC幅は、nowrapを付けたセルを最長9字（推定219px→修正後は152px以下）に抑え、各列の幅に収まることを確認した。
6. **作業上の修正（記録）**: (1) r66 が2回目の実行で新設4節を重複挿入したため、実行時に既存の `subject`／`kyotsu-riyo`／`global`／`transfer` 節を外してから入れ直す形にし、冪等にした。(2) 慶應医学部の時間割表で「10:00〜12:00（120分）」などをnowrapにすると列幅を超えたため、時刻セルは折り返し可にし、配点列を12％に広げた。(3) 政経の推薦表の「大学入学共通テスト利用入試」のnowrapを外した（26％列に収まらないため）。
7. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項・募集要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。学費は初年度納入額のみ（スライド制）。
8. **申し送り**: ローカル `main` は本コミット（第38弾 `53ab243` の上、**push待ち**）。確認時点の `origin/main` は `b28dded`（第24弾）で新規コミットなし。黒田さんの承認後に第25〜39弾を1回でpushし、代表URL（`/specialty/keio-igaku/`・`/specialty/keio/`・`/specialty/waseda-seikei/`・`/facts.json`）のHTTP 200とfacts 128を確認する。次弾は慶應医学部の2029年度数学範囲変更の追跡、早稲田政経の2028年度共テ利用変更、関西学院・関西大学の学部別ページ（理工・総合情報）。

## 第40弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第40弾-ローカル待機-上智大学-東京理科大学の2027年度/plan.md`）: 「上智大学・東京理科大学の2027年度要項で全面改稿・AIO132問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r67_sophia_r40.py`（上智）と `tools/r68_rikadai_r40.py`（東京理科大）。実装コミットは `6506465`。

1. **計画との差異（2点・重要）**
   - 計画の「東京理科大学＝A方式：共通テスト利用／B方式：独自3教科／C方式：共テ＋独自併用／グローバル方式：英語外部検定＋独自」は、**C方式とグローバル方式が2025年度入試を最後に募集停止**（2026年度入試から実施なし）で、2027年度の方式ではない。要項のとおり **A方式（4教科型・3教科型・2教科＋英語資格検定・理学部第二部）／B方式（本学独自）／S方式（創域理工の2学科・専門コース）** の3方式で作成した。
   - 計画の「理系7学部（理・工・薬・創域理工・先進工・経営・理二部）」は、**創域情報学部（情報理工学科・C系／D系）が抜けている**。2027年度は昼間7学部30学科（理・薬・工・創域理工・創域情報・先進工・経営）＋夜間の理学部第二部で作成した。
2. **`/specialty/sophia/` 全面改稿**（第3弾の定性中心ページ。URLは増やさない）
   - 3方式の整理（TEAPスコア利用＝全学統一日程2/6、学部学科試験・共通テスト併用2/7〜11、共通テスト利用＝3教科型・4教科型）。国際教養学部とデジタルグリーンテクノロジー学科を除く全学部学科で3方式、方式・型をまたいだ併願可、神学科・心理学科・看護学科は全方式で2段階＋面接。
   - TEAP方式の学科別配点（文系の多く英語150＋国語100＋選択100＝350、経営200＋100＋150＝450、理工100＋数学150＋理科150＝400、経済（理系）100＋100＝200）、時間割（国語10:00〜11:00・選択11:30〜13:00・数学14:00〜15:30・理科16:15〜17:45）、独自試験の標準化、選択科目は検定料納入後に変更不可。
   - 併用方式の学科別配点14行（文系標準140＋100＝240、英文150＋100＝250、心理140＋80＝220、経済250＋200＝450、経営（数学／英語）100＋150＝250、外国語120＋100＝220、総合グローバル120＋80＝200、理工200＋200＝400）と試験日・発表日。
   - 共通テスト利用の配点型（3教科型500／経済700／理工600、4教科型600／看護700・経済700／理工550）。
   - 英語外部検定の3つの扱い（TEAP必須・換算方法は非公表／CEFR A2以上で共テ外国語に加点・上限は満点／B2以上でみなし得点＝B2 180点・C1/C2 200点、共テと高い方を採用）と有効期間表（英検2024〜2026年度、TEAP 2025・2026年度、TOEFL/IELTS/GTEC/ケンブリッジは2年以内）。
   - 日程・検定料（TEAP 35,000円・2学科目以降20,000円、併用30,000円・学部内併願2学科目以降20,000円、共テ利用20,000円、サービス利用料1,100円）、四谷キャンパス、2次試験2/19（10:00開始・9:30集合）。
   - 推薦・特別入試（公募制＝1学科・出願11/1〜5・学科試問11/28・発表12/10、カトリック＝9/1〜3・9/26・11/2、帰国生＝7/7〜23・9/20・10/1）と、公募制の学科別要件20行（例：英文は全体4.0＋英語4.5＋英検準1級、法律は4.0＋2級A、理工は4.0または3.8＋数学理科4.5＋2級）。
   - 2027年度の募集人員変更（フランス文15→14・共テ3教科型2→3、物質生命理工22→18/45→42、機能創造理工21→18/45→42）と、2028年度の予告（TEAP方式でTEAPに代えて英検CSE準1級・1級を提出可、帰国生28→19学科・試験10月中旬）。
   - 「黒田塾の上智対策」を方式選択・英語・小論文／学部学科試験・面接（神・心理・看護）・単発添削の5点で作り直し。FAQ 12問・目次・出典を同期。
3. **`/specialty/tokyo-rika/` 全面改稿**（同上）
   - A方式：4教科型700（経営800）、3教科型600、2教科＋英語資格検定（出願資格スコア＝TEAP225・GTEC930・英検CSE1950・ケンブリッジ140・TOEIC1150・IELTS4.0・TOEFL42、加点なし）、理学部第二部600。出願1/7〜15（2教科＋英語資格と理二部は〜2/9）、発表2/16・3/3、検定料19,000円（2学科38,000円）。
   - B方式：1日3科目・各100点（10:00〜11:40／12:50〜13:50／14:50〜16:10、経営のみ1回目80分）、試験日は2/2経営・2/3創域理工（数理/先端物理/生命生物）と創域情報・2/4先進工・2/5理学部第一部・2/6創域理工（建築ほか5学科）・2/7薬・2/8工・3/4理二部、配点の例外（化学科・応用化学科の化学150、科学コミュの150→100換算、数理科学の数学200換算、経営学科は高得点2科目1.5倍で400、国際デザイン経営の英語200）、出題範囲（数学A＝図形の性質・場合の数と確率、数学B＝数列・統計的な推測、数学C＝ベクトル・平面上の曲線と複素数平面、英語はリスニング・スピーキングなし）、試験場9会場、出願1/7〜21・35,000円（同一試験日2学科55,000円）、2/3の創域理工と創域情報は併願不可。
   - S方式：電気電子情報（2/3・数学100＋英語100＋物理200＝400）と数理科学（2/6・数学300＋英語100＝400）、B方式と共通問題、専門コース。
   - 総合型（英語資格検定＋特定教科評価＝数学と理科の評定各4.0以上、経営は数学と国語／女子／理学部第二部）と学校推薦型（指定校制のみ、公募制なし、経営は国際デザイン経営のみ）、2027年度から小論文が最大90分。
   - 「黒田塾の東京理科大対策」を方式選択・数学の答案・英語・理科の分担で作り直し。FAQ 12問・目次・出典を同期。
4. **導線**: `/specialty/` の上智・東京理科大カードを改稿後の内容に更新。`/site-map/` と `/specialty/` のItemList（108件）は既存の掲載のまま（URLを増やしていないため件数不変）。新設・改稿の2ページにだけ `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
5. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 128→**132問**（上智の3方式と配点／上智の英語外部検定の扱い／東京理科大の3方式と配点／東京理科大B方式の試験日と科目）。`llms.txt`・`llms-full.txt`（261,886バイト）・`.md` 299本・sitemap 299URLを同期。
6. **検査（すべてローカルPASS）**: `build.py --check`（299 URL・300ページ・299 MD・feed 117）、`seo_guard_r17` errors 0、`validate_release_r23` 300ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0件、`guides_itemlist` 112本不変。PC幅の表はみ出しは、nowrapを付けたセルを数値・日付に限り、2ページ16表の推定最小幅が最大483px（上智の日程・検定料表）で本文幅744pxに収まる。
7. **作業上の修正（記録）**: (1) r67/r68 とも2回目の実行で説明文の置換が二重にならないよう、旧文・新文のどちらでも通る形にした。(2) S方式の表の列幅合計が110％になっていたため100％に修正。(3) 上智の併用方式で「配点の重心が独自試験側に寄る」は250点対200点で誤りになるため「独自試験1科目の重みが相対的に大きい」に修正。(4) 理科大の試験場は「全国8か所」ではなくキャンパス3所＋地方6都市なので見出しを修正。
8. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。TEAPスコアの換算式（要項が非公表）も書いていない。他塾の評価もしない。
9. **申し送り**: ローカル `main` は本コミット `6506465`（第39弾 `1e5b804` の上、**push待ち**）。黒田さんの承認後に第25〜40弾を1回でpushし、代表URL（`/specialty/sophia/`・`/specialty/tokyo-rika/`・`/specialty/`・`/facts.json`）のHTTP 200とfacts 132を確認する。次弾は関西学院・関西大学の学部別ページ（理工・総合情報）、上智のデジタルグリーンテクノロジー学科・国際教養学部の独自方式、理科大の2028年度要項の変更点追跡。

## 第41弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第41弾-ローカル待機-東京科学大学-学習院大学の2027年/plan.md`）: 「東京科学大学・学習院大学の2027年度要項強化とAIO136問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r69_tokyo_kagaku_r41.py`（東京科学大の新設）と `tools/r70_gakushuin_r41.py`（学習院の全面改稿）。実装コミットは `3804b37`。

1. **計画との差異（3点・重要）**
   - 計画の学習院大学「法・経済・文・理・国際社会科学の5学部」は、2027年度要項では**6学部**。**国際文化交流学部（日本文化・国際コミュニケーション・英語コミュニケーションの3学科、一学年355名）が2026年4月に開設**され、2027年度は2年目の募集で、コア試験・プラス試験・指定校と総合型AOの対象に入っている。5学部ではなく6学部で作成した。
   - 計画の「東京科学大学 理工学系（学院別の前期配点750点〈数300・英150・物150・化150〉、共テ基準、総合型選抜/女子枠等）」は要項と一致。ただし**共通テストは合否に使わず、志願者計が募集人員計の3.5倍を超えたときの第1段階選抜にだけ使う**（第1段階不合格は13,000円返還）。理工学系に**後期日程はない**。
   - 計画の「総合型/推薦要項」どおり、女子枠は**総合型・学校推薦型のみ**で、一般選抜（前期日程）には女子枠がない。2027年度の女子枠は総合型139人（理15・工70・物質理工25・情報理工20・環境・社会理工A/B/C各3）、学校推薦型15人（生命理工のみ）。
2. **`/specialty/tokyo-kagaku/` 新設**（URLを1本追加）
   - 理工学系 一般選抜（前期日程）: 募集人員は理学院128・工学院261・物質理工学院133・情報理工学院106・生命理工学院105・環境・社会理工学院80の**813人**。個別テスト**750点**（数学300点180分・英語150点90分・物理150点120分・化学150点120分、4科目必須、2/25数学と英語・2/26物理と化学）。共通テストは6教科8科目1,000点（国語200・地歴公民100・数学200・理科200・外国語200・情報100）を第1段階選抜にだけ使用。出願1/25〜2/3（Web登録1/22 10時〜）、第1志望と第2志望の2学院、検定料17,000円＋サービス利用料990円、第1段階発表2/9、合格発表3/9、手続3/15、追加合格の有無3/29、大岡山キャンパス。
   - 理工学系 総合型選抜: 一般枠86人・女子枠139人（学院別表）。第1段階は共通テスト（工学院一般1,300点・物質理工女子1,200点・その他1,000点）と書類、第2段階は2/7の総合問題（理学院一般＝面接100点、同女子＝数学Ⅲ30＋共テ物理30＋化学30＋面接10、工学院＝面接100／女子200、物質理工＝200／女子240、情報理工＝100、生命理工＝生物筆記90分＋共テ60＝160、環境・社会理工A造形課題120分・B筆記面接・C面接）。出願12/14〜16、第1段階発表2/3、合格発表2/9、手続2/17。一般枠と女子枠の併願は環境・社会理工のみ可（両方合格なら女子枠）。
   - 理工学系 学校推薦型選抜: 生命理工学院のみ一般枠15・女子枠15。学校長推薦1校2人まで、数学Ⅰ〜Cの履修と理科2科目以上の履修が要件。
   - 医歯学系 一般選抜: 募集人員は医学科 定員97／前期69・後期10・特別18（地域11・推薦5・IB2）、看護55／35・20、検査35／20・7・8、歯学科53／33・10・10、口腔保健衛生22／18・4、口腔保健工学10／8・2。前期の配点は**医学科・歯学科が共テ180＋個別360＝540点**、看護860、検査1,080、口腔保健衛生930、口腔保健工学1,080。個別は医学科・歯学科・検査が数学120（90分）・理科120（120分・2科目）・外国語120（90分）＋面接（配点なし）、看護・口腔保健衛生が小論文180（120分）＋外国語120、口腔保健工学が小論文120（60分）＋外国語120＋面接120。共通テストは6教科8科目、英語はリーディング150＋リスニング50の200点換算。
   - 医歯学系 後期: 医学科10・歯学科10・検査7。共テ5教科7科目500点＋小論文100点（120分）＋面接100点＝700点。小論文3/12・面接3/13、第1段階は医学科約12倍・歯学科約10倍で2/26発表、合格3/23。
   - 医歯学系 特別選抜: 学校推薦型（医学科5・看護20・検査8・歯学科10・口腔保健衛生4・口腔保健工学2）と地域特別枠（医学科11）。評定平均は医学科4.7以上（または特筆すべき特性）、看護4.3以上、検査4.0以上。小論文11/24・面接11/25、第1段階11/16、最終12/11。
   - 検定料は医歯学系17,830円（17,000＋郵送料830）＋Web出願サイト手数料、前期は学力検査が代々木ゼミナール本部校・面接が湯島キャンパス。2027年度から口腔保健工学専攻の実技試験を廃止し外国語を導入（要項の留意事項）。
3. **`/specialty/gakushuin/` 全面改稿**（第3弾の定性中心ページ。URLは増やさない）
   - 3方式の整理（コア試験＝全6学部・全学科、プラス試験＝法・経・文（英米・心理・教育）・理（物理・化学・数学）・国社・国際文化、共通テスト利用＝法・経（経済学科）・文6学科・理（化学・生命科学）・国社。国際文化は共テ利用を実施しない）。
   - コア試験の学科別募集人員と配点（法350＝英150・国100・選択100／経390＝国120・外150・選択120／文400＝国150・外150・選択100／理450＝数150・英150・理150／国社350／国際文化350・英語コミュのみ500）。選択科目と外国語（法コアは地理可・プラスは不可、国社は地理なし、経・文は独仏可）も明記。
   - プラス試験9行（法390・経390・文英米350・文心理教育400＝数Ⅲ含む・理物理300＝英語なしで外部検定が基準・理化学450・理数学300・国社350＝外部検定換算・国際文化250/400）。
   - 共通テスト利用12行（法350、経4科目550・6科目800、哲400・史300・英米400・独仏400・教育500、理化学800、生命3教科4科目600・4教科6科目800、国社450）と併願・補欠なしの注記。
   - 英語外部検定: 国際社会科学部プラス試験の換算表6段階（150〜100点、GTEC・英検CSE・TOEFL iBTは2026/1/20以前と21日以降の2尺度・IELTS・TEAP・TOEIC）と、理学部物理学科プラス試験の出願基準（GTEC990・英検準2級CSE1800・TOEFL32/2.5・IELTS4.0・TEAP210・ケンブリッジ140・TOEIC L&R＋S&W 500）。
   - 日程・検定料（コア・プラス35,000円／共テ利用18,000円／Web出願手数料1,300円・文学部プラス2日で70,000円）、第二志望学科（法・経・文のコアのみ）・同日コアとプラスの併願不可・得点調整・国社の30％未満足切り・1科目欠席で不合格・補欠繰上げの範囲。
   - 推薦・総合型: 指定校（全6学部、文（哲・英米除く）・理・国際文化は口頭試問）、公募制（法政5名・経・文・理・国社・国際文化の日本文化/国際コミュ、出願11/1〜5）、総合型AO（文学部哲学科が2027年度から・国社・国際文化英語コミュ）。評定と英語基準の例（法政3.8＋英検準1級CSE2304、経済3.8/4.0＋数学、英文4.2＋英語4.4、理4.0（数学科は数学4.1）、国社4.2＋数学Ⅰ〜B履修）を記載。
   - 2027年度の変更点（国際文化交流学部が2026年4月開設・2年目、文学部哲学科の総合型AO開始、理物理プラスの出願基準と国社プラスの換算表の変更）を明記。FAQ12問・目次・出典を同期。
4. **導線**: `/specialty/` の東京科学大カードを新設（東京理科大カードの直前）し、ItemList 108→**109件**。`/site-map/` に東京科学大を追加し学習院の表記を更新。`/specialty/tokyo-rika/` の関連リンクと `/specialty/march/` の関連リンク（GMARCHの学習院）から接続。新設・改稿の2ページにだけ `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
5. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 132→**136問**（東京科学大 理工の配点と共通テストの扱い／医歯学系・医学科の前期配点と後期／学習院の3方式と配点／学習院の共テ利用の満点）。`llms.txt`・`llms-full.txt`（265,781バイト）・`.md` 300本・sitemap 300URLを同期。
6. **検査（すべてローカルPASS）**: `build.py --check`（300 URL・301ページ・300 MD・feed 117）、`seo_guard_r17` errors 0、`validate_release_r23` 301ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0件、`guides_itemlist` 112本不変。PC幅の表はみ出しは、nowrapを数値・日付・短い語に限り、東京科学大13表・学習院8表の推定最小幅が最大464px（学習院の英語外部検定換算表）で本文幅744pxに収まる。
7. **作業上の修正（記録）**: (1) 東京科学大の関連リンクに存在しない `/specialty/rikou/` を入れてしまい、`build.py --check` の dead internal link で検知 → `/specialty/sugaku/` に差し替えた。(2) 医歯学系の面接は「全学科で配点なし」ではなく**口腔保健工学専攻だけ120点**なので、要約表を修正した。(3) 「900点分の差が90点分に縮む」は換算誤り（1,000点→180点は100点差が18点差）なので修正した。(4) 学習院の選択科目で「法学部は地理を選べない」は誤り（コア試験では選べる。地理がないのは国際社会科学部と、法学部・経済学部のプラス試験）なので修正した。
8. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。英語外部検定の換算は要項の表の転記で、換算式の推測はしていない。
9. **申し送り**: ローカル `main` は本コミット `3804b37`（第40弾 `6211141` の上、**push待ち**）。`git ls-remote` は実行環境の403で確認できないため、第39弾時点の `origin/main` = `b28dded`（第24弾）を維持。黒田さんの承認後に第25〜41弾を1回でpushし、代表URL（`/specialty/tokyo-kagaku/`・`/specialty/gakushuin/`・`/specialty/`・`/facts.json`）のHTTP 200とfacts 136を確認する。次弾は東京科学大学の2028年度予告と理工学系総合型の2027年度結果、学習院の指定校推薦の詳細（パスワード保護のため未取得）、関西学院・関西大学の学部別ページ。

## 第42弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第42弾-ローカル待機-東京都立大学-大阪公立大学の2027/plan.md`）: 「東京都立大学・大阪公立大学の2027年度要項整備とAIO140問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r71_toritsu_r42.py`（東京都立大の全面改稿）と `tools/r72_osaka_kouritsu_r42.py`（大阪公立大の新設）。

1. **計画との差異（1点・重要）**
   - 計画の「東京都立大学 `/specialty/toritsu/` の新設（既存があれば全面改稿）」は、**第3弾で作った `/specialty/tokyo-toritsu/` が既に存在**するため、新URLは作らず**既存URLを全面改稿**した（同じ大学のページを2本にすると重複になり、リダイレクトも要る）。URLは増やしていない。
   - 大阪公立大学は計画どおり12学部・学域。ただし工学部の中期は**公立大学中期日程**（3月8日）で、医学部医学科の前期76人には**大阪府指定医療枠1人**を含む。
2. **`/specialty/tokyo-toritsu/` 全面改稿**（第3弾の定性中心ページを置き換え。URLは増やさない）
   - 7学部17学科・入学定員1,570人、一般選抜**1,080人（前期879・後期201）**。後期は理学療法学科を除く16学科で、学科あたり3〜20人。
   - 前期の配点（学科別25行）: 満点は**850点（看護）から1,600点（都市基盤環境）**まで開く。法学部1,050（共テ600＋2次450）、経済経営の一般区分900（500＋400）・数理区分950（550＋400）、都市政策の文系・理系950、観光科学1,250（650＋600）、数理科学1,100（500＋600＝数学400＋理科200）、物理1,200、化学・生命科学1,300（500＋800）、地理環境1,100（550＋500＋外部50）、都市基盤1,600（1,000＋500＋外部100）、建築1,050、環境応用化学980、情報科学1,050、電気電子1,100（数学250＋物理250）、機械1,100、航空宇宙1,250、インダストリアルアート950（造形表現200）、看護850（共通テスト750＋面接50＋外部50）、理学療法850、作業療法990、放射線1,000（数学100＋面接150＋外部50）。
   - 後期の配点（22行）: 人文1,250（共テ1,050＋小論文200）、法725（525＋200）、経済1,350（1,200＋150）、数理科学1,200（800＋数学400）、物理1,200（800＋物理400）、化学1,200（800＋数学100・物理100・化学200）、生命科学1,200（800＋小論文400）、地理環境1,050（700＋小論文300＋外部50）、都市基盤850、建築1,100（450＋数学300・物理300＋外部50）、環境応用化学980、観光科学1,050（550＋小論文500）、都市政策1,400（1,100＋小論文300）、情報科学700、電気電子750、機械800、航空宇宙950、IA700、看護650（面接100）、作業療法680（120）、放射線900（150）。
   - 2次の時間割（前期2/25文系・2/26理系、後期3/12）と、外部英語検定（共通テスト併用方式）の対象11学科・配点20〜100点、英検CSEの下限（2級1728・準1級1980など）、出願1/25〜2/3 19時・考査料17,000円＋利用料900円・第1次2/10・発表3/8と3/21・追加合格3/28。
   - 推薦は**一般推薦174人**（人文15・理22・都市環境24・システムデザイン45・健康福祉68）、1校1学科1名、全体4.0以上または3教科平均4.3以上、2次は11/24〜28。総合型は8種類（ゼミナール・科学オリンピック・グローバル人材育成・SAT/ACT IB・研究室探検・情報ⅠⅡ・T-GLIPsⅠ/Ⅱ）。FAQ12問・出典4本。
3. **`/specialty/osaka-kouritsu/` 新設**（URLを1本追加）
   - 12学部・学域、入学定員2,853人、一般選抜**前期1,728・後期270・中期437**（工学部のみ）。特別選抜は総合型20・指定校17・学校推薦型364・専門学科6・IB5など。
   - 前期配点（21行）: **810点（心理学類の英・国型）から1,575点（医学部医学科）**。法学部1,550（共テ950＋個別600＝国語300・外国語300）、獣医学部1,550（850＋700）、医学科1,575（675＋理科300・数学300・外国語300、面接は配点なし）、工学部1,220（620＋数学250・理科200・外国語150）、農学部1,075（475＋600）、商学部1,025（525＋500）、看護1,350（950＋400）、文学部875、理学部975（475＋500）、生活科学部は975・825・825。
   - 後期・中期配点（19行）: 文学875（小論文400）、法490（190＋小論文300）、経済475（高得点35人・ユニーク15人、個別なし）、商600（個別なし）、数理科学1,025（525＋数学500）、物理800、化学1,030（730＋外国語300）、生物1,000、地球925（口述300）、生物化学1,050（口述200）、工学部中期910（310＋600、3/8・名古屋試験場も）、農の応用925・生命機能950・緑地750、リハ理学1,050・作業950、看護1,000（面接50）、現代システム後期950（850＋面接100）。
   - 個別学力検査の時間割（2/25・26）、2段階選抜（医学科は志願者数にかかわらず）、理学部・工学部の第3志望（中期は同じ類から）、検定料30,000円・入学料282,000円（大阪府民）/382,000円・授業料535,800円・獣医の負担金185,000円、総合型20人と学校推薦型364人の要件（全体4.0＋3教科平均4.2、心理学類は英検2級以上、経済の英語38・数学22、商の英語25・数学15）。FAQ12問・出典4本。
4. **導線**: `/specialty/` の東京都立大カードを改稿後の内容に更新し、大阪大学カードの後に大阪公立大カードを新設。ItemList 109→**110件**。`/site-map/` 2行（東京都立大の表記更新・大阪公立大の追加）、`/specialty/kokkouritsu/` と `/specialty/osaka/` から関連リンク。新設・改稿の2ページにだけ `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
5. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 136→**140問**（東京都立大の配点／後期と外部英語検定／大阪公立大の日程と配点／中期と総合型・推薦）。`llms.txt`・`llms-full.txt`（269,129バイト）・`.md` 301本・sitemap 301URLを同期。
6. **検査（すべてローカルPASS）**: `build.py --check`（301 URL・302ページ・301 MD・feed 117）、`seo_guard_r17` errors 0、`validate_release_r23` 302ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0件（東京都立大に東京国公立のクラスタ節を再付与）、`guides_itemlist` 112本不変。PC幅の表は、nowrapを数値・日付に限り、2ページ18表の推定最小幅が最大392pxで本文幅744pxに収まる。
7. **作業上の修正（記録）**: (1) ツール内でURL定数と本文定数に同じ名前（東京都立大の `SUISEN`、大阪公立大の `BOSHU`）を付けてしまい、後から定義した本文がURLを上書きして出典リンクの href に本文が混入した。`validate_release_r23` の「missing target <section id=」で検知し、本文側を `SUISEN_SEC`／`BOSHU_SEC` に改名して解消。(2) 東京都立大の前期満点の下限を「900点」と書いたが、看護学科の850点が最小なので850点に修正（課題・FAQの2か所）。(3) 大阪公立大の公式サイトは**2026年10月2日のシステム障害で通常サイトが閲覧不能**のため、2027年度要項は臨時お知らせサイト（www.omu.moe）のPDFで確認した。ページの注記と出典にその旨を明記した。
8. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。東京都立大の外部英語検定の換算表は「イメージ」と明記されているため数値を書いていない。
9. **申し送り**: ローカル `main` は本コミット（第41弾 `78504ed` の上、**push待ち**）。`git ls-remote` は実行環境の403で確認できないため、第39弾時点の `origin/main` = `b28dded`（第24弾）を維持。黒田さんの承認後に第25〜42弾を1回でpushし、代表URL（`/specialty/tokyo-toritsu/`・`/specialty/osaka-kouritsu/`・`/specialty/`・`/facts.json`）のHTTP 200とfacts 140を確認する。次弾は東京都立大の2028年度予告、大阪公立大の医学科・獣医学部の推薦詳細、関西学院・関西大学の学部別ページ。

## 第43弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第43弾-ローカル待機-広島大学-岡山大学の2027年度要項/plan.md`）: 「広島大学・岡山大学の2027年度要項整備とAIO144問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r73_hiroshima_okayama_r43.py`（2ページの新設と導線）。

1. **計画との差異（1点・重要）**
   - 計画の `/specialty/hiroshima/`・`/specialty/okayama/` は、いずれも**既存の47都道府県ページ**（広島県・岡山県の受験環境と私立併願。`/area/` と隣県ページからリンク）で、大学のページではなかった。同じURLを大学ページに書き換えると県ページが消え、47都道府県の導線が切れるため、**大学ページは `/specialty/hiroshima-daigaku/`・`/specialty/okayama-daigaku/` として新設**し、県ページの末尾から大学ページへリンクを1本ずつ足した。大学ページを2本にしない（重複を作らない）方針は第42弾と同じ。
2. **`/specialty/hiroshima-daigaku/` 新設**（12学部）
   - 入学定員2,428人・一般選抜**前期1,776人・後期215人**。学部別は総合科学104/18、文学90/20、教育314/27、法145/—、経済115/30、理145/48、医189/—、歯58/22、薬50/3、工384/32（＋工学特別コース女子枠30）、生物生産67/—、情報科学115/15。
   - 前期配点（36行）: 満点は**1,200点（教育第四類 健康スポーツ＝800＋実技400、法学部夜間主＝900＋300）から3,000点（医学部医学科＝1,000＋2,000）**。文学2,000（1,200＋800）、理学部2,400（1,000＋1,400。数学科は数学700・理科350・外国語350）、工学部第一類2,600（1,000＋数学600・理科600・外国語400）、薬2,200（化学400・理科400・外国語400）、歯2,200、口腔保健1,500（900＋600）、情報科学2,200（A型・B型）。
   - 医学部医学科の個別2,000点は**A(s)（数学300・理科1,200・外国語300）／A(em)（数学800・理科200・外国語800）／B（各600）**の3通りで、面接200点は共通。前期は2/25に数学・国語・理科・外国語・小論文・実技、2/26に面接（医学科・保健の理学療法/作業療法・歯学部）。
   - 後期配点（21行）: 総合科学1,800（1,600＋面接200）、文学1,100、経済**2,600（2,200＋小論文400）**、理数学1,000（500＋500）、物理1,200（600＋総合問題600）、化学・地球800（600＋面接200）、歯1,750（1,000＋小論文450・面接300）、口腔1,100、薬科学1,800（1,600＋面接200）、工第一類800〜第四類700、情報科学1,700。後期なしは法・医・生物生産。
   - 共通テストは6教科8科目1,000点（情報100）が基本で、文学1,200（地歴公民400）、法900、教育実技系800、工第三類850、経済後期2,200。**英語民間試験はCEFR B2以上で英語満点**（ケンブリッジ160・英検準1級・GTEC1,180・IELTS5.5・TEAP309・TOEFL iBT72・TOEIC1,560、令和6年4月以降）。
   - 光り輝き入試: 総合型**Ⅰ型50（総合科学18・教育22・法5・生物生産5）・Ⅱ型219**（文学20・教育54・法5・理37・医28・歯11・薬7・工39・生物生産13・情報5）、IB12・社会人25・IGS国外10・国内6・フェニックス若干名。Ⅰ型9/3〜8、Ⅱ型10/2〜7出願、Ⅱ型の最終発表2/10。学校推薦Ⅰ型45（情報科学 地方創生枠）・Ⅱ型48・医学科ふるさと枠18。
   - 出願1/25〜2/3（17:00）、検定料17,000円（法・経済の夜間主10,000円）＋出願手数料990円、入学料282,000円、授業料535,800円。医学部医学科の前期だけ志願倍率約3倍超で2段階選抜（共テ1,000点、不合格は13,000円返還）。前期発表3/8、後期3/20。
3. **`/specialty/okayama-daigaku/` 新設**（10学部＋GDP）
   - 入学定員**2,190人**（要項公表時2,183人＋医学科の増員7）・一般選抜**前期1,492人**（要項1,493人から医学科95→94）。学部別は文学175/120、教育280/127、法208/153、経済210/143、理140/116、医267/202、歯48/32、薬80/54、工640/405、農142/100、GDP60。
   - 特別選抜: 総合型164（文学40・法43・保健43・薬15・教育12・理11）、学校推薦Ⅰ236（工170・農28・教育28・経済5・理5）、Ⅱ158（教育97・経済49・歯12）、医学科の地域枠8（岡山4・広島2・兵庫2）、IB57、私費15、社会人若干、GDP60（4月25・10月Ⅰ期15・Ⅱ期20）。
   - 前期配点（25行）: **共通テスト475点（農）〜950点**＋**個別300点（看護）〜1,400点（理）**。文学1,175（775＋国語200・外国語200）、法1,725（925＋800）、経済1,525（925＋選択2教科300×2）、理2,350（950＋1,400。数900/理400/外100〜数300/理800/外300）、医1,650（**550＋1,100**、面接は点数化）、看護1,075（775＋外国語200・面接100）、放射線1,500、検査1,200、歯1,750（＋面接200）、薬1,750（数学200・理科400・外国語200）、工2,250（950＋数学500・理科500・外国語300）、農1,075（475＋600）。
   - **医学部医学科は出願倍率にかかわらず共テ550点の68%（374点）未満で第1段階不合格**。英語は**リーディング×1.6＋リスニング×0.4**で200点満点に換算し、**CEFR C1・C2の英語資格・検定試験で英語満点**（2025年4月以降・任意提出）。経済は選択パターン別に合格目安人数、工学部は5系で第5志望まで（系により理科の選択が制限）。
   - 日程: 一般出願1/25〜2/3、試験2/25（医・歯・薬薬学科は26日も）、発表3/8、手続3/15。総合型・推薦Ⅰは11/4〜10出願・12/5試験、総合型発表2/10。GDPは4月入学10/5〜15出願・12/5面接・12/21発表。検定料17,000円、入学料282,000円、授業料535,800円（予定）。
4. **導線**: `/specialty/` に2枚のカードを新設し、ItemList 110→**112件**。`/site-map/` 2行、`/specialty/kokkouritsu/` の関連リンク、県ページ `/specialty/hiroshima/`・`/specialty/okayama/` の末尾に大学ページへの節。新設2ページにだけ `mid_cta`＋`line_cro_r28.apply_page` を適用（全ページ一括は未実行）。
5. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 140→**144問**（広島の前期配点／広島の光り輝き入試／岡山の配点／岡山の足切りと英語換算）。`llms.txt`・`llms-full.txt`（272,906バイト）・`.md` 303本・sitemap 303URLを同期。
6. **検査（すべてローカルPASS）**: `build.py --check`（303 URL・304ページ・303 MD・feed 117）、`seo_guard_r17` errors 0、`validate_release_r23` 304ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0件、`guides_itemlist` 112本不変。PC幅の表は、nowrapを数値・日付・短い語に限り、2ページ15表の推定最小幅が最大454pxで本文幅744pxに収まる。
7. **作業上の修正（記録）**: (1) ツール内で広島の出典URL定数 `H_SOGO` と総合型の本文定数 `H_SOGO` に同じ名前を付け、後から定義した本文がURLを上書きして出典リンクの href に `<section id="sogogata">` 以降の本文が混入した。`validate_release_r23` の「missing target <section id=」で検知し、本文側を `H_SOGO_SEC` に改名（第42弾と同じ型の誤り）。(2) 岡山の個別テストの下限を「840点」と書き始めたが、看護学専攻の300点が最小なので修正。(3) 岡山の農学部の共通テストを「5教科の475点」としたが、情報を含む6教科8科目の圧縮なので修正。(4) 医学科の定員増は「一般前期から3人を地域枠へ」と「臨時定員5人」の両方が通知に書かれ、前期の減は1人（95→94）なので、人数の引き算で説明せず通知の記載に沿って「一部を地域枠に移し、臨時定員を加えて地域枠8人」と書いた。
8. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。
9. **申し送り**: ローカル `main` は本コミット（第42弾 `c7025e5` の上、**push待ち**）。`git ls-remote` は実行環境の403で確認できないため、第39弾時点の `origin/main` = `b28dded`（第24弾）を維持。黒田さんの承認後に第25〜43弾を1回でpushし、代表URL（`/specialty/hiroshima-daigaku/`・`/specialty/okayama-daigaku/`・`/specialty/`・`/facts.json`）のHTTP 200とfacts 144を確認する。次弾は広島の学校推薦Ⅱ型の日程詳細、岡山の薬学部推薦とGDP第Ⅱ期の面接、関西学院・関西大学の学部別ページ。

## 第44弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-サイト実測改善-第44弾-ローカル待機-法人向けai講習-ai-traini/plan.md`）: 「法人向けAI講習の受け皿 `/ai-training/` 新設・金沢大学の2027年度整備とAIO148問化」。Netlifyクレジット節約のため**push・IndexNowはせず、ローカル `main` へのコミットで停止**。ツールは `tools/r74_kanazawa_aitraining_r44.py`。

1. **計画との差異（2点・重要）**
   - 計画の「金沢大学 一般選抜（前期/後期…）」は、**2027年度の金沢大学に後期日程がない**（要項 p.4 注1「一般選抜は，前期日程のみ実施し，後期日程は実施しません」、入試情報ページも同旨）。ページは前期日程＋一括入試の構成にし、後期がないことを本文とFAQに明記した。
   - 計画の「総合型・学校推薦型（KUGS特別入試等）」は要項どおり。ただし金沢大学の一般の学校推薦型は**KUGS特別入試の学校推薦型Ⅰ・Ⅱ**として実施され、独自の「公募制推薦」はない。募集人員は総合型133人（Ⅰ25・Ⅱ108）・学校推薦型74人（Ⅰ10・Ⅱ64）。
2. **`/ai-training/` 新設**（法人向け・完全オンライン。塾の料金表とは分離。`/pricing/` の5プランは不変）
   - 対象課題3つ（導入したが使われない／部署ごとに定着しない／管理職が判断できない）＋非エンジニア向けであることの補足。
   - メニューと税別価格: 初回トライアル60分30,000円・90分50,000円（10名まで）、部署別定着ワークショップ90分100,000円、半日実務180,000円、1日集中280,000円、管理職向け判断力研修90分120,000円、4回定着シリーズ600,000円、定着サポート月額30,000〜50,000円、無料デモ（条件付き）。交通費なし・訪問研修なし・準備は黒田塾側。
   - 納品物（事前ヒアリングシート／研修スライド／部署別プロンプト集／AI活用手順書／事後アンケート集計・定着レポート／最終報告書）、時間割（90分・半日・管理職・4回）、ご相談から研修後までの流れ（6段階・期間目安）。
   - 講師は黒田清友（東大文科二類現役・教育学部卒・累計50人以上の指導・執筆とAI実務）。**法人研修の導入実績は「これから作る段階」と明記し、架空の社名・事例は書いていない**。
   - 受注範囲を「研修・教材・資料・分析」に限定し、開発・API連携・インフラ構築・監査・常駐・訪問は行わないと明記。
   - 契約表: 個人事業主（屋号 黒田塾）／**適格請求書発行事業者登録番号は未取得（免税事業者）で、消費税を区分した適格請求書は発行できない**／税込総額契約も可／NDA可・再委託なし／教材の著作権は当方・社内利用は許諾／名簿は終了後削除／住所・電話は請求に応じ開示。
   - 問い合わせはメール（`kiyotomokurodaut@gmail.com`、サイト既存の公開アドレス）とし、会社名・部署・人数・希望時期・関心コース・社内ツール・困りごとの記入項目を提示。§6の「フォーム」は、このサイトにサーバー側フォームがなく（`/contact/` は端末内でLINE文面を作る方式）、push なしでは動作確認もできないため、同じ項目をメールで受ける形に置き換えた。30分のオンライン事前相談（無料）を明記。
   - 構造化データは `Service`＋`Course`5件（hasCourseInstance.offers に price/priceCurrency）＋`FAQPage`10問。価格は `Offer` ノードをトップレベルに置かず、`/pricing/` との不一致判定（#139）に触れない形にした。
   - 塾のLINE導線は、ヘッダー・追従バーと本文末の「受験生・保護者の方へ」に残し、r27の本文中CTAとr28の比較表CTAだけを法人向けの文面（メール相談）に差し替えた（82/82のCRO観点を維持したまま、法人ページに受験相談カードが出ない形）。
3. **`/specialty/kanazawa-daigaku/` 新設**（4学域20学類）
   - 入学定員1,832人・一般選抜**前期1,342人＋一括入試146人（文系68・理系78）**、後期日程なし。
   - 学類別募集人員（24行）: 先導55/40（文20・理20）、観光デザイン55/37、スマート創成55/42、人文138/115、法150/125、経済131/101、学校教育85/56、地域創造83/56、国際81/51、数物78/62、物質化学78/63、機械89/54・フロンティア108/77・電子情報116/61（3学類一括192）、地球社会基盤94/67、生命理工56/45、医学108/77、薬学65/53、医薬科学30/26、保健（看護67/50・診療放射線40/34・医療検査40/30・理学療法15/10・作業療法15/10、2専攻併願20）。
   - 前期配点（25行）: 満点は学校教育A/B・地域創造・文系一括・理系一括の**1,000点**から医学類の**3,050点**（共テ950＋個別2,100＋口述300）。人文525＋800＝1,325、法950＋1,500＝2,450、経済700＋1,050＝1,750、国際1,050＋1,800＝2,850、数物950＋1,500＝2,450（数学600・理科500・外国語400）、3学類一括2,450（数学600・理科450・外国語450）、薬学・医薬科学800＋1,200＝2,000、看護950＋1,500（数学400・理科500・外国語600）、診療放射線750＋1,200＝1,950、医療検査950＋1,600（数学400・理科800・外国語400）、リハ950＋1,500（数学1,000・外国語500）。共テ比率36〜40%（医学類31%）。
   - 融合学域の文系傾斜・理系傾斜（各2,650点）、学校教育のパターンA/B、地域創造の国語傾斜・数学傾斜、国際の数学選択・総合問題選択の個別構成も記載。時間割（2/25 外国語10:30〜12:00・数学13:30〜15:00/15:30・理科16:20〜17:20/18:00/18:20、2/26 総合問題9:30〜11:30・国語13:00〜14:30・医学類口述9:00〜）。
   - 英語外部試験7種の基準（ケンブリッジ140・英検1950・GTEC 960・IELTS 4.0・TEAP 225・TOEFL iBT 42、My Best Score不可）と、共テ英語（R100＋L100＝200点をそのまま）との高点採用。
   - 一括入試: 文系68人（共テ400＝地歴公民200＋外国語200／個別600＝外国語200＋総合問題400）、理系78人（共テ400＝数学200＋外国語200／理科600）。移行先の人数枠（15学類）も記載。
   - KUGS特別入試: 総合型133（Ⅰ25＝経済5・国際20、Ⅱ108＝16学類）、学校推薦型74（Ⅰ10＝経済、Ⅱ64＝医学26・看護12・学校教育7・医療検査6・診療放射線3・リハ5＋5）、デジタル人材46、防災・復興27、女子枠49、医学類高大院2・薬学類高大院10、超然A-lympiad 3、日程表。
   - 出願1/25〜2/3・試験2/25・26・医学類第1段階2/10・合格3/9・手続3/9〜15・検定料17,000円＋880円・入学料282,000円・授業料535,800円（前期267,900×2）。主体性等評価（合計配点の概ね2%・ボーダー層のみ）もFAQで説明。
4. **導線**: `/specialty/` カード新設とItemList 112→**113件**、`/site-map/`（金沢大学・法人向けAI研修の2行）、`/specialty/kokkouritsu/` の関連リンク、`/specialty/ishikawa/` の末尾から大学ページへ。`/ai-training/` へは `/about/`（法人・団体向けのAI研修）と `/pricing/`（法人向けは別料金）と `/site-map/` から接続。
5. **AIO**: `build.py` の `facts_qa()` に4問を追加し `facts.json` 144→**148問**（金沢の配点／一括入試と英語外部試験／KUGS特別入試／法人向けAI研修の内容と料金）。`llms.txt`・`llms-full.txt`（276,219バイト）・`.md` 305本・sitemap 305URLを同期。
6. **検査（すべてローカルPASS）**: `build.py --check`（305 URL・306ページ・305 MD・feed 117）、`seo_guard_r17` errors 0、`validate_release_r23` 306ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0件、`guides_itemlist` 112本不変。PC幅の表は13表の推定最小幅が最大322pxで本文幅744pxに収まる。
7. **作業上の修正（記録）**: 出典URLの定数 `K_BOSHU` と本文の募集人員セクション `K_BOSHU` に同じ名前を付け、後から定義した本文が出典リンクの href に混入した（第42・43弾と同じ型）。`validate_release` の「missing target <section id=」で検知し、URL側を `K_BOSHU_URL` に改名。看護学専攻・医療検査技術学専攻の個別テストを「国語400…」と書き始めたが、要項の配点は数学・理科・外国語で、国語は共通テストのみ。表を要項の値に直した。総合型Ⅱ型の対象を「15学類」と書いたが16学類（医学類の特別枠2人を含む）なので修正。
8. **線引き**: 料金5プラン・単価3,000円/12,000円・年間一括・特商法・プライバシー・オンライン専業・合格実績の標準表記は不変。要項の記載だけを転記し、合格最低点・得点率・倍率・合格保証は書いていない。他塾の評価もしない。法人研修の実績・年数・社名は書いていない（「これから作る段階」と明記）。自宅住所・電話は法人ページにも書かず、請求に応じて開示する形にした。
9. **申し送り**: ローカル `main` は本コミット（第43弾 `98099f6` の上、**push待ち**）。`git ls-remote` は実行環境の403で確認できないため、第39弾時点の `origin/main` = `b28dded`（第24弾）を維持。黒田さんの承認後に第25〜44弾を1回でpushし、代表URL（`/ai-training/`・`/specialty/kanazawa-daigaku/`・`/specialty/`・`/facts.json`）のHTTP 200とfacts 148を確認する。次弾は金沢大学の2028年度予告、薬学類・医薬科学類の個別理科の科目指定、法人ページのフォーム化（Netlify Forms を使うか、メールのままにするか）、関西学院・関西大学の学部別ページ。

---

## 第45弾準備（2026-11-29 17:5x）: GSC「Dataset」構造化データ警告の修正（ローカル完結・pushなし）

Search Console が 2026-11-29 16:08 に `https://kurodaschool.jp/` の Dataset 構造化データについて3件の警告（重大ではない問題）を通知: 「項目 creator のオブジェクト タイプが無効」「項目 publisher のオブジェクト タイプが無効」「項目 license がありません」。

1. **原因**: Dataset ノードは `/data/todai-bunkei-math-50years/` の1ページだけが出力している（サイト内で `"@type": "Dataset"` は他にない。GSCの通知URLはプロパティのルート表示）。`tools/generate_todai_math_r30.py` と `build.py` の `facts_datasets()` が、`creator` / `publisher` を `{"@id": ".../#organization"}` の参照だけにしており、`@type` のないオブジェクトとして読まれていた。`facts_datasets()` の `license` は説明文で、URLではなかった。
2. **修正**: 両方で `creator` / `publisher` を `Organization`（`@type`・`@id`・`name`「黒田塾」・`url`）に明示。`license` を `https://kurodaschool.jp/data/#citation`（`/data/` の「引用のしかた」節）に変更し、従来の説明文は `usageInfo` に移した。`facts.json` の `datasets` も同じ形。
3. **ついでに直した既存の綻び**: `tools/generate_region_pages_r24.py` が古いコピーの `r17-components-7643958526ba.js`（内容は現行と同一・ファイル名のハッシュだけ不一致＝`_headers` が must-revalidate）を出力しており、データページを再生成すると deep audit #108 が WARN になっていた。現行ハッシュの `r17-components-57293ff87914.js` に更新。あわせて、公開済みHTMLにだけ入っていた「（副タグのみで64問）」の一文を生成側にも戻した（再生成で欠落しないように）。
4. **検査**: `build.py --check`（305 URL・306ページ・305 MD・feed 117）、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`generate_todai_math_r30.py --check` ok、`ga4_r28` / `line_cro_r27` / `line_cro_r28` / `faq_schema_r28` の `--check` 差分0。
5. **制約**: 第44弾と同じく push・IndexNow はしていない。ローカル `main` にコミットして停止。Search Console の再検査（修正の検証リクエスト）は push 後でないと実行できない。

## 検索ワード台帳（2026-11-29）: 依頼文354語の3分類

黒田さんから届いた14カテゴリ354語を `coordination/seo-keyword-source-2026-11-29.txt` に原本として保存し、`coordination/seo-keyword-ledger-data.json` に仕分けを書き、`python3 tools/seo_keyword_ledger_all.py` で `coordination/seo-keyword-ledger-all.md`（1056行）を生成する。

- 集計: 354語 / 即ページ化30ページ・92語 / 既存ページへH2組み込み225語 / 台帳のみ37語。
- 既存でtitle・H1が受ける語39、既存H2が14、未対応301。自動照合の誤検出（「北大 対策」が東北大学、「塾 少人数」が津田塾、「医学部 塾」が慶應医学部など6語）は `false_positives` で未対応に戻した。
- 最大の穴は「地方国公立」12語（既存ページに一言も出てこない唯一のクラスタ）。
- 30ページの想定URLは `/specialty/` に8本（地方国公立・旧帝大・MARCH塾・早慶塾・医学部塾・足切り・MARCH合格最低点・早慶合格最低点）、`/study-guides/` に22本。
- ページ生成は次の指示（承認）後。今回は選定までで、記事本文は書いていない。

## 第46弾 記録（2026-11-29・ローカルコミット・push待機）

依頼（計画 `handoffs/🚀-第46弾-即ページ化前半15ページの一括生成-ローカル完結/plan.md`）：「即ページ化30件」の前半15ページ（台帳 #1〜#15）を `repos/A` で一括生成し、内部リンク・`facts.json`・`llms-full.txt`・全SEO/AIO検査PASSまでローカル完結で仕上げる。Netlifyクレジット節約のため**push・IndexNowはしない**。

1. **作ったページ（15本・本文合計71,433字）**: `/specialty/chihou-kokkouritsu-juku/`（配分4類型・共テ何割の逆算・記述の科目別観点・前期後期と私立の併願・推薦・浪人・就職）、`/specialty/kyutei-juku/`（7大学の二次の性格＋足切り＋科目構成での併願）、`/specialty/march-juku/`（5大学の方式差・頼む範囲の絞り方・形態比較・費用・併願）、`/specialty/sokei-juku/`（学部単位・慶應小論文100/200点・英語の土台と処理）、`/specialty/igakubu-juku/`（指導範囲の明示・理科の分担3型・面接小論文・浪人費用・地域枠）、`/study-guides/juku-itsukara/`・`chugaku-juku-itsukara/`・`juku-hiyo-souba/`・`chugaku-juku-hiyo/`・`koukou-juku-hiyo/`・`12gatsu-kara/`・`kou3-aki-maniau/`・`chugaku-shou6-aki-nobinai/`・`koukou-naishin/`・`koukou-chu3-aki/`。ツールは `tools/generate_ledger_pages_r46.py`（本文 `tools/ledger_r46_pages_a/b/c.py`、組み立て `tools/ledger_r46_common.py`、テンプレートは r37_pages.py の共通部品）。
2. **数値の線引き**: 料金5プラン・単発3,000円・スポット12,000円・年間一括549,900円のみ。塾費用の平均は文科省「令和5年度子供の学習費調査」（公立小75,194／中230,385／中3 341,220／高147,140円、支出家庭 約193,000／349,000／381,000円）を出典リンク付き。大学配点・内申の配点・自治体助成の金額は断定せず要項・窓口へ。合格実績・合格最低点は書いていない。高校受験系3本は「中学生の学習管理・基礎固めとして対応」と明記。
3. **導線**: 47都道府県ページ全て＋旧帝大7大学・東大文系・国公立・MARCH・早稲田・慶應・医学部分担・慶應医学部・高1高2・高3スケジュール・塾選び系から文脈リンク。被リンクは chihou 59・kyuteidai 59・march-juku 5・soukei 6・igakubu 5、ガイド6〜11本（すべてmain内）。`/specialty/` カード5枚＋ItemList **113→118**、`/study-guides/` カード10枚（件数表示121）、`/site-map/` 15行。
4. **AIO**: `build.py` の `facts_qa()` に8問追加で facts **148→156問**。`llms.txt`・`llms-full.txt`（**290,403バイト**）・`.md` **320本**・sitemap **320URL**・feed 127件。
5. **検査（ローカルPASS）**: `build.py --check`（320 URL・321ページ・320 MD・feed 127）、`seo_guard_r17` errors 0、`validate_release_r23` 321ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` **62/62**、`table_class` 0件、`line_cro_r27/r28 --check` 0件、`related_links_r31 --check` 0件、`guides_itemlist` 122本、`ga4_r28`/`faq_schema_r28` 差分0。
6. **作業上の修正（記録）**: (1) `line_cro_r27.py` の一括実行で全ページの本文中CTA見出しが共通文言に上書きされる事故を起こし、`git checkout -- public/` で戻して「新設15ページにだけ r27→r28 の apply_page」に変更した。第44弾までの運用（新設ページにだけ当てる）に合わせた形。(2) `/study-guides/` の初期表示重量が220KBを345バイト超過（deep #110）。カード説明の短縮で解消。(3) 「前期・後期で合計2校まで」は中期日程を設ける公立大学で3校になり得るため、「それぞれ1校ずつ（中期を設ける公立大学もある）」に修正。(4) 未作成の `/study-guides/gakuhi/` を関連リンクに入れて `build.py` が dead link で停止。`/study-guides/suisen-hogosha/` に差し替え。
7. **申し送り**: ローカル `main` は本コミット **`b25038c`**（第45弾準備 `f26917c` の上、**push待ち**）。残り15ページ（#16〜#30）は未着手。次は塾の移行・比較5本（辞めたい伝え方・辞めるタイミング・転塾デメリット・オンライン対面比較・ついていけない）、指定校評定・公募推薦・志望理由書例文・高校受験面接、足切り・MARCH/早慶合格最低点、学費。

## 第47弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第47弾-重複url統合と即ページ化後半15ページ制作-7時間seo強化/plan.md`）: 本番既存3URLとの重複整理を最優先で行い、検索ワード台帳の後半15ページ（#16〜#30）を制作、全検査PASSでローカルコミット。**push・IndexNowはしない。**

1. **重複統合**: `origin/main` の `/specialty/sokei-juku/`・`/specialty/kyutei-juku/`・`/specialty/chihou-kokkouritsu-juku/` に、第46弾の `/specialty/soukei-juku/`・`/specialty/kyuteidai/`・`/specialty/chihou-kokuritsu/` の節（表・チェックリスト）・FAQ・まとめを統合し、重複3ディレクトリを削除。main内テキストは sokei 6,489→8,867字（FAQ9→15問）・kyutei 3,378→6,898字（4→10問）・chihou 3,699→7,962字（5→11問）。参照は47都道府県ページ・specialtyカード/ItemList・site-map・keio/waseda/march・build.pyのQ&A source・台帳・生成ツールまで正規URLへ差し替え。ツール `tools/merge_dup_specialty_r47.py`・`tools/fix_r47_links.py`。
2. **後半15ページ**: `/study-guides/` 10本（juku-yametai-tsutaekata・juku-yameru-timing・tenjuku-demerit・online-vs-taimen・juku-tsuiteikenai・shiteikou-hyotei-tarinai・koubo-suisen-taisaku・shibou-riyusho-reibun・koukou-mensetsu・gakuhi）と `/specialty/` 3本（ashikiri・march-gokakusaiteiten・soukei-gokakusaiteiten）、`/study-guides/` 2本（juku-awanai-sign・juku-iminashi）。ツール `tools/generate_ledger_pages_r47.py`・`tools/ledger_r47_common.py`・`ledger_r47_pages_a/b/c.py`。本文 約62,000字（main内72,496字）。設計書（1,200字・固有データ・FAQ5問とJSON-LD一致・結論ボックス・LINE/AI診断/フォームの3導線・内部リンク8〜14本・著者ボックス＋更新日）は全15ページで `audit()` PASS。
3. **数値の線引き**: 合格最低点・足切りは具体的な点数を書かず、公表資料の確認先と目標点への変換だけ。学費は国立標準額（入学料282,000円・授業料535,800円・4年2,425,200円）と計算シートのみで、私立納付金・就学支援金・奨学金の額は書かない。クーリング・オフは制度と8日以内の枠組みのみ。
4. **導線・AIO**: `/study-guides/` カード12枚（121→134件）・`/specialty/` カード3枚＋ItemList 118→121・`/site-map/` 19行・既存ページからの文脈リンク18か所。`facts_qa()` に7問追加（156→163問）。
5. **検査**: `build.py --check` PASS（sitemap 335URL・336ページ・MD 335本・feed 142件・facts 163問・llms-full 302,223バイト）、`seo_guard_r17` errors 0、`validate_release_r23` 336ページ、`seo_aio_meo_audit` **82/82**、`seo_deep_audit_r32` 61 PASS/1 WARN（#110 `/study-guides/` 220KB境界。第46弾の5件超過から1件へ）。
6. **申し送り**: `origin/main` には `/specialty/kyutei/` と `/specialty/kyutei-juku/` など、今回の3組以外にも旧帝大系の重複候補が残る。設計書C04（`/nantonaku/`14本）とC18（`/about/naming/`）は第48弾で着手。記録は `coordination/7h-seo-sprint-log.md`。

## 第48弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第48弾-同名判別-about-naming-nantonaku-14本-プ/plan.md`）: 7時間SEO強化マラソン（00:07〜07:07）の第2走者。C04「なんとなく塾に通う」14本とC18「同名塾の判別」を新設し、LINEプリフィル導線を全ページに配線。**push・IndexNowはしない。**

1. **`/nantonaku/` ピラー＋配下13本**: ピラーは「なんとなく」を4類型（親が決めた／友達が行く／成績が怖い／行かないと不安）に分解し、8問チェック、類型別の処方表、目的3点・演習量3点・答案2点・生活2点の**10点満点**で「辞める／続ける／変える」を判断する表を掲載。配下は seiseki（3点検）・yameru-timing（3状態）・tsutaekata（3方向の伝え方）・mottainai（もったいないの3種）・shu1（週1＝月6時間）・imi（役割3層）・chuugakusei（内申と学期の区切り）・kaeru（変える対象の分解）・hiyoutaikouka（時間単価・総額・添削単価）・yamedoki（4つの区切りと手続き）・mokuteki（1行の目的）・toriaezu（入塾前5つ）・nantonaku（当事者向け8問）。第47弾の `/study-guides/juku-yameru-timing/` 等とは「目的がないまま通う状態の診断・週1・費用対効果・中学生・4類型」に軸足を分け、相互リンクで補完。
2. **`/about/naming/`（C18・最優先）**: 同名の塾・法人（行政書士講座 kurodajuku.com／水戸の黒田学習塾・オンライン黒田塾／福岡の株式会社総合医療コンサルタント黒田塾／大阪の黒田進学ゼミ）との違いを、URL・代表名・指導形態・問い合わせ先の4項目で判別。**所在地は書かない**（`/legal/` が「請求に応じ提供」のため。計画の「東京都文京区」は公開情報ではないので採用しなかった）。`/about/#naming` は残し、詳細ページへリンク。
3. **品質**: 15ページの本文合計 **60,200字**（平均4,013字、最小3,074字）、FAQ **77問**（本文とJSON-LDを同一配列から生成）、内部リンク各8〜14本、結論ボックス・著者ボックス・更新日2026-12-01。ツール `tools/s48_generate.py`・`s48_common.py`・`s48_nantonaku_a/b/c/d.py`・`s48_naming.py`、`audit()` で全15ページPASS。
4. **LINEプリフィル導線**: `/assets/line-cta-s48.js`・`.css` を全350ページに配線（`tools/s48_line_cta.py`）。初期hrefは `lin.ee/VKV65IQ` のまま、JSで `oaMessage/%40670gzfpd/?`＋ページ別文面（`#seo:{cluster}`・`#page:{slug}`）へ差し替え。`[data-prefill]` に「この文面が入力済みで開きます」のプレビュー、5つの安心要素（通話なし／勧誘なし／24時間以内／文面入力済み／相談だけでもOK）。固定バーは既存 `.r27-sticky` を統合して二重に作らず、閉じたらsessionStorageで再表示しない。`/shindan/` の `.ks-line-fixed` との二重バーを解消し、診断結果の oaMessage を固定バーへ引き継ぐ。GA4は `line_click` を送るが、`analytics-r28.js` があるページでは二重計上を避けて既存計測に任せる。
5. **導線・AIO**: `/site-map/` に14行の節＋naming行、`/about/#naming`・`/contact/`・`/legal/`・トップ・`/study-guides/` からリンク、既存7ページに文脈リンク。`facts_qa()` 163→**168問**、sitemap **350URL**・`.md` 350本・feed 157件。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 351ページ、`seo_aio_meo_audit` **82/82 PASS**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（#110 `/study-guides/` 230KBは既存の境界値WARNが+10KB。新規CSS/JSの分）。
7. **申し送り**: コミット `57636fd`（push待ち）。第49弾はC01中学受験ピラー `/chugaku-juken/`＋主要23本と、`/specialty/kyutei/` と `/specialty/kyutei-juku/` の重複統合。詳細は `coordination/7h-seo-sprint-log.md`。

## 第49弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第49弾-旧帝大重複統合とc01中学受験ピラー-前半12本-7時間seo強化/plan.md`）: 7時間SEO強化マラソン（00:07〜07:07）の第3走者。旧帝大の重複URLを一本化し、C01中学受験ピラーと前半12本を新設。**push・IndexNowはしない。**

1. **旧帝大の重複統合**: `origin/main` の `/specialty/kyutei/`（26KB・FAQ4問）と `/specialty/kyutei-juku/`（ローカル正規・38KB・FAQ10問）を突き合わせ、章（h2）8件すべてが正規側で受けていることを確認して重複側を削除方向で一本化。`tools/merge_dup_kyutei_r49.py`（冪等・`--check`）で、見出し対応表の検査→重複ディレクトリ削除→`public/` の参照差し替え（更新日2026-12-01）→台帳修正→`_redirects` に301（`/specialty/kyutei/`・`/specialty/kyutei`）。**origin をマージした後に1回実行する必要がある**（origin側の11ファイルが `/specialty/kyutei/` を参照している）。
2. **C01 `/chugaku-juken/` ピラー＋前半12本（13本）**: juku-nashi（塾なしの4条件）・tekisei-kensa（適性検査の3つの力と記述5ステップ）・mensetsu（5系統＋志望理由3段）・kobetsu（向く条件と90分の組み方）・online（成立3条件と体験で見る5点）・sho4（3つの型）・sho5（戻す単元を3つに絞る）・sho6-maniau（月別分岐と捨てる判断）・sansu-nigate（苦手の3層）・shukudai（解く・直す・読むの3分類）・kakomon（9月開始・3年分2周・失点4分類）・iminasi（やめる前の5点検）。本文 **65,135字**（最小4,525字）・FAQ **79問**・内部リンク各10〜14本。`s49_common.audit()` で13本すべてPASS。
3. **棲み分け**: 既存の `chugaku-juku-itsukara`（開始時期）・`chugaku-juku-hiyo`（費用）・`chugaku-shou6-aki-nobinai`（小6秋の原因）・`chugaku-juku-follow`（集団フォロー）・`kakomon-start-timing`（中学・大学共通のいつから）・`juku-iminashi`・`nantonaku/` は残し、軸足を分けて双方向リンク。ピラーの配下一覧はFAQの後・まとめの前に置き、本文リンクは8〜14本を維持。
4. **数値の線引き**: 黒田塾の公開料金（5プラン・単発添削3,000円・スポット12,000円・年間一括2か月分無料）と、そこから計算した時間単価・総額・時間割のみ。中学受験の費用相場・偏差値・合格実績・合格最低点・学校別の入試日は書いていない。
5. **導線・AIO**: `/site-map/` 節20行・トップ1本・`/study-guides/` 案内・既存7ページに文脈リンク。`facts_qa()` **168→175問**、`llms.txt` グループ、`llms-full.txt` に中学受験の節。sitemap **350→363URL**・`.md` 350→363本・feed 157→170件。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 364ページ、`seo_aio_meo_audit` **82/82 PASS**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`line_cta --check` 差分0。
7. **申し送り**: コミット `50fbc6d`（push待ち）。第50弾はC01後半9本＋C02高校受験ピラー前半、およびマージ後の `merge_dup_kyutei_r49.py` 実行。詳細は `coordination/7h-seo-sprint-log.md`。

## 第50弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第50弾-c01中学受験後半9本-c02高校受験ピラー-前半8本-7時間se/plan.md`）: 7時間SEO強化マラソン（00:07〜07:07）の第4走者。C01中学受験の後半9本でピラーを完成させ、C02高校受験ピラー `/koko-juken/` と前半8本を新設。**push・IndexNowはしない。**

1. **C01 後半9本**: juku-yasui（年間総額と1時間換算）・ganzho（願書の材料集めと12項目チェック）・kokugo-kijutsu（条件整理と字数別の型）・tsuiteikenai（内容・速度・量の3型）・yametai（辞めたい理由5つと退塾手順）・oya-support（学年別の役割と丸つけ）・stress（減らす順番と休ませる判断）・tenshuku（理由を1つに絞る・コストと時期）・hensachi（追う数字を変える・失点4分類）。本文 **38,739字**・FAQ 54問・全9本PASS。ピラーの配下一覧を21本に作り直し（`hasPart` 21）。
2. **C02 ピラー＋前半8本（9本）**: 3層（内申・当日点・制度）・学年別カレンダー・塾4形態・1週間の型と定期テスト前2週間・内申の3作業・料金・失敗3型。配下は juku-itsukara・chu3-natsu・kobetsu・online・shibouko・heigan・suisen・iminasi。本文 **36,774字**・FAQ 54問・全9本PASS。既存の `koukou-naishin`・`koukou-chu3-aki`・`koukou-juku-hiyo`・`koukou-mensetsu`・`koukou-juken-online-juku` は残し、軸足を分けて双方向リンク（FAQ直前に `s50:xlink`）。
3. **数値の線引き**: 黒田塾の公開料金と、そこから計算した時間単価・年間総額（週1 659,880円／年間一括549,900円など）、夏の40日×6時間＝240時間、往復2時間×200日＝約1,100時間だけ。他塾の月謝相場・偏差値・合格実績・合格最低点・学校別入試日は書かない（入試日程は都道府県差として「教育委員会の発表で確認」に統一）。
4. **導線・AIO**: `/site-map/` に高校受験の節15行（中学受験の節は21本に更新）、トップ1本、`/study-guides/` 案内、既存5ページに文脈リンク、被リンク3本未満の解消2件。`facts_qa()` **175→182問**、`llms.txt`・`llms-full.txt` に高校受験の節。sitemap **363→381URL**・`.md` 363→381本・feed 170→188件。
5. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 382ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`line_cta --check` 差分0。
6. **申し送り**: 第51弾はC02後半6本（`shouronbun`・`futoko`・`chu2`・`chu1`・`suberidome`・`yametai`）＋C03大学受験ピラー `/daigaku-juken/`。マージ後に `merge_dup_kyutei_r49.py` を1回実行。詳細は `coordination/7h-seo-sprint-log.md`。

## 第51弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第51弾-c02高校受験後半6本-c03大学受験ピラー-前半10本-7時間s/plan.md`）: 7時間SEO強化マラソン（00:07〜07:07）の第5走者。C02高校受験の後半6本でピラーを完成させ、C03大学受験ピラー `/daigaku-juken/` と前半10本を新設。**push・IndexNowはしない。**

1. **C02 後半6本**: shouronbun（3段落の型と字数別の要素数）・futoko（確認する3つと全日制以外の類型）・chu2（苦手の特定と23か月の費用）・chu1（塾が必要な3条件と35か月の費用）・suberidome（合格しても通う学校か・入学金の期限）・yametai（辞めたい理由4類型と学年別の判断）。本文 **26,351字**・FAQ 36問・全6本PASS。ピラーは配下14本の一覧で作り直し（`hasPart` 14・本文5,276字）。
2. **C03 ピラー＋前半10本（11本）**: 3層（方式・科目・時間）・逆算4ステップ・学年別カレンダー・塾4形態・週の型・料金・失敗3型。配下は keikaku・sankosho-route・kobetsu・online・dokugaku・tensaku・ko3-natsu・seiseki-agaranai・ronin・iminasi。本文 **40,367字**・FAQ 66問・全11本PASS。新規17本の合計は **66,718字・FAQ 102問**。
3. **棲み分け**: 既存の `/university-exam/`（サービス）・`/specialty/`（志望校別）・`/study-guides/` の14本（juku-itsukara・dokugaku-susumekata・kou3-aki-maniau・12gatsu-kara・university-study-plan・yobiko-vs-kojinjuku・kobetsu-vs-shudan・seiseki-agaranai・juku-iminashi・online-vs-taimen・eizo-jugyo-tsukiaikata・小論文・科目別添削）は残し、軸足を分けて双方向リンク。高校受験も `chugaku-juken/yametai`・`study-guides/juku-yametai`・`heigan`・`juku-itsukara` と分けた。
4. **数値の線引き**: 黒田塾の公開料金と、そこから計算した時間単価・総額（12か月288,000〜1,259,880円、年間一括799,900円＝週2、中1から35か月2,799,650円など）、300ページ3周＝48日、夏400時間の内訳だけ。他塾の相場・偏差値・合格実績・合格最低点・入試日程・不登校の出席扱いの条件は書かない（募集要項・教育委員会・学校で確認に統一）。
5. **導線・AIO**: `/site-map/` に大学受験の節24行（高校受験は14本に更新）、トップ1本、`/study-guides/` 案内、既存14ページに文脈リンク、被リンク3本未満3件を解消。`build.py` に `DAIGAKU_PATHS` と大学受験の節、`facts_qa()` **182→191問**、`llms.txt`・`llms-full.txt` に大学受験の節。sitemap **381→398URL**・`.md` 398本・feed 205件。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 399ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`line_cta --check` 差分0。
7. **申し送り**: コミット `4d18041`（push待ち）。第52弾はC03残り5本（kyotsu-test・shouronbun・sogogata・juku-hiyou・itsukara）＋`/school/` 4本＋C05/C06強化。マージ後に `merge_dup_kyutei_r49.py` を1回実行。詳細は `coordination/7h-seo-sprint-log.md`。

## 第52弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第52弾-c03大学受験残り5本-school-数学4本-c05-c06成績/plan.md`）: 7時間SEO強化マラソン（00:07〜07:07）の第6走者。C03大学受験の残り5本でピラーを完成させ、志望校別の数学 `/school/` 5本とC05/C06の学習ガイド5本を新設。**push・IndexNowはしない。**

1. **C03 残り5本**: kyotsu-test（配点と現在地からの年間設計・形式に慣れる期間）・shouronbun（評価4観点・時間配分・12本の練習量）・sogogata（書類3種類・面接・一般との配分）・juku-hiyou（5項目の年間総額と12/24/36か月）・itsukara（予備校の進度・季節講習・入塾前4点）。本文 **23,012字**・FAQ 30問。ピラーは配下15本＋志望校別4本の一覧で作り直し（`hasPart` 15・本文5,189字）。
2. **志望校別の数学 `/school/`（ハブ＋4本）**: todai-bunkei-sugaku は自前の東大文系数学50年・200問データ（主分野は図形と方程式49・微積分42・確率31＝61%、直近10年40問で65%、標準124・やや難68・難8、文理共通39）を本文に使い、`/data/todai-bunkei-math-50years/` と双方向リンク。waseda は学部ごとの方式を1枚の表に、march は5大学を絞って過去問9〜15回、igakubu は完答を狙わず4問中3問で7割。本文 **23,186字**・FAQ 30問。
3. **C05/C06 の5本**: shogakusei-juku-seiseki（学校か塾か・土台3つ・宿題の解き直し）・chuugakusei-yaruki（睡眠・部活・スマホ・5分の設計・声かけの型）・benkyou-shuukan（きっかけ→行動→記録・週15分の見直し）・fukushuu-dekinai（印3種類・復習3層・解き直しノート）・kobetsu-seiseki-agaranai（5つの数字・90分の配分・やめた後の設計）。本文 **20,956字**・FAQ 30問。`/study-guides/` のカード5本と案内、ItemList 134→139件。
4. **数値の線引き**: 黒田塾の公開料金と計算した総額（12か月288,000〜1,259,880円／年間一括240,000〜1,049,900円／24か月1,319,760円）、単発添削の本数別金額、文部科学省「令和5年度子供の学習費調査」（公立小75,194円・公立中230,385円・公立高全日制147,140円、支出した家庭 約193,000／約349,000／約381,000円）、自前データの集計だけ。他塾の月謝・偏差値・合格最低点・合格実績・入試日程・配点は書かず、「募集要項で確認」に統一。全15ページに「合格を保証するものではありません」。
5. **導線・AIO**: `/site-map/` の大学受験の節を15本＋志望校別5本に更新、`/specialty/` に志望校別の案内、既存23ページに文脈リンク、被リンク不足7件を解消。`build.py` に `DAIGAKU_PATHS`（15）と `SCHOOL_PATHS`（5）、llms の節2つ、`facts_qa()` **191→199問**。sitemap **398→413URL**・`.md` 413本・feed 220件。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 414ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`line_cta --check` 差分0。
7. **申し送り**: 第53弾はC07形態比較（8語）・C08費用（6語）・C14学習計画（6語）・C15不登校/独学/通信（6語）・C17保護者（4語）の抜本強化と、C05/C06の未着手語（塾 成績 上がらない 中学生、塾 行っても 成績 上がらない、転塾 タイミング、塾 辞めさせたい 親）。`/school/` は `tools/s52_common.py` の `SCHOOL_CHILDREN` に追記して `s52_generate.py` を再実行すれば一覧・hasPart・サイトマップが同時に更新される。マージ後に `merge_dup_kyutei_r49.py` を1回実行。詳細は `coordination/7h-seo-sprint-log.md`。

## 第53弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第53弾-p5形態比較-hikaku-c07-c08費用-c05-c06残り/plan.md`）: 7時間SEO強化マラソン（00:07〜07:07）の第7走者。P5形態比較ピラー `/hikaku/` とC07/C08の8本、C05/C06の学習ガイド3本の計12本を新設。**push・IndexNowはしない。** 当時の詳細は `coordination/7h-seo-sprint-log.md` の「第7走者（第53弾）」に記録（status への転記が第54弾の時点まで漏れていたため、ここに要約を補う）。

1. **`/hikaku/` ピラー＋8本**: 4形態を「進度を決める人・質問・計画と進捗・費用の作り方」の5軸で並べ、任せる範囲から形態を絞る。配下は `online-demerit`・`kateikyoshi-juku`・`online-ryoukin`・`erabikata-chugakusei`・`taiken-jugyo`・`kobetsu-getsu-souba`・`yasui-online`・`joseikin`。本文6,081字＋各4,119〜5,203字・FAQ 54問。
2. **C05/C06 の3本**: `chuugakusei-juku-seiseki`（定期テスト／実力テスト／内申の3分岐）・`juku-ittemo-nobinai`（効果を5つの数字で測る）・`tenjuku-timing`（5つのサイン＋学期の区切り＋費用の二重）。本文 12本合計 **56,644字・FAQ 72問**。
3. **数値の線引き**: 黒田塾の公開料金と文部科学省「令和5年度子供の学習費調査」の学習塾費のみ。他塾の月謝・合格実績・偏差値・自治体助成の額と要件は書かない。
4. **導線・AIO**: `/site-map/` に形態比較の節（`s53:hikaku-site-map`）、`/study-guides/` カード3本と案内、既存23ページに文脈リンク、ItemList **139→142件**、`facts_qa()` **199→211問**。sitemap **413→425URL**・feed **232件**。
5. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 426ページ、`seo_aio_meo_audit` **82/82 PASS**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0。
6. **コミット**: `79608b2`（12本新設）・`979bb60`（`/hikaku/taiken-jugyo/` の質問文と服装の例を修正）・`8cc636e`（スプリントログ追記）。

## 第54弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🔧-第54弾仕上げ-疑問形h3追加-全検査pass-ローカルコミット/plan.md`）: 7時間SEO強化マラソンの第8走者。C14学習計画ピラー `/plan/` と配下6本、C15不登校・通信制／C17保護者の学習ガイド8本の計15本を仕上げ、疑問形H3の追加と全検査PASSまで持っていった。**push・IndexNowはしない。**

1. **C14 学習計画（`/plan/` 7本）**: ピラーは「期間・単位・記録の3層」を軸に、年間カレンダーの逆算・週へ落とす5手順・模試復習の組み込み・崩れたときの直し方。配下は `keikakuhyou`（計画表を3枚に分ける）・`1week-chuugakusei`（中1 週9時間／中2 13.5時間／中3 18時間と平日90分の内訳）・`moshi-fukushuu`（自己採点60分＋直し120分＋類題90分＋再テスト30分）・`hensachi-ageru`（正答率帯で解く問題を変える）・`kiroku`（時間・問題数・正答率の3つ）・`kakomon-nannen`（目的別の年数と1年分の所要時間）。
2. **C15/C17 の8本**: `futoko-daigaku-juken`（出願資格3ルート・調査書）・`juku-ikenai-online`（行けない理由5つとオンラインで埋められる範囲）・`tsushinsei-daigaku-juken`（通信制3型・単位・出願書類）・`juku-awanai-ko`（合わない子の5類型と調整）・`juken-oya-dekirukoto`（親ができること4つ・不安の3分類）・`moshi-kekka-mikata`（結果票の5つの数字）・`kodomo-yaruki-koekake`（やる気の3段階と声かけ4型）・`juku-dai-takai-tomobataraki`（「高い」の3つの意味・送迎時間のコスト換算）。合計 **65,352字・FAQ 90問**・本文内リンク10〜12本・全15本PASS。
3. **数値の線引き**: 黒田塾の公開料金（5プラン・12か月と年間一括・単発3,000円・スポット12,000円）と文部科学省「令和5年度子供の学習費調査」の学習塾費（公立小75,194円／公立中230,385円／公立高全日制147,140円）のみ。他塾の月謝・偏差値・合格実績・合格最低点・入試日程・不登校の出席扱いの要件は書かない。
4. **仕上げで直した点**: ①`/plan/` 配下6本のパンくずが `crumbs` の順序逆で内部リンク切れ14件（#12 FAIL）→ `s54_generate.py` 再実行で解消。②「？」付きH3が0本（#26 WARN）→ 15ページに各2つ、表の直前に追加。③学習ガイド同士の関連リンク3本未満（#77 WARN 8本）→ `related_links_r31.py` の `OVERRIDES` に新8本を内容指定で追加し、同ツールの `TODAY` を 2026-12-01 に更新。
5. **導線・AIO**: `/site-map/` に2節（`s54:plan-site-map`・`s54:guide-site-map`）、`/study-guides/` にカード8本と案内、既存20ページに文脈リンク（`s54:xlink`）、ItemList **142→150件**、`facts_qa()` **211→226問**、`build.py` に `PLAN_PATHS`・`GUIDE54_PATHS` と llms の節2つ。sitemap **425→440URL**・HTML **441ページ**・`.md` **440本**・feed **247件**。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 441ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（#104・#108・#110はいずれも既存WARN）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0。
7. **申し送り**: 第55弾はC13科目別（設計書84ページ）の入口として `/subject/` ピラー＋主要科目。既存の科目別学習ガイド18本は残し、「頻出単元の順番と1問あたりの時間」で軸足を分ける。マージ後に `merge_dup_kyutei_r49.py` を1回実行。詳細は `coordination/7h-seo-sprint-log.md` の「第8走者（第54弾）」。

## 第55弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第55弾-c13科目別ピラー-subject-前半10本-7時間seo強化/plan.md`）: 7時間SEO強化マラソンの第9走者。C13科目別の入口として `/subject/` ピラーと前半10本（算数・数学ⅠA・ⅡB・ⅢC・英語長文・英作文・リスニング・現代文・古文・漢文）を新設。**push・IndexNowはしない。** 当時の詳細は `coordination/7h-seo-sprint-log.md` の「第9走者（第55弾）」。

1. **`/subject/` ピラー＋10本**: ピラーは「科目を絞る順番・配点・文理別21時間・1問の時間・復習3周・添削の出し方・科目をまたぐ順番」の7節。配下10本は「単元の優先順・1問あたりの時間・復習」の同じ形。11本で本文 **52,210字・FAQ 66問**。
2. **棲み分け**: 既存の科目別ガイド18本は「読み方・覚え方・つまずきの原因」担当として残し、`/subject/` は「どの順番で、1問に何分、どう直すか」に限定。既存28ページに文脈リンク（`s55:xlink`）。
3. **数値**: 共通テスト2027年度の時間・配点と2026年度平均点、自前の東大文系数学50年・200題の分野別集計、黒田塾の公開料金のみ。
4. **導線・AIO**: `/site-map/` に科目別の節、`/study-guides/` に案内、`build.py` に `SUBJECT_PATHS`（11）、`facts_qa()` **226→237問**。sitemap **440→451URL**・HTML 452ページ・feed 258件。
5. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 452ページ、`seo_aio_meo_audit` **82/82 PASS**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0。
6. **コミット**: `83e9606`。

## 第56弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第56弾-c13科目別後半10本完成-指導スタイル比較ページ-7時間seo強/plan.md`）: 7時間SEO強化マラソンの第10走者。C13科目別の後半10本（日本史・世界史・地理・政治経済・倫理・物理・化学・情報Ⅰ・小論文・面接）で `/subject/` を21ページに完成させ、スタディコーチ・塾選などの比較メディアに対抗する比較ページを1本追加。**push・IndexNowはしない。**

1. **C13 後半10本**: 各ページ「①単元の優先順②1問あたりの時間と60分の配分③復習の手順」の同じ形。10本で本文 **41,388字・FAQ 60問**（`/subject/` 全体 93,743字・FAQ 126問）。ピラーは配下20本・`hasPart` 20件に更新（本文6,391字）、`SUBJECT_PLANNED` を空にした。
2. **理科・情報Ⅰの範囲を正直に明示**: 物理・化学は「共通テスト・基礎〜標準まで。大学二次の難関レベルは範囲外」を表で示し、範囲外は参考書の選び方と計画の相談までと区切った。情報Ⅰは「学習の順番・時間配分・失点の分類まで。プログラミングの個別指導が対象かは相談時に確認」とした。
3. **比較ページ `/hikaku/coach-vs-kobetsu/`**: 本文 **4,813字・FAQ 6問**。学習コーチング型（学生コーチ中心）と塾長直接指導型を、講師の質・添削の回数・総額・自習管理・向き不向きの5軸で比較。**他社名・他社料金・他社評価は書かず**、優劣を決めない中立の構成。総額の式（月額×12＋初期費用＋オプション）と文部科学省の学習費調査を一次情報リンク付きで併記。契約前の7項目チェック付き。ピラー再生成で配下9本・`hasPart` 9件。
4. **既存との棲み分け**: 日本史は `nihonshi-nagare`、世界史は `sekaishi-yoko`、地理・政経・倫理は `kyotsu-shakai`、物理・化学は `kyotsu-rika`、情報Ⅰは `joho-1-taisaku`、小論文は `shoronbun-kakikata`・`/daigaku-juken/shouronbun/`、面接は `mensetsu-taisaku` が「読み方・書き方・範囲」を担当し、新ページは「単元の順番・1問の時間・復習」に限定。既存12ページに文脈リンク（`s56:xlink`）。
5. **導線・AIO**: `/site-map/` の科目別の節を21本に再生成、`/study-guides/` の案内に比較ページを追加、`build.py` に `SUBJECT_PATHS`（21）・`HIKAKU_PATHS`（10）、`facts_qa()` **237→247問**。sitemap **451→462URL**・HTML 463ページ・`.md` 462本・feed **269件**。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 463ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（#104・#108・#110はいずれも既存WARN）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0。
7. **申し送り**: 第57弾は志望校×科目のクロスページ、`/subject/` の増補（化学基礎・物理基礎・生物基礎、テーマ史など）、`/hikaku/` の拡充。`/subject/` は `s55_common.SUBJECT_CHILDREN` に追記して `s55_generate.py` を再実行すれば一覧・`hasPart`・サイトマップが同時に更新される。マージ後に `merge_dup_kyutei_r49.py` を1回実行。詳細は `coordination/7h-seo-sprint-log.md` の「第10走者（第56弾）」。

## 第57弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第57弾-志望校-科目クロスページ5本新設-7時間seo強化/plan.md`）: 7時間SEO強化マラソンの第11走者（仕上げ）。志望校×科目のクロスページ6本を `/school/` 配下に新設し、ハブを「志望校別の科目対策」（10本）に広げた。**push・IndexNowはしない。** 詳細は `coordination/7h-seo-sprint-log.md` の「第11走者（第57弾）」と総括。

1. **新設6本**: `/school/kyodai-eigo/`（5,946字）・`kyodai-sugaku/`（5,386字）・`kyodai-kokugo/`（5,730字）・`hitotsubashi-eigo/`（5,331字）・`hitotsubashi-sugaku/`（5,320字）・`keio-eigo/`（5,258字）。各FAQ6問・本文内リンク12本。合計 **32,971字・FAQ 36問**。ハブ再生成で7ページ合計 **38,415字**。
    - 追補で公開情報と突き合わせ、**京大国語は字数指定なし（解答欄で書く量を決める）・直近は現代文2題＋古文1題（漢文なし）**、**京大英語は120分・4大問**、**一橋数学は120分・5問で文系4学部すべて必須**に合わせて改稿した。
2. **軸足**: 「全大問の通し時間配分」「捨てる問題と取る問題の線引き」「過去問10年分の回し方」。既存の `/specialty/`（配点・方式）と `/subject/`（読み方・型）に譲り、双方向リンクで接続。
3. **重複回避**: `/school/march-eigo/`（`/specialty/march-eigo/` と衝突）・`/school/todai-eigo/`（東大英語6本と衝突）・`/school/todai-kokugo/`・`/school/waseda-eigo/` は作らず、京大3科目・一橋2科目・慶應英語を選定。
4. **数値の線引き**: 未確認の配点・合格最低点・日程・大問構成は書かず、試験時間は変数Tで扱って計算例だけを提示。固有データは黒田塾の公開料金、共通テストの公表値、大学公式の入試情報への外部リンクのみ。
5. **導線・AIO**: `/school/` ハブ（`hasPart` 10）・`/daigaku-juken/` ピラー・`/site-map/`（`s57:school-cross-site-map`）・`/specialty/` の案内・既存10ページの文脈リンク（`s57:xlink`）。`build.py` の `SCHOOL_PATHS`（11）と節名、`facts_qa()` **247→253問**。sitemap **462→468URL**・HTML 469ページ・`.md` 468本・feed **275件**。
6. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 469ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（既存WARNのみ）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0。
7. **コミット**: `fce8bef`。
8. **公開前後**: マージ → `merge_dup_kyutei_r49.py` → `s57_school_cross.py` → `s48_line_cta.py` → `build.py` → 全検査 → push後 IndexNow。カニバリ監視は `/school/kyodai-*` と `/specialty/kyodai/` ほか（総括の10項目）。

## 第58弾 記録（2026-12-01・ローカルコミット・push待機）

依頼（`handoffs/🚀-第58弾-大学別-推薦対策10大学ページ-aio強化-answer-isla/plan.md`）: 4層の堀戦略のP1-9。大学別の推薦・総合型対策10ページと `/suisen/` ハブを新設し、AIO（Answer Island・対応科目表記・AIクローラ）を点検した。**push・IndexNowはしない。**

1. **`/suisen/` ハブ＋10大学**: `waseda`（6,712字）・`keio`（6,671字）・`sophia`（6,114字）・`meiji`（6,317字）・`aoyama-gakuin`（6,303字）・`rikkyo`（6,225字）・`chuo`（6,312字）・`hosei`（5,813字）・`tokyo-rika`（6,123字）・`tsukuba`（6,003字）。ハブ5,913字。11ページ合計 **68,506字・FAQ 66問**（各6問、JSON-LDと同一配列から生成）。
2. **軸足**: 各大学「①方式名と出願時期（表）②出願から逆算したカレンダー③書類④2次選考（小論文・学科試問・口頭試問・面接）⑤併願・専願⑥黒田塾での進め方と料金⑦失敗パターン」。既存の `/specialty/suisen/`（サービス・評定と選考の両立）・`/specialty/sogogata/`（軸作り）・`/specialty/<大学>/`（配点・学部別）とは双方向リンクで分けた。
3. **数値の線引き（重要）**: 方式名・出願時期・選考要素・併願の可否は、各大学の公式入試情報ページと2027年度（令和9年度）募集要項で確認できる範囲だけ。**必要評定の具体値・合格最低点・今年度の確定出願日は要項に書かれている範囲を超えて書いていない**。各ページに大学公式ページへの外部リンク（`rel="noopener"`・2026-12-01に到達確認）と「最新の募集要項を必ずご確認ください」「合格を保証するものではありません」を明記。主な一次情報: 早稲田「地域探究・貢献入試 2027年度入学試験要項」（出願9/1〜10、1次10/9、2次10/25 12:00–14:00の120分、共通テスト300点中240点以上、専願でない・学部併願不可）・慶應「法学部FIT入試2027年度募集要項」（8/3〜9/3出願、A方式9/19・B方式9/20、各学科最大80名）・同「文学部自主応募制」（120名、10/1〜20、11/22）・上智「推薦入学試験（公募制）」（11/1〜5、11/28、12/10）・明治「文学部／理工学部 自己推薦特別入学試験要項」・中央「文学部8_1.pdf／理工3学部7_1.pdf」・法政「GIS入試ガイド2027」・東京理科「2027年度総合型選抜募集要項」・筑波「令和9年度推薦入試学生募集要項」。
4. **AIO強化**:
   - **Answer Island**: 新10ページ＋ハブの全本文H2直下に40〜60字の結論言い切り（`<p class="s58-island">`）。主要推薦ピラー `/specialty/suisen/`・`/specialty/sogogata/` にも各9か所を追加。CTA・記事一覧・FAQ見出し・まとめ見出しは「答えを書く節ではない」ため対象外として明示（`tools/s58_audit.py` が点検、FAIL 0）。
   - **AIクローラ**: `robots.txt` の GPTBot・OAI-SearchBot・ClaudeBot・PerplexityBot・Google-Extended はすべて `Allow: /` 済み（`build.py` の `AI_CRAWLERS` 由来、変更不要）。`llms.txt` に11ページを掲載し、`build.py` に `SUISEN_PATHS`（11）と llms の節「大学別の推薦・総合型（10大学）」を追加。
   - **Courseスキーマ**: 新ページは WebPage／Article／BreadcrumbList／FAQPage（ハブは＋CollectionPage・`hasPart` 10件）で、記事ページに Service／Course は付けない方針のまま。Course/Offer は主要サービス7ページに実装済み（診断#47 PASS）。
5. **対応科目表記の統一**: 地域・駅ページ56ページの「英語・数学・国語・社会・小論文が担当科目です。理科は指導対象外です。」（46ページ）と「〜社会が担当科目です。理科は指導対象外です。」（10ページ）が、`/pricing/`・`/faq/`・`facts.json` の「理科は中学受験・高校受験・共通テストのレベルまで」と矛盾していたため、**「理科は中学受験・高校受験・共通テストのレベルまでで、大学二次試験レベルは指導対象外」**に修正。生成元 `tools/generate_region_pages_r24.py` も同じ文に修正。さらに9ページ（icu・keio-keizai・miyagi・ochanomizu・saitama・tokyo-gakugei・toyama・igakubu-buntan・shizuoka）の無条件「理科は指導対象外です」を「大学二次試験レベルの理科は指導対象外です」に限定（FAQ JSON-LDも同時に更新）。**公開中の `/pricing/` の文言は正しいため変更していない。**
6. **`facts.json`**: `schoolSuisen` に sophia・meiji・aoyama・rikkyo・chuo・hosei・tokyoRika・tsukuba の8件を追加し、waseda・keio の `source` を新ページに更新、`march.calls` を正式名称に、`univPages`（11）を追加。waseda の「2028年度以降は募集停止」はスポーツ科学部の話と明示。
7. **導線**: `/site-map/`（`s58:site-map`）・`/specialty/suisen/`・`/specialty/sogogata/`（`s58:pillar-link`）・`/daigaku-juken/`（`s58:daigaku-link`）・各 `/specialty/<大学>/`（`s58:xlink`・10ページ）。
8. **検査**: `build.py --check` PASS、`seo_guard_r17` errors 0、`validate_release_r23` 480ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（#104・#108・#110はいずれも既存WARN）、`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0、`s58_audit` FAIL 0。sitemap **468→479URL**・HTML 480ページ・`.md` 479本・feed **286件**。
9. **申し送り**: ①残り大学は `/suisen/<slug>/` に同じ7節構成で追加できる（`s58_pages_a/b.py` の辞書を1件足して `tools/s58_generate.py` を再実行。`s58_common.UNIVS` に追記するとハブ・サイトマップ・llms・facts が同時に更新）。②早稲田の課題レポート5項目は要項別紙の様式に沿うが、様式の改訂があれば本文も直す。③`/specialty/korakuen/` など駅ページ10枚は生成元ツールが残っていないため、文言はHTML直接修正（再生成時は上書きに注意）。

## 第59弾 記録（2026-12-02・ローカルコミット・push待機）

依頼（`handoffs/🚀-第59弾-東大-京大-早慶-march-関関同立-塾-seo集中強化-ローカ/plan.md`）: 本人の「最低でもMARCH関連、早慶関連、東大関連、京大関連、関関同立関連で塾を検索したとき1位付近に出るように」を受け、5大学群の「〇〇 塾」受け皿を厚くした。**push・IndexNowはしない。**

1. **新設11本（56,075字・FAQ 66問・Island 66か所）**: `/specialty/kankandoritsu-juku/`（5,720字・関関同立の塾・ピラー）・`/specialty/kyodai-juku/`（5,326字）・`/school/{doshisha,ritsumeikan,kwansei-gakuin,kansai}-eigo/`（各5,113〜5,190字）・`/suisen/{doshisha,ritsumeikan,kwansei-gakuin,kansai}/`（各4,804〜5,131字）・`/suisen/kyodai/`（4,807字・京都大学の特色入試）。各6節＋H2直下40〜60字のAnswer Island＋FAQ 6問（JSON-LDと同一配列）＋LINE導線＋パンくず。
2. **看板5ページの強化（Island 49か所）**: `/todai-juku/`（7）・`/specialty/sokei-juku/`（15）・`/specialty/march-juku/`（8）・`/specialty/kyodai/`（7）・`/specialty/kankandoritsu/`（12）。各ページに「〇〇の塾は、どこで選べばよいですか？」系のFAQを1問追加。`/todai-juku/` は title「東大受験の塾」・description・H1を「塾」の検索意図に合わせ、FAQPageの順序ずれ（本文と1問目が入れ替わり）も修正。`/specialty/kankandoritsu/` は title/description に「黒田塾」「塾」を足したが「専門対策」は残し、`/specialty/kankandoritsu-juku/`（関関同立の塾）とクエリを分けた。
3. **棲み分け**: 配点・日程・出題傾向は既存の `/specialty/<大学>/` と `/specialty/kankandoritsu/`、新ページは「塾に頼む範囲・費用・併用」。`/school/*-eigo/` は時間配分・基準点・資格利用、`/suisen/*` は方式名・出願時期・選考要素・書類。
4. **数値の線引き**: 2027年度要項・入試ガイドで確認できる配点・日程・基準点・資格利用のみ（同志社の英語80点基準、立命館の320/370点、関西学院の550/600点・傾斜200〜300点、関西大学の450点2日程と2教科型の30/15点加点、京大の前期のみ・学部別配点、特色入試の3層）。合格最低点・偏差値・他塾相場・架空の実績は書かず、各ページに大学公式リンクと「合格を保証するものではありません」。
5. **導線**: `/school/`・`/suisen/`・`/specialty/`・`/daigaku-juken/`・`/university-exam/` の5ハブ＋`/specialty/kyodai/`→`/suisen/kyodai/`。孤立0。
6. **build.py**: `SCHOOL_PATHS`（11→15）・`SUISEN_PATHS`（11→16）・llms節名（10大学→15大学）・`facts.json` の `schoolSuisen` に5大学と `univPages`（16）。
7. **検査**: `build.py --check` PASS、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`seo_deep_audit_r32` 59 PASS/3 WARN/0 FAIL（#104・#108・#110は既存WARN）、`s58_audit` FAIL 0、`s59_audit` FAIL 0。sitemap **479→490URL**・HTML 491ページ・`.md` 490本・feed **297件**。`/suisen/kyodai/` の被リンクは2→3本になり診断#35のWARNも解消。
8. **申し送り**: ①公開は1回のpushにまとめる（Netlify Pro・クレジット制約は解消済みだが本人承認待ち）。マージ後は `merge_dup_kyutei_r49.py` → `s57_school_cross.py` → `s48_line_cta.py` → `build.py` → 全検査 → push後 `indexnow_submit.py`。②立命館・関西学院の推薦は方式名の粒度を要項公開範囲に合わせているため、2027年度要項の詳細が入手できれば追記。③Answer Island は第58弾と同じ `s58-island` クラスで共通CSS未定義。デザインを当てるなら非ハッシュのCSSを1本追加する。

## 日次メンテ 2026-12-03（/plan 301解除とAIO補強・ローカル待機・pushなし）

1. **判明した事故**: 本番 `https://kurodaschool.jp/plan/` が `301 → /pricing/` を返すことを実測（`curl -I` で `location: /pricing/`。`/plan` も同じ）。原因は `public/_redirects` の `/plan  /pricing/  301`。Netlify は `/plan` のルールを `/plan/` 配下にも当てるため、第54弾の学習計画7ページ（`/plan/` と子6ページ）が配下ごと転送され、検索対象にならない状態だった。`public/_redirects` は `build.py` の生成物ではなく静的ファイル（生成元ツールなし）。
2. **修正**: 当該1行を削除（`/plan` は pretty URL で `/plan/` が配信される）。打ち間違い受けの `/price → /pricing/` は残した。コメントで経緯を残した。
3. **再発防止**: `build.py --check` に `_redirects` 検査を追加。実在ページ/ディレクトリを `from` に持つルール（ワイルドカード・プレースホルダを除く）は失敗にする。旧行を戻すと `_redirects:25: /plan shadows 7 live page(s) (/plan/)` で FAIL することを確認済み。
4. **AIO補強**: 第59弾11ページのうち `facts.json` の `qa` に未収録だった7ページへ8問を追加（関関同立の塾2・京大の塾1・京大特色入試1・同志社英語1・立命館英語1・関西学院英語1・関西大学英語1）。`qa` 253→261。数値は各ページ本文（2027年度要項・入試ガイドで確認した範囲）と同一。`llms.txt`／`llms-full.txt` は第59弾11ページすべて専用節に掲載済みで欠けなし（`schoolSuisen` 5大学と `univPages` 16 も既存）。
5. **検査**: `build.py --check` PASS・`seo_guard_r17` errors 0・`validate_release_r23` 491ページ・`seo_aio_meo_audit` 82/82 PASS（WARN 0・FAIL 0）・`s58_audit`／`s59_audit` FAIL 0。sitemap 490URL・HTML 491ページ・`.md` 490本は変わらず（新規ページなし）。
6. **申し送り**: ①**未push**。公開（1回のpush）後に `/plan/` と子6ページが 200 になること、`/plan` が `/plan/` へ正常化することを実測する。②`origin/main` は behind 33 に広がっている（前回 behind 15）。merge 時に `public/_redirects` の `/plan` 行が origin 側で復活していないか確認する。

## 第61弾 2026-12-04（Google推奨SEO 5手順：制作体制の明記・非指名語の実測・主要6ページ改善・月次運用ルール）

依頼（`handoffs/🚀-google推奨seo5手順に沿ったサイト設計-実装強化/plan.md`）: Google公式準拠の5手順を、ローカル `main` で設計・実装・運用ルール化する。**push・IndexNowはしない。**

1. **手順1（制作体制の明記・全490ページ）**: 共通フッターに「制作・監修：黒田塾（塾長 黒田清友・東京大学教育学部卒）／作成方法：指導現場のつまずき＋公式要項・過去問の分析、AIは下書き補助・公開前に人間が事実確認・監修／目的：受験生と保護者が学習の順序を自分で決められるように」の3点と `/about/#editorial-policy` を1か所ずつ設置（`tools/s61_editorial.py`、`s61:edpol` マーカーで冪等）。Article 297・WebPage 479系のうち483ページの JSON-LD に `publishingPrinciples` と `reviewedBy`（`#teacher`）を追加。`/about/#editorial-policy` を「誰が・どうやって・何のために・書かないこと・更新と訂正」の5行表に拡張。CSSは `/assets/ed-pol-s61.css`。既存の執筆・監修バイラインは475ページにあり、残る15ページ（トップ・一覧・法務・フォーム等の非記事）はフッター表記で揃えた。
2. **手順2（非指名語の実測）**: Googleサジェスト（`suggestqueries.google.com`、hl=ja&gl=jp）を65シードで取得し、ブランド名を除く**527語**を収集。既存490ページとの照合は title 88／H1・H2 32／本文のみ 405／該当なし 2。11/29の台帳354語との重複は**19語だけ**で、実際の検索語形は「〜 塾なし」「〜 塾なし 割合」「〜 塾代 平均」「〜 いつから」「〜 費用 相場」が中心だった。4テーマ別の受け皿・状態・次の一手を `coordination/seo-5steps-keyword-plan.md` に、実測データを `coordination/seo-suggest-2026-12-04.json` に保存。最大の穴は大学受験の「塾なし」系（東大・京大・早慶・MARCH・関関同立・医学部・共通テスト・浪人で15語以上、受け皿は中学受験用のみ）。
3. **手順3（主要6ページ）**: GSCで表示22・クリック0・平均25位だった `/study-guides/kyotsu-english-time/` の title を「共テ英語の時間配分｜80分の使い方と時間が足りない原因」→「共通テスト英語の時間配分｜80分の目安と足りない原因」、H1を「共通テスト英語で…」、descriptionを90字に整理（実測語「共通テスト 英語 時間配分」「時間配分 目安」「時間 余る」に対応）。5大学群の看板5ページと同ガイドに一次情報ブロック「黒田塾の指導現場で、よく出るつまずき」を各3項目＋面談での扱いで追加（`tools/s61_pages.py`）。合格実績・他塾相場・数値の主張は入れていない。
4. **手順4・5（月次運用）**: `docs/seo-monthly-review-playbook.md` を新設（GSC検索語・ページの月末手順、表示≥100かつCTR中央値の半分未満／順位≤10かつCTR<3%の抽出、GA4 `line_click`・`diagnosis_complete` の記録、16か月ルール＝前年同月比→Googleトレンド→変更履歴→インデックス/301→古い情報・薄い記事のみリライト）。`docs/push-checklist.md` を新設（承認・merge・_redirects・検査・push後確認）。`coordination/gsc/` を用意。`scheduled-actions/🚀-黒田塾サイト継続改善/action.md` に月次点検の節を追加し、**pushは黒田さんの明示の承認があるときだけ**に改めた（`git pull --rebase`・`git merge` も指示まで実行しない）。
5. **検査**: `build.py --check` PASS（sitemap 490URL・HTML 491ページ・`.md` 490本・feed 297件）、`seo_guard_r17` errors 0、`validate_release_r23` 491ページ、`seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**、`s58_audit`／`s59_audit` FAIL 0、`s61_editorial --check`／`s61_pages --check` 未適用 0。
6. **申し送り**: ①**未push**（第25〜61弾がローカル待機）。②新規ページ候補の優先順は、1) `/daigaku-juken/juku-nashi/`、2) 高3の塾代、3) 中学受験を個別指導だけで進める、4) 赤本はいつから（既存H2で足りるなら新設しない）。③「本文のみ」405語をH2に引き上げる作業が、新規ページより先に効く。④順位・偏差値・他塾相場のランキングは引き続き書かない。
