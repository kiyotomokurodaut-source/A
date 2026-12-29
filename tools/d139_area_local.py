#!/usr/bin/env python3
"""d139（2026-12-29）: エリア別ページ（/area/）に、その地域のページ本文で名前を挙げている大学の対策ページと、
その都道府県の高校受験ページへのリンクを置く。

エリア別ページは互いに文面が似ているため、地域ごとに違う行き先（地元の大学・県の高校入試）へ
つなぎ、その地域で探す人に必要なページへ1クリックで届くようにする。大学は、そのページの本文に
すでに名前が出ていて、/specialty/ に対策ページがあるものだけを使う（新しい事実は書かない）。

    python3 tools/d139_area_local.py           # 適用
    python3 tools/d139_area_local.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))
from seo_deep_audit_r32 import visible_text  # noqa: E402
from d138_cluster_links import PREF  # noqa: E402

CITY = {  # 市・区のページ → 都道府県
    "amagasaki": "hyogo", "asahikawa": "hokkaido", "bunkyo": "tokyo", "fujisawa": "kanagawa", "fukuyama": "hiroshima",
    "funabashi": "chiba", "hachioji": "tokyo", "hamamatsu": "shizuoka", "himeji": "hyogo", "ichikawa": "chiba",
    "kanazawa": "ishikawa", "kashiwa": "chiba", "kawagoe": "saitama", "kawaguchi": "saitama", "kawasaki": "kanagawa",
    "kitakyushu": "fukuoka", "kobe": "hyogo", "koriyama": "fukushima", "kurashiki": "okayama", "kurume": "fukuoka",
    "machida": "tokyo", "matsudo": "chiba", "matsumoto": "nagano", "morioka": "iwate", "nagoya": "aichi",
    "naha": "okinawa", "nerima": "tokyo", "nishinomiya": "hyogo", "okazaki": "aichi", "sagamihara": "kanagawa",
    "saitama-omiya": "saitama", "sakai": "osaka", "sapporo": "hokkaido", "sendai": "miyagi", "setagaya": "tokyo",
    "shibuya": "tokyo", "suita": "osaka", "takasaki": "gunma", "tokyo-23ku": "tokyo", "tokyo-taimen": "tokyo",
    "tokyo-tama": "tokyo", "toyohashi": "aichi", "toyota": "aichi", "tsukuba": "ibaraki", "utsunomiya": "tochigi",
    "yokkaichi": "mie", "yokohama-kawasaki": "kanagawa",
}
SKIP = {"国公立大学", "私立大学"}
MARK_S, MARK_E = "<!-- d139:local -->", "<!-- /d139:local -->"


def univ_map() -> dict[str, str]:
    out: dict[str, str] = {}
    for f in (PUB / "specialty").glob("*/index.html"):
        slug = f.parent.name
        t = re.search(r"<title>([^<]*)", f.read_text(encoding="utf-8")).group(1)
        m = re.match(r"([^｜|]{2,20}?大学)(?:の入試対策|対策|の対策)", t)
        if m and (m.group(1) not in out or len(slug) < len(out[m.group(1)])):
            out[m.group(1)] = slug
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    U = univ_map()
    changed = 0
    for f in sorted((PUB / "area").glob("*/index.html")):
        area = f.parent.name
        pref = area if area in PREF else CITY.get(area)
        if not pref:
            continue
        raw = f.read_text(encoding="utf-8")
        base = re.sub(re.escape(MARK_S) + r".*?" + re.escape(MARK_E) + r"\n?", "", raw, flags=re.S)
        main_m = re.search(r"<main\b.*?</main>", base, re.S)
        if not main_m:
            continue
        text = visible_text(main_m.group(0))
        items = []
        for n in re.findall(r"([一-龥ァ-ヶー]{1,12}大学)", text):
            if n in SKIP or n not in U:
                continue
            href = f"/specialty/{U[n]}/"
            if any(h == href for h, _ in items) or f'href="{href}"' in base:
                continue
            items.append((href, f"{n}の対策"))
            if len(items) >= 6:
                break
        kh = f"/koukou-juken/pref-{pref}/"
        if f'href="{kh}"' not in base and (PUB / kh.strip("/") / "index.html").exists():
            items.append((kh, f"{PREF[pref]}の高校受験対策"))
        if not items:
            continue
        lis = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in items)
        chunk = (f'{MARK_S}<section class="d139-local"><h2>このページで挙げた大学の対策と、{PREF[pref]}の高校入試</h2>'
                 f"<ul>{lis}</ul></section>{MARK_E}\n")
        new = base.replace("</main>", chunk + "</main>", 1) if "</main>" in base else base
        if new != raw:
            changed += 1
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d139 area_local: {'未適用' if a.check else '更新'} {changed}ページ")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
