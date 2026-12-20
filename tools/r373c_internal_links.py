#!/usr/bin/env python3
"""r373c: 内部リンク最終密化。

- 全ページの関連リンク（nav.jump-links）を10本以上へ（共通テストクラスタは12本以上）
- 被リンクの少ないページを候補として優先し、被リンク最小を引き上げる
- 候補は同ディレクトリ・同接頭辞・共通テストクラスタ内を優先（関連性の担保）
"""
import collections
import glob
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"


def load():
    pages = {}
    for p in glob.glob(str(ROOT / "**" / "index.html"), recursive=True):
        rel = os.path.relpath(os.path.dirname(p), ROOT)
        url = "/" if rel == "." else f"/{rel}/"
        s = Path(p).read_text(encoding="utf-8", errors="ignore")
        t = re.search(r"<title>(.*?)</title>", s, re.S)
        title = re.sub(r"\s*｜黒田塾\s*$", "", t.group(1)).strip() if t else url
        pages[url] = {"path": Path(p), "title": title, "html": s}
    return pages


def jump_links(html):
    m = re.search(r'class="jump-links"[^>]*>(.*?)</nav>', html, re.S)
    if not m:
        return None, []
    return m, list(dict.fromkeys(re.findall(r'href="(/[^"#?]*)"', m.group(1))))


def main():
    pages = load()
    inlink = collections.Counter()
    for url, pg in pages.items():
        for h in set(re.findall(r'href="(/[^"#?]*)"', pg["html"])):
            h = h if h.endswith("/") else h + "/"
            if h in pages and h != url:
                inlink[h] += 1

    def is_kyotsu(u):
        return "kyotsu" in u

    def score(src, dst):
        sc = 0
        sp, dp = src.strip("/").split("/"), dst.strip("/").split("/")
        if sp[:-1] == dp[:-1]:
            sc += 6
        if sp[0] == dp[0]:
            sc += 2
        if sp[-1].split("-")[0] == dp[-1].split("-")[0]:
            sc += 3
        if is_kyotsu(src) and is_kyotsu(dst):
            sc += 8
        # 被リンクが少ないページを優先して最小値を引き上げる
        sc += max(0, 6 - inlink[dst]) * 2
        # ハブ系は関連先として有用
        if dst in ("/kyotsu/", "/study-guides/", "/pricing/", "/faq/", "/about/"):
            sc += 1
        return sc

    changed = 0
    for url, pg in sorted(pages.items()):
        target = 12 if is_kyotsu(url) else 10
        m, existing = jump_links(pg["html"])
        existing = [e if e.endswith("/") else e + "/" for e in existing]
        have = set(existing)
        if len(have) >= target:
            continue
        cands = [u for u in pages if u != url and u not in have]
        cands.sort(key=lambda u: (-score(url, u), u))
        add = cands[: target - len(have)]
        links = "".join(
            f'<a href="{u}">{pages[u]["title"][:48]}</a>' for u in add)
        html = pg["html"]
        if m:
            html = html[: m.end(1)] + links + html[m.end(1):]
        else:
            nav = (f'<nav aria-label="関連ページ" class="jump-links">{links}</nav>')
            html = html.replace("</main>", nav + "</main>", 1)
        pg["path"].write_text(html, encoding="utf-8")
        changed += 1
    print("changed", changed, "pages", len(pages))


if __name__ == "__main__":
    main()
