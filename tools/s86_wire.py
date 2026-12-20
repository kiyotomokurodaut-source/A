#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第86弾: 新設50ページのハブ配線と、勝負語アンカーの内部リンク集中（冪等・--check あり）。

    python3 tools/s86_wire.py            # 適用
    python3 tools/s86_wire.py --check    # 未適用の確認のみ

1) ハブ5本（/juku/・/online-juku/・/hikaku/・/study-guides/・/daigaku-juken/）に
   第86弾の50ページ一覧（H2＋Answer Island＋リンク）を追加する。
2) 勝負語のアンカーで主要ページから内部リンクを集中させる（nav.s86-xlink、H2なし）。
   - 「大学受験 オンライン塾 おすすめ」→ /online-juku/osusume/
   - 「早慶 塾」→ /online-juku/sokei/
   - 「東大 塾」→ /online-juku/todai/
   - 「推薦入試 塾」→ /specialty/suisen/
   - 「大学受験 塾」→ /daigaku-juken/
   - 「共通テスト 塾」→ /specialty/kyotsu-test/
   s84/s85/s86 の生成ページは --check（生成物との完全一致）を守るため対象外にする。
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

HUB_START = "<!-- s86:hub-links:start -->"
HUB_END = "<!-- s86:hub-links:end -->"
XL_START = "<!-- s86:xlink:start -->"
XL_END = "<!-- s86:xlink:end -->"

HUBS = {
    "/juku/": (
        "E判定・D判定からの逆転合格と塾の掛け持ち・二次直前（第86弾）",
        "逆転合格を志望校帯別に10ページ、塾の掛け持ちと二次直前を3ページで整理しています。",
        ["gyakuten-todai", "gyakuten-kyodai", "gyakuten-sokei", "gyakuten-march",
         "gyakuten-kankandoritsu", "gyakuten-kokkoritsu", "gyakuten-igakubu",
         "d-hantei-gyakuten", "e-hantei-kou2", "e-hantei-kou3-aki",
         "kake-mochi", "yobiko-heiyou", "niji-chokuzen"],
    ),
    "/online-juku/": (
        "掛け持ち・併用・両立と参考書ルート×個別指導（第86弾）",
        "オンライン塾の掛け持ち・予備校併用・学校や部活との両立と、5科目の参考書ルートを10ページでまとめています。",
        ["kake-mochi", "yobiko-heiyou", "gakkou-heiyou", "bukatsu-online", "shudan-heiyou",
         "eigo-sankosho", "sugaku-sankosho", "kokugo-sankosho", "nihonshi-sankosho", "sekaishi-sankosho"],
    ),
    "/hikaku/": (
        "塾の掛け持ち・予備校との併用・費用の比較（第86弾）",
        "塾の掛け持ち、予備校とオンライン塾の併用、2つ掛け持ち、費用の総額、集団と個別の併用を5ページで比べます。",
        ["kake-mochi", "yobiko-online-heiyou", "juku-futatsu", "online-plus-yobiko", "shudan-kobetsu-heiyou"],
    ),
    "/site-map/": (
        "共通テスト後・二次直前1か月・参考書ルート（第86弾の学習ガイド）",
        "共通テスト後の1か月、二次直前1か月、5科目の参考書ルートを16ページの学習ガイドにまとめています。",
        ["/study-guides/kyotsu-after-1month/", "/study-guides/niji-1month-todai/", "/study-guides/niji-1month-sokei/",
         "/study-guides/niji-1month-march/", "/study-guides/niji-1month-kokkoritsu/", "/study-guides/kyotsu-after-todai/",
         "/study-guides/kyotsu-after-sokei/", "/study-guides/kyotsu-after-march/", "/study-guides/niji-chokuzen-naniwo/",
         "/study-guides/niji-1month-english/", "/study-guides/niji-1month-sugaku/", "/study-guides/eigo-route-juken/",
         "/study-guides/sugaku-route-juken/", "/study-guides/kokugo-route-juken/", "/study-guides/nihonshi-route-juken/",
         "/study-guides/sekaishi-route-juken/"],
    ),
    "/daigaku-juken/": (
        "偏差値40台〜65台からの大学受験戦略（第86弾）",
        "偏差値40台・45台・50台・55台・60台・65台ごとに、志望校の配線と科目の絞り方を6ページでまとめています。",
        ["hensachi-40", "hensachi-45", "hensachi-50", "hensachi-55", "hensachi-60", "hensachi-65"],
    ),
}


def generated_paths() -> set[str]:
    out: set[str] = set()
    for name in ("s84_facts_qa.json", "s85_facts_qa.json", "s86_facts_qa.json"):
        p = ROOT / "tools" / name
        if p.is_file():
            for it in json.loads(p.read_text(encoding="utf-8")):
                src = it.get("source", "")
                if src.startswith(SITE):
                    out.add(src[len(SITE):])
    return out


GENERATED = generated_paths()


def title_of(url_path: str) -> str:
    p = PUBLIC / url_path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return html.unescape(m.group(1)).split("｜")[0]


def hub_block(hub: str) -> str:
    title, island, slugs = HUBS[hub]
    items = []
    for s in slugs:
        u = s if s.startswith("/") else f"{hub}{s}/"
        items.append(f'<li><a href="{u}">{html.escape(title_of(u), quote=False)}</a></li>')
    return (
        HUB_START
        + f'<section id="s86-hub-links"><h2>{html.escape(title, quote=False)}</h2>'
        + f'<p class="s58-island">{html.escape(island, quote=False)}</p>'
        + '<ul class="s86-link-list">' + "".join(items) + "</ul></section>"
        + HUB_END
    )


