# 手順2：非指名キーワードの実測と、狙い語の整理（2026-12-04）

Google公式の「SEO 5手順」のうち、**手順2（4テーマ×非指名キーワードの実測収集）**の記録です。
店名（黒田塾）が入らない検索語を実際のサジェストから集め、既存490ページと `seo-keyword-ledger-all.md`（354語）に照合して、
「どのページで、どの語を主役にするか」を決めました。

- 実測データ: `coordination/seo-suggest-2026-12-04.json`
- 台帳（既存）: `coordination/seo-keyword-ledger-all.md` / `seo-keyword-ledger-data.json`
- 取得方法: `https://suggestqueries.google.com/complete/search?client=firefox&hl=ja&gl=jp&q=<語>` を65シードで取得（2026-12-04）。ブランド名を含む語は除外。

## 1. 集計

| 項目 | 数 |
| --- | --- |
| シード語（4テーマ） | 65 |
| 重複を除いた非指名の検索語 | 527 |
| 台帳354語と重なる語 | 19 |
| 台帳にない語（今回の実測で新たに分かった語） | 508 |

既存490ページ（title・H1・H2・本文）への照合結果:

| 状態 | 数 | 意味 |
| --- | --- | --- |
| title で受けている | 88 | ページの主題として狙えている |
| H1/H2 で受けている | 32 | 見出しでは受けている（タイトルは別の語） |
| 本文に語があるだけ | 405 | 本文中に触れているが、見出し・タイトルの主役になっていない |
| どこにもない | 2 | ノイズ（「オンライン塾バイト やめとけ」等） |

**読み方**：527語のうち4分の3は「本文に一言ある」状態です。Googleは見出しとタイトルから主題を判断するため、
本文だけの405語は順位の対象になりにくい。「本文のみ」を「H2で受ける」に変えるのが、新規ページを増やすより先に効きます。

**台帳との関係**：11/29に本人から届いた354語は「依頼文の語」で、実際のサジェストとは語形が違いました（重複19語）。
台帳は残しつつ、実際の検索語形（「〜 いつから」「〜 費用 相場」「〜 塾なし 割合」）をH2に置く必要があります。

## 2. テーマ別の実測と受け皿

### テーマ1：大学受験・志望校別の塾選び（シード19本）

実測で最も多かったのは、**「塾なし」系**です。東大・京大・早慶・MARCH・関関同立・医学部・共通テスト・浪人すべてに
「塾なし」「塾なし 割合」「塾なし合格」が付きます。ところが大学受験用の「塾なし」ページはなく、
照合先は中学受験用の `/chugaku-juken/juku-nashi/` に落ちています。

