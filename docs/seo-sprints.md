# SEOスプリントの記録（リポジトリ内）

第46弾〜第73弾の履歴は knowledge の `memory/topics/kurodaschool-site/docs/seo-sprints.md`、公開手順は `docs/push-checklist.md` と knowledge の `push-playbook.md` を参照。直近のスプリントは `coordination/status-seo.md` に詳しい記録があります。

## 第74弾（2026-12-16・ローカル実装のみ・未push）

- **目的**: 本人から公式解禁された強み・事実を AIO（facts.json・llms.txt・llms-full.txt・JSON-LD）と SEO（主要ページの title/description/H1/H2/本文・FAQ・内部リンク）へ織り込む。
  - 指導実績50人以上／合格実績=東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部など（合格保証の注記は維持）
  - 東京大学文科二類入学・東京大学教育学部卒業（2026年3月）
  - 黒田式メソッド=基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド
  - 不登校からの大学進学、学び直し・社会人の学び直し英語、個人塾ならではの柔軟対応、オンライン個別・オンライン集団・都内対面（応相談）
- **主な変更**:
  - `build.py`: `TRACK_RECORD`・`facts_qa()`（+6問、計269問）・`facts_payload()`（`kurodaMethod`・`supportNeeds`・`strengths`・founder更新）・`write_llms()`・`write_llms_full()`。
  - `tools/site_entity_r24.py`: `EducationalOrganization` / `Person` の description・knowsAbout・audience を更新（`entity_speakable_r26.py` で全732ページへ同期）。
  - `tools/s74_strengths.py`（冪等・`--check`）: 13ページのメタデータ更新、10ページに強みセクション、7ページにFAQ（画面＋FAQPage JSON-LD）、`/eitango/` のCSS外部化・パンくず・CRO・本文、`/business/ai-training/` と `/study-guides/koukou-juken-chokuzen/` のCRO、弱い被リンク補強（20ガイド＋eitango/roadmap）、未使用CSS・更新日・パンくずJSON-LDの修正。
  - `tools/guides_itemlist_r31.py`: 246本に更新し説明文を60字に短縮（`/study-guides/` 232KB）。
  - 資産指紋の不一致2件を正しいハッシュ名へ改名（`tools/r17_assets.json`・`public/_headers` 更新）。
  - 依存チェックの同期: `d122_online_juku.py`・`s70_serp_polish.py`・`s71_serp.py`・`s73_formats.py`・`s69_dup_pairs.py`。
- **検査**: `build.py --check` SEO checks passed（732 URL・733ページ・732 MD・feed 458・Q&A 269）／`seo_aio_meo_audit` **PASS 82・WARN 0・FAIL 0**／`seo_deep_audit_r32` **PASS 57・WARN 5・FAIL 0**（残WARN: #104 CSS重量2・#106 eitangoインラインJS・#110 モバイル重量3・#121 題名幅18・#123 H1不一致19）／`seo_guard_r17` errors 0／`validate_release_r23` PASS（733ページ）／各 `--check` は未適用0。
- **状態**: ローカル `main` にコミット。**push は未実施**（本人の承認待ち）。

## 第74弾の統合メモ（2026-12-16）

- `git fetch origin` で origin/main が `2df85163`（r268・r271）まで2コミット先行していることを確認。r268 はトップの個人塾訴求（ヒーローコピー・hero-facts・個人塾比較節）、r271 は pricing / for-parents / contact / about の個人塾追記と build.py の AIO（「大手より、親身に寄り添う個人塾」・メディア実績）を追加。
- origin を正としてマージし、競合（build.py・public/index.html・for-parents/index.html・facts.json・llms.txt・index.md）は origin の新文面を残したうえで s74 を再適用して解消した（個人塾訴求・メディア実績と第74弾の強み・監査修正が共存）。
- 統合後の監査: `seo_aio_meo_audit` PASS 82/WARN 0/FAIL 0、`seo_deep_audit_r32` PASS 56/WARN 6/FAIL 0（origin のトップ追加CSSで #105 が1件増）、`seo_guard_r17` errors 0、`validate_release_r23` PASS。

## 第75弾（2026-12-16・夜通し・ローカルのみ）— SEO/AIO 13施策

本人の「夜を通してSEOとAIOをさらに強化する施策を10個以上考え、実行すること。黒田塾の。地道にやってください。他の塾がトップにいるのは我慢ならん」を受けた回。実装は `tools/s75_overnight.py`（冪等・`--check` で未適用0）。

