#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: タイトル類似 0.71 以上（scripts/title_sim.py）の解消。冪等・--check対応。

対象は r394 統合で入ったテンプレ見出し（推薦・総合型 66本／過去問の型 11本／
入試変更点 4本／その他 82本）。見出しの主題部分を短く言い換え、説明部分は
「｜」の後ろへ移す。H1 の 3-gram 一致（deep #123）と表示幅 ≤66（deep #121）を保つ。
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


MANUAL = {
    "/specialty/hiroshima-suisen/": "広島大学 推薦・総合型の方式確認｜書類・面接｜黒田塾",
    "/specialty/kenritsu-hiroshima-suisen/": "県立広島大学 推薦・総合型の進め方｜書類・面接｜黒田塾",
    "/specialty/tokushima-suisen/": "徳島大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/ibaraki-suisen/": "茨城大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/meijo-suisen/": "名城大学 推薦・総合型の進め方｜書類・面接｜黒田塾",
    "/specialty/kyushu-suisen/": "九州大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/shinshu-suisen/": "信州大学 推薦・総合型の準備｜書類・面接｜黒田塾",
    "/specialty/miyazaki-suisen/": "宮崎大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/nagasaki-suisen/": "長崎大学 推薦・総合型の進め方｜書類・面接｜黒田塾",
    "/specialty/nanzan-suisen/": "南山大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/okayama-suisen/": "岡山大学 推薦・総合型の進め方｜書類・面接｜黒田塾",
    "/specialty/toyama-suisen/": "富山大学 推薦・総合型の準備｜書類・面接｜黒田塾",
    "/specialty/saga-suisen/": "佐賀大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/shiga-suisen/": "滋賀大学 推薦・総合型の進め方｜書類・面接｜黒田塾",
    "/specialty/teikyo-suisen/": "帝京大学 推薦・総合型の確認｜書類・面接｜黒田塾",
    "/specialty/todai-suisen/": "東京大学 推薦・総合型の進め方｜書類・面接｜黒田塾",
    "/specialty/nihon-hogaku-eigo/": "日大法学部英語の参考書ルート｜語彙・文法と長文の順番｜黒田塾",
    "/specialty/teikyo-keizai-eigo/": "帝京経済学部英語の参考書ルート｜語彙・文法と長文の順番｜黒田塾",
    "/study-guides/chu3-haru-benkyo/": "中3の春は定期テストと受験の基礎を分ける｜内申と基礎の固め方",
    "/study-guides/kou3-haru-benkyo/": "高3の春は夏の演習の土台を最終確認する｜4〜6月に固める科目",
}


def dw(t: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in t)


def toks(s: str):
    s = re.sub(r"｜.*$", "", s)
    s = s.replace("黒田塾", "").replace("オンライン塾", "")
    s = re.sub(r"[\s（）()・、。｜|]", "", s)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def read(url: str):
    p = PUBLIC / url.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    t = re.search(r"<title>(.*?)</title>", raw, re.S).group(1)
    h = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    h1 = re.sub(r"<[^>]+>", "", h.group(1)) if h else ""
    hm = re.search(r"<h2[^>]*>(.*?)</h2>", raw, re.S)
    return p, raw, t, h1


def ok_constraints(new: str, h1: str) -> bool:
    if not (15 <= len(new) <= 65):
        return False
    if dw(new) > 66:
        return False
    head = new.split("｜")[0]
    grams = {head[i:i + 3] for i in range(len(head) - 2)}
    return any(g in h1 for g in grams)


