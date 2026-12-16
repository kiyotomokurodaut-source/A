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
