#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d124: 東大理系数学の出題データ（1998〜2026年・29年・174問）と、文系との比較ページ。

    python3 tools/d124_rikei.py          # 生成・適用（冪等）
    python3 tools/d124_rikei.py --check  # 未適用の数だけ表示

データの作り方
--------------
* 年度・大問番号・資料の分野表記：電数図書館「東大理系数学 出題分野」
  （https://www.densu.jp/table/ifrtokyo2.htm）の1998〜2026年の表。
* 突き合わせ：Evolton（https://evolton.jp/problems/tokyo/<年度>/）の理系大問別タグ。
  21年度分を確認でき、分野として矛盾したのは3問（1998年第4問・2013年第1問・
  2026年第4問）。この3問は電数図書館の表記に従い、conflict=True を付けた。
  Evoltonで確認できなかった8年度（1999・2003・2005・2007・2008・2009・2011・2014）は
  電数図書館のみ。
* 主分野・副タグは、資料の表記を15分野にそろえた黒田塾の整理。難易度は付けない
  （問題文を全問読んでいないため）。問題文は転載しない。
"""
from __future__ import annotations

import csv
import html
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))
import todai_bunkei_math_data as B  # noqa: E402

SITE = "https://kurodaschool.jp"
TODAY = "2026-12-09"
TODAY_JA = "2026年12月9日"
CHECK = "--check" in sys.argv
H = html.escape
pending = 0

SLUG = "todai-rikei-math"
URL = f"{SITE}/data/{SLUG}/"
TITLE = "東大理系数学データ｜1998〜2026年174問の分野別一覧｜黒田塾"
DESC = ("1998〜2026年の東大理系数学174問を、年度・大問番号・出題分野で整理したデータです。"
        "分野別の出題頻度、大問番号ごとの傾向、同じ期間の文系数学との比較、確認した出典を掲載します。")
NAME = "黒田塾『東大理系数学 出題データ（1998〜2026年）』"
SNIP = f'<a href="{URL}">{NAME}</a>'

DENSU = ("densu", "電数図書館「東大理系数学 出題分野」", "https://www.densu.jp/table/ifrtokyo2.htm")
EVOLTON = ("evolton", "Evolton 東大 数学 年度別・大問別の出題分野", "https://evolton.jp/problems/tokyo/")
EVOLTON_YEARS = {1998, 2000, 2001, 2002, 2004, 2006, 2010, 2012, 2013, 2015, 2016, 2017,
                 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026}

DOMAINS = ["微積分", "立体の体積", "極限", "確率・場合の数", "整数", "図形と方程式", "ベクトル",
           "数列", "三角関数", "指数・対数", "複素数", "行列", "図形と計量", "関数・方程式", "論証"]

# 年度 -> [(資料の分野表記, [主分野, 副タグ...]), ...] 第1問〜第6問の順
R: dict[int, list[tuple[str, list[str]]]] = {
    2026: [("微分と増減、定積分の計算", ["微積分"]), ("確率、格子点", ["確率・場合の数", "図形と方程式"]),
           ("軌跡と領域、双曲線", ["図形と方程式"]), ("直線、三角関数", ["図形と方程式", "三角関数"]),
           ("複素数平面", ["複素数"]), ("整数、論証", ["整数", "論証"])],
    2025: [("軌跡、面積と弧長", ["図形と方程式", "微積分"]), ("定積分の計算、極限", ["微積分", "極限"]),
           ("三角関数、図形の計量", ["三角関数", "図形と計量"]), ("論証、整数", ["整数", "論証"]),
           ("場合の数、漸化式", ["確率・場合の数", "数列"]), ("複素数平面", ["複素数"])],
    2024: [("空間ベクトル、領域", ["ベクトル", "図形と方程式"]), ("定積分の計算", ["微積分"]),
           ("確率、漸化式", ["確率・場合の数", "数列"]), ("接線、微分の応用", ["微積分"]),
           ("回転体の体積", ["立体の体積", "微積分"]), ("論証、整数", ["整数", "論証"])],
    2023: [("定積分の計算、区分求積法", ["微積分", "極限"]), ("確率", ["確率・場合の数"]),
           ("放物線と直線、微分と増減", ["図形と方程式", "微積分"]), ("空間ベクトル", ["ベクトル"]),
           ("整式の除法、論証", ["関数・方程式", "論証"]), ("立体の体積", ["立体の体積", "微積分"])],
    2022: [("積分方程式", ["微積分"]), ("漸化式、整数", ["数列", "整数"]), ("領域", ["図形と方程式"]),
           ("微分の応用、定積分と面積", ["微積分"]), ("立体の体積", ["立体の体積", "微積分"]),
           ("確率", ["確率・場合の数"])],
    2021: [("通過領域", ["図形と方程式"]), ("複素数平面", ["複素数"]), ("接線、定積分の計算", ["微積分"]),
           ("整数、二項係数", ["整数", "確率・場合の数"]), ("微分と増減", ["微積分", "三角関数"]),
           ("恒等式、整数", ["関数・方程式", "整数"])],
    2020: [("論証、連立不等式", ["関数・方程式", "論証"]), ("平面図形", ["図形と計量", "ベクトル"]),
           ("微分と増減、面積", ["微積分"]), ("整数、数列", ["整数", "数列"]),
           ("立体の体積、通過領域", ["立体の体積", "図形と方程式", "微積分"]),
           ("楕円、媒介変数表示", ["図形と方程式"])],
    2019: [("定積分の計算", ["微積分"]), ("図形の計量、微分と増減", ["図形と計量", "微積分"]),
           ("空間図形", ["図形と計量", "ベクトル"]), ("整数、論証", ["整数", "論証"]),
           ("微分の応用、数列の極限", ["微積分", "極限"]), ("高次方程式、複素数平面", ["複素数", "関数・方程式"])],
    2018: [("微分と増減", ["微積分"]), ("数列、二項係数", ["数列", "整数"]),
           ("平面ベクトル、領域", ["ベクトル", "図形と方程式"]), ("微分の応用", ["微積分"]),
           ("複素数と図形、軌跡", ["複素数", "図形と方程式"]), ("立体の体積", ["立体の体積", "微積分"])],
    2017: [("三角関数、2次関数", ["三角関数", "関数・方程式"]), ("確率", ["確率・場合の数"]),
           ("複素数と図形", ["複素数"]), ("漸化式、整数", ["数列", "整数"]),
           ("放物線と接線", ["図形と方程式", "微積分"]), ("空間図形、立体の体積", ["立体の体積", "ベクトル"])],
    2016: [("微分の応用", ["微積分", "指数・対数"]), ("確率", ["確率・場合の数"]),
           ("空間座標、微分と増減", ["ベクトル", "微積分"]), ("複素数と図形", ["複素数"]),
           ("整数", ["整数"]), ("空間図形、立体の体積", ["立体の体積", "ベクトル"])],
    2015: [("通過領域", ["図形と方程式"]), ("確率、漸化式", ["確率・場合の数", "数列"]),
           ("微分の応用、回転体の体積", ["立体の体積", "微積分"]), ("漸化式", ["数列"]),
           ("整数", ["整数", "確率・場合の数"]), ("定積分の計算、極限", ["微積分", "極限"])],
    2014: [("空間ベクトル、三角関数", ["ベクトル", "三角関数"]), ("確率、漸化式", ["確率・場合の数", "数列"]),
           ("放物線、定積分の計算", ["図形と方程式", "微積分"]), ("数列の極限", ["極限", "数列"]),
           ("整数、漸化式", ["整数", "数列"]), ("通過領域", ["図形と方程式"])],
    2013: [("1次変換", ["行列"]), ("微分の応用", ["微積分"]), ("確率、無限級数", ["確率・場合の数", "極限"]),
           ("平面ベクトル、図形の計量", ["ベクトル", "図形と計量"]), ("整数、論証", ["整数", "論証"]),
           ("回転体の体積", ["立体の体積", "微積分"])],
    2012: [("円と直線、微分と増減", ["図形と方程式", "微積分"]), ("確率、漸化式", ["確率・場合の数", "数列"]),
           ("回転体の体積", ["立体の体積", "微積分"]), ("整数、論証", ["整数", "論証"]),
           ("行列の演算、整数", ["行列", "整数"]), ("行列の演算", ["行列"])],
    2011: [("円と直線", ["図形と方程式"]), ("整数、数列", ["整数", "数列"]),
           ("定積分の計算、関数の極限", ["微積分", "極限"]), ("軌跡", ["図形と方程式"]),
           ("整数、数列", ["整数", "数列"]), ("不等式と領域、体積", ["立体の体積", "図形と方程式"])],
    2010: [("立体の体積、最大と最小", ["立体の体積"]), ("定積分の計算、不等式", ["微積分", "関数・方程式"]),
           ("確率、漸化式", ["確率・場合の数", "数列"]), ("定積分と面積", ["微積分"]),
           ("三角関数、図形の計量", ["三角関数", "図形と計量"]), ("空間ベクトル、図形の計量", ["ベクトル", "図形と計量"])],
    2009: [("整数、二項係数", ["整数"]), ("行列のn乗、数列の極限", ["行列", "極限"]), ("確率", ["確率・場合の数"]),
           ("立体の体積、関数の極限", ["立体の体積", "極限"]), ("微分の応用、不等式", ["微積分"]),
           ("平面ベクトル、三角関数", ["ベクトル", "三角関数"])],
    2008: [("1次変換、漸化式", ["行列", "数列"]), ("確率、漸化式", ["確率・場合の数", "数列"]),
           ("立体の体積、正八面体", ["立体の体積", "図形と計量"]), ("放物線と直線、微分と増減", ["図形と方程式", "微積分"]),
           ("整数", ["整数"]), ("媒介変数表示、定積分と面積", ["微積分", "図形と方程式"])],
    2007: [("論証、整数と整式", ["整数", "論証", "関数・方程式"]), ("三角比の応用、数列の極限", ["図形と計量", "極限"]),
           ("軌跡と領域", ["図形と方程式"]), ("行列の演算", ["行列"]), ("確率", ["確率・場合の数"]),
           ("定積分の計算、不等式", ["微積分"])],
    2006: [("平面ベクトル、媒介変数表示", ["ベクトル", "図形と方程式"]), ("確率", ["確率・場合の数"]),
           ("点と直線、三角関数", ["図形と方程式", "三角関数"]), ("不定方程式、数列", ["整数", "数列"]),
           ("不等式、数列の極限", ["極限", "数列"]), ("定積分の計算、逆関数", ["微積分", "指数・対数"])],
    2005: [("微分の計算、漸化式", ["微積分", "数列"]), ("複素数平面", ["複素数"]),
           ("微分の応用、数列の極限", ["微積分", "極限"]), ("整数", ["整数"]), ("確率、数列", ["確率・場合の数", "数列"]),
           ("立体の体積", ["立体の体積"])],
    2004: [("放物線と直線", ["図形と方程式"]), ("整数", ["整数"]), ("媒介変数表示、定積分と面積", ["微積分", "図形と方程式"]),
           ("微分の応用、数列", ["微積分", "数列"]), ("立体の体積", ["立体の体積"]), ("確率、漸化式", ["確率・場合の数", "数列"])],
    2003: [("2次関数、定積分の計算", ["微積分", "関数・方程式"]), ("複素数平面", ["複素数"]), ("立体の体積", ["立体の体積"]),
           ("整数、漸化式", ["整数", "数列"]), ("確率、数列の極限", ["確率・場合の数", "極限"]), ("論証", ["論証"])],
    2002: [("放物線、三角関数", ["図形と方程式", "三角関数"]), ("整数、漸化式", ["整数", "数列"]),
           ("球面の方程式、図形の交わり", ["図形と方程式", "ベクトル"]), ("接線、微分の応用", ["微積分"]),
           ("区分求積", ["微積分", "極限"]), ("整数と数列、論証", ["整数", "数列", "論証"])],
    2001: [("図形の計量、球と四面体", ["図形と計量", "ベクトル"]), ("積分方程式", ["微積分"]), ("微分と増減", ["微積分"]),
           ("複素数と図形、漸化式", ["複素数", "数列"]), ("論証", ["論証"]), ("確率、漸化式", ["確率・場合の数", "数列"])],
    2000: [("最大と最小、楕円", ["図形と方程式", "微積分"]), ("複素数と図形", ["複素数"]),
           ("数列の極限、微分の応用", ["極限", "微積分"]), ("円と直線、媒介変数表示", ["図形と方程式", "三角関数"]),
           ("整数、場合の数", ["整数", "確率・場合の数"]), ("行列、立体の体積", ["行列", "立体の体積"])],
    1999: [("論証、三角関数", ["論証", "三角関数"]), ("複素数、極限", ["複素数", "極限"]), ("確率", ["確率・場合の数"]),
           ("空間図形、円板", ["図形と計量", "ベクトル"]), ("二項係数、論証", ["整数", "論証"]),
           ("定積分の計算、不等式", ["微積分"])],
    1998: [("微分と極値", ["微積分"]), ("数列の極限、格子点", ["極限", "整数"]),
           ("図形と漸化式、極限", ["数列", "極限", "図形と計量"]), ("整数、ガウス記号", ["整数"]),
           ("平面ベクトル、数列の極限", ["ベクトル", "極限"]), ("立体の体積", ["立体の体積"])],
}
CONFLICT = {(1998, 4), (2013, 1), (2026, 4)}
YEARS = list(range(1998, 2027))


def records() -> list[dict]:
    out = []
    for y in YEARS:
        assert len(R[y]) == 6, y
        for q, (label, ds) in enumerate(R[y], start=1):
            for d in ds:
                assert d in DOMAINS, (y, q, d)
            out.append({"year": y, "q": q, "source_label": label, "primary": ds[0], "domains": ds,
                        "sources": ["densu", "evolton"] if y in EVOLTON_YEARS else ["densu"],
                        "conflict": (y, q) in CONFLICT})
    return out


def pct(n: int, t: int) -> str:
    return f"{n / t * 100:.1f}%"


def bunkei_rows() -> list[dict]:
    return [r for r in B.records() if r["year"] >= 1998]


def payload(rs: list[dict]) -> dict:
    return {
        "name": NAME, "url": URL, "updated": TODAY, "license": "引用・再利用可（出典としてデータ名とURLを明記）",
        "coverage": "東京大学 前期日程 理科（理系）数学 1998〜2026年 各年6問",
        "domains": DOMAINS,
        "sources": [{"id": i, "label": l, "url": u} for i, l, u in (DENSU, EVOLTON)],
        "notes": ["問題文は含まない", "主分野・副タグは黒田塾の整理", "conflict=true は資料間で分野が食い違った問題（電数図書館の表記に従った）"],
        "records": rs,
    }


def csv_text(rs: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["year", "question", "primary", "domains", "source_label", "sources", "conflict"])
    for r in rs:
        w.writerow([r["year"], r["q"], r["primary"], "|".join(r["domains"]), r["source_label"],
                    "|".join(r["sources"]), "1" if r["conflict"] else "0"])
    return buf.getvalue()


FAQ = [
    ("東大理系数学は何題・何分ですか？", "前期日程の理科（理系）数学は6題・150分です。このページでは、その6題を1998年から2026年まで1問ずつ数えています。"),
    ("このデータは何年度から何年度までですか？", "1998〜2026年の29年分、全174問です。1997年以前は、分野を突き合わせられる資料がそろわなかったため収録していません。"),
    ("文系数学のデータとの違いは何ですか？", "文系数学は4題・100分で、1977〜2026年の200問を別のページで公開しています。このページでは同じ1998〜2026年の範囲で、文系と理系の主分野の割合を並べています。"),
    ("難易度は載っていますか？", "載せていません。全174問の問題文を読んで判定していないためです。分野と大問番号の記録としてお使いください。"),
    ("引用やリンクに許可は要りますか？", f"要りません。出典として「{NAME}」とURLを添えてください。"),
]


def main_html(rs: list[dict]) -> str:
    t = len(rs)
    prim = Counter(r["primary"] for r in rs)
    tags = Counter(d for r in rs for d in r["domains"])
    recent = Counter(r["primary"] for r in rs if r["year"] >= 2017)
    top3 = prim.most_common(3)
    vol = prim["立体の体積"]
    calc_family = prim["微積分"] + prim["立体の体積"] + prim["極限"]
    n_conf = len(CONFLICT)
    ev_q = sum(1 for r in rs if "evolton" in r["sources"])

    rank = "".join(
        f"<tr><td>{i}</td><td><strong>{H(d)}</strong></td><td>{n}</td><td>{pct(n, t)}</td><td>{tags[d]}</td><td>{recent[d]}</td></tr>"
        for i, (d, n) in enumerate(prim.most_common(), start=1))

    by = {}
    for r in rs:
        by.setdefault(r["year"], {})[r["q"]] = r
    years = []
    for y in sorted(YEARS, reverse=True):
        cells = []
        for q in range(1, 7):
            r = by[y][q]
            sub = "／".join(r["domains"][1:])
            mark = ' <abbr title="資料間で分野の表記が食い違った問題（電数図書館の表記に従った）">※</abbr>' if r["conflict"] else ""
            cells.append(f'<td>{H(r["primary"])}{f"<small>／{H(sub)}</small>" if sub else ""}{mark}</td>')
        years.append(f'<tr id="y{y}"><th scope="row">{y}</th>{"".join(cells)}</tr>')

    qrows = []
    for q in range(1, 7):
        c = Counter(r["primary"] for r in rs if r["q"] == q)
        qrows.append(f"<tr><td>第{q}問</td>" + "".join(f"<td>{H(d)}（{n}問）</td>" for d, n in c.most_common(3)) + "</tr>")

    eras = [(1998, 2006, "1998〜2006年（9年・54問）"), (2007, 2015, "2007〜2015年（9年・54問）"),
            (2016, 2026, "2016〜2026年（11年・66問）")]
    erows = []
    for a, b, label in eras:
        sub = [r for r in rs if a <= r["year"] <= b]
        c = Counter(r["primary"] for r in sub)
        erows.append(f"<tr><td>{label}</td>" + "".join(f"<td>{H(d)}（{n}問・{pct(n, len(sub))}）</td>" for d, n in c.most_common(3)) + "</tr>")

    br = bunkei_rows()
    bt = len(br)
    bprim = Counter(r["primary"] for r in br)
    comp_domains = [d for d in DOMAINS if prim[d] or bprim[d]]
    comp_domains.sort(key=lambda d: -(prim[d] / t + bprim[d] / bt))
    comp = "".join(
        f"<tr><td>{H(d)}</td><td>{prim[d]}問（{pct(prim[d], t)}）</td><td>{bprim[d]}問（{pct(bprim[d], bt)}）</td></tr>"
        for d in comp_domains)
    shares = {d: (prim[d] / t, bprim[d] / bt) for d in comp_domains}
    rik_more = sorted(shares, key=lambda d: -(shares[d][0] - shares[d][1]))[:3]
    bun_more = sorted(shares, key=lambda d: -(shares[d][1] - shares[d][0]))[:3]

    last_mat = max(r["year"] for r in rs if "行列" in r["domains"])
    cx_years = len({r["year"] for r in rs if r["year"] >= 2016 and r["primary"] == "複素数"})
    faq = "".join(f'<details class="answer-box"><summary>{H(q)}</summary><p>{H(a)}</p></details>' for q, a in FAQ)
    cro = cro_mid()
    top_txt = "、".join(f"{d}の{n}問（{pct(n, t)}）" for d, n in top3)
    return f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/data/">公開データ</a></li><li aria-current="page">東大理系数学の出題データ</li></ol></nav><h1>東大理系数学の出題データ。<br/>1998〜2026年・174問を分野別に並べる。</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p><p class="intro">1998〜2026年の東大理系数学174問（各年6問）を、年度・大問番号・出題分野で整理しました。主分野として数えると、多い順に{top_txt}です。立体の体積は{vol}問で、29年のうち{len({r["year"] for r in rs if r["primary"] == "立体の体積"})}年に出ています。微積分・立体の体積・極限を合わせた解析の問題は{calc_family}問（{pct(calc_family, t)}）です。</p><div class="summary-box"><strong>このページの要点</strong><ul><li>1998〜2026年の29年分・全174問（各年6問）を収録</li><li>主分野の上位は{top_txt}</li><li>立体の体積が独立した柱で、{vol}問（{pct(vol, t)}）</li><li>同じ期間の文系数学と比べると、理系は{H("、".join(rik_more))}が多く、文系は{H("、".join(bun_more))}が多い</li><li>分野は電数図書館の表を元にし、21年度分はEvoltonと突き合わせ（食い違い{n_conf}問は表に※）</li></ul></div><nav aria-label="目次" class="r7-toc"><strong>東大理系数学データの目次</strong><ul><li><a href="#scope">データの範囲と確かめ方</a></li><li><a href="#ranking">分野別の出題数</a></li><li><a href="#compare">文系数学との比較（1998〜2026年）</a></li><li><a href="#by-number">大問番号ごとの傾向</a></li><li><a href="#eras">年代別の上位分野</a></li><li><a href="#years">年度別の一覧</a></li><li><a href="#download">データのダウンロードと引用</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="scope"><h2>データの範囲と確かめ方</h2><p>収録は174問（29年×6問）です。問題文は転載していません。載せているのは「いつ、何問目に、どの分野が出たか」の記録です。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>資料</th><th>使った範囲</th><th>使い方</th></tr></thead><tbody><tr><td><a href="{DENSU[2]}" rel="noopener" target="_blank">{H(DENSU[1])}</a></td><td>1998〜2026年の全174問</td><td>年度・大問番号・分野の表記の元にした</td></tr><tr><td><a href="{EVOLTON[2]}" rel="noopener" target="_blank">{H(EVOLTON[1])}</a></td><td>21年度分・{ev_q}問</td><td>分野の突き合わせ。食い違いは{n_conf}問で、電数図書館の表記に従った</td></tr></tbody></table></div><p>資料の分野表記（たとえば「確率、漸化式」）を、15の分野にそろえました。1問が複数の分野にまたがるときは、主分野を1つ決めて副タグも残しています。分野のそろえ方は黒田塾の整理で、東京大学が公表した分類ではありません。難易度は、全問の問題文を読んで判定していないため付けていません。</p></section>
<section id="ranking"><h2>分野別の出題数（29年・174問）</h2><p>「主分野」はその分野を主分野として1問ずつ数えた数、「タグ込み」は副タグも含む数です（合計は174を超えます）。「直近10年」は2017〜2026年の60問です。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>順位</th><th>分野</th><th>主分野</th><th>割合</th><th>タグ込み</th><th>直近10年</th></tr></thead><tbody>{rank}</tbody></table></div><p>行列は旧課程の分野で、最後の出題は{last_mat}年です。複素数平面は2016年以降の11年のうち{cx_years}年で出題されています。</p></section>
<section id="compare"><h2>文系数学との比較（1998〜2026年）</h2><p>同じ29年間について、<a href="/data/todai-bunkei-math-50years/">東大文系数学のデータ</a>（各年4問・{bt}問）と主分野の割合を並べました。文系の分類は12分野で、立体の体積・極限・論証の柱はありません。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>分野</th><th>理系（{t}問）</th><th>文系（{bt}問）</th></tr></thead><tbody>{comp}</tbody></table></div><p>理系で割合が大きいのは{H("、".join(rik_more))}、文系で大きいのは{H("、".join(bun_more))}です。確率・場合の数の割合は、文系が{pct(bprim["確率・場合の数"], bt)}、理系が{pct(prim["確率・場合の数"], t)}です。文系は座標平面の問題の比重が高く、理系は積分の計算を体積や極限まで進める問題が多いという違いが、数字にも出ています。</p></section>
<section id="by-number"><h2>大問番号ごとの傾向</h2><p>大問番号ごとに、主分野の上位3つを並べました。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>大問</th><th>第1位</th><th>第2位</th><th>第3位</th></tr></thead><tbody>{"".join(qrows)}</tbody></table></div></section>
{cro}<section id="eras"><h2>年代別の上位分野</h2><div class="table-scroll"><table class="guide-table"><thead><tr><th>期間</th><th>第1位</th><th>第2位</th><th>第3位</th></tr></thead><tbody>{"".join(erows)}</tbody></table></div></section>
<section id="years"><h2>年度別の一覧（2026〜1998年）</h2><p>各行が1年分、6つのセルが第1問〜第6問です。小さい文字が副タグ、※は資料間で分野の表記が食い違った問題です。</p><div class="table-scroll"><table class="guide-table db-years"><thead><tr><th>年度</th><th>第1問</th><th>第2問</th><th>第3問</th><th>第4問</th><th>第5問</th><th>第6問</th></tr></thead><tbody>{"".join(years)}</tbody></table></div></section>
<section id="download"><h2>データのダウンロードと引用</h2><p>同じデータを<a href="/data/{SLUG}/data.json">JSON</a>と<a href="/data/{SLUG}/data.csv">CSV</a>で公開しています。各行に、資料の分野表記・主分野・副タグ・確認した資料・食い違いの有無が入っています。</p><p>引用するときは「{H(NAME)}」とURLを添えてください。数値は更新されることがあります。リンクは連絡なしで自由に張れます。ウェブページで紹介する場合は、次のHTMLをコピーして使えます。</p><pre class="d123-snippet"><code>{H(SNIP)}</code></pre><p>取材・寄稿のご依頼や、掲載用のプロフィールは<a href="/press/">取材・寄稿・引用のご案内</a>にまとめています。</p></section>
<section id="faq"><h2>よくある質問</h2>{faq}</section>
<section id="author-profile"><h2>このページの作成者</h2><p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、教育学部を卒業。授業・学習計画・答案添削を一人で担当しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<nav aria-label="関連ページ" class="jump-links"><a href="/data/">公開データ</a><a href="/data/todai-bunkei-math-50years/">東大文系数学50年の出題データ</a><a href="/todai-juku/">東大受験</a><a href="/press/">取材・寄稿・引用のご案内</a><a href="/contact/">お問い合わせ</a></nav><p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p><style>.d123-snippet{{background:#f4f7fb;border:1px solid #d9e0ea;border-radius:8px;padding:12px 14px;overflow-x:auto;font-size:13px;line-height:1.7;white-space:pre-wrap;word-break:break-all;}}</style></main>'''


def cro_mid() -> str:
    d = (PUB / "data" / "index.html").read_text(encoding="utf-8")
    a, b = "<!-- r27:cro-mid:start -->", "<!-- r27:cro-mid:end -->"
    blk = d[d.index(a):d.index(b) + len(b)]
    return blk.replace("mid-https:--kurodaschool.jp-data", f"mid-data-{SLUG}").replace(
        "topic=https:--kurodaschool.jp-data", f"topic=data-{SLUG}")


def build_page(rs: list[dict]) -> None:
    global pending
    out = PUB / "data" / SLUG / "index.html"
    if out.exists():
        return
    pending += 1
    if CHECK:
        return
    src = (PUB / "data" / "todai-bunkei-math-50years" / "index.html").read_text(encoding="utf-8")
    head, rest = src.split("</head>", 1)
    old_title = re.search(r"<title>([^<]*)</title>", head).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
    head = head.replace(old_title, H(TITLE)).replace(old_desc, H(DESC))
    head = re.sub(r'content="[0-9-]+" name="last-modified"', f'content="{TODAY}" name="last-modified"', head)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    data = json.loads(m.group(1))
    keep = [n for n in data["@graph"] if n.get("@id", "").startswith(f"{SITE}/#")]
    nodes = [
        {"@type": "Article", "@id": URL + "#article", "url": URL, "headline": TITLE, "description": DESC,
         "inLanguage": "ja", "datePublished": TODAY, "dateModified": TODAY, "author": {"@id": f"{SITE}/#teacher"},
         "publisher": {"@id": f"{SITE}/#organization"}, "mainEntityOfPage": {"@id": URL + "#webpage"},
         "image": f"{SITE}/og/todai-juku.png", "about": {"@id": URL + "#dataset"}},
        {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": TITLE, "description": DESC, "inLanguage": "ja",
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
         "isPartOf": {"@id": f"{SITE}/#website"}, "author": {"@id": f"{SITE}/#teacher"},
         "breadcrumb": {"@id": URL + "#breadcrumb"}, "datePublished": TODAY, "dateModified": TODAY,
         "significantLink": URL + "#faq", "publishingPrinciples": f"{SITE}/about/#editorial-policy",
         "reviewedBy": {"@id": f"{SITE}/#teacher"}},
        {"@type": "Dataset", "@id": URL + "#dataset", "name": "東大理系数学 出題データ（1998〜2026年）",
         "description": "東京大学前期日程・理科（理系）数学の出題を、年度、大問番号、出題分野で整理したデータ。29年分・174問。問題文は含まない。",
         "url": URL, "temporalCoverage": "1998/2026", "spatialCoverage": "日本", "inLanguage": "ja",
         "creator": {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "黒田塾", "url": f"{SITE}/"},
         "publisher": {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "黒田塾", "url": f"{SITE}/"},
         "isAccessibleForFree": True, "dateModified": TODAY,
         "keywords": ["東大理系数学", "東京大学", "過去問", "出題分野", "大学受験", "数学"],
         "variableMeasured": ["出題分野", "大問番号", "年度"],
         "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": URL + "data.json"},
                          {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": URL + "data.csv"}],
         "license": f"{SITE}/data/#citation", "version": TODAY,
         "isBasedOn": [{"@type": "CreativeWork", "name": DENSU[1], "url": DENSU[2]},
                       {"@type": "CreativeWork", "name": EVOLTON[1], "url": EVOLTON[2]}]},
        {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "公開データ", "item": f"{SITE}/data/"},
            {"@type": "ListItem", "position": 3, "name": "東大理系数学の出題データ", "item": URL}]},
    ]
    data["@graph"] = nodes + keep
    head = head[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + head[m.end(1):]
    head = head.replace("/data/todai-bunkei-math-50years/", f"/data/{SLUG}/")
    rest = rest.replace("data-todai-bunkei-math-50years", f"data-{SLUG}").replace(
        "todai-bunkei-math-50years", SLUG).replace("data-todai-math-line-1", f"data-{SLUG}-line-1")
    i, j = rest.index("<main"), rest.index("</main>") + len("</main>")
    rest = rest[:i] + main_html(rs) + rest[j:]
    out.parent.mkdir(exist_ok=True)
    out.write_text(head + "</head>" + rest, encoding="utf-8")
    (out.parent / "data.json").write_text(json.dumps(payload(rs), ensure_ascii=False, indent=1), encoding="utf-8")
    (out.parent / "data.csv").write_text(csv_text(rs), encoding="utf-8")


def edit(path: str, marker: str, old: str, new: str) -> None:
    global pending
    p = PUB / path
    s = p.read_text(encoding="utf-8")
    if marker in s:
        return
    if old not in s:
        raise SystemExit(f"anchor not found: {path}: {old[:60]}")
    pending += 1
    if not CHECK:
        p.write_text(s.replace(old, new, 1), encoding="utf-8")


def links() -> None:
    card = (f'<!-- d124:card --><article class="r9-card"><h3><a href="/data/{SLUG}/">東大理系数学の出題データ</a></h3>'
            '<p>1998〜2026年の174問を、年度・大問番号・出題分野で整理。同じ期間の文系数学との比較表を掲載しています。</p></article>')
    edit("data/index.html", "d124:card", "</article></div><p>今後、他の科目",
         "</article>" + card + "</div><p>今後、他の科目")
    edit("data/todai-bunkei-math-50years/index.html", "d124:link",
         '<section id="ranking">',
         f'<!-- d124:link --><p>理系数学（各年6問）の出題は<a href="/data/{SLUG}/">東大理系数学の出題データ（1998〜2026年・174問）</a>にまとめ、文系との比較表も載せています。</p><section id="ranking">')
    edit("press/index.html", "d124:press",
         '<tr><td><a href="/data/">公開データの一覧</a></td>',
         f'<!-- d124:press --><tr><td><a href="/data/{SLUG}/">東大理系数学 出題データ</a></td><td>1998〜2026年の174問を、年度・大問番号・出題分野で整理。文系との比較表つき。CSV・JSONでも取得できる</td><td>{H(NAME)}とURL</td></tr><tr><td><a href="/data/">公開データの一覧</a></td>')


if __name__ == "__main__":
    rs = records()
    assert len(rs) == 174
    build_page(rs)
    links()
    print(("未適用 " if CHECK else "適用 ") + str(pending))
