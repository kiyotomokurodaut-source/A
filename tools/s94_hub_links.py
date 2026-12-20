#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第94弾: 大学群ハブ6ページの jump-links を4本→6本へ拡充（4分類で追加）。

    python3 tools/s94_hub_links.py            # 適用（冪等）
    python3 tools/s94_hub_links.py --check    # 未適用なら exit 1

対象（jump-links が4本だった大学群ハブ）:
  /specialty/waseda/ ・ /specialty/keio/ ・ /specialty/march/
  /specialty/nitto-komasen/ ・ /specialty/daitoa-teikoku/ ・ /specialty/seisei-meigaku/
- 既存4本（親ハブ /specialty/ ・他グループ・東大文系）に、①同グループの科目別ハブ
  ②同方式のオンライン塾ハブ を2本ずつ足して6本にする。
- アンカーはクエリ寄り（例:「早稲田大学 英語の塾」「オンライン塾 早慶」）。
- リンク先はすべて実在ページ。変更したページの更新日を3点そろえて TODAY にする。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

PLAN: dict[str, list[tuple[str, str]]] = {
    "/specialty/waseda/": [
        ("/specialty/waseda-eigo/", "早稲田大学 英語の塾"),
        ("/online-juku/sokei/", "オンライン塾 早慶"),
    ],
    "/specialty/keio/": [
        ("/specialty/keio-eigo/", "慶應義塾大学 英語の塾"),
        ("/online-juku/sokei/", "オンライン塾 早慶"),
    ],
    "/specialty/march/": [
        ("/specialty/march-eigo/", "MARCH 英語の塾"),
        ("/online-juku/march/", "オンライン塾 MARCH"),
    ],
    "/specialty/nitto-komasen/": [
        ("/specialty/nitto-komasen-eigo/", "日東駒専 英語の塾"),
        ("/online-juku/nittokomasen/", "オンライン塾 日東駒専"),
    ],
    "/specialty/daitoa-teikoku/": [
        ("/specialty/daitoa-teikoku-eigo/", "大東亜帝国 英語の塾"),
        ("/online-juku/shiritsu/", "オンライン塾 私立大学"),
    ],
    "/specialty/seisei-meigaku/": [
        ("/specialty/seisei-meigaku-eigo/", "成成明学獨國武 英語の塾"),
        ("/online-juku/seiseimeigaku/", "オンライン塾 成成明学獨國武"),
    ],
}

NAV_RE = re.compile(r'(<nav[^>]*class="jump-links"[^>]*>)(.*?)(</nav>)', re.S)


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>'
                  r'|<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    raw = re.sub(r'<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 f'<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    return raw


def jump_links(raw: str) -> list[tuple[str, str]]:
    m = NAV_RE.search(raw)
    if not m:
        return []
    return re.findall(r'<a href="([^"]+)">([^<]+)</a>', m.group(2))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    problems = []
    for path, adds in PLAN.items():
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            problems.append(f"{path}: missing")
            continue
        raw = p.read_text(encoding="utf-8")
        cur = jump_links(raw)
        hrefs = {h for h, _ in cur}
        missing = [(h, a) for h, a in adds if h not in hrefs]
        for h, _a in missing:
            if not (PUBLIC / h.strip("/") / "index.html").is_file():
                problems.append(f"{path}: リンク先なし {h}")
        total = len(cur) + len(missing)
        if not 6 <= total <= 10:
            problems.append(f"{path}: jump-links {total}")
        if missing:
            todo.append((path, missing))

    if problems:
        print("問題:", problems[:10])
        return 1

    if args.check:
        if todo:
            print(f"s94_hub_links: 未適用 {len(todo)}ページ")
            for p, _ in todo[:10]:
                print("  todo:", p)
            return 1
        print("s94_hub_links: PASS")
        return 0

    changed = 0
    for path, missing in todo:
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = NAV_RE.search(raw)
        ins = "".join(f'<a href="{h}">{a}</a>' for h, a in missing)
        raw = raw[:m.end(2)] + ins + raw[m.end(2):]
        raw = bump(raw)
        p.write_text(raw, encoding="utf-8")
        changed += 1
    print(f"s94_hub_links: {changed}ページの jump-links を6本へ拡充")
    return 0


if __name__ == "__main__":
    sys.exit(main())
