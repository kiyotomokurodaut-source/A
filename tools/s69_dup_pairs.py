#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第69弾-2: 同一大学の重複5組の共食いを、役割の棲み分けで解消する。

    python3 tools/s69_dup_pairs.py            # 実行（冪等）
    python3 tools/s69_dup_pairs.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

対象（2026-12-08 の実測。どちらも index 対象で、title の先頭がほぼ同一）:

    専門対策・大学群ハブ（残す役割）        塾選び・頼む範囲（役割を寄せる）
    /specialty/march/                     /specialty/march-juku/
    /specialty/kyutei/                    /specialty/kyutei-juku/
    /specialty/kankandoritsu/             /specialty/kankandoritsu-juku/
    /specialty/kyushu/                    /specialty/kyushu-dai/
    /specialty/tohoku/                    /specialty/tohoku-dai/

なぜ統合（301）ではなく棲み分けか:
- 3組（march・kyutei・kankandoritsu）は本文にすでに「このページと◯◯の違い」の節を持ち、
  「専門対策＝出題傾向・配点」「塾ページ＝頼む範囲・費用・時期」と役割が書き分けられている。
  ここを消して301すると、27,000字規模の固有本文（塾選び・費用・時期）が失われる。
- 残り2組（kyushu・tohoku）は -dai 側が site-wide の導線（477本）を受けており、
  301にすると477ファイルのリンク差し替えと、順位の付いているURLの消失を伴う。
  本文の役割を書き分け、相互リンクを張るほうが安全で、失うものが少ない。
- したがって、5組すべてで「title・description・H1の重複」を解消し、
  「専門対策」と「塾（頼む範囲・費用・時期）」の意図を分ける。301が必要かの判断は、
  GSCで両URLが同一クエリに表示されているのを確認してから行う（今はGSC未接続）。

変えるもの:
- 5ページ（-juku / -dai 側）の title・og:title・twitter:title・description・JSON-LD name。
  「◯◯に強い黒田塾」は専門対策側に残す（r148・r166の見出し改革を巻き戻さない）。
- kyushu・tohoku の2組に「役割の違い」節と相互リンクを追加。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

# path: (旧title, 新title, 旧description, 新description)
RETITLE = {
    "specialty/march-juku": (
        "MARCHに強い黒田塾｜MARCH合格実績多数の個別指導",
        "MARCHに強い塾・黒田塾｜MARCH合格実績多数のオンライン塾",
        "MARCH対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、"
        "5大学の形式差と志望学部の配点に合わせて頼む範囲を1つに絞り、計画と答案添削を進めます。"
        "入塾金なし・費用は月額のみ。45分の無料相談あり。",
        "MARCH塾を探している方へ。5大学の総点と英語の配点を並べ、答案添削・過去問の直し・計画管理の"
        "どれを頼むかを1つに絞ります。東大教育学部卒の代表が全回担当、入塾金なし。"
        "出題傾向は「MARCH専門対策」で。",
    ),
    "specialty/kyutei-juku": (
        "旧帝大に強い黒田塾｜旧帝大受験の個別指導・対策",
        "旧帝大に強い塾・黒田塾｜7大学対策のオンライン個別指導",
        "旧帝大対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、"
        "共通テストと二次試験の配分を大学ごとに設計し、記述答案の添削を中心に進めます。"
        "地方在住でも同じ条件で受講できます。",
        "旧帝大の塾を探している方へ。7大学の共通テストと2次の配分を並べ、答案添削・過去問の直し・"
        "計画管理のどれを頼むかを決めます。東大教育学部卒が全回担当、入塾金なし。"
        "出題傾向は「旧帝大専門対策」で。",
    ),
    "specialty/kankandoritsu-juku": (
        "関関同立に強い黒田塾｜関関同立受験の個別指導",
        "関関同立に強い塾・黒田塾｜4大学対策のオンライン個別指導",
        "関関同立対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、"
        "関大・関学・同志社・立命館の配点と日程に合わせて計画と答案添削を設計します。"
        "入塾金なし・費用は月額のみ。45分の無料相談あり。",
        "関関同立の塾を探している方へ。4大学の総点と英語の配点、費用、始める時期を並べ、"
        "塾に頼む範囲を1つに絞ります。東大教育学部卒が全回担当、入塾金なし。"
        "出題傾向は「関関同立の専門対策」で。",
    ),
    "specialty/kyushu-dai": (
        "九州大学に強い黒田塾｜九大受験の個別指導・対策",
        "九州大学に強い塾・黒田塾｜九大対策のオンライン個別指導",
        "九州大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、"
        "共通テストと個別試験の配分から文系科目の記述答案の添削、併願の組み方までを一人で担当します。"
        "入塾金なし・費用は月額のみ。",
        "九州大学の塾を探している方へ。共通テストと2次の配分から、答案添削・過去問の直し・"
        "計画管理のどれを頼むかを決めます。東大教育学部卒が全回担当、入塾金なし。"
        "配点と後期小論文は「九州大学専門対策」で。",
    ),
    "specialty/tohoku-dai": (
        "東北大学に強い黒田塾｜東北大受験の個別指導・対策",
        "東北大学に強い塾・黒田塾｜東北大対策のオンライン個別指導",
        "東北大学対策なら黒田塾。共通テストと個別試験の配分、文系科目の記述答案の添削、"
        "併願の組み方までを、東大教育学部卒の代表が一人で担当するオンライン個別指導です。"
        "入塾金なし・費用は月額のみ。",
        "東北大学の塾を探している方へ。文系4学部の2次配分から、答案添削・過去問の直し・"
        "計画管理のどれを頼むかを決めます。東大教育学部卒が全回担当、入塾金なし。"
        "配点と試験時間は「東北大学専門対策」で。",
    ),
}

