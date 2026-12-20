#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第95弾: 残る「◯◯に強い塾・黒田塾」型タイトル11ページを4型
（対策型／参考書型／データ型／判断型）へ書き換える。

    python3 tools/s95_title_types.py            # 適用（冪等）
    python3 tools/s95_title_types.py --check    # 未適用なら exit 1

- 第93弾（44ページ）・第94弾（35ページ）の続き。残った11ページ＝
  東洋英語（/specialty/toyo-eigo/）と小規模国公立・女子大の10ページ。
- 小規模国公立10ページは本文に配点・時間の数値がない（「要項で確認」と明記）ため、
  題名に数値は書かず、本文の記載（併願の軸・方式と科目の確認順・看護/栄養の対策）の範囲で書く。
- 東洋英語は本文の記載（語彙・文法の土台、長文読解、時間配分）の範囲で書く。
- 神戸市外国語大学は、既存の /specialty/kobe-gaidai-gaikokugo/ と題名が近くならないよう
  見出しを「…の併願設計」にして title_sim 0.71 以上を避ける（0.59）。
- Muse r364 の勝負ページ（前方一致タイトル）と s8x/s9x 生成ページには触れない。
- 制約: 12〜42字、SERP表示幅66以内、H1に題名の3文字n-gramを含む、title_sim 0.71以上0件。
- 適用したページは更新日（meta last-modified・JSON-LD dateModified・可視の更新日）を
  TODAY にそろえる（build.py --check・deep #115 の三重一致を満たす）。
