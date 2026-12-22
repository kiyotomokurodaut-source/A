#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第100弾: 5大学群の看板ページの Answer Island 欠落と FAQPage JSON-LD 不一致を直す。

対象:
  /online-juku/todai/         (s59 の旧URL /todai-juku/)
  /online-juku/sokei/         (旧 /specialty/sokei-juku/)
  /online-juku/march/         (旧 /specialty/march-juku/)
  /specialty/kyodai/
  /specialty/kankandoritsu/

やること（冪等）:
  1. s59_audit が「Island がない」と判定する H2 の直後に、40〜60字の
     `<p class="s58-island">…</p>` を1つ置く（本文はページの既存事実のみ）。
  2. FAQPage JSON-LD の mainEntity を、画面の `<details class="answer-box">` の
     Q&A（順序・質問名・回答文）と完全一致させる。

    python3 tools/s100_s59_flagship_fix.py           # 適用
    python3 tools/s100_s59_flagship_fix.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import html as htmlmod
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"

# (ページ, strip_tags後のH2見出し) -> Island 本文（40〜60字）
ISLANDS = {
    ("online-juku/todai", "東大を目指すオンライン塾の比較｜判断基準と、黒田塾が合わない場合"):
        "東大のオンライン塾は料金・担当者・授業時間・面談体制・教材の5基準で、同じ質問を並べて比べます。",
    ("online-juku/todai", "オンライン塾東大は、現役東大生講師型と東大卒代表型で比べる"):
        "現役東大生講師型と東大卒代表型は優劣ではなく、任せたい範囲を決めて選ぶのが要点です。",
    ("online-juku/todai", "引用ブロック：東大塾｜オンライン塾で東大を目指す。東大卒の代表が、答案と週次計画を直接見る。の要点"):
        "東大塾は、答案と週次計画を東大卒の代表が直接見る形を選ぶと、添削と配分が一続きになります。",
    ("online-juku/todai", "共通テスト後は、自己採点で決めず二次試験の答案で判断する"):
        "共通テスト後は自己採点だけで決めず、二次の答案で失点の種類を分けてから対策を選びます。",
    ("online-juku/todai", "同じテーマでよく一緒に読まれるページ"):
        "東大対策の次に読むページを、進み具合や志望校に合わせてテーマ別にまとめています。",
    ("online-juku/todai", "近いテーマの関連ページ"):
        "学年や志望校、つまずいた単元に合わせて、近いテーマの関連ページから確認できます。",

    ("online-juku/sokei", "早慶を目指すオンライン塾の比較｜学部差の前に見る判断基準"):
        "早慶は学部ごとに科目・配点・形式が違うため、塾を比べる前に対象学部の型を確かめます。",
    ("online-juku/sokei", "引用ブロック：早慶塾は、学部ごとの配点で選ぶ。オンライン塾で早慶を目指す個別指導。の要点"):
        "早慶塾は、学部ごとの配点で選び、答案の添削と週の計画を同じ担当者が見るかを確かめます。",
    ("online-juku/sokei", "オンライン塾を比べる前に、選び方の基準を確認する"):
        "オンライン塾は、料金・担当・授業時間・面談・教材の5基準を同じ条件で並べると比べやすいです。",
    ("online-juku/sokei", "同じテーマでよく一緒に読まれるページ"):
        "早慶対策の次に読むページを、志望学部や進み具合に合わせてテーマ別に並べています。",
    ("online-juku/sokei", "近いテーマの関連ページ"):
        "学部や科目、つまずいた単元に合わせて、近いテーマのページをまず確認してみてください。",

    ("online-juku/march", "MARCHを目指すオンライン塾の比較｜5大学の形式差と共通の判断基準"):
        "MARCHは5大学で配点も方式も違うため、共通の判断基準で塾に頼む範囲を比べます。",
    ("online-juku/march", "引用ブロック：オンライン塾でMARCHを目指す。5大学の形式差から、頼む範囲を決める。の要点"):
        "MARCHは5大学の形式差から、答案添削と計画管理のどこを頼むかを1つに絞ります。",
    ("online-juku/march", "オンライン塾を比べる前に、選び方の基準を確認する"):
        "オンライン塾は、料金・担当・授業時間・面談・教材の5基準を並べると比べやすいです。",
    ("online-juku/march", "同じテーマでよく一緒に読まれるページ"):
        "MARCH対策の次に読むページを、志望大学や進み具合に合わせてテーマ別に並べています。",
    ("online-juku/march", "近いテーマの関連ページ"):
        "大学や科目、つまずいた単元に合わせて、近いテーマのページをまず確認してみてください。",

    ("specialty/kyodai", "京都大学の配点・出題データを、学部選びと得点計画につなげる"):
        "京大の配点と出題データを並べ、学部選びと得点計画の順番を決められるようにまとめました。",
    ("specialty/kyodai", "引用ブロック：京都大学専門対策。前期日程の配点から、記述の答案まで逆算する。の要点"):
        "京都大学は前期日程の配点から逆算し、記述答案の書き直しまでを計画に組み込みます。",

    ("specialty/kankandoritsu", "引用ブロック：関関同立の専門対策。4大学の配点と日程を並べ、第一志望から逆算する。の要点"):
        "関関同立は4大学の配点と日程を並べ、第一志望から逆算して塾に頼む範囲を決めます。",
}

