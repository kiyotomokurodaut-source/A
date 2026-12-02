# 7時間SEO強化マラソン 進行ログ（2026-12-01 00:07〜07:07）

黒田さんの依頼「SEOの抜本的強化（中学受験・高校受験・大学受験・なんとなく塾に通っている、で検索されやすいキーワードの組み合わせを調べ尽くし、可能な限り全てで上位に表示されるように改造）」「7時間の間、改善し続けてください どんな検索をしても黒田塾に相談がいくようにして」に対する、
第1走者（第47弾）の記録。**本番pushは禁止（ローカル完結・コミットまで）**。

## 第1走者（第47弾）: 重複URL統合＋即ページ化後半15ページ

- 作業ディレクトリ: `repos/A`（ローカル `main`）
- 計画: `handoffs/🚀-第47弾-重複url統合と即ページ化後半15ページ制作-7時間seo強化/plan.md`
- 追加設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`（1,200字・固有データ・FAQ5問・結論ボックス・CTA3種・内部リンク8〜14本・著者ボックス＋更新日）

### 1. 本番既存3URLとの重複を一本化（最優先）

本番 `origin/main` に既にある正規URLへ、第46弾のローカル重複ページの内容を統合し、重複を削除した。

| 正規URL（残す） | 統合して削除 | 統合前→統合後（main内テキスト） |
| --- | --- | --- |
| `/specialty/sokei-juku/` | `/specialty/soukei-juku/` | 6,489字 → 8,867字・FAQ 9→15問 |
| `/specialty/kyutei-juku/` | `/specialty/kyuteidai/` | 3,378字 → 6,898字・FAQ 4→10問 |
| `/specialty/chihou-kokkouritsu-juku/` | `/specialty/chihou-kokuritsu/` | 3,699字 → 7,962字・FAQ 5→11問 |

- 統合は節単位（表・チェックリストを含む）で行い、目次・FAQ（本文とJSON-LDのFAQPageを同時に）・まとめを揃えた。更新日とdateModifiedは2026-12-01に統一。
- 重複3ディレクトリ（html・md 計6ファイル）を削除。サイト内参照は全ファイルで正規URLへ差し替え（47都道府県ページ・`/specialty/` カードとItemList・`/site-map/`・keio/waseda/march・study-guides・build.pyのfacts Q&A source・台帳md/json・生成ツール）。
- ツール: `tools/merge_dup_specialty_r47.py`（冪等・`--check` あり）、`tools/fix_r47_links.py`（本番だけにある被リンク先をローカル実在ページへ）。
- 第46弾の生成ツールは、統合済みマーカーがあるページを上書きしないようガードを追加。

### 2. 即ページ化 後半15ページ（台帳 #16〜#30）

`tools/generate_ledger_pages_r47.py`（本文 `ledger_r47_pages_a/b/c.py`、共通部品 `ledger_r47_common.py`）。

| # | 主キーワード | URL | 本文 |
| --- | --- | --- | --- |
| 16 | 塾 辞めたい 伝え方 | `/study-guides/juku-yametai-tsutaekata/` | 4,1xx字 |
| 17 | 塾 辞める タイミング | `/study-guides/juku-yameru-timing/` | 4,2xx字 |
| 18 | 塾 転塾 デメリット | `/study-guides/tenjuku-demerit/` | 4,0xx字 |
| 19 | 塾 オンライン 対面 比較 | `/study-guides/online-vs-taimen/` | 4,2xx字 |
| 20 | 塾 ついていけない | `/study-guides/juku-tsuiteikenai/` | 4,0xx字 |
| 21 | 指定校推薦 評定 足りない | `/study-guides/shiteikou-hyotei-tarinai/` | 4,2xx字 |
| 22 | 公募推薦 対策 | `/study-guides/koubo-suisen-taisaku/` | 4,0xx字 |
| 23 | 志望理由書 例文 | `/study-guides/shibou-riyusho-reibun/` | 3,9xx字 |
| 24 | 高校受験 面接 対策 | `/study-guides/koukou-mensetsu/` | 3,8xx字 |
| 25 | 大学受験 学費 | `/study-guides/gakuhi/` | 4,1xx字 |
| 26 | 旧帝大 共通テスト 足切り | `/specialty/ashikiri/` | 3,9xx字 |
| 27 | MARCH 合格最低点 | `/specialty/march-gokakusaiteiten/` | 3,7xx字 |
| 28 | 早慶 合格最低点 | `/specialty/soukei-gokakusaiteiten/` | 3,6xx字 |
| 29 | 塾 合わない サイン | `/study-guides/juku-awanai-sign/` | 3,6xx字 |
| 30 | 塾 意味ない 言われる | `/study-guides/juku-iminashi/` | 3,9xx字 |

- 設計書の最低ライン（本文1,200字以上・表やチェックリストの固有データ・FAQ5問でJSON-LDと本文一致・結論ボックス・LINE無料相談／2分のAI診断／通話なしフォームの3導線・本文の内部リンク8〜14本・著者ボックスと更新日）は `ledger_r47_common.audit()` で全15ページPASS。
- 合計: 本文 約62,000字（main内テキスト全体 72,496字）。
- 数値の線引き: 合格最低点・足切りは**具体的な点数を書かない**（公表資料での確認先と目標点への変換手順だけ）。学費は国立の標準額（入学料282,000円・授業料535,800円、4年2,425,200円）と計算シートのみ。私立の納付金・就学支援金の上限・奨学金額は額を書かず確認先へ。クーリング・オフは制度と8日以内の枠組みのみ。

### 3. 導線・AIO

- `/study-guides/` カード12枚（件数表示 121→134件）、分類は既存の選択肢（choice/support）に合わせた。
- `/specialty/` カード3枚＋ItemList **118→121**。
- `/site-map/` 19行（3 specialty＋推薦系4＋塾選び系12）。
- 既存ページからの文脈リンク18か所（塾をやめたい・成績が上がらない・塾の選び方・推薦評定平均・志望理由書・面接対策・高校受験オンライン塾・高校受験の塾費用・個別指導の費用・オンライン家庭教師の費用・MARCH/早稲田/慶應/医学部の塾/MARCH専門）。
- `build.py` の `facts_qa()` に7問追加（塾の辞め方・転塾・オンライン比較・指定校評定・学費・足切り・合格最低点）。facts **156→163問**。

### 4. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 335 URL・336ページ・MD 335本・feed 142件） |
| `seo_guard_r17` | errors 0（html 336 / sitemap 335） |
| `validate_release_r23` | 336ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0） |
| `seo_deep_audit_r32` | 61 PASS / 1 WARN / 0 FAIL（#110 `/study-guides/` の初期表示重量が境界値220KB。第46弾時点の5件超過から1件に減少） |
| `guides_itemlist_r31` | 134件で一致 |
| `related_links_r31` | 差分0（新15ページは本文内の関連リンクで充足） |

### 5. 申し送り（次の走者へ）

1. **pushは禁止のまま**。ローカル `main` は本コミットまで。Netlifyクレジットの残量を見て黒田さんが判断する。
2. `origin/main` には、今回統合した3組のほかにも重複の疑いがある（例: `/specialty/kyutei/` と `/specialty/kyutei-juku/` が同じ「旧帝大対策」）。第48弾以降で同じ手順（`merge_dup_specialty_r47.py` を雛形に）で統合する。
3. 設計書の C04「なんとなく塾に通っている」（`/nantonaku/` 14本）と C18「同名塾の判別」（`/about/naming/`）は**第48弾で着手**。第47弾では扱っていない。
4. `/specialty/` の合格最低点2ページ（MARCH・早慶）と足切りページは、公表資料の実数を入れる余地を残している。GSCで表示が出た段階で、大学公表の入試結果から数値を追記する（捏造禁止）。
5. deep #110 の残1件は `/study-guides/` のカード増による境界値。カード説明の短縮余地は残り少なく、次の改善ではCSS/JSの読み込み整理で対応する。

### 6. コミット

- `6afff2a` SEO第47弾: 本番既存3URLへの統合＋後半15ページ新設（ローカル完結・pushなし）
- 作業前のローカル `main` は `4d4719c`（第46弾）。`origin/main` へは push していない（`ahead` のまま）。
- `origin/main` とは6コミット分の分岐が残る（本番側の r48〜r57 の成果物）。push 時にマージが必要になるため、黒田さんの判断で公開する段階で `origin/main` との差分を確認する。

---

# 第2走者（第48弾）: 「なんとなく塾に通う」14本＋同名塾の判別

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第48弾-同名判別-about-naming-nantonaku-14本-プ/plan.md`
- 対象: 設計書 C04（`/nantonaku/` 14本）と C18（`/about/naming/`）、および LINE導線設計（プリフィル・プレビュー・5つの安心要素・固定バー・`/shindan/` 連携）

## 1. C04 `/nantonaku/` ピラー＋配下13本

| ページ | 主キーワード | 本文 | FAQ |
| --- | --- | --- | --- |
| `/nantonaku/` | 塾 なんとなく 通う 意味 | 5,686字 | 6 |
| `/nantonaku/seiseki/` | 塾 行ってる のに 成績 | 4,615字 | 5 |
| `/nantonaku/yameru-timing/` | 塾 辞めたい タイミング | 4,272字 | 5 |
| `/nantonaku/tsutaekata/` | 塾 辞める 伝え方 | 4,055字 | 5 |
| `/nantonaku/mottainai/` | 塾 意味ない お金 もったいない | 4,155字 | 5 |
| `/nantonaku/shu1/` | 塾 週1 意味ない | 3,929字 | 5 |
| `/nantonaku/imi/` | 塾 通わせる 意味 | 3,876字 | 5 |
| `/nantonaku/chuugakusei/` | 塾 辞める タイミング 中学生 | 3,955字 | 5 |
| `/nantonaku/kaeru/` | 塾 変える べき タイミング | 3,485字 | 5 |
| `/nantonaku/hiyoutaikouka/` | 塾 費用対効果 | 3,828字 | 5 |
| `/nantonaku/yamedoki/` | 塾 やめどき | 3,522字 | 5 |
| `/nantonaku/mokuteki/` | 塾 目的 がない | 3,471字 | 5 |
| `/nantonaku/toriaezu/` | とりあえず 塾 | 3,336字 | 5 |
| `/nantonaku/nantonaku/` | なんとなく塾に通っている | 3,358字 | 5 |
| `/about/naming/` | 黒田塾 どれ／黒田塾 水戸 違い | 4,648字 | 6 |

- **ピラーの型（設計書どおり）**: ①4類型（親が決めた／友達が行く／成績が怖い／行かないと不安）②8問チェック ③類型別の処方表 ④「辞める／続ける／変える」の**10点満点**（目的3・演習量3・答案2・生活2。7点以上続ける／4〜6点変える／0〜3点は1か月試して再採点）⑤相談CTA。
- **重複回避**: 第47弾の `/study-guides/juku-yameru-timing/`・`juku-yametai-tsutaekata/`・`juku-awanai-sign/`・`juku-iminashi/` とは、学年別の区切り（既存）に対する「目的がない状態の診断・週1・費用対効果・中学生・4類型」（新規）で軸足を分け、双方向にリンクした。`yameru-timing`＝状態判断、`yamedoki`＝季節と手続き、`kaeru`＝変える対象の分解、と3本も切り分けた。
- **固有データ**: 黒田塾の公開料金だけを使い、時間単価を計算（面談のみ12,000円、授業のみ週1 5,000円、面談＋授業 週1 約6,874円・週2 約5,714円・週3 約5,250円）、12か月総額（288,000〜1,259,880円）、週1＝月6時間（面談込み8時間）、授業90分に対する演習45分の比率。外部統計の捏造はしていない。
- ツール: `tools/s48_generate.py`（生成・導線）、`tools/s48_common.py`（組み立て・audit）、`tools/s48_nantonaku_a/b/c/d.py`、`tools/s48_naming.py`。全15ページで `audit()` PASS（本文1,200字以上・FAQ5問以上・本文内リンク8〜14本・結論ボックス・JSON-LD一致）。

## 2. C18 `/about/naming/`

- 同名の塾・法人5つ（このサイト／行政書士実務講座 kurodajuku.com／水戸の黒田学習塾・オンライン黒田塾 kuroda-juku-mito.jp・kuroda-juku.jp／福岡の株式会社総合医療コンサルタント黒田塾 kuroda.tv（代表 黒田亮太）／大阪市生野区の黒田進学ゼミ）を、分野と所在地だけ並べた。評価・優劣は書いていない。
- 判別の4項目（URL・代表名・指導形態・問い合わせ先）と、「水戸」「行政書士」「福岡」「大阪」で探している人向けの節を用意。
- **所在地は書いていない**: `/legal/` は「ご請求に応じ提供」としており、計画にあった「東京都文京区」は公開情報ではないため採用しなかった（プライバシーの線引き）。特定商取引法の事実は `/legal/` を正本としてリンク。
- 既存 `/about/#naming` は残し、節末から詳細ページへリンク。`/site-map/`・`/legal/`・`/contact/`・トップ・`/study-guides/` からも配線（被リンク3件以上を確保）。

## 3. LINEプリフィル導線（`/assets/line-cta-s48.js`・`.css`）

- **初期href＝`https://lin.ee/VKV65IQ`**。JSが動けば `https://line.me/R/oaMessage/%40670gzfpd/?` ＋ ページ別文面（「黒田塾の『◯◯』を読みました。…」＋`#seo:{cluster}`＋`#page:{slug}`）へ差し替え。JS失敗時もLINEには飛べる。
- `[data-prefill]` に「**この文面が入力済みで開きます**」のプレビューを静的HTMLでも表示（JSは同じ文面を再生成して確認）。**5つの安心要素**（通話なし／勧誘なし／24時間以内に返信／文面は入力済み／相談だけでもOK）を各ページに明記。
- **固定バー**: 既存 `.r27-sticky`（高さ56px・`env(safe-area-inset-bottom)`）をそのまま使い、閉じるボタンだけを足す。二重バーは作らない。閉じたら `sessionStorage`（`s48-line-bar-closed`）でそのセッションは再表示しない。法務・プライバシー・教材条件の3ページは r27 と同じくバーを置かない。
- **`/shindan/` 連携**: 既存の診断結果は `oaMessage` に結果文面を入れて出す実装だったので壊さず、結果が出たらその href を固定バーへ引き継ぐ処理を足した。`/shindan/` に残っていた `.ks-line-fixed` との二重バーは解消。
- **GA4**: `line_click` を送るフックを持つが、`analytics-r28.js` が同じ `line_click` を送るページでは**二重計上を避けて既存計測に任せ**、リンクに `data-cta-cluster`・`data-cta-slug` を付けるだけにした。GTM/GA4での確認は公開後に行う。
- 適用: `tools/s48_line_cta.py`（350ページ、冪等、`--check` あり）。新規ページはテンプレート経由で自動的に入る。

## 4. 導線・AIO

- `/site-map/` に「なんとなく塾に通う（塾の見直し）」節14行＋naming行。
- トップの学習ガイド導線に1本、`/study-guides/` 冒頭に案内、`/about/#naming`・`/contact/`・`/legal/` からリンク。
- 既存7ページ（juku-yameru-timing・juku-yametai-tsutaekata・juku-iminashi・juku-awanai-sign・juku-hiyo-souba・juku-yametai・`/juku/`）のFAQ直前に文脈リンク。
- `build.py` の `facts_qa()` に5問追加（**163→168問**）。sitemap **350URL**・HTML 351・`.md` **350本**・feed 157件・llms-full に14URL反映。

## 5. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 350URL・351ページ・MD 350本・feed 157件） |
| `seo_guard_r17` | errors 0（html 351 / sitemap 350） |
| `validate_release_r23` | 351ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0。途中の#70 FAIL 15件は中盤CTAの追加で、#72 WARN 15件はoaMessageテンプレの明示で解消） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 既存1件、#108 既存1件、#110 `/study-guides/` 230KB＝既存の境界値WARNが新規CSS/JSで+10KB） |
| `related_links_r31` / `guides_itemlist_r31` / `faq_schema_r28` | 差分0（ItemList 134・FAQ更新0） |

## 6. 申し送り（第49弾へ）

