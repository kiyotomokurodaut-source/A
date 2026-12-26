#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r548 転換強化（B）:
- CTR対象11ページのFAQ末尾に「個別相談へ寄せる1問」を追加（可視FAQとFAQPage JSON-LDの両方）。
  ※ winter-chugakusei は末尾が相談寄せQのため対象外。
- terms/kamen-ronin-term は冒頭部（前1/3）にLINE CTAがなかったため、summary-box直後に早期CTAを追加。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "public"

A_PLAIN = (
    "はい。黒田塾の45分の無料面談で、現在の状況と志望校から次にやることを整理できます。"
    "相談だけでも歓迎で、無理な勧誘はしません。返信は原則24時間以内です。公式LINEから申し込めます。"
)
A_HTML = (
    "はい。黒田塾の45分の無料面談で、現在の状況と志望校から次にやることを整理できます。"
    "相談だけでも歓迎で、無理な勧誘はしません。返信は原則24時間以内です。"
    '公式LINEの<a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a>から申し込めます。'
)

FAQ_ADD: dict[str, str] = {
    "study-guides/kyotsu-2027-yoso": "自分の学年と志望校だと、共通テスト対策は何から始めればいいですか？",
    "terms/chosasho": "自分の評定や活動記録だと、推薦でどう見られるか相談できますか？",
    "specialty/hokudai": "北海道大学の目標点の置き方を、自分の模試結果で相談できますか？",
    "terms/tangan": "単願にするか併願にするか、自分の場合はどう判断すればいいですか？",
    "specialty/shinshu": "信州大学の学部選びと配点の見方を相談できますか？",
    "terms/keisha-haiten": "傾斜配点のある大学で、自分の得意科目をどう生かすか相談できますか？",
    "study-guides/kyutei-towa": "旧帝大を目指せるかどうか、現在の成績で相談できますか？",
    "terms/kamen-ronin-term": "仮面浪人を続けるかやめるか、自分の状況で相談できますか？",
    "terms/nijidankai-senbatsu": "自分の志望校に二段階選抜があるか、受け方とあわせて相談できますか？",
    "study-guides/todai-border": "自己採点の結果で、東大の出願をどう判断すればいいですか？",
    "specialty/ritsumeikan": "立命館大学の方式選びを、自分の得意科目で相談できますか？",
}

MARK = "r548-faq"


def add_faq(html: str, q: str) -> tuple[str, bool]:
    if MARK in html:
        return html, False
    # --- visible FAQ ---
    m = re.search(r'<section id="faq">', html)
    if not m:
        return html, False
    end = html.find("</section>", m.start())
    if end < 0:
        return html, False
    visible = f'<h3>{q}</h3><p>{A_HTML}</p><!-- {MARK} -->'
    html = html[:end] + visible + html[end:]
    # --- JSON-LD FAQPage ---
    ld_q = json.dumps(
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": A_PLAIN}},
        ensure_ascii=False, separators=(",", ":"),
    )
    fi = html.find('"@type":"FAQPage"')
    if fi < 0:
        return html, False
    seg = html[fi:]
    mm = re.search(
        r'(\{"@type":"Question"(?:(?!\{"@type":"Question").)*?"acceptedAnswer":\{"@type":"Answer","text":"(?:[^"\\]|\\.)*"\}\})(\]\})',
        seg, re.S,
    )
    if not mm:
        return html, False
    seg = seg[: mm.start()] + mm.group(1) + "," + ld_q + mm.group(2) + seg[mm.end():]
    html = html[:fi] + seg
    return html, True


def main() -> int:
    done, skipped = [], []
    for rel, q in FAQ_ADD.items():
        p = PUB / rel / "index.html"
        h = p.read_text(encoding="utf-8")
        new, ok = add_faq(h, q)
        if ok:
            p.write_text(new, encoding="utf-8")
            done.append(rel)
        else:
            skipped.append(rel)
    # early CTA for kamen-ronin-term
    p = PUB / "terms/kamen-ronin-term/index.html"
    h = p.read_text(encoding="utf-8")
    if "r548-early-cta" not in h:
        anchor = "</div><!-- r374c -->"
        assert anchor in h
        cta = (
            '<p class="r548-early-cta" id="r548-early-cta">仮面浪人を続けるか迷ったら、'
            '<a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a>'
            "（45分の無料面談・相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信）で、"
            "単位と受験の両立の組み方を整理できます。</p>"
        )
        h = h.replace(anchor, "</div>" + cta + "<!-- r374c -->", 1)
        p.write_text(h, encoding="utf-8")
        done.append("terms/kamen-ronin-term (early CTA)")
    print("done:", *done, sep="\n  ")
    print("skipped:", skipped)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