# 役割の違いの節を足すページ: path -> (見出し, 本文html)
ROLE_SECTION = {
    "specialty/kyushu-dai": (
        "specialty/kyushu",
        "九州大学専門対策",
        "このページと「九州大学専門対策」の違い",
        "九州大学の配点・2次科目・後期の小論文といった出題の中身は"
        '<a href="/specialty/kyushu/">九州大学専門対策</a>'
        "で扱っています。このページは、その前段の「塾に何を頼むか、いくらで、いつから始めるか」に絞りました。"
        "志望学部が決まっていて対策の中身を知りたい場合は専門対策へ、まだ塾を決めていない場合は"
        "このページの順で読んでください。",
    ),
    "specialty/tohoku-dai": (
        "specialty/tohoku",
        "東北大学専門対策",
        "このページと「東北大学専門対策」の違い",
        "東北大学の配点・2次科目・試験時間といった出題の中身は"
        '<a href="/specialty/tohoku/">東北大学専門対策</a>'
        "で扱っています。このページは、その前段の「塾に何を頼むか、いくらで、いつから始めるか」に絞りました。"
        "志望学部が決まっていて対策の中身を知りたい場合は専門対策へ、まだ塾を決めていない場合は"
        "このページの順で読んでください。",
    ),
}

# 専門対策側から塾ページへの文脈リンク: path -> (リンク先, 文)
BACK_LINK = {
    "specialty/kyushu": (
        "specialty/kyushu-dai",
        "塾に何を頼むか・費用・始める時期から決めたい場合は、"
        '<a href="/specialty/kyushu-dai/">九州大学の塾（頼む範囲と費用）</a>で確認できます。'
        "学部別の配点はこのページ、頼み方と時期は塾ページ、という順で読むと迷いません。",
    ),
    "specialty/tohoku": (
        "specialty/tohoku-dai",
        "塾に何を頼むか・費用・始める時期から決めたい場合は、"
        '<a href="/specialty/tohoku-dai/">東北大学の塾（頼む範囲と費用）</a>で確認できます。'
        "学部別の配点はこのページ、頼み方と時期は塾ページ、という順で読むと迷いません。",
    ),
}

MARK_ROLE = '<!-- s69:role -->'
MARK_BACK = '<!-- s69:back-link -->'


def page_path(url: str) -> Path:
    return PUBLIC / url.strip("/") / "index.html"


