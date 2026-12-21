#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第96弾: 同一大学ハブ・関連ページの重複候補を、301なしで役割分離する（神戸市外国語大学4ページ）。

    python3 tools/s96_dup_separation.py            # 適用（冪等）
    python3 tools/s96_dup_separation.py --check    # 未適用なら exit 1

対象（301・削除は行わない。正本の決定・統合は本人判断）:
  A. 大学全体
     正本           /specialty/kobe-gaidai/            神戸市外国語大学（神戸市外大）大学全体の正本
                      … 2027年度募集要項で確認する配点・科目・併願の確認順
     正式名称の入口 /specialty/kobe-shi-gaikokugo-daigaku/
                      … 正式名称「神戸市外国語大学」で探す人向けの対策の入口（学部構成・進め方・年間計画）。
                        題名を「神戸市外国語大学の対策｜学部構成と年間計画｜黒田塾」へ役割に合わせて変更。
  B. 外国語学部
     正本           /specialty/kobe-gaidai-gaikokugo/   外国語学部の学部別の正本（科目・配点・出題傾向）
     併願設計       /specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/
                      … 第95弾で題名を「…の併願設計」に差別化済み。役割案内を足して正本へつなぐ。
各ページの byline 直後に <!-- s96:role:start --> … <!-- s96:role:end --> の役割ボックスを置き、
変更したページの更新日（meta last-modified・dateModified・可視の更新日）を TODAY にそろえる。
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

START = "<!-- s96:role:start -->"
END = "<!-- s96:role:end -->"

ASIDES: dict[str, str] = {
    "/specialty/kobe-gaidai/": (
        '<p><strong>このページの役割：</strong>神戸市外国語大学（神戸市外大）の<strong>大学全体の正本</strong>です。'
        '2027年度募集要項で確認する配点・科目・併願の確認順をまとめています。'
        '正式名称「神戸市外国語大学」から探す人の入口（学部構成・年間計画）は'
        '<a href="/specialty/kobe-shi-gaikokugo-daigaku/">神戸市外国語大学の対策</a>、'
        '学部の詳細は<a href="/specialty/kobe-gaidai-gaikokugo/">外国語学部の対策</a>をご覧ください。</p>'
    ),
    "/specialty/kobe-shi-gaikokugo-daigaku/": (
        '<p><strong>このページの役割：</strong>正式名称「神戸市外国語大学」で探す人向けの'
        '<strong>対策の入口</strong>です。学部構成・対策の進め方・年間計画をまとめています。'
        '2027年度募集要項の配点・科目・併願の確認順の<strong>正本</strong>は'
        '<a href="/specialty/kobe-gaidai/">神戸市外国語大学に強いオンライン塾（大学全体の正本）</a>をご覧ください。</p>'
    ),
    "/specialty/kobe-gaidai-gaikokugo/": (
        '<p><strong>このページの役割：</strong>神戸市外国語大学<strong>外国語学部</strong>の'
        '<strong>学部別の正本</strong>です。科目・配点・出題傾向から答案の直し方までをまとめています。'
        '近畿の国公立大学との併願設計は'
        '<a href="/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/">神戸市外国語大学外国語学部の併願設計</a>、'
        '大学全体は<a href="/specialty/kobe-gaidai/">神戸市外国語大学の対策（正本）</a>をご覧ください。</p>'
    ),
    "/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/": (
        '<p><strong>このページの役割：</strong>神戸市外国語大学外国語学部の<strong>併願設計</strong>'
        '（近畿の国公立大学との併願・日程・出題形式の違い）に絞ったページです。'
        '学部の科目・配点・出題傾向の<strong>正本</strong>は'
        '<a href="/specialty/kobe-gaidai-gaikokugo/">神戸市外国語大学外国語学部対策</a>をご覧ください。</p>'
    ),
}

# 題名を役割に合わせて差別化（/specialty/kobe-shi-gaikokugo-daigaku/ のみ）
TITLE_OLD = "神戸市外国語大学｜神戸市外大受験の個別指導・対策｜黒田塾"
TITLE_NEW = "神戸市外国語大学の対策｜学部構成と年間計画｜黒田塾"


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>'
                  r'|<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    raw = re.sub(r'(更新日：)<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    return raw


def apply_page(path: str, body: str, raw: str) -> str:
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), "", raw, count=1, flags=re.S)
    m = re.search(r'<p class="byline">.*?</p>', new, re.S)
    if not m:
        raise SystemExit(f"{path}: byline が見つかりません")
    box = START + f'<aside class="s96-role" aria-label="このページの役割">{body}</aside>' + END
    new = new[:m.end()] + box + new[m.end():]
    if path == "/specialty/kobe-shi-gaikokugo-daigaku/":
        if TITLE_OLD in new:
            new = new.replace(TITLE_OLD, TITLE_NEW)
        new = new.replace(html.escape(TITLE_OLD, quote=False), TITLE_NEW)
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
            print(f"s96_dup_separation: 未適用 {len(todo)}件 {todo}")
            return 1
        print("s96_dup_separation: PASS（神戸市外国語大学4ページ）")
        return 0

    for path, body in ASIDES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        new = apply_page(path, body, raw)
        if new != raw:
            p.write_text(new, encoding="utf-8")
    print(f"s96_dup_separation: 適用 {len(todo)}ページ {todo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
