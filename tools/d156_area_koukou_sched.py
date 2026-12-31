#!/usr/bin/env python3
"""d156: 地域ページの「このページで挙げた大学の対策と、○○県の高校入試」の節に、
d150 の都道府県別日程（各教育委員会の発表で確認済み）から、その県の学力検査日と合格発表日を一文で足す。冪等。"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from d150_koukou_sched_hub import ROWS  # noqa: E402

PUB = Path(__file__).resolve().parent.parent / "public"
H2 = re.compile(r"<h2[^>]*>このページで挙げた大学の対策と、(.+?)の高校入試</h2>")
MS, ME = "<!-- d156:sched -->", "<!-- /d156:sched -->"
BY_NAME = {name: (slug, test, ann) for slug, name, test, ann in ROWS}


def para(name: str) -> str:
    _slug, test, ann = BY_NAME[name]
    return (MS + f'<p>{name}の2027年度（令和9年度）公立高校入試は、一般選抜などの学力検査が{test}、合格発表が{ann}です'
            f'（教育委員会の発表で2026年12月29日・31日に確認）。推薦・特色選抜を含む日程は上の{name}の高校受験対策のページに、全国の日程は'
            f'<a href="/koukou-juken/#kouritsu-nittei-2027">都道府県別の一覧</a>にまとめています。</p>' + ME)


def fix(raw: str) -> str:
    m = H2.search(raw)
    if not m or m.group(1) not in BY_NAME:
        return raw
    block = para(m.group(1))
    if MS in raw:
        i, j = raw.index(MS), raw.index(ME) + len(ME)
        return raw[:i] + block + raw[j:]
    end = raw.find("</section>", m.end())
    if end < 0:
        return raw
    return raw[:end] + block + raw[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for p in (PUB / "area").glob("*/index.html"):
        raw = p.read_text(encoding="utf-8")
        new = fix(raw)
        if new != raw:
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d156 area_koukou_sched: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
