#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第95弾: 「大学受験 オンライン塾 おすすめ」の押し上げ（/・/online-juku/・/hikaku/ の比較軸と選ばれる理由）。

    python3 tools/s95_compare_axes.py            # 適用（冪等）
    python3 tools/s95_compare_axes.py --check    # 未適用なら exit 1

- /・/online-juku/・/hikaku/ の3ページに「塾の比較軸と、黒田塾が選ばれる理由」節を1つずつ追加する。
- 比較軸は 担当／授業の外／料金／受講形態／相談の入口 の5つ。
- 数値は /pricing/ 正本と完全一致（面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業
  週1回54,990円・週2回79,990円・週3回104,990円、税込・月4セット、入塾金なし、45分の無料相談、
  オンライン個別指導が標準＋オンライン集団授業・東京都内の対面授業/出講は応相談、90分授業）。
- 節の中から /online-juku/osusume/（大学受験 オンライン塾 おすすめ）へ文脈アンカーを1本置く。
- 変更したページの更新日を3点そろえて TODAY にする。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

MARK_START = "<!-- s95:compare-axes:start -->"
MARK_END = "<!-- s95:compare-axes:end -->"

BLOCK = (
    MARK_START
    + '<section id="s95-compare-axes">'
      "<h2>塾の比較軸と、黒田塾が選ばれる理由</h2>"
      '<p class="s58-island">塾は名前や形態ではなく、担当が固定か、授業の外に計画と添削があるか、料金が月額で読めるかで比べます。</p>'
      "<p>塾を比べるときは、形態名ではなく「誰が担当するか」「授業の外に何があるか」「月額に何が含まれるか」の3つの軸に置き直すと、同じ条件で並べられます。"
      "黒田塾の条件は次のとおりです（料金の正本は<a href=\"/pricing/\">料金・プラン</a>）。</p>"
      '<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の公開料金（/pricing/ 正本）">'
      "<caption>塾の比較軸と黒田塾の条件（2026年12月時点）</caption>"
      '<thead><tr><th scope="col">比較軸</th><th scope="col">黒田塾の条件</th><th scope="col">確認先</th></tr></thead>'
      "<tbody>"
      "<tr><td>担当</td><td>東大教育学部卒の代表・黒田清友が、面談・授業・答案添削まで全回を一人で担当（講師の交代なし）</td>"
      "<td><a href=\"/about/\">講師紹介</a></td></tr>"
      "<tr><td>授業の外</td><td>週次の学習計画、答案添削、月1回の面談を同じ担当者が見る</td>"
      "<td><a href=\"/online-tutoring/\">オンライン塾の受講案内</a></td></tr>"
      "<tr><td>料金</td>"
      "<td>月額24,000円（面談のみ）／30,000円（授業のみ・週1回・90分）／54,990円・79,990円・104,990円（面談＋授業・週1〜3回）。"
      "税込・月4セット・入塾金なし</td>"
      "<td><a href=\"/pricing/\">料金・プラン</a></td></tr>"
      "<tr><td>受講形態</td>"
      "<td>オンライン個別指導が標準（全国47都道府県・同じ料金）。オンライン集団授業と東京都内での対面授業・出講は応相談</td>"
      "<td><a href=\"/pricing/#formats\">受講形態</a></td></tr>"
      "<tr><td>相談の入口</td><td>45分の無料相談（オンライン・テキストのみ可）。相談だけでも歓迎、無理な勧誘はしない</td>"
      "<td><a href=\"/contact/\">お問い合わせ</a></td></tr>"
      "</tbody></table></div>"
      "<p>大学受験のオンライン塾を比べるときの確認点は<a href=\"/online-juku/osusume/\">大学受験 オンライン塾 おすすめ</a>に、"
      "塾の形態ごとの違いは<a href=\"/hikaku/\">塾の形態比較</a>に、大学群ごとの対策は<a href=\"/online-juku/\">オンライン塾の大学群別対策</a>にまとめています。</p>"
      "</section>"
    + MARK_END
)

# path -> 挿入位置の直前に置く文字列（この文字列の直前に BLOCK を入れる）
INSERT_BEFORE: dict[str, tuple[str, str]] = {
    "/": ("public/index.html", "<!-- /s74:strengths -->"),
    "/online-juku/": ("public/online-juku/index.html", '<section id="r347-new-pages">'),
    "/hikaku/": ("public/hikaku/index.html", '<section id="faq">'),
}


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
    for path, (rel, anchor) in INSERT_BEFORE.items():
        p = ROOT / rel
        if not p.is_file():
            problems.append(f"{path}: missing")
            continue
        raw = p.read_text(encoding="utf-8")
        if MARK_START not in raw:
            if raw.count(anchor) != 1:
                problems.append(f"{path}: anchor count {raw.count(anchor)}")
            todo.append(path)
        # リンク先の実在
        for href in re.findall(r'href="([^"#]+)', BLOCK):
            if href.startswith("/") and not (PUBLIC / href.strip("/") / "index.html").is_file():
                problems.append(f"{path}: link missing {href}")

    if problems:
        print("問題:", problems[:10])
        return 1

    if args.check:
        if todo:
            print(f"s95_compare_axes: 未適用 {todo}")
            return 1
        print("s95_compare_axes: PASS")
        return 0

    changed = 0
    for path, (rel, anchor) in INSERT_BEFORE.items():
        p = ROOT / rel
        raw = p.read_text(encoding="utf-8")
        if MARK_START in raw:
            continue
        i = raw.find(anchor)
        new = raw[:i] + BLOCK + raw[i:]
        p.write_text(bump(new), encoding="utf-8")
        changed += 1
    print(f"s95_compare_axes: {changed}ページに比較軸・選ばれる理由の節を追加")
    return 0


if __name__ == "__main__":
    sys.exit(main())
