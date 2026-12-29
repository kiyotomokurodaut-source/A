#!/usr/bin/env python3
"""d153: 入口ページのFAQに、公式発表で確かめた日程の質問を1問ずつ足す（表示＋FAQPage構造化データ）。冪等。"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from d131_guides_enrich import bump  # noqa: E402

PUB = Path(__file__).resolve().parent.parent / "public"

ITEMS = {
    "kyotsu": (
        "2027年（令和9年度）の共通テストはいつですか？",
        "本試験は2027年1月16日（土）・17日（日）、追・再試験は1月23日（土）・24日（日）です（大学入試センターの発表で、2026年12月29日に確認）。試験場と時間割は、受験票と大学入試センターの案内で確かめてください。",
        ("大学入試センターの発表", "https://www.dnc.ac.jp/kyotsu/shiken_jouhou/r9/"),
    ),
    "university-exam": (
        "2027年度の国公立大学の二次試験（個別試験）はいつですか？",
        "国立大学協会が示す2027年度の日程では、出願期間は1月25日（月）から2月3日（水）、前期日程の試験は2月25日（木）から、後期日程の試験は3月12日（金）以降です。合格発表は前期が3月6日（土）から10日（水）、後期が3月20日（土）から24日（水）の間で、大学・学部によって日程が違うため、志望校の募集要項で確かめてください（2026年12月29日に確認）。",
        ("国立大学協会が示す2027年度の日程", "https://www.janu.jp/exam/"),
    ),
    "chugaku-juken": (
        "2027年の東京都内の中学受験は、いつから始まりますか？",
        "東京都の令和9年度都内私立中学校入学者選抜実施要項では、願書の受付は2027年1月10日（日）以降、入学試験は2月1日（月）以降に始まります。都立中学校（一般枠募集）の検査は2月3日（水）、合格発表は2月9日（火）です（2026年12月29日に確認）。学校ごとの試験日と出願の締切は、各学校の募集要項で確かめてください。",
        ("令和9年度都内私立中学校入学者選抜実施要項", "https://www.my.metro.tokyo.lg.jp/w/116-20261007-270259131"),
    ),
}


def visible(rel: str, q: str, a: str, link: str) -> str:
    a_html = a.replace(link[0], f'<a href="{link[1]}" rel="noopener" target="_blank">{link[0]}</a>', 1) if link else a
    ms, me = f"<!-- d153:{rel} -->", f"<!-- /d153:{rel} -->"
    return ms + f'<details class="answer-box"><summary>{q}</summary><p>{a_html}</p></details>' + me


def apply(rel: str, raw: str) -> str:
    q, a, link = ITEMS[rel]
    ms, me = f"<!-- d153:{rel} -->", f"<!-- /d153:{rel} -->"
    block = visible(rel, q, a, link)
    if ms in raw:
        i, j = raw.index(ms), raw.index(me) + len(me)
        raw = raw[:i] + block + raw[j:]
    else:
        h = re.search(r"<h2[^>]*>[^<]*よくある質問[^<]*</h2>", raw)
        if not h:
            raise SystemExit(f"d153: {rel} にFAQ見出しがない")
        sec_end = raw.index("</section>", h.end())
        last = raw.rfind("</details>", h.end(), sec_end)
        if last < 0:
            raise SystemExit(f"d153: {rel} のFAQが details 形式でない")
        pos = last + len("</details>")
        raw = raw[:pos] + block + raw[pos:]

    def fix_ld(m: re.Match) -> str:
        js = m.group(1)
        d = json.loads(js)
        seps = next((sp for sp in ((",", ":"), (", ", ": ")) if json.dumps(d, ensure_ascii=False, separators=sp) == js), None)
        if seps is None:
            return m.group(0)
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        hit = False
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                ents = [e for e in n["mainEntity"] if e.get("name") != q]
                ents.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
                n["mainEntity"] = ents
                hit = True
        return m.group(0).replace(js, json.dumps(d, ensure_ascii=False, separators=seps)) if hit else m.group(0)

    new = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, raw, flags=re.S)
    if f'"name": "{q}"' not in new and f'"name":"{q}"' not in new:
        raise SystemExit(f"d153: {rel} のFAQPageに追加できなかった")
    return new


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for rel in ITEMS:
        p = PUB / rel / "index.html"
        raw = p.read_text(encoding="utf-8")
        new = apply(rel, raw)
        if new != raw:
            new = bump(new)
            changed += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
    print(f"d153 hub_faq: {'未適用' if a.check else '更新'} {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