def transform(url: str, title: str, h1: str) -> str | None:
    head = title.split("｜")[0]
    parts = title.split("｜")
    if url.endswith("-suisen/") and "の推薦・総合型対策" in head:
        u = head.replace("の推薦・総合型対策塾", "").replace("の推薦・総合型対策", "")
        cand = f"{u} 推薦・総合型｜方式確認と書類・面接｜黒田塾"
        return cand if ok_constraints(cand, h1) else None
    if "/kakomon-kata-" in url and "過去問の型レビュー" in head:
        u = head.replace("過去問の型レビュー", "")
        cand = f"{u}過去問の型｜大問構成と目標点の置き方｜黒田塾"
        return cand if ok_constraints(cand, h1) else None
    if "nyushi-henkoten" in url and "入試変更点の確認方法" in head:
        u = head.replace("入試変更点の確認方法", "")
        cand = f"{u}入試変更点｜募集要項と変更予告｜黒田塾"
        return cand if ok_constraints(cand, h1) else None
    # その他: 説明部分を先頭へ（回転）
    if len(parts) >= 3 and parts[-1] == "黒田塾":
        mid = "｜".join(parts[1:-1])
        cand = f"{mid}｜{head}｜黒田塾"
        if ok_constraints(cand, h1):
            return cand
        # 幅が超える場合は先頭の語だけ使う
        first = mid.split("｜")[0]
        cand = f"{first}｜{head}｜黒田塾"
        if ok_constraints(cand, h1):
            return cand
    if len(parts) == 2:
        cand = f"{parts[1]}｜{head}"
        if ok_constraints(cand, h1):
            return cand
    return None



def variants(url: str, title: str, h1: str):
    head = title.split("｜")[0]
    cands = []
    if url.endswith("-suisen/"):
        u = head.split(" ")[0].replace("の推薦・総合型対策塾", "").replace("の推薦・総合型対策", "").replace("の推薦・総合型選抜", "").replace("の推薦・総合型", "")
        if " " in head and head.split(" ")[0]:
            u = head.split(" ")[0]
        for tail in [" 推薦・総合型", " 推薦・総合型の確認", " 推薦・総合型の進め方", " 推薦・総合型の準備", " 推薦・総合型入試の確認"]:
            cands.append(f"{u}{tail}｜方式確認と書類・面接｜黒田塾")
    elif "/kakomon-kata-" in url:
        u = head.replace("過去問の型レビュー", "").replace("過去問の型", "")
        for tail in ["過去問の型", "過去問の型の確認", "過去問の型と配分", "過去問の型レビュー"]:
            cands.append(f"{u}{tail}｜大問構成と目標点の置き方｜黒田塾")
    elif "nyushi-henkoten" in url:
        u = head.replace("入試変更点の確認方法", "").replace("入試変更点", "")
        for tail in ["入試変更点", "入試変更点の確認", "入試変更点の読み方"]:
            cands.append(f"{u}{tail}｜募集要項と変更予告｜黒田塾")
    else:
        parts = title.split("｜")
        core = parts[0]
        for tail in ["", "の確認", "の順番", "の進め方", "の考え方", "の注意点", "の整理"]:
            c = f"{core}{tail}｜黒田塾"
            cands.append(c)
    return [c for c in cands if ok_constraints(c, h1)]


