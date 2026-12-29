#!/usr/bin/env python3
"""d151: 記事上部のbyline（公開日・更新日）と食い違う「最終更新：YYYY-MM-DD」を直す。冪等。
(A) bylineの直下に重ねて出ている2行目（最終更新＋執筆・監修）を削る（同じ情報がbylineにあり、日付だけ古い）。
(B) 本文末尾の執筆・監修行の「最終更新：」を、bylineの更新日にそろえる。"""
from __future__ import annotations
import argparse
import re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
BYLINE = re.compile(r'<p class="byline">[^\n]*?更新日：<time datetime="(\d{4}-\d{2}-\d{2})">')
DUP = re.compile(r'(<p class="byline">[^\n]*?</p>)\n<p style="[^"]*">最終更新：\d{4}-\d{2}-\d{2} ｜ 執筆・監修：<a href="/about/">黒田清友</a>（[^）<]*）</p>\n')
FOOT = re.compile(r'(執筆・監修：黒田清友（[^）<]*）｜最終更新：)(\d{4}-\d{2}-\d{2})(｜)')


def fix(s: str) -> str:
    m = BYLINE.search(s)
    if not m:
        return s
    upd = m.group(1)
    s = DUP.sub(lambda x: x.group(1) + "\n", s, count=1)
    s = FOOT.sub(lambda x: x.group(1) + upd + x.group(3), s)
    return s


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for p in PUB.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        if "最終更新：" not in raw:
            continue
        new = fix(raw)
        if new != raw:
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d151 byline_dates: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
