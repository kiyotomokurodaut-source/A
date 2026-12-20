#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第89弾: title_sim（bigram Jaccard 0.71以上）のカニバリ解消。

    python3 tools/s89_title_dedupe.py            # 適用（冪等）
    python3 tools/s89_title_dedupe.py --check    # 未適用の確認だけ（exit 1）

方針:
- 0.71以上のペア223件のうち、共通テンプレートで重なっている見出しを差別化する。
  * 「東大卒の塾長が教えるX｜Y」→「X｜東大卒の塾長がY」（接頭辞の共有を解く）
  * 「◯◯大学に強い塾・黒田塾｜SUB」→「◯◯大学｜SUB｜黒田塾」
  * 「◯◯大学の推薦・総合型に強い塾・黒田塾｜方式確認と対策」→「◯◯大学 推薦・総合型｜方式確認と対策｜黒田塾」
  * 「◯◯県の大学受験に強い黒田塾｜SUB」→「◯◯県｜SUB｜大学受験の黒田塾」
  * 「◯◯大学の共通テストボーダーは何割か｜SUB」→「東大 共通テストボーダー｜SUB」等
- Muse r364 の勝負ページ（前方一致タイトル）には触れない。
- s84〜s89 の生成ページ（tools/s8*_facts_qa.json に source があるページ）は
  生成器の --check を守るため対象外。
- 変更するのは <title> / og:title / twitter:title と、JSON-LD 内の同一文字列だけ。
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

SHORT = {"東京大学": "東大", "京都大学": "京大", "大阪大学": "阪大",
         "北海道大学": "北大", "東北大学": "東北大", "九州大学": "九大", "名古屋大学": "名大"}

# 個別に差別化するページ（ルール適用後の重複を解く）
OVERRIDES = {
    "/chugaku-juken/online/": "中学受験のオンライン塾の選び方｜東大卒の塾長が見る5点",
    "/daigaku-juken/kyotsu-test/": "共通テストの年間計画｜東大卒の塾長が優先順位を設計",
    "/hikaku/online-ryoukin/": "オンライン個別の費用｜東大卒の塾長が総額の出し方",
    "/specialty/kumamoto-suisen/": "熊本大学の推薦入試｜総合型・公募の確認点と対策｜黒田塾",
    "/study-guides/kyodai-kokugo/": "京大国語｜東大卒の塾長が記述答案の進め方",
    # 大学別の共通テストボーダー（7大学）: 大学固有の語を頭に置いて差別化
    "/study-guides/todai-border/": "東大 共通テストボーダー 科類別｜文科・理科の得点率｜黒田塾",
    "/study-guides/kyodai-border/": "京大 共通テストボーダー 文系・理系｜学部別の得点率｜黒田塾",
    "/study-guides/handai-border/": "阪大 共通テストボーダー 歯・薬・工｜学部別の得点率｜黒田塾",
    "/study-guides/hokudai-border/": "北大 共通テストボーダー 総合入試｜区分別の得点率｜黒田塾",
    "/study-guides/tohoku-border/": "東北大 共通テストボーダー 川内・青葉山｜学部別の得点率｜黒田塾",
    "/study-guides/kyushu-border/": "九大 共通テストボーダー 共創・芸工｜学部別の得点率｜黒田塾",
    "/study-guides/nagoya-border/": "名大 共通テストボーダー 情報・農・医｜学部別の得点率｜黒田塾",
    # 同一テーマの重複（1.00）を差別化
    "/specialty/kobe-gaidai/": "神戸市外大｜東大卒塾長が直接指導｜黒田塾",
    "/kyotsu/joho/": "共テ情報Iの対策｜配点25点のプログラミングとデータ｜黒田塾",
    "/juku/saijuken/": "再受験の塾｜使える時間から計画を組む｜黒田塾",
    "/juku/kisotsu/": "既卒の塾｜学習リズムと出願の整え方｜黒田塾",
    "/juku/oya-mensetsu/": "保護者の塾面談｜塾選びの確認点｜黒田塾",
}

# H1 も一緒に直すページ（title の主題語を H1 に含めるため）
H1_OVERRIDES = {
    "/juku/kisotsu/": (
        "既卒 塾は、学習のリズムと出願手続きを整え、毎日の計画で進める。",
        "既卒の塾は、学習のリズムと出願手続きを整え、毎日の計画で進める。",
    ),
}


def generated_paths() -> set[str]:
    out: set[str] = set()
    for f in (ROOT / "tools").glob("s8*_facts_qa.json"):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        for it in data:
            src = it.get("source", "")
            if src.startswith("https://kurodaschool.jp"):
                out.add(src[len("https://kurodaschool.jp"):])
    return out


