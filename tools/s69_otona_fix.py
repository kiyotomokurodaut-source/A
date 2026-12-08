#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第69弾-0: origin側 r154 で追加された `/study-guides/otona-sugaku-manabinaoshi/` の監査FAILを埋める。

    python3 tools/s69_otona_fix.py            # 実行（冪等）
    python3 tools/s69_otona_fix.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

2026-12-08 の統合後、全82観点の監査で次の3件だけが残っていた（すべてこの1ページ由来）。
- #70 CRO 記事中盤〜FAQ前のLINE相談カード: 未設置（FAIL）
- #35 被リンク3本以上: 2本（WARN）
- #75 学習ガイドの被リンク5本以上: 2本（WARN）

やること:
1. FAQ の直前に r27 の相談カード（他の学習ガイドと同じ書式）を入れる。
2. テーマの近い学習ガイド4本から、本文中の文脈リンクを1段落ずつ追加する（被リンク 2 → 6）。
   リンクは「社会人・大人の学び直し」の読み手が次に必要とする1本に限る。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

TARGET = "/study-guides/otona-sugaku-manabinaoshi/"
MARK_MID = "<!-- s69:otona-mid -->"
ANCHOR_D117 = '<p class="d117-sources">'
ANCHOR_NAV = '<nav aria-label="関連ページ"'

MID_CARD = MARK_MID + (
    '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
    '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
    '<h2 class="r27-heading" id="r27-cta-title">学び直しの範囲を、1枚の計画にする</h2>'
    '<p class="r27-lead">戻る単元・1週間に使える時間・使う教材を送っていただければ、'
    'どこから始めるかを一緒に決めます。相談だけでも歓迎します。</p>'
    '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
    '<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>'
    '<li>計算・方程式・関数のどこで止まったかを、答案から確認します</li></ul>'
    '<div class="r27-actions">'
    '<a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?%E8%87%AA%E5%88%86%E3%81%AE%E6%9D%A1%E4%BB%B6%E3%81%A7LINE%E7%9B%B8%E8%AB%87%E3%81%99%E3%82%8B%EF%BC%88%E7%84%A1%E6%96%99%EF%BC%89" '
    'target="_blank" rel="noopener" data-line-cta="mid-generic" data-cta-variant="b">'
    '自分の条件でLINE相談する（無料）</a>'
    '<a class="r27-alt" href="/contact/?topic=otona-sugaku-manabinaoshi&amp;source=r27#consultation-form" rel="nofollow">'
    '相談文を作ってLINEで送る（通話なし）</a></div>'
    '<p class="r27-fact">無料・45分／オンライン（通話が苦手ならテキストのみでも可）／'
    '継続受講は月額24,000円〜（税込・月4セット）</p></section><!-- r27:cro-mid:end -->'
)

# key, リンク元, 段落
LINKS: list[tuple[str, str, str]] = [
    (
        "otona-sugaku-dokugaku",
        "/study-guides/dokugaku-susumekata/",
        "大人になってから数学をやり直す場合も、独学の手順は同じで、戻る単元を1つに絞ることが先です。"
        "計算・方程式・関数のどこから戻るかは"
        '<a href="/study-guides/otona-sugaku-manabinaoshi/">大人の数学学び直しの進め方</a>'
        "で扱っています。",
    ),
    (
        "otona-sugaku-math",
        "/study-guides/math-self-solve/",
        "解説を読めば分かるのに自力で解けないときは、学年を戻りすぎず、止まった単元だけを拾い直すほうが早いです。"
        "戻る範囲の決め方は"
        '<a href="/study-guides/otona-sugaku-manabinaoshi/">大人の数学学び直しの進め方</a>'
        "にまとめています。",
    ),
    (
        "otona-sugaku-weekly",
        "/study-guides/weekly-study-plan/",
        "仕事や家庭と両立する場合、週の計画は「使える時間」から逆算して固定枠を先に置くのが確実です。"
        "社会人の学び直しでの週の組み方は"
        '<a href="/study-guides/otona-sugaku-manabinaoshi/">大人の数学学び直しの進め方</a>'
        "で確認できます。",
    ),
    (
        "otona-sugaku-shuukan",
        "/study-guides/benkyou-shuukan/",
        "勉強の習慣が戻らないときは、時間を増やすより、同じ曜日・同じ時間に同じ量だけ置くほうが続きます。"
        "無理のない量の決め方は"
        '<a href="/study-guides/otona-sugaku-manabinaoshi/">大人の数学学び直しの進め方</a>'
        "で扱っています。",
    ),
]


def page_path(url: str) -> Path:
    return PUBLIC / url.strip("/") / "index.html"


def main_span(html: str) -> tuple[int, int]:
    start = html.find("<main")
    end = html.find("</main>", start)
    return start, end


def insert_paragraph(html: str, mark: str, paragraph: str) -> str:
    start, end = main_span(html)
    if start < 0 or end < 0:
        raise SystemExit("main が見つからない")
    body = html[start:end]
    for anchor in (ANCHOR_D117, ANCHOR_NAV):
        i = body.find(anchor)
        if i >= 0:
            at = start + i
            return html[:at] + mark + paragraph + html[at:]
    return html[:end] + mark + paragraph + html[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    # 1. 相談カード
    p = page_path(TARGET)
    h = p.read_text(encoding="utf-8")
    mid_ok = '<!-- r27:cro-mid:start -->' in h
    if not mid_ok:
        anchor = '<section id="faq">'
        if anchor not in h:
            raise SystemExit(f"{TARGET}: faq が見つからない")
        h = h.replace(anchor, MID_CARD + anchor, 1)
        if not args.check:
            p.write_text(h, encoding="utf-8")

    # 2. 文脈リンク
    applied = 0
    for key, src, text in LINKS:
        sp = page_path(src)
        h = sp.read_text(encoding="utf-8")
        if f'href="{TARGET}"' in h:
            applied += 1
            continue
        mark = f"<!-- s69:xlink:{key} -->"
        h = insert_paragraph(h, mark, f"<p>{text}</p>")
        if not args.check:
            sp.write_text(h, encoding="utf-8")
        applied += 1

    # 検証
    p = page_path(TARGET)
    h = p.read_text(encoding="utf-8")
    mid_ok = '<!-- r27:cro-mid:start -->' in h
    inlinks = sum(
        1 for f in PUBLIC.rglob("*.html")
        if f.parent != p.parent and f'href="{TARGET}"' in f.read_text(encoding="utf-8")
    )
    print(f"{TARGET}: 相談カード {'あり' if mid_ok else 'なし'} / 被リンク {inlinks}本")
    return 0 if mid_ok and inlinks >= 5 else 1


if __name__ == "__main__":
    sys.exit(main())
