#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r236: LINE導線に加えて「電話でもかけられる」導線をサイト全体へ行き渡らせる。

背景：電話番号 090-8473-2403 は公開済みで、r27 のスティッキーバー
（電話＋LINE）と /contact/ の「入口1 電話で相談する」は既に全ページ級に
入っていた。監査（2026-12-12）の結果、不足は次の4点だった。

  1. ヘッダーのCTAがLINEのみ（全699ページ）
  2. フッターに電話番号リンクがない（全699ページ）
  3. 記事ページ末尾の .cta-box がLINEボタン＋/contact/ リンクのみで
     電話の選択肢がない（492ページ・523ボックス）
  4. /materials/roadmap/ にスティッキーバー自体がない（r229 の新規ページ）

あわせて /about/naming/ の本文に残っていた「電話での受付はしていない」
という旧表記（同ページの構造化データは既に電話受付ありで、自己矛盾して
いた）を、電話受付ありの実態に合わせて最小限で直す。

冪等：各挿入には data-tel-cta の印を付け、印がある箇所は二重に入れない。
文言ルール：無料相談は45分が正本／受付時間は月〜金 10:00〜21:00・
土 10:00〜18:00・日曜休み（/contact/ の既存表記と同一）。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / "public"
TEL = "tel:09084732403"
HOURS = "月〜金 10:00〜21:00／土 10:00〜18:00／日曜休み"

HEADER_TEL_DOMINANT = (
    '<a class="nav-cta" href="tel:09084732403" data-tel-cta="header" '
    'style="background:#fff;color:#182d40;border:1px solid #182d40;margin-left:8px">'
    "電話で相談</a>"
)
HEADER_TEL_MINOR = (
    '<a class="header-cta" href="tel:09084732403" data-tel-cta="header" '
    'style="background:#fff;color:#182d40;border:1px solid #182d40">'
    "電話で相談</a>"
)
FOOTER_TEL_DOMINANT = (
    "<p>電話での無料相談（45分）："
    '<a href="tel:09084732403" data-tel-cta="footer">090-8473-2403</a>'
    f"（受付時間：{HOURS}）</p>"
)
FOOTER_TEL_MINOR = (
    ' <a href="tel:09084732403" data-tel-cta="footer">電話 090-8473-2403</a>'
)
CTA_BOX_TEL = (
    "<p>電話での相談もできます："
    '<a href="tel:09084732403" data-tel-cta="cta-box">090-8473-2403</a>'
    f"（無料相談45分・受付時間：{HOURS}）</p>"
)
ROADMAP_STICKY = (
    '<div class="r27-sticky-bar">'
    '<a class="r27-tel" href="tel:09084732403" data-tel-cta="sticky-materials-roadmap">'
    '<span class="r27-tel-main">電話で無料相談</span>'
    '<span class="r27-tel-sub">090-8473-2403</span></a>'
    '<a class="r27-sticky" href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener" '
    'data-line-cta="sticky-materials-roadmap">'
    '<span class="r27-sticky-main">LINEで無料相談（登録1分）</span>'
    '<span class="r27-sticky-sub">東大卒が直接返信・勧誘なし</span></a></div>'
)

RE_NAV_CTA = re.compile(r'<a[^>]*class="nav-cta"[^>]*>無料相談を申し込む</a>')
RE_NAV_CTA_404 = re.compile(r'<a class="nav-cta" href="/contact/">無料受験診断</a>')
RE_HEADER_CTA = re.compile(r'<a[^>]*class="header-cta"[^>]*>.*?</a>', re.S)
RE_FOOTER_ANCHOR = "<p>黒田塾｜講師：黒田清友（東京大学教育学部卒・黒田塾代表）</p>"
RE_FOOTER_ANCHOR_V2 = "<p>黒田塾｜講師：黒田清友（東京大学教育学部卒）</p>"
RE_FOOTER_LINE = re.compile(
    r'<a href="https://lin\.ee/VKV65IQ"[^>]*>公式LINE @670gzfpd ↗</a>'
)
RE_BTN = re.compile(r'<a[^>]*class="btn[^"]*"[^>]*>.*?</a>', re.S)

