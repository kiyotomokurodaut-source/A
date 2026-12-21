#!/usr/bin/env python3
"""r410: complete hub->child linking for top-level category hubs.

Adds, to each top-level category hub (public/<sec>/index.html), one section
listing every child page the hub does not yet link to, with the child's H1 as
anchor text. Excludes /specialty/ (hub intentionally redesigned to a curated
32-link structure in r388) and /study-guides/ (listing hub). Idempotent.
"""
import pathlib, re, html as htmllib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
EXCLUDE = {"specialty", "study-guides"}
STD = "相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。"

def h1_of(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    if not m:
        return path.parent.name
    txt = re.sub(r"<[^>]+>", "", m.group(1))
    return htmllib.unescape(re.sub(r"\s+", " ", txt)).strip()

changed = []
total_links = 0
for hub in sorted(ROOT.glob("*/index.html")):
    sec = hub.parent.name
    if sec in EXCLUDE:
        continue
    t = hub.read_text(encoding="utf-8")
    if "r410-hub-index" in t:
        continue
    hrefs = set(re.findall(r'href="(/[^"#]*)"', t))
    children = [c for c in sorted(hub.parent.iterdir())
                if c.is_dir() and (c / "index.html").exists()]
    missing = [c for c in children if f"/{sec}/{c.name}/" not in hrefs]
    if not missing:
        continue
    items = "\n".join(
        f'<li><a href="/{sec}/{c.name}/">{htmllib.escape(h1_of(c / "index.html"))}</a></li>'
        for c in missing)
    section = f"""<section id="r410-hub-index"><h2>このカテゴリのページ一覧（テーマ別）</h2>
<p>このカテゴリには、上の本文で紹介したページのほかに、状況や目的に合わせたページがあります。いまの悩みに近いものから読むと、次にやることが決めやすくなります。どのページから始めるか迷う場合は、<a href="/shindan/">簡易AI診断で現在地を確認する</a>方法もあります。黒田塾（大学受験・オンライン）への相談は、{STD}</p>
<ul>
{items}
</ul>
<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""
    assert "</main>" in t, str(hub)
    hub.write_text(t.replace("</main>", section + "\n</main>", 1), encoding="utf-8")
    changed.append((sec, len(missing)))
    total_links += len(missing)

print("hubs changed", len(changed), changed)
print("links added", total_links)