1. **pushは禁止のまま**。ローカル `main` は `57636fd`（第47弾 `779f857` の上）。`origin/main` との分岐は残ったままで、公開時にマージが必要。
2. **第49弾の担当（計画どおり）**: C01 中学受験ピラー `/chugaku-juken/` と主要23本（`juku-itsukara` 等の既存ページとの重複に注意。既存 `/junior-high-exam/`・`/study-guides/chugaku-*` と統合か棲み分けを先に決める）。あわせて `/specialty/kyutei/` と `/specialty/kyutei-juku/` の重複を `tools/merge_dup_specialty_r47.py` を雛形に統合。
3. LINE導線モジュールは全ページに入ったので、**新規ページはテンプレート（`study-guides/private-tutoring-fees`）から作れば自動で付く**。テンプレートを変えた場合は `s48_line_cta.py --check` を通す。
4. `#110`（`/study-guides/` 230KB）は、次の改善でCSS/JSの読み込み整理（r27/r28/s48のCSS統合、`analytics` の整理）まで踏み込む余地がある。今回は FAIL ではないため据え置き。
5. `/about/naming/` は英語表記・別名（Kuroda School 等）でも引けるよう、必要なら `alternateName` の拡充を検討。現在は Organization の `disambiguatingDescription` に同名5つを列挙済み。
6. **公開判断は黒田さん**。Netlifyクレジットの残量を見て、push するか決める。

---

# 第3走者（第49弾）: 旧帝大重複の一本化＋C01中学受験ピラーと前半12本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第49弾-旧帝大重複統合とc01中学受験ピラー-前半12本-7時間seo強化/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`
- コミット: **`50fbc6d`**（記録コミットは次段）

## 1. 旧帝大の重複URLを一本化（`/specialty/kyutei/` → `/specialty/kyutei-juku/`）

- `origin/main` には `/specialty/kyutei/`（26KB・FAQ4問）と `/specialty/kyutei-juku/` が並存。ローカル `main` は第47弾で `kyutei-juku` を正規として厚くしており（38KB・FAQ10問）、`/specialty/kyutei/` は**ローカルには存在しない**（origin 側にのみ残る）。
- `git show origin/main:public/specialty/kyutei/index.html` の見出しを正規ページと突き合わせ、**章（h2）8件すべてが正規側で受けている**ことを確認（対応表は `tools/merge_dup_kyutei_r49.py` の `TOPIC_MAP` に固定）。
  - 旧帝大の対策で、つまずきやすい点 → 同名の節（配点を感度で決める／記述が「合っているつもり」／過去問の消化、を正規側は3項目で詳述）
  - 試験と方式の確認手順・大学ごとの確認手順 → 正規「共通テストの配分と、足切りの確認」
  - オンライン専業だからできること／黒田塾の旧帝大対策／料金について／確認しておきたいこと／FAQ → すべて正規側にあり（FAQは4問→10問）
  - 固有の情報はなく、重複側を残す理由がないため削除方向で統合。
- ツール `tools/merge_dup_kyutei_r49.py`（冪等・`--check` あり）: 対応表の検査 → 作業ツリーの重複ディレクトリ削除 → `public/` の内部参照 `/specialty/kyutei/` を正規URLへ差し替え（更新日を 2026-12-01 にそろえる）→ 台帳のURL修正 → `_redirects` に301を2行（末尾スラッシュあり・なし）。
  - **origin をマージした後に実行すると、そのとき入ってくる重複ディレクトリを削除し、origin 側だけが持つ11ファイルの参照（`specialty/index`・`study-guides/kyodai-tokushoku`・`kyutei-ashikiri`・`todai-ashikiri`・`chihou-kokkouritsu-juku` 等）も正規URLへ直す。**
  - 現在のローカルでは重複ディレクトリ0・参照0件・301あり（check済み）。

## 2. C01 中学受験ピラー＋前半12本（13本）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/chugaku-juken/` | 中学受験 オンライン個別指導 | 6,840字 | 7 | 14 |
| 2 | `/chugaku-juken/juku-nashi/` | 中学受験 塾なし | 5,461字 | 6 | 10 |
| 3 | `/chugaku-juken/tekisei-kensa/` | 公立中高一貫 適性検査 対策 | 4,974字 | 6 | 12 |
| 4 | `/chugaku-juken/mensetsu/` | 中学受験 面接 対策 | 5,144字 | 6 | 12 |
| 5 | `/chugaku-juken/kobetsu/` | 中学受験 塾 個別指導 | 5,137字 | 6 | 12 |
| 6 | `/chugaku-juken/online/` | 中学受験 オンライン塾 | 4,861字 | 6 | 12 |
| 7 | `/chugaku-juken/sho4/` | 中学受験 塾 小4 | 4,697字 | 6 | 12 |
| 8 | `/chugaku-juken/sho5/` | 中学受験 小5 から 塾 | 4,525字 | 6 | 12 |
| 9 | `/chugaku-juken/sho6-maniau/` | 中学受験 小6 塾 間に合う | 4,846字 | 6 | 12 |
| 10 | `/chugaku-juken/sansu-nigate/` | 中学受験 算数 苦手 | 4,762字 | 6 | 12 |
| 11 | `/chugaku-juken/shukudai/` | 中学受験 宿題 終わらない | 4,673字 | 6 | 12 |
| 12 | `/chugaku-juken/kakomon/` | 中学受験 過去問 いつから | 4,537字 | 6 | 12 |
| 13 | `/chugaku-juken/iminasi/` | 中学受験 塾 意味ない | 4,678字 | 6 | 12 |

- 合計 **65,135字・FAQ 79問**。設計書の基準（本文1,200字以上・固有データ・FAQ5問以上＋JSON-LD一致・結論ボックス・内部リンク8〜14本・`line-cta-s48`・著者ボックス＋更新日2026-12-01）は `s49_common.audit()` で全13ページPASS。
- **ピラーの型**: ①塾の3層（授業・宿題・直し）②学年別の目的と週の時間（小4 6〜8h／小5 10〜12h／小6 15〜20h、塾の授業込み）③塾4形態（集団・個別・オンライン・家庭教師）の向き不向き④1週間の型と直しノート3列⑤受験方式（私立4科・公立中高一貫・面接作文）⑥公開料金表⑦失敗3型。**配下12本へのハブ一覧はFAQの後・まとめの前に置き**、本文の内部リンクは8〜14本に保った（本文中に13本並べると本数超過になるため）。一覧には既存7ページも並べ、`CollectionPage` の `hasPart` は配下12本。
- **既存ページとの棲み分け**（残したうえで相互リンク）:
  - `/study-guides/chugaku-juku-itsukara/`（開始時期）↔ 新 sho4/sho5/sho6（**その学年の1年の組み立て**。sho4の冒頭で「このページは小4の1年をどう使うかに絞る」と明記）
  - `/study-guides/chugaku-juku-hiyo/`（費用）↔ `iminasi`（**直せた問題数での費用対効果**）
  - `/study-guides/chugaku-shou6-aki-nobinai/`（小6秋の原因）↔ `sho6-maniau`（**小6から始める場合の月別分岐と捨てる判断**）↔ `kakomon`（**過去問の運用**）
  - `/study-guides/chugaku-juku-follow/`（集団塾の週1〜2回フォロー）↔ `shukudai`（**宿題が終わらない原因と順番**）
  - `/study-guides/kakomon-start-timing/`（中学・大学をまたぐ「いつから」の判断）↔ `kakomon`（**中学受験専用の9月開始・3年分2周・失点4分類**。新ページ冒頭で既存ページを明示）
  - `/study-guides/juku-iminashi/`・`/nantonaku/`（全学年）↔ `iminasi`（**中学受験に絞った5点検点**）
  - `/junior-high-exam/`・`/junior-homework-support/`（サービスページ）↔ ピラー・`shukudai`
- **固有データ**: 黒田塾の公開料金のみ（面談のみ24,000円・授業のみ30,000円・週1 54,990円・週2 79,990円・週3 104,990円、単発添削1答案3,000円、スポット相談60分12,000円、年間一括は2か月分無料、入塾金なし）。1時間あたり換算（12,000／5,000／6,874／5,714／5,250円）、1週間の時間割、移動時間の計算（週2回・往復60分＝月480分）、宿題の時間配分（解く40%・直す40%・読む20%）、1問の制限時間、失点の4分類など、一次情報と論理で作ったデータのみ。**中学受験の費用相場・偏差値・合格実績・合格最低点・入試日程の個別校の日付は書いていない**（1月の埼玉・千葉→2月1日に東京・神奈川が集中、という一般論の範囲に留めた）。
- ツール: `tools/s49_generate.py`（生成・導線）、`tools/s49_common.py`（ハブ一覧・組み立て・監査）、`tools/s49_chugaku_a/b/c/d.py`。

## 3. 導線・AIO

- `/site-map/` に「中学受験（塾・受験の進め方）」節（ピラー＋12本＋既存7本＝20行）。
- トップの学習ガイド導線に1本、`/study-guides/` 冒頭に案内。
- 既存7ページのFAQ直前に文脈リンク（`junior-high-exam` は `section-5` の前）。
- `build.py` の `facts_qa()` に7問追加（**168→175問**）、`llms.txt` にグループ、`llms-full.txt` に「中学受験（塾・受験の進め方）」節（13本の要約＋見出し）。
- 台帳: sitemap **350→363URL**・HTML **351→364ページ**・`.md` **350→363本**・feed **157→170件**。

## 4. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 363URL・364ページ・MD 363本・feed 170件・facts 175問） |
| `seo_guard_r17` | errors 0（html 364 / sitemap 363） |
| `validate_release_r23` | 364ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 /contact/ 69KB・#108 immutable・#110 /study-guides/ 231KB。いずれも第48弾からの既存WARNで、新規ページは該当なし） |
| `related_links_r31` | 差分0（fewer than 3 links: 0） |
| `faq_schema_r28` | JSON-LD更新0（本文と一致） |
| `guides_itemlist_r31` | 134件で一致 |
| `s48_line_cta --check` | 更新0・固定バー360ページ（法務3ページは対象外） |
| `merge_dup_kyutei_r49 --check` | 対応表8件OK・重複ディレクトリ0・参照0件・301あり |

## 5. 申し送り（第50弾へ）

1. **pushは禁止のまま。** ローカル `main` は `50fbc6d`（第48弾 `0344aa8` の上）。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**すると、origin 側の `/specialty/kyutei/` と、そこへ張られた11ファイルの参照が消える（実行し忘れると重複が復活する）。
2. **第50弾の担当**: C01後半9本（`juku-yasui`・`ganzho`（願書）・`kokugo-kijutsu`・`tsuiteikenai`・`yametai`・`oya-support`・`stress`・`tenshuku`・`hensachi`）＋C02 高校受験ピラー `/koko-juken/` 前半。C01後半は `s49_common.CHILDREN` に追記し、ピラーの一覧と `build.py` の `CHUGAKU_PATHS` に足す（`PLANNED` に名前だけ置いてある）。
3. **カニバリ監視**: `kakomon`（新）と `/study-guides/kakomon-start-timing/` は「中学受験 過去問 いつから」で接点がある。GSCで両方の表示が出た段階で、既存側を「大学受験の過去問」に寄せる改題を検討する（今は新ページを運用・記録の側に寄せ、冒頭で相互リンク）。同様に `sho4/sho5/sho6` と `chugaku-juku-itsukara` は、開始時期（既存）と学年の設計（新規）で分けている。
4. `#110`（`/study-guides/` 231KB）は第48弾から+1KB。新規13ページはいずれも中央値122KBの範囲内で、追加のWARNは出ていない。次の改善はCSS/JSの読み込み整理。
5. `/chugaku-juken/` のOG画像は `/og/study-guides.png` を共用している。ピラーだけ専用カードを作る場合は `tools/make_og_card.py` を使う（今回は作っていない）。
6. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

---

# 第4走者（第50弾）: C01中学受験の後半9本＋C02高校受験ピラーと前半8本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第50弾-c01中学受験後半9本-c02高校受験ピラー-前半8本-7時間se/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`

## 1. C01 中学受験の後半9本（ピラー `/chugaku-juken/` の完成）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/chugaku-juken/juku-yasui/` | 中学受験 塾 安い | 4,862字 | 6 | 10 |
| 2 | `/chugaku-juken/ganzho/` | 中学受験 願書 書き方 | 4,487字 | 6 | 12 |
| 3 | `/chugaku-juken/kokugo-kijutsu/` | 中学受験 国語 記述 | 4,357字 | 6 | 12 |
| 4 | `/chugaku-juken/tsuiteikenai/` | 中学受験 塾 ついていけない | 4,401字 | 6 | 12 |
| 5 | `/chugaku-juken/yametai/` | 中学受験 塾 辞めたい | 4,365字 | 6 | 12 |
| 6 | `/chugaku-juken/oya-support/` | 中学受験 親 サポート | 4,103字 | 6 | 12 |
| 7 | `/chugaku-juken/stress/` | 中学受験 ストレス | 4,098字 | 6 | 12 |
| 8 | `/chugaku-juken/tenshuku/` | 中学受験 転塾 | 3,964字 | 6 | 12 |
| 9 | `/chugaku-juken/hensachi/` | 中学受験 偏差値 上がらない | 4,102字 | 6 | 10 |

- 合計 **38,738字・FAQ 54問**。`s49_common.audit()` で全9ページPASS。
- ピラーは `s49_common.CHILDREN` に9本を追記して作り直し、配下一覧 **21本**・`CollectionPage.hasPart` 21件・本文リンク14本（上限内）。
- **固有データ**: 黒田塾の公開料金（5プラン・単発添削3,000円・スポット12,000円・年間一括2か月分無料・入塾金なし）と、そこから作った時間単価・年間総額（例：週1 659,880円／年間一括549,900円）、夏の40日×6時間＝240時間、往復2時間×年間200日＝約1,100時間、睡眠9時間前後、願書の12項目チェック、失点の4分類、字数別の記述の型など、一次情報と論理で作った数だけ。**他塾の月謝相場・偏差値・合格実績・合格最低点・学校別入試日は書いていない**（入試日程は「都道府県で違う／教育委員会の発表で確認」に統一）。

## 2. C02 高校受験ピラー `/koko-juken/` と前半8本（9本）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/koko-juken/` | 高校受験 オンライン学習管理 | 5,194字 | 6 | 11 |
| 2 | `/koko-juken/juku-itsukara/` | 高校受験 塾 いつから | 4,236字 | 6 | 11 |
| 3 | `/koko-juken/chu3-natsu/` | 高校受験 中3 夏から 間に合う | 3,971字 | 6 | 12 |
| 4 | `/koko-juken/kobetsu/` | 高校受験 個別指導 | 3,934字 | 6 | 12 |
| 5 | `/koko-juken/shibouko/` | 高校受験 志望校 決め方 | 3,885字 | 6 | 12 |
| 6 | `/koko-juken/iminasi/` | 高校受験 塾 意味ない | 4,150字 | 6 | 12 |
| 7 | `/koko-juken/heigan/` | 高校受験 併願 パターン | 3,871字 | 6 | 12 |
| 8 | `/koko-juken/online/` | 高校受験 オンライン塾 | 3,809字 | 6 | 12 |
| 9 | `/koko-juken/suisen/` | 高校受験 推薦 対策 | 3,724字 | 6 | 12 |

- 合計 **36,774字・FAQ 54問**（18ページ合計 75,512字）。ピラーの型は①内申・当日点・制度の3層 ②学年別カレンダー ③塾4形態 ④1週間の型と定期テスト前2週間 ⑤内申の3作業 ⑥黒田塾の受け方と料金 ⑦失敗3型。`CollectionPage.hasPart` 8件。
- **棲み分け（既存は残して双方向リンク）**: `koukou-naishin`（内申の計算・上げ方）↔ `shibouko`・`suisen`／`koukou-chu3-aki`（9〜12月の原因）↔ `chu3-natsu`（夏からの設計）・`heigan`／`koukou-juken-online-juku`（選び方・苦手科目だけ頼む）↔ `online`（自宅で完結させる週の設計と家庭に残る3つ）／`koukou-mensetsu`（質問例・作文の型）↔ `suisen`（校内選考・出願・一般への切り替え）／`heiganko-kimekata`（大学の併願校）↔ `heigan`（高校入試の日程から組む5型）。既存5ページのFAQ直前に `s50:xlink` で文脈リンクを追加。
- 「黒田塾は中学生を学習管理・オンライン指導・作文面接・内申の相談として受ける（集団塾をやめさせる前提はない）」形で統一。

## 3. 導線・AIO