| 実測語（サジェストのまま） | いまの受け皿 | 状態 | 次の一手 |
| --- | --- | --- | --- |
| 東大 塾なし／東大 塾なし 割合／東大 塾なし合格／塾なし 東大 勉強法／塾なし 東大 参考書 | `/todai-juku/`（本文） | 本文のみ | 新規 `/daigaku-juken/juku-nashi/` を最優先。東大・京大・早慶・MARCH・関関同立・医学部・共通テスト利用の7類型をH2で受ける |
| 京大 塾なし／京大 塾なし 割合 | 中学受験用ページ | 誤マッチ | 同上（新規ページから各大学の塾選びページへ内部リンク） |
| 早慶 塾なし／早慶 塾なし 割合／早稲田 塾なし | `/specialty/sokei-juku/`（本文） | 本文のみ | `/specialty/sokei-juku/` に H2「早慶を塾なしで目指す場合」 |
| march 塾なし／march 塾 割合 | `/specialty/march/`（本文） | 本文のみ | `/specialty/march-juku/` に H2 |
| 関関同立 塾なし／関関同立 塾なし 知恵袋 | `/specialty/kankandoritsu-juku/`（本文） | 本文のみ | 同ページに H2 |
| 医学部 塾なし | `/specialty/keio-igaku/` | 誤マッチ | `/specialty/igakubu-juku/` に H2 |
| 共通テスト 塾なし | `/study-guides/kyotsu-test-last-week/` | 本文のみ | 共テ直前ページか新規ページへ H2 |
| 高3 塾代／高3 塾代 平均／高3 塾代 相場／高校3年 塾代 平均 | `/study-guides/koukou-juku-hiyo/` ほか | 本文のみ・分散 | `/study-guides/koukou-juku-hiyo/` の title に「高3」、H2「高3の塾代の平均は、何に使うかで分ける」 |
| 浪人 塾代／浪人 塾 費用／浪人 塾 安い／浪人 塾なし | `/specialty/ronin/`・`/daigaku-juken/ronin/` | 本文のみ | `/daigaku-juken/ronin/` に H2「浪人の塾代の内訳」 |
| march 塾 おすすめ／早慶 塾 おすすめ／関関同立 塾 おすすめ／京大 塾 おすすめ／医学部 塾 おすすめ／浪人 塾 おすすめ | 各看板ページ（本文） | 本文のみ | 各ページに H2「おすすめの探し方（比較する5項目）」。**ランキングは作らない**（方針） |
| 大学受験 塾 いつから通う／大学受験 塾 いつから 中高一貫 | `/study-guides/juku-itsukara/` | 本文のみ | title に「いつから通う」 |
| 個別指導 大学受験 無理／個別指導 大学受験 安い／個別指導 大学受験 浪人 | `/daigaku-juken/kobetsu/` | 本文のみ | H2で3つに分けて回答 |
| 大学受験 塾 値段 比較／大学受験 塾 費用 比較 | `/hikaku/`・`/daigaku-juken/juku-hiyou/` | 本文のみ | 比較表のH2に「値段」の語を入れる |

### テーマ2：高校受験・中学受験（シード14本）

中学受験の「塾なし」は既に `/chugaku-juken/juku-nashi/` がtitleで受けています。不足は**費用の年数換算**と
**「個別指導だけ」「家庭教師だけ」**です。

| 実測語 | いまの受け皿 | 状態 | 次の一手 |
| --- | --- | --- | --- |
| 中学受験 塾なし 割合／無理／6年から／勉強法／教材 | `/chugaku-juken/juku-nashi/` | H2一部 | H2「塾なしで合格する割合は、公的統計では出ない」「6年生から塾なしに切り替える場合」を追加 |
| 中学受験 塾 費用 3年間／費用 相場／塾代 | `/study-guides/chugaku-juku-hiyo/` | 本文のみ | H2「3年間でいくらか（学年別の積み上げ）」 |
| 中学受験 個別指導だけ／家庭教師だけ／個別指導 おすすめ | `/subject/sansu/` 等に分散 | 誤マッチ | `/chugaku-juken/kobetsu/` に H2「個別指導だけ・家庭教師だけで進める場合」 |
| 小学6年 塾 費用／小学6年 塾代 | `/study-guides/koukou-juku-hiyo/`（高校受験用） | 誤マッチ | 中学受験の費用ページから内部リンクを張り、H2「小学6年の費用」 |
| 中学受験 塾 おすすめ | `/chugaku-juken/tsuiteikenai/` | 本文のみ | H2「塾を選ぶときに見る5項目」 |
| 高校受験 塾 おすすめ／高校受験 塾 必要／必要性 | `/study-guides/koukou-juku-hiyo/`・`/koko-juken/juku-itsukara/` | 本文のみ | `/koko-juken/juku-itsukara/` の H2 に「必要かどうか」 |
| 高校受験 塾なし 割合／スケジュール | `/koko-juken/iminasi/` | 見出し | 既存のままで可。H2「割合」だけ追記 |
| 中学受験 塾 辞める／6年 後半 塾 やめる | `/chugaku-juken/iminasi/`・`/study-guides/juku-yameru-timing/` | 本文のみ | `/chugaku-juken/yametai/` に統合し内部リンク |

