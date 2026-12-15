#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第71弾-1: 5〜10位台で表示されながらクリックが0のページの、検索結果での見え方を直す。

    python3 tools/s71_serp.py            # 実行（冪等）
    python3 tools/s71_serp.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

根拠（Search Console 2026-09-30〜12-03、`downloads/gsc_perf/`）:

| ページ | 表示 | クリック | CTR | 平均順位 | 主な検索語 |
| --- | ---: | ---: | ---: | ---: | --- |
| /specialty/kyutei/ | 255 | 3 | 1.18% | 7.42 | 旧帝大 142表示・0クリック・6.01位／旧帝 54表示・0クリック・9.59位 |
| /terms/kobosei-suisen/ | 136 | 0 | 0% | 9.69 | 公募推薦 41・公募制推薦とは 28・公募推薦とは 18（計95表示・0クリック） |
| /juku/ | 146 | 1 | 0.68% | 8.86 | （個別指導塾の選び方系。題名にブランド名がない） |
| /study-guides/kounai-senko/ | 103 | 0 | 0% | 8.83 | 校内選考とは 10表示・5.7位／校内選考 10表示・7.1位（0クリック） |

読み方:
- 「旧帝大」「公募推薦」「校内選考とは」はいずれも**情報を求める語**で、いま返している題名は
  「〜の塾」「〜の基準と対策」という売り込み型・対策型になっている。順位は取れているのに
  押されていないのは、題名と説明文が検索語の答えを先に示していないため。
- そこで、各ページが本文の冒頭で実際に答えている内容（7大学の一覧／定義／手続きの説明）を
  title と description の先頭に置く。本文の事実・料金・日付は変えない。
- 第66・67・70弾で題名を変えたページ（再測期間中）は触らない。/specialty/kyutei/ は
  「旧帝大の塾」を /specialty/kyutei-juku/ に任せ、このページは大学群の確認ページに寄せる
  （第63弾で決めた「専門対策＝塾を外す」方針とも一致し、共食いも解消する）。

書き換えるのは title・meta description・og:title/description・twitter:title/description・
og/twitter の image:alt・JSON-LD（WebPage の name/description、Article の headline、
Service の name/description）で、いずれも同じ文字列に揃える（第66弾の head と JSON-LD の
食い違いを再発させない）。H1・本文・料金・更新日は触らない。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def w(text: str) -> int:
    """SERPでの表示幅（全角=2・半角=1）。deep_audit #121 と同じ計算。"""
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


