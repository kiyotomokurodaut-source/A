#!/usr/bin/env python3
"""d148: r400 の「関連ページ」ブロックのうち、どのページにも同じ東大国語の1本を貼っていた既定の内容を直す。

732ページで、ページと関係のない「東京大学 文科国語 現代文」へのリンクが
「同じ大学・同じ科目の過去問の型」として出ていた。東大国語のページ以外では
その説明とリンクを外し、見出しを「無料の診断と教材」に変える（同じページ内の「関連ページ」見出しの重複も解消）。冪等。
"""
from __future__ import annotations
import argparse, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
OLD = re.compile(r'<section class="wave-f-related"><h2>関連ページ</h2><p>同じ大学・同じ科目の過去問の型を並べて確認すると、失点の出方が見えやすくなります。あわせて次のページも確認してください。</p><ul><li><a href="/kakomon-db/todai-kokugo-gendaibun4/">[^<]*</a></li></ul>')
NEW = '<section class="wave-f-related"><h2>無料の診断と教材</h2>'


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for path in PUB.rglob("index.html"):
        rel = path.parent.relative_to(PUB).as_posix()
        if "todai" in rel and "kokugo" in rel:
            continue
        raw = path.read_text(encoding="utf-8")
        new = OLD.sub(NEW, raw)
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d148 wave_f_fix: 更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
