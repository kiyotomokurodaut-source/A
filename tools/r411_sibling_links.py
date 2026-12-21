#!/usr/bin/env python3
"""r411: sibling contextual links for low-inbound pages (<=5 unique sources).

For each low-inbound page, pick up to 3 sibling pages in the same top-level
category (highest inbound first, excluding the top-level hub itself and the
page itself) and add one combined section per source page listing its
assigned low pages with H1 anchors, plus diagnosis/pricing/LINE guidance.
Idempotent via marker r411-sibling-links. /specialty/ hub is not used as a
source (r388 curated redesign preserved); specialty child pages may be sources.
"""
import pathlib, re, html as htmllib
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
STD = "相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。"
EXCLUDE_TARGETS = {"/legal/", "/privacy/", "/search/", "/site-map/", "/ai-training/", "/business/ai-training/"}

pages = {}
for p in sorted(ROOT.rglob("index.html")):
    rel = p.parent.relative_to(ROOT)
    url = "/" if str(rel) == "." else "/" + str(rel) + "/"
    pages[url] = p

href_re = re.compile(r'href="(/[^"#]*)"')
def norm(h):
    h = h.split("?")[0]
    if not h.endswith("/"):
        if "." in h.split("/")[-1]:
            return None
        h += "/"
    return h

inbound = Counter()
for url, p in pages.items():
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for h in set(href_re.findall(txt)):
        n = norm(h)
        if n in pages and n != url:
            inbound[n] += 1

def h1_of(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    if not m:
        return path.parent.name
    txt = re.sub(r"<[^>]+>", "", m.group(1))
    return htmllib.unescape(re.sub(r"\s+", " ", txt)).strip()

def topseg(u):
    parts = [s for s in u.split("/") if s]
    return parts[0] if parts else ""

low = [u for u in pages if inbound[u] <= 5 and u not in EXCLUDE_TARGETS and topseg(u)]
by_cat = defaultdict(list)
for u in pages:
    by_cat[topseg(u)].append(u)

assign = defaultdict(list)  # source -> [targets]
for target in sorted(low):
    cat = topseg(target)
    hub = f"/{cat}/"
    cands = [u for u in by_cat[cat] if u != target and u != hub and inbound[u] > 5]
    cands.sort(key=lambda u: (-inbound[u], u))
    for src in cands[:3]:
        assign[src].append(target)

changed = []
total = 0
for src, targets in sorted(assign.items()):
    p = pages[src]
    t = p.read_text(encoding="utf-8")
    if "r411-sibling-links" in t:
        continue
    targets = [x for x in targets if f'href="{x}"' not in t]
    if not targets:
        continue
    items = "\n".join(f'<li><a href="{x}">{htmllib.escape(h1_of(pages[x]))}</a></li>' for x in targets)
    section = f"""<section id="r411-sibling-links"><h2>同じテーマでよく一緒に読まれるページ</h2>
<p>対策の進み具合や志望先によって、次に確認すべきことは変わります。近いテーマのページもあわせて読むと、計画の抜けに気づきやすくなります。どの順で進めるか迷う場合は、<a href="/shindan/">簡易AI診断で現在地を確認する</a>方法もあります。黒田塾（大学受験・オンライン）への相談は、{STD}</p>
<ul>
{items}
</ul>
<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""
    assert "</main>" in t, str(p)
    p.write_text(t.replace("</main>", section + "\n</main>", 1), encoding="utf-8")
    changed.append((src, len(targets)))
    total += len(targets)

print("sources changed", len(changed))
print("links added", total)