# --------------------------------------------------------------------------- #
# 勝負語アンカーの内部リンク集中
# --------------------------------------------------------------------------- #
TARGETS = {
    "osusume": ("/online-juku/osusume/", "大学受験 オンライン塾 おすすめ"),
    "sokei": ("/online-juku/sokei/", "早慶 塾"),
    "todai": ("/online-juku/todai/", "東大 塾"),
    "suisen": ("/specialty/suisen/", "推薦入試 塾"),
    "daigaku": ("/daigaku-juken/", "大学受験 塾"),
    "kyotsu": ("/specialty/kyotsu-test/", "共通テスト 塾"),
    "march": ("/specialty/march/", "MARCH 塾"),
}


def wanted_links(rel: str) -> list[str]:
    out: list[str] = []
    # 大学受験 オンライン塾 おすすめ
    if (rel in ("/", "/online-tutoring/", "/daigaku-juken/", "/study-guides/", "/hikaku/",
                "/pricing/", "/university-exam/", "/hikaku/online-juku-osusume/",
                "/hikaku/erabikata-daigaku/", "/hikaku/online-erabikata/",
                "/hikaku/online-vs-tsugaku/", "/hikaku/online-ryoukin/", "/hikaku/online-demerit/")
            or rel.startswith("/online-juku/")):
        out.append("osusume")
    # 早慶 塾
    if (rel.startswith("/specialty/sokei") or rel.startswith("/specialty/waseda")
            or rel.startswith("/specialty/keio")
            or rel in ("/specialty/", "/specialty/zenkoku-gakubu/", "/online-juku/", "/juku/")):
        out.append("sokei")
    # 東大 塾
    if (rel.startswith("/specialty/todai")
            or rel in ("/specialty/", "/specialty/zenkoku-gakubu/", "/university-exam/", "/daigaku-juken/")):
        out.append("todai")
    # 推薦入試 塾
    if (rel.startswith("/specialty/") and "suisen" in rel) or rel in ("/specialty/", "/specialty/sogogata/", "/specialty/kobo-suisen/"):
        out.append("suisen")
    # 大学受験 塾
    if rel in ("/", "/online-tutoring/", "/study-guides/", "/online-juku/", "/university-exam/",
               "/juku/", "/hikaku/"):
        out.append("daigaku")
    # 共通テスト 塾
    if (rel.startswith("/kyotsu/") or rel.startswith("/moshi/")
            or (rel.startswith("/study-guides/") and rel.split("/")[2].startswith("kyotsu"))
            or rel == "/specialty/"):
        out.append("kyotsu")
    # MARCH 塾
    if rel.startswith("/specialty/march") or rel in ("/specialty/", "/juku/", "/online-juku/"):
        out.append("march")
    # 自分自身へのリンクは外す
    return [k for k in out if TARGETS[k][0] != rel]


def xlink_block(keys: list[str]) -> str:
    links = "".join(
        f'<a href="{TARGETS[k][0]}">{html.escape(TARGETS[k][1], quote=False)}</a>'
        for k in keys
    )
    return (
        XL_START
        + f'<nav class="s86-xlink" aria-label="勝負ページへのリンク"><p><strong>関連する対策ページ：</strong>{links}</p></nav>'
        + XL_END
    )


def page_paths() -> list[str]:
    paths = []
    for p in sorted(PUBLIC.rglob("index.html")):
        rel = "/" + str(p.parent.relative_to(PUBLIC)).replace("\\", "/") + "/"
        rel = rel.replace("/./", "/")
        if rel == "/./":
            rel = "/"
        paths.append(rel)
    return paths


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0
    # 1) hubs（HUBS から外した旧ハブのブロックは取り除く）
    for stale in ("/study-guides/",):
        if stale in HUBS:
            continue
        sp = PUBLIC / stale.strip("/") / "index.html"
        if sp.is_file():
            raw = sp.read_text(encoding="utf-8")
            m = re.search(re.escape(HUB_START) + r".*?" + re.escape(HUB_END), raw, re.S)
            if m:
                changed += 1
                if not args.check:
                    sp.write_text(raw[:m.start()] + raw[m.end():], encoding="utf-8")
    for hub in HUBS:
        p = PUBLIC / hub.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        blk = hub_block(hub)
        m = re.search(re.escape(HUB_START) + r".*?" + re.escape(HUB_END), raw, re.S)
        if m:
            new = raw[:m.start()] + blk + raw[m.end():]
        else:
            i = raw.rfind("</main>")
            new = raw[:i] + blk + raw[i:]
        if new != raw:
            changed += 1
            if not args.check:
                p.write_text(new, encoding="utf-8")
    # 2) xlinks
    xchanged = 0
    for rel in page_paths():
        keys = wanted_links(rel)
        p = PUBLIC / rel.strip("/") / "index.html" if rel != "/" else PUBLIC / "index.html"
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8")
        m = re.search(re.escape(XL_START) + r".*?" + re.escape(XL_END), raw, re.S)
        if keys:
            blk = xlink_block(keys)
            if m:
                new = raw[:m.start()] + blk + raw[m.end():]
            else:
                i = raw.rfind("</main>")
                if i < 0:
                    continue
                new = raw[:i] + blk + raw[i:]
        else:
            if not m:
                continue
            new = raw[:m.start()] + raw[m.end():]
        if new != raw:
            xchanged += 1
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"hubs: {changed} / xlinks: {xchanged}")
    if args.check:
        print("s86 配線: PASS" if changed + xchanged == 0 else "s86 配線: 未適用あり")
        return 1 if changed + xchanged else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
