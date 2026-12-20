#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第94弾: 残る重複候補の役割分離（/specialty/keio-shoronbun/ 系3ページ・/specialty/ochanomizu-eigo/ ↔ /specialty/ochanomizu/）。

    python3 tools/s94_dup_separation.py            # 適用（冪等）
    python3 tools/s94_dup_separation.py --check    # 未適用なら exit 1

- 301・削除は行わない（本人判断・監査影響のため）。
- 慶應の小論文3ページ:
    正本（比較の入口） = /specialty/keio-shoronbun/（全学部の違い・配点を並べる）
    学部別の正本       = /specialty/keio-hogaku-shoronbun/（法学部・60分100点）
                         /specialty/keio-bungaku-shoronbun/（文学部・90分100点・地歴60分）
  比較側のH1・冒頭案内ボックスに学部別正本への文脈リンクを置き、学部別ページにも比較側への案内を置く。
- お茶の水女子大学2ページ:
    大学全体の正本 = /specialty/ochanomizu/（学部・方式全体）
    英語単独       = /specialty/ochanomizu-eigo/（題名を「英語の塾｜二次記述と共通テストの配点」へ差別化）
  相互に役割の案内を置く。
- 数値は各ページ本文に既にある2027年度要項ベースの記載だけを使う。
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

ROLE_START = "<!-- s94:role:start -->"
ROLE_END = "<!-- s94:role:end -->"

# path: (marker_id, aside_html)
ASIDES: dict[str, str] = {
    "/specialty/keio-shoronbun/": (
        '<p><strong>このページの役割：</strong>慶應義塾大学の小論文を<strong>学部横断で比較する入口</strong>です。'
        '学部別の正本は<a href="/specialty/keio-hogaku-shoronbun/">慶應法学部 小論文（60分100点）</a>と'
        '<a href="/specialty/keio-bungaku-shoronbun/">慶應文学部 小論文（90分100点・地歴60分）</a>。'
        '法学部は英語200点・地理歴史150点の土台が採点の前提で、文学部は小論文90分100点・地理歴史60分100点・'
        '外国語120分150点の合計350点で判定します（2027年度一般選抜要項）。志望学部が決まっている方は学部別ページ、'
        'まだ比較中ならこのページの違い一覧をご覧ください。</p>'
    ),
    "/specialty/keio-hogaku-shoronbun/": (
        '<p><strong>このページの役割：</strong>慶應義塾大学<strong>法学部</strong>の小論文に絞った<strong>学部別の正本</strong>です'
        '（第3時限・60分100点）。文学部との違いや慶應の小論文全体の比較は'
        '<a href="/specialty/keio-shoronbun/">慶應の小論文は学部でどう違う？（全学部の比較）</a>をご覧ください。</p>'
    ),
    "/specialty/keio-bungaku-shoronbun/": (
        '<p><strong>このページの役割：</strong>慶應義塾大学<strong>文学部</strong>の小論文に絞った<strong>学部別の正本</strong>です'
        '（第1時限・90分100点。地歴60分100点・外国語120分150点と合わせて350点）。法学部との違いや慶應の小論文全体の比較は'
        '<a href="/specialty/keio-shoronbun/">慶應の小論文は学部でどう違う？（全学部の比較）</a>をご覧ください。</p>'
    ),
    "/specialty/ochanomizu-eigo/": (
        '<p><strong>このページの役割：</strong>お茶の水女子大学の<strong>英語</strong>に絞った対策ページです。'
        '学部・学科全体の対策と配点の読み方は<a href="/specialty/ochanomizu/">お茶の水女子大学の専門対策（正本）</a>を'
        'ご覧ください。</p>'
    ),
}

ECHO_NOTE = (
    '<p class="s94-role-note">英語に絞った対策は'
    '<a href="/specialty/ochanomizu-eigo/">お茶の水女子大学 英語の塾</a>にまとめています'
    '（このページは学部・方式全体の正本です）。</p>'
)

