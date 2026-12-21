#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第97弾: 同じ大学の重複ページを、301なしで役割分離する（津田塾大学・日本女子大学）。

    python3 tools/s97_dup_separation.py            # 適用（冪等）
    python3 tools/s97_dup_separation.py --check    # 未適用なら exit 1

対象（301・削除は行わない。正本の決定・統合は本人判断）:
  A. 津田塾大学
     大学全体の正本   /specialty/tsuda/
     学芸学部の正本   /specialty/tsuda-gakugei/
     英語（学部横断） /specialty/tsuda-eigo/
     学芸学部の英語   /specialty/tsuda-gakugei-eigo/
     推薦・総合型     /specialty/tsuda-suisen/
  B. 日本女子大学
     大学全体の正本   /specialty/nihon-joshi/
     文学部の正本     /specialty/nihon-joshi-bungaku/
     人間社会学部     /specialty/nihon-joshi-ningen-shakai/
     国語（学部横断） /specialty/nihon-joshi-kokugo/
     文学部の国語     /specialty/nihon-joshi-bungaku-kokugo/
     推薦・総合型     /specialty/nihon-joshi-suisen/
各ページの byline 直後に <!-- s97:role:start --> … <!-- s97:role:end --> の役割ボックスを置き、
日本語の役割と相互リンクを示す。更新日（meta last-modified・dateModified・可視の更新日）を TODAY にそろえる。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

START = "<!-- s97:role:start -->"
END = "<!-- s97:role:end -->"