1. **題名の表示幅の是正（deep #121）**: 66超だった18ページを短縮（例 `/study-guides/kyotsu-mark-sheet/` 80→56、`/study-guides/nagoya-border/` 72→62、`/materials/roadmap/` 73→57、`/hattatsu/` 68→60）。検索語（「ボーダーは何割か」「とりあえず塾」等）は残した。
2. **H1 と題名の主題語の一致（deep #123）**: 19ページのH1に題名の主題語を入れた（`/area/`「大学受験のオンライン塾、黒田塾の対応エリアは…」、`/specialty/*`「〇〇に強い黒田塾の…」など）。`<br/>` を含むH1はタグを外して文字で照合。
3. **トップのインラインCSSの外部化（deep #105）**: 3ブロック・6.4KB → `/assets/top-r75-0bde167c8d64.css`。
4. **`/eitango/` のインラインJSの外部化（deep #106）**: 20KB → `/assets/eitango-app-r75-1f6084ef5a4b.js`（defer）。
5. **`/contact/`・`/todai-juku/` のCSS軽量化（deep #104）**: growth-r21（5.4KB）のうち実際に使う規則だけの `/assets/r21-lite-r75-5a6a890576b5.css`（459B）に差し替え。参照CSS 72→62KB・68→58KB。
6. **モバイル重量（deep #110）**: `profile-300.webp`（16KB）と `kuroda-hero-320w.webp`（19KB）を生成してsrcsetに追加、`/` 233→135KB、`/about/` 271→153KB。
7. **`/study-guides/` の軽量化（deep #110）**: ItemList（246件）から説明文を外して name+url に（86→38KB）、一覧のCSSをそのページで使う規則だけに絞り（67→21KB）、151枚のカードの分類チップを `::before` のCSS描画に移して題名のブランド反復も除去。314→212KB。
8. **検索意図への直答節（6ページ）**: 「塾 オンライン」`/online-tutoring/`、「大学受験塾」`/daigaku-juken/`、「東大の塾」`/todai-juku/`、「MARCHの塾」`/specialty/march-juku/`、「不登校の塾」`/futoko/`、「社会人の英語学び直し」`/study-guides/otona-eigo-manabinaoshi/`。H2に検索語を置き、結論→3つの確認点→料金・相談へのリンクを本文の入口に置いた（`id="s75-intent"`）。
9. **クラスタ→主戦場の文脈リンク（48ページ）**: 中学受験・大学受験・高校受験の各下層ページの「関連ページ」に、分野別アンカーテキストで `/online-tutoring/` を追加（本文内リンクを持つページ 251→297）。
10. **47都道府県ページの独自節**: 設置区分別の大学数（データから算出）・志望校別に最初に確認する項目（大学ごとの確認メモ）・黒田式メソッドの使い方・受講形態（オンライン集団・都内対面＝応相談）を `id="s75-local"` に。同じ文面の繰り返しを減らすため、料金・受講形態の説明はこの節に集約した。
11. **用語集の同分野リンク（72ページ）**: 6クラスタ（推薦・総合型／一般選抜・出願／評定・調査書／面接・小論文／不登校・通信制／塾・学習）ごとに隣接する用語4本を「関連ページ」に追加。
12. **相談カードに「先に料金と受講形態を見る」導線（9ページ）**: LINE相談カードの下に `/pricing/#formats` への二次導線を置き、料金を見てから決める人の離脱を減らす。
13. **AIO・構造化データ**: `facts_qa` を 269→285問（塾の比較・選び方・東大/MARCH・不登校・社会人・受講形態・料金の細目）。`/contact/` に HowTo（無料相談の3ステップ・totalTime PT45M）。説明文の磨き上げ3ページ（`/specialty/march-juku/` の重複文を修正し「MARCH塾」を受け、`/daigaku-juken/`「大学受験塾」、`/futoko/`「不登校の子の塾」）。

**監査（Before → After)**: `seo_aio_meo_audit` 82/0/0 → **82 PASS・0 WARN・0 FAIL**（Q&A 285問）／`seo_deep_audit_r32` 56 PASS・6 WARN・0 FAIL → **62 PASS・0 WARN・0 FAIL**／`seo_guard_r17` errors 0／`validate_release_r23` 733ページ PASS／`build.py --check` SEO checks passed（732 URL・733ページ・732 MD・feed 458）。

