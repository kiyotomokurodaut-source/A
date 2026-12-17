#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第80弾（2026-12-17）: 全ページの技術的欠陥を全数検査する（手順書 P0-02 / QAゲート相当）。

    python3 tools/s80_tech_audit.py            # 点検して結果を表示（書かない）
    python3 tools/s80_tech_audit.py --json out.json
    python3 tools/s80_tech_audit.py --check    # 欠陥が1件でもあれば exit 1

検査する観点（public/ 配下の全HTML・sitemap.xml が対象）
  1. sitemap.xml の <loc> に画像URL（.webp/.png/.jpg/.gif/.svg）が混入していないか
  2. sitemap.xml の <loc> にクエリ付きURL（?print= 等）・fragment が混入していないか
  3. sitemap.xml の <loc> の重複、lastmod の欠落、public の実ページとの差分
  4. 空セル（<td></td>・空白のみ・&nbsp; のみ／<th> も同じ）
  5. <title> の欠落・重複・表示幅 66 超
  6. rel="canonical" の欠落・複数・自己参照でない・相対URL
  7. <h1> が 0 個または 2 個以上のページ
  8. JSON-LD（application/ld+json）の構文エラー・必須キー欠落
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
BASE = "https://kurodaschool.jp"
IMG_EXT = (".webp", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".avif")

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
CANON_RE = re.compile(r"<link[^>]+rel=[\"']?canonical[\"']?[^>]*>", re.I)
HREF_RE = re.compile(r"href=[\"']([^\"']*)[\"']", re.I)
H1_RE = re.compile(r"<h1\b[^>]*>(.*?)</h1>", re.S | re.I)
CELL_RE = re.compile(r"<(td|th)\b([^>]*)>(.*?)</\1>", re.S | re.I)
LDJSON_RE = re.compile(
    r"<script[^>]+type=[\"']application/ld\+json[\"'][^>]*>(.*?)</script>", re.S | re.I
)
LOC_RE = re.compile(r"<loc>\s*([^<]*?)\s*</loc>", re.I)
LASTMOD_RE = re.compile(r"<lastmod>\s*([^<]*?)\s*</lastmod>", re.I)


def display_width(text: str) -> int:
    """SERPでの表示幅（全角=2・半角=1）。"""
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def strip_tags(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html)


def page_url(path: Path) -> str:
    rel = path.parent.relative_to(PUBLIC)
    return "/" if str(rel) == "." else f"/{rel}/"


def audit_sitemap(findings: dict) -> dict:
    sm = PUBLIC / "sitemap.xml"
    out = {"urls": 0, "image_urls": [], "query_urls": [], "dups": [], "no_lastmod": [],
           "missing_page": [], "extra_page": []}
    if not sm.exists():
        findings["sitemap"].append("sitemap.xml が存在しない")
        return out
    raw = sm.read_text(encoding="utf-8")
    locs = LOC_RE.findall(raw)
    out["urls"] = len(locs)
    seen = collections.Counter(locs)
    for u, n in seen.items():
        if n > 1:
            out["dups"].append(f"{u} x{n}")
    for u in locs:
        low = u.lower().split("?")[0]
        if low.endswith(IMG_EXT):
            out["image_urls"].append(u)
        if "?" in u or "#" in u:
            out["query_urls"].append(u)
    # lastmod（<url> 単位で欠落を数える）
    for block in re.findall(r"<url>.*?</url>", raw, re.S | re.I):
        loc = LOC_RE.search(block)
        if loc and not LASTMOD_RE.search(block):
            out["no_lastmod"].append(loc.group(1))

    pages = {BASE + page_url(p) for p in PUBLIC.rglob("index.html")}
    # noindex ページは sitemap に載らないので差分から除く
    noindex = set()
    for p in PUBLIC.rglob("index.html"):
        head = p.read_text(encoding="utf-8", errors="ignore")[:6000]
        if re.search(r"<meta[^>]+name=[\"']robots[\"'][^>]*noindex", head, re.I):
            noindex.add(BASE + page_url(p))
    locset = set(locs)
    out["missing_page"] = sorted(pages - locset - noindex)
    out["extra_page"] = sorted(locset - pages)

    if out["image_urls"]:
        findings["sitemap"].append(f"<loc> に画像URL {len(out['image_urls'])}件: {out['image_urls'][:3]}")
    if out["query_urls"]:
        findings["sitemap"].append(f"<loc> にクエリ付きURL {len(out['query_urls'])}件: {out['query_urls'][:3]}")
    if out["dups"]:
        findings["sitemap"].append(f"<loc> の重複 {len(out['dups'])}件: {out['dups'][:3]}")
    if out["no_lastmod"]:
        findings["sitemap"].append(f"lastmod 欠落 {len(out['no_lastmod'])}件")
    if out["missing_page"]:
        findings["sitemap"].append(f"sitemap 未収録の実ページ {len(out['missing_page'])}件: {out['missing_page'][:3]}")
    if out["extra_page"]:
        findings["sitemap"].append(f"実ページに無い loc {len(out['extra_page'])}件: {out['extra_page'][:3]}")
    return out


