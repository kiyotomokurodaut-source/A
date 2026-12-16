# 公開（push）前チェックリスト

対象：`repos/A`（https://kurodaschool.jp/）。**この手順は黒田さんの明示の承認があるときだけ実行します。**
2026-12-04時点、ローカル `main` は `origin/main` より先行（第25〜61弾）し、`origin/main` 側にも
ローカルにないページがあります。**merge せずに push すると、origin側のページが消えます。**

## 0. 承認

- [ ] 黒田さんから「公開してよい」と明示の返事がある（日付と発言を控える）
- [ ] Netlifyのクレジット残量を確認（1回のデプロイで消費する。Pro 3,000クレジット）

## 1. 差分の確認

```sh
cd repos/A
git status                       # 未コミットが無いこと
git fetch origin
git rev-list --left-right --count origin/main...main   # behind / ahead
git diff --stat origin/main...main | tail -1
```

- [ ] behind のコミット（Museの変更）を取り込む方針を決めた
- [ ] `git merge origin/main` 後に、**origin側のページが消えていない**ことを確認
      （`git diff --diff-filter=D --name-only origin/main...HEAD` が空）
- [ ] `/plan` → `/pricing/` のような301が、実在ページを潰していない
      （`public/_redirects` の各行の行き先が `public/` に存在する）
- [ ] `python3 build.py --check` が `SEO checks passed`（2026-12-08時点で 695 URL・696ページ）
- [ ] 第69弾の冪等スクリプトが「未適用 0」：`s69_online_pillar --check`・`s69_contact_crawl --check`・`s69_dup_pairs --check`・`s69_terms_depth --check`・`s69_terms_links --check`
- [ ] 第70弾の冪等スクリプトが「未適用 0」：`s70_serp_polish --check`（題名・説明文を d122_online_juku など生成元が書き戻すため、**d122 より後**に実行する）
- [ ] 第74弾の冪等スクリプトが「未適用 0」：`s74_strengths --check`（d122・s70・s71・s73 の後に実行）
- [ ] `python3 tools/seo_guard_r17.py` errors 0
- [ ] `python3 tools/validate_release_r23.py` PASS
- [ ] `python3 tools/seo_aio_meo_audit.py` FAIL 0
- [ ] `python3 tools/s58_audit.py` / `tools/s59_audit.py` PASS
- [ ] `python3 tools/s61_editorial.py --check` と `tools/s61_pages.py --check` が未適用 0

## 2. 公開

```sh
git push origin main
```

- [ ] push は1回にまとめる（Netlifyのクレジット節約）
- [ ] 反映後、代表URL 10本が HTTP 200（`curl -sI`）
- [ ] `https://kurodaschool.jp/sitemap.xml` のURL数が、ローカルの `public/sitemap.xml` と一致
- [ ] 変更したURLを `python3 tools/indexnow_submit.py --submit`
- [ ] GSCのURL検査で、新規・変更ページの「登録済み」を確認（数日後）
- [ ] 1週間後、`line_click` と表示回数を確認（`docs/seo-monthly-review-playbook.md`）

## 3. 戻すとき

`coordination/ROLLBACK_SEO.md` の手順（revert）を使う。Museのコミットを巻き込まないこと。