**触っていないもの**: 料金（24,000/30,000/54,990/79,990/104,990円・1答案3,000円・60分12,000円）・合格実績の表記・`/legal/`・`/privacy/`・個人住所と電話（電話番号は既存の `tel:` 導線のみ）・Museが同日公開した見出し。

## 第76弾（2026-12-17・ローカル実装 → 1回push）— 都道府県固有化・ロングテール・AI検索(AIO)徹底強化

本人の「普通に検索、どんな検索、塾関連で検索かけても出てくるようにしてほしい。ChatGPTやGemini、Claudeなどで検索したときにも出てくるように」を受けた回。実装は `tools/s76_pref_unique.py`・`tools/s76_longtail.py`・`tools/s76_aio_schema.py`（すべて冪等・`--check` 対応）と `build.py` / `tools/site_entity_r24.py`。

1. **47都道府県ページの固有化（持ち越し課題）** — `s76_pref_unique.py`
   - 46都道府県の `<main>` を県別データ（課題・受験環境・大学一覧・アクセス・FAQ）から組み直し、共通テンプレート（対策カード・進め方の表・共通の料金節など約4,700字）を短い県別の文へ置換。固有の節は「課題」「受験環境」「主な大学（表＋1校ずつのメモ）」「地元校から難関大・医学部を狙うときの考え方」「黒田式メソッドの当てはめ」「オンライン受講」「FAQ4問」。FAQPage JSON-LD は画面の4問に同期。
   - 旧 `s64:pref` / `s65:pref` マーカーは保持し、`s75_overnight.py` の `prefecture_sections` は `s76:pref` マーカーでスキップするよう同期。
   - 類似度（47都道府県の main テキスト・difflib ratio、1,035組）: 平均 **0.809 → 0.463**、最大 **0.917 → 0.663**（46県のみ: 0.825→0.464、最大 0.917→0.657）。東京は既存の独自ページのまま（新46ページとの平均 0.18）。本文は1ページ約2,600〜3,200字を維持。
2. **ロングテール＆検索意図の直答＋FAQ** — `s76_longtail.py`（8ページに検索語を含むH2の直答節＋FAQ1問、FAQPage JSON-LD 同期）
   - 個別指導 オンライン → `/online-tutoring/`（モバイル重量215KB確保のため直答節のみ・FAQなし）
   - 浪人 オンライン塾 → `/specialty/ronin/`／中高一貫校 塾 → `/specialty/chukou-ikkan/`／推薦入試 塾 → `/suisen/`
   - 総合型選抜 塾 → `/specialty/sogogata/`／共通テストの対策を塾 → `/specialty/kyotsu-test/`
   - 英語 やり直し 社会人 塾 → `/study-guides/otona-eigo-manabinaoshi/`／中学受験 伴走 塾 → `/study-guides/chugaku-juku-follow/`
3. **AI検索（LLMO）強化** — `build.py` / `site_entity_r24.py` / `s76_aio_schema.py`
   - `robots.txt`: `AI_CRAWLERS` に `anthropic-ai`・`Claude-Web`・`GoogleOther`・`Amazonbot`・`DuckAssistBot`・`Bytespider`・`AI2Bot` を追加（26種）。GPTBot / OAI-SearchBot / ChatGPT-User / ClaudeBot / Claude-SearchBot / Claude-User / PerplexityBot / Perplexity-User / Google-Extended / Applebot-Extended 等は継続して明示許可。
   - `facts_qa` 285→**312問**（+27）。「おすすめのオンライン塾は？」「東大卒が教える個人塾は？」「不登校から大学受験できる塾は？」「社会人の英語学び直しに合う塾は？」「オンライン個別と集団の違いは？」ほか、自然な質問に結論・数値（月額24,000円〜104,990円・90分・45分・指導実績50人以上）・特徴（黒田式メソッド）で回答。
   - `llms.txt`（42.2KB→48.5KB、50KB未満）と `llms-full.txt`（584.9KB→603.2KB）の冒頭に「## AI検索の定番質問への回答（結論先出し）」15問（出典URLつき）を追加。
   - `EducationalOrganization` / `Person` の `knowsAbout` を拡充（高校受験・共通テスト対策・学校推薦型選抜・総合型選抜・浪人生の学習管理・オンライン塾・個別指導塾 等）し、`entity_speakable_r26.py` で全732ページへ同期（定義は1種のまま）。
   - `/pricing/` の Course 5件に `@id`・`inLanguage`・`url`・`teaches`・`coursePrerequisites`・`courseWorkload`（PT2H/PT6H/PT8H/PT14H/PT20H）を追加（料金・offers の値は既存のまま）。
