#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第47弾: 本番既存3URLとローカル重複3URLを、本番の正規URLへ一本化する。

    python3 tools/merge_dup_specialty_r47.py            # 統合・削除・リンク差し替え
    python3 tools/merge_dup_specialty_r47.py --check    # 前提だけ確認（書き込みなし）

本番（origin/main）に既にある正規URLと、第46弾でローカルに作った別名URL:

    正規（残す）                                    重複（消す）
    /specialty/sokei-juku/                          /specialty/sokei-juku/
    /specialty/kyutei-juku/                         /specialty/kyutei-juku/
    /specialty/chihou-kokkouritsu-juku/             /specialty/chihou-kokkouritsu-juku/

やること:

1. 正規URLのページを origin/main の内容から public/ に置く（ローカルには未追跡）。
2. 重複ページのうち、正規ページに無い節（表・チェックリストを含む）を正規ページへ移す。
   見出し・目次・FAQ（本文とJSON-LDのFAQPageの両方）・まとめを揃える。
3. 重複ディレクトリを削除し、サイト内の参照をすべて正規URLへ差し替える。
4. 生成物（sitemap・llms・feed・facts）は build.py が正規URLから作り直す。

何度実行しても同じ結果になる（2回目以降は統合済みマーカーを見て本文を触らない）。
push はしない。
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-01"
MARK = "<!-- r47:merged -->"

# 正規URL, 重複URL, 正規ページに足す重複ページの節, まとめを移すか
MERGE = [
    {
        "canon": "sokei-juku",
        "dup": "soukei-juku",
        "label": "早慶対策の塾",
        "sections": ["sec-1", "sec-3", "sec-4", "sec-5", "sec-6"],
    },
    {
        "canon": "kyutei-juku",
        "dup": "kyuteidai",
        "label": "旧帝大対策の塾",
        "sections": ["sec-2", "sec-3", "sec-4", "sec-5", "sec-6", "sec-7", "sec-8"],
    },
    {
        "canon": "chihou-kokkouritsu-juku",
        "dup": "chihou-kokuritsu",
        "label": "地方国公立対策の塾",
        "sections": ["sec-1", "sec-2", "sec-3", "sec-4", "sec-5", "sec-6",
                     "sec-7", "sec-8"],
    },
]


def git_show(path: str) -> str:
    r = subprocess.run(["git", "show", f"origin/main:{path}"], cwd=ROOT,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"origin/main から読めません: {path}\n{r.stderr}")
    return r.stdout


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


def norm(s: str) -> str:
    return re.sub(r"[\s　]+", "", strip_tags(s)).replace("？", "?").replace("！", "!")


def section(html: str, sid: str) -> str:
    m = re.search(rf'<section id="{re.escape(sid)}">.*?</section>', html, re.S)
    if not m:
        raise SystemExit(f"section {sid} が見つかりません")
    return m.group(0)


def h2_of(block: str) -> str:
    m = re.search(r"<h2>(.*?)</h2>", block, re.S)
    return m.group(1) if m else ""


def faq_items(html: str) -> list[tuple[str, str]]:
    return re.findall(r'<details class="answer-box"><summary>(.*?)</summary>'
                      r"<p>(.*?)</p></details>", html, re.S)


def bump(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'("dateModified": ?")\d{4}-\d{2}-\d{2}"',
                 lambda m: m.group(1) + TODAY + '"', raw)
    raw = re.sub(r"公開日：(\d{4})年(\d{1,2})月(\d{1,2})日｜更新日：[\d年月日]+",
                 r"公開日：\1年\2月\3日｜更新日：2026年12月1日", raw)
    raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 '更新日：<time datetime="' + TODAY + '">2026年12月1日</time>', raw)
    return raw