- `/site-map/` の中学受験の節を21本に更新し、「高校受験（塾・受験の進め方）」節（ピラー＋8本＋既存6本＝15行）を追加。
- トップの学習ガイド導線に1本（中学受験の隣）、`/study-guides/` 冒頭に案内。
- 被リンク3本未満のWARNを消すため、`sansu-nigate`・`kakomon`→`hensachi`、`juku-itsukara`→`iminasi` に文脈リンク。
- `build.py` に `KOKO_PATHS` と `CLUSTER_SECTIONS` を追加し、`llms.txt` のグループと `llms-full.txt` の「高校受験（塾・受験の進め方）」節を出す。
- `facts_qa()` **175→182問**。台帳: sitemap **363→381URL**・HTML **364→382ページ**・`.md` **363→381本**・feed **170→188件**。

## 4. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 381URL・382ページ・MD 381本・feed 188件・facts 182問） |
| `seo_guard_r17` | errors 0（html 382 / sitemap 381） |
| `validate_release_r23` | 382ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0。#35 被リンク3本未満2件は文脈リンク追加で解消） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable 1件・#110 `/study-guides/` 232KB＝いずれも既存WARN） |
| `related_links_r31` / `guides_itemlist_r31` / `faq_schema_r28` | 差分0（134ガイド・ItemList 134・FAQ更新0） |
| `s48_line_cta --check` | 更新0・固定バー378ページ（法務3ページと404は対象外） |
| `s50_generate.py` | 19ページ生成・問題0件 |

- 途中で気づいた点: `s48_common.tbl()` が素の文字列セルを `<td>` で包んでいなかったため、折り返し行で `</td>1周を終える` のようにタグが欠ける表が出た。`tbl()` で文字列を自動的に `<td>` に包むよう直し（`td()` 済みのセルはそのまま）、全29の中学・高校受験ページで行のセル数と見出し数を突き合わせて不一致0を確認した。

## 5. 申し送り（第51弾へ）

1. **pushは禁止のまま。** ローカル `main` は第50弾のコミットの上。`origin/main` との分岐（ahead 50超・behind 6）は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**（実行し忘れると `/specialty/kyutei/` の重複が復活する）。
2. **第51弾の担当**: C02後半6本（`shouronbun`・`futoko`・`chu2`・`chu1`・`suberidome`・`yametai`）＋C03大学受験ピラー `/daigaku-juken/` の展開。C02後半は `s50_common.KOKO_CHILDREN` に追記し、`build.py` の `KOKO_PATHS`・`/site-map/` の `s50:koko-site-map` ブロック（`s50_generate.s50_section()` で再生成）に足す。
3. **カニバリ監視**: `online`（新）と `koukou-juken-online-juku`（既存）は「オンライン塾」で接点。GSCで両方の表示が出たら、既存側を「塾の選び方・体験で聞くこと」に寄せる改題を検討。`heigan`（新）と `heiganko-kimekata`（既存・大学）は入試種別で分けている。`iminasi`（新・高校）と `juku-iminashi`（既存・全学年）も同じ扱い。
4. `#110`（`/study-guides/` 232KB）は第49弾から+1KB。新規18ページはいずれも中央値122KBの範囲内で、追加のWARNは出ていない。次の改善はCSS/JSの読み込み整理。
5. ピラーのOG画像は `/og/study-guides.png` を共用。専用カードを作る場合は `tools/make_og_card.py`。
6. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

---

# 第5走者（第51弾）: C02高校受験の後半6本（ピラー完成）＋C03大学受験ピラーと前半10本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第51弾-c02高校受験後半6本-c03大学受験ピラー-前半10本-7時間s/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`

## 1. C02 高校受験の後半6本（`/koko-juken/` ピラー完成）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/koko-juken/shouronbun/` | 高校受験 小論文 | 4,554字 | 6 | 10 |
| 2 | `/koko-juken/futoko/` | 高校受験 不登校 | 4,535字 | 6 | 11 |
| 3 | `/koko-juken/chu2/` | 高校受験 中2 塾 | 4,290字 | 6 | 13 |
| 4 | `/koko-juken/chu1/` | 高校受験 中1 塾 | 4,401字 | 6 | 12 |
| 5 | `/koko-juken/suberidome/` | 高校受験 滑り止め | 4,273字 | 6 | 12 |
| 6 | `/koko-juken/yametai/` | 高校受験 塾 辞めたい | 4,298字 | 6 | 11 |

- 合計 **26,351字・FAQ 36問**。ピラーは `s50_common.KOKO_CHILDREN` を14本に拡張した一覧で作り直し（配下一覧14本＋既存6本・`CollectionPage.hasPart` 14件・本文 5,276字）。
- **固有データ**: 黒田塾の公開料金（5プラン・単発添削3,000円・年間一括2か月分無料・入塾金なし）と、そこから計算した総額（中1の4月から中3の2月まで35か月＝840,000〜2,799,650円、中2の4月から23か月＝552,000〜1,839,770円、中3の9月から6か月＝144,000〜479,940円）、週2→週1で月25,000円減（年約30万円）、1日4時間の型、字数別の要素数など、一次情報と論理で作った数のみ。
- **書いていないこと**: 都道府県別の入試日程・配点、内申の計算式の地域差、不登校の出席扱いの条件、他塾の相場。いずれも「教育委員会・募集要項・学校で確認」に統一。不登校ページは医師・スクールカウンセラー等の相談先と並行する形にし、勉強計画を体調管理の代わりにしない旨を明記。
- 既存との棲み分け（残して双方向リンク）: `chugaku-juken/yametai`（小学生）↔ `koko-juken/yametai`（中学生・高校受験期）／`study-guides/juku-yametai`・`nantonaku/yameru-timing`（全学年の判断）／`koko-juken/heigan`（併願パターン）↔ `suberidome`（合格しても通う学校か・入学金の期限）／`koko-juken/juku-itsukara`（開始時期）↔ `chu1`・`chu2`（学年の1年の設計）／`study-guides/koukou-mensetsu`（面接）↔ `shouronbun`（小論文の型）。

## 2. C03 大学受験ピラー `/daigaku-juken/` と前半10本（11本）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/daigaku-juken/`（ピラー） | 大学受験 塾 | 4,989字 | 6 | 13 |
| 2 | `/daigaku-juken/sankosho-route/` | 大学受験 参考書 ルート | 4,250字 | 6 | 12 |
| 3 | `/daigaku-juken/ronin/` | 浪人 予備校 | 4,245字 | 6 | 11 |
| 4 | `/daigaku-juken/dokugaku/` | 大学受験 独学 | 4,273字 | 6 | 10 |
| 5 | `/daigaku-juken/ko3-natsu/` | 高3 夏から 間に合う | 4,094字 | 6 | 12 |
| 6 | `/daigaku-juken/seiseki-agaranai/` | 塾 成績 上がらない 高校生 | 4,052字 | 6 | 12 |
| 7 | `/daigaku-juken/online/` | 大学受験 オンライン塾 | 4,043字 | 6 | 11 |
| 8 | `/daigaku-juken/kobetsu/` | 大学受験 個別指導 | 3,808字 | 6 | 10 |
| 9 | `/daigaku-juken/keikaku/` | 学習計画 立て方 受験 | 3,859字 | 6 | 12 |
| 10 | `/daigaku-juken/tensaku/` | 答案 添削 大学受験 | 3,761字 | 6 | 10 |
| 11 | `/daigaku-juken/iminasi/` | 大学受験 塾 意味ない | 3,982字 | 6 | 13 |

- 合計 **40,367字・FAQ 66問**（新規17本の合計 **66,718字・FAQ 102問**、ピラー2本を含む18ページで **76,939字**）。
- **ピラーの型**: ①入試方式と配点・科目・時間の3層 ②志望校から逆算する4ステップ ③学年別カレンダー（高1〜浪人）④塾4形態 ⑤週の型と1日の自習 ⑥料金 ⑦失敗3型。配下10本の一覧はFAQの後・まとめの前に置き、`CollectionPage.hasPart` 10件。第52弾で足す5本（共通テスト・小論文・総合型・塾の費用・予備校はいつから）は一覧の末尾で予告のみ（リンクは張らない）。
- **固有データ**: 黒田塾の公開料金（月24,000〜104,990円）と、そこから計算した時間単価（12,000／5,000／6,874／5,714／5,250円）、12か月（288,000〜1,259,880円）・年間一括（240,000〜1,049,900円）・7か月（168,000〜559,930円）、300ページ3周＝48日（1日10→20ページ→印3日）、1冊1.5か月で年8冊、夏40日×10時間＝400時間の内訳、90分授業の配分（10/20/45/15分）など。**他塾の相場・偏差値・合格実績・合格最低点・入試日程は書かない**（日程は「募集要項・大学の公表資料で確認」）。
- **カニバリ対策（既存は残す）**: `/university-exam/`（サービス）↔ ピラー（情報のハブ）／`study-guides/dokugaku-susumekata`（進め方と限界）↔ `dokugaku`（1年の自習管理と添削の外注）／`kou3-aki-maniau`（9〜11月の判断）↔ `ko3-natsu`（7〜8月の設計）↔ `12gatsu-kara`（12月から）／`juku-iminashi`・`nantonaku`（全学年）↔ `iminasi`（大学受験の4つの数字）／`university-study-plan`（週間例）↔ `keikaku`（4階層と崩れたときの直し）／`yobiko-vs-kojinjuku`・`parents-ronin-handan`（比較・判断）↔ `ronin`（1年の組み立てと自宅浪人の条件）／`kobetsu-vs-shudan`（形態比較）↔ `kobetsu`（5つの基準と90分の使い方）／`online-vs-taimen`・`eizo-jugyo-tsukiaikata` ↔ `online`（週の型と検知）／`kokugo/eigo/math-kijutsu-tensaku`（科目別）↔ `tensaku`（出し方と書き直し）／`seiseki-agaranai`（原因の切り分け）↔ `daigaku-juken/seiseki-agaranai`（塾の3機能と4つの数字）。
- **ツール**: `tools/s51_common.py`（配下一覧・ハブ）、`s51_koko_d/e.py`、`s51_daigaku_a/b/c/d.py`、`s51_generate.py`（生成・導線・冪等）。**注意**: ピラーの記事一覧は `s49_common.render()` が差し込むため、生成時に `s48_common.render()` を使うと一覧が落ちる（今回これで一度作り直した）。

## 3. 導線・AIO

- `/site-map/` の高校受験の節を14本＋既存6本に作り直し、「大学受験（塾・受験の進め方）」節（ピラー＋10本＋既存13本＝24行）を追加。
- トップの学習ガイド導線に大学受験を1本（高校受験の隣）、`/study-guides/` 冒頭に大学受験の案内。
- 既存14ページのFAQ直前に文脈リンク（大学受験9・高校受験5）。被リンク3本未満の解消のため、`koko-juken/heigan`・`shibouko`・`iminasi`・`chu2`・`online`・`juku-itsukara` に1本ずつ追加（`s51:inbound`）。
- `build.py` に `DAIGAKU_PATHS`（11）と `CLUSTER_SECTIONS` の大学受験節を追加、`KOKO_PATHS` を14本に更新。`llms.txt`・`llms-full.txt` に大学受験の節（18箇所）。`facts_qa()` **182→191問**。
- 台帳: sitemap **381→398URL**・HTML **382→399ページ**・`.md` **381→398本**・feed **188→205件**。

## 4. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 398URL・399ページ・MD 398本・feed 205件・facts 191問） |
| `seo_guard_r17` | errors 0（html 399 / sitemap 398） |
| `validate_release_r23` | 399ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0。途中 #35 被リンク3本未満3件は文脈リンクで解消） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 232KB。いずれも既存WARN） |
| `related_links_r31` / `faq_schema_r28` / `guides_itemlist_r31` | 差分0（fewer than 3 links 0・FAQ更新0・ItemList 134） |
| `s48_line_cta --check` | 更新0・固定バー395ページ（法務3ページと404は対象外） |
| `s51_generate.py` | 18ページ生成・問題0件（本文 76,939字） |

- 途中で直した点: `tbl()` のセルを `td("x", "y")` と書いて2列目に文字が入る誤りが3表（オンライン5・計画6・添削1）にあったため、3列に修正。`/daigaku-juken/ronin/` のH1がtitleの主題語を含まず deep #123 のWARNが出たため、H1を「浪人と予備校の選び方は…」に修正。`/koko-juken/futoko/` から存在しない `/study-guides/ganzho/` へリンクしていたため、`/study-guides/shutsugan-tetsuzuki/` に差し替え。

## 5. 申し送り（第52弾へ）

1. **pushは禁止のまま。** ローカル `main` は本コミットまで。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**（実行し忘れると `/specialty/kyutei/` の重複が復活する）。
2. **第52弾の担当**: C03の残り5本（`/daigaku-juken/kyotsu-test/`・`shouronbun`・`sogogata`・`juku-hiyou`・`itsukara`）＋`/school/` 4本（東大文系数学・早稲田文系数学・MARCH文系数学・医学部数学）＋ C05「成績が上がらない」/C06「辞める・転塾」の強化。C03の一覧は `s51_common.DAIGAKU_CHILDREN` に追記し、`build.py` の `DAIGAKU_PATHS` と `/site-map/` の `s51:daigaku-site-map`（`s51_generate.s51_section()` で再生成）に足す。ピラーの一覧末尾の「次の更新で追加します」も、追記後に更新する。
3. **カニバリ監視（GSCで表示が出たら改題を検討）**: `/daigaku-juken/` と `/university-exam/`（「大学受験 塾」）／`ko3-natsu` と `kou3-aki-maniau`（「高3 間に合う」）／`dokugaku` と `dokugaku-susumekata`／`keikaku` と `university-study-plan`・`weekly-study-plan`／`iminasi` と `juku-iminashi`／`kobetsu` と `kobetsu-vs-shudan`／`online` と `online-vs-taimen`／`tensaku` と科目別添削3本／`suberidome` と `heigan`・`heiganko-kimekata`／`futoko` と `/specialty/futoukou-hokenshitsu/`・`/specialty/futoukou-tsushin/`／`shouronbun`（高校）と `shoronbun-kakikata`（大学）。
4. **第52弾で足すと効く導線**: ピラーから `/school/` 4本と `/specialty/` への横断リンクは、志望校別ページの増加に合わせてピラー末尾に「志望校別」の小見出しを1つ足す形がよい（本文リンク8〜14本の制約があるため、記事一覧ブロックの中に置く）。
5. `#110`（`/study-guides/` 232KB）は第50弾から横ばい。新規17ページはいずれも中央値122KBの範囲内で、追加WARNはない。次の改善はCSS/JSの読み込み整理。
6. ピラーのOG画像は `/og/study-guides.png` を共用。`/daigaku-juken/` 専用カードを作る場合は `tools/make_og_card.py`。
7. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

## 6. コミット

- `4d18041` SEO第51弾: C02高校受験の後半6本でピラーを完成し、C03大学受験ピラー /daigaku-juken/ と前半10本を新設（ローカル完結・pushなし）
- `4bd2029` 第51弾 追補: `/university-exam/` の文脈リンクを正しい位置（r31ハブ直前）に置き、生成側のアンカーを安全なものに修正（`id="hub-guides"` はタグ内の属性で、そのまま差し込むとタグが壊れるため）

---

# 第6走者（第52弾）: C03大学受験の残り5本＋志望校別の数学 `/school/` 5本＋C05/C06の5本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第52弾-c03大学受験残り5本-school-数学4本-c05-c06成績/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`

## 1. C03 大学受験の残り5本（ピラー配下15本に）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/daigaku-juken/kyotsu-test/` | 共通テスト 対策 | 4,731字 | 6 | 10 |
| 2 | `/daigaku-juken/shouronbun/` | 小論文 対策 | 4,508字 | 6 | 12 |
| 3 | `/daigaku-juken/sogogata/` | 総合型選抜 対策 | 4,455字 | 6 | 12 |
| 4 | `/daigaku-juken/juku-hiyou/` | 大学受験 塾 費用 | 4,774字 | 6 | 12 |
| 5 | `/daigaku-juken/itsukara/` | 大学受験 予備校 いつから | 4,544字 | 6 | 11 |

