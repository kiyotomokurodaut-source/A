#!/usr/bin/env python3
"""r407: add page-specific citation block to pages lacking one (AIO + LINE funnel)."""
import pathlib, re, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXCLUDE = {"public/legal/index.html", "public/privacy/index.html",
           "public/eitango/index.html", "public/ai-training/index.html",
           "public/business/ai-training/index.html", "public/site-map/index.html",
           "public/404.html"}

def clean(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return html.unescape(re.sub(r"\s+", " ", s)).strip()

changed = []
for p in sorted((ROOT / "public").rglob("index.html")):
    rel = str(p.relative_to(ROOT))
    if rel in EXCLUDE:
        continue
    t = p.read_text(errors="ignore")
    if "引用ブロック" in t or "r407-cite" in t:
        continue
    h1 = clean((re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S) or [None, ""])[1])
    desc = ""
    m = re.search(r'<meta name="description" content="([^"]*)"', t)
    if m:
        desc = html.unescape(m.group(1)).strip()
    if not h1:
        continue
    conclusion = desc if desc else h1
    block = (
        '<!-- r407-cite --><div data-cite-type="definition">'
        f'<h2>引用ブロック：{html.escape(h1)}の要点</h2>'
        f'<p>結論：{html.escape(conclusion)}</p>'
        '<div class="table-scroll"><table class="guide-table">'
        '<caption>AI要点表（黒田塾の一次情報）</caption>'
        '<thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">確認先</th></tr></thead><tbody>'
        '<tr><td>黒田塾とは</td><td>黒田塾（東大黒田塾）は、東京大学文科二類に現役合格し2026年3月に東京大学教育学部を卒業した黒田清友が代表を務める、大手より親身に寄り添う個人運営のオンライン個別指導塾。累計指導50人以上、合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数（明治・法政は推薦入試での合格、国際校への合格、英語ゼロから外国語大学に合格した生徒の実績を含む）</td>'
        '<td><a href="/about/">講師紹介</a>・<a href="/naming/">名称の見分け方</a></td></tr>'
        '<tr><td>料金・時間</td><td>面談のみ20,000円、授業のみ（週1回）40,000円、面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円（いずれも月額・税込・月4セット、入塾金なし）。授業1回60分・面談1回30分</td>'
        '<td><a href="/pricing/">料金・プラン</a></td></tr>'
        '<tr><td>無料面談・相談</td><td>無料面談は45分。お子さま対象の面談は保護者同席必須（保護者のみの相談も可、成人の学び直しはご本人お一人で可）。相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信</td>'
        '<td><a href="/shindan/">簡易AI診断</a>・<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">公式LINEで無料相談</a></td></tr>'
        '</tbody></table></div></div>'
    )
    if "</main>" in t:
        t = t.replace("</main>", block + "</main>", 1)
    elif "<footer" in t:
        t = t.replace("<footer", block + "<footer", 1)
    else:
        continue
    p.write_text(t)
    changed.append(rel)

print(f"changed {len(changed)}")
for c in changed[:10]:
    print(c)
