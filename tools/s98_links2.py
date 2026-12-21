#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾(r397統合後): 被リンク不足ページへの内部リンク補強（aio #35/#75・deep #120）。

周辺ハブや /site-map/ の本文に、リンクの少ないページへのリンク節を追加する（冪等）。
"""
from __future__ import annotations
import re, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
MARK = "<!-- s98:inbound-links -->"

DONORS = ["/site-map/", "/juku/", "/daigaku-juken/", "/sankosho-fukushuu/", "/specialty/", "/data/",
          "/study-guides/", "/kakomon-db/", "/sankosho-db/", "/online-juku/", "/kijutsu/", "/suisen/",
          "/eiken-riyou/", "/kyotsu/", "/tools/"]


def route_of(p: Path) -> str:
    r = p.relative_to(PUBLIC).as_posix()
    if r.endswith("index.html"):
        return "/" + r[:-len("index.html")]
    return "/" + r


def load():
    pages = {}
    for p in sorted(PUBLIC.rglob("*.html")):
        s = p.read_text(encoding="utf-8")
        u = route_of(p)
        pages[u] = s
    return pages


def indexable(pages):
    out = {}
    for u, s in pages.items():
        m = re.search(r'<meta content="([^"]*)" name="robots"/>', s)
        if m and "noindex" in m.group(1).lower():
            continue
        if u == "/404.html":
            continue
        out[u] = s
    return out


def resolve(href: str, u: str):
    if href.startswith(SITE):
        href = href[len(SITE):]
    if href.startswith("http") or href.startswith("mailto:") or href.startswith("tel:") or href.startswith("#"):
        return None
    href = href.split("#")[0]
    if not href:
        return None
    if href.startswith("/"):
        path = href
    else:
        base = u if u.endswith("/") else u.rsplit("/", 1)[0] + "/"
        path = base + href
    import posixpath
    path = posixpath.normpath(path)
    if path.endswith("/index.html"):
        path = path[:-10]
    if not path.endswith("/"):
        path += "/"
    return path


def main():
    for it in range(4):
        pages = load()
        idx = indexable(pages)
        inb = {u: set() for u in idx}
        in_main = {u: set() for u in idx}
        linkre = re.compile(r'<a[^>]*href="([^"]+)"')
        for u, s in idx.items():
            seen = set()
            for h in linkre.findall(s):
                t = resolve(h, u)
                if t and t in idx and t != u and t not in seen:
                    seen.add(t); inb[t].add(u)
            mm = re.search(r"<main\b.*?</main>", s, re.S)
            if mm:
                body = mm.group(0)
                body = re.sub(r'<nav[^>]*aria-label="パンくずリスト".*?</nav>', "", body, flags=re.S)
                body = re.sub(r"<!-- r31:related-guides:start -->.*?<!-- r31:related-guides:end -->", "", body, flags=re.S)
                seen2 = set()
                for h in linkre.findall(body):
                    t = resolve(h, u)
                    if t and t in idx and t != u and t not in seen2:
                        seen2.add(t); in_main[t].add(u)
        targets = {}
        for u in idx:
            if u == "/": continue
            is_guide = u.startswith("/study-guides/") and u != "/study-guides/"
            need_total = 5 if is_guide else 3
            need_main = 2
            dt = need_total - len(inb[u]); dm = need_main - len(in_main[u])
            if dt > 0 or dm > 0:
                targets[u] = (max(dt, dm), len(inb[u]), len(in_main[u]))
        if not targets:
            print("s98_links2: done, no weak pages"); break
        # assign donors
        addmap = {}  # donor -> list of targets
        for u, (need, nt, nm) in sorted(targets.items(), key=lambda x: x[1][0], reverse=True):
            parts = [x for x in u.strip("/").split("/") if x]
            hub = "/" + parts[0] + "/" if parts else None
            if len(parts) >= 2 and not u.startswith("/study-guides/") and not u.startswith("/specialty/") and not u.startswith("/data/"):
                hub2 = "/" + parts[0] + "/" + parts[1] + "/"
                if hub2 in idx: hub = hub2
            cands = ([hub] if hub else []) + DONORS
            chosen = []
            for d in cands:
                if not d or d not in idx or d == u: continue
                if d in inb[u] or d in chosen: continue
                chosen.append(d)
                if len(chosen) >= need: break
            for d in chosen:
                addmap.setdefault(d, [])
                if u not in addmap[d]: addmap[d].append(u)
        print(f"iter {it}: targets={len(targets)} donors={len(addmap)}")
        # apply additions
        for d, us in addmap.items():
            s = pages[d]
            # collect labels
            items = []
            for u in us:
                t = re.search(r"<title>(.*?)</title>", idx.get(u, ""), re.S)
                label = html.unescape(t.group(1).split("｜")[0]).strip() if t else u
                items.append((u, label))
            # find existing block
            bm = re.search(re.escape(MARK) + r'<section[^>]*>(.*?)</section>', s, re.S)
            if bm:
                existing = bm.group(0)
                add = "".join(f'<li><a href="{u}">{html.escape(lb)}</a></li>' for u, lb in items)
                newblock = existing[:-len("</ul></section>")] + add + "</ul></section>" if existing.endswith("</ul></section>") else existing
                s2 = s.replace(existing, newblock, 1)
            else:
                add = "".join(f'<li><a href="{u}">{html.escape(lb)}</a></li>' for u, lb in items)
                block = (MARK + '<section id="s98-inbound-links"><h2>関連ページ（続き）</h2><ul>' + add + "</ul></section>")
                i = s.rfind("</main>")
                if i < 0: continue
                s2 = s[:i] + block + s[i:]
            if s2 != s:
                (PUBLIC / d.strip("/") / "index.html").write_text(s2, encoding="utf-8") if d != "/" else (PUBLIC / "index.html").write_text(s2, encoding="utf-8")


if __name__ == "__main__":
    main()
