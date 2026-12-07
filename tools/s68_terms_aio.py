#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第68弾: /terms/（受験用語辞典）に「このページの要点」と SpeakableSpecification を入れる。

    python3 tools/s68_terms_aio.py            # 実行（冪等）
    python3 tools/s68_terms_aio.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

aio #64（全ページの SpeakableSpecification）が /terms/ の1ページだけ未実装で WARN だった。
他のページは `cssSelector: ["h1", ".summary-box"]` を WebPage に持っているが、
/terms/ には .summary-box（要点ボックス）自体が無かったため、揃えて入れられる状態になっていない。
ここでは本文の要点を4行で足し、同じセレクタで Speakable を宣言する。

変えるのは /terms/ の本文冒頭（要点ボックス）と WebPage の speakable だけ。
title・H1・用語の定義・料金・日付は変えない。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
PAGE = PUBLIC / "terms" / "index.html"

MARK = "<!-- s68:terms-summary -->"

# 直後の <p class="intro">（導入文の2段落目）の後ろに入れる
ANCHOR = "</p>\n<section><h2>推薦・選抜の仕組み</h2>"

BOX = (
    MARK
    + '<div class="summary-box"><strong>このページの要点</strong><ul>'
    "<li>掲載しているのは、募集要項・学校の説明・塾の面談で実際に出てくる用語です</li>"
    "<li>各用語は「定義→詳しい説明→よくある誤解→黒田塾の見解」の順で書いています</li>"
    "<li>評定平均・出願要件・日程などの基準は大学と年度で変わるため、最後は募集要項で確認します</li>"
    "<li>言葉の意味を取り違えると、方式の選択や併願の組み方を誤ります</li>"
    "</ul></div>"
)

SPEAKABLE_KEY = '"speakable":'


def add_speakable(html: str) -> str:
    """WebPage ノードに speakable を足す。"""
    obj = {
        "@type": "SpeakableSpecification",
        "cssSelector": ["h1", ".summary-box"],
    }
    node_id = '"@id":"https://kurodaschool.jp/terms/#webpage"'
    i = html.find(node_id)
    if i < 0:
        raise SystemExit("/terms/ の WebPage ノードが見つからない")
    # ノードの終わり（次の "},{" まで）を探す
    end = html.find('},{"@type"', i)
    if end < 0:
        raise SystemExit("WebPage ノードの終端が見つからない")
    node = html[i:end]
    node_start = html.rfind("{", 0, i + 1)
    node = html[node_start:end]
    if SPEAKABLE_KEY in node:
        return html
    # inLanguage の直後に入れる（他のページと同じ並び）
    key = '"inLanguage":"ja"'
    j = node.find(key)
    if j < 0:
        raise SystemExit("inLanguage が見つからない")
    at = node_start + j + len(key)
    ins = "," + json.dumps("speakable", ensure_ascii=False) + ":" + json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return html[:at] + ins + html[at:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    html = PAGE.read_text(encoding="utf-8")
    todo = []
    if MARK not in html:
        todo.append("summary-box")
    if SPEAKABLE_KEY not in html:
        todo.append("speakable")
    if args.check:
        print(f"/terms/: 未適用 {todo if todo else 'なし'}")
        return 1 if todo else 0

    if "summary-box" in todo:
        if ANCHOR not in html:
            raise SystemExit("要点ボックスの挿入位置（intoro 直後の見出し）が見つからない")
        html = html.replace(ANCHOR, "</p>\n" + BOX + "<section><h2>推薦・選抜の仕組み</h2>", 1)
    if "speakable" in todo:
        html = add_speakable(html)
    PAGE.write_text(html, encoding="utf-8")
    print(f"/terms/: 適用 {todo if todo else 'なし（既に適用済み）'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
