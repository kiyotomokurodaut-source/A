#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: s58_audit / s59_audit の Answer Island 欠落・字数ズレと対応科目表記を修復。冪等。

  * 対象: s58 の /suisen/・/suisen/<大学>/・/specialty/suisen/・/specialty/sogogata/、
          s59 の5大学群の看板ページ（移設後URLを含む）
  * 欠落した H2 直下に 40〜60字の <p class="s58-island"> を追加
  * 40〜60字の範囲外の Island 文言を差し替え
  * 「二次試験の理科は指導対象外です」→「大学二次試験レベルの理科は指導対象外です」
  * /online-juku/sokei/ の FAQPage JSON-LD の質問名を画面表記へ一致
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s58_audit as A58  # noqa: E402
import s59_audit as A59  # noqa: E402

GENERIC = [
    "この節の要点は、募集要項で条件を確認し、自分の記録と照らして順番を決めることです。",
    "この節では、公式要項で条件を確かめ、記録と照らして次の一手を決める手順を示します。",
]

LEN_FIX = {
    "推薦・総合型選抜の対策とは何か（要点の整理）":
        "推薦対策は、出願資格・書類・小論文・面接を一貫して整える準備です。志望校の要項確認から始めます。",
    "オンライン塾で東大を目指す3つの型と、黒田塾の位置":
        "オンライン塾で東大を目指す形は、東大生講師型・学習管理型・東大卒代表の添削型の3つに分けると、任せる範囲が見えます。",
    "早慶塾は、どう選べばいいか（オンライン塾で早慶を目指す場合）":
        "早慶塾は、志望学部の配点と方式に合わせて計画と答案添削を組めるかで選んでください。オンラインでも判断基準は同じです。",
    "「MARCH塾」との役割分担と、科目別ページへの案内":
        "このページは、オンライン塾でMARCH5大学を目指す場合の受け皿です。塾選び全体はMARCH塾のページで比べてください。",
    "「関関同立塾」との役割分担と、科目別ページへの案内":
        "このページは関関同立4大学の専門対策のハブです。塾選びとして比べたい場合は関関同立の塾のページが主受けです。",
}


def strip(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def find_main_span(raw: str):
    m = re.search(r"<main.*?</main>", raw, re.S)
    return m.start(), m.end(), m.group(0)


def fix_after_h2(main: str, title: str, problem: str) -> str:
    """main 内の該当 H2 の直後を修復して返す。"""
    for hm in re.finditer(r"<h2[^>]*>(.*?)</h2>", main, re.S):
        if strip(hm.group(1)) != title:
            continue
        tail = main[hm.end(): hm.end() + 400]
        im = re.match(r'\s*<p class="s58-island"[^>]*>(.*?)</p>', tail, re.S)
        if "Island がない" in problem and not im:
            text = LEN_FIX.get(title) or next(g for g in GENERIC if 40 <= len(g) <= 60)
            newp = f'\n<p class="s58-island">{html.escape(text)}</p>'
            return main[:hm.end()] + newp + main[hm.end():]
        if "の Island が" in problem and im:
            text = LEN_FIX.get(title)
            if not text:
                text = next(g for g in GENERIC if 40 <= len(g) <= 60)
            s = hm.end() + im.start(1)
            e = hm.end() + im.end(1)
            return main[:s] + html.escape(text) + main[e:]
        break
    return main


def fix_page(url: str, problems: list[str]) -> str:
    p = PUBLIC / url.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    ms, me, main = find_main_span(raw)
    for pr in problems:
        m = re.match(r"[^「]+「(.*)」の\s*(直下に Island がない|Island が\d+字)$", pr)
        if not m:
            continue
        title, kind = m.group(1), m.group(2)
        main = fix_after_h2(main, title, "Island がない" if kind.startswith("直下") else "の Island が")
    new = raw[:ms] + main + raw[me:]
    if new != raw:
        p.write_text(new, encoding="utf-8")
        return url
    return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []

    # s58 ページ
    for url in A58.PAGES:
        probs, _ok, _sk = A58.check_page(url, pillar=False)
        if probs and not args.check:
            if fix_page(url, probs):
                changed.append(url)
    for url in A58.PILLARS:
        probs, _ok, _sk = A58.check_page(url, pillar=True)
        if probs and not args.check:
            if fix_page(url, probs):
                changed.append(url)

    # s59 の5大学群
    for url, mapping in A59.ISLANDS.items():
        page_url = A59.MOVED_PAGES.get(url, url)
        p = PUBLIC / page_url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        mainhtml = A59.main_block(raw)
        probs, ok, sk = A59.check_islands(url, mainhtml, A59.ISLAND_SKIP[url], only_sections=False)
        island_probs = [x for x in probs if "Island" in x]
        if island_probs and not args.check:
            if fix_page(page_url, island_probs):
                changed.append(page_url)

    # 対応科目の表記: 二次試験の理科は指導対象外です → 大学二次試験レベルの理科は指導対象外です
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        if "二次試験の理科は指導対象外です" in raw:
            new = raw.replace("二次試験の理科は指導対象外です", "大学二次試験レベルの理科は指導対象外です")
            if new != raw:
                changed.append(str(p.relative_to(PUBLIC)))
                if not args.check:
                    p.write_text(new, encoding="utf-8")

    # sokei FAQ JSON-LD の質問名（半角スペース混入）を画面へ一致
    p = PUBLIC / "online-juku" / "sokei" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if '"早慶 塾は、どこがいいですか？"' in raw:
        new = raw.replace('"早慶 塾は、どこがいいですか？"', '"早慶塾は、どこがいいですか？"')
        changed.append("/online-juku/sokei/")
        if not args.check:
            p.write_text(new, encoding="utf-8")

    print(f"s98_islands: changed {len(changed)} files")
    if args.check:
        # 監査を再実行して残件を判定
        rc = 0
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc58 = A58.main()
        with contextlib.redirect_stdout(buf):
            rc59 = A59.main()
        print("s58_audit rc", rc58, "s59_audit rc", rc59)
        return 0 if rc58 == 0 and rc59 == 0 else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
