#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r56 follow-up: /juku/ の FAQPage 順序ドリフト修正＋残り2ページの編集。

/juku/ は従来から可視FAQと JSON-LD の並び順がずれていた（r51 で東大塾
ページでも同型の修正を実施）。可視側の順序に JSON-LD を合わせる。
あわせて r56_edits.py が juku の検証で停止したため未実施だった
kyotsu_test / sogogata の編集を実行する。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import r51_head_kw as R51  # noqa: E402
import r56_edits as E  # noqa: E402


def juku_faq_order() -> None:
    rel = "juku"
    p, html = R51.load(rel)
    start = html.index('<section id="faq">')
    end = html.index("</section>", start)
    sec = html[start:end]
    visible = [
        (re.sub(r"<[^>]+>", "", q).strip(), re.sub(r"<[^>]+>", "", a).strip())
        for q, a in re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", sec, re.S)
    ]
    m, data, node = R51.find_faqpage(html)
    assert node is not None, "juku: FAQPage missing"
    by_q = {e["name"]: e for e in node["mainEntity"]}
    assert set(by_q) == {q for q, _ in visible}, "juku: FAQ question sets differ"
    node["mainEntity"] = [by_q[q] for q, _ in visible]
    html = R51.put_graph(html, m, data)
    R51.save(p, html)
    R51.verify_faq_sync(rel)


def main() -> int:
    juku_faq_order()
    E.kyotsu_test()
    E.sogogata()
    print("r56 fix done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
