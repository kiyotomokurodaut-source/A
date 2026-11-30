#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第48弾: LINEプリフィル導線（/assets/line-cta-s48.js・.css）を全ページに配る。

    python3 tools/s48_line_cta.py            # 適用
    python3 tools/s48_line_cta.py --check    # 適用状況の点検のみ

* 初期hrefはHTMLの https://lin.ee/VKV65IQ のまま（JS失敗時も飛べる）。
  JSが動くときだけ oaMessage のプリフィルURLへ差し替える。
* 固定バーは既存の .r27-sticky を使う（二重に作らない）。同じページに
  .ks-line-fixed が残っていて二重表示になる場合は、r27側に寄せて取り除く。
* noindex ページ（404など）には入れない。

何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

START = "<!-- s48:line-cta:start -->"
END = "<!-- s48:line-cta:end -->"
BLOCK = (START
         + '<link rel="stylesheet" href="/assets/line-cta-s48.css"/>'
         + '<script defer src="/assets/line-cta-s48.js"></script>'
         + END)

KS_RE = re.compile(r'<a class="ks-line-fixed"[^>]*>.*?</a>', re.S)

# r27 と同じく、法務・プライバシーには固定バーを置かない
NO_BAR = {"/legal/", "/privacy/", "/materials/terms/"}


def route(path: Path) -> str:
    rel = path.relative_to(PUBLIC).as_posix()
    if rel == "index.html":
        return "/"
    return "/" + rel[: -len("index.html")] if rel.endswith("/index.html") else "/" + rel


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed, problems, bars, dedup = 0, [], 0, []
    for path in sorted(PUBLIC.rglob("index.html")):
        raw = path.read_text(encoding="utf-8")
        url = route(path)
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', raw):
            continue
        new = raw
        if START not in new:
            if "</head>" not in new:
                problems.append(f"{url}: </head> なし")
                continue
            new = new.replace("</head>", BLOCK + "</head>", 1)
        # 二重の固定バーを解消（r27-sticky があれば ks-line-fixed を外す）
        if 'class="r27-sticky"' in new and 'class="ks-line-fixed"' in new:
            new = KS_RE.sub("", new)
            dedup.append(url)
        if args.check:
            if START not in new:
                problems.append(f"{url}: s48モジュールなし")
            if (url not in NO_BAR and 'class="r27-sticky"' not in new
                    and 'class="s48-bar' not in new):
                problems.append(f"{url}: 固定バーなし")
        elif new != raw:
            path.write_text(new, encoding="utf-8")
            changed += 1
        if 'class="r27-sticky"' in new:
            bars += 1

    print(f"s48 LINE導線: 更新 {changed} ページ / 固定バー {bars} / "
          f"二重バー解消 {len(dedup)}件")
    if dedup:
        print("  解消:", ", ".join(dedup))
    if problems:
        print(f"  問題 {len(problems)}件")
        for p in problems[:20]:
            print("   -", p)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