"""
from __future__ import annotations

import argparse
import html
import itertools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

# path: (new_title, type)
PLAN: dict[str, tuple[str, str]] = {
    # ---- 残る「◯◯に強い塾」11件（小規模国公立10＋東洋英語）を4型へ ----
    # 本文の記載（併願の軸・方式の確認順・出題傾向）の範囲だけで書く。数値は本文にないので書かない。
    "/specialty/fukuoka-joshi-daigaku-kokusai-bunri/": ("福岡女子大学国際文理学部｜出願条件と科目を先に確認する順番｜黒田塾", "判断型"),
    "/specialty/joshi-eiyo-daigaku-eiyo/": ("女子栄養大学栄養学部の対策｜方式を絞って科目を決める順番｜黒田塾", "対策型"),
    "/specialty/kanto-gakuin-daigaku-hogaku/": ("関東学院大学法学部｜日東駒専と神奈川の私大を併願に置く｜黒田塾", "判断型"),
    "/specialty/kenritsu-hiroshima-daigaku-chiiki-sosei/": ("県立広島大学地域創生学部｜広島大学など中国地方の公立と併願｜黒田塾", "判断型"),
    "/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/": ("神戸市外国語大学外国語学部の併願設計｜近畿の国公立と併願｜黒田塾", "判断型"),
    "/specialty/kokusai-kyoyo-daigaku-kokusai-kyoyo/": ("国際教養大学国際教養学部｜秋田大学や国際系学部との併願設計｜黒田塾", "判断型"),
    "/specialty/nagasaki-kenritsu-daigaku-keiei/": ("長崎県立大学経営学部｜長崎大学など九州の公立と併願する｜黒田塾", "判断型"),
    "/specialty/niigata-kenritsu-daigaku-kokusai-chiiki/": ("新潟県立大学国際地域学部｜新潟大学など北陸・甲信越と併願｜黒田塾", "判断型"),
    "/specialty/sapporo-shiritsu-daigaku-kango/": ("札幌市立大学看護学部｜道内の公立・私立と併願する看護対策｜黒田塾", "判断型"),
    "/specialty/tokyo-kasei-daigaku-eiyo/": ("東京家政大学栄養学部｜女子大と日東駒専を併願に置く考え方｜黒田塾", "判断型"),
    "/specialty/toyo-eigo/": ("東洋大学の英語対策｜語彙・文法の土台と長文の時間配分｜黒田塾", "対策型"),
}

PROTECTED = {
    "/online-juku/todai/", "/online-juku/sokei/", "/online-juku/march/",
    "/specialty/kyotsu-test/", "/specialty/suisen/", "/online-juku/osusume/",
    "/daigaku-juken/", "/online-tutoring/",
}


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def toks(s: str) -> set[str]:
    s = re.sub(r"｜.*$", "", s)
    s = s.replace("黒田塾", "").replace("オンライン塾", "")
    s = re.sub(r"[\s（）()・、。｜|]", "", s)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def title_of(p: Path) -> str:
    m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1)) if m else ""


def check_limits(path: str, new: str) -> list[str]:
    errs = []
    p = PUBLIC / path.strip("/") / "index.html"
    h1m = re.search(r"<h1[^>]*>(.*?)</h1>", p.read_text(encoding="utf-8"), re.S)
    h1 = re.sub(r"<[^>]+>", "", h1m.group(1)) if h1m else ""
    if not (12 <= len(new) <= 42):
        errs.append(f"{path}: len {len(new)}")
    if display_width(new) > 66:
        errs.append(f"{path}: width {display_width(new)}")
    head = new.split("｜")[0]
    grams = {head[i:i + 3] for i in range(len(head) - 2)}
    if grams and not any(g in h1 for g in grams):
        errs.append(f"{path}: H1に題名の3-gramなし ({new} / {h1[:24]})")
    return errs


def title_sim_over71(titles: dict[str, str]) -> list[tuple[float, str, str]]:
    toksd = {u: toks(t) for u, t in titles.items()}
    out = []
    for (fa, ta), (fb, tb) in itertools.combinations(sorted(toksd.items()), 2):
        if not ta or not tb:
            continue
        j = len(ta & tb) / len(ta | tb)
        if j >= 0.71:
            out.append((j, fa, fb))
    return out


def apply_page(path: str, new: str) -> int:
    p = PUBLIC / path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    old = title_of(p)
    if old == new:
        return 0
    old_e = html.escape(old, quote=False)
    new_e = html.escape(new, quote=False)
    n = raw.count(old)
    raw = raw.replace(old, new).replace(old_e, new_e)
    p.write_text(raw, encoding="utf-8")
    return n


def bump_date(path: str) -> bool:
    """対象ページの更新日を3点（meta・dateModified・可視の更新日）そろえて TODAY にする。"""
    p = PUBLIC / path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    m = re.search(r'<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"'
                  r'|<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"', raw)
    if not m:
        return False
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return False
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    # 可視の日付表記（更新日の<time>内／素のテキスト）を差し替え
    raw = re.sub(r'<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 f'<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    p.write_text(raw, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    errs: list[str] = []
    for path, (new, _typ) in PLAN.items():
        if path in PROTECTED:
            errs.append(f"{path}: protected")
            continue
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            errs.append(f"{path}: missing")
            continue
        errs += check_limits(path, new)

    if args.check:
        todo = [path for path, (new, _t) in PLAN.items()
                if title_of(PUBLIC / path.strip("/") / "index.html") != new]
        if todo or errs:
            print(f"s95_title_types: 未適用 {len(todo)}ページ / 制約エラー {len(errs)}件")
            for e in errs:
                print("  ", e)
            for t in todo[:10]:
                print("  todo:", t)
            return 1
        print("s95_title_types: PASS")
        return 0

    if errs:
        print("制約エラー:")
        print("\n".join(errs))
        return 1

    all_titles = {}
    for p in PUBLIC.rglob("index.html"):
        all_titles["/" + str(p.relative_to(PUBLIC)).replace("index.html", "")] = title_of(p)
    before = title_sim_over71(all_titles)
    changed = 0
    bumped = 0
    for path, (new, _typ) in PLAN.items():
        n = apply_page(path, new)
        changed += n
        if n and bump_date(path):
            bumped += 1
    all_titles = {}
    for p in PUBLIC.rglob("index.html"):
        all_titles["/" + str(p.relative_to(PUBLIC)).replace("index.html", "")] = title_of(p)
    after = title_sim_over71(all_titles)
    counts: dict[str, int] = {}
    for _p, (_n, typ) in PLAN.items():
        counts[typ] = counts.get(typ, 0) + 1
    print(f"s95_title_types: {len(PLAN)}ページ適用（{counts}） / 置換 {changed}箇所 / 更新日 {bumped}ページ / "
          f"title_sim0.71: {len(before)}→{len(after)}")
    for j, a, b in after[:10]:
        print(f"  {j:.2f} {a} <-> {b}")
    return 0 if not after else 1


if __name__ == "__main__":
    sys.exit(main())
