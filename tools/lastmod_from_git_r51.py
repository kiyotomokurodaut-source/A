#!/usr/bin/env python3
"""r51: sitemap lastmod の実更新日化。

現状は一括生成ツールの実行日が全ページの last-modified に広がり、sitemap の
lastmod が直近3日に集中している。各ページについて git 履歴を辿り、
「生成ブロック（r27/r28 CTA・関連リンク・著者欄・日付行）を除いた <main> 本文」
が最後に実際に変わったコミットの日付を、そのページの編集上の更新日とする。

反映先（3点を必ず揃える。build.py --check が dateModified と meta の一致を要求）:
- <meta name="last-modified">
- JSON-LD の dateModified（旧 meta 値と一致するもの）
- byline の「更新日：」表記

datePublished より前にはしない（clamp）。未来日にはしない。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = date(2026, 11, 30)  # JST の実行日

GEN_BLOCK = re.compile(
    r"<!--\s*r\d+:[^>]*?:start\s*-->.*?<!--\s*r\d+:[^>]*?:end\s*-->", re.S)
JUMP_LINKS = re.compile(
    r'<nav aria-label="関連ページ" class="jump-links">.*?</nav>', re.S)
BYLINE = re.compile(r'<p class="byline">.*?</p>', re.S)
FINAL_CTA = re.compile(
    r'<section aria-labelledby="r27-cta-title">.*?</section>', re.S)
MAIN_RE = re.compile(r"<main[^>]*>(.*)</main>", re.S)
META_RE = re.compile(
    r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>'
    r'|<meta name="last-modified" content="(\d{4}-\d{2}-\d{2})">')
PUB_RE = re.compile(r'"datePublished":"(\d{4}-\d{2}-\d{2})"')


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                          text=True).stdout


def stripped_main(blob: str) -> str | None:
    m = MAIN_RE.search(blob)
    if not m:
        return None
    body = m.group(1)
    body = GEN_BLOCK.sub("", body)
    body = JUMP_LINKS.sub("", body)
    body = BYLINE.sub("", body)
    body = FINAL_CTA.sub("", body)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"\s+", " ", body)
    return body.strip()


def editorial_date2(rel: str) -> str | None:
    """新しい順に走査し、本文が次の（古い）コミットと異なる最初のコミットの日付。

    日付は %ct（UNIX時刻）を Asia/Tokyo に変換して求める（VM の UTC 日付に引きずられない）。
    """
    from datetime import datetime
    from zoneinfo import ZoneInfo

    log = git("log", "--format=%H %ct", "--follow", "--", rel)
    commits = []
    for ln in log.strip().splitlines():
        if not ln.strip():
            continue
        h, ts = ln.split(" ", 1)
        d = datetime.fromtimestamp(int(ts), ZoneInfo("Asia/Tokyo")).date().isoformat()
        commits.append([h, d])
    if not commits:
        return None
    bodies: list[str | None] = []
    for h, _ in commits:
        blob = git("show", f"{h}:{rel}")
        bodies.append(stripped_main(blob) if blob else None)
    for i in range(len(commits) - 1):
        if bodies[i] != bodies[i + 1]:
            return commits[i][1]
    return commits[-1][1]


def jp(d: str) -> str:
    y, m, dd = d.split("-")
    return f"{int(y)}年{int(m)}月{int(dd)}日"


def main() -> int:
    sitemap = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8")
    urls = re.findall(r"<loc>https://kurodaschool\.jp(/[^<]*)</loc>", sitemap)
    changed, skipped = [], []
    dist_before, dist_after = Counter(), Counter()
    for u in urls:
        rel = "public" + u + "index.html" if u != "/" else "public/index.html"
        path = ROOT / rel
        if not path.exists():
            skipped.append((u, "file missing"))
            continue
        html = path.read_text(encoding="utf-8")
        mm = META_RE.search(html)
        if not mm:
            skipped.append((u, "no last-modified meta"))
            continue
        old = mm.group(1) or mm.group(2)
        dist_before[old] += 1
        new = editorial_date2(rel)
        if new is None:
            skipped.append((u, "no git history"))
            dist_after[old] += 1
            continue
        pub = PUB_RE.search(html)
        if pub and new < pub.group(1):
            new = pub.group(1)
        if new > TODAY.isoformat():
            new = TODAY.isoformat()
        dist_after[new] += 1
        if new == old:
            continue
        html = html.replace(
            f'<meta content="{old}" name="last-modified"/>',
            f'<meta content="{new}" name="last-modified"/>', 1)
        html = html.replace(
            f'<meta name="last-modified" content="{old}">',
            f'<meta name="last-modified" content="{new}">', 1)
        n_dm = html.count(f'"dateModified":"{old}"')
        html = html.replace(f'"dateModified":"{old}"', f'"dateModified":"{new}"')
        # byline の更新日表記（存在する場合のみ）
        html, n_by = re.subn(r"(｜更新日：)[0-9]+年[0-9]+月[0-9]+日",
                             lambda m: m.group(1) + jp(new), html, count=1)
        path.write_text(html, encoding="utf-8")
        changed.append((u, old, new, n_dm, n_by))
    print(f"pages={len(urls)} changed={len(changed)} skipped={len(skipped)}")
    for s in skipped:
        print("  SKIP:", s)
    print("before:", dict(sorted(dist_before.items())))
    print("after :", dict(sorted(dist_after.items())))
    for c in changed:
        print("  ", c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