def audit_page(path: Path, findings: dict, titles: dict, stats: dict) -> None:
    rel = path.relative_to(ROOT).as_posix()
    url = page_url(path)
    html = path.read_text(encoding="utf-8")
    is_404 = url == "/404.html" or path.name == "404.html"

    # --- title ---
    m = TITLE_RE.search(html)
    title = m.group(1).strip() if m else ""
    if not is_404:
        if not title:
            findings["title"].append(f"{url} title なし")
        else:
            titles.setdefault(title, []).append(url)
            w = display_width(title)
            stats["max_title_width"] = max(stats["max_title_width"], w)
            if w > 66:
                findings["title"].append(f"{url} 表示幅{w}（66超）: {title}")

    # --- canonical ---
    if not is_404:
        cans = CANON_RE.findall(html)
        if not cans:
            findings["canonical"].append(f"{url} canonical なし")
        else:
            if len(cans) > 1:
                findings["canonical"].append(f"{url} canonical {len(cans)}個")
            hrefs = [HREF_RE.search(c) for c in cans]
            hrefs = [h.group(1) for h in hrefs if h]
            expect = BASE + url
            if len(set(hrefs)) > 1:
                findings["canonical"].append(f"{url} canonical が複数URL: {hrefs}")
            for h in hrefs:
                if not h.startswith("http"):
                    findings["canonical"].append(f"{url} canonical が相対URL: {h}")
                elif h.rstrip("/") != expect.rstrip("/"):
                    findings["canonical"].append(f"{url} canonical が自己参照でない: {h}")

    # --- h1 ---
    h1s = H1_RE.findall(html)
    if not is_404:
        if len(h1s) == 0:
            findings["h1"].append(f"{url} h1 0個")
        elif len(h1s) > 1:
            findings["h1"].append(f"{url} h1 {len(h1s)}個")

    # --- 空セル ---
    empty = []
    for tag, attrs, body in CELL_RE.findall(html):
        text = strip_tags(body).replace("&nbsp;", " ").replace("\u3000", " ").strip()
        if not text and not re.search(r"<(img|picture|svg|br)\b", body, re.I):
            empty.append(f"<{tag}{attrs[:40]}>")
    if empty:
        findings["empty_cell"].append(f"{url} ({len(empty)}個) {empty[:2]}")

    # --- JSON-LD ---
    for i, block in enumerate(LDJSON_RE.findall(html), 1):
        try:
            data = json.loads(block)
        except json.JSONDecodeError as e:
            snippet = re.sub(r"\s+", " ", block.strip())[:80]
            findings["ldjson"].append(f"{url} #{i} 構文エラー {e.msg} (line {e.lineno}): {snippet}")
            continue
        items = data if isinstance(data, list) else [data]
        for it in items:
            if not isinstance(it, dict) or "@context" not in it:
                findings["ldjson"].append(f"{url} #{i} @context なし")
        expanded = []
        for it in items:
            if isinstance(it, dict) and isinstance(it.get("@graph"), list):
                expanded.extend(it["@graph"])
            else:
                expanded.append(it)
        items = expanded
        for item in items:
            if not isinstance(item, dict):
                findings["ldjson"].append(f"{url} #{i} オブジェクトでない: {type(item).__name__}")
                continue
            t = item.get("@type")
            if not t:
                findings["ldjson"].append(f"{url} #{i} @type なし")
            elif not is_404:
                stats["ldjson_types"][t if isinstance(t, str) else ",".join(map(str, t))] += 1
    del rel


def page_urls() -> dict[str, Path]:
    out = {}
    for p in PUBLIC.rglob("index.html"):
        rel = p.parent.relative_to(PUBLIC)
        out["/" if str(rel) == "." else f"/{rel.as_posix()}/"] = p
    return out