def transform(title: str) -> str:
    m = re.match(r"^東大卒の塾長が教える(.+?)｜(.+)$", title)
    if m:
        return f"{m.group(1)}｜東大卒の塾長が{m.group(2)}"
    m = re.match(r"^(.+大学)に強い塾・黒田塾｜(.+)$", title)
    if m:
        return f"{m.group(1)}｜{m.group(2)}｜黒田塾"
    m = re.match(r"^(.+大学)の推薦・総合型に強い塾・黒田塾｜方式確認と対策$", title)
    if m:
        return f"{m.group(1)} 推薦・総合型｜方式確認と対策｜黒田塾"
    m = re.match(r"^(.+[県府都道])の大学受験に強い黒田塾｜(.+)$", title)
    if m:
        return f"{m.group(1)}｜{m.group(2)}｜大学受験の黒田塾"
    m = re.match(r"^(.+大学)の共通テストボーダーは何割か｜(.+)$", title)
    if m and m.group(1) in SHORT:
        return f"{SHORT[m.group(1)]} 共通テストボーダー｜{m.group(2)}"
    return title


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def new_title_for(path: str, old: str, gen: set[str]) -> str:
    if path in gen:
        return old
    if path in OVERRIDES and old != OVERRIDES[path]:
        # 既に差別化済みなら維持、未適用なら上書き
        return OVERRIDES[path]
    return transform(old)


def apply_to_html(raw: str, old: str, new: str) -> str:
    old_e = html.escape(old, quote=False)
    new_e = html.escape(new, quote=False)
    # <title>
    raw = raw.replace(f"<title>{old_e}</title>", f"<title>{new_e}</title>")
    # meta og:title / twitter:title（属性順は content→name と name→content の両方）
    raw = raw.replace(f'content="{old_e}" property="og:title"', f'content="{new_e}" property="og:title"')
    raw = raw.replace(f'property="og:title" content="{old_e}"', f'property="og:title" content="{new_e}"')
    raw = raw.replace(f'content="{old_e}" name="twitter:title"', f'content="{new_e}" name="twitter:title"')
    raw = raw.replace(f'name="twitter:title" content="{old_e}"', f'name="twitter:title" content="{new_e}"')
    # JSON-LD の name / headline（エスケープ済み文字列として出現）
    old_j = json.dumps(old, ensure_ascii=False)[1:-1]
    new_j = json.dumps(new, ensure_ascii=False)[1:-1]
    if old_j != new_j:
        raw = raw.replace(f'"name": "{old_j}"', f'"name": "{new_j}"')
        raw = raw.replace(f'"headline": "{old_j}"', f'"headline": "{new_j}"')
        raw = raw.replace(f'"name":"{old_j}"', f'"name":"{new_j}"')
        raw = raw.replace(f'"headline":"{old_j}"', f'"headline":"{new_j}"')
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    gen = generated_paths()
    changed = 0
    problems: list[str] = []
    for f in sorted(PUBLIC.rglob("index.html")):
        raw = f.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        if not m:
            continue
        old = html.unescape(m.group(1))
        path = "/" + str(f.relative_to(PUBLIC)).replace("index.html", "")
        new = new_title_for(path, old, gen)
        if new == old:
            continue
        if display_width(new) > 66:
            problems.append(f"{path}: 幅 {display_width(new)}")
            continue
        if not 15 <= len(new) <= 65:
            problems.append(f"{path}: 長さ {len(new)}")
            continue
        h1m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        h1 = re.sub(r"<[^>]+>", "", h1m.group(1)) if h1m else ""
        if path in H1_OVERRIDES:
            h1 = h1.replace(H1_OVERRIDES[path][0], H1_OVERRIDES[path][1])
        head = new.split("｜")[0]
        grams = {head[i:i + 3] for i in range(max(0, len(head) - 2))}
        if grams and not any(g in h1 for g in grams):
            problems.append(f"{path}: H1に主題語なし ({head} / {h1[:16]})")
            continue
        if args.check:
            # 未適用の検出: タイトルがまだ old のままなら未適用
            print(f"未適用: {path} :: {old[:40]} -> {new[:40]}")
            changed += 1
            continue
        out = apply_to_html(raw, old, new)
        if path in H1_OVERRIDES:
            h_old, h_new = H1_OVERRIDES[path]
            if h_new not in out and h_old in out:
                out = out.replace(h_old, h_new)
        if out != raw:
            f.write_text(out, encoding="utf-8")
            changed += 1
    if problems:
        print("\n".join(problems[:40]))
        print(f"問題 {len(problems)}件")
        return 1
    if args.check:
        print(f"第89弾 title_dedupe: PASS（未適用 0）" if changed == 0 else f"未適用 {changed}件")
        return 1 if changed else 0
    print(f"title_dedupe 適用: {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