- ピラー `/daigaku-juken/` は配下15本＋志望校別4本の一覧で作り直し（`hasPart` 15・本文5,189字）。一覧末尾の「次の更新で追加します」は削除し、「志望校別の数学」の小見出しを追加。
- 軸足の切り分け（既存は残して双方向リンク）: `specialty/kyotsu-test`（科目別の時間配分と2027年度予想）↔ `kyotsu-test`（配点と現在地からの年間設計・形式に慣れる期間）／`study-guides/shoronbun-kakikata`（テーマ→構成→根拠→推敲の型）↔ `daigaku-juken/shouronbun`（評価4観点・時間配分・12本の練習量・添削の回し方）／`study-guides/koubo-suisen-taisaku`・`suisen-itsukara`・`sogogata-ippan-ryoritsu`（公募推薦・開始時期・両立）↔ `sogogata`（書類3種類・面接・小論文・一般との時間配分）／`study-guides/juku-hiyo-souba`・`gakuhi`（相場の読み方・学費全体）↔ `juku-hiyou`（12・24・36か月の総額、5項目の年間総額、抑える順番）／`study-guides/juku-itsukara`（塾はいつから・失点の種類で決める）↔ `itsukara`（予備校の進度・季節講習・入塾前の4点）。
- 固有データは黒田塾の公開料金、そこから計算した総額（12か月288,000〜1,259,880円／年間一括240,000〜1,049,900円／24か月1,319,760円・1,919,760円／36か月1,979,640円）、単発添削の本数別金額（4本12,000円・6本18,000円・24本72,000円）、文部科学省「令和5年度子供の学習費調査」の学習塾費（公立高全日制147,140円・支出した家庭約381,000円）、時間配分の計算例のみ。**他塾の月謝・偏差値・合格最低点・合格実績・入試日程・配点は書かない**（各大学の募集要項で確認に統一）。

## 2. 志望校別の数学 `/school/`（ハブ＋4本）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/school/`（ハブ） | 志望校別 数学 対策 | 4,665字 | 6 | 12 |
| 2 | `/school/todai-bunkei-sugaku/` | 東大 文系 数学 対策 | 5,414字 | 6 | 10 |
| 3 | `/school/waseda-bunkei-sugaku/` | 早稲田 文系数学 | 4,455字 | 6 | 12 |
| 4 | `/school/march-bunkei-sugaku/` | MARCH 文系数学 | 4,461字 | 6 | 12 |
| 5 | `/school/igakubu-sugaku/` | 医学部 数学 対策 | 4,734字 | 6 | 11 |

- `/school/` は設計書の「志望校別」セクションのハブとして新設（`CollectionPage.hasPart` 4）。`/daigaku-juken/` の記事一覧・`/specialty/`・`/site-map/`・パンくずから導線を確保し、孤立ページなし。
- **東大文系数学は自前データを本文に使った**（`tools/todai_bunkei_math_data.py` の1977〜2026年・200問。毎年4問、主分野は図形と方程式49・微積分42・確率と場合の数31＝61%、直近10年40問では微積分10・確率9・図形と方程式7＝65%、難易度の目安は標準124・やや難68・難8、文理共通39問、複数分野タグ175問）。`/data/todai-bunkei-math-50years/` と双方向リンク。
- 棲み分け: `specialty/todai-bunkei`（国語・数学・英語・社会の総合）↔ `todai-bunkei-sugaku`（数学1科目・50年データ）／`study-guides/todai-bunkei-math-strategy`（方針と場合分けの自作例題）↔ 同（出題分野と時間配分の設計）／`specialty/waseda`・`waseda-*`（学部別の傾向）↔ `waseda-bunkei-sugaku`（学部ごとの方式を1枚の表にする・併願6:3:1）／`specialty/march`・`march-juku` ↔ `march-bunkei-sugaku`（5大学を絞る・過去問9〜15回）／`specialty/igakubu-juku`・`igakubu-buntan` ↔ `igakubu-sugaku`（完答を狙わない目標点と順番）。
- **書いていないこと**: 早稲田・MARCH・医学部の配点・出題数・試験時間・偏差値・合格最低点。すべて「募集要項・過去問の表紙で確認」に統一し、時間配分は「例」と明記して計算方法だけを示した。

## 3. C05「成績が上がらない」・C06「辞める・転塾」の5本

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/study-guides/shogakusei-juku-seiseki/` | 塾 成績 上がらない 小学生 | 4,513字 | 6 | 12 |
| 2 | `/study-guides/chuugakusei-yaruki/` | 勉強 やる気 出ない 中学生 | 4,275字 | 6 | 10 |
| 3 | `/study-guides/benkyou-shuukan/` | 勉強 習慣 つかない | 3,951字 | 6 | 10 |
| 4 | `/study-guides/fukushuu-dekinai/` | 復習 できない 子 | 3,957字 | 6 | 11 |
| 5 | `/study-guides/kobetsu-seiseki-agaranai/` | 個別指導 成績 上がらない（＋塾をやめた後） | 4,260字 | 6 | 13 |

- 新規15本の合計 **67,775字・FAQ 90問**（ピラーを含む16ページで **72,964字**）。
- `/study-guides/` のカード一覧に5本を追加し、冒頭に C05/C06 の案内（`s52:guides-note`）。`guides_itemlist_r31` で ItemList を 134→139件に更新。
- 「塾 やめた その後」は独立ページにせず、`kobetsu-seiseki-agaranai` の「やめた後の設計」（固定点3つ・問題数で量を決める・添削だけ外注・1か月後に5つの数字を数え直す）で扱い、`juku-yameru-timing`・`juku-yametai-tsutaekata`・`tenjuku-demerit` へ導線を置いた（C06の残り語は第53弾）。
- 数値は黒田塾の公開料金と、文部科学省の学習塾費（公立小75,194円・第6学年145,161円・支出した家庭約193,000円）だけ。**塾の効果・成績の伸びを保証する表現は使わず**、全15ページに「合格を保証するものではありません」を統一して入れた。

## 4. 導線・AIO

- `/site-map/` の大学受験の節を15本＋既存13本に作り直し、「志望校別の数学」の小見出しで5本を追加。
- `/specialty/` の試験種別節の直前に志望校別の数学の案内（`s52:school-link`）、`/study-guides/` にカード5本と案内。
- 既存23ページに文脈リンク（`s52:xlink`）: 共通テスト・小論文・推薦・費用・予備校・東大数学・学部別・成績/習慣系。被リンク3本未満・5本未満を解消するため、`careless-mistake`・`eitango-teichaku`・`taicho-suimin-mental`・`weekly-study-plan`・`choosing-a-juku`・`juku-tsuiteikenai`・`nantonaku/tsutaekata` に1本ずつ追加。
- `build.py` に `DAIGAKU_PATHS`（15）と `SCHOOL_PATHS`（5）、`CLUSTER_SECTIONS` に「志望校別の数学（大学受験）」、`llms.txt` のグループ、`llms-full.txt` の節を追加。`facts_qa()` **191→199問**。
- 台帳: sitemap **398→413URL**・HTML **399→414ページ**・`.md` **398→413本**・feed **205→220件**。

## 5. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 413URL・414ページ・MD 413本・feed 220件・facts 199問） |
| `seo_guard_r17` | errors 0（html 414 / sitemap 413） |
| `validate_release_r23` | 414ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0。途中 #35 被リンク3未満1件・#79 ItemList 134/139 は解消） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 234KB＝いずれも既存WARN） |
| `related_links_r31` / `faq_schema_r28` / `guides_itemlist_r31` | 差分0（fewer than 3 links 0・FAQ更新0・ItemList 139） |
| `s48_line_cta --check` | 更新0・固定バー410ページ（法務3ページと404は対象外） |
| `s52_generate.py` | 16ページ生成・問題0件（本文 72,964字） |

- 途中で直した点: 仕様ファイルの文字列連結の閉じ忘れ3件（`s52_school_a` / `s52_guides_b`）。表の行で文字列セルに `)` が混ざっていた1表（`/school/` の大学群表）。新規5本に「？」付きH3がなく #26 のWARNが出たため、各1つ追加（「宿題をやっているのに、なぜ上がらないのか？」「5分だけで足りるのか？」など）。`related_links_r31` に新規5本の OVERRIDES を追加（記事末の関連3〜4本を固定）。
- **副作用として記録**: `related_links_r31` を回した結果、既存14ガイドの「あわせて読みたい学習ガイド」の選定が入れ替わった（新規ページの被リンクをならす仕様）。本文・日付の変更はなし。

## 6. 申し送り（第53弾へ）

1. **pushは禁止のまま。** ローカル `main` は本コミットまで。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**（実行し忘れると `/specialty/kyutei/` の重複が復活する）。
2. **第53弾の担当（設計書の残り）**: C07形態比較（`/hikaku/` 相当・8語）・C08費用（6語）・C14学習計画（6語）・C15不登校/独学/通信（6語）・C17保護者（4語）の抜本強化。C03は本弾で完了（ピラー＋15本＋志望校別5本）。C05/C06は「塾 成績 上がらない 中学生(1,400)」「塾 行っても 成績 上がらない(900)」「塾 効果 ない(400)」「転塾 タイミング(500)」「塾 辞めさせたい 親(300)」が未着手。
3. **カニバリ監視（GSCで表示が出たら改題を検討）**: `kyotsu-test`（新）と `specialty/kyotsu-test`・`study-guides/kyotsu-*` 17本（「共通テスト」）／`daigaku-juken/shouronbun` と `study-guides/shoronbun-kakikata`・`koko-juken/shouronbun`／`sogogata` と `koubo-suisen-taisaku`・`suisen-itsukara`・`sogogata-ippan-ryoritsu`／`juku-hiyou` と `juku-hiyo-souba`・`koukou-juku-hiyo`・`chugaku-juku-hiyo`／`itsukara` と `study-guides/juku-itsukara`／`school/todai-bunkei-sugaku` と `specialty/todai-bunkei`・`study-guides/todai-bunkei-math-strategy`・`/data/todai-bunkei-math-50years/`／`school/waseda-bunkei-sugaku`・`march-bunkei-sugaku` と `specialty/waseda*`・`specialty/march*`／`kobetsu-seiseki-agaranai` と `daigaku-juken/seiseki-agaranai`・`study-guides/seiseki-agaranai`。
4. **`/school/` の拡張**: 設計書C10は大学50・中学30・高校30の志望校別を想定。ハブ `/school/` は `SCHOOL_CHILDREN`（`tools/s52_common.py`）に追記して `s52_generate.py` を再実行すれば、一覧・`hasPart`・サイトマップが同時に更新される。中学・高校の志望校別を足す場合はハブの見出しを「志望校別の数学」から広げる必要がある。
5. `#110`（`/study-guides/` 232→234KB）はカード5本と案内の分。新規15ページは中央値122KBの範囲内で、追加WARNはない。次の改善はCSS/JSの読み込み整理。
6. ピラーのOG画像は `/og/study-guides.png` を共用（`/school/` も同じ）。専用カードを作る場合は `tools/make_og_card.py`。
7. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

## 7. コミット

- `SEO第52弾: C03大学受験の残り5本でピラーを完成し、志望校別の数学 /school/ 5本とC05/C06の学習ガイド5本を新設（ローカル完結・pushなし）`

---

# 第7走者（第53弾）: P5形態比較ピラー `/hikaku/` 9本＋C05/C06の学習ガイド3本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第53弾-p5形態比較-hikaku-c07-c08費用-c05-c06残り/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`
- 生成: `tools/s53_generate.py`（`--check` で仕様のみ確認）／共通部品 `tools/s53_common.py`／ページ定義 `s53_hikaku_{a,b,c}.py`・`s53_guides_{a,b}.py`

## 1. P5 形態比較ピラー `/hikaku/` と配下8本（C07/C08）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/hikaku/`（ピラー） | 塾 形態 比較 | 6,081字 | 6 | 13 |
| 2 | `/hikaku/online-demerit/` | オンライン塾 デメリット／怖い | 4,973字 | 6 | 12 |
| 3 | `/hikaku/kateikyoshi-juku/` | 家庭教師 塾 比較 | 4,704字 | 6 | 12 |
| 4 | `/hikaku/online-ryoukin/` | オンライン個別指導 料金 | 5,203字 | 6 | 12 |
| 5 | `/hikaku/erabikata-chugakusei/` | 塾 選び方 中学生 | 4,119字 | 6 | 12 |
| 6 | `/hikaku/taiken-jugyo/` | 塾 体験授業 聞くこと／面談 服装 | 4,317字 | 6 | 12 |
| 7 | `/hikaku/kobetsu-getsu-souba/` | 個別指導塾 月額 相場／塾 月謝 平均 中学生 | 4,862字 | 6 | 10 |
| 8 | `/hikaku/yasui-online/` | 塾 安い オンライン／費用 抑える | 4,326字 | 6 | 12 |
| 9 | `/hikaku/joseikin/` | 塾 助成金 自治体／兄弟割引 | 4,340字 | 6 | 11 |

- ピラーは4形態を「進度を決める人・質問・計画と進捗・費用の作り方」の5軸で並べ、**「授業・計画・添削のどれを外に任せるか」から形態を絞る**構成。`CollectionPage.hasPart` 8。記事一覧（配下8本＋既存比較7本）はFAQの後・まとめの前に置き、本文リンクは13本に保った。
- 棲み分け（既存は残して双方向リンク）: `kobetsu-vs-shudan`（個別vs集団の向き不向き）↔ `/hikaku/`（4形態×5軸と任せる範囲）／`online-vs-taimen`（6軸の比較）↔ `online-demerit`（デメリット5領域と契約前7項目）／`yobiko-vs-kojinjuku`（予備校vs個人塾）↔ `kateikyoshi-juku`（時給型と月謝型の費用換算・受験情報の持ち方）／`choosing-a-juku`（4形態の選び方・体験の質問）↔ `erabikata-chugakusei`（中学生の目標別）・`taiken-jugyo`（12の質問・服装・断り方）／`online-tutoring-fees`（月額の内訳と追加費用）↔ `online-ryoukin`（学年×回数×期間の総額計算・形態横断）／`juku-hiyo-souba`・`private-tutoring-fees`（相場の読み方）↔ `kobetsu-getsu-souba`（月謝5項目と1回あたり換算）／`juku-iminashi`・各費用ページ ↔ `yasui-online`（削る7順番・削らない3つ）／`gakuhi` ↔ `joseikin`（制度の種類と窓口確認手順）。
- 数値は**黒田塾の公開料金**（5プラン・1回あたり換算・12か月・年間一括10か月分）と**文部科学省「令和5年度子供の学習費調査」の学習塾費**（公立小75,194円／中230,385円・中1 133,647・中2 213,759・中3 341,220／公立高全日制147,140円、支出した家庭の平均）だけ。**他塾の月謝・時給・合格実績・偏差値、自治体助成の額・要件は一切書いていない**（助成は「自治体サイト→教育委員会→電話→申請時期」の4ステップと窓口で聞く5質問、必要書類、兄弟割引の見方4点まで）。黒田塾は**入塾金なし・年間一括2か月分無料・兄弟割引は設けていない**と明記。

## 2. C05/C06 の学習ガイド3本

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 10 | `/study-guides/chuugakusei-juku-seiseki/` | 塾 成績 上がらない 中学生 | 4,881字 | 6 | 10 |
| 11 | `/study-guides/juku-ittemo-nobinai/` | 塾 行っても 成績 上がらない／効果 ない | 4,482字 | 6 | 12 |
| 12 | `/study-guides/tenjuku-timing/` | 転塾 タイミング／辞めさせたい 親 | 4,356字 | 6 | 12 |

- 12本の合計 **56,644字・FAQ 72問**。全ページに「合格を保証するものではありません」を統一して入れ、著者ボックス＋更新日2026-12-01を自動付与（`s48` の組み立て）。
- `chuugakusei-juku-seiseki` は「定期テスト／実力テスト／内申」の3分岐＋5教科の学年別配分＋内申の材料4つ。`shogakusei-juku-seiseki`（小学生）と `seiseki-agaranai`（原因の切り分け）は残して双方向リンク。
- `juku-ittemo-nobinai` は**効果を5つの数字で測る**（自分で解いた問題数・解き直しの正答率・提出率・単元別正答率・得点帯）＋原因を量・質・時期に分ける＋塾に伝える3つ。`juku-iminashi`（通う意味）とは別軸。
- `tenjuku-timing` は**5つのサイン（2つ以上が3か月続く）＋学期の区切り（3月・7月・12月）＋費用の二重（入会金・教材・講習）**。`tenjuku-demerit`（デメリット）・`juku-yameru-timing`（辞める判断）・`juku-yametai-tsutaekata`（伝え方）へ分岐。

## 3. 導線・AIO

