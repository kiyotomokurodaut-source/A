#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d117（2026-12-05）: 学習ガイドに「公的な情報源」の1行を足す（82観点の46番）。

    python3 tools/d117_sources.py           # 適用（何度実行しても同じ結果）
    python3 tools/d117_sources.py --check   # 適用が残っていれば 1 を返す

- 大学・官公庁の公式ページへのリンクが1本もない学習ガイドだけが対象。
- 使うURLは、サイト内ですでに使われている公式ページだけ（新しいURLを推測で作らない）。
- 題名と本文の語から、内容に合う情報源を最大2本選ぶ。合うものがなければ足さない。
- 本文は書き換えない（FAQ の直前に1段落を置くだけ）。更新日は動かさない。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

MARK = "<!-- d117:sources -->"
SRC = {
    "todai": ("https://www.u-tokyo.ac.jp/ja/admissions/", "東京大学 入学案内（公式）"),
    "kyodai": ("https://www.kyoto-u.ac.jp/ja/admissions", "京都大学 入試・高大連携（公式）"),
    "keio": ("https://www.keio.ac.jp/ja/admissions/", "慶應義塾 入試情報（公式）"),
    "hitotsubashi": ("https://juken.hit-u.ac.jp/admission/info/guidelines/index.html", "一橋大学の入試情報（公式）"),
    "hosei": ("https://nyushi.hosei.ac.jp/nyushi/guide/", "法政大学 入試要項・入試ガイド（公式）"),
    "kyotsu": ("https://www.dnc.ac.jp/kyotsu/", "大学入試センター 大学入学共通テスト（公式）"),
    "senbatsu": ("https://www.mext.go.jp/a_menu/koutou/senbatsu/1346785.htm", "文部科学省 大学入学者選抜実施要項（公式）"),
    "gakushuuhi": ("https://www.mext.go.jp/b_menu/toukei/chousa03/gakushuuhi/kekka/k_detail/mext_00002.html",
                   "文部科学省「令和5年度子供の学習費調査」"),
    "toritsu": ("https://www.kyoiku.metro.tokyo.lg.jp/admission/high_school/", "東京都教育委員会 都立高校入試（公式）"),
    "cs": ("https://www.mext.go.jp/a_menu/shotou/new-cs/", "文部科学省 学習指導要領（公式）"),
}
# (情報源, 題名で見る語, 本文で見る語)
RULES = [
    ("todai", r"東大|東京大学", None),
    ("kyodai", r"京大|京都大学", None),
    ("keio", r"慶應|慶応", None),
    ("hitotsubashi", r"一橋", None),
    ("hosei", r"法政", None),
    ("kyotsu", r"共通テスト|共テ|センター試験", r"共通テスト"),
    ("senbatsu", r"推薦|総合型|AO|入試方式|選抜|出願|評定|調査書", None),
    ("toritsu", r"都立|高校受験|内申", None),
    ("gakushuuhi", r"費用|料金|月謝|いくら|学費", None),
    ("cs", r"教科書|単元|学習指導要領|小学生|中学生|算数|中1|中2|中3", None),
    ("senbatsu", None, r"大学受験|一般選抜"),
    ("cs", None, r"中学受験|高校受験|定期テスト"),
]
OFFICIAL = re.compile(r'href="https?://[^"]*(\.go\.jp|\.ac\.jp|\.lg\.jp)')


def main_of(raw: str) -> str:
    m = re.search(r"<main.*?</main>", raw, re.S)
    return m.group(0) if m else ""


def pick(title: str, text: str) -> list[str]:
    out: list[str] = []
    for key, t_re, b_re in RULES:
        if key in out:
            continue
        if (t_re and re.search(t_re, title)) or (b_re and re.search(b_re, text)):
            out.append(key)
        if len(out) == 2:
            break
    return out


def block(keys: list[str]) -> str:
    links = "・".join(f'<a href="{SRC[k][0]}" rel="noopener" target="_blank">{SRC[k][1]}</a>' for k in keys)
    return (f'<p class="d117-sources">{MARK}公的な情報源：{links}'
            "（制度・日程・配点は、必ず最新の公表資料で確認してください）</p>")


CT_MARK = "<!-- d117:contact -->"
CT_BLOCK = (f'<section id="other-ways">{CT_MARK}<h2>LINE以外の連絡方法</h2>'
            '<p>LINEを使っていない方は、電話またはメールでも無料相談を受け付けています。'
            '授業中は電話に出られないことがあるため、つながらないときはメールでご連絡ください。</p>'
            '<ul><li>電話：<a data-ga-event="phone_click" href="tel:09084732403">090-8473-2403</a></li>'
            '<li>メール：<a href="mailto:kiyotomokurodaut@gmail.com">kiyotomokurodaut@gmail.com</a></li>'
            '<li>LINE：<a href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">黒田塾の公式アカウント</a></li></ul></section>')


def contact(check: bool) -> int:
    f = PUBLIC / "contact" / "index.html"
    raw = f.read_text(encoding="utf-8")
    if CT_MARK in raw or '<section id="contact-faq">' not in raw:
        return 0
    if not check:
        f.write_text(raw.replace('<section id="contact-faq">', CT_BLOCK + '<section id="contact-faq">', 1), encoding="utf-8")
    return 1


def run(check: bool) -> int:
    n = 0  # 問い合わせページの電話は r124 が追加済みのため contact() は使わない
    for f in sorted((PUBLIC / "study-guides").glob("*/index.html")):
        raw = f.read_text(encoding="utf-8")
        if MARK in raw:
            continue
        main = main_of(raw)
        if not main or OFFICIAL.search(main):
            continue
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        title = m.group(1) if m else ""
        main_t = re.sub(r'<div class="summary-box d118-trust">.*?</div>|<section id="kuroda-way">.*?</section>', "", main, flags=re.S)
        text = re.sub(r"<[^>]+>", "", main_t)  # d118 の共通枠の語では選ばない
        keys = pick(title.split("｜黒田塾")[0], text)
        if not keys:
            continue
        anchor = next((a for a in ('<section id="faq">', '<section id="summary">', "</main>") if a in raw), None)
        if anchor is None:
            continue
        n += 1
        if not check:
            f.write_text(raw.replace(anchor, block(keys) + anchor, 1), encoding="utf-8")
    print(f"d117 sources: {'未適用' if check else '追加'} {n}件")
    return 1 if check and n else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    raise SystemExit(run(ap.parse_args().check))
