#!/usr/bin/env python3
"""d143: SpeakableSpecification のない無料ツール・データページに WebPage ノードを足す。

speakable は WebPage/Article のプロパティなので、WebApplication/Dataset を mainEntity に持つ
WebPage を1ブロック追加する（@id = canonical#webpage）。冪等。
"""
from __future__ import annotations
import argparse, html, json, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
PAGES = ["data/kyotsu-heikinten", "tools/benkyo-keikaku", "tools/eiken-kyotsu-checker", "tools/juku-erabi-scorecard",
         "tools/juku-kirikae-shindan", "tools/kyotsu-jikan-planner", "tools/kyotsu-keisha-calc", "tools/nijishiken-gyakuten"]
MARK = "<!-- d143:webpage -->"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for rel in PAGES:
        path = PUB / rel / "index.html"
        raw = path.read_text(encoding="utf-8")
        raw = re.sub(re.escape(MARK) + r'<script type="application/ld\+json">.*?</script>\n', "", raw, flags=re.S) if MARK in raw else raw
        orig = path.read_text(encoding="utf-8")
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', raw).group(1)
        title = html.unescape(re.search(r"<title>([^<]+)</title>", raw).group(1)).strip()
        desc = re.search(r'<meta name="description" content="([^"]*)"', raw)
        main_id = None
        for b in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', raw, re.S):
            d = json.loads(b)
            for n in (d.get("@graph", [d]) if isinstance(d, dict) else d):
                if n.get("@type") in ("WebApplication", "Dataset"):
                    main_id = n.get("@id")
        sel = ["h1", ".answer-box"] if 'class="answer-box"' in raw else ["h1", "main p"]
        node = {"@context": "https://schema.org", "@type": "WebPage", "@id": canon + "#webpage", "url": canon,
                "name": title, "inLanguage": "ja",
                "isPartOf": {"@id": "https://kurodaschool.jp/#website"},
                "speakable": {"@type": "SpeakableSpecification", "cssSelector": sel}}
        if desc:
            node["description"] = html.unescape(desc.group(1))
        if main_id:
            node["mainEntity"] = {"@id": main_id}
        block = MARK + '<script type="application/ld+json">' + json.dumps(node, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
        new = raw.replace("</head>", block + "</head>", 1)
        if new != orig:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d143 tool_speakable: 更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