- `/site-map/` に「塾の形態比較・費用」の節（ピラー＋8本、`s53:hikaku-site-map`）を追加。
- `/study-guides/` にカード3本とC05/C06の案内（`s53:guides-note`）。`guides_itemlist_r31` で ItemList を **139→142件**。
- 既存23ページに文脈リンク（`s53:xlink`）: `kobetsu-vs-shudan`・`online-vs-taimen`・`yobiko-vs-kojinjuku`・`choosing-a-juku`・`online-tutoring-fees`・`private-tutoring-fees`・`juku-hiyo-souba`・`koukou-juku-hiyo`・`online-tutoring-vs-agency`・`gakuhi`・`/chugaku-juken/juku-yasui/`・`seiseki-agaranai`・`juku-iminashi`・`kobetsu-seiseki-agaranai`・`shogakusei-juku-seiseki`・`teiki-test-juken-ryoritsu`・`koukou-naishin`・`tenjuku-demerit`・`juku-yameru-timing`・`juku-awanai-sign`・`juku-yametai-tsutaekata`・`/nantonaku/kaeru/`・`/juku/`。
- `build.py` に `HIKAKU_PATHS`（9）、`CLUSTER_SECTIONS` と `llms.txt` のグループに「塾の形態比較・費用」、`facts_qa()` を **199→211問**（piller・デメリット・家庭教師・料金換算・中学生の選び方・体験・月謝平均・費用を抑える・助成金・中学生の成績・効果測定・転塾の12問）。
- 台帳: sitemap **413→425URL**・HTML **414→426ページ**・`.md` **413→425本**・feed **220→232件**・facts Q&A **211問**。

## 4. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 425URL・426ページ・MD 425本・feed 232件・facts 211問） |
| `seo_guard_r17` | errors 0（html 426 / sitemap 425） |
| `validate_release_r23` | 426ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 236KB＝いずれも既存WARN） |
| `related_links_r31` / `faq_schema_r28` / `guides_itemlist_r31` | 差分0（fewer than 3 links 0・FAQ更新0・ItemList 142） |
| `s48_line_cta --check` | 更新0・固定バー422ページ（法務3ページと404は対象外） |
| `s53_generate.py` | 12ページ生成・問題0件（本文 56,644字） |

- 途中で直した点: ①`s48_common.render` が `cta_old="private-tutoring-fees"` を slug に置換するため、本文・関連リンクに `/study-guides/private-tutoring-fees/` を書くと `/study-guides/<slug>/` に化けて dead link になる（2ページで発生→`/pricing/` に差し替え）。②ページ定義の `sections` は `+ tbl(...),` のあとにカンマを置くとタプルになるため、`s53_generate._norm_spec` で連結して1本の文字列にそろえた。③`/hikaku/yasui-online/` のH1がtitleの主題語を含まず deep #123 のWARNが出たため、「塾は安いオンラインが得か。費用を抑えるなら『削る順番』で決める」に修正。④学習ガイド3本に「？」付きH3を各1つ追加（#26）。⑤`juku-ittemo-nobinai`・`tenjuku-timing` に文部科学省の出典リンクを追加（#127の外部出典）。
- **副作用として記録**: `related_links_r31` を回した結果、既存26ガイドの「あわせて読みたい学習ガイド」の選定が入れ替わった（新規ページの被リンクをならす仕様）。本文・日付の変更はなし。

## 5. 申し送り（第54弾へ）

1. **pushは禁止のまま。** ローカル `main` は本コミットまで。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**（忘れると `/specialty/kyutei/` の重複が復活）。
2. **第54弾の担当（設計書の残り）**: C14学習計画6語（`受験 計画表 作り方`・`1週間 勉強 スケジュール 中学生`・`模試 復習 方法`・`偏差値 上げる 勉強法`・`勉強 記録 つけ方`・`過去問 何年分`）、C15不登校/独学/通信6語（`不登校 高校受験`・`不登校 大学受験`・`塾 行けない オンライン`・`独学 大学受験 可能`・`通信制 大学受験`・`塾 合わない 子`）、C17保護者4語（`受験 親 できること`・`受験 親 ストレス`・`模試 結果 見方`・`子ども やる気 声かけ`）。C05/C06・C07・C08は本弾で完了。
3. **カニバリ監視（GSCで表示が出たら改題を検討）**: `/hikaku/online-ryoukin/` と `study-guides/online-tutoring-fees`／`/hikaku/kobetsu-getsu-souba/` と `juku-hiyo-souba`・`private-tutoring-fees`・`koukou-juku-hiyo`／`/hikaku/erabikata-chugakusei/`・`taiken-jugyo` と `choosing-a-juku`／`/hikaku/` と `kobetsu-vs-shudan`・`online-vs-taimen`／`juku-ittemo-nobinai` と `juku-iminashi`・`seiseki-agaranai`／`chuugakusei-juku-seiseki` と `seiseki-agaranai`・`shogakusei-juku-seiseki`／`tenjuku-timing` と `tenjuku-demerit`・`juku-yameru-timing`・`nantonaku/yameru-timing`。
4. **`/hikaku/` の拡張**: 設計書のC07は8語で完了。形態別の追加（集団塾の選び方・予備校の費用など）は `s53_common.HIKAKU_CHILDREN` に追記して `python3 tools/s53_generate.py` を再実行すると、記事一覧・`hasPart`・`/site-map/`・`/llms.txt`（`build.py` の `HIKAKU_PATHS` は手で追記）が同時に更新される。
5. `#110`（`/study-guides/` 234→236KB）はカード3本と案内の分。新規12ページは中央値122KBの範囲内で、追加WARNはない。次の改善はCSS/JSの読み込み整理。
6. 新規ページもOG画像は `/og/study-guides.png` を共用。専用カードは `tools/make_og_card.py`。
7. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

## 6. コミット

- `SEO第53弾: P5形態比較ピラー /hikaku/ とC07/C08の8本、C05/C06の学習ガイド3本を新設（ローカル完結・pushなし）`
- `第53弾 追補: /hikaku/taiken-jugyo/ の質問文と服装の例を修正（本文56,644字に微調整）`

---

# 第8走者（第54弾）: C14学習計画ピラー `/plan/` 7本＋C15/C17の学習ガイド8本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🔧-第54弾仕上げ-疑問形h3追加-全検査pass-ローカルコミット/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`（C14・C15・C17）
- 生成: `tools/s54_generate.py`（`--check` で仕様のみ確認）／共通部品 `tools/s54_common.py`／ページ定義 `s54_plan_{a,b,c}.py`・`s54_guides_{a,b,c}.py`

## 1. 15ページ（`/plan/` 7本＋学習ガイド8本）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク | 被リンク |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `/plan/`（ピラー） | 受験 学習計画 立て方 | 5,295字 | 6 | 11 | 10 |
| 2 | `/plan/keikakuhyou/` | 受験 計画表 作り方 | 4,347字 | 6 | 12 | 6 |
| 3 | `/plan/1week-chuugakusei/` | 1週間 勉強 スケジュール 中学生 | 4,164字 | 6 | 10 | 6 |
| 4 | `/plan/moshi-fukushuu/` | 模試 復習 方法 | 4,211字 | 6 | 12 | 7 |
| 5 | `/plan/hensachi-ageru/` | 偏差値 上げる 勉強法 | 4,537字 | 6 | 12 | 7 |
| 6 | `/plan/kiroku/` | 勉強 記録 つけ方 | 3,952字 | 6 | 12 | 11 |
| 7 | `/plan/kakomon-nannen/` | 過去問 何年分 | 4,087字 | 6 | 12 | 4 |
| 8 | `/study-guides/futoko-daigaku-juken/` | 不登校 大学受験 | 4,578字 | 6 | 12 | 5 |
| 9 | `/study-guides/juku-ikenai-online/` | 塾 行けない オンライン | 4,507字 | 6 | 10 | 7 |
| 10 | `/study-guides/tsushinsei-daigaku-juken/` | 通信制 大学受験 | 4,383字 | 6 | 12 | 13 |
| 11 | `/study-guides/juku-awanai-ko/` | 塾 合わない 子 | 4,198字 | 6 | 12 | 6 |
| 12 | `/study-guides/juken-oya-dekirukoto/` | 受験 親 できること／受験 親 ストレス | 4,393字 | 6 | 12 | 6 |
| 13 | `/study-guides/moshi-kekka-mikata/` | 模試 結果 見方 | 3,847字 | 6 | 12 | 9 |
| 14 | `/study-guides/kodomo-yaruki-koekake/` | 子ども やる気 声かけ | 4,268字 | 6 | 12 | 8 |
| 15 | `/study-guides/juku-dai-takai-tomobataraki/` | 塾 代 高い 共働き | 4,585字 | 6 | 12 | 5 |

- 15本の合計 **65,352字・FAQ 90問**。`s54_generate.py` の `s49_common.audit()` で全15本PASS（本文1,200字以上・FAQ5問以上・本文内リンク8〜14本・結論ボックス・3導線・FAQ本文とJSON-LDの一致・h1が1つ）。
- ピラーは「期間（年→月→週→日）・単位（1日に何問）・記録（時間・問題数・正答率）の3層」を軸に、年間カレンダーの逆算、週への落とし方5手順、模試復習の組み込み、崩れたときの直し方、計画だけを外注する場合まで。配下6本＋既存6本の記事一覧をFAQの後・まとめの前に置き、本文リンクは8〜14本に保った。
- 8本は冒頭で既存ページとの棲み分けを明記（`futoko-daigaku-juken` は `/koko-juken/futoko/` の大学受験版、`tsushinsei-daigaku-juken` は `/specialty/futoukou-tsushin/`・`/specialty/tsushin-kou/` の出願手続き版など）。

## 2. 棲み分け（既存は残して双方向リンク）

- `/plan/` ↔ `weekly-study-plan`（計画表のテンプレ）・`university-study-plan`（24時間の週間例）・`mock-exam-review`（失点原因の整理）・`kou3-nenkan-schedule`・`kakomon-start-timing`・`/daigaku-juken/keikaku/`（4階層）。
- `futoko-daigaku-juken` ↔ `/koko-juken/futoko/`（高校受験段階）／`juku-ikenai-online` ↔ `/hikaku/online-demerit/`・`/koko-juken/online/`・`/daigaku-juken/online/`／`tsushinsei-daigaku-juken` ↔ `/specialty/tsushin-kou/`・`/specialty/futoukou-tsushin/`／`juku-awanai-ko` ↔ `juku-awanai-sign`・`tenjuku-demerit`・`juku-tsuiteikenai`／`juken-oya-dekirukoto`・`kodomo-yaruki-koekake` ↔ `/for-parents/`・`parents-koekake`・`parents-university-exam`・`chuugakusei-yaruki`／`moshi-kekka-mikata` ↔ `mock-exam-review`・`parents-mock-exam-bad-result`・`mock-e-hantei-recovery`／`juku-dai-takai-tomobataraki` ↔ `/hikaku/kobetsu-getsu-souba/`・`juku-hiyo-souba`。
- 設計書のC15「不登校 高校受験」「独学 大学受験 可能」は既存の `/koko-juken/futoko/`・`/daigaku-juken/dokugaku/` が受けているため、新規は大学受験の制度・出願と独学の代替（オンライン）に絞った。

## 3. 数値の線引き

- 黒田塾の公開料金（月額5プラン・税込・月4セット、12か月と年間一括10か月分の換算、単発添削3,000円・スポット相談60分12,000円）だけ。
- 外部統計は文部科学省「令和5年度子供の学習費調査」の学習塾費（公立小75,194円／公立中230,385円＝中1 133,647・中2 213,759・中3 341,220／公立高全日制147,140円、支出した家庭の平均 約193,000／約349,000／約381,000円）のみ。
- 他塾の月謝・偏差値・合格実績・合格最低点・入試日程・不登校の出席扱いの要件は書かない（「募集要項・在籍校・教育委員会で確認」に統一）。全15ページに「合格を保証するものではありません」。

## 4. 導線・AIO

- `/site-map/` に「受験の学習計画・模試の復習・記録」「不登校・通信制・保護者の学習ガイド」の2節（`s54:plan-site-map`／`s54:guide-site-map`）。
- `/study-guides/` にカード8本と案内（`s54:guides-note`）。`guides_itemlist_r31` で ItemList **142→150件**。
- 既存20ページに文脈リンク（`s54:xlink`）: `/koko-juken/futoko/`・`/specialty/futoukou-tsushin/`・`/specialty/tsushin-kou/`・`/hikaku/online-demerit/`・`/koko-juken/online/`・`/daigaku-juken/online/`・`juku-awanai-sign`・`tenjuku-demerit`・`juku-tsuiteikenai`・`/for-parents/`・`parents-koekake`・`parents-university-exam`・`mock-exam-review`・`parents-mock-exam-bad-result`・`chuugakusei-yaruki`・`/hikaku/kobetsu-getsu-souba/`・`juku-hiyo-souba`・`weekly-study-plan`・`mock-e-hantei-recovery`・`/chugaku-juken/kakomon/`。
- `build.py` に `PLAN_PATHS`（7）・`GUIDE54_PATHS`（8）と llms-full.txt の節2つ、`facts_qa()` **211→226問**（15問）。台帳: sitemap **425→440URL**・HTML **426→441ページ**・`.md` **440本**・feed **232→247件**。

## 5. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 440URL・441ページ・MD 440本・feed 247件・facts 226問） |
| `seo_guard_r17` | errors 0（html 441 / sitemap 440） |
| `validate_release_r23` | 441ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 242KB＝いずれも既存WARN） |
| `related_links_r31` / `faq_schema_r28` / `guides_itemlist_r31` | 差分0（fewer than 3 links 0・FAQ更新0・ItemList 150） |
| `s48_line_cta --check` | 更新0・固定バー437ページ |
| `s54_generate.py` | 15ページ生成・問題0件（本文 65,352字） |

## 6. 仕上げで直した点

1. **内部リンク切れ14件（#12 FAIL）**: `/plan/` 配下6本のパンくずで、`crumbs` の要素順が逆になっていた（`<a href="受験の学習計画">/plan/</a>`・JSON-LDの `item` が `https://kurodaschool.jp受験の学習計画`）。ページ定義は正しく、生成済みHTMLが修正前のものだったため、`s54_generate.py` の再実行で解消。
2. **「？」付きH3が0本（#26 WARN 8本）**: 15ページに各2つ、表の直前に疑問形H3を追加（例「学習計画は、何層に分けると崩れにくい？」「過去問は、何年分やればいい？」「塾に行けない理由は、どこで分ける？」）。目次とアンカーは変更なし。
3. **学習ガイド同士の関連リンク3本未満（#77 WARN 8本）**: `related_links_r31.py` の `OVERRIDES` に新8本の組み合わせを内容で指定（例 `juku-awanai-ko` → `juku-awanai-sign`・`juku-tsuiteikenai`・`tenjuku-demerit`・`tenjuku-timing`）。あわせて同ツールの `TODAY` を 2026-11-29 → **2026-12-01** に更新（新規ページの公開日と揃えるため）。
4. **副作用として記録**: `related_links_r31` を回した結果、既存ページの選定は変わらず（`--check` で would update 8/150 のみ）。`/study-guides/` の初期表示重量は 236→242KB（新カード8本分、#110の既存WARN内）。

## 7. 申し送り（第55弾へ）

1. **pushは禁止のまま。** ローカル `main` は本コミットまで。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**。
2. **第55弾の担当: C13 科目別（設計書84ページ）の入口**。`/subject/` ピラー＋主要科目（英語長文・英作文・リスニング／数学ⅠA・ⅡB・ⅢC／現代文・古文・漢文／日本史・世界史／物理・化学／情報Ⅰ／小論文・面接）を `s55_generate.py` で作る。既存の科目別ガイド（`eitango-teichaku`・`english-reading-diagnosis`・`kyotsu-math-1a`・`kyotsu-math-2bc`・`math-vector`・`math-suretsu`・`math-kakuritsu`・`math-bisekibun`・`math-kijutsu-tensaku`・`gendaibun-yomikata`・`kobun-tango-bunpo`・`kanbun-kuho`・`kijutsu-kakenai`・`kokugo-kijutsu-tensaku`・`nihonshi-nagare`・`sekaishi-yoko`・`joho-1-taisaku`・`eigo-kijutsu-tensaku`）は残し、**「頻出単元の順番と1問あたりの時間」で軸足を分ける**。`/study-guides/` の科目別記事は本文内リンクで往復させる。
3. **数値の線引きを継承**: 科目ページでも他塾の偏差値・合格実績・配点・入試日程は書かない。黒田塾の公開料金と自前データ（`/data/todai-bunkei-math-50years/` の集計）だけを使う。
4. **カニバリ監視**: `/plan/1week-chuugakusei/` と `weekly-study-plan`・`koukou-naishin`／`moshi-fukushuu` と `mock-exam-review`・`moshi-kekka-mikata`／`hensachi-ageru` と `seiseki-agaranai`・`shiboukou-sageru`／`juku-dai-takai-tomobataraki` と `juku-hiyo-souba`・`/hikaku/kobetsu-getsu-souba/`。GSCで表示が出たら改題を検討。
5. `#110` は `/study-guides/` のカード増（141枚）。次の改善はCSS/JSの読み込み整理（既存の `site-r13`・`conversion-r14`・`growth-r20` の統合）。
6. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