# (path, 旧title, 新title, 旧description, 新description)
PAGES = [
    # 2026-12-15 統合時: origin 側の r202〜r237（12/12 23:57〜）が4ページの題名を Muse の新しい
    # 見出し（「に強い塾・黒田塾」「オンライン塾との違い」等）へ改題済み。第71弾の題名は
    # 先行公開分を巻き戻さないため採らず、表示幅（57〜60）も基準内なので題名は現行を維持する。
    # 残る欠陥は /juku/ の説明文（126字・行動喚起なし＝deep #122・aio #80）だけなので、
    # 事実（集団・個別・家庭教師・オンラインの違い、東大卒の塾長、入塾金なし・月額24,000円〜）は
    # そのままに120字以内＋「45分の無料相談」へ整える。
    (
        "/juku/",
        "塾の選び方｜オンライン塾との違いを東大卒の塾長が解説｜黒田塾",
        "塾の選び方｜オンライン塾との違いを東大卒の塾長が解説｜黒田塾",
        "大学受験の塾の選び方を、集団塾・個別指導・家庭教師・オンライン塾の違いと、料金の決まり方・答案添削の体制で解説します。黒田塾はオンライン専門、東大卒の代表が全回担当し、累計指導50名以上、合格先は東大・慶應・医学部・難関中学など。月額24,000円〜。",
        "大学受験の塾の選び方を、集団塾・個別指導・家庭教師・オンライン塾の違いと、料金の決まり方・答案添削の体制で解説します。黒田塾はオンライン専門で東大卒の塾長が全回担当、入塾金なし・月額24,000円〜。45分の無料相談があります。",
    ),
    (
        "/specialty/kyutei/",
        "旧帝大に強い塾・黒田塾｜7大学の専門対策と個別指導",
        "旧帝大に強い塾・黒田塾｜7大学の専門対策と個別指導",
        "旧帝大対策なら黒田塾。北海道・東北・東京・名古屋・京都・大阪・九州の7大学について、共通テストと二次試験の配分の見方と記述答案の作り方を、東大卒の代表が全回担当するオンライン個別指導で対策します。",
        "旧帝大対策なら黒田塾。北海道・東北・東京・名古屋・京都・大阪・九州の7大学について、共通テストと二次試験の配分の見方と記述答案の作り方を、東大卒の代表が全回担当するオンライン個別指導で対策します。",
    ),
    (
        "/terms/kobosei-suisen/",
        "公募制推薦とは？指定校推薦との違いと出願条件の見方｜黒田塾",
        "公募制推薦とは？指定校推薦との違いと出願条件の見方｜黒田塾",
        "公募制推薦とは、大学が示す出願要件を満たせばどの高校からでも出願できる学校推薦型選抜の方式です。指定校推薦との違い、評定などの条件の読み方、併願の可否を整理します。",
        "公募制推薦とは、大学が示す出願要件を満たせばどの高校からでも出願できる学校推薦型選抜の方式です。指定校推薦との違い、評定などの条件の読み方、併願の可否を整理します。",
    ),
    (
        "/study-guides/kounai-senko/",
        "校内選考の基準と通らない時の対策｜指定校推薦の仕組み｜黒田塾",
        "校内選考の基準と通らない時の対策｜指定校推薦の仕組み｜黒田塾",
        "校内選考の基準は学校ごとに異なります。一般的に見られる要素（評定平均・出席状況・活動実績）の確認方法、校内選考の時期と流れ、通らなかった時に切り替える公募推薦・総合型選抜・一般選抜の3つの進路を整理します。",
        "校内選考の基準は学校ごとに異なります。一般的に見られる要素（評定平均・出席状況・活動実績）の確認方法、校内選考の時期と流れ、通らなかった時に切り替える公募推薦・総合型選抜・一般選抜の3つの進路を整理します。",
    ),
]

def apply(page: Path, old: str, new: str) -> int:
    """1つの文字列の全出現（head・OGP・twitter・JSON-LD）を同じ値へ揃える。"""
    if old == new:
        return 0
    html = page.read_text(encoding="utf-8")
    n = html.count(old)
    if n:
        page.write_text(html.replace(old, new), encoding="utf-8")
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    todo = 0
    for url, old_t, new_t, old_d, new_d in PAGES:
        page = PUBLIC / url.strip("/") / "index.html"
        if not page.exists():
            problems.append(f"{url}: ページが見つからない")
            continue
        if w(new_t) > 66:
            problems.append(f"{url}: 新しい title の表示幅が {w(new_t)}（66超）")
        if len(new_d) > 120:
            problems.append(f"{url}: 新しい description が {len(new_d)}字（120字超）")

        html = page.read_text(encoding="utf-8")
        pending = []
        if old_t != new_t and old_t in html:
            pending.append(("title", old_t, new_t))
        if old_d != new_d and old_d in html:
            pending.append(("description", old_d, new_d))

        if pending:
            todo += 1
            if args.check:
                print(f"[未適用] {url} ({'/'.join(k for k, _, _ in pending)})")
                continue
            counts = {k: apply(page, o, n) for k, o, n in pending}
            html = page.read_text(encoding="utf-8")
            left = [k for k, o, _ in pending if o in html]
            print(f"[適用] {url}: " + " / ".join(f"{k} {v}か所" for k, v in counts.items())
                  + (f" → 旧値が残る {left}" if left else ""))
            if left:
                problems.append(f"{url}: 旧値が残っている（{left}）")
            continue

        if new_t not in html:
            problems.append(f"{url}: 新 title が入っていない（別の値になっている）")
        elif args.check:
            print(f"[適用済] {url}")

    if problems:
        print("\n=== 問題 ===")
        for p in problems:
            print(" -", p)
        return 1
    if args.check and todo:
        print(f"\n未適用 {todo}ページ")
        return 1
    print("\n第71弾-1: 検索結果の見え方 4ページ = 適用済み")
    return 0


if __name__ == "__main__":
    sys.exit(main())
