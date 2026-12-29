#!/usr/bin/env python3
"""d127（2026-12-29）: 構造化データと画面の食い違いを直す。

1. FAQPage に載っているのに画面に出ていない質問（約300問・約260ページ）を、
   同じ質問と回答のまま画面にも出す（Google の構造化データの指針: マークアップした
   内容はページ上に見えていること）。新しい文言は作らず、JSON-LD の質問と回答だけを使う。
   置き場所は本文の終わり（</main> の直前、なければ最初の <footer の直前）。
2. /contact/ だけ EducationalOrganization の openingHoursSpecification の説明文が
   ほかの全ページと違っていたので、全ページ共通の定義に揃える（組織の定義を1つに）。

使い方:
    python3 tools/d127_schema_visible.py           # 適用
    python3 tools/d127_schema_visible.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

from seo_deep_audit_r32 import visible_text  # noqa: E402

MARK, END = "<!-- d127:faq -->", "<!-- /d127:faq -->"
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
ORG_ID = "https://kurodaschool.jp/#organization"


def faq_items(raw: str) -> list[tuple[str, str]]:
    out = []
    for js in LD.findall(raw):
        try:
            d = json.loads(js)
        except ValueError:
            continue
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        for n in nodes if isinstance(nodes, list) else []:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                for it in n.get("mainEntity", []):
                    q = it.get("name", "")
                    a = (it.get("acceptedAnswer") or {}).get("text", "")
                    if q and a:
                        out.append((q, a))
    return out


def fix_faq(raw: str) -> str:
    base = re.sub(re.escape(MARK) + r".*?" + re.escape(END) + r"\n?", "", raw, flags=re.S)
    if "FAQPage" not in base:
        return base
    text = visible_text(base)
    hidden = []
    for q, a in faq_items(base):
        if re.sub(r"\s", "", q) not in text and q not in [h[0] for h in hidden]:
            hidden.append((q, a))
    if not hidden:
        return base
    items = "".join(
        f'<details class="answer-box"><summary>{html.escape(q, quote=False)}</summary>'
        f"<p>{html.escape(a, quote=False)}</p></details>"
        for q, a in hidden
    )
    block = (f'{MARK}<section id="d127-faq" aria-labelledby="d127-faq-h"><h2 id="d127-faq-h">'
             f"あわせて多い質問</h2>{items}</section>{END}\n")
    if "</main>" in base:
        return base.replace("</main>", block + "</main>", 1)
    if "<footer" in base:
        return base.replace("<footer", block + "<footer", 1)
    return base


def common_org() -> dict | None:
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    for js in LD.findall(raw):
        d = json.loads(js)
        for n in d.get("@graph", [d]) if isinstance(d, dict) else []:
            if isinstance(n, dict) and n.get("@id") == ORG_ID and len(n) > 2:
                return n
    return None


def fix_contact(raw: str, org: dict) -> str:
    want = org.get("openingHoursSpecification")
    if not want:
        return raw

    def sub(m: re.Match) -> str:
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        hit = False
        for n in d.get("@graph", [d]) if isinstance(d, dict) else []:
            if isinstance(n, dict) and n.get("@id") == ORG_ID and "openingHoursSpecification" in n \
                    and n["openingHoursSpecification"] != want:
                n["openingHoursSpecification"] = want
                hit = True
        if not hit:
            return m.group(0)
        return ('<script type="application/ld+json">'
                + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>")

    return LD.sub(sub, raw)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = []
    org = common_org()
    for f in sorted(PUBLIC.rglob("index.html")):
        raw = f.read_text(encoding="utf-8")
        new = fix_faq(raw)
        if f.parent.name == "contact" and f.parent.parent == PUBLIC and org:
            new = fix_contact(new, org)
        if new != raw:
            changed.append(f)
            if not a.check:
                f.write_text(new, encoding="utf-8")
    print(f"d127 schema_visible: {'未適用' if a.check else '更新'} {len(changed)}ページ")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
