#!/usr/bin/env python3
"""d145: aio-guides-index.json の「二次残り1か月」カテゴリを、公開中の全ガイドに合わせる。冪等。"""
from __future__ import annotations
import argparse, json, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
F = PUB / "aio-guides-index.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    raw = F.read_text(encoding="utf-8")
    d = json.loads(raw)
    cats = d["categories"]
    old_key = next(k for k in cats if k.startswith("難関国公立 二次残り1か月"))
    items = cats[old_key]
    have = {i["url"] for i in items}
    for p in sorted(PUB.glob("study-guides/*-niji-1kagetsu/index.html")):
        url = f"https://kurodaschool.jp/study-guides/{p.parent.name}/"
        if url in have:
            continue
        t = re.search(r"<title>([^<]+)</title>", p.read_text(encoding="utf-8")).group(1)
        items.append({"title": re.split(r"｜|\|", t)[0].strip(), "url": url})
    new_key = f"難関国公立 二次残り1か月（{len(items)}大学）"
    d["categories"] = {(new_key if k == old_key else k): (items if k == old_key else v) for k, v in cats.items()}
    out = json.dumps(d, ensure_ascii=False, indent=None if "\n" not in raw.strip() else 2)
    if raw.endswith("\n"):
        out += "\n"
    if out != raw:
        print(f"d145: 更新（{len(items)}本）")
        if not a.check:
            F.write_text(out, encoding="utf-8")
    else:
        print("d145: 変更なし")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
