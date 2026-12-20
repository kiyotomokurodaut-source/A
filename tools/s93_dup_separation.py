#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第93弾: 重複・カニバリ候補の役割分離（/kyotsu/* ↔ /study-guides/kyotsu-* の4組）。

    python3 tools/s93_dup_separation.py            # 適用（冪等）
    python3 tools/s93_dup_separation.py --check    # 未適用なら exit 1

第92弾の棚卸し表にあった4組（kobun / kanbun / eigo / chiri）。
301で削除すると監査・サイトマップ・被リンク（5〜10本）が動くため、今回は
「勝ち側＝ /kyotsu/<科目>/（配点・時間配分・解き方の正本）」「負け側＝
/study-guides/kyotsu-<科目>/（年間計画と勉強法のガイド）」と役割を分け、
負け側の本文冒頭から正本へ明確な案内を置き、題名も役割に合わせて差別化する。
勝ち側からも学習ガイドへ案内文を1本置く。両ページの更新日を TODAY にそろえる。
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

# slug: (科目名, 正本タイトル（/kyotsu の題名）, 負け側の新題名)
PAIRS = {
    "kobun": ("古文", "共通テスト古文の対策｜助動詞・敬語・主語の解き方｜黒田塾", "共通テスト古文 単語・文法の土台と年間計画｜黒田塾"),
    "kanbun": ("漢文", "共通テスト漢文の対策｜句形5つと書き下しの手順｜黒田塾", "共通テスト漢文 句形と書き下しの年間計画｜黒田塾"),
    "eigo": ("英語", "共通テスト英語の対策｜リーディング80分とリスニングの配分｜黒田塾", "共通テスト英語 長文の処理速度を上げる年間計画｜黒田塾"),
    "chiri": ("地理", "共通テスト地理の対策｜統計・地図問題の読み方と配点｜黒田塾", "共通テスト地理 統計・図表の読み取りと年間計画｜黒田塾"),
}

START = "<!-- s93:canonical-guide:start -->"
END = "<!-- s93:canonical-guide:end -->"
NOTE_START = "<!-- s93:canonical-note:start -->"
NOTE_END = "<!-- s93:canonical-note:end -->"


def title_of(raw: str) -> str:
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return html.unescape(m.group(1)) if m else ""


def replace_title(raw: str, old: str, new: str) -> str:
    old_e = html.escape(old, quote=False)
    new_e = html.escape(new, quote=False)
    return raw.replace(old, new).replace(old_e, new_e)


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = re.sub(rf'(更新日：\s*<time datetime="){old}(">)', rf'\g<1>{TODAY}\g<2>', raw)
    raw = raw.replace(f'<time datetime="{TODAY}">2026年12月20日</time>', f'<time datetime="{TODAY}">{TODAY_JP}</time>')
    return raw


def loser_box(subject: str, winner: str, winner_title: str, new_title: str) -> str:
    return (
        START
        + f'<aside class="s93-canonical" aria-label="正本ページの案内">'
        f'<p><strong>このテーマの正本：</strong><a href="{winner}">{winner_title}</a>。'
        f'共通テスト{subject}の配点・時間配分・解き方は正本ページにまとめています。'
        f'このページは<strong>年間計画と勉強法</strong>のガイドです。</p></aside>'
        + END
    )


def winner_note(slug: str, subject: str, new_title: str) -> str:
    loser = f"/study-guides/kyotsu-{slug}/"
    return (
        NOTE_START
        + f'<p class="s93-canonical-note">年間の学習計画と勉強法は'
        f'<a href="{loser}">{new_title.split("｜")[0]}</a>にまとめています'
        f'（このページは共通テスト{subject}の配点・時間配分・解き方の正本です）。</p>'
        + NOTE_END
    )


def process(check: bool) -> int:
    todo: list[str] = []

    for slug, (subject, w_title, l_title) in PAIRS.items():
        lp = PUBLIC / "study-guides" / f"kyotsu-{slug}" / "index.html"
        wp = PUBLIC / "kyotsu" / slug / "index.html"
        lraw = lp.read_text(encoding="utf-8")
        wraw = wp.read_text(encoding="utf-8")
        winner = f"/kyotsu/{slug}/"

        l_new = lraw
        if START not in lraw:
            todo.append(f"box:{lp}")
            box = loser_box(subject, winner, w_title, l_title)
            # byline の直後（summary-box の直前）に置く
            m = re.search(r'(</p>)\s*(<div class="summary-box">)', lraw)
            if not m:
                print(f"insert point not found: {lp}")
                return 1
            l_new = lraw[:m.start()] + m.group(1) + box + lraw[m.start() + len(m.group(1)):]
        old_t = title_of(l_new)
        if old_t != l_title:
            todo.append(f"title:{lp}")
            l_new = replace_title(l_new, old_t, l_title)
        l_new = bump(l_new)

        w_new = wraw
        if NOTE_START not in wraw:
            todo.append(f"note:{wp}")
            m = re.search(r'(<p class="intro">.*?</p>)\s*(<div class="summary-box">)', wraw, re.S)
            if not m:
                print(f"note insert point not found: {wp}")
                return 1
            note = winner_note(slug, subject, l_title)
            w_new = wraw[:m.end(1)] + note + wraw[m.end(1):]
        w_new = bump(w_new)

        if not check:
            if l_new != lraw:
                lp.write_text(l_new, encoding="utf-8")
            if w_new != wraw:
                wp.write_text(w_new, encoding="utf-8")

    if check:
        if todo:
            print(f"s93_dup_separation: 未適用 {len(todo)}件 {todo[:5]}")
            return 1
        print("s93_dup_separation: PASS")
        return 0
    print(f"s93_dup_separation: 4組を役割分離（更新 {len(todo)}件）")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    return process(args.check)


if __name__ == "__main__":
    sys.exit(main())
