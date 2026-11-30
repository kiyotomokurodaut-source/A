#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""検索ワード台帳（全語）を生成する。

    python3 tools/seo_keyword_ledger_all.py           # 台帳を書き出す
    python3 tools/seo_keyword_ledger_all.py --check   # 未分類・重複だけ検査

* 語の原本: coordination/seo-keyword-source-2026-11-29.txt（依頼文のコードブロック）
* 仕分け: coordination/seo-keyword-ledger-data.json
    a_pages  … 即ページ化する新規ページ（no / slug / main / kws / intent / reason / note）
    b_pages  … 既存ページで受ける（url / h2 / kws）
    c_reasons… 台帳のみ（reason / kws）
* 既存カバーの判定は public/*.html の title / h1 / h2 を見る。タイトル末尾の
  「｜黒田塾」は語の「塾」を常に満たしてしまうので、判定前に取り除く。

分類は編集判断なので、語を足したら data.json のどれかに必ず入れる。入っていない語、
二重に入った語、原本にない語があればこのスクリプトが落ちる。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SOURCE = ROOT / "coordination/seo-keyword-source-2026-11-29.txt"
DATA = ROOT / "coordination/seo-keyword-ledger-data.json"
OUT = ROOT / "coordination/seo-keyword-ledger-all.md"


def parse_source() -> list[tuple[str, list[str]]]:
    cats: list[tuple[str, list[str]]] = []
    cur: str | None = None
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("■"):
            cur = s.lstrip("■ ").strip()
            cats.append((cur, []))
        elif cur:
            cats[-1][1].append(s)
    return cats


def strip_brand(s: str) -> str:
    s = re.sub(r"[｜|]\s*黒田塾.*$", "", s)
    return s.replace("黒田塾", "")


def clean(markup: str) -> str:
    markup = re.sub(r"<script.*?</script>", "", markup, flags=re.S)
    markup = re.sub(r"<style.*?</style>", "", markup, flags=re.S)
    markup = re.sub(r"<[^>]+>", "", markup)
    return html.unescape(markup).strip()


def load_pages() -> list[dict]:
    pages = []
    for path in sorted(PUBLIC.rglob("*.html")):
        raw = path.read_text(encoding="utf-8", errors="ignore")
        url = "/" + path.relative_to(PUBLIC).as_posix()
        url = url.replace("index.html", "")
        title = re.search(r"<title>(.*?)</title>", raw, re.S)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        h2 = re.findall(r"<h2[^>]*>(.*?)</h2>", raw, re.S)
        pages.append(
            {
                "url": url,
                "title": clean(title.group(1)) if title else "",
                "h1": clean(h1.group(1)) if h1 else "",
                "h2": [clean(x) for x in h2],
            }
        )
    return pages


def status(kw: str, pages: list[dict]) -> tuple[str, str]:
    """(状態, 受け皿URL) を返す。状態は title / h2 / body / none。"""
    tokens = [t for t in kw.split() if t]
    for p in pages:
        head = strip_brand(p["title"]) + " " + strip_brand(p["h1"])
        if all(t in head for t in tokens):
            return "title", p["url"]
    for p in pages:
        if all(any(t in strip_brand(h) for h in p["h2"]) for t in tokens):
            return "h2", p["url"]
    return "none", ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    cats = parse_source()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    all_kw = [kw for _, kws in cats for kw in kws]
    order = {kw: i for i, kw in enumerate(all_kw)}

    assigned: dict[str, tuple[str, str]] = {}
    errors: list[str] = []

    def assign(bucket: str, where: str, kws: list[str]) -> None:
        for kw in kws:
            if kw not in order:
                errors.append(f"原本にない語: {kw}（{where}）")
                continue
            if kw in assigned:
                errors.append(f"二重: {kw}（{assigned[kw][1]} と {where}）")
                continue
            assigned[kw] = (bucket, where)

    for a in data["a_pages"]:
        assign("A", f"#{a['no']} {a['slug']}", a["kws"])
    for b in data["b_pages"]:
        assign("B", b["url"], b["kws"])
    for c in data["c_reasons"]:
        assign("C", c["reason"], c["kws"])

    missing = [kw for kw in all_kw if kw not in assigned]
    for kw in missing:
        errors.append(f"未分類: {kw}")

    if errors:
        for e in errors:
            print("ERROR", e, file=sys.stderr)
        print(f"未分類 {len(missing)} / 語 {len(all_kw)}", file=sys.stderr)
        return 1
    if args.check:
        print(f"ok: {len(all_kw)}語 すべて分類済み（A {sum(1 for v in assigned.values() if v[0]=='A')} / "
              f"B {sum(1 for v in assigned.values() if v[0]=='B')} / "
              f"C {sum(1 for v in assigned.values() if v[0]=='C')}）")
        return 0

    pages = load_pages()
    page_by_url = {p["url"]: p for p in pages}
    st = {kw: status(kw, pages) for kw in all_kw}
    # 自動照合の誤検出（語の一部が別の語の一部になっている等）。
    # 例: 「北大 対策」が「東北大学」、「塾 少人数」が「津田塾大学」、「医学部 塾」が「慶應医学部」に当たる。
    for kw in data.get("false_positives", []):
        if kw in st:
            st[kw] = ("none", "")

    # 集計
    total = len(all_kw)
    n_a = sum(1 for v in assigned.values() if v[0] == "A")
    n_b = sum(1 for v in assigned.values() if v[0] == "B")
    n_c = sum(1 for v in assigned.values() if v[0] == "C")
    n_title = sum(1 for kw in all_kw if st[kw][0] == "title")
    n_h2 = sum(1 for kw in all_kw if st[kw][0] == "h2")
    n_body = sum(1 for kw in all_kw if st[kw][0] == "none" and assigned[kw][0] == "B")
    n_page_ready = n_title + n_h2

    cat_rows = []
    for cat, kws in cats:
        cat_rows.append(
            "| {} | {} | {} | {} | {} |".format(
                cat,
                len(kws),
                sum(1 for kw in kws if assigned[kw][0] == "A"),
                sum(1 for kw in kws if assigned[kw][0] == "B"),
                sum(1 for kw in kws if assigned[kw][0] == "C"),
            )
        )

    out: list[str] = []
    out += [
        "# 検索ワード台帳（全%d語・2026-11-29）" % total,
        "",
        "依頼文の14カテゴリの語を、重複なく台帳にし、既存306ページ（`public/`）と照合して"
        "「即ページ化」「既存ページに組み込み」「台帳のみ」に仕分けたもの。",
        "",
        "- 語の原本: `coordination/seo-keyword-source-2026-11-29.txt`",
        "- 仕分けデータ: `coordination/seo-keyword-ledger-data.json`",
        "- 再生成: `python3 tools/seo_keyword_ledger_all.py`（`--check` で未分類の検査だけ）",
        "- 照合先: `public/` の306 HTMLの `title`・`h1`・`h2`。ブランド名「黒田塾」は判定前に除く。",
        "",
        "## 集計",
        "",
        "| 項目 | 語数 |",
        "| --- | --- |",
        f"| 台帳の総語数 | {total} |",
        f"| 即ページ化（新規30ページ） | {n_a} |",
        f"| 既存ページに組み込み | {n_b} |",
        f"| 台帳のみ | {n_c} |",
        f"| うち title / H1 で既に受けている | {n_title} |",
        f"| うち既存H2で既に受けている | {n_h2} |",
        f"| うち既存で受けていない（新規かH2追記が要る） | {total - n_page_ready} |",
        "",
        "自動照合のあと、次の語は誤検出として「未対応」に戻した（語の一部が別の語の一部になっている等）: "
        + "、".join(data.get("false_positives", []))
        + "。",
        "カテゴリ別:",
        "",
        "| カテゴリ | 語数 | 即ページ化 | 組み込み | 台帳のみ |",
        "| --- | --- | --- | --- | --- |",
        *cat_rows,
        "",
        "補足: title/H1で受けている語には、略称（東大・京大・名大・北大・九大・早慶）を"
        "正式名称のページ（京都大学・名古屋大学・北海道大学・九州大学）が受けている場合を含む。"
        "ページ自体はあるので、title/H1に略称を足すだけで足りる。",
        "",
    ]

    # A: 即ページ化
    out += [
        "## 1. 即ページ化する30ページ",
        "",
        "選定基準は (1) 目標校×塾の商業意図、(2) 11月末〜12月に相談が立つ時期性、"
        "(3) 黒田塾のオンライン専業・個別・記述添削・コーチングと噛み合うこと。"
        "既に専用ページがある語はここに入れず、H2追記（第2節）に回した。",
        "",
        "| # | 主キーワード | 想定URL | 併せて受ける語 | 語数 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for a in data["a_pages"]:
        others = [k for k in a["kws"] if k != a["main"]]
        out.append(
            f"| {a['no']} | {a['main']} | `{a['slug']}` | {'、'.join(others) if others else '—'} | {len(a['kws'])} |"
        )
    out.append("")
    for a in data["a_pages"]:
        out += [
            f"### {a['no']}. {a['main']} → `{a['slug']}`",
            "",
            f"- **狙う意図**: {a['intent']}",
            f"- **選定理由**: {a['reason']}",
        ]
        if a.get("note"):
            out.append(f"- **制作上の注意**: {a['note']}")
        out.append("")

    # B: 既存ページ
    out += [
        "## 2. 既存ページに組み込む語",
        "",
        "受け皿ページごとにまとめた。`現状` が `未追記` の語は、そのページにH2を1本足して受ける。"
        "`title/H1`・`H2` は既にその見出しで受けている語なので、追記は不要。",
        "",
    ]

    def year_of(url: str) -> str:
        return page_by_url.get(url, {}).get("title", "（ページなし）")

    groups: dict[str, list[dict]] = {}
    for b in data["b_pages"]:
        groups.setdefault(b["url"], []).append(b)
    for url, bs in groups.items():
        out += [f"### `{url}`", "", f"現在のtitle: {year_of(url)}", ""]
        out += ["| H2案 | 語 | 現状 |", "| --- | --- | --- |"]
        for b in bs:
            for kw in b["kws"]:
                kind, hit = st[kw]
                label = {"title": "title/H1", "h2": "H2", "none": "未追記"}[kind]
                if kind == "title" and hit != url:
                    label = f"title/H1（{hit}）"
                out.append(f"| {b['h2']} | {kw} | {label} |")
        out.append("")


    # C: 台帳のみ
    out += [
        "## 3. 台帳のみ（いまページを作らない語）",
        "",
    ]
    for c in data["c_reasons"]:
        out += [
            f"### {c['reason']}",
            "",
            "、".join(c["kws"]),
            "",
        ]

    out += [
        "## 4. 仕分けの考え方（記録）",
        "",
        "- **即ページ化**は、専用の受け皿がない語だけ。既存ページが本文で一言触れている"
        "（例: 中学受験 塾 費用 平均）だけでは、検索結果で勝てないので新規に立てる。",
        "- **組み込み**は、既存ページの主題と一致する語。H2を1本足せば本文の文脈ごと拾える。",
        "- **台帳のみ**は、順位・偏差値・口コミの数値化（外部データの転載になる）、"
        "公的制度の金額（一次情報の整備が必要）、オンライン専業では体験として存在しない題材"
        "（自習室・当てられる・居眠り）、センシティブな題材（いじめ・発達障害）に分けた。"
        "検索需要が確認できたら、データを整えてから起こす。",
        "",
        "- 30ページは、`/specialty/`（目標校クラスタ）と `/study-guides/`（判断記事）に分けて置く。"
        "目標校クラスタのハブ（`/specialty/chihou-kokkouritsu-juku/`・`/specialty/kyutei-juku/`）は"
        "配下の大学ページと県ページから内部リンクを集める。",
        "",
        "- 組み込みのうち `塾 契約 注意`・`塾 クーリングオフ`・`塾 途中解約 返金` は、特定商取引法の"
        "特定継続的役務提供にあたるため、法定のクーリングオフ期間と中途解約の扱いを本人の契約条件で"
        "確認してから書く。`/pricing/` の兄弟割引は自社に制度がないため台帳のみに入れた。",
        "",
    ]

    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}（{total}語 / A {n_a} / B {n_b} / C {n_c}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
