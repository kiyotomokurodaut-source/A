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