ASIDES: dict[str, str] = {
    # ---- 津田塾大学 ----
    "/specialty/tsuda/": (
        '<p><strong>このページの役割：</strong>津田塾大学の<strong>大学全体の正本</strong>です。'
        '小平キャンパス（学芸学部）と千駄ヶ谷キャンパス（総合政策学部）の構成、'
        '英語を軸にした対策の進め方をまとめています。'
        '学芸学部の学部別対策は<a href="/specialty/tsuda-gakugei/">津田塾大学学芸学部対策</a>、'
        '英語の科目別は<a href="/specialty/tsuda-eigo/">津田塾大学 英語の塾</a>'
        '（学芸学部は<a href="/specialty/tsuda-gakugei-eigo/">津田塾大学学芸学部 英語の塾</a>）、'
        '推薦・総合型は<a href="/specialty/tsuda-suisen/">津田塾大学 推薦・総合型</a>をご覧ください。</p>'
    ),
    "/specialty/tsuda-gakugei/": (
        '<p><strong>このページの役割：</strong>津田塾大学<strong>学芸学部</strong>の'
        '<strong>学部別対策</strong>です。学芸学部5学科（英語英文学科・国際関係学科・'
        '多文化・国際協力学科・数学科・情報科学科）の方式・科目・配点を確認する順番をまとめています。'
        '大学全体の正本は<a href="/specialty/tsuda/">津田塾大学専門対策</a>、'
        '学芸学部の英語に絞ったページは<a href="/specialty/tsuda-gakugei-eigo/">'
        '津田塾大学学芸学部 英語の塾</a>をご覧ください。</p>'
    ),
    "/specialty/tsuda-eigo/": (
        '<p><strong>このページの役割：</strong>津田塾大学の<strong>英語</strong>の科目別対策'
        '（学部横断）です。学芸学部の英語に絞ったページは'
        '<a href="/specialty/tsuda-gakugei-eigo/">津田塾大学学芸学部 英語の塾</a>、'
        '大学全体の正本は<a href="/specialty/tsuda/">津田塾大学専門対策</a>をご覧ください。</p>'
    ),
    "/specialty/tsuda-gakugei-eigo/": (
        '<p><strong>このページの役割：</strong>津田塾大学<strong>学芸学部の英語</strong>に絞った'
        '科目別対策です。学部の方式・科目・配点は<a href="/specialty/tsuda-gakugei/">'
        '津田塾大学学芸学部対策</a>、学部横断の英語は'
        '<a href="/specialty/tsuda-eigo/">津田塾大学 英語の塾</a>をご覧ください。</p>'
    ),
    "/specialty/tsuda-suisen/": (
        '<p><strong>このページの役割：</strong>津田塾大学の<strong>推薦・総合型選抜</strong>の対策です。'
        '一般選抜の大学全体の正本は<a href="/specialty/tsuda/">津田塾大学専門対策</a>、'
        '学部別の対策は<a href="/specialty/tsuda-gakugei/">津田塾大学学芸学部対策</a>をご覧ください。</p>'
    ),
    # ---- 日本女子大学 ----
    "/specialty/nihon-joshi/": (
        '<p><strong>このページの役割：</strong>日本女子大学の<strong>大学全体の正本</strong>です。'
        '目白キャンパスと7学部（家政学部・文学部・人間社会学部・理学部・国際文化学部・'
        '建築デザイン学部・食科学部）の構成をまとめています。'
        '文学部は<a href="/specialty/nihon-joshi-bungaku/">日本女子大学文学部対策</a>、'
        '人間社会学部は<a href="/specialty/nihon-joshi-ningen-shakai/">日本女子大学人間社会学部対策</a>、'
        '国語は<a href="/specialty/nihon-joshi-kokugo/">日本女子大学 国語の塾</a>、'
        '推薦・総合型は<a href="/specialty/nihon-joshi-suisen/">日本女子大学 推薦・総合型</a>をご覧ください。</p>'
    ),
    "/specialty/nihon-joshi-bungaku/": (
        '<p><strong>このページの役割：</strong>日本女子大学<strong>文学部</strong>の'
        '<strong>学部別対策</strong>です。文学部3学科（日本語日本文学科・英文学科・歴史文化学科）の'
        '方式・科目・配点を確認する順番をまとめています。'
        '大学全体の正本は<a href="/specialty/nihon-joshi/">日本女子大学専門対策</a>、'
        '文学部の国語は<a href="/specialty/nihon-joshi-bungaku-kokugo/">日本女子大学文学部 国語の塾</a>、'
        '全学部の国語は<a href="/specialty/nihon-joshi-kokugo/">日本女子大学 国語の塾</a>をご覧ください。</p>'
    ),
    "/specialty/nihon-joshi-ningen-shakai/": (
        '<p><strong>このページの役割：</strong>日本女子大学<strong>人間社会学部</strong>の'
        '<strong>学部別対策</strong>です。人間社会学部（現代社会学科・社会福祉学科・教育学科・心理学科）の'
        '方式・科目・配点を確認する順番をまとめています。'
        '大学全体の正本は<a href="/specialty/nihon-joshi/">日本女子大学専門対策</a>、'
        '文学部は<a href="/specialty/nihon-joshi-bungaku/">日本女子大学文学部対策</a>をご覧ください。</p>'
    ),
    "/specialty/nihon-joshi-kokugo/": (
        '<p><strong>このページの役割：</strong>日本女子大学の<strong>国語</strong>の科目別対策'
        '（学部横断）です。文学部の国語に絞ったページは'
        '<a href="/specialty/nihon-joshi-bungaku-kokugo/">日本女子大学文学部 国語の塾</a>、'
        '大学全体の正本は<a href="/specialty/nihon-joshi/">日本女子大学専門対策</a>をご覧ください。</p>'
    ),
    "/specialty/nihon-joshi-bungaku-kokugo/": (
        '<p><strong>このページの役割：</strong>日本女子大学<strong>文学部の国語</strong>に絞った'
        '科目別対策です。文学部の方式・科目・配点は<a href="/specialty/nihon-joshi-bungaku/">'
        '日本女子大学文学部対策</a>、学部横断の国語は'
        '<a href="/specialty/nihon-joshi-kokugo/">日本女子大学 国語の塾</a>をご覧ください。</p>'
    ),
    "/specialty/nihon-joshi-suisen/": (
        '<p><strong>このページの役割：</strong>日本女子大学の<strong>推薦・総合型選抜</strong>の対策です。'
        '一般選抜の大学全体の正本は<a href="/specialty/nihon-joshi/">日本女子大学専門対策</a>、'
        '学部別は<a href="/specialty/nihon-joshi-bungaku/">日本女子大学文学部対策</a>・'
        '<a href="/specialty/nihon-joshi-ningen-shakai/">日本女子大学人間社会学部対策</a>をご覧ください。</p>'
    ),
}


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>'
                  r'|<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*>', raw)
    if m:
        old = m.group(1) or m.group(2)
        raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
        raw = raw.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
        raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = re.sub(r'(更新日：)<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    return raw


def apply_page(path: str, body: str, raw: str) -> str:
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), "", raw, count=1, flags=re.S)
    m = re.search(r'<p class="byline">.*?</p>', new, re.S)
    if not m:
        raise SystemExit(f"{path}: byline が見つかりません")
    box = START + f'<aside class="s97-role" aria-label="このページの役割">{body}</aside>' + END
    new = new[:m.end()] + box + new[m.end():]
    return bump(new)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    for path, body in ASIDES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            print(f"missing: {path}")
            return 1
        raw = p.read_text(encoding="utf-8")
        if apply_page(path, body, raw) != raw:
            todo.append(path)
    if args.check:
        if todo:
            print(f"s97_dup_separation: 未適用 {len(todo)}件 {todo}")
            return 1
        print(f"s97_dup_separation: PASS（津田塾大学5ページ・日本女子大学6ページ）")
        return 0
    for path, body in ASIDES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        new = apply_page(path, body, raw)
        if new != raw:
            p.write_text(new, encoding="utf-8")
    print(f"s97_dup_separation: 適用 {len(todo)}ページ {todo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