PAGES = sorted({p for p, _ in ISLANDS})


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def plain(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", s)
    s = htmlmod.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def add_islands(slug: str, raw: str) -> str:
    main_start = raw.find("<main")
    main_end = raw.find("</main>")
    if main_start < 0 or main_end < 0:
        return raw
    main = raw[main_start:main_end]
    for (p, head), text in ISLANDS.items():
        if p != slug:
            continue
        # 既に直下に island があるか
        pat = re.compile(r"(<h2[^>]*>)(.*?)(</h2>)(\s*<p class=\"s58-island\")", re.S)
        done = False
        for m in pat.finditer(main):
            if strip_tags(m.group(2)) == head:
                done = True
                break
        if done:
            continue
        # 見出しを探して直後に挿入
        target = None
        for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", main, re.S):
            if strip_tags(m.group(1)) == head:
                target = m
                break
        if target is None:
            print(f"  [warn] heading not found: {slug} :: {head}")
            continue
        ins = f'<p class="s58-island">{text}</p>'
        main = main[:target.end()] + ins + main[target.end():]
    return raw[:main_start] + main + raw[main_end:]


def rebuild_faq(slug: str, raw: str) -> str:
    """FAQPage JSON-LD の mainEntity を画面の details.answer-box と一致させる。"""
    visible = re.findall(
        r'<details class="answer-box"><summary>(.*?)</summary>(.*?)</details>', raw, re.S)
    if not visible:
        return raw
    items = []
    for q_html, a_html in visible:
        # s59 の照合は whitespace を除いた文字列で行うため、name も同じ正規化にする
        q = strip_tags(q_html)
        a = plain(a_html)
        items.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)
    if not m:
        return raw
    try:
        data = json.loads(m.group(2))
    except Exception:
        return raw
    faq = next((n for n in data.get("@graph", []) if n.get("@type") == "FAQPage"), None)
    if faq is None:
        return raw
    names = [x.get("name") for x in faq.get("mainEntity", [])]
    if names == [i["name"] for i in items] and len(names) == len(items):
        return raw
    faq["mainEntity"] = items
    new = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw[:m.start(2)] + new + raw[m.end(2):]


def bump_date(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")', rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta property="article:modified_time" content=")\d{4}-\d{2}-\d{2}(")',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def bump_md(md: str) -> str:
    md = re.sub(r'^updated: "\d{4}-\d{2}-\d{2}"', f'updated: "{TODAY}"', md, count=1, flags=re.M)
    md = md.replace("更新日：2026年12月22日", f"更新日：{TODAY_JA}")
    return md


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changes = []

    def push(path: Path, new: str):
        old = path.read_text(encoding="utf-8")
        if old == new:
            return
        changes.append(str(path.relative_to(ROOT)))
        if not args.check:
            path.write_text(new, encoding="utf-8")

    for slug in PAGES:
        hp = PUBLIC / slug / "index.html"
        mp = PUBLIC / slug / "index.md"
        raw = hp.read_text(encoding="utf-8")
        new = rebuild_faq(slug, add_islands(slug, raw))
        if new != raw:
            push(hp, bump_date(new))
            if mp.exists():
                push(mp, bump_md(mp.read_text(encoding="utf-8")))

    print(f"changes: {len(changes)}")
    for c in changes[:20]:
        print("  ", c)
    if args.check and changes:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
