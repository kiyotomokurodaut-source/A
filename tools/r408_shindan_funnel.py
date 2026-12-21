#!/usr/bin/env python3
"""r408: add 簡易AI診断 (/shindan/) funnel section to pages lacking a /shindan/ link.

Excludes legal/privacy/ai-training/eitango/search and brand/trust pages where a
diagnosis CTA is not the page's job. Idempotent via the r408-shindan marker.
Amounts are not duplicated; pricing is linked to /pricing/ only.
"""
import pathlib, re, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXCLUDE_PREFIXES = (
    "public/legal/", "public/privacy/", "public/eitango/",
    "public/ai-training/", "public/business/", "public/search/",
    "public/naming/", "public/press/", "public/referral/", "public/review/",
    "public/materials/terms/", "public/site-map/",
)
EXCLUDE_FILES = {"public/404.html"}

def clean(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return html.unescape(re.sub(r"\s+", " ", s)).strip()

changed = []
for p in sorted((ROOT / "public").rglob("index.html")):
    rel = str(p.relative_to(ROOT))
    if rel in EXCLUDE_FILES or rel.startswith(EXCLUDE_PREFIXES):
        continue
    t = p.read_text(errors="ignore")
    if "/shindan/" in t or "r408-shindan" in t:
        continue
    if "</main>" not in t:
        continue
    h1 = clean((re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S) or [None, ""])[1])
    topic = h1 if h1 else "このページのテーマ"
    block = (
        '<!-- r408-shindan --><section class="r408-shindan-funnel">'
        f'<h2>まず簡易AI診断で現在地を確認する（{html.escape(topic)}）</h2>'
        '<p>志望校と今のつまずきが分かれば、次にやることは絞れます。黒田塾の簡易AI診断は、学年・志望校レベル・困っている教科・1日の学習時間から、今の進め方の弱点と優先順位をその場で整理する無料の診断です。結果を見てから、必要なら公式LINEの無料相談で代表・黒田清友（東京大学教育学部卒）が答案と計画を直接確認します。</p>'
        '<p>相談だけでも歓迎です。無理な勧誘はしないため、診断結果だけを持ち帰っても構いません。返信は原則24時間以内です。料金は診断では発生せず、継続受講を検討する場合のみ<a href="/pricing/">料金・プラン</a>で確認できます。</p>'
        '<p><a class="btn btn-dark" href="/shindan/">簡易AI診断を受ける（無料）</a> '
        '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">公式LINEで無料相談を申し込む</a></p>'
        '</section>'
    )
    t = t.replace("</main>", block + "</main>", 1)
    p.write_text(t)
    changed.append(rel)

print(f"changed {len(changed)}")
for c in changed[:10]:
    print(c)