## 8. コミット

- `SEO第54弾: C14学習計画ピラー /plan/ 7本とC15/C17の学習ガイド8本を新設し、疑問形H3と全検査PASS（ローカル完結・pushなし）`

---

# 第9走者（第55弾）: C13科目別ピラー `/subject/` と前半10本

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第55弾-c13科目別ピラー-subject-前半10本-7時間seo強化/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`（C13）
- 生成: `tools/s55_generate.py`／共通部品 `tools/s55_common.py`／ページ定義 `s55_pages_{a,b,c}.py`

## 1. 11ページ（`/subject/` ピラー＋前半10本）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク | 被リンク |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `/subject/`（ピラー） | 科目別 勉強法／単元 優先順 | 6,246字 | 6 | 12 | 35 |
| 2 | `/subject/sansu/` | 中学受験 算数 単元／時間配分 | 4,952字 | 6 | 12 | 5 |
| 3 | `/subject/math-1a/` | 数学ⅠA 単元 優先順／時間配分 | 5,071字 | 6 | 12 | 10 |
| 4 | `/subject/math-2b/` | 数学ⅡB 演習順／数列 ベクトル 微積 | 5,156字 | 6 | 10 | 9 |
| 5 | `/subject/math-3c/` | 数学ⅢC 計算練習／入試標準題 | 4,597字 | 6 | 12 | 5 |
| 6 | `/subject/eigo-choubun/` | 英語長文 精読 速読 順序 | 4,517字 | 6 | 12 | 13 |
| 7 | `/subject/eisakubun/` | 英作文 型／和文英訳 自由英作文 | 4,384字 | 6 | 11 | 8 |
| 8 | `/subject/listening/` | リスニング 先読み シャドーイング | 4,496字 | 6 | 12 | 6 |
| 9 | `/subject/gendaibun/` | 現代文 読み順／記述 根拠 | 4,276字 | 6 | 12 | 7 |
| 10 | `/subject/kobun/` | 古文 助動詞 敬語 順序 | 4,348字 | 6 | 12 | 9 |
| 11 | `/subject/kanbun/` | 漢文 句法 返り点 再読文字 | 4,167字 | 6 | 12 | 7 |

- 11本の合計 **52,210字・FAQ 66問**。`s55_generate.py` の `s49_common.audit()` で全11本PASS（本文1,200字以上・FAQ5問以上・本文内リンク8〜14本・結論ボックス・3導線・FAQ本文とJSON-LDの一致・h1が1つ）。
- 全11ページに疑問形H3を2つずつ、表の直前に置いた（例「科目は、何で並べればよい？」「数学Ⅰ・Aは、どの単元から固める？」「精読と速読は、どちらから始める？」「古文は、何から覚える？」「句法は、どう整理して覚える？」）。**ピラーは「科目を絞る順番・配点・文理別21時間・1問の時間・復習3周・添削の出し方・科目をまたぐ順番」の7節**で、後半10科目（日本史・世界史・地理・政経・倫理・物理・化学・情報Ⅰ・小論文・面接）を `SUBJECT_PLANNED` に持たせて第56弾で同じ形に足せる。

## 2. 棲み分け（既存は残して双方向リンク）

- 軸足: `/plan/` は「いつ・どれだけ」、`/subject/` は「どの単元から・1問に何分・どう直すか」。数字は共通テストの公表値と自前データ、ページ間で重複させない。
- 既存18本＋`/chugaku-juken/sansu-nigate/` は「読み方・覚え方・つまずきの原因」担当として残し、`/subject/` から記事一覧で接続（記事一覧はFAQの後・まとめの前）。各科目ページの冒頭で役割の違いを明記。
- 既存28ページから文脈リンク（`s55:xlink`）: `kyotsu-math-1a`・`kyotsu-math-2bc`・`math-kakuritsu`・`math-vector`・`math-suretsu`・`math-bisekibun`・`math-kijutsu-tensaku`・`math-self-solve`・`eitango-teichaku`・`english-reading-diagnosis`・`kyotsu-english-time`・`kyotsu-listening`・`eigo-kijutsu-tensaku`・`gendaibun-yomikata`・`kijutsu-kakenai`・`kobun-tango-bunpo`・`kanbun-kuho`・`kyotsu-kokugo`・`/chugaku-juken/sansu-nigate/`・`/chugaku-juken/kakomon/`・`/chugaku-juken/`・`kyotsu-2027-yoso`・`todai-bunkei-math-strategy`・`todai-english-time-allocation`・`todai-english-writing`・`todai-listening`・`/daigaku-juken/tensaku/`。

## 3. 数値の線引き

- 共通テストは2027年度の日程・時間・配点と2026年度本試験の平均点（国語116.37／数学ⅠA 47.20／数学ⅡBC 54.52／英語R 62.81／英語L 54.65／情報Ⅰ 56.59）だけ。出所は大学入試センターの公表資料。
- 自前データは `/data/todai-bunkei-math-50years/`（1977〜2026年・200題）の主分野別の出題数（図形と方程式49題24.5%・微積42題21.0%・確率31題15.5%・整数20題10.0%・ベクトル10題5.0%・数列5題2.5%など）。「東大文系の傾向で他大には当てはまらない」と明記。
- 科目の内容は文部科学省「高等学校学習指導要領解説 数学編」（数学Ⅲ＝極限・微分法・積分法、数学C＝ベクトル・平面上の曲線と複素数平面）に外部リンク。
- 料金は黒田塾の公開5プランと単発添削3,000円・月4通（週1回）／回数無制限（週2・3回）だけ。他塾の偏差値・合格実績・合格最低点・大学別配点・入試日程は書かない。全11ページに「合格を保証するものではありません」。

## 4. 導線・AIO

- `/site-map/` に「科目別の学習法（単元の優先順・時間配分・復習）」節（`s55:subject-site-map`）。
- `/study-guides/` に科目別ページへの案内（`s55:guides-note`）。カードは増やさないため ItemList は **150件のまま**。
- `build.py` に `SUBJECT_PATHS`（11）・`CLUSTER_SECTIONS`・llms.txt のグループ、`facts_qa()` を **226→237問**（11問）。
- 台帳: sitemap **440→451URL**・HTML **441→452ページ**・`.md` **451本**・feed **247→258件**・facts Q&A **237問**。

## 5. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 451URL・452ページ・MD 451本・feed 258件・facts 237問） |
| `seo_guard_r17` | errors 0（html 452 / sitemap 451） |
| `validate_release_r23` | 452ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 243KB＝いずれも既存WARN） |
| `related_links_r31` / `faq_schema_r28` / `guides_itemlist_r31` | 差分0（fewer than 3 links 0・FAQ更新0・ItemList 150） |
| `s48_line_cta --check` | 更新0・固定バー448ページ |
| `s55_generate.py` | 11ページ生成・問題0件（本文 52,210字） |

## 6. 仕上げで直した点

1. **H1とtitleの主題語の不一致（deep #123 WARN 2本）**: `/subject/kobun/`・`/subject/kanbun/` のH1が「古文は、…」「漢文は、…」で、titleの「古文の勉強法」「漢文の勉強法」と3文字n-gramが重ならなかった。「古文の勉強法は、…」「漢文の勉強法は、…」に直して解消。
2. **本文中の `<` がHTMLタグとして食われた**: 数学ⅠAの記述例「a<0、a=0、a>0 で分ける」が「a 0 で分ける」と表示された（`tbl()` はセルをエスケープしない）。「a が負、0、正で分ける」に変更。生成元の`s55_pages_*.py`に生の`<`が残っていないことを正規表現で確認済み。
3. `/subject/sansu/` のチェック項目の日本語（「指でさせますか」）を「指し示せますか」に修正。
4. **疑問形H3が0本だった**: s48監査は疑問形を見ないため初回生成では全11ページで0本。設計書の基準に合わせ、各ページ2つ（表の直前）を追加した。

## 7. 申し送り（第56弾へ）

1. **pushは禁止のまま。** ローカル `main` は本コミットまで。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**。
2. **第56弾の担当: C13後半10科目**（日本史・世界史・地理・政治・経済・倫理・物理・化学・情報Ⅰ・小論文・面接）。`s55_common.SUBJECT_CHILDREN` に10本を足し、`SUBJECT_PLANNED` を空にして `s55_generate.py` を再実行すれば、ピラーの記事一覧・`hasPart`・`/site-map/`・`/llms.txt`（`build.py` の `SUBJECT_PATHS` は手で追記）が同時に更新される。ページ定義は `s55_pages_{a,b,c}.py` の形をそのまま複製する。
3. **既存ガイドとの棲み分けを継続**: 日本史は `nihonshi-nagare`、世界史は `sekaishi-yoko`、情報Ⅰは `joho-1-taisaku`、小論文は `shoronbun-kakikata`／`/daigaku-juken/shouronbun/` が「流れ・書き方」を担当しているため、新ページは「頻出単元の優先順・1問の時間・復習」に限定する。物理・化学は大学二次レベルが指導範囲外（`facts.json` の `subjectsLimited`）なので、ページ内で「範囲外」と明示する。
4. **数値の線引きを継承**: 他塾の偏差値・合格実績・配点・入試日程は書かない。共通テストの公表値と自前データだけ。
5. **カニバリ監視**: `/subject/math-1a/` と `kyotsu-math-1a`／`/subject/math-2b/` と `kyotsu-math-2bc`／`/subject/eigo-choubun/` と `english-reading-diagnosis`・`kyotsu-english-time`／`/subject/gendaibun/` と `gendaibun-yomikata`／`/subject/kobun/` と `kobun-tango-bunpo`／`/subject/kanbun/` と `kanbun-kuho`／`/subject/sansu/` と `/chugaku-juken/sansu-nigate/`。GSCで表示が出たら改題を検討。
6. `#110` は `/study-guides/` 243KB（案内1行分）。次の改善はCSS/JSの読み込み整理。
7. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

## 8. コミット

- `SEO第55弾: C13科目別ピラー /subject/ と前半10本を新設し、単元の優先順・1問の時間・復習で既存18本と棲み分け（ローカル完結・pushなし）`

---

