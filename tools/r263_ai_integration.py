#!/usr/bin/env python3
"""r263: AI講習ブランチ unpublished-ai-consulting-20261129 の
/business/ai-training/（法人向けAI導入支援）を現行構造へ再統合する。

ブランチ側ページは 2026-11-29 時点のテンプレートで作られているため、
現行ページ（/ai-training/）のヘッダー・フッターへ差し替え、sameAs を
現行値に合わせ、公開日を保持したまま更新日を 2026-12-14 にする。
あわせて:
- public/_redirects の /business/ai-training/ → /ai-training/ 転送2行を削除
  （実ページができたため。build チェックの shadowing 解消）
- トップページに FOR BUSINESS 節、講師紹介に ai-support 節を追加（ブランチ差分と同内容）
- /ai-training/ と /business/ai-training/ の相互リンク（研修と導入支援の区別）
料金は ai-consulting 正本（plan-2026-11-29）と一致することを確認済み:
スタートパック49,800円／追加制作29,800円〜／月額チャット19,800円／Zoom講習29,800円〜（税込）。
いずれも冪等。
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
BIZ = PUB / "business/ai-training/index.html"
DONOR = PUB / "ai-training/index.html"


def must_replace(text, old, new, count_min=1, label=""):
    c = text.count(old)
    assert c >= count_min, f"{label}: not found ({c}): {old[:70]}"
    print(f"  replaced x{c}: {label or old[:50]}")
    return text.replace(old, new)


biz = BIZ.read_text(encoding="utf-8")
donor = DONOR.read_text(encoding="utf-8")

# --- 1. header / footer を現行 chrome に差し替え ---
def block(html, tag):
    m = re.search(rf"<{tag}\b.*?</{tag}>", html, re.S)
    assert m, f"no <{tag}> block"
    return m.group(0)

new_header = block(donor, "header").replace("topic=ai-training", "topic=business-ai-training")
new_footer = block(donor, "footer").replace("topic=ai-training", "topic=business-ai-training")
biz = re.sub(r"<header\b.*?</header>", lambda _: new_header, biz, count=1, flags=re.S)
biz = re.sub(r"<footer\b.*?</footer>", lambda _: new_footer, biz, count=1, flags=re.S)
print("header/footer transplanted from /ai-training/")

# --- 2. sameAs を現行値へ ---
cur_sameas = re.search(r'"sameAs":\s*(\[[^\]]*\])', donor).group(1)
biz, n = re.subn(r'"sameAs":\s*\[[^\]]*\]', lambda _: '"sameAs": ' + cur_sameas, biz, count=1)
assert n == 1, "sameAs not replaced"
print("sameAs updated")

# --- 3. 日付：公開日は保持、更新日・last-modified を 2026-12-14 へ ---
biz = must_replace(biz, '"dateModified": "2026-11-29"', '"dateModified": "2026-12-14"', 1, "dateModified")
biz = must_replace(biz, 'content="2026-11-29" name="last-modified"', 'content="2026-12-14" name="last-modified"', 1, "last-modified")

# --- 4. /ai-training/ への相互リンク（研修との区別）を FAQ の前に追加 ---
cross = ('<h2>研修形式をご希望の場合</h2><p>このページの導入支援は、部門別のプロンプト集と手順書を制作して納品する形です。'
         '講師が登壇する研修形式（90分の入門から定着シリーズまで）をご希望の場合は、'
         '<a href="/ai-training/">法人向けAI研修</a>のページをご覧ください。</p>\n')
anchor = "<h2>AI導入支援についてよくある質問</h2>"
assert anchor in biz and cross not in biz
biz = biz.replace(anchor, cross + anchor, 1)
print("cross-link to /ai-training/ added")

BIZ.write_text(biz, encoding="utf-8")

# --- 5. /ai-training/ 側へ相互リンク ---
ai = donor
cross2 = ('<h2>制作から始める導入支援をご希望の場合</h2><p>研修ではなく、業務の棚卸しから部門別のプロンプト集と手順書の制作・納品で始める場合は、'
          '<a href="/business/ai-training/">法人向けAI導入支援</a>のページをご覧ください。入口は無料のAI活用診断です。</p>\n')
anchor2 = "<h2>法人研修についてよくある質問</h2>"
assert anchor2 in ai and cross2 not in ai
ai = ai.replace(anchor2, cross2 + anchor2, 1)
DONOR.write_text(ai, encoding="utf-8")
print("cross-link to /business/ai-training/ added on /ai-training/")

# --- 6. _redirects の shadowing 2行を削除 ---
red_path = PUB / "_redirects"
red = red_path.read_text(encoding="utf-8")
for line in ["/business/ai-training/         /ai-training/            301\n",
             "/business/ai-training          /ai-training/            301\n"]:
    assert line in red, f"redirect line not found: {line!r}"
    red = red.replace(line, "")
red_path.write_text(red, encoding="utf-8")
print("redirect lines removed")

# --- 7. トップページに FOR BUSINESS 節（ブランチ差分と同内容） ---
idx_path = PUB / "index.html"
idx = idx_path.read_text(encoding="utf-8")
section = ('<section class="section wrap" id="business-ai"><div class="section-intro"><p class="eyebrow">FOR BUSINESS</p>'
           '<h2>法人の方へ：生成AIの導入支援も行っています</h2><p>黒田塾の本業は受験指導です。あわせて、代表が教材制作で培ったAI活用の手順化の技術で、'
           '社内にAIに詳しい担当者がいない企業・部門向けに、部門別プロンプト集と手順書の制作も承っています。入口は無料のAI活用診断です。</p></div>'
           '<p class="ks-more"><a class="text-link" href="/business/ai-training/">法人向けAI導入支援の詳細 →</a></p></section>\n')
marker = "<!-- r27:cro-mid:start -->"
assert marker in idx and 'id="business-ai"' not in idx
idx = idx.replace(marker, section + marker, 1)
idx_path.write_text(idx, encoding="utf-8")
print("index.html: business-ai section added")

# --- 8. 講師紹介に ai-support 節（ブランチ差分と同内容） ---
about_path = PUB / "about/index.html"
about = about_path.read_text(encoding="utf-8")
sec = ('<section id="ai-support"><h2>AI教材の制作と、法人向けの導入支援</h2><p>黒田清友は、生成AIを使って19科目分の教材を一人で制作してきました。'
       'その「業務を手順に落とす」技術は、受験指導の外でも使っています。社内にAIに詳しい担当者がいない企業・部門を対象に、無料のAI活用診断を入口として、'
       '部門別プロンプト集と手順書の制作、導入後のチャットサポートを提供しています。提供はオンラインで、文書とチャットで完結します。'
       '詳細は<a href="/business/ai-training/">法人向けAI導入支援</a>のページをご覧ください。</p></section>')
anchor3 = '<section id="naming">'
assert anchor3 in about and 'id="ai-support"' not in about
about = about.replace(anchor3, sec + anchor3, 1)
about_path.write_text(about, encoding="utf-8")
print("about/index.html: ai-support section added")
print("r263 AI integration done")
