#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r179（2026-12-09）: 外部分析「title/description改訂パック」の正当な部分のみを
未公開キューへ実装する。複合語「オンライン塾」を title・H1・description・
本文冒頭へ自然に入れる。

    python3 tools/r179_title_online_juku.py           # 適用（冪等）
    python3 tools/r179_title_online_juku.py --check   # 適用が残っていれば 1 を返す

採用しなかった提案（理由は PROGRESS.md の r179 記録）:
- 元提案の文言そのまま（「線は無し」「テキストのみOK」等の事実誤認・不自然な表現）
- 早慶ページの「過去問を単元別に分解した独自教材」（未検証の教材主張）
- /review/ の「実際の声」（実在しない口コミ・体験談を示唆する表現）
- URL再編・過去問データページ量産・サテライトサイト運営

制約:
- build.py の制限（TITLE 12〜40字、DESC 60〜130字）を満たす。
- 無料相談は「45分・オンライン（公式LINEから申込）」が正本。
- 「合格実績多数」は既存使用済みの東大ページのみ維持し、新規には使わない。
- トップページは現行の強み（対象明示・全回担当）を損なわない形に調整する。

公開はしない（未公開キュー。本人の指示でチャット側がまとめて公開する）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-09"
D.TODAY_JA = "2026年12月9日"

# ---------------------------------------------------------------------------
# ページ別改訂定義
# body: (置換前, 置換後, 期待出現回数) のリスト
# ---------------------------------------------------------------------------
PAGES: list[dict] = [
    {
        "rel": "",
        "new_title": "大学受験・中学受験のオンライン塾｜東大卒が全回担当する個別指導の黒田塾",
        "new_desc": (
            "東京大学教育学部卒の代表・黒田清友が、授業も学習管理も最初から最後まで一人で担当する"
            "オンライン塾。大学受験・中学受験の1対1個別指導で、無理な勧誘はせず、相談だけでも"
            "歓迎します。簡易AI診断・LINE相談は無料。継続受講は月額24,000円（税込）から。"
        ),
        "body": [
            (
                '<p class="eyebrow">大学受験の個別指導塾 · オンライン専業・全国47都道府県対応</p>',
                '<p class="eyebrow">大学受験・中学受験のオンライン塾 · 全国47都道府県対応</p>',
                1,
            ),
            (
                '<span class="ink-underline">大学受験の個別指導塾。</span>',
                '<span class="ink-underline">大学受験のオンライン塾。</span>',
                1,
            ),
            (
                "受験の不安は、一人で抱えなくて大丈夫。大学受験の個別指導塾。",
                "受験の不安は、一人で抱えなくて大丈夫。大学受験のオンライン塾。",
                1,
            ),
            (
                "プロ講師として、授業・学習管理・答案添削を、最初から最後まで一人で担当しています。",
                "プロ講師として、1対1の個別指導で授業・学習管理・答案添削を、最初から最後まで一人で担当しています。",
                1,
            ),
        ],
    },
    {
        "rel": "juku",
        "new_title": "塾の選び方｜オンライン塾との違いを東大卒の塾長が解説｜黒田塾",
        "new_desc": (
            "大学受験の塾の選び方を、集団塾・教室型の個別指導・家庭教師・オンライン塾の違いと、"
            "料金の決まり方・担当講師・学習計画と答案添削の体制で解説します。黒田塾はオンライン専門で"
            "全国対応、代表が全回担当し、面談のみ月額24,000円〜。45分の無料相談あり。"
        ),
        "body": [
            (
                "<h1>個別指導塾を探している方へ。<br/>",
                "<h1>個別指導塾・オンライン塾を探している方へ。<br/>",
                1,
            ),
            (
                "黒田塾は、東大卒の黒田清友が直接担当する少人数の個別指導塾です。",
                "黒田塾は、東大卒の黒田清友が直接担当する少人数の個別指導塾です。"
                "教室を持たないオンライン塾のため、全国どこからでも同じ条件で受けられます。",
                1,
            ),
        ],
    },
    {
        "rel": "specialty/sokei-juku",
        "new_title": "早慶に強い黒田塾｜早慶対策のオンライン塾・個別指導",
        "new_desc": (
            "早慶対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン塾の個別指導で、"
            "早稲田・慶應の学部と方式ごとの違いに合わせて計画と答案添削を設計します。"
            "入塾金なし・費用は月額のみ。45分の無料相談あり。"
        ),
        "body": [
            (
                "<h1>早慶塾。学部と方式ごとに、頼む範囲を決める。</h1>",
                "<h1>早慶対策のオンライン塾。学部と方式ごとに、頼む範囲を決める。</h1>",
                1,
            ),
        ],
    },
    {
        "rel": "todai-juku",
        "new_title": "東大に強い黒田塾｜東大合格実績多数のオンライン塾",
        "new_desc": (
            "東大対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン塾の個別指導で、"
            "科目の時間配分・過去問の回し方・答案添削を設計します。"
            "東大文系数学50年分（1977〜2026年・200問）を無料公開中。"
            "入塾金なし・費用は月額のみ。45分の無料相談あり。"
        ),
        "body": [
            (
                "<h1>東大塾。<br/>東大卒の代表が、答案と学習計画を直接見る。</h1>",
                "<h1>東大対策のオンライン塾。<br/>東大卒の代表が、答案と学習計画を直接見る。</h1>",
                1,
            ),
        ],
    },
]