def swap_title(h: str, old: str, new: str) -> str:
    pairs = [
        (f"<title>{old}</title>", f"<title>{new}</title>"),
        (f'content="{old}" property="og:title"', f'content="{new}" property="og:title"'),
        (f'content="{old}" name="twitter:title"', f'content="{new}" name="twitter:title"'),
        (f'content="{old}" property="og:image:alt"', f'content="{new}" property="og:image:alt"'),
        (f'content="{old}" name="twitter:image:alt"', f'content="{new}" name="twitter:image:alt"'),
        (f'"name":"{old}"', f'"name":"{new}"'),
    ]
    for a, b in pairs:
        h = h.replace(a, b)
    return h


def swap_desc(h: str, old: str, new: str) -> str:
    pairs = [
        (f'content="{old}" name="description"', f'content="{new}" name="description"'),
        (f'content="{old}" property="og:description"', f'content="{new}" property="og:description"'),
        (f'content="{old}" name="twitter:description"', f'content="{new}" name="twitter:description"'),
        (f'"description":"{old}"', f'"description":"{new}"'),
    ]
    for a, b in pairs:
        h = h.replace(a, b)
    return h


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    problems: list[str] = []

    for path, (old_t, new_t, old_d, new_d) in RETITLE.items():
        p = page_path(path)
        h = p.read_text(encoding="utf-8")
        if new_t in h:
            continue
        if old_t not in h:
            problems.append(f"{path}: 旧titleが見つからない")
            continue
        h = swap_title(h, old_t, new_t)
        h = swap_desc(h, old_d, new_d)
        if not args.check:
            p.write_text(h, encoding="utf-8")

    for path, (other, other_label, heading, body) in ROLE_SECTION.items():
        p = page_path(path)
        h = p.read_text(encoding="utf-8")
        if MARK_ROLE in h:
            continue
        anchor = '<section id="issues">'
        if anchor not in h:
            problems.append(f"{path}: issues 節が見つからない")
            continue
        section = (
            f'{MARK_ROLE}<section id="s69-role"><h2>{heading}</h2><p>{body}</p></section>'
        )
        h = h.replace(anchor, section + anchor, 1)
        if not args.check:
            p.write_text(h, encoding="utf-8")

    for path, (target, sentence) in BACK_LINK.items():
        p = page_path(path)
        h = p.read_text(encoding="utf-8")
        if MARK_BACK in h:
            continue
        anchor = '<nav aria-label="関連ページ"'
        i = h.find(anchor)
        if i < 0:
            problems.append(f"{path}: 関連ページnavが見つからない")
            continue
        h = h[:i] + f"{MARK_BACK}<p>{sentence}</p>" + h[i:]
        if not args.check:
            p.write_text(h, encoding="utf-8")

    # 検証（適用後の実ファイルを見る）
    if args.check:
        print(f"重複5組: title差し替え予定 {len(RETITLE)} / 役割節 {len(ROLE_SECTION)} / 戻りリンク {len(BACK_LINK)}")
        return 0 if not problems else 1
    for path, (_o, new_t, _od, _nd) in RETITLE.items():
        h = page_path(path).read_text(encoding="utf-8")
        if new_t not in h:
            problems.append(f"{path}: 新titleが入っていない")
    for path in ROLE_SECTION:
        if MARK_ROLE not in page_path(path).read_text(encoding="utf-8"):
            problems.append(f"{path}: 役割の違い節が無い")
    for path in BACK_LINK:
        if MARK_BACK not in page_path(path).read_text(encoding="utf-8"):
            problems.append(f"{path}: 戻りリンクが無い")

    # title 重複の確認
    titles: dict[str, str] = {}
    dup = []
    for f in PUBLIC.rglob("index.html"):
        m = re.search(r"<title>(.*?)</title>", f.read_text(encoding="utf-8"))
        if not m:
            continue
        t = m.group(1)
        if t in titles:
            dup.append((t, str(f.relative_to(PUBLIC)), titles[t]))
        titles[t] = str(f.relative_to(PUBLIC))

    print(f"重複5組: title差し替え {len(RETITLE)} / 役割節 {len(ROLE_SECTION)} / 戻りリンク {len(BACK_LINK)}")
    if dup:
        print("title 重複:", dup[:5])
    if problems:
        for x in problems:
            print(" !", x)
    return 0 if not problems and not dup else 1


if __name__ == "__main__":
    sys.exit(main())
