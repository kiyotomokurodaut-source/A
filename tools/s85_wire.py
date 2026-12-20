#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第85弾: 新設50ページを各ハブから配線する（冪等・--check あり）。"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
MARK_START = "<!-- s85:hub-links:start -->"
MARK_END = "<!-- s85:hub-links:end -->"

HUBS = {
    "/online-juku/": [
        "/online-juku/osusume/", "/online-juku/erabikata/", "/online-juku/hiyou/", "/online-juku/hikaku/",
        "/online-juku/kou1-kara/", "/online-juku/kou2-kara/", "/online-juku/kou3-kara/", "/online-juku/saijuken/",
        "/online-juku/kisotsu/", "/online-juku/kamen-ronin/", "/online-juku/chokuzen/", "/online-juku/oya/",
    ],
    "/study-guides/": [
        "/study-guides/saijuken-juku/", "/study-guides/saijuken-benkyo/", "/study-guides/saijuken-igaku/",
        "/study-guides/saijuken-kyotsu/", "/study-guides/saijuken-hiyou/", "/study-guides/kisotsu-juku/",
        "/study-guides/kamen-ronin-study/", "/study-guides/kou1-eigo/", "/study-guides/kou1-sugaku/",
        "/study-guides/kou2-eigo/", "/study-guides/kou2-sugaku/", "/study-guides/kou1-teiki-test/",
        "/study-guides/kou2-teiki-test/", "/study-guides/oya-juku-mensetsu/", "/study-guides/oya-juku-hiyou/",
        "/study-guides/oya-juku-erabi/",
    ],
    "/hikaku/": [
        "/hikaku/ichikamoku-juku/", "/hikaku/shudan-kara-kobetsu/", "/hikaku/juku-taikai/",
        "/hikaku/juku-awanai/", "/hikaku/tenseki-online/", "/hikaku/mensetsu-shitsumon/",
    ],
    "/juku/": [
        "/juku/saijuken/", "/juku/kisotsu/", "/juku/kamen-ronin/", "/juku/oya-mensetsu/",
        "/juku/teiki-test/", "/juku/sogo-suisen/",
    ],
    "/specialty/": [
        "/specialty/nagoya-suisen/", "/specialty/osaka-suisen/", "/specialty/kyushu-suisen/",
        "/specialty/tokyo-kagaku-suisen/", "/specialty/kyodai-suisen/", "/specialty/hiroshima-suisen/",
        "/specialty/okayama-suisen/", "/specialty/kanazawa-suisen/", "/specialty/kumamoto-suisen/",
        "/specialty/niigata-suisen/",
    ],
}

HUB_TITLE = {
    "/online-juku/": "大学受験のオンライン塾｜選び方・費用・比較・時期別ガイド（第85弾）",
    "/study-guides/": "再受験・高1高2・定期テスト・保護者の学習ガイド（第85弾）",
    "/hikaku/": "1科目だけ・乗り換え・退会・面談の比較ガイド（第85弾）",
    "/juku/": "再受験・既卒・仮面浪人・定期テスト・総合型推薦の塾ガイド（第85弾）",
    "/specialty/": "国公立大学の推薦・総合型選抜対策（第85弾）",
}


def title_of(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return html.unescape(m.group(1)).split("｜")[0]


def build_block(hub: str) -> str:
    # 第86弾: /study-guides/ のページ重量（deep #110 ≤220KB）を守るため、
    # 一覧は <li> を並べずインラインのリンク列にして、導入の一文も外す。
    items = []
    for u in HUBS[hub]:
        p = PUBLIC / u.strip("/") / "index.html"
        label = title_of(p)
        items.append(f'<a href="{u}">{html.escape(label)}</a>')
    return (
        MARK_START
        + f'<section id="s85-hub-links"><h2>{html.escape(HUB_TITLE[hub])}</h2>'
        + '<p class="s85-link-list">' + "・".join(items) + "</p></section>"
        + MARK_END
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    n = 0
    for hub, _urls in HUBS.items():
        p = PUBLIC / hub.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        block = build_block(hub)
        if MARK_START in raw:
            new = re.sub(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), lambda _m: block, raw, count=1, flags=re.S)
        else:
            i = raw.rfind("</main>")
            new = raw[:i] + block + raw[i:]
        if new != raw:
            n += 1
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print("hub-links updated:", n)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
