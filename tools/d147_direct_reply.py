#!/usr/bin/env python3
"""d147: 「原則24時間以内に返信します」を、返信者が分かる「原則24時間以内に黒田が直接返信します」にそろえる。

/hattatsu/ などで既に使っている表現（LINEは代表の黒田が直接返信）に合わせる。
「直接返信」の語がまだないページだけを対象にする。冪等。
"""
from __future__ import annotations
import argparse
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
PAIRS = [("無理な勧誘はせず、原則24時間以内に返信します。", "無理な勧誘はせず、原則24時間以内に黒田が直接返信します。"),
         ("無理な勧誘はしません。原則24時間以内に返信します。", "無理な勧誘はしません。原則24時間以内に黒田が直接返信します。")]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for path in PUB.rglob("index.html"):
        raw = path.read_text(encoding="utf-8")
        if "直接返信" in raw:
            continue
        new = raw
        for o, n in PAIRS:
            new = new.replace(o, n)
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d147 direct_reply: 更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
