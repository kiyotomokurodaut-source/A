#!/usr/bin/env python3
"""d161: 画面の「最終更新：YYYY-MM-DD」が、同じページの meta last-modified より古いページで、
画面の表記を last-modified にそろえる（更新日を書き換えたのに画面の一行だけ古いまま、を防ぐ）。冪等・--check対応。"""
import glob, re, sys
LM = re.compile(r'<meta (?:name="last-modified" content="(\d{4}-\d{2}-\d{2})"|content="(\d{4}-\d{2}-\d{2})" name="last-modified")')
SK = re.compile(r'(最終更新日?)：(\d{4}-\d{2}-\d{2})')
check = "--check" in sys.argv
n = 0
for f in glob.glob("public/**/index.html", recursive=True):
    h = open(f, encoding="utf-8").read()
    m = LM.search(h)
    if not m or not SK.search(h):
        continue
    lm = m.group(1) or m.group(2)
    h2 = SK.sub(lambda x: f"{x.group(1)}：{lm}" if x.group(2) < lm else x.group(0), h)
    if h2 != h:
        n += 1
        if not check:
            open(f, "w", encoding="utf-8").write(h2)
print(f"d161 saishu_koushin_sync: {'未適用' if check else '更新'} {n}ページ")