def bad_pairs(titles: dict[str, str]):
    pages = {u: toks(t) for u, t in titles.items()}
    out = []
    for (fa, ta), (fb, tb) in itertools.combinations(sorted(pages.items()), 2):
        if not ta or not tb:
            continue
        j = len(ta & tb) / len(ta | tb)
        if j >= 0.71:
            out.append((round(j, 2), fa, fb))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    titles = {}
    h1s = {}
    paths = {}
    for p in sorted(PUBLIC.rglob("index.html")):
        raw = p.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        if not m:
            continue
        u = "/" + str(p.relative_to(PUBLIC)).replace("index.html", "")
        titles[u] = m.group(1)
        h = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        h1s[u] = re.sub(r"<[^>]+>", "", h.group(1)) if h else ""
        paths[u] = p
    bp = bad_pairs(titles)
    bad = sorted({x for _, a, b in bp for x in (a, b)})
    changed = []
    for u in bad:
        cand = transform(u, titles[u], h1s[u])
        if not cand or cand == titles[u]:
            continue
        # 既存タイトルとの重複回避
        if any(t == cand and k != u for k, t in titles.items()):
            continue
        new_t = cand
        p = paths[u]
        raw = p.read_text(encoding="utf-8")
        old = titles[u]
        new = re.sub(r"<title>.*?</title>", f"<title>{new_t}</title>", raw, count=1, flags=re.S)
        new = new.replace(f'content="{old}" property="og:title"', f'content="{new_t}" property="og:title"')
        new = new.replace(f'content="{old}" name="twitter:title"', f'content="{new_t}" name="twitter:title"')
        new = new.replace(f'property="og:title" content="{old}"', f'property="og:title" content="{new_t}"')
        new = new.replace(f'name="twitter:title" content="{old}"', f'name="twitter:title" content="{new_t}"')
        titles[u] = new_t
        changed.append(u)
        if not args.check:
            p.write_text(new, encoding="utf-8")
    # 手動の最終調整（近い組の残り）
    for u, cand in MANUAL.items():
        if u not in titles or titles[u] == cand:
            continue
        if not ok_constraints(cand, h1s[u]):
            print("MANUAL constraint fail", u, cand)
            continue
        if any(t == cand and k != u for k, t in titles.items()):
            print("MANUAL duplicate", u, cand)
            continue
        old = titles[u]
        p = paths[u]
        raw = p.read_text(encoding="utf-8")
        new = re.sub(r"<title>.*?</title>", f"<title>{cand}</title>", raw, count=1, flags=re.S)
        new = new.replace(f'content="{old}" property="og:title"', f'content="{cand}" property="og:title"')
        new = new.replace(f'content="{old}" name="twitter:title"', f'content="{cand}" name="twitter:title"')
        new = new.replace(f'property="og:title" content="{old}"', f'property="og:title" content="{cand}"')
        new = new.replace(f'name="twitter:title" content="{old}"', f'name="twitter:title" content="{cand}"')
        titles[u] = cand
        changed.append(u)
        if not args.check:
            p.write_text(new, encoding="utf-8")
    # 残った近い組は、バリエーションで解消を試みる
    for _ in range(6):
        remaining = bad_pairs(titles)
        if not remaining:
            break
        fixed_any = False
        for j, a, b in remaining:
            for u in (a, b):
                tried = False
                for cand in variants(u, titles[u], h1s[u]):
                    if cand == titles[u]:
                        continue
                    if any(t == cand and k != u for k, t in titles.items()):
                        continue
                    old = titles[u]
                    titles[u] = cand
                    # まだ他の組と当たるならやり直し
                    if any(u in (x, y) for _j, x, y in bad_pairs({k: titles[k] for k in {u} | {y for _jj, x, y in remaining if x == u} | {x for _jj, x, y in remaining if y == u}})):
                        titles[u] = old
                        continue
                    p = paths[u]
                    raw = p.read_text(encoding="utf-8")
                    new = re.sub(r"<title>.*?</title>", f"<title>{cand}</title>", raw, count=1, flags=re.S)
                    new = new.replace(f'content="{old}" property="og:title"', f'content="{cand}" property="og:title"')
                    new = new.replace(f'content="{old}" name="twitter:title"', f'content="{cand}" name="twitter:title"')
                    new = new.replace(f'property="og:title" content="{old}"', f'property="og:title" content="{cand}"')
                    new = new.replace(f'name="twitter:title" content="{old}"', f'name="twitter:title" content="{cand}"')
                    if not args.check:
                        p.write_text(new, encoding="utf-8")
                    changed.append(u)
                    fixed_any = True
                    tried = True
                    break
                if tried:
                    break
            if fixed_any:
                break
        if not fixed_any:
            break
    remaining = bad_pairs(titles)
    print(f"s98_titles: changed {len(changed)} pages / remaining bad pairs {len(remaining)}")
    for j, a, b in remaining[:15]:
        print("  ", j, a, "||", titles[a], " <> ", b, "||", titles[b])
    if args.check and remaining:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
