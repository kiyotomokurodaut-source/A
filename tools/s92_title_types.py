#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: 主要ページのタイトルを4型（対策型／参考書型／データ型／判断型）へ分散。

    python3 tools/s92_title_types.py            # 適用（冪等）
    python3 tools/s92_title_types.py --check    # 未適用なら exit 1

- 「◯◯に強い塾・黒田塾」の同型並びが残る主要ページのうち、内容（2027年度配点・
  過去問と教材・塾選びの判断材料）が実際に載っているページを選び、
  title / og:title / twitter:title / JSON-LD の同一文字列を新しい題名へ差し替える。
- Muse r364 の勝負ページ（前方一致タイトル）および s8x/s9x 生成ページには触れない。
- 制約: 12〜42字、SERP表示幅66以内、H1に題名の3文字n-gramを含む、title_sim 0.71以上0件。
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

# path: (new_title, type)
PLAN: dict[str, tuple[str, str]] = {
    # ---- データ型（2027年度 配点・日程の一次データを本文に掲載） ----
    "/specialty/waseda-seikei/": ("早稲田大学政治経済学部 2027年度 共通テスト利用50名と配点｜黒田塾", "データ型"),
    "/specialty/waseda-hogaku/": ("早稲田大学法学部 2027年度 国語と英語の配点｜黒田塾", "データ型"),
    "/specialty/waseda-shogaku/": ("早稲田大学商学部 2027年度 英語・国語と社会の配点｜黒田塾", "データ型"),
    "/specialty/waseda-bungaku/": ("早稲田大学文学部 2027年度 国語と地歴の配点｜黒田塾", "データ型"),
    "/specialty/waseda-kyoiku/": ("早稲田大学教育学部 2027年度 学科別の配点｜黒田塾", "データ型"),
    "/specialty/waseda-rikou/": ("早稲田大学理工3学部 2027年度 数学・理科・英語360点｜黒田塾", "データ型"),
    "/specialty/keio-keizai/": ("慶應義塾大学経済学部 2027年度 数学と地歴の選択配点｜黒田塾", "データ型"),
    "/specialty/keio-hogaku/": ("慶應義塾大学法学部 2027年度 英語と地歴の配点｜黒田塾", "データ型"),
    "/specialty/keio-shogaku/": ("慶應義塾大学商学部 2027年度 A方式B方式の配点｜黒田塾", "データ型"),
    "/specialty/keio-bungaku/": ("慶應義塾大学文学部 2027年度 小論文と地歴の配点｜黒田塾", "データ型"),
    "/specialty/keio-igaku/": ("慶應義塾大学医学部 2027年度 第1次500点の配点｜黒田塾", "データ型"),
    "/specialty/keio-yakugaku/": ("慶應義塾大学薬学部 2027年度 化学150点の配点｜黒田塾", "データ型"),
    "/specialty/keio-sfc/": ("慶應義塾大学SFC 2027年度 小論文と数学の配点｜黒田塾", "データ型"),
    "/specialty/icu/": ("ICU 2027年度 英語と面接の配点｜黒田塾", "データ型"),
    # ---- 参考書型（過去問・教材の使い方を本文に掲載） ----
    "/specialty/kankandoritsu/": ("関関同立の過去問と教材｜4大学の配点・方式｜黒田塾", "参考書型"),
    "/specialty/todai-bunkei/": ("東大文系の数学 教材と過去問｜科目配分と記述｜黒田塾", "参考書型"),
    "/specialty/igakubu-shiritsu/": ("私立医学部の過去問と教材｜理科は除く対応範囲｜黒田塾", "参考書型"),
    # ---- 判断型（塾選び・必要かの判断材料を本文に掲載） ----
    "/specialty/nitto-komasen/": ("日東駒専の塾はどこがいい？比較5基準｜黒田塾", "判断型"),
    "/specialty/sankinkoryu/": ("産近甲龍の対策は？方式の選び方と塾の範囲｜黒田塾", "判断型"),
    "/specialty/seisei-meigaku/": ("成成明学獨國武の塾はどこがいい？選び方｜黒田塾", "判断型"),
    "/specialty/daitoa-teikoku/": ("大東亜帝国の塾は必要か｜基礎を固め直す順番｜黒田塾", "判断型"),
    "/specialty/kyutei/": ("旧帝大対策はどこから？7大学の配点と記述｜黒田塾", "判断型"),
    "/specialty/igakubu-juku/": ("医学部の塾は必要か｜理科は分担、対応範囲｜黒田塾", "判断型"),
    "/specialty/kobo-suisen/": ("公募推薦は塾が必要か｜出願条件と一般選抜の両立｜黒田塾", "判断型"),
    # ---- 対策型 ----
    "/specialty/waseda-eigo/": ("早稲田大学の英語対策｜学部別の長文と英作文｜黒田塾", "対策型"),
    "/specialty/kokugakuin/": ("國學院大學の対策｜学部別の科目と配点の読み方｜黒田塾", "対策型"),
    "/specialty/igakubu-kokkouritsu/": ("国公立医学部 共通テストと面接の配点｜黒田塾", "データ型"),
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
        todo = [path for path, (new, _t) in PLAN.items() if title_of(PUBLIC / path.strip("/") / "index.html") != new]
        if todo or errs:
            print(f"s92_title_types: 未適用 {len(todo)}ページ / 制約エラー {len(errs)}件")
            for e in errs:
                print("  ", e)
            for t in todo[:10]:
                print("  todo:", t)
            return 1
        print("s92_title_types: PASS")
        return 0

    if errs:
        print("制約エラー:")
        print("\n".join(errs))
        return 1

    # 適用前後に title_sim を確認
    all_titles = {}
    for p in PUBLIC.rglob("index.html"):
        all_titles["/" + str(p.relative_to(PUBLIC)).replace("index.html", "")] = title_of(p)
    before = title_sim_over71(all_titles)
    changed = 0
    for path, (new, _typ) in PLAN.items():
        changed += apply_page(path, new)
    all_titles = {}
    for p in PUBLIC.rglob("index.html"):
        all_titles["/" + str(p.relative_to(PUBLIC)).replace("index.html", "")] = title_of(p)
    after = title_sim_over71(all_titles)
    counts = {}
    for _p, (_n, typ) in PLAN.items():
        counts[typ] = counts.get(typ, 0) + 1
    print(f"s92_title_types: {len(PLAN)}ページ適用（{counts}） / title_sim0.71: {len(before)}→{len(after)}")
    for j, a, b in after[:10]:
        print(f"  {j:.2f} {a} <-> {b}")
    return 0 if not after else 1


if __name__ == "__main__":
    sys.exit(main())
