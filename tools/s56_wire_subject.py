#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第56弾: C13後半10科目への文脈リンク（被リンク3本以上を確保する）。

    python3 tools/s56_wire_subject.py            # 配線（冪等）
    python3 tools/s56_wire_subject.py --check    # 未配線のページだけ表示

既存ページの中身は変えず、FAQの直前に1段落だけ足す（マーカー `s56:xlink`）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

XLINKS = {
    "/study-guides/nihonshi-nagare/": (
        "<p>時代区分の4列ノート、史料問題の3段階、論述の要素の決め方と60分の配分は"
        '<a href="/subject/nihonshi/">日本史の単元の優先順</a>にまとめています。</p>'),
    "/study-guides/sekaishi-yoko/": (
        "<p>地域×時代のマトリクスと、横の比較・論述の型は"
        '<a href="/subject/sekaishi/">世界史のタテヨコ整理</a>で扱っています。</p>'),
    "/study-guides/chireki-ronjutsu-tensaku/": (
        "<p>論述に進む前の単元の順番は"
        '<a href="/subject/nihonshi/">日本史</a>・'
        '<a href="/subject/sekaishi/">世界史</a>の科目ページに、'
        "1問あたりの時間と配分まで含めてまとめています。</p>"),
    "/study-guides/kyotsu-shakai/": (
        "<p>科目ごとの単元の優先順と60分の配分は"
        '<a href="/subject/nihonshi/">日本史</a>・'
        '<a href="/subject/sekaishi/">世界史</a>・'
        '<a href="/subject/chiri/">地理</a>・'
        '<a href="/subject/seikei/">政治・経済</a>・'
        '<a href="/subject/rinri/">倫理</a>のページにまとめています。</p>'),
    "/study-guides/kyotsu-rika/": (
        "<p>物理の立式の4手順と化学の積み上げ順は"
        '<a href="/subject/butsuri/">物理の勉強法</a>・'
        '<a href="/subject/kagaku/">化学の勉強法</a>に、'
        "黒田塾で扱える範囲も含めて書いています。</p>"),
    "/study-guides/joho-1-taisaku/": (
        "<p>4領域の得点順とトレース表の書き方、60分の配分は"
        '<a href="/subject/joho-1/">情報Ⅰの勉強法</a>にまとめています。</p>'),
    "/study-guides/shoronbun-kakikata/": (
        "<p>同じ1本を3周で直す添削の回し方と、字数別の要素配分は"
        '<a href="/subject/shouronbun/">小論文の勉強法</a>で扱っています。</p>'),
    "/daigaku-juken/shouronbun/": (
        "<p>課題文の条件分解と構成メモの作り方、添削に出す答案の選び方は"
        '<a href="/subject/shouronbun/">小論文の勉強法</a>にまとめています。</p>'),
    "/koko-juken/shouronbun/": (
        "<p>構成メモと字数配分の作り方は"
        '<a href="/subject/shouronbun/">小論文の勉強法</a>で扱っています。</p>'),
    "/study-guides/mensetsu-taisaku/": (
        "<p>志望理由書との整合と60秒回答の型、想定問答20問の作り方は"
        '<a href="/subject/mensetsu/">面接の勉強法</a>にまとめています。</p>'),
    "/study-guides/koukou-mensetsu/": (
        "<p>志望理由書との整合と60秒の型は"
        '<a href="/subject/mensetsu/">面接の勉強法</a>で扱っています。</p>'),
    "/study-guides/shibou-riyusho/": (
        "<p>書いた志望理由を面接で言える形にする手順は"
        '<a href="/subject/mensetsu/">面接の勉強法</a>にまとめています。</p>'),
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{url}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s56:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<!-- r31:hub-guides:start -->',
                                   '<!-- r31:related-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        notes.append(url)
        if args.check:
            continue
        raw = raw.replace(anchor, f"<!-- s56:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")

    if args.check:
        print(f"s56: 未配線 {len(notes)}件 " + (" ".join(notes) if notes else ""))
        return 0
    print(f"s56: 配線 {len(notes)}件 " + (" ".join(notes) if notes else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
