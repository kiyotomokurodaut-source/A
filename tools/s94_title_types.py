#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第94弾: 残る「◯◯に強い塾・黒田塾」型タイトルのうち35ページを4型
（対策型／参考書型／データ型／判断型）へ書き換える。

    python3 tools/s94_title_types.py            # 適用（冪等）
    python3 tools/s94_title_types.py --check    # 未適用なら exit 1

- 第93弾（44ページ）の続き。残り46ページのうち、
  推薦・総合型 11ページ（東洋・獨協・龍谷・専修・明治学院・学習院・甲南・駒澤・成城・ICU・成蹊）と、
  難関私大の英語・国語・数学の学部別ページ 24ページ。
- この24ページは本文に配点・時間の数値がない（「数値は要項で確認」と明記）ため、
  題名に数値は書かず、本文の記載（長文読解中心・語彙文法・標準問題・形式演習など）の範囲で書く。
- 推薦・総合型11ページも、本文にある「指定校推薦の校内選考・評定」「総合型の書類・面接」
  「リベラルアーツの問い」などの記載の範囲で書く。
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
    # ---- 推薦・総合型 11（判断型・対策型） ----
    "/specialty/toyo-suisen/": ("東洋の推薦・総合型｜指定校と総合型の確認順｜黒田塾", "判断型"),
    "/specialty/dokkyo-suisen/": ("獨協の推薦・総合型｜語学の志望理由書と面接の準備｜黒田塾", "対策型"),
    "/specialty/ryukoku-suisen/": ("龍谷の推薦・総合型｜学部ごとの方式確認と書類づくり｜黒田塾", "対策型"),
    "/specialty/senshu-suisen/": ("専修の推薦・総合型｜実学の志望理由書と面接の準備｜黒田塾", "対策型"),
    "/specialty/meiji-gakuin-suisen/": ("明治学院の推薦・総合型｜社会との関わりを書類で示す｜黒田塾", "対策型"),
    "/specialty/gakushuin-suisen/": ("学習院の推薦・総合型｜指定校と総合型の違いから確認｜黒田塾", "判断型"),
    "/specialty/konan-suisen/": ("甲南の推薦・総合型｜関心と学部の学びの接続の作り方｜黒田塾", "対策型"),
    "/specialty/komazawa-suisen/": ("駒澤の推薦・総合型｜校内選考と評定の確認から始める｜黒田塾", "判断型"),
    "/specialty/seijo-suisen/": ("成城の推薦・総合型｜文系学部の志望理由と面接の対策｜黒田塾", "対策型"),
    "/specialty/icu-suisen/": ("ICUの推薦・総合型｜リベラルアーツの学びの問いの書き方｜黒田塾", "対策型"),
    "/specialty/seikei-suisen/": ("成蹊の推薦・総合型｜実施方式の確認から始める手順｜黒田塾", "判断型"),
    # ---- 難関私大 英語・国語・数学の学部別 24（対策型・参考書型・判断型） ----
    "/specialty/senshu-eigo/": ("専修大学の英語対策｜長文の時間配分と語彙の確認｜黒田塾", "対策型"),
    "/specialty/nihon-hogaku-eigo/": ("日大法学部の英語対策｜長文と語彙・文法の優先順｜黒田塾", "対策型"),
    "/specialty/toyo-kokusai-eigo/": ("東洋国際学部の英語対策｜長文読解と語彙の仕上げ方｜黒田塾", "対策型"),
    "/specialty/kokushikan-eigo/": ("国士舘の英語 過去問と基本問題の取り切り方｜黒田塾", "参考書型"),
    "/specialty/dokkyo-eigo/": ("獨協大学の英語対策｜標準問題の取り切りと形式演習｜黒田塾", "対策型"),
    "/specialty/meiji-gakuin-eigo/": ("明治学院の英語 過去問の回し方と形式演習｜黒田塾", "参考書型"),
    "/specialty/kokugakuin-bungaku-kokugo/": ("國學院文学部の国語対策｜現代文と古文の配分の決め方｜黒田塾", "対策型"),
    "/specialty/seikei-keizai-eigo/": ("成蹊経済学部の英語対策｜長文読解の速度と形式の確認｜黒田塾", "対策型"),
    "/specialty/seijo-eigo/": ("成城英語の塾｜長文と語彙の順番の立て方｜黒田塾", "判断型"),
    "/specialty/komazawa-eigo/": ("駒澤大学の英語対策｜長文読解と知識問題の取り方｜黒田塾", "対策型"),
    "/specialty/meiji-gakuin-kokusai-eigo/": ("明治学院国際学部の英語対策｜長文の読み方と形式演習｜黒田塾", "対策型"),
    "/specialty/tokai-daigaku-eigo/": ("東海英語の塾｜基本問題を取り切る順番｜黒田塾", "判断型"),
    "/specialty/tokai-daigaku-ko-sugaku/": ("東海工学部の数学対策｜範囲確認と計算の精度の上げ方｜黒田塾", "対策型"),
    "/specialty/seikei-eigo/": ("成蹊英語の塾｜過去問と長文教材の進め方｜黒田塾", "参考書型"),
    "/specialty/komazawa-keiei-eigo/": ("駒澤経営学部の英語対策｜長文と語彙の仕上げ順｜黒田塾", "対策型"),
    "/specialty/daito-bunka-eigo/": ("大東文化英語の塾｜基本問題を取り切る順番｜黒田塾", "判断型"),
    "/specialty/teikyo-eigo/": ("帝京英語の塾｜過去問と基本問題の教材｜黒田塾", "参考書型"),
    "/specialty/teikyo-keizai-eigo/": ("帝京経済学部の英語対策｜基本問題の精度の上げ方｜黒田塾", "対策型"),
    "/specialty/kokugakuin-eigo/": ("國學院大學の英語対策｜標準問題と形式演習の配分｜黒田塾", "対策型"),
    "/specialty/asia-daigaku-eigo/": ("亜細亜英語の塾｜毎日の学習の形の作り方｜黒田塾", "判断型"),
    "/specialty/senshu-keizai-sugaku/": ("専修経済学部の数学対策｜範囲確認と取る問題の選び方｜黒田塾", "対策型"),
    "/specialty/musashi-eigo/": ("武蔵英語の塾｜過去問の使い方と標準問題｜黒田塾", "参考書型"),
    "/specialty/nihon-eigo/": ("日本大学の英語対策｜長文と語彙・文法の穴の埋め方｜黒田塾", "対策型"),
    "/specialty/daito-bunka-bungaku-kokugo/": ("大東文化文学部の国語対策｜現代文と古文の配点確認｜黒田塾", "対策型"),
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
            print(f"s94_title_types: 未適用 {len(todo)}ページ / 制約エラー {len(errs)}件")
            for e in errs:
                print("  ", e)
            for t in todo[:10]:
                print("  todo:", t)
            return 1
        print("s94_title_types: PASS")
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
    print(f"s94_title_types: {len(PLAN)}ページ適用（{counts}） / 置換 {changed}箇所 / 更新日 {bumped}ページ / "
          f"title_sim0.71: {len(before)}→{len(after)}")
    for j, a, b in after[:10]:
        print(f"  {j:.2f} {a} <-> {b}")
    return 0 if not after else 1


if __name__ == "__main__":
    sys.exit(main())