# 第10走者（第56弾）: C13 科目別の後半10本（`/subject/` 21ページ完成）＋学習コーチング塾の比較ページ

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第56弾-c13科目別後半10本完成-指導スタイル比較ページ-7時間seo強/plan.md`
- 設計書: `attachments/2026-12-01/Pasted text-2ece8f93bd1143e5a932163c2c4f3a6e.txt`（C13）
- 生成: `tools/s55_generate.py`（拡張）／共通部品 `tools/s55_common.py`／ページ定義 `s55_pages_{a,b,c}.py` ＋ 新規 `s55_pages_{d,e,f}.py`
- 比較ページ: `tools/s56_hikaku.py`／文脈リンク: `tools/s56_wire_subject.py`

## 1. C13 後半10本（`/subject/` はピラー＋20本＝21ページ）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 12 | `/subject/nihonshi/` | 日本史 時代区分／史料問題／論述 | 4,468字 | 6 | 10 |
| 13 | `/subject/sekaishi/` | 世界史 地域×時代／タテヨコ／論述 | 4,189字 | 6 | 10 |
| 14 | `/subject/chiri/` | 地理 統計／地形図／系統→地誌 | 4,307字 | 6 | 12 |
| 15 | `/subject/seikei/` | 政経 制度比較／計算問題 | 4,137字 | 6 | 12 |
| 16 | `/subject/rinri/` | 倫理 思想の対比表／読解 | 4,051字 | 6 | 12 |
| 17 | `/subject/butsuri/` | 物理 力学／電磁気／立式 | 4,138字 | 6 | 12 |
| 18 | `/subject/kagaku/` | 化学 理論計算／無機／有機 | 4,211字 | 6 | 12 |
| 19 | `/subject/joho-1/` | 情報Ⅰ プログラミング／データ分析 | 4,081字 | 6 | 12 |
| 20 | `/subject/shouronbun/` | 小論文 課題文読解／添削3周 | 3,967字 | 6 | 12 |
| 21 | `/subject/mensetsu/` | 面接 志望理由との整合／60秒 | 3,839字 | 6 | 11 |

- 10本の合計 **41,388字・FAQ 60問**（`/subject/` 全体では 93,743字・FAQ 126問）。`s49_common.audit()` で全10本PASS（本文1,200字以上・FAQ5問以上・本文内リンク8〜14本・結論ボックス・3導線・FAQ本文とJSON-LDの一致・h1が1つ）。
- ピラーは `SUBJECT_CHILDREN` に10本を追記して再生成。配下一覧 **20本**・`CollectionPage.hasPart` 20件・本文 6,246→6,391字。`SUBJECT_PLANNED` を空にし、「次の更新で追加します」の予告文は出ないようにした。
- **軸足**: `/plan/` は「いつ・どれだけ」、`/subject/` は「どの単元から・1問に何分・どう直すか」。各ページは「①単元の優先順②1問あたりの時間と60分の配分③復習の手順」の同じ形で、表5〜6枚＋チェックリストで構成した。

## 2. 既存ページとの棲み分け（残して双方向リンク）

| 既存（残す） | 新規（軸足） |
| --- | --- |
| `nihonshi-nagare`（流れを因果でつなぐ） | `nihonshi`（時代区分の4列ノート・史料3段階・論述の要素） |
| `sekaishi-yoko`（横のつながり） | `sekaishi`（地域7×時代6のマトリクス・影響の書き方） |
| `kyotsu-shakai`（科目選択・7科目の配点） | `chiri`/`seikei`/`rinri`（科目内の単元順と60分配分） |
| `kyotsu-rika`（理科2科目の選び方） | `butsuri`/`kagaku`（立式・積み上げ順と指導範囲） |
| `joho-1-taisaku`（4分野の範囲整理） | `joho-1`（得点順・トレース表・60分配分） |
| `shoronbun-kakikata`（4段階）／`/daigaku-juken/shouronbun/`・`/koko-juken/shouronbun/` | `shouronbun`（条件分解・構成メモ・添削3周） |
| `mensetsu-taisaku`・`koukou-mensetsu`・`shibou-riyusho` | `mensetsu`（整合の取り方・想定問答20問・60秒の型） |
| `chireki-ronjutsu-tensaku`（論述の添削） | 論述の前段の単元順・時間配分 |

- 既存12ページに文脈リンク（`s56:xlink`）を追加し、新10本の被リンクを3本以上にした（`/subject/joho-1/` が2本で #35 WARN だったのを解消）。

## 3. 数値の線引き（継承）

- 共通テストは2027年度の時間・配点（地歴公民 60分／2科目130分、理科 60分／2科目130分、情報Ⅰ 60分・100点）と、2026年度本試験の平均点（日本史探究62.29／世界史探究60.88／地理探究61.87／公共・倫理64.24／公共・政治経済63.59／物理45.55／化学56.86／情報Ⅰ56.59）だけ。出所は大学入試センターの公表資料（`build.py` の `KYOTSU_2027` と同源）。
- 黒田塾は公開料金のみ（5プラン・単発添削3,000円・スポット相談12,000円・年間一括2か月分無料・入塾金なし）。
- **物理・化学は指導範囲をページ内で明示**: 「理科は中学受験・高校受験・共通テストのレベルまで。大学二次試験の難関レベルの指導は範囲外」と表で書き、範囲外は「参考書の選び方と計画の相談まで」と正直に区切った（`facts.json` の `subjects.limited` と一致）。
- **情報Ⅰも同様に正直に**: 「学習の順番と時間配分、過去問の失点の分類は相談できる／プログラミングの個別指導が対象かは相談時に確認」と表で示した（`subjects.covered` に情報Ⅰの明記がないため）。
- 他塾の偏差値・合格実績・合格最低点・大学別配点・入試日程・合格人数は書かない。全21ページに「合格を保証するものではありません」。

## 4. 比較ページ `/hikaku/coach-vs-kobetsu/`（スタディコーチ・塾選などの比較メディアに対抗する軸）

- 本文 **4,813字・FAQ 6問・本文内リンク10本**。「学習コーチング塾（学生コーチが日次の計画とチャット質問を担う一般構造）」と「塾長が全授業を担当するオンライン個別塾（一般構造）」を、**講師の質・添削の回数・総額・自習管理・向き不向きの5軸**で並べた。
- **他社名・他社料金・他社の評価は一切書いていない**（サービス名を挙げない）。優劣を決めるページにせず、「任せる範囲が自分に合うか」で選ぶ形に統一し、黒田塾は「塾長が全回を担当するオンライン個別塾の一つ。毎日の声かけが必要な場合には向かない」と明記。
- 総額の作り方は「月額×12＋初期費用＋オプション」の式で示し、黒田塾の例（週1回54,990円／12か月659,880円／年間一括549,900円／入塾金なし／単発3,000円・スポット12,000円）と、文部科学省「子供の学習費調査」（公立中 年額230,385円）を一次情報リンク付きで併記。
- 契約前に確認する7項目（教える人と交代条件・月額に含まれる範囲・初年度総額・解約と返金・振替・返却日数・保証か見込みか）をチェックリストにした。
- `/hikaku/` ピラーは仕様から再生成して配下一覧と `hasPart` を9本に更新（`s53_common.HIKAKU_CHILDREN` に追記）。`/site-map/` の形態比較の節に1行、`/study-guides/` の案内にも1文追加。`/hikaku/kateikyoshi-juku/`・`/study-guides/coaching-vs-private-tutoring/`・`/study-coaching/` から文脈リンク。

## 5. 導線・AIO

- `/site-map/` の科目別の節を21本（ピラー＋20本＋既存6本）に再生成（`s55:subject-site-map`）。
- `build.py` に `SUBJECT_PATHS`（11→21）・`HIKAKU_PATHS`（9→10）を追加、`CLUSTER_SECTIONS` の科目別の説明に後半10科目を追記、`facts_qa()` を **237→247問**（11問追加。科目別10問＋比較ページは既存の形態比較のQ&Aで受けている）。
- 台帳: sitemap **451→462URL**・HTML **452→463ページ**・`.md` **462本**・feed **258→269件**・facts Q&A **247問**。

## 6. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 462URL・463ページ・MD 462本・feed 269件・facts 247問） |
| `seo_guard_r17` | errors 0（html 463 / sitemap 462） |
| `validate_release_r23` | 463ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0。#35 被リンク3本未満は `/subject/joho-1/` の1件を解消） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 243KB＝いずれも既存WARN） |
| `related_links_r31` | 差分0（would update 0/150・fewer than 3 links 0） |
| `faq_schema_r28` | JSON-LD更新0（本文と一致） |
| `guides_itemlist_r31` | 150件で一致（カードは増やしていない） |
| `s48_line_cta --check` | 更新0・固定バー459ページ |
| `s55_generate.py` | 21ページ生成・問題0件（本文 93,743字） |
| `s56_hikaku.py` | 1ページ生成・問題0件（本文 4,813字） |

## 7. 仕上げで気をつけた点

1. **`s53_generate.py` は全ページ再生成に使わない**: `/hikaku/online-demerit/`・`/hikaku/kobetsu-getsu-souba/`・`/study-guides/` の s53 3本は、後続ツール（関連リンク・CRO）の差分で render と一致しない。比較ページ追加は `s56_hikaku.py` でピラーだけを再生成し、他は文脈リンクで足した。
2. **`s55` の11ページは render と完全一致**（確認済み）のため、`s55_generate.py` の再実行でピラーを安全に作り直せた。
3. **表のセルに生の `<` を入れない**（第55弾の `a<0` 事故の再発防止）。10本すべてで `<` はHTMLタグ以外に使っていない。
4. **字数と表の整合**: `tbl()` の widths 合計100を全表で確認（1件 88 で assert、修正済み）。
5. 各ページに「？」付きH3を1〜4つ、表の直前に置いた（設計書の疑問形見出し）。

## 8. 申し送り（第57弾へ）

1. **pushは禁止のまま。** ローカル `main` は本コミットまで。`origin/main` との分岐は残っており、公開時にマージが必要。**マージ後に `python3 tools/merge_dup_kyutei_r49.py` を1回実行**（忘れると `/specialty/kyutei/` の重複が復活）。
2. **スタディコーチ・塾選を超えるための次の打ち手**:
   - **志望校×科目のクロスページ**（`/school/todai-bunkei-sugaku/` の型を横に広げ、`/school/{大学}/{科目}/` ではなく `/school/{大学}-{科目}/` の1階層で10〜20本）。比較メディアが持っていない「同じ大学・同じ科目の時間配分と失点分類」で差をつける。
   - **`/subject/` 配下の増補**（化学基礎・物理基礎・生物基礎、地学基礎、日本史探究の史料問題だけ、世界史のテーマ史10本など）。`s55_common.SUBJECT_CHILDREN` に追記して `s55_generate.py` を再実行するだけで一覧・hasPart・サイトマップが同時に更新される。
   - **`/hikaku/` の拡充**: 集団塾の選び方、予備校の費用、オンライン家庭教師の比較。`s53_common.HIKAKU_CHILDREN` に追記して `s56_hikaku.py` と同じ手順（ピラーだけ再生成）で足せる。
3. **`#110`（`/study-guides/` 243KB）**: カードを増やしていないため第55弾から変化なし。次の改善はCSS/JSの読み込み整理（`site-r13`・`conversion-r14`・`growth-r20` の統合）。
4. **カニバリ監視（GSCで表示が出たら改題を検討）**: `/subject/shouronbun/` と `shoronbun-kakikata`・`/daigaku-juken/shouronbun/`・`/koko-juken/shouronbun/`／`/subject/mensetsu/` と `mensetsu-taisaku`・`koukou-mensetsu`／`/subject/joho-1/` と `joho-1-taisaku`／`/subject/butsuri/`・`kagaku` と `kyotsu-rika`／`/hikaku/coach-vs-kobetsu/` と `/study-guides/coaching-vs-private-tutoring/`・`/study-coaching/`。
5. **理科・情報Ⅰの範囲**: 物理・化学は「共通テスト・基礎〜標準まで」、情報Ⅰは「学習計画と失点分類まで」で統一した。範囲を広げる判断は黒田さんに確認する（`facts.json` の `subjects` を変える場合は全ページの表記に波及する）。
6. **公開判断は黒田さん。** Netlifyクレジットの残量を見て push するか決める。

---

# 第11走者（第57弾）: 志望校×科目のクロスページ6本（`/school/` を10本に）

- 作業ディレクトリ: `repos/A`（ローカル `main`）。**pushなし・IndexNowなし。**
- 計画: `handoffs/🚀-第57弾-志望校-科目クロスページ5本新設-7時間seo強化/plan.md`
- 生成: `tools/s57_school_cross.py`／共通部品 `tools/s57_common.py`／ページ定義 `s57_pages_{a,b}.py`

## 1. 新設6本（`/school/` はハブ＋9本＝10ページ）

| # | ページ | 主キーワード | 本文 | FAQ | 本文内リンク |
| --- | --- | --- | --- | --- | --- |
| 1 | `/school/kyodai-eigo/` | 京大 英語 時間配分／120分 4大問 | 5,946字 | 6 | 12 |
| 2 | `/school/kyodai-sugaku/` | 京大 数学 対策／完答 部分点 | 5,386字 | 6 | 12 |
| 3 | `/school/kyodai-kokugo/` | 京大 国語 対策／字数指定なし 解答欄 | 5,730字 | 6 | 12 |
| 4 | `/school/hitotsubashi-eigo/` | 一橋 英語 時間配分／自由英作文 | 5,331字 | 6 | 12 |
| 5 | `/school/hitotsubashi-sugaku/` | 一橋 数学 対策／文系 必須 120分5問 | 5,320字 | 6 | 12 |
| 6 | `/school/keio-eigo/` | 慶應 英語 時間配分／学部 違い | 5,258字 | 6 | 12 |

- 6本の合計 **32,971字・FAQ 36問**。ハブ `/school/` を再生成し、**10本（5,444字・FAQ 6問）** に。7ページ合計 **38,415字**。`s49_common.audit()` で全7ページPASS（本文1,200字以上・FAQ5問以上・本文内リンク8〜14本・結論ボックス・3導線・FAQ本文とJSON-LDの一致・h1が1つ）。
- **軸足は設計書どおり「①全大問の通し時間配分②捨てる問題と取る問題の線引き③過去問10年分の回し方」**。各ページは「失点の種類 → 大問カルテ（記入式）→ 配分の作り方 → 見切りの3条件 → 10年分の3周 → 黒田塾 → 失敗3つ」の同じ形で、表5〜6枚＋チェックリスト＋疑問形H3で構成した。
- **URL・内容の重複回避（着手前に全件確認）**: 既存 `/specialty/{march-eigo,waseda-eigo,todai-kokugo,eigo,sugaku,kokugo,hitotsubashi,kyodai,keio*}`、`/study-guides/todai-english-*`（time-allocation・writing・listening・summary・strategy・review）、`/school/{todai-bunkei-sugaku,waseda-bunkei-sugaku,march-bunkei-sugaku,igakubu-sugaku}` と突き合わせ、**`/school/march-eigo/`（＝`/specialty/march-eigo/` と衝突）と `/school/todai-eigo/`（東大英語6本と衝突）、`/school/todai-kokugo/`（`/specialty/todai-kokugo/` と衝突）、`/school/waseda-eigo/`（`/specialty/waseda-eigo/` と衝突）は作らない**判断にした。代わりに京大3科目・一橋2科目・慶應英語を選び、大学全体の配点は `/specialty/` に、読み方・型は `/subject/` に譲る棲み分けにした。

## 2. 数値の線引き

- 未確認の大学別配点・合格最低点・入試日程・大問構成は**書いていない**。試験時間は「T（自分の受ける学部の募集要項で確認）」と変数で扱い、配分の計算例だけを数値で示した（T=90分・3大問なら予備9分を引いて1問27分、T=100分なら1問30分、など。**計算例であることを本文に明記**）。
- 使った固有データは、①黒田塾の公開料金（5プラン・単発添削3,000円・スポット相談12,000円・年間一括2か月分無料・入塾金なし）②共通テスト2027年度の時間・配点と2026年度平均点（大学入試センター公表値。`s57_common.KYOTSU_TABLE`。京大・一橋のページに掲載）③黒田塾の数え方（40字で1要素、見切りは配分時間の1割など）④大学公式の入試情報への外部リンク（京大 `kyoto-u.ac.jp/ja/admissions`、一橋 `juken.hit-u.ac.jp` の募集要項、慶應 `keio.ac.jp/ja/admissions`。2026-12-01に到達確認済み）。
- 全7ページに「合格を保証するものではありません」を統一。京大数学は「文系と理系で出題が別」、一橋数学は「文系でも数学が必須（方式は募集要項で確認）」、慶應英語は「学部ごとに形式が違う」という**公知の構造だけ**を書き、数値は入れていない。

## 3. 導線・AIO

- `/school/` ハブを第52弾の「志望校別の数学」から**「志望校別の科目対策」**に広げ、`CollectionPage.hasPart` を10件に。記事一覧は数学6・英語3・国語1に分けた。
- 既存の数学4本は、パンくずの親だけ「志望校別の科目対策」にそろえて再生成（本文・日付の変更なし）。
- `/daigaku-juken/` ピラーを再生成し、記事一覧の「志望校別」を10本に（`s49_article-list`）。本文の他の箇所は変更なし。
- `/site-map/` に「志望校×科目の対策」の節（`s57:school-cross-site-map`）、`/specialty/` の `s52:school-link` の案内を10本に更新。
- 既存10ページに文脈リンク（`s57:xlink`）: `/specialty/{kyodai,hitotsubashi,keio}/`・`/subject/{eigo-choubun,eisakubun,gendaibun,kobun,math-1a,math-2b}/`・`/study-guides/todai-english-time-allocation/`。
- `build.py` に `SCHOOL_PATHS`（5→11）、`CLUSTER_SECTIONS` と llms.txt の節名を「志望校×科目の対策」に変更、`facts_qa()` を **247→253問**（6問）。
- 台帳: sitemap **462→468URL**・HTML **463→469ページ**・`.md` **468本**・feed **269→275件**・facts Q&A **253問**。

## 4. 検査（ローカル）

| 検査 | 結果 |
| --- | --- |
| `build.py --check` | PASS（sitemap 468URL・469ページ・MD 468本・feed 275件） |
| `seo_guard_r17` | errors 0（html 469 / sitemap 468） |
| `validate_release_r23` | 469ページ PASS |
| `seo_aio_meo_audit` | **82/82 PASS**（WARN 0・FAIL 0） |
| `seo_deep_audit_r32` | 59 PASS / 3 WARN / **0 FAIL**（#104 `/contact/` 69KB・#108 immutable・#110 `/study-guides/` 243KB＝いずれも既存WARN） |
| `related_links_r31` | 差分0（would update 0/150・fewer than 3 links 0） |
| `faq_schema_r28` | JSON-LD更新0（本文と一致） |
| `guides_itemlist_r31` | 150件で一致（カードは増やしていない） |
| `s48_line_cta --check` | 更新0・固定バー465ページ |
| `s57_school_cross.py` | 7ページ生成・問題0件（本文 37,643字） |

## 5. 仕上げで直した点

1. **ハブの本文内リンク21本**（8〜14本の上限超え）: 見取り図の表から「記事」列のリンクを外し、3列の表に。記事一覧（FAQの後）と `/site-map/` が実リンクを担保する形にした（11本に）。
2. **計算例の整合**: 京大英語の表が「T=90分・1問27分」なのに本文が「T=100分・27分（90÷3）」になっていたため、表の見出しと本文をT=90分（予備9分→81÷3）に統一し、T=100分の場合は1問30分（12・6・12）と書き分けた。慶應の記述1設問の内訳も「要素4分＋書き10分＋見直し1分＝15分」にそろえた。
3. **内部用語の露出**: ハブ本文に「第52弾／第57弾」と書いていたのを「数学6本・英語3本・国語1本」に修正。免責文の重複（同じ確認事項を2回）も解消。
4. **慶應の年数の説明**: 見出しは「過去問10年分」なのに本文が「学部ごとに3年分」と食い違っていたため、「第1志望5年＋併願3年ずつ＝合計10年分を学部ごとに配分」に統一（FAQ・まとめも同じ表現に）。
5. `tbl()` のセルに生の `<` は不使用。widths合計100を全表で確認。

## 6. 公開情報との突き合わせ（追補・同日）

初稿は「京大国語は字数指定があり、字数から要素数を決める」という前提で書いていたが、京都大学が公開している出題方針と直近2年分の過去問の分析（令和7・8年度）を確認したところ、**京大国語は字数指定がなく、解答は解答欄の罫線に収める形式**で、**直近は現代文2題・古文1題（漢文は出題されていない）** だった。京大英語も**120分・大問4（長文2・和文英訳・自由英作文）** と確認できたため、次のとおり直した（`fce8bef` の追補コミット）。

- `/school/kyodai-kokugo/` を全面改稿: 軸足を「字数から要素数」から**「字数指定がないので解答欄の大きさから書く量を決める」**に変更（2行×20字＝約40字＝1要素、4行×20字＝約80字＝2要素…の表）。漢文の記述を削除し、設問タイプは理由説明・心情・和訳・内容説明の4つに整理。FAQも「字数指定はあるか」「漢文は出るか」に入れ替えた。
- `/school/kyodai-eigo/` を改稿: 120分・4大問（長文2・和文英訳・自由英作文）を明記し、配分を**見直し12分＋長文33分×2＋和文英訳20分＋自由英作文22分**に作り直した。字数指定がないため、大問カルテの列を「解答字数」から**「解答欄の大きさ（行数・マス数）」**に変更。
- `/school/hitotsubashi-sugaku/` に公開情報を追記: **文系4学部（商・経済・法・社会）すべてで数学が必須**、**120分・大問5問**という近年の構成を明記し、1問の内訳を21分（方針2・計算12・書き4・見直し3）に直した。
- ハブの見出し・記事一覧、`build.py` の `facts_qa()` の京大国語のQ&Aも同じ内容にそろえた。
- 訂正後も全検査は FAIL 0（AIO 82/82・deep 59 PASS/3 WARN/0 FAIL）。字数は6本 **32,971字**、7ページ **38,415字**。

## 7. コミット

