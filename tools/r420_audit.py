#!/usr/bin/env python3
"""r420 audit (read-only): inbound counts, funnel coverage, target page detail, stale price/time scan."""
import pathlib, re, html as htmllib, json
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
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

inbound = Counter()
for url, txt in texts.items():
    for h in set(href_re.findall(txt)):
        n = norm(h)
        if n in pages and n != url:
            inbound[n] += 1

INTENTIONAL = {"/legal/", "/privacy/", "/search/", "/site-map/", "/ai-training/", "/business/ai-training/", "/eitango/"}
print("== low inbound (<=7), excluding intentional ==")
for u in sorted(pages, key=lambda u: inbound[u]):
    if inbound[u] <= 7 and u not in INTENTIONAL:
        print(f"{inbound[u]:3d}  {u}")

print("\n== pages without /shindan/ link ==")
for u, t in texts.items():
    if 'href="/shindan/"' not in t:
        print(u)
print("\n== pages without citation block (r407-cite / 引用ブロック) ==")
for u, t in texts.items():
    if "r407-cite" not in t and "引用ブロック" not in t:
        print(u)
print("\n== pages without LINE link ==")
for u, t in texts.items():
    if "lin.ee" not in t and "line.me" not in t:
        print(u)

def clean(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return htmllib.unescape(re.sub(r"\s+", " ", s)).strip()

TARGETS = ["/online-tutoring/", "/specialty/keio-hogaku/", "/daigaku-juken/kobetsu/",
           "/study-guides/juku-yametai/", "/daigaku-juken/", "/specialty/meiji/",
           "/specialty/nitto-komasen/", "/online-juku/todai/", "/online-juku/sokei/",
           "/online-juku/march/", "/pricing/", "/shindan/"]
print("\n== target page detail ==")
for u in TARGETS:
    t = texts.get(u, "")
    title = clean((re.search(r"<title>(.*?)</title>", t, re.S) or [None, ""])[1])
    m = re.search(r'<meta name="description" content="([^"]*)"', t)
    desc = htmllib.unescape(m.group(1)) if m else ""
    h1 = clean((re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S) or [None, ""])[1])
    faq = t.count('"@type": "Question"') + t.count('"@type":"Question"')
    body = clean(re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S))
    print(f"\n{u}  inbound={inbound[u]} cite={'r407-cite' in t} shindan={'/shindan/' in t} faqQ={faq} bodychars={len(body)}")
    print(f"  title({len(title)}): {title}")
    print(f"  desc({len(desc)}): {desc[:160]}")
    print(f"  h1: {h1}")

print("\n== stale price scan (HTML, counts per pattern) ==")
for pat in ["24,000", "54,990", "79,990", "104,990", "24,000円", "24990", "30,000円〜", "月額24"]:
    hits = [u for u, t in texts.items() if pat in t]
    print(f"{pat}: {len(hits)} pages {hits[:8]}")

print("\n== 90-minute scan (suspicious lesson-time patterns) ==")
for pat in ["授業（90分）", "授業は90分", "授業90分", "90分×4", "1回90分", "90分授業", "面談（90分）"]:
    hits = [u for u, t in texts.items() if pat in t]
    print(f"{pat}: {len(hits)} pages {hits[:8]}")
