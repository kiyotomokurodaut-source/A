#!/usr/bin/env python3
"""r413: targeted contextual inbound links for /math-support/ and /referral/.

r412 left these two pages at 6 unique inbound sources because they are
single-page top-level categories with no sibling sources. This script adds
one contextual section to topically related source pages (math pages for
/math-support/, school-introduction pages for /referral/), each with the
target's H1 as anchor plus diagnosis/pricing/LINE guidance.
Idempotent via marker r413-targeted-links.
"""
import pathlib, re, html as htmllib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
STD = "相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。"

MATH_SOURCES = [
    "study-guides/math-self-solve", "study-guides/kyotsu-math-time",
    "study-guides/todai-math-review", "study-guides/math-kijutsu-tensaku",
    "specialty/todai-sugaku", "specialty/waseda-sugaku",
    "specialty/march-sugaku", "specialty/keio-sugaku",
    "study-guides/math-suretsu", "study-guides/math-vector",
]
REF_SOURCES = [
    "", "juku", "online-juku", "materials", "shindan", "cases",
    "online-tutoring", "university-exam", "study-coaching",
]

def h1_of(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    txt = re.sub(r"<[^>]+>", "", m.group(1)) if m else path.parent.name
    return htmllib.unescape(re.sub(r"\s+", " ", txt)).strip()

def page_path(rel):
    return ROOT / "index.html" if rel == "" else ROOT / rel / "index.html"

math_h1 = h1_of(ROOT / "math-support" / "index.html")
ref_h1 = h1_of(ROOT / "referral" / "index.html")

changed = []
for rel in MATH_SOURCES:
    p = page_path(rel)
    t = p.read_text(encoding="utf-8")
    if "r413-targeted-links" in t or 'href="/math-support/"' in t:
        continue
    section = f"""<section id="r413-targeted-links"><h2>数学で「解説は分かるのに解けない」と感じたら</h2>
<p>このページの対策を進めても、演習になると方針が立たない場合は、解き方そのものより「方針を立てる練習」の不足が原因のことがあります。症状に合わせた進め方は<a href="/math-support/">{htmllib.escape(math_h1)}</a>で整理しています。どこから直すべきか迷う場合は、<a href="/shindan/">簡易AI診断で現在地を確認する</a>方法もあります。黒田塾（大学受験・オンライン）への相談は、{STD}</p>
<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""
    assert "</main>" in t, str(p)
    p.write_text(t.replace("</main>", section + "\n</main>", 1), encoding="utf-8")
    changed.append((rel or "/", "math-support"))

for rel in REF_SOURCES:
    p = page_path(rel)
    t = p.read_text(encoding="utf-8")
    if "r413-targeted-links" in t or 'href="/referral/"' in t:
        continue
    section = f"""<section id="r413-targeted-links"><h2>受験で悩む知り合いがいる方へ</h2>
<p>黒田塾（大学受験・オンライン）のことが合いそうなご家庭が身近にあれば、<a href="/referral/">{htmllib.escape(ref_h1)}</a>をご案内ください。紹介された方にも、まずは<a href="/shindan/">簡易AI診断で現在地を確認する</a>ところから始めていただけます。相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。</p>
<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""
    assert "</main>" in t, str(p)
    p.write_text(t.replace("</main>", section + "\n</main>", 1), encoding="utf-8")
    changed.append((rel or "/", "referral"))

print("changed", len(changed))
for c in changed:
    print(c)
