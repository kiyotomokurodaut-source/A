#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d115（2026-12-05）: 「大学名・大学群＋塾」の検索で受け皿ページを1つに絞る。

    python3 tools/d115_rank.py           # 適用（何度実行しても同じ結果）
    python3 tools/d115_rank.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

2026-12-05 の検索結果（Yahoo! JAPAN・ログインなし・広告を除く）で分かったこと:
- 「MARCH 塾」で拾われていたのは /specialty/march-juku/（2ページ目）。ところが、サイト内の
  「MARCH対策の塾」という文字のリンク（約500ページ）は /specialty/march/ を指していた。
  早慶・東大は「対策の塾」のリンクが塾選びのページ（/specialty/sokei-juku/・/todai-juku/）を
  指しており、MARCH・関関同立・京大だけがずれていた。
- 大学別のページ（明治・中央など）は題名が「〇〇大学の専門対策」で、「〇〇大学 塾」の語を含まない。

直すもの（事実の追加なし・本文の書き換えなし）:
1. （第63弾で適用済み・念のため残す）「京大対策の塾」の文字のリンクを、京大の塾選びのページ（/specialty/kyodai-juku/）へ向け直す
   （MARCH・関関同立は r123 が別の受け皿を決めたので触らない）。「専門対策」の文字のリンクはそのまま残す。生成元も直す。
2. 大学群の塾ページの題名は第63弾（s63_pages.py）に任せる（ここでは変えない）。
3. 大学別ページ（単独の大学・学部）の題名「〇〇の専門対策｜」を「〇〇対策の塾｜」へ。
   すでに題名に「塾」を含むページ（早稲田・上智）と、塾選びのページが別にある京大は除く。
4. 「大学受験 オンライン塾」の受け皿として、/daigaku-juken/online/ の題名に
   「大学受験のオンライン塾」を入れる。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-05"
D.TODAY_JA = "2026年12月5日"

# 1. リンクの向け直し（文字に「塾」を含むものだけ）
RETARGET: list[tuple[str, str]] = [
    # 京大・MARCH・関関同立の塾リンクは第63弾（s63_pages.py の LEFTOVER）が塾ページへ向け直し済み。
    # 生成元の置換パターンを壊さないよう、ここでは何もしない。
]

# 2. 大学群の塾選びのページ
GROUP_RETITLE: dict[str, str] = {
    # 京大の塾ページの題名は第63弾（s63_pages.py）が「京大塾｜…」に決めているので触らない。
}

# 3. 大学別ページ（題名が「〇〇大学…の専門対策｜」のもの）
UNIV_OLD = "の専門対策｜"
UNIV_NEW = "対策の塾｜"
UNIV_SKIP = {
    "specialty/waseda", "specialty/sophia",  # 題名に「塾」を含む
    "specialty/kyodai",  # 塾選びのページ（kyodai-juku）が別にある
    "specialty/kokkouritsu",  # 大学群
    "specialty/kyushu", "specialty/tohoku",  # 塾のページ（kyushu-dai・tohoku-dai）が別にある
}

# 4. オンライン塾
ONLINE_RETITLE = {
    "daigaku-juken/online": "大学受験のオンライン塾｜自宅で完結させる週の設計｜黒田塾",
}

GENERATORS = sorted((ROOT / "tools").glob("*.py"))


def univ_targets(w: D.W) -> dict[str, str]:
    out: dict[str, str] = {}
    for f in sorted((PUBLIC / "specialty").glob("*/index.html")):
        rel = str(f.parent.relative_to(PUBLIC))
        if rel in UNIV_SKIP:
            continue
        t = D.title_of(w.read(f))
        name = t.split(UNIV_OLD, 1)[0] if UNIV_OLD in t else ""
        if not name or "塾" in t.split("｜黒田塾")[0]:
            continue
        if not re.search(r"大学(?:[^｜]{0,12}学部)?$|大学理工3学部$", name):
            continue
        out[rel] = t.replace(UNIV_OLD, UNIV_NEW, 1)
    return out


def fix_links(w: D.W) -> None:
    for f in sorted(PUBLIC.rglob("*.html")):
        raw = w.read(f)
        new = raw
        for a, b in RETARGET:
            new = new.replace(a, b)
        if new != raw:
            w.put(f, new, "塾のリンクの向け先")  # リンク先だけの変更なので更新日は動かさない
    for f in GENERATORS:
        if f.name == "d115_rank.py":
            continue
        raw = w.read(f)
        new = raw
        for a, b in RETARGET:
            new = new.replace(a, b)
        if new != raw:
            w.put(f, new, "塾のリンクの向け先（生成元）")


def retitle(w: D.W, table: dict[str, str], why: str) -> dict[str, str]:
    done: dict[str, str] = {}
    for rel, new_t in table.items():
        f = D.page(rel)
        if not f.exists():
            continue
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            done[old] = new_t
            w.put(f, D.bump(D.replace_title(raw, old, new_t)), why)
    return done


def fix_titles(w: D.W) -> None:
    changed: dict[str, str] = {}
    changed.update(retitle(w, GROUP_RETITLE, "大学群の塾選びの題名"))
    changed.update(retitle(w, univ_targets(w), "大学別ページの題名"))
    changed.update(retitle(w, ONLINE_RETITLE, "オンライン塾の題名"))
    # 生成元に同じ題名が書かれていれば、戻らないよう揃える（題名として書かれている箇所のみ）
    for f in GENERATORS:
        if f.name == "d115_rank.py":
            continue
        raw = w.read(f)
        new = raw
        for old, nt in changed.items():
            new = new.replace(f'"{old}"', f'"{nt}"').replace(f"'{old}'", f"'{nt}'")
            new = new.replace(f"<title>{old}</title>", f"<title>{nt}</title>")
        if new != raw:
            w.put(f, new, "題名（生成元）")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    w = D.W(a.check)
    for step in (fix_titles, fix_links):
        step(w)
        if not a.check:
            for p, s in w.changed.items():
                p.write_text(s, encoding="utf-8")
            w.changed.clear()
    print(f"d115 rank: {'未適用 ' + str(len(w.changed)) + '件' if a.check else '完了'}")
    return 1 if a.check and w.changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
