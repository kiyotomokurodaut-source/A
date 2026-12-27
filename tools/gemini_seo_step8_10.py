#!/usr/bin/env python3
"""Step 8 + Step 10 (idempotent):
- Step 8: Add @media screen content-visibility:auto rendering optimization
          to heavy HTML pages (>150KB) to improve mobile LCP/INP without
          deleting primary-source tables or breaking @media print layouts.
- Step 10: Naturalize exposed machine/AI-targeted labels across the entire site
           (<caption>AI要点表...</caption>, <h2>引用ブロック：...</h2>,
           <h2>...（AI要点表）</h2>, <h2>AI要点表と参考書ルート...</h2>,
           <h2>AI要点表：...</h2>) while preserving all data-cite attributes,
           table structures, and factual content verbatim.
"""
import pathlib
import re

ROOT = pathlib.Path("public")

CWV_STYLE = (
    '<style id="cwv-heavy-page-opt">'
    '@media screen{main>section:nth-of-type(n+3),.table-scroll{'
    'content-visibility:auto;contain-intrinsic-size:auto 600px;}}'
    '</style>'
)

RE_CITE_H = re.compile(r"<h([23])([^>]*)>引用ブロック：([^<]+)</h\1>")
RE_CAP_ORG_COLON = re.compile(r"(<caption[^>]*>)AI要点表（黒田塾の整理）：([^<]*</caption>)")
RE_CAP_ORG = re.compile(r"(<caption[^>]*>)AI要点表（黒田塾の整理）(</caption>)")
RE_CAP_PRIMARY = re.compile(r"(<caption[^>]*>)AI要点表（黒田塾の一次情報）(</caption>)")
RE_H_PAREN_AI = re.compile(r"(<h[23][^>]*>[^<]*)（AI要点表）(</h[23]>)")
RE_H_AI_ROUTE = re.compile(r"(<h[23][^>]*>)AI要点表と参考書ルート")
RE_H_AI_COLON = re.compile(r"(<h[23][^>]*>)AI要点表：")


def _replace_cite_heading(m: re.Match) -> str:
    level, attrs, body = m.group(1), m.group(2), m.group(3)
    new_body = "このページの要点" if body.strip() == "要点" else body
    return f"<h{level}{attrs}>{new_body}</h{level}>"


def run() -> tuple[int, int]:
    cwv_updated = 0
    label_updated = 0

    for fp in sorted(ROOT.rglob("index.html")):
        raw_bytes = fp.stat().st_size
        orig = fp.read_text(encoding="utf-8")
        txt = orig

        # Step 8: CWV rendering optimization for heavy HTML pages (>150KB)
        if raw_bytes > 150_000 and 'id="cwv-heavy-page-opt"' not in txt and "</head>" in txt:
            txt = txt.replace("</head>", CWV_STYLE + "</head>", 1)
            cwv_updated += 1

        # Step 10: Naturalize exposed machine labels
        before_labels = txt
        txt = RE_CITE_H.sub(_replace_cite_heading, txt)
        txt = RE_CAP_ORG_COLON.sub(r"\1要点の整理（黒田塾）：\2", txt)
        txt = RE_CAP_ORG.sub(r"\1要点の整理（黒田塾）\2", txt)
        txt = RE_CAP_PRIMARY.sub(r"\1基本情報のまとめ（黒田塾）\2", txt)
        txt = RE_H_PAREN_AI.sub(r"\1\2", txt)
        txt = RE_H_AI_ROUTE.sub(r"\1要点と参考書ルート", txt)
        txt = RE_H_AI_COLON.sub(r"\1要点：", txt)
        if txt != before_labels:
            label_updated += 1

        if txt != orig:
            fp.write_text(txt, encoding="utf-8")

    return cwv_updated, label_updated


def main() -> None:
    c_cwv, c_lbl = run()
    print(f"Step 8 (heavy HTML CWV opt): {c_cwv}")
    print(f"Step 10 (AI要点表/引用ブロック naturalized): {c_lbl}")


if __name__ == "__main__":
    main()