def merge_page(spec: dict) -> str:
    canon_dir = PUBLIC / "specialty" / spec["canon"]
    target = canon_dir / "index.html"
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(git_show(f"public/specialty/{spec['canon']}/index.html"),
                          encoding="utf-8")
        md = git_show(f"public/specialty/{spec['canon']}/index.md")
        (canon_dir / "index.md").write_text(md, encoding="utf-8")
        print(f"canonical を配置: /specialty/{spec['canon']}/")
    raw = target.read_text(encoding="utf-8")
    if MARK in raw:
        print(f"skip（統合済み）: /specialty/{spec['canon']}/")
        return "already"

    dup_raw = (PUBLIC / "specialty" / spec["dup"] / "index.html").read_text(encoding="utf-8")

    # --- 節を移す -------------------------------------------------------- #
    blocks = []
    toc_rows = []
    for sid in spec["sections"]:
        block = section(dup_raw, sid)
        block = block.replace(f"table-specialty-{spec['dup']}", f"table-specialty-{spec['canon']}")
        block = block.replace(f"/specialty/{spec['dup']}/", f"/specialty/{spec['canon']}/")
        blocks.append(block)
        toc_rows.append(f'<li><a href="#{sid}">{h2_of(block)}</a></li>')
    moved = "".join(blocks)

    if '<section id="faq">' not in raw:
        raise SystemExit(f"faq section がありません: {spec['canon']}")
    raw = raw.replace('<section id="faq">', MARK + moved + '<section id="faq">', 1)

    # --- 目次 ------------------------------------------------------------ #
    m = re.search(r'(<nav aria-label="目次"[^>]*>.*?)(<li><a href="#faq">)', raw, re.S)
    if m:
        raw = raw[:m.start(2)] + "".join(toc_rows) + raw[m.start(2):]
    else:
        raise SystemExit(f"目次が見つかりません: {spec['canon']}")

    # --- まとめ ---------------------------------------------------------- #
    summary = section(dup_raw, "summary")
    if '<div class="cta-box">' in raw:
        raw = raw.replace('<div class="cta-box">', summary + '<div class="cta-box">', 1)
        raw = re.sub(r'(<nav aria-label="目次"[^>]*>.*?)(<li><a href="#faq">)',
                     r'\1<li><a href="#summary">まとめ</a></li>\2', raw, count=1, flags=re.S)
    else:
        raise SystemExit(f"cta-box が見つかりません: {spec['canon']}")

    # --- FAQ（本文＋JSON-LD） -------------------------------------------- #
    have = {norm(q) for q, _ in faq_items(re.search(r'<section id="faq">.*?</section>', raw, re.S).group(0))}
    added = []
    for q, a in faq_items(section(dup_raw, "faq")):
        if norm(q) in have:
            continue
        have.add(norm(q))
        added.append((q, a))
    if added:
        add_html = "".join(
            f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
            for q, a in added)
        i = raw.find('<section id="faq">')
        j = raw.find("</section>", i)
        raw = raw[:j] + add_html + raw[j:]

    def fix_graph(match: re.Match) -> str:
        data = json.loads(match.group(1))
        for node in data.get("@graph", []):
            if node.get("@type") == "FAQPage":
                names = {norm(x.get("name", "")) for x in node.get("mainEntity", [])}
                for q, a in added:
                    if norm(q) in names:
                        continue
                    node["mainEntity"].append({
                        "@type": "Question", "name": strip_tags(q),
                        "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)},
                    })
        return ('<script type="application/ld+json">'
                + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                + "</script>")

    raw = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_graph, raw,
                 count=1, flags=re.S)

    raw = bump(raw)
    target.write_text(raw, encoding="utf-8")
    print(f"merge: /specialty/{spec['canon']}/ に {len(blocks)}節・FAQ{len(added)}問を統合")
    return "merged"


def rewrite_refs(mapping: dict[str, str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    globs = ["public/**/*.html", "public/**/*.md", "public/**/*.txt", "public/**/*.json",
             "public/**/*.xml", "tools/*.py", "coordination/*.md", "coordination/*.json",
             "build.py"]
    skip_dirs = {"public/specialty/" + d for d in
                 ("sokei-juku", "kyutei-juku", "chihou-kokkouritsu-juku")}
    for g in globs:
        for p in ROOT.glob(g):
            if not p.is_file():
                continue
            rel = str(p.relative_to(ROOT))
            if any(rel.startswith(s) for s in skip_dirs):
                continue
            try:
                raw = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            new = raw
            for old, rep in mapping.items():
                new = new.replace(old, rep)
            if new != raw:
                p.write_text(new, encoding="utf-8")
                counts[rel] = counts.get(rel, 0) + 1
    return counts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if args.check:
        for spec in MERGE:
            canon = PUBLIC / "specialty" / spec["canon"] / "index.html"
            dup = PUBLIC / "specialty" / spec["dup"] / "index.html"
            print(f"{spec['canon']}: canon={'あり' if canon.exists() else 'なし'} "
                  f"dup={'あり' if dup.exists() else 'なし'}")
        return 0

    status = [merge_page(spec) for spec in MERGE]

    # 重複ディレクトリの削除
    for spec in MERGE:
        d = PUBLIC / "specialty" / spec["dup"]
        if d.exists():
            shutil.rmtree(d)
            print(f"delete: /specialty/{spec['dup']}/")

    mapping = {
        "/specialty/sokei-juku/": "/specialty/sokei-juku/",
        "/specialty/kyutei-juku/": "/specialty/kyutei-juku/",
        "/specialty/chihou-kokkouritsu-juku/": "/specialty/chihou-kokkouritsu-juku/",
    }
    counts = rewrite_refs(mapping)
    print(f"refs rewritten: {len(counts)} files, {sum(counts.values())} replacements")
    for name, n in sorted(counts.items()):
        print(f"  {name}: {n}")
    print("status:", ",".join(status))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