# データページ → /todai-juku/ への文脈リンク（既存の s52 文脈リンクの直後へ追加）
DATA_REL = "data/todai-bunkei-math-50years"
DATA_ANCHOR = (
    '<!-- s52:xlink --><p>このデータを使った対策の組み立ては'
    '<a href="/school/todai-bunkei-sugaku/">東大文系数学の対策</a>にまとめています。</p>'
)
DATA_ADD = (
    '<p>このデータを使った東大対策全体の組み立ては、'
    '<a href="/todai-juku/">東大対策の個別指導</a>のページで説明しています。</p>'
)


def apply_page(w: D.W, spec: dict) -> None:
    f = D.page(spec["rel"]) if spec["rel"] else PUBLIC / "index.html"
    raw = w.read(f)
    new = raw
    old_title = D.title_of(raw)
    if old_title != spec["new_title"]:
        new = D.replace_title(new, old_title, spec["new_title"])
    old_desc = D.desc_of(raw)
    if old_desc != spec["new_desc"]:
        assert old_desc and new.count(old_desc) >= 1, f"{spec['rel']}: desc not found"
        new = new.replace(old_desc, spec["new_desc"])
    for old, repl, expect in spec["body"]:
        if repl in new:
            continue  # 適用済み（冪等）
        n = new.count(old)
        assert n == expect, f"{spec['rel']}: expected {expect} of {old[:40]!r}, got {n}"
        new = new.replace(old, repl)
    if new != raw:
        w.put(f, D.bump(new), "r179 title/desc改訂")


def apply_data_link(w: D.W) -> None:
    f = D.page(DATA_REL)
    raw = w.read(f)
    if DATA_ADD in raw:
        return
    assert raw.count(DATA_ANCHOR) == 1, "data page: s52 anchor not found exactly once"
    new = raw.replace(DATA_ANCHOR, DATA_ANCHOR + DATA_ADD)
    w.put(f, D.bump(new), "r179 データページ文脈リンク")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PAGES:
        t, d = spec["new_title"], spec["new_desc"]
        assert 12 <= len(t) <= 40, f"title length {len(t)}: {t}"
        assert 60 <= len(d) <= 130, f"desc length {len(d)}: {spec['rel']}"

    w = D.W(check=args.check)
    for spec in PAGES:
        apply_page(w, spec)
    apply_data_link(w)

    if args.check:
        if w.changed:
            print(f"check: {len(w.changed)} file(s) would change")
            return 1
        print("check: no changes pending")
        return 0
    for p, content in w.changed.items():
        p.write_text(content, encoding="utf-8")
    print(f"applied: {len(w.changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
