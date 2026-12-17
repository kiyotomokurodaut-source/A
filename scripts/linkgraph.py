#!/usr/bin/env python3
"""内部リンクグラフ解析（P4-03 / 手順書 v2.0）。

public/ 配下の index.html をページとして、内部リンクのグラフを構築し、
深度・被リンク数・オーファン・未到達を出力する。相対リンクも解決する。
"""
import re, json, pathlib, collections, posixpath, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
OUT = pathlib.Path(__file__).resolve().parent.parent / ".seo-audit"
OUT.mkdir(exist_ok=True)

def page_url(p: pathlib.Path) -> str:
    rel = str(p.relative_to(ROOT)).replace("\\", "/")
    return "/" + rel.replace("index.html", "")

PAGES = set()
FILES = {}
for p in ROOT.rglob("index.html"):
    u = page_url(p)
    PAGES.add(u)
    FILES[u] = p

HREF = re.compile(r'href="([^"#]+)"')

def resolve(base_url: str, href: str):
    """href を正規化した内部URLに変換。対象外なら None。"""
    if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "data:")):
        return None
    href = href.split("?")[0].split("#")[0]
    if not href:
        return None
    if href.startswith("/"):
        u = href
    else:
        u = posixpath.normpath(posixpath.join(base_url, href))
        if not u.startswith("/"):
            u = "/" + u
    if u.endswith("/index.html"):
        u = u[: -len("index.html")]
    elif not u.endswith("/") and "." not in u.rsplit("/", 1)[-1]:
        u = u + "/"
    return u

graph = collections.defaultdict(set)
for url, f in FILES.items():
    text = f.read_text(errors="ignore")
    for h in HREF.findall(text):
        t = resolve(url, h)
        if t and t in PAGES and t != url:
            graph[url].add(t)

inbound = collections.Counter()
for src, dsts in graph.items():
    for d in dsts:
        inbound[d] += 1

depth = {"/": 0}
q = collections.deque(["/"])
while q:
    cur = q.popleft()
    for d in graph.get(cur, ()):
        if d not in depth:
            depth[d] = depth[cur] + 1
            q.append(d)

orphan = sorted(p for p in PAGES if inbound[p] == 0 and p != "/")
deep = sorted([(d, p) for p, d in depth.items() if d >= 4], reverse=True)
unreached = sorted(p for p in PAGES if p not in depth)
low_inbound = sorted([(inbound[p], p) for p in PAGES if p != "/" and inbound[p] <= 2])

MAJOR = ["/", "/online-juku/", "/online-juku/todai/", "/online-juku/sokei/",
         "/online-juku/march/", "/online-tutoring/", "/pricing/", "/contact/"]

print(f"総ページ {len(PAGES)} / 到達可能 {len(depth)} / オーファン {len(orphan)} / 深度4以上 {len(deep)} / 未到達 {len(unreached)}")
print("\n=== オーファン（被内部リンク0）===")
for p in orphan:
    print(" ", p)
print("\n=== 深度4以上（トップから遠い）===")
for d, p in deep[:60]:
    print(f"  d{d} {p}")
print("\n=== 主要ページの被リンク数 ===")
for p in MAJOR:
    print(f"  {inbound[p]:>4}  {p}")
print("\n=== 被リンク2以下のページ数 ===")
c = collections.Counter(v for v, _ in low_inbound)
print(f"  被リンク0: {len(orphan)} / 1: {c[1]} / 2: {c[2]}")

json.dump({"orphan": orphan, "deep": deep, "inbound": dict(inbound),
           "unreached": unreached, "depth": depth, "low_inbound": low_inbound},
          open(OUT / "linkgraph.json", "w"), ensure_ascii=False, indent=1)
print(f"\nJSON: {OUT / 'linkgraph.json'}")