def audit_links(findings: dict, stats: dict) -> dict:
    """内部リンクグラフ（オーファン・被リンク数）と、リンク先の実在（404）。"""
    pages = page_urls()
    inbound = collections.Counter()
    out = {"pages": len(pages), "broken": [], "orphans": [], "weak": [], "key": {}}
    A_RE = re.compile(r"<a\s[^>]*href=\"([^\"]*)\"", re.I)
    for url, path in pages.items():
        html = path.read_text(encoding="utf-8")
        noindex = bool(re.search(r'<meta[^>]+name="robots"[^>]+noindex', html[:6000], re.I))
        for href in A_RE.findall(html):
            if href.startswith(("http://", "https://", "//", "mailto:", "tel:", "#", "javascript:", "data:")):
                continue
            clean = href.split("#")[0].split("?")[0]
            if not clean:
                continue
            if not clean.startswith("/"):
                out["broken"].append(f"{url} → {href}（相対URL）")
                continue
            target = PUBLIC / clean.lstrip("/")
            if target.is_file():
                continue  # PDFなどの実ファイル
            turl = clean if clean.endswith("/") else clean + "/"
            if turl in pages:
                if turl != url:
                    inbound[turl] += 1
            else:
                out["broken"].append(f"{url} → {href}")
    if out["broken"]:
        findings["links"].append(f"内部リンクのリンク先が無い（404）: {len(out['broken'])}件: {out['broken'][:3]}")
    out["orphans"] = sorted(u for u in pages if inbound[u] == 0 and u != "/")
    if out["orphans"]:
        findings["links"].append(f"オーファン（被内部リンク0）: {len(out['orphans'])}件: {out['orphans'][:5]}")
    out["weak"] = sorted((inbound[u], u) for u in pages if inbound[u] < 2)
    if out["weak"]:
        findings["links"].append(f"被内部リンク1本以下: {len(out['weak'])}件: {[u for n, u in out['weak'][:5]]}")
    for key in ("/todai-juku/", "/specialty/sokei-juku/", "/specialty/march-juku/",
                "/specialty/march/", "/online-tutoring/", "/pricing/", "/contact/"):
        out["key"][key] = inbound[key]
        if inbound[key] < 50:
            findings["links"].append(f"主要ページの被内部リンクが少ない: {key} {inbound[key]}本")
    stats["inbound_total"] = sum(inbound.values())
    stats["inbound"] = inbound
    return out


def bigrams(text: str) -> set[str]:
    s = re.sub(r"[\s｜|・、。:：!！?？「」\-–—（）()]", "", text)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def audit_title_similarity(findings: dict, titles: dict[str, list[str]], stats: dict) -> dict:
    """題名の類似度（｜黒田塾 を除いた 2-gram Jaccard）。"""
    def clean(t: str) -> str:
        return re.sub(r"\s*｜黒田塾\s*$", "", t).strip()

    tt = {urls[0]: clean(t) for t, urls in titles.items()}
    grams = {u: bigrams(t) for u, t in tt.items()}
    heads = collections.defaultdict(list)
    for u, t in tt.items():
        heads[t.split("｜")[0].strip()].append(u)
    dup_heads = {h: us for h, us in heads.items() if len(us) > 1}
    for h, us in dup_heads.items():
        findings["title"].append(f"題名の主語が同じ: 「{h}」→ {us}")

    def cluster(u: str) -> str:
        parts = [x for x in u.strip("/").split("/") if x]
        return parts[0] if parts else "/"

    pairs = []
    cross = []
    us = sorted(tt)
    for i, a in enumerate(us):
        for b in us[i + 1:]:
            A, B = grams[a], grams[b]
            if not A or not B:
                continue
            j = len(A & B) / len(A | B)
            if j >= 0.71:
                pairs.append((round(j, 3), a, b))
                if cluster(a) != cluster(b):
                    cross.append((round(j, 3), a, b))
    for j, a, b in cross:
        findings["title"].append(f"別系列で題名が似ている（{j}）: {a} / {b}")
    return {"pairs_over_071": len(pairs), "cross_cluster": len(cross), "dup_heads": len(dup_heads),
            "top": sorted(pairs, reverse=True)[:5]}


def audit_robots(findings: dict) -> dict:
    path = PUBLIC / "robots.txt"
    if not path.exists():
        findings["robots"].append("robots.txt が無い")
        return {}
    raw = path.read_text(encoding="utf-8")
    need = ["Allow: /", "Sitemap: https://kurodaschool.jp/sitemap.xml",
            "Disallow: /*?*print=", "Disallow: /*?*plan=", "Disallow: /*?*sheet=",
            "Disallow: /*?*utm_", "Disallow: /*?*source=", "Disallow: /*?*topic="]
    missing = [n for n in need if n not in raw]
    if missing:
        findings["robots"].append(f"robots.txt に無い行: {missing}")
    if re.search(r"^Disallow: /$", raw, re.M):
        findings["robots"].append("robots.txt が全ページを Disallow している")
    return {"lines": len(raw.splitlines()), "missing": missing}


ABOUT_NEEDS = {
    "編集方針の節": "id=\"editorial-policy\"",
    "募集要項を正本とする": "募集要項を正本",
    "数値の時点明記": "時点",
    "誤りの連絡窓口": "訂正連絡の窓口",
    "大学二次試験レベルの理科は対象外": "大学二次試験レベルの物理",
    "利益相反（BOOTH自社販売）": "利益相反",
}