- **監査**: `build.py --check` SEO checks passed（732 URL・733ページ・732 MD・feed 458・Q&A 312）／`seo_aio_meo_audit` **82 PASS・0 WARN・0 FAIL**／`seo_deep_audit_r32` **62 PASS・0 WARN・0 FAIL**／`seo_guard_r17` errors 0／`validate_release_r23` 733ページ PASS／既存の冪等 `--check`（s61〜s75・d122・r187 等）も未適用0。
- **触っていないもの**: 料金の金額、合格実績の表記、`/legal/`・`/privacy/`、住所・電話の扱い、Muse の見出し・記事。

## 第78弾（2026-12-17・1回push）— 共通テスト以外の記事14本とSEO・AIO・CTR・内部リンク・重量の5施策

本人の「塾関係でどんな検索をされても上位に出るように」「夜を通してSEOとAIOをさらに強化する施策を10個以上」を受けた回。第77弾が共通テスト16本だったため、今回は共通テスト以外の検索流入軸を14本追加した。実装は `tools/s78_guides.py`（記事生成・配線・一覧の軽量化）・`tools/s78_articles_a〜e.py`（記事データ）・`tools/s78_ctr.py`（CTR点検）・`build.py`（AIO）。

1. **記事の追加（14本）** — 中学受験国語の読解／中学受験算数の図形／中学の定期テスト／高校受験英語／高校受験数学／不登校からの高校受験／英検2級／英検準1級／東大国語／早慶英語／MARCH英語／偏差値50からの逆転／オンライン家庭教師の選び方／高2の冬休み。各記事は H2 5〜6節・各節の Answer Island（40〜60字）・表または箇条書き・FAQ4〜5問（FAQPage 同期）・Article/BreadcrumbList・45分無料相談の導線。数値は公表資料の範囲だけを使い、判断は「黒田塾の整理」と明記した。
2. **AIO** — `facts_qa` 336→**364問**（28問を追加）。`AI_ANSWERS`（llms.txt の定番質問）に9問を追加。`llms.txt` は件数の多い7節の説明を先頭18字に切って **47,214バイト**（50KB以内・全行に説明を残す）。`llms-full.txt` と `facts.json` は自動同期（Q&A 364問）。
3. **CTR** — 主要20ページ＋新規14ページの題名表示幅（≤66）・説明文（60〜130字）・H1の主題語一致・構造化データ（Article/FAQPage/BreadcrumbList）を `s78_ctr.py` で点検。`/pricing/`・`/about/`・`/hattatsu/`・`/study-coaching/` の説明文に「45分の無料相談」を追記（事実・料金は変更なし）。
4. **内部リンク** — 既存36ページから新規記事へ文脈リンク（`<!-- s78:xlink -->`）、主要4ハブ（`/junior-high-exam/`・`/university-exam/`・`/juku/`・`/for-parents/`）に新規ガイド節、新規14本からは各カテゴリのハブへリンク。Muse の r308 後に被リンクが5本未満になっていた既存4本（`kyotsu-tokuten-chousei` ほか）へ8ページから補強し、監査 #35・#75 を PASS に戻した。`/study-guides/` の一覧には題名リンクの節を追加（重量対策のためカードは増やさない）。sitemap 769 URL・feed 495。
5. **重量（Core Web Vitals）** — `/study-guides/` は14本の導線追加で220KBを超えるため、カード19件とリンク集48件の紹介文を最初の1文に短縮し、**216.6KB**へ（deep #110 を PASS に維持）。`/online-tutoring/` は新規ガイド節を置かず215KB台を維持。

**監査**: `build.py --check` SEO checks passed（769 URL・770ページ・769 MD・feed 495・Q&A 364）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 770ページ PASS／`s75_overnight`・`s76_*`・`s77_*`・`s78_guides` 未適用0。`public/` 内の4塾名は0件。

**触っていないもの**: 料金の金額・合格実績の表記・`/legal/`・`/privacy/`・住所と電話の扱い・Muse の見出しと r305/r307 の内容。

**既知のズレ（第78弾の前から）**: `tools/s70_serp_polish.py --check` と `tools/s74_strengths.py --check` は、Muse の r305〜r308 が `/online-tutoring/`・`/for-parents/` の説明文を書き換えたため「旧descriptionが見つからない」で未適用1〜2件を返す（HEAD 時点で同じ）。今回は新しい文面を正として触らず、監査本体（82観点・62観点）で確認した。