# /about/naming/ の旧表記（電話受付なし）の置換。いずれも同ページ内に
# 実際に存在する文字列だけを対象にする。
NAMING_FIXES = [
    (
        "<li>オンライン専業で教室・校舎はない。所在地への来訪や電話での受付はしていない</li>",
        "<li>オンライン専業で教室・校舎はない。所在地への来訪受付はしていない（電話での相談は受け付けている）</li>",
    ),
    (
        "問い合わせは、このサイトのフォーム・メール・公式LINE（@670gzfpd）のみ",
        "問い合わせは、このサイトのフォーム・メール・公式LINE（@670gzfpd）・電話（090-8473-2403）",
    ),
    (
        "<li>教室への来訪・電話での受付は行っていない</li>",
        "<li>教室への来訪受付は行っていない（電話での相談は受け付けている）</li>",
    ),
    (
        "所在地への来訪や電話での受付は行っていません。",
        "所在地への来訪受付は行っていません（電話での相談は受け付けています）。",
    ),
]


def add_header(html: str, stats: dict) -> str:
    if 'data-tel-cta="header"' in html:
        return html
    m = RE_NAV_CTA.search(html) or RE_NAV_CTA_404.search(html)
    if m:
        stats["header_dominant"] += 1
        return html[: m.end()] + HEADER_TEL_DOMINANT + html[m.end():]
    m = RE_HEADER_CTA.search(html)
    if m:
        stats["header_minor"] += 1
        return html[: m.end()] + HEADER_TEL_MINOR + html[m.end():]
    stats["header_miss"] += 1
    return html


def add_footer(html: str, stats: dict) -> str:
    if 'data-tel-cta="footer"' in html:
        return html
    if RE_FOOTER_ANCHOR in html:
        stats["footer_dominant"] += 1
        return html.replace(RE_FOOTER_ANCHOR, RE_FOOTER_ANCHOR + FOOTER_TEL_DOMINANT, 1)
    if RE_FOOTER_ANCHOR_V2 in html:
        stats["footer_dominant"] += 1
        return html.replace(RE_FOOTER_ANCHOR_V2, RE_FOOTER_ANCHOR_V2 + FOOTER_TEL_DOMINANT, 1)
    m = RE_FOOTER_LINE.search(html)
    if m:
        stats["footer_minor"] += 1
        return html[: m.end()] + FOOTER_TEL_MINOR + html[m.end():]
    stats["footer_miss"] += 1
    return html


def add_cta_box_tel(html: str, stats: dict) -> str:
    """<div class="cta-box"> ... </div>（入れ子 div を数えて対応）ごとに、
    電話段落をボタンの直後（無ければ閉じタグの直前）へ入れる。"""
    out = []
    pos = 0
    needle = '<div class="cta-box">'
    while True:
        start = html.find(needle, pos)
        if start < 0:
            out.append(html[pos:])
            break
        # 対応する </div> を探す
        depth = 0
        i = start
        end = -1
        while i < len(html):
            nxt_open = html.find("<div", i)
            nxt_close = html.find("</div>", i)
            if nxt_close < 0:
                break
            if 0 <= nxt_open < nxt_close:
                depth += 1
                i = nxt_open + 4
            else:
                depth -= 1
                i = nxt_close + len("</div>")
                if depth == 0:
                    end = i
                    break
        if end < 0:  # 対応が取れない場合はそのまま出す
            out.append(html[pos:])
            break
        block = html[start:end]
        out.append(html[pos:start])
        if "tel:09084732403" not in block:
            btn = RE_BTN.search(block)
            if btn:
                block = block[: btn.end()] + CTA_BOX_TEL + block[btn.end():]
            else:
                block = block[: -len("</div>")] + CTA_BOX_TEL + "</div>"
            stats["cta_box"] += 1
        out.append(block)
        pos = end
    return "".join(out)


def main() -> int:
    stats = {
        "header_dominant": 0, "header_minor": 0, "header_miss": 0,
        "footer_dominant": 0, "footer_minor": 0, "footer_miss": 0,
        "cta_box": 0, "sticky": 0, "naming": 0, "files_changed": 0,
    }
    for path in sorted(PUBLIC.rglob("*.html")):
        html = path.read_text(encoding="utf-8")
        orig = html
        html = add_header(html, stats)
        html = add_footer(html, stats)
        html = add_cta_box_tel(html, stats)
        rel = path.relative_to(PUBLIC).as_posix()
        if rel == "materials/roadmap/index.html" and "r27-sticky-bar" not in html:
            html = html.replace("</body>", ROADMAP_STICKY + "</body>", 1)
            stats["sticky"] += 1
        if rel == "about/naming/index.html":
            for old, new in NAMING_FIXES:
                if old in html:
                    html = html.replace(old, new)
                    stats["naming"] += 1
        if html != orig:
            path.write_text(html, encoding="utf-8")
            stats["files_changed"] += 1
    print(stats)
    return 0


if __name__ == "__main__":
    sys.exit(main())