### テーマ3：推薦・総合型・記述・過去問（シード15本）

「いつから」の語形が非常に多い領域です。赤本・過去問・小論文・面接・志望理由書のすべてに「いつから」が付きます。

| 実測語 | いまの受け皿 | 状態 | 次の一手 |
| --- | --- | --- | --- |
| 赤本 いつから／いつからやる／いつから買う／いつから発売／いつから解くべき | `/study-guides/akabon-kakomon-tsukaikata/` | 本文のみ | title に「赤本はいつから」、H2「発売日・買う時期・解き始める時期」 |
| 過去問 いつから 東大／京大／いつから解くべき／何年分 残す | `/study-guides/kakomon-start-timing/`・`/study-guides/todai-kakomon-review/` | 本文のみ | H2「大学別の開始時期（東大・京大・早慶）」 |
| 共通テスト 過去問 おすすめ／解説／追試／2025 | `/study-guides/kyotsu-kakomon/` | 本文のみ | H2「追試・解説の使い方」 |
| 小論文 書き方 横書き／テンプレート／ルール／例文 | `/study-guides/shoronbun-kakikata/` | 本文のみ | H2「原稿用紙の使い方（横書き・ひとマス空ける）」 |
| 小論文 対策 何から始める／いつから／対策してない | `/specialty/shoronbun/`・`/subject/shouronbun/` | 本文のみ | H2「何から始めるか（30日版）」 |
| 志望理由書 書き方 ひとマス空ける／ルール／例文 | `/study-guides/shibou-riyusho/` | 本文のみ | H2「原稿用紙のルール」 |
| 面接 対策 いつから／集団 面接／グループ 面接 | `/study-guides/mensetsu-taisaku/` | 本文のみ | H2「集団面接・グループ面接の違い」 |
| 総合型選抜 対策 いつから／対策してない／対策方法 | `/daigaku-juken/sogogata/` | 本文のみ | H2「対策の開始時期（高2の3月／高3の6月）」 |
| 推薦入試 対策 いつから／対策塾 | `/suisen/` 各大学 | 本文のみ | ハブ `/suisen/` に H2 |
| 指定校推薦 対策 いつから／小論文／面接 | `/study-guides/suisen-itsukara/`・`koubo-suisen-taisaku` | 見出し一部 | 内部リンクを「いつから」で揃える |

### テーマ4：オンライン個別指導・料金・学習計画（シード17本）

| 実測語 | いまの受け皿 | 状態 | 次の一手 |
| --- | --- | --- | --- |
| オンライン家庭教師 料金比較／オンライン塾 料金比較 | `/study-guides/private-tutoring-fees/`・`/study-guides/koukou-juken-online-juku/` | 本文のみ | H2「料金比較でそろえる5項目」 |
| 中学生 塾 料金 相場／小学生 塾 費用 相場／高校生 塾 費用 相場 | `/study-guides/juku-hiyo-souba/` | 本文のみ | H2「学年別の相場の読み方」 |
| オンライン 個別指導 小学生／中学生 | `/study-guides/junior-high-online-tutoring/` | 本文のみ | title に「小学生・中学生」 |
| 学習計画 立て方 小学生／中学生／高校生 | `/plan/` | 本文のみ | `/plan/` の H2 を学年別に分ける |
| 勉強 習慣化 方法／何日／できない | `/study-guides/benkyou-shuukan/` | 本文のみ（一部 `/subject/` に誤マッチ） | title に「習慣化」、内部リンクを1本化 |
| 塾 辞めたい 中1／中2／中3／高3／親 説得 | `/koko-juken/yametai/`・`/study-guides/juku-yametai-tsutaekata/` | 本文のみ | H2「学年別の伝え方」 |
| 塾 の 選び方 小学生／賢い 塾 の 選び方 | `/hikaku/erabikata-chugakusei/` | 本文のみ | title に「小学生」 |
| 模試 復習 いつ／しない／書き込み | `/study-guides/mock-exam-review/` | 本文のみ | H2「いつやるか（翌日・1週間後）」 |