def audit_about(findings: dict) -> dict:
    path = PUBLIC / "about" / "index.html"
    if not path.exists():
        findings["about"].append("/about/ が無い")
        return {}
    raw = path.read_text(encoding="utf-8")
    got = {k: (v in raw) for k, v in ABOUT_NEEDS.items()}
    for k, ok in got.items():
        if not ok:
            findings["about"].append(f"/about/ に無い: {k}")
    return got


PILLARS = {"/todai-juku/": 5, "/specialty/sokei-juku/": 5, "/specialty/march-juku/": 5,
           "/specialty/march/": 5}


def audit_pillars(findings: dict) -> dict:
    out = {}
    for url, min_faq in PILLARS.items():
        path = PUBLIC / url.strip("/") / "index.html"
        raw = path.read_text(encoding="utf-8")
        cites = len(re.findall(r"data-cite=", raw))
        asof = raw.count("時点")
        vis = [re.sub(r"<[^>]+>", "", s).strip()
               for s in re.findall(r'<details class="answer-box"><summary>(.*?)</summary>', raw, re.S)]
        out[url] = {"data_cite": cites, "as_of": asof, "faq": len(vis)}
        if cites < 1:
            findings["cite"].append(f"{url}: data-cite が無い")
        if asof < 1:
            findings["cite"].append(f"{url}: 時点の明記が無い")
        if len(vis) < min_faq:
            findings["cite"].append(f"{url}: FAQ {len(vis)}問（{min_faq}問未満）")
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        if m:
            data = json.loads(m.group(1))
            faq = next((n for n in data.get("@graph", []) if n.get("@type") == "FAQPage"), None)
            names = [x["name"] for x in (faq or {}).get("mainEntity", [])]
            if names != vis:
                findings["cite"].append(f"{url}: FAQの画面とJSON-LDが不一致")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", help="結果をJSONで書き出すパス")
    ap.add_argument("--check", action="store_true", help="欠陥があれば exit 1")
    ap.add_argument("--verbose", action="store_true", help="全件を表示")
    args = ap.parse_args()

    findings = collections.defaultdict(list)
    titles: dict[str, list[str]] = {}
    stats = {"max_title_width": 0, "ldjson_types": collections.Counter()}

    sm = audit_sitemap(findings)

    pages = sorted(PUBLIC.rglob("*.html"))
    for p in pages:
        audit_page(p, findings, titles, stats)

    for t, urls in titles.items():
        if len(urls) > 1:
            findings["title"].append(f"title 重複 x{len(urls)}: {t} → {urls[:4]}")

    link_stats = audit_links(findings, stats)
    sim = audit_title_similarity(findings, titles, stats)
    robots = audit_robots(findings)
    about = audit_about(findings)
    pillar = audit_pillars(findings)

    # 表示
    print("=== 第80弾 技術監査（public/ 全HTML + sitemap.xml） ===")
    print(f"HTML {len(pages)} / sitemap <loc> {sm['urls']} / title最大表示幅 {stats['max_title_width']}")
    print(f"JSON-LD 種別: " + ", ".join(f"{k}={v}" for k, v in stats["ldjson_types"].most_common(8)))
    labels = {
        "sitemap": "sitemap", "title": "title", "canonical": "canonical", "h1": "h1",
        "empty_cell": "空セル", "ldjson": "JSON-LD", "links": "内部リンク",
        "robots": "robots.txt", "about": "/about/", "cite": "data-cite・時点・FAQ",
    }
    print(f"内部リンク総数 {stats.get('inbound_total', 0)}本 / 題名の類似（0.71以上）{sim['pairs_over_071']}組"
          f"（同系列を除く {sim['cross_cluster']}組）")
    print("主要ページの被内部リンク: " + ", ".join(f"{k}{v}" for k, v in link_stats["key"].items()))
    total = 0
    for key in ("sitemap", "title", "canonical", "h1", "empty_cell", "ldjson", "links",
                "robots", "about", "cite"):
        items = findings[key]
        total += len(items)
        print(f"- {labels[key]}: {len(items)}件")
        for it in (items if args.verbose else items[:12]):
            print(f"    · {it}")
        if not args.verbose and len(items) > 12:
            print(f"    … 他 {len(items) - 12}件（--verbose で全件）")
    print(f"合計 {total}件")

    if args.json:
        payload = {
            "generated_by": "tools/s80_tech_audit.py",
            "pages": len(pages),
            "sitemap": sm,
            "links": {k: v for k, v in link_stats.items() if k != "inbound"},
            "titles": sim,
            "robots": robots,
            "about": about,
            "pillars": pillar,
            "findings": {k: v for k, v in findings.items()},
            "total": total,
        }
        Path(args.json).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"wrote {args.json}")

    if args.check and total:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