# お茶の水女子大学 英語 ページの題名差別化（title_sim 0.70 の警告ペアを解消）
OCH_EIGO_OLD_TITLE = "お茶の水女子大学 英語 塾｜黒田塾・東大卒塾長が直接指導"
OCH_EIGO_NEW_TITLE = "お茶の水女子大学 英語の塾｜二次記述と共通テストの配点｜黒田塾"

# 慶應小論文の比較入口のH1を役割に合わせる
KEIO_H1_OLD = "<h1>慶應義塾大学の小論文専門対策。<br/>学部ごとの課題文の型を分け、要約と意見論述を添削で仕上げる。</h1>"
KEIO_H1_NEW = "<h1>慶應義塾大学の小論文対策。法学部と文学部の形式と配点の違いを比べ、学部別のページへつなぐ。</h1>"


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
    raw = re.sub(r'<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 f'<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    problems = []

    for path, body in ASIDES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            problems.append(f"{path}: missing")
            continue
        raw = p.read_text(encoding="utf-8")
        if ROLE_START not in raw:
            if not re.search(r'<p class="byline">.*?</p>', raw, re.S):
                problems.append(f"{path}: byline not found")
            todo.append(f"aside:{path}")

    # ochanomizu 本体に英語ページへの案内
    op = PUBLIC / "specialty/ochanomizu/index.html"
    oraw = op.read_text(encoding="utf-8")
    if "s94-role-note" not in oraw:
        todo.append("echo:ochanomizu")

    # 題名・H1
    ep = PUBLIC / "specialty/ochanomizu-eigo/index.html"
    eraw = ep.read_text(encoding="utf-8")
    if OCH_EIGO_NEW_TITLE not in eraw:
        if OCH_EIGO_OLD_TITLE not in eraw:
            problems.append("ochanomizu-eigo: title mismatch")
        todo.append("title:ochanomizu-eigo")

    kp = PUBLIC / "specialty/keio-shoronbun/index.html"
    kraw = kp.read_text(encoding="utf-8")
    if KEIO_H1_NEW not in kraw:
        if KEIO_H1_OLD not in kraw:
            problems.append("keio-shoronbun: H1 mismatch")
        todo.append("h1:keio-shoronbun")  # exact <h1> block replacement

    if problems:
        print("問題:", problems[:10])
        return 1

    if args.check:
        if todo:
            print(f"s94_dup_separation: 未適用 {len(todo)}件 {todo[:10]}")
            return 1
        print("s94_dup_separation: PASS")
        return 0

    for path, body in ASIDES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        new = raw
        if ROLE_START not in new:
            m = re.search(r'<p class="byline">.*?</p>', new, re.S)
            box = ROLE_START + f'<aside class="s94-role" aria-label="このページの役割">{body}</aside>' + ROLE_END
            new = new[:m.end()] + box + new[m.end():]
        if path == "/specialty/ochanomizu-eigo/" and OCH_EIGO_NEW_TITLE not in new:
            new = new.replace(OCH_EIGO_OLD_TITLE, OCH_EIGO_NEW_TITLE)
            new = new.replace(html.escape(OCH_EIGO_OLD_TITLE, quote=False), OCH_EIGO_NEW_TITLE)
        if path == "/specialty/keio-shoronbun/" and KEIO_H1_NEW not in new:
            new = new.replace(KEIO_H1_OLD, KEIO_H1_NEW)
        new = bump(new)
        p.write_text(new, encoding="utf-8")

    if "s94-role-note" not in oraw:
        m = re.search(r'<p class="byline">.*?</p>', oraw, re.S)
        new_o = oraw[:m.end()] + "<!-- s94:role-echo:start -->" + ECHO_NOTE + "<!-- s94:role-echo:end -->" + oraw[m.end():]
        new_o = bump(new_o)
        op.write_text(new_o, encoding="utf-8")

    print("s94_dup_separation: 慶應小論文3ページ・お茶の水2ページの役割分離を適用")
    return 0


if __name__ == "__main__":
    sys.exit(main())
