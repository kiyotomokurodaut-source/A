#!/usr/bin/env python3
"""data-cite 5ブロックの欠落チェック（P6-01 / 手順書 v2.0 cite_lint 相当）。

使い方: python3 scripts/cite_lint.py [対象ディレクトリ...]
引数なしの場合は /online-juku/ 配下のみを対象にする。
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
NEED = ["definition", "data", "procedure", "comparison", "claim"]

targets = sys.argv[1:]
if targets:
    files = []
    for t in targets:
        d = ROOT / t.strip("/")
        files += sorted(d.rglob("index.html")) if d.is_dir() else [d]
else:
    files = sorted((ROOT / "online-juku").rglob("index.html"))

bad = 0
for f in files:
    s = f.read_text(errors="ignore")
    if "noindex" in s:
        continue
    # 当サイトでは data-cite は出典ラベル運用のため、種別は data-cite-type で併記する。
    # どちらかの形式で種別があれば充足とする。
    miss = [n for n in NEED
            if f'data-cite="{n}"' not in s and f'data-cite-type="{n}"' not in s]
    rel = "/" + str(f.relative_to(ROOT)).replace("index.html", "")
    if miss:
        print(f"{rel}  欠落: {','.join(miss)}")
        bad += 1
    else:
        print(f"{rel}  OK（5ブロック揃い）")
print(f"\n対象 {len(files)} ページ / 欠落ページ {bad}")
sys.exit(1 if bad else 0)
