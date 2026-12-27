# 黒田塾 SEO / MEO / AIO 一括適用パッケージ（Step 1〜27・ゼロ円仕様書準拠版）

## 使い方（1コマンドで適用＋検証）
リポジトリ直下に展開し、以下を実行してください（すべて冪等スクリプトのため2回実行しても安全です）。

```bash
bash apply_and_check.sh
git status
git add -A && git commit -m "SEO/MEO/AIO Step 1-27 一括反映" && git push origin main
```

## 同梱ドキュメント
- `CANNIBALIZATION_301_CANDIDATES.md` — 同一スラッグ重複154グループの自動抽出リスト（GSC照合後に301判断）
- `ZERO_YEN_EXTERNAL_KIT.md` — 無料掲載6サイト申請文・3行被リンク営業メール・無料PR案・安全発信ルール
- `MEO_AIO_EXTERNAL_KIT.md` — Googleビジネスプロフィール（SAB）設定＆外部サイト旧料金修正依頼メール