## 第79弾（2026-12-17・1回push）— 実測にもとづく「オンライン塾 × 大学」の勝負ページ組み直し・比較表の全数修復

本人の「黒田塾のSEOが弱すぎる。オンライン塾東大で検索しても全く出てこなかった。オンライン塾東大・オンライン塾早慶・オンライン塾マーチ、塾マーチどこがいい、あらゆる検索結果で上位に出るようにSEO・AIOを組み直して。強化できるのを実測して、強化できるまでやめないで」を受けた回。

### 1. 実測（2026-12-17 20:3x JST・Google 日本語・東京）
| 検索語 | 黒田塾の位置 | 1ページ目の主役 |
| --- | --- | --- |
| オンライン塾 東大 | **31位以下**（1〜3ページ目に無し） | 東大オンライン／トウコベ／東大コーチ／友の会／ベネッセ。AI概要が東大毎日塾・MeTULAB・トウコベ・東大先生・Ｚ会を列挙 |
| 東大 オンライン塾 | 11位以下（1ページ目に無し） | 上と同じ並び（Googleは語順を同一視） |
| オンライン塾 早慶 | **21位以下**（1〜2ページ目に無し） | K-PASS／ヒロアカ／かりよび／サクセスエッジ／NEOREC／河合塾 |
| オンライン塾 MARCH | 11位以下 | YDアカデミア／NEOREC／Studyコーデ／鬼管理MARCH塾／Strategia |
| MARCH 塾 どこがいい | **8位前後（1ページ目）＋AI概要が黒田塾を名指し引用** | ダイヤモンド教育ラボ／whiteacademy／塾選／知恵袋／アメ塾 |
| オンライン塾 おすすめ 大学受験 | 11位以下 | 塾選／ダイヤモンド／コエテコ／リセマム／アメ塾／ポラリス |
| site:kurodaschool.jp | 10ページ分（100件以上）が返る＝個別ページは索引済み | — |

原因は、**どのページも題名・H1が「◯◯に強い塾・黒田塾」型で、検索語の語順「オンライン塾 ＋ 大学名」が先頭に来ていないこと**。内部リンクは `/todai-juku/` 766本・`/specialty/sokei-juku/` 553本・`/specialty/march-juku/` 555本と十分あったが、アンカーは「東大対策の塾」「早慶対策の塾」で、検索語そのものは1本も無かった。

### 2. 比較表HTMLの破損を全数修復 — `tools/s79_tables.py`
`tools/ledger_r46_common.py` の `tbl()` が行セルを `"".join(cells)` で連結するだけで、`str` を `<td>` で包んでいなかったため、2列目・3列目が `<td>` の外に出て**明細セルが空の表**になっていた（`/specialty/march-juku/` の「MARCH5大学の一般選抜の型」ほか）。
- 壊れた表 **108表・415行・30ページ**を検出し、生成元（`tools/*.py` の `tbl(...)`）から行データをASTで取り出して `<tbody>` を組み直した（本文・見出し・JSON-LDは不変）。`--check` は残存0。
- `/specialty/igakubu-juku/` の「黒田塾で指導できる範囲」だけは生成後に理科の文面が書き換わっていて生成元と一致しないため、現在の文面から列を復元して直した（`MANUAL_ROWS`）。

### 3. 勝負ページの組み直し — `tools/s79_pillars.py`
1検索語につき1ページを決め、題名・説明文・H1・H2・直答・比較表・FAQ・構造化データを同じ語順に揃えた（URLは変えていない）。

| 検索語 | 勝負ページ | 題名 |
| --- | --- | --- |
| オンライン塾 東大／東大 オンライン塾 | `/todai-juku/` | オンライン塾で東大を目指す｜東大卒が答案と週次計画を見る｜黒田塾 |
| オンライン塾 早慶 | `/specialty/sokei-juku/` | オンライン塾で早慶を目指す｜早慶合格実績・東大卒が全回担当｜黒田塾 |
| オンライン塾 MARCH | `/specialty/march-juku/` | オンライン塾でMARCHを目指す｜5大学の配点で頼む範囲を決める｜黒田塾 |
| MARCH 塾 どこがいい | `/specialty/march/` | MARCH塾はどこがいい？併願5大学の配点で選ぶ｜黒田塾 |
| 大学受験のオンライン塾 おすすめ | `/daigaku-juken/` | 大学受験のオンライン塾｜おすすめの選び方と料金比較｜黒田塾 |
| 不登校 オンライン塾 | `/futoko/` | 不登校の子のオンライン塾｜自宅から学習を再開する支援｜黒田塾 |
| 社会人 英語 オンライン塾 | `/study-guides/otona-eigo-manabinaoshi/` | 社会人の英語学び直し｜オンライン塾で独学を組み直す｜黒田塾 |
| 東大・早慶・MARCH 総合 | `/` | 東大・早慶・MARCH対策のオンライン塾｜東大卒が全回担当｜黒田塾 |
| オンライン塾（総合） | `/online-tutoring/` | オンライン塾の選び方と料金｜東大卒が全回担当・全国対応｜黒田塾 |