- `fce8bef` SEO第57弾: 志望校×科目のクロスページ6本を `/school/` に新設し、ハブを「志望校別の科目対策」に広げた（ローカル完結・pushなし）
- 追補: 京大国語（字数指定なし・漢文なし）と京大英語（120分4大問）・一橋数学（120分5問・4学部必須）の公開情報に合わせて改稿

---

# 7時間SEO強化マラソン 総括（2026-12-01 00:07〜07:07・第47〜57弾／11走者）

## 1. 成果（数字）

| 項目 | 第47弾の開始時 | 第57弾の終了時 | 増減 |
| --- | --- | --- | --- |
| sitemap URL | 335 | **468** | +133 |
| HTMLページ | 336 | **469** | +133 |
| `.md` ミラー | 335 | **468** | +133 |
| feed 項目 | 142 | **275** | +133 |
| `facts_qa()` のQ&A | 163 | **253** | +90 |

- 11走者で、設計書（`attachments/2026-12-01/Pasted text-…txt`）のクラスタを次の順に埋めた: C04 なんとなく塾（14）＋C18 同名判別 → C01 中学受験（ピラー＋21） → C02 高校受験（ピラー＋14） → C03 大学受験（ピラー＋15）＋志望校別の数学（5） → P5 形態比較 `/hikaku/`（10） → C14 学習計画 `/plan/`（7）＋C15/C17（8） → C13 科目別 `/subject/`（21） → 志望校×科目 `/school/`（10）。
- 既存ページは削らず、新ページは「軸足」を分けて双方向リンクで接続した（例: `/plan/`＝いつ・どれだけ、`/subject/`＝どの単元から・1問に何分、`/school/`＝志望校の型と通しの時間配分）。
- 全期間を通じて **push・IndexNowはしていない**。ローカル `main` に11コミット（＋記録コミット）を積んだ状態。

## 2. 守り続けた線引き

- **数値**: 黒田塾の公開料金、共通テストの公表値（2027年度の日程・時間・配点／2026年度平均点）、文部科学省「令和5年度子供の学習費調査」の学習塾費、自前の東大文系数学50年データ（`/data/todai-bunkei-math-50years/`）だけ。**他塾の月謝・偏差値・合格実績・合格最低点・大学別配点・入試日程・自治体助成の額は書いていない**。
- **範囲**: 理科は「中学受験・高校受験・共通テストのレベルまで。大学二次の難関レベルは範囲外」、情報Ⅰは「学習計画と失点分類まで」と正直に区切った（`facts.json` の `subjects` と一致）。
- **表現**: 全ページに「合格を保証するものではありません」。比較ページ（`/hikaku/coach-vs-kobetsu/`）は他社名・他社料金を出さず、優劣を決めない構成。
- **プライバシー**: `/about/naming/` は同名塾の分野・所在地のみで、当塾の所在地は書かない（`/legal/` の「請求に応じ提供」を正本のまま）。

## 3. 公開（push）前後の残タスク

**push前（黒田さんの判断）**
1. **Netlifyのクレジット残量を確認**してから push するか決める（第31弾以降、残量を見てローカル待機を続けている）。
2. `git fetch origin` → `git merge origin/main`。**`origin/main` には本マラソンのクラスタ（`/school/`・`/subject/`・`/plan/`・`/hikaku/`・`/nantonaku/`・`/chugaku-juken/`・`/koko-juken/`・`/daigaku-juken/`）が存在しない**ため、新規追加として入る。衝突が見込まれるのは `build.py`・`public/site-map/index.html`・`public/sitemap.xml`・`public/llms.txt`・`public/llms-full.txt`・`public/feed.xml`・`public/facts.json`・トップページ・`public/specialty/*`（本番側に r48〜r57 の成果物がある）。
3. マージ直後に **`python3 tools/merge_dup_kyutei_r49.py` を1回**（`/specialty/kyutei/` の重複を301に。忘れると重複が復活）。
4. 続けて **`python3 tools/s57_school_cross.py`**（ハブ・`/site-map/`・`/specialty/`・`/daigaku-juken/`・文脈リンクを再適用。冪等）、**`python3 tools/s48_line_cta.py`**。
5. **`python3 build.py`** → `build.py --check` → `seo_guard_r17`・`validate_release_r23`・`seo_aio_meo_audit`・`seo_deep_audit_r32`・`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` を通す。
6. **対応科目の表記統一を確認**: 「数学Ⅱ・B・C」「数学Ⅲ・C」の表記、`facts.json` の `subjects`（英語・数学（算数）・国語・社会・小論文・面接／理科は共通テストまで）と各ページの表、大学名（京大＝京都大学、一橋＝一橋大学、慶應＝慶應義塾大学）の初出時の併記。

**push後**
7. `python3 tools/indexnow_submit.py`（検索エンジンへの通知）と、Netlifyのデプロイ確認。
8. GSCで次のカニバリを監視し、表示が競合したら改題: `/school/kyodai-*` と `/specialty/kyodai/`（総合）／`/school/hitotsubashi-*` と `/specialty/hitotsubashi/`／`/school/keio-eigo/` と `/specialty/keio/`・`/specialty/waseda-eigo/`／`/school/kyodai-kokugo/` と `/subject/{gendaibun,kobun,kanbun}/`／`/school/kyodai-eigo/` と `/study-guides/todai-english-*`（時間配分の記録法を共用しているため）。
9. 新ページのOG画像は `/og/study-guides.png` を共用中。専用カードを作る場合は `tools/make_og_card.py`。
10. `/study-guides/` の初期表示重量（#110・243KB）は据え置き。次の改善はCSS/JSの読み込み整理（`site-r13`・`conversion-r14`・`growth-r20` の統合）。

---

# 第58弾（追加走者）: 大学別の推薦・総合型 10大学ページ＋AIO強化

日付: 2026-12-01（7時間マラソン終了後の追加走者）。**ローカル完結・pushなし。**

## 1. 作ったもの

| ページ | 本文 | FAQ | リンク |
| --- | --- | --- | --- |
| `/suisen/`（ハブ） | 5,913字 | 6 | 12 |
| `/suisen/waseda/` | 6,712字 | 6 | 10 |
| `/suisen/keio/` | 6,671字 | 6 | 12 |
| `/suisen/meiji/` | 6,317字 | 6 | 12 |
| `/suisen/chuo/` | 6,312字 | 6 | 12 |
| `/suisen/aoyama-gakuin/` | 6,303字 | 6 | 12 |
| `/suisen/rikkyo/` | 6,225字 | 6 | 12 |
| `/suisen/tokyo-rika/` | 6,123字 | 6 | 12 |
| `/suisen/sophia/` | 6,114字 | 6 | 12 |
| `/suisen/tsukuba/` | 6,003字 | 6 | 12 |
| `/suisen/hosei/` | 5,813字 | 6 | 12 |

合計 **68,506字・FAQ 66問**。

## 2. 設計（7節の共通構成）

①方式名と出願時期の表 → ②出願から逆算したカレンダー → ③書類（課題レポート・自己推薦書・探究課題レポート）→ ④2次選考（小論文・学科試問・口頭試問・面接）→ ⑤併願・専願 → ⑥黒田塾での進め方と料金 → ⑦失敗パターン。各H2直下に40〜60字の Answer Island。

## 3. 数値の線引き

公式入試情報ページと2027年度募集要項で確認できる「方式名・出願時期・選考要素・併願の可否」だけを書いた。必要評定の具体値・合格最低点・確定出願日は要項の記載を超えない。各ページに大学公式リンクと「最新の募集要項を必ずご確認ください」「合格を保証するものではありません」。

## 4. AIO

- Answer Island: 新11ページ＋`/specialty/suisen/`・`/specialty/sogogata/`（各9か所）。`tools/s58_audit.py` でFAIL 0。
- robots.txt: GPTBot／OAI-SearchBot／ClaudeBot／PerplexityBot／Google-Extended はすべて許可済み（変更なし）。
- llms.txt: 11ページ掲載＋`build.py` に節「大学別の推薦・総合型（10大学）」と `SUISEN_PATHS`。
- 対応科目: 56ページの「理科は指導対象外です」を「理科は中学受験・高校受験・共通テストのレベルまでで、大学二次試験レベルは指導対象外」に統一（生成元 `generate_region_pages_r24.py` も修正）。9ページの無条件表記も二次レベルの限定つきに修正。/pricing/ は正本のため変更なし。

## 5. 検査

`build.py --check` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 480ページ／`seo_aio_meo_audit` 82/82 PASS／`seo_deep_audit_r32` 59 PASS・3 WARN・0 FAIL（既存WARNのみ）／`related_links_r31`・`faq_schema_r28`・`guides_itemlist_r31`・`s48_line_cta --check` 差分0／`s58_audit` FAIL 0。sitemap 468→479URL。

## 6. 追加・変更したファイル

- 新規ツール: `tools/s58_common.py`・`s58_pages_a.py`・`s58_pages_b.py`・`s58_generate.py`・`s58_aio.py`・`s58_audit.py`
- `build.py`: `SUISEN_PATHS`・llms/llms-full の節・`facts.json` の `schoolSuisen`（8大学追加・`univPages`）
- 生成元修正: `tools/generate_region_pages_r24.py`（対応科目の文）

---

# 第59弾: 東大・京大・早慶・MARCH・関関同立「塾」SEO集中強化

日付: 2026-12-02。**ローカル完結・pushなし。**

依頼（`handoffs/🚀-第59弾-東大-京大-早慶-march-関関同立-塾-seo集中強化-ローカ/plan.md`）:
「最低でもMARCH関連、早慶関連、東大関連、京大関連、関関同立関連で塾を検索したとき1位付近に出るように」
という本人の指示に対し、5大学群の「〇〇 塾」受け皿を厚くする。

## 1. 新設したページ（11本・本文合計56,075字・FAQ 66問）

| ページ | 本文 | FAQ | リンク |
| --- | --- | --- | --- |
| `/specialty/kankandoritsu-juku/`（関関同立の塾・ピラー） | 5,720字 | 6 | 14 |
| `/specialty/kyodai-juku/`（京大の塾） | 5,326字 | 6 | 12 |
| `/school/doshisha-eigo/` | 5,115字 | 6 | 12 |
| `/school/ritsumeikan-eigo/` | 5,113字 | 6 | 12 |
| `/school/kwansei-gakuin-eigo/` | 5,190字 | 6 | 12 |
| `/school/kansai-eigo/` | 5,118字 | 6 | 12 |
| `/suisen/doshisha/` | 5,131字 | 6 | 12 |
| `/suisen/ritsumeikan/` | 4,804字 | 6 | 12 |
| `/suisen/kwansei-gakuin/` | 4,809字 | 6 | 12 |
| `/suisen/kansai/` | 4,942字 | 6 | 12 |
| `/suisen/kyodai/`（京都大学の特色入試） | 4,807字 | 6 | 12 |

各ページ6節＋Answer Island（各節のH2直下40〜60字）＋FAQ 6問（JSON-LDと同一配列から生成）＋まとめ＋著者＋LINE導線（`line-cta-s48.js/.css`）＋パンくず。

## 2. 5大学群の看板ページの点検・強化（49か所のAnswer Island）

| ページ | Island | 加えたこと |
| --- | --- | --- |
| `/todai-juku/` | 7 | title「東大受験の塾」・description・H1を「塾」の検索意図に合わせ、FAQを1問追加 |
| `/specialty/sokei-juku/` | 15 | Island＋「早慶対策の塾は、どこで選べばよいですか？」を追加 |
| `/specialty/march-juku/` | 8 | Island＋「MARCH受験の塾は…」を追加 |
| `/specialty/kyodai/` | 7 | Island＋「京大の塾は、高3の秋からでも…」を追加、`/suisen/kyodai/` への導線 |
| `/specialty/kankandoritsu/` | 12 | title・descriptionに「黒田塾」「塾」を追加、Island＋「関関同立の塾は、4大学をまとめて…」を追加 |

- CTA・FAQ見出し・まとめ・記事一覧・出典は「答えを書く節ではない」ため対象外（`tools/s59_audit.py` の `ISLAND_SKIP`）。
- `/todai-juku/` の FAQPage は本文と1問目の順序が入れ替わっていた（第58弾以前からのずれ）ため、画面の順に合わせた。

## 3. 棲み分け（カニバリ対策）

- 「配点・日程・出題傾向」は既存の `/specialty/kankandoritsu/`・`/specialty/{doshisha,ritsumeikan,kwansei-gakuin,kansai}`・`/specialty/kyodai/` が持ち、新ページは「塾に何を頼むか・費用・併用」に限定。
- `/specialty/kankandoritsu/` の title は「専門対策」を残したまま「｜黒田塾」を足し、`/specialty/kankandoritsu-juku/` が「関関同立の塾」を取る形にした（同一クエリの二重取りを避ける）。
- `/school/*-eigo/` は「時間配分・基準点・資格利用」、`/suisen/*` は「方式名・出願時期・選考要素・書類」に軸足を置いた。

## 4. 数値の線引き

2027年度（令和9年度）の各大学の入試要項・入試ガイドで確認できる範囲だけを使用:
同志社＝全学部（文系2/5・理系2/4）・学部個別2/6〜10、英語200点100分、国語・選択各150点、法学部・経済学部は英語80点基準（79点以下は不合格）、選択科目は偏差値換算、出願12/21〜1/7、AOは商学部フレックス複合コース10名で9/1〜7出願・2次10/24・発表11/5。
立命館＝全学統一文系320点（英語120点80分）・学部個別配点370点・IR方式・共テ換算、基準点なし、総募集8,194名の約40%が一般選抜以外。
関西学院＝全学部550点、学部個別600点（傾斜配点型は英語200〜300点）、英数日程、併願減額、共テ資格利用3教科型。
関西大学＝全学日程1 450点（英語200点90分）・全学日程2 各150点、2教科型の加点30/15/0、発表2/16・入学金2/24。
京都大学＝前期日程のみ、2026年度配点（文学部250/500、法学部285/600 ほか）、特色入試は全学部・学科で書類＋共通テスト＋考査。
合格最低点・偏差値・他塾の相場・架空の実績は書いていない。各ページに大学公式リンクと「合格を保証するものではありません」。

## 5. 導線

`/school/`（関関同立の英語4本）・`/suisen/`（関関同立＋京大の5本）・`/specialty/`（5大学群の塾）・`/daigaku-juken/`（5大学群の塾）・`/university-exam/`（大学群ごとの塾の選び方）に加え、`/specialty/kyodai/` から `/suisen/kyodai/` へ文脈リンク。孤立ページ0。

## 6. 検査

- `build.py --check` PASS（sitemap **479→490URL**・HTML 491ページ・`.md` 490本・feed **297件**）
- `seo_aio_meo_audit` **82/82 PASS（WARN 0・FAIL 0）**
- `seo_deep_audit_r32` 59 PASS / 3 WARN / 0 FAIL（#104・#108・#110 は既存WARN）
- `s58_audit` FAIL 0（`/suisen/` の新しい節にもIslandを置いた）
- `s59_audit` FAIL 0（看板49か所＋新11ページ66か所のIsland、FAQ件数とJSON-LD一致、本文量）

## 7. 追加・変更したファイル

- 新規: `tools/s59_common.py`・`s59_pages_a.py`・`s59_pages_b.py`・`s59_pages_c.py`・`s59_generate.py`・`s59_audit.py`
- `build.py`: `SCHOOL_PATHS`（11→15）・`SUISEN_PATHS`（11→16）・llms/llms-full の節名（10大学→15大学）・`facts.json` の `schoolSuisen` に5大学（doshisha/ritsumeikan/kwansei/kansai/kyodai）と `univPages`（11→16）
- 再生成で更新: `public/sitemap.xml`・`llms.txt`・`llms-full.txt`・`facts.json`・`feed.xml`・各ページの `index.md`

## 8. 申し送り

- 再実行は `python3 tools/s59_generate.py`（冪等）→ `python3 build.py` → `python3 tools/s59_audit.py`。
- 関関同立の推薦ページは、立命館の方式名と関西学院の出願時期が要項の公開範囲で確認しきれていないため、方式名は「総合型選抜・学校推薦型選抜」の粒度で書き、要項確認を明記している。2027年度要項の詳細が手に入れば追記できる。
- Answer Island は第58弾と同じ `<p class="s58-island">` で、共通CSSは未定義（本文と同じ見た目）。デザインを当てる場合は、ハッシュ付きCSSではなく新規の非ハッシュCSSを1本足すのが安全。
