#!/usr/bin/env python3
"""全ページ title の類似度総当たりチェック（P5-02 / 手順書 v2.0）。

bigram Jaccard。接尾辞（｜黒田塾 等）と「オンライン塾」を除去してから比較。
0.71以上のペア（不合格）と 0.55超のペア件数を出す。
"""
import re, pathlib, itertools, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"

def toks(s):
    s = re.sub(r"｜.*$", "", s)
    s = s.replace("黒田塾", "").replace("オンライン塾", "")
    s = re.sub(r"[\s（）()・、。｜|]", "", s)
    return {s[i:i + 2] for i in range(len(s) - 1)}

pages = {}
titles = {}
for f in sorted(ROOT.rglob("index.html")):
    m = re.search(r"<title>(.*?)</title>", f.read_text(errors="ignore"), re.S)
    if m:
        key = "/" + str(f.relative_to(ROOT)).replace("index.html", "")
        pages[key] = toks(m.group(1))
        titles[key] = m.group(1)

over55 = []
over71 = []
for (fa, ta), (fb, tb) in itertools.combinations(sorted(pages.items()), 2):
    if not ta or not tb:
        continue
    j = len(ta & tb) / len(ta | tb)
    if j >= 0.71:
        over71.append((j, fa, fb))
    elif j > 0.55:
        over55.append((j, fa, fb))

print(f"総ページ（titleあり） {len(pages)}")
print(f"\n=== 類似度 0.71以上（不合格）: {len(over71)} 件 ===")
for j, fa, fb in sorted(over71, reverse=True):
    print(f"{j:.2f}  {fa}\n      {fb}")
    print(f"      A: {titles[fa]}\n      B: {titles[fb]}")
print(f"\n=== 類似度 0.56〜0.70（警告）: {len(over55)} 件 ===")
for j, fa, fb in sorted(over55, reverse=True)[:40]:
    print(f"{j:.2f}  {fa}  <->  {fb}")