- 各ページの H1 直後に `id="s79-query"` の節を新設：**直答（結論）→ 塾の型の比較表（集団・映像・対面個別・コーチング・黒田塾）→ どこがいいかを決める5つの確認点 → 向く人・向かない人 → 費用**。費用の H2 にも Island（40〜60字）を置き、s59 の Island 規約を満たす。
- FAQ を1問ずつ追加（画面 `details.answer-box` と FAQPage JSON-LD を**同じ位置**に入れ、s59 の順序照合に合わせた）。例：「オンライン塾で東大対策はできますか？」「MARCH塾はどこがいいですか？」「大学受験のオンライン塾はどこがいいですか？」
- 「MARCH塾」で共食いしていた `/specialty/march/` と `/specialty/march-juku/` は、前者を「MARCH塾はどこがいいか」（既存8位を守る）・後者を「オンライン塾でMARCH」に分けた。`/specialty/march-juku/` の「5大学の総点」の表は broken だったので §2 で修復済み。
- 内部リンク：`/specialty/` に「検索語から探す」表（アンカー＝検索語そのもの・9語）、`/`・`/online-tutoring/` に大学別ジャンプ（`s79-jump`）、大学群の下層 **84ページ**から勝負ページへ「オンライン塾 東大／早慶／MARCH」アンカーの文脈リンク（`s79-xlink`）。
- 重量：`/online-tutoring/` が大学別ジャンプで 220,000B を超えたため、`growth-r21`（5.4KB）のうち実際に使う3規則だけの `r21-lite-r75`（459B）へ差し替え、**215KB台**に戻した（deep #110 PASS）。

### 4. AIO — `build.py`
- `AI_ANSWERS`（llms.txt の定番質問）に6問：「オンライン塾 東大」で探すならどこがいい？／オンライン塾で早慶は目指せる？／オンライン塾でMARCHは目指せる？／MARCH塾はどこがいい？／大学受験のオンライン塾はどこがいい？ ほか。
- `facts_qa` 364→**374問**に10問追加（東大・早慶・MARCH・大学受験の各「どこがいいか」と「費用」）。
- `llms.txt` **49,413バイト**（50,000B上限内・残り約590B）、`llms-full.txt` 672KB、`facts.json` の `qa` 374問。
- エンティティ：トップの `EducationalOrganization` に `disambiguatingDescription`（417字・同名4事業の列挙）と `founder`（`#teacher`）が入っていることを確認（変更なし）。`llms.txt` の同名注記（5項）も確認。

### 5. 監査と公開
- `build.py --check` SEO checks passed（773 URL・774ページ・773 MD・feed 499・Q&A 374）／`seo_aio_meo_audit` **82 PASS・WARN 0・FAIL 0**／`seo_deep_audit_r32` **62 PASS・WARN 0・FAIL 0**／`s58_audit` PASS／`s59_audit` PASS／`seo_guard_r17` errors 0／`validate_release_r23` 774ページ PASS／`s79_tables --check` 残存0／`s79_pillars --check` 未適用0／`public/` の4塾名0件。

**触っていないもの**: 料金の金額・合格実績の表記・`/legal/`・`/privacy/`・住所と電話の扱い・Muse の見出しと記事・URL（773のまま）。

**追加修正（同一スプリント内・比較メディア調査の指摘）**: `facts.json` の `contact.consultation.length` が「30分」、`contact.entryPoints[2].name` も「30分の相談の流れ…」のまま残っていた（本文・`/pricing/`・`/contact/` は45分）。`build.py` の `facts_payload()` の2か所を「45分」に統一し、`facts.json`・`llms-full.txt`・`llms.txt` を再生成した。あわせて `30分` が残る箇所を全数確認し、残りは「週1回の30分面談」「スポット相談30分無料（60分の半枠）」など正しい用法のみであることを確かめた。
