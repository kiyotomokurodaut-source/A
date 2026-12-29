#!/usr/bin/env python3
"""d142: 質問形の見出しがない学習ガイドで、FAQの質問（<summary>）を <h3> として読める形にする。

見た目は変えない（インライン style で summary 内に収める）。冪等。--check で差分の件数だけ表示。
"""
from __future__ import annotations
import argparse, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
STYLE = 'class="d142-q" style="display:inline;font-size:inherit;font-weight:inherit;margin:0;line-height:inherit"'
RENAME = {"heijitsu-2jikan-keikaku": [("月曜日の120分をどう使うか", "月曜日の120分をどう使う？")]}


def has_q(raw: str) -> bool:
    return any(("？" in h or "?" in h) for h in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", raw, re.S))


def fix(raw: str) -> str:
    m = re.search(r'<section id="faq">.*?</section>', raw, re.S)
    if not m:
        return raw
    sec = re.sub(r"<summary>(?!<h3)([^<]*[？?][^<]*)</summary>",
                 lambda x: f"<summary><h3 {STYLE}>{x.group(1)}</h3></summary>", m.group(0))
    return raw[:m.start()] + sec + raw[m.end():]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for path in sorted(PUB.glob("study-guides/*/index.html")):
        raw = path.read_text(encoding="utf-8")
        if 'class="d142-q"' not in raw and has_q(raw):
            continue
        new = fix(raw)
        for old, rep in RENAME.get(path.parent.name, []):
            new = new.replace(f">{old}</h2>", f">{rep}</h2>")
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d142 faq_heading: 更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
