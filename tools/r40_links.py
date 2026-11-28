#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r40（2026-11-29）第18弾: 47都道府県ページと、数学・トップから導線を補強する。

    python3 tools/r40_links.py           # 適用
    python3 tools/r40_links.py --check   # 変更の有無だけ確認

やること:

* 47都道府県ページ（/specialty/<pref>/）の「オンライン受講の進め方」の末尾に、
  第17弾の新設ガイド /study-guides/chihou-online-strategy/ への文脈リンクを置く
  （県名を入れて、ページごとに文が変わるようにする）。
* トップ（/）の文系数学教材の節に、無料公開している
  /data/todai-bunkei-math-50years/ へのリンクを置く。
* /math-support/ の例題の節に、同じデータページへのリンクを置く。

事実は公開済みの内容だけ。料金・住所・電話は変えない。何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import prefecture_data_r24 as PREF  # noqa: E402  (47都道府県の正本)
import r38_sections as S  # noqa: E402

TODAY = S.TODAY
GUIDE = "/study-guides/chihou-online-strategy/"
GUIDE_LABEL = "地方から東大・京大・早慶を目指すオンライン学習戦略"
DATA = "/data/todai-bunkei-math-50years/"


def read(path: str) -> str:
    return (PUBLIC / path.lstrip("/") / "index.html").read_text(encoding="utf-8")


def write(path: str, text: str, check: bool) -> None:
    p = PUBLIC / path.lstrip("/") / "index.html"
    old = p.read_text(encoding="utf-8")
    if old == text:
        return
    if check:
        print(f"would update: {path}")
        return
    p.write_text(text, encoding="utf-8")


def touch(raw: str) -> str:
    return S.touch_dates(raw)


def add_to_access(raw: str, path: str, name: str) -> str:
    """「オンライン受講の進め方」の末尾に、地方からの学習戦略への文脈リンクを足す。"""
    if GUIDE in raw:
        return raw
    place = name[:-1] if name.endswith("都") else name
    start = raw.find('<section id="access">')
    if start != -1:
        end = raw.find("</section>", start)
    else:
        # /specialty/tokyo/ は #access を持たないので、県ページ一覧の直前に置く
        end = raw.find('<section id="regions">')
        if end != -1:
            end = raw.rfind("<div", 0, end)
    if start == -1 and end == -1:
        raise SystemExit(f"{path}: #access / #regions が見つからない")
    if end == -1:
        raise SystemExit(f"{path}: #access の閉じタグが見つからない")
    chunk = (
        f"<p>{place}から東大・京大・早慶を目指す場合に、都市部との差が出やすい受験情報・"
        "答案添削の機会・過去問演習のペース管理をどう埋めるかは、"
        f'「<a href="{GUIDE}">{GUIDE_LABEL}</a>」にまとめました。</p>'
    )
    return raw[:end] + chunk + raw[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    chk = args.check

    slugs = [s for _, group in PREF.BLOCKS for s in group]
    assert len(slugs) == 47, len(slugs)
    for slug in slugs:
        # /specialty/tokyo/ は既存ページとして PREFECTURES に入っていない
        name = (PREF.PREFECTURES.get(slug) or {"name": "東京都"})["name"]
        path = f"/specialty/{slug}/"
        raw = read(path)
        new = add_to_access(raw, path, name)
        if new != raw:
            new = touch(new)
        write(path, new, chk)

    # --- トップ: 文系数学教材の節から、50年データへ
    raw = read("/")
    if DATA not in raw:
        anchor = '<p class="booth-more"><a class="button navy"'
        if anchor not in raw:
            raise SystemExit("/: BOOTHショップの行が見つからない")
        chunk = (
            '<p class="booth-more"><a class="text-link" '
            f'href="{DATA}">東大文系数学50年データ（1977〜2026年・200問の分野別一覧、無料）を見る →</a></p>'
        )
        raw = touch(raw.replace(anchor, chunk + anchor, 1))
    write("/", raw, chk)

    # --- /math-support/: 例題の節から、50年データへ
    raw = read("/math-support/")
    if DATA not in raw:
        anchor = '<p><a href="/study-guides/math-self-solve/">条件・最初の一手・解き直しの詳しい見本を読む</a></p>'
        if anchor not in raw:
            raise SystemExit("/math-support/: 例題の節の行が見つからない")
        chunk = (
            anchor
            + f'<p><a href="{DATA}">東大文系数学50年データ（1977〜2026年・200問）</a>で、'
            "練習する分野の順番を決められます。</p>"
        )
        raw = touch(raw.replace(anchor, chunk, 1))
    write("/math-support/", raw, chk)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
