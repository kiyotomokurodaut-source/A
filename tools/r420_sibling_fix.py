#!/usr/bin/env python3
"""r420 follow-up: for pages still at 7 unique inbound sources after r420_strengthen,
assign up to 3 additional same-category sources that do NOT already link to the target
(the top-3 candidates of the first pass were already among the existing 7 sources).
Appends <li> items into an existing r420-sibling-links section when present,
otherwise creates the section. Idempotent.
"""
import pathlib, re, html as htmllib
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
STD = "相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。"
pages = {}
for p in sorted(ROOT.rglob("index.html")):
    rel = p.parent.relative_to(ROOT)
    url = "/" if str(rel) == "." else "/" + str(rel) + "/"
    pages[url] = p
texts = {u: p.read_text(encoding="utf-8", errors="ignore") for u, p in pages.items()}
href_re = re.compile(r'href="(/[^"#]*)"')
def norm(h):
    h = h.split("?")[0]
    if not h.endswith("/"):
        if "." in h.split("/")[-1]:
            return None
        h += "/"
    return h
inbound = Counter(); sources = defaultdict(set)
for url, txt in texts.items():
    for h in set(href_re.findall(txt)):
        n = norm(h)
        if n in pages and n != url:
            inbound[n] += 1; sources[n].add(url)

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

EXCLUDE = {"/legal/", "/privacy/", "/search/", "/site-map/", "/ai-training/", "/business/ai-training/", "/eitango/", "/about/naming/"}
low = [u for u in pages if inbound[u] == 7 and u not in EXCLUDE and topseg(u)]
by_cat = defaultdict(list)
for u in pages:
    by_cat[topseg(u)].append(u)

assign = defaultdict(list)
no_source = []
for target in sorted(low):
    cat = topseg(target)
    hub = f"/{cat}/"
    cands = [u for u in by_cat[cat] if u != target and u != hub and inbound[u] > 7 and u not in sources[target]]
    cands.sort(key=lambda u: (-inbound[u], u))
    if not cands:
        no_source.append(target)
    for src in cands[:3]:
        assign[src].append(target)

changed = 0; total = 0
for src, targets in sorted(assign.items()):
    p = pages[src]
    t = p.read_text(encoding="utf-8")
    items = "\n".join(f'<li><a href="{x}">{htmllib.escape(h1_of(pages[x]))}</a></li>' for x in targets)
    if '<section id="r420-sibling-links">' in t:
        i = t.find('<section id="r420-sibling-links">')
        j = t.find("</ul>", i)
        assert j > i
        t = t[:j] + items + "\n" + t[j:]
    else:
        section = f"""<section id="r420-sibling-links"><h2>近いテーマの関連ページ</h2>
<p>同じ分野でも、学年や志望校、現在のつまずきによって確認する順番は変わります。近いテーマのページもあわせて読むと、準備の抜けに気づきやすくなります。どの順で進めるか迷う場合は、<a href="/shindan/">簡易AI診断で現在地を確認する</a>方法もあります。黒田塾（大学受験・オンライン）への相談は、{STD}</p>
<ul>
{items}
</ul>
<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""
        assert "</main>" in t, str(p)
        t = t.replace("</main>", section + "\n</main>", 1)
    p.write_text(t, encoding="utf-8")
    changed += 1; total += len(targets)

print(f"targets(=7): {len(low)}, no-source: {len(no_source)} {no_source}, sources changed: {changed}, links added: {total}")