## 3. 新規ページ候補（優先順）

1. **`/daigaku-juken/juku-nashi/`（大学受験を塾なしで進める）** — 実測15語以上。中学受験用しかない最大の穴。
   → **第62弾（2026-12-05）で新設済み。** 本文7,627字・H2 8節（下記の①〜⑦＋費用節）・比較表4本・FAQ 7問・AIOのQ&A 3問。
   外部からの文脈リンクは /chugaku-juken/juku-nashi/・/todai-juku/・/specialty/sokei-juku/・march-juku・kankandoritsu-juku・igakubu-juku・
   /daigaku-juken/ronin/・/juku/・/study-guides/dokugaku-susumekata/ に設置。
   H2案：①塾なしで合格する人の割合は公的統計では分からない（分かること・分からないこと）／②塾なしで足りなくなるのは「判断」と「添削」／
   ③東大・京大は塾なしで届くか／④早慶・MARCH・関関同立は併願の設計が要る／⑤医学部は理科の分担を決める／
   ⑥共通テスト利用なら塾なしでも足りる場合／⑦独学の限界を確かめる3つの記録。
   既存の `/todai-juku/`・`/specialty/*-juku/`・`/juku/` から内部リンク。
2. **`/study-guides/kou3-jukudai/`（高3の塾代）** — 平均・相場・高い・いつまで。
   公的統計（文部科学省「子供の学習費調査」）と公開料金だけで書き、他塾の相場は書かない。
3. **`/chugaku-juken/kobetsu-dake/`（中学受験を個別指導だけで進める）** — 「個別指導だけ」「家庭教師だけ」「家庭教師マッチング」。
4. **`/study-guides/akabon-itsukara/`（赤本はいつから）** — 発売日・買う時期・解く時期・私立/国公立の差。
   ※既存 `/study-guides/akabon-kakomon-tsukaikata/` の H2 追記で足りるなら新設しない（重複を避ける）。

## 4. 第61弾で実施したこと（手順3の一部）

- `/study-guides/kyotsu-english-time/`（GSCで表示22・クリック0・平均25位のページ）
  - title：`共テ英語の時間配分｜80分の使い方と時間が足りない原因｜黒田塾`
    → `共通テスト英語の時間配分｜80分の目安と足りない原因｜黒田塾`（実測語「共通テスト 英語 時間配分」「時間配分 目安」に一致）
  - H1：`共通テスト英語で時間が足りないとき：80分の配分を先に決め、止まる作業を分ける`
  - description：大問別の目標時刻・「余る・おかしい」の語を残して90字に圧縮
- 5大学群の看板ページ（`/todai-juku/`・`/specialty/sokei-juku/`・`/specialty/march-juku/`・`/specialty/kyodai/`・`/specialty/kankandoritsu/`）と上記ガイドに、
  一次情報ブロック「黒田塾の指導現場で、よく出るつまずき」を1か所ずつ追加（`tools/s61_pages.py`、冪等）。
  合格実績・他塾の相場・数値の主張は入れていません。

## 5. 書かないこと（既存方針の再確認）

- 塾・予備校のランキング、偏差値、他塾の未確認の相場。「おすすめ」は**選び方の基準**で受ける。
- 「塾なしで合格する割合」のような数値は、公的統計で確認できない場合は数値を書かず、「確認できない」と明記したうえで判断基準を示す。
- 合格実績・口コミ・体験談の創作。

## 6. 再取得の手順

```bash
for q in "東大 塾" "中学受験 塾" "小論文 対策" "オンライン家庭教師"; do
  curl -s "https://suggestqueries.google.com/complete/search?client=firefox&hl=ja&gl=jp&q=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$q")"
done
```

月次点検（`docs/seo-monthly-review-playbook.md`）で、この527語のうち上位50語の掲載状況を四半期ごとに見直します。
