#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第63弾: 「大学名・大学群＋塾」のカニバリ解消と主戦場ページの徹底強化。

    python3 tools/s63_pages.py            # 実行
    python3 tools/s63_pages.py --check    # 書かずに仕様だけ確認

背景（2026-12-05 黒田さんの指摘「march塾で検索しても黒田塾が出てこない」）:

* サイト内には「〇〇 塾」の受け皿が2種類あった。専門対策ページ
  （/specialty/march/ ・ /specialty/kyodai/ ・ /specialty/kankandoritsu/）と、
  塾選びページ（/specialty/march-juku/ ・ /specialty/kyodai-juku/ ・
  /specialty/kankandoritsu-juku/）。
* ところが全ページのフッターと大学群ブロックが「MARCH対策の塾」「京大対策の塾」
  「関関同立対策の塾」という塾のアンカーで**専門対策ページ**を指していた。
  塾アンカーの被リンクが 516本 vs 塾ページ 14本という逆行で、
  「march 塾」で塾ページが評価されない構造になっていた。
* ここを「〇〇塾 → 塾ページ」に揃え、フッターから旧帝大・医学部・地方国公立の
  塾ページも渡す。同時に、各主戦場ページへ「5つの比較基準」「塾なし」
  「大学別」の節を足し、サジェスト語（おすすめ／費用／いつから／塾なし）を
  H2 に引き上げる。

書き方の線引き（既存方針の踏襲）:
* ランキング・偏差値・他塾の相場・架空の合格実績・口コミは書かない。
* 料金は 24,000 / 30,000 / 54,990 / 79,990 / 104,990円（税込・月4セット）、
  単発添削1答案3,000円、スポット相談60分12,000円、体験授業1時間3,000円、
  入塾金なし。振替・解約・休会の条件は「契約前に個別に共有」と書く。
* 方式・科目・配点は募集要項が正本であることを各節に残す。
* 住所・電話は出さない（オンライン専業）。

何度実行しても同じ結果になる（挿入は s63 マーカーで冪等）。
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

TODAY = "2026-12-05"


# --------------------------------------------------------------------------- #
# 部品
# --------------------------------------------------------------------------- #
def width(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


def tbl(caption: str, head: list[str], widths: list[int],
        rows: list[list[str]]) -> str:
    assert len(head) == len(widths), (head, widths)
    assert sum(widths) == 100, (sum(widths), head)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)
    return ('<div class="table-scroll"><table class="guide-table">'
            f"<caption>{caption}</caption><colgroup>{cols}</colgroup>"
            f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>")


def sec(sid: str, title: str, island: str, body: str) -> str:
    """節の開始タグ＋H2＋Answer Island（40〜60字）＋本文。"""
    n = len(island)
    assert 40 <= n <= 60, f"island {n}字 ({title}): {island}"
    return (f'<section id="{sid}"><h2>{title}</h2>'
            f'<p class="s58-island">{island}</p>{body}</section>')


def bench_table(group: str, cells: list[str]) -> str:
    """「塾を選ぶ5つの比較基準」表。3列目はページの文脈、4列目は黒田塾。"""
    assert len(cells) == 5, cells
    rows = [
        [td("1", True), td("毎週だれが答案を見るか", True),
         td(f"授業の担当と、答案を見て返す人が同じか。答案が返るまでの日数。"),
         td(cells[0])],
        [td("2", True), td("1回の時間と、授業外の質問", True),
         td("60分か90分か。質問は授業外でできるか。通話なしのテキストで聞けるか。"),
         td(cells[1])],
        [td("3", True), td("月の回数と、料金の内訳", True),
         td(f"{group}の対策に必要な回数で比べる。入塾金・教材費・システム利用料が別にかかるか。"),
         td(cells[2])],
        [td("4", True), td("解約・休会・振替の条件", True),
         td("前月までの申し出か、前日までか。振替の回数と、休会中の扱い。"),
         td(cells[3])],
        [td("5", True), td("塾なし・併用の相談ができるか", True),
         td("学校や他塾と併用したまま、任せる範囲だけを頼めるか。単発で試せるか。"),
         td(cells[4])],
    ]
    return tbl(f"塾を選ぶ5つの比較基準（{group}）",
               ["#", "比較する基準", "見るポイント", "黒田塾の場合"],
               [6, 20, 42, 32], rows)


def no_rank(group: str) -> str:
    return (f'<p>「{group} 塾 おすすめ」で探すと、比較サイトの記事や塾の広告が並びます。'
            'このページではランキングを作りません。順位は志望学部・現在地・併願の組み方で変わるうえ、'
            '根拠のない順位は判断の役に立たないためです。代わりに、どの塾でも同じように確かめられる'
            '5つの基準を置きます。志望学部の募集要項を1枚横に置いて、当てはまるかを見てください。</p>')


def univ_juku_table(caption: str, rows: list[tuple[str, str, str, str]]) -> str:
    """(アンカーID, 大学名, 塾で先に見る点, 専門対策URL) の表。"""
    body = []
    for anchor, name, point, url in rows:
        link = f'<a href="{url}">{name}の専門対策</a>'
        body.append([td(name, True), td(point), td(link)])
    html = tbl(caption, ["大学", "塾で先に見る点", "学部・方式の確認先"],
               [22, 50, 28], body)
    # 行にアンカーを付ける（個別大学ページからのリンク先）
    for anchor, name, _p, _u in rows:
        html = html.replace(f"<tr>{td(name, True)}",
                            f'<tr id="{anchor}">{td(name, True)}', 1)
    return html


# --------------------------------------------------------------------------- #
# 1. フッター「目的から塾を探す」（全ページ）を塾ページへ付け替える
# --------------------------------------------------------------------------- #
FOOTER_NEW = (
    '<nav aria-label="目的から塾を探す" class="footer-links">'
    '<a href="/todai-juku/">東大対策の塾</a>'
    '<a href="/specialty/kyodai-juku/">京大の塾</a>'
    '<a href="/specialty/sokei-juku/">早慶対策の塾</a>'
    '<a href="/specialty/march-juku/">MARCH塾</a>'
    '<a href="/specialty/kankandoritsu-juku/">関関同立の塾</a>'
    '<a href="/specialty/kyutei-juku/">旧帝大の塾</a>'
    '<a href="/specialty/igakubu-juku/">医学部の塾</a>'
    '<a href="/junior-high-exam/">中学受験の個別指導</a>'
    '<a href="/hoshu/">補習塾（オンライン）</a>'
    '<a href="/chiho-juku/">近くに塾がない方のオンライン塾</a>'
    '</nav>'
)


def fix_footer(check: bool) -> int:
    pat = re.compile(
        r'<nav aria-label="目的から塾を探す" class="footer-links">.*?</nav>', re.S)
    changed = 0
    for f in sorted(PUBLIC.rglob("index.html")):
        s = f.read_text(encoding="utf-8")
        m = pat.search(s)
        if not m or m.group(0) == FOOTER_NEW:
            continue
        changed += 1
        if not check:
            f.write_text(s[:m.start()] + FOOTER_NEW + s[m.end():], encoding="utf-8")
    print(f"フッター付け替え: {changed} ページ")
    return changed


# --------------------------------------------------------------------------- #
# 2. 大学群ブロック（r82）の向き先を塾ページへ
# --------------------------------------------------------------------------- #
GROUP = [
    ("/todai-juku/", "東大対策の塾",
     "東大卒の代表が、過去問の添削と週ごとの計画を同じ担当で見ます。", None),
    ("/specialty/kyodai-juku/", "京大の塾",
     "前期日程のみ・記述中心の二次試験に合わせ、学部別の配点から設計します。",
     ("/specialty/kyodai/", "京大専門対策")),
    ("/specialty/sokei-juku/", "早慶の塾",
     "早稲田と慶應の、学部・方式ごとの違いを分けて計画します。", None),
    ("/specialty/march-juku/", "MARCH塾（GMARCH）",
     "明治・青学・立教・中央・法政の併願を、1つの計画で管理します。",
     ("/specialty/march/", "MARCH専門対策")),
    ("/specialty/kankandoritsu-juku/", "関関同立の塾",
     "関大・関学・同志社・立命館の形式の違いから逆算します。",
     ("/specialty/kankandoritsu/", "関関同立専門対策")),
    ("/specialty/kyutei-juku/", "旧帝大の塾",
     "7大学の配点と二次の性格の違いから、頼む範囲を決めます。",
     ("/specialty/kyutei/", "旧帝大専門対策")),
    ("/specialty/igakubu-juku/", "医学部の塾",
     "理科の分担を決め、英語・数学・小論文を持つ形で設計します。", None),
    ("/specialty/chihou-kokkouritsu-juku/", "地方国公立の塾",
     "地元国公立の配点に絞り、共通テストと二次の配分を決めます。", None),
]


def group_block(current: str) -> str:
    items = []
    for href, name, desc, sub in GROUP:
        if href == current:
            item = f'<li><strong aria-current="page">{name}</strong>（このページ）：{desc}</li>'
        else:
            item = f'<li><a href="{href}">{name}</a>：{desc}'
            if sub:
                item += f'出題傾向と対策は<a href="{sub[0]}">{sub[1]}</a>に分けています。'
            item += "</li>"
        items.append(item)
    return ('<section id="r82-group-juku">'
            '<h2>大学群別の対策塾（東大・京大・早慶・MARCH・GMARCH・関関同立・旧帝大・医学部）</h2>'
            '<p>黒田塾は、志望する大学群ごとに「塾の選び方・費用・いつから通うか・塾なしで進める場合」を'
            'まとめた塾ページを用意しています。出題傾向と対策は専門対策ページに分け、'
            'どのページも東京大学教育学部卒の代表・黒田清友が最初から最後まで担当します。</p>'
            f'<ul class="r31-cluster-list">{"".join(items)}</ul>'
            '<p>いずれもオンラインで全国から受講できます。30分の無料相談のほか、'
            '体験授業（1時間3,000円）も受けられます。料金の詳細は'
            '<a href="/pricing/">料金ページ</a>で確認できます。</p></section>')


def fix_group_block(check: bool) -> int:
    pat = re.compile(r'<section id="r82-group-juku">.*?</section>', re.S)
    changed = 0
    for f in sorted(PUBLIC.rglob("index.html")):
        s = f.read_text(encoding="utf-8")
        m = pat.search(s)
        if not m:
            continue
        rel = ("/" if f.parent == PUBLIC
               else "/" + f.parent.relative_to(PUBLIC).as_posix() + "/")
        new = group_block(rel)
        if m.group(0) == new:
            continue
        changed += 1
        if not check:
            f.write_text(s[:m.start()] + new + s[m.end():], encoding="utf-8")
    print(f"大学群ブロックの向き先: {changed} ページ")
    return changed


# --------------------------------------------------------------------------- #
# 3. 残った「〇〇対策の塾」アンカー（フッター外）も塾ページへ
# --------------------------------------------------------------------------- #
LEFTOVER = [
    ('<a href="/specialty/march/">MARCH対策の塾</a>',
     '<a href="/specialty/march-juku/">MARCH塾</a>'),
    ('<a href="/specialty/kyodai/">京大対策の塾</a>',
     '<a href="/specialty/kyodai-juku/">京大の塾</a>'),
    ('<a href="/specialty/kankandoritsu/">関関同立対策の塾</a>',
     '<a href="/specialty/kankandoritsu-juku/">関関同立の塾</a>'),
]


def fix_leftover(check: bool) -> int:
    changed = 0
    for f in sorted(PUBLIC.rglob("index.html")):
        s = f.read_text(encoding="utf-8")
        t = s
        for old, new in LEFTOVER:
            t = t.replace(old, new)
        if t != s:
            changed += 1
            if not check:
                f.write_text(t, encoding="utf-8")
    print(f"残存アンカーの付け替え: {changed} ページ")
    return changed


# --------------------------------------------------------------------------- #
# 4. 主戦場ページの title / H1 / 説明文
# --------------------------------------------------------------------------- #
HEAD = {
    "specialty/march-juku": dict(
        old_t="MARCH受験の塾｜5大学の形式差と費用から選ぶ｜黒田塾",
        new_t="MARCH塾｜MARCH・GMARCHの塾の選び方と費用｜黒田塾",
        old_d="MARCH（明治・青山学院・立教・中央・法政）志望で塾を探す人向けに、5大学の一般選抜の形式差、塾で頼む範囲、集団・個別・オンラインの違い、始める時期、月額5プランと単発添削3,000円の使い分け、併願設計まで整理します。",
        new_d="MARCH（GMARCH）志望で塾を探す人向けに、塾を選ぶ5つの基準、5大学の形式差、費用、いつから通うか、塾なしで進める場合、大学別の確認点を整理します。",
        old_h1="MARCH受験の塾。<br/>5大学の形式差から、頼む範囲を決める。",
        new_h1="MARCH塾。5大学（GMARCH）の形式差から、頼む範囲を決める。",
    ),
    "specialty/kyodai-juku": dict(
        old_t="京大の塾｜前期日程の配点と記述答案の添削で選ぶ｜黒田塾",
        new_t="京大塾｜配点と記述の添削で選ぶ京都大学の塾｜黒田塾",
        old_d="京都大学志望で塾を探す人向けに、前期日程の学部別配点、記述答案のどこで点を落とすかの分け方、共通テストと二次の時期配分、予備校との併用の設計を東大教育学部卒が整理します。オンライン専業で全国から受講できます。",
        new_d="京大志望で塾を探す人向けに、塾を選ぶ5つの基準、前期日程の配点、記述答案の添削、費用、いつから通うか、塾なしで進める場合を整理します。",
        old_h1="京大の塾は、前期日程の配点と記述答案の添削で選ぶ",
        new_h1="京大塾。前期日程の配点と記述答案の添削で選ぶ。",
    ),
    "specialty/sokei-juku": dict(
        old_t="早慶対策の塾なら｜学部別・方式別に設計する個別指導｜黒田塾",
        new_t="早慶塾｜早稲田・慶應の塾を学部と方式で選ぶ｜黒田塾",
        old_d="早慶受験の塾・専門対策として、早稲田・慶應を目指す受験生向けに、学部と方式ごとに異なる試験への対策を個別指導で設計します。英語と小論文・論述を軸に、過去問の答案添削まで東大教育学部卒の代表が直接担当します。",
        new_d="早慶（早稲田・慶應）志望で塾を探す人向けに、塾を選ぶ5つの基準、学部と方式ごとの違い、費用、いつから通うか、塾なしで進める場合を整理します。",
        old_h1="早慶対策は、学部と方式ごとに設計する",
        old_h1_alt=["早慶受験の塾。学部と方式ごとに設計する専門対策。"],
        new_h1="早慶塾。学部と方式ごとに、頼む範囲を決める。",
    ),
    "todai-juku": dict(
        old_t="東大受験の塾｜東大卒の代表が全回を直接担当｜黒田塾",
        new_t="東大塾｜東大受験の塾を東大卒の直接指導で選ぶ｜黒田塾",
        old_d=None,
        new_d="東大受験で塾を探す人向けに、塾を選ぶ5つの基準、答案添削と学習計画、費用の内訳、塾なしで進める場合、学年別の始め方を整理します。東大卒の代表が全回を担当します。",
        old_h1="東大受験の塾。<br/>東大卒講師が、答案と学習計画を直接見る。",
        new_h1="東大塾。<br/>東大卒の代表が、答案と学習計画を直接見る。",
    ),
    "specialty/kankandoritsu-juku": dict(
        old_t="関関同立の塾｜4大学の配点と日程から頼む範囲を決める｜黒田塾",
        new_t="関関同立塾｜4大学の配点と日程から塾を選ぶ｜黒田塾",
        old_d="関関同立（同志社・立命館・関西学院・関西大学）志望で塾を探す人向けに、4大学の総点・英語の配点・日程を並べ、塾に頼む範囲を1つに絞る手順と、オンライン個別指導の使い方を東大教育学部卒が整理します。",
        new_d="関関同立（関大・関学・同志社・立命館）で塾を探す人向けに、塾を選ぶ5つの基準、4大学の配点と日程、費用、塾なしで進める場合を整理します。",
        old_h1="関関同立の塾は、4大学の配点と日程を並べてから決める",
        new_h1="関関同立塾。4大学の配点と日程を並べてから決める。",
    ),
    "specialty/kyutei-juku": dict(
        old_t="旧帝大対策の塾なら｜二次記述を軸に設計する個別指導｜黒田塾",
        new_t="旧帝大の塾｜7大学の配点から塾の使い方を選ぶ｜黒田塾",
        old_d=None,
        new_d="旧帝大（7大学）で塾を探す人向けに、塾を選ぶ5つの基準、大学別の配点と二次の性格、費用、塾なしで進める場合、併願の組み方を整理します。",
        old_h1="旧帝大対策の塾は、配点の設計と記述の添削で選ぶ",
        new_h1="旧帝大の塾。7大学の配点と記述の性格から選ぶ。",
    ),
    "specialty/kyutei": dict(
        old_t="旧帝大対策の塾｜7大学の二次試験に向けた設計と進め方｜黒田塾",
        new_t="旧帝大対策の塾｜7大学の二次試験・配点の違いと確認手順｜黒田塾",
        old_d=None,
        new_d="旧帝大7大学の二次試験を、配点・二段階選抜・出題形式の3点から確認する順番で整理します。大学ごとに何を先に見るかが変わるため、確認の順を固定します。",
        old_h1=None, new_h1=None,
    ),
    "specialty/nitto-komasen": dict(
        old_t="日東駒専の専門対策｜基礎の精度で差をつける個別指導｜黒田塾",
        new_t="日東駒専の塾｜おすすめの選び方と比較する5つの基準｜黒田塾",
        old_d=None,
        new_d="日東駒専で塾を探す人向けに、塾を選ぶ5つの基準、基礎の精度を上げる順番、費用、塾なしで進める場合を整理します。ランキングは作りません。",
        old_h1="日東駒専専門対策。<br/>基礎の取りこぼしをなくし、確実に点にする。",
        new_h1="日東駒専の塾。<br/>基礎の取りこぼしをなくし、確実に点にする。",
    ),
    # 専門対策ページの title から「塾」を外す（マージ後に origin が塾タイトルを
    # 戻していた場合の再適用。主戦場は〇〇塾ページ1つに揃える）。
    "specialty/march": dict(
        new_t="MARCH専門対策｜明治・青学・立教・中央・法政の個別指導｜黒田塾",
    ),
    "specialty/kankandoritsu": dict(
        new_t="関関同立の専門対策｜4大学の配点と英語の形式から設計｜黒田塾",
    ),
    "study-guides/juku-toriaezu": dict(
        old_t="塾はとりあえず何をすればいい？探し始めの確認項目と順番｜黒田塾",
        new_t="とりあえず塾｜何から決めるか、意味がないと言われる理由｜黒田塾",
        old_d=None,
        new_d="「とりあえず塾」で検索した人向けに、最初に決める3つ、意味がないと言われる理由、失敗しやすいパターン、まだ決めなくていいことを整理します。",
        old_h1="「とりあえず塾」を探し始めたら、決めることは3つだけ",
        new_h1="とりあえず塾。何から決めるか、意味がないと言われる理由から考える。",
    ),
    "nantonaku/toriaezu": dict(
        old_t="とりあえず塾に入る前に確かめる5つ｜黒田塾",
        new_t="入塾前に確かめる5つ｜体験授業で聞くことと予算の見方｜黒田塾",
        old_d=None,
        new_d="塾に入る前に確かめる5つを、目的・科目・予算・体験授業で聞くこと・1か月後の見直しの順に整理します。入塾前のチェックリストとして使えます。",
        old_h1="とりあえず塾に入る前に、確かめる5つ",
        new_h1="塾に入る前に、確かめる5つ",
    ),
}


def apply_head(check: bool) -> None:
    for rel, d in HEAD.items():
        f = PUBLIC / rel / "index.html"
        s = f.read_text(encoding="utf-8")
        orig = s
        try:
            old_t = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
        except AttributeError:
            print("  ! no title", rel)
            continue
        new_t = d["new_t"]
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        assert width(new_t) <= 66, (rel, width(new_t))
        if old_t != new_t:
            s = s.replace(old_t, new_t)
            # パンくず・本文の短い題名も揃える（｜黒田塾を外した形）
            s = s.replace(old_t.replace("｜黒田塾", ""), new_t.replace("｜黒田塾", ""))
        if d.get("old_d") and d.get("new_d"):
            old_d = d["old_d"]
            if old_d in s:
                nd = d["new_d"]
                assert 60 <= len(nd) <= 130, (rel, len(nd))
                s = s.replace(old_d, nd)
        if d.get("old_h1") and d.get("new_h1"):
            # origin側の改稿でH1が別の文言になっている場合も、同じ見出しに寄せる
            for cand in [d["old_h1"], *d.get("old_h1_alt", [])]:
                old_h1 = f"<h1>{cand}</h1>"
                if old_h1 in s:
                    s = s.replace(old_h1, f"<h1>{d['new_h1']}</h1>")
                    break
            else:
                if d["new_h1"][:8] not in s:
                    print(f"  ! H1 not found: {rel}")
        if s != orig:
            if not check:
                f.write_text(s, encoding="utf-8")
            print(f"  title/H1: {rel}")


# --------------------------------------------------------------------------- #
# 4b. 既存 H2 をサジェスト語（費用・いつから）へ引き上げる
# --------------------------------------------------------------------------- #
RENAMES = [
    ("specialty/march-juku", "いつから始めるか", "MARCH塾は、いつから通うか"),
    ("specialty/march-juku", "費用", "MARCH塾の費用は、何で決まるか"),
    ("specialty/sokei-juku", "料金について", "早慶塾の費用"),
    ("specialty/sokei-juku", "併願と、始める時期",
     "早慶塾は、いつから通うか（併願と、始める時期）"),
    ("specialty/kyodai-juku", "予備校・他塾との併用と費用",
     "予備校・他塾との併用と、京大塾の費用"),
    ("specialty/kyodai-juku", "共通テストと二次の時期配分",
     "京大塾は、いつから通うか（共通テストと二次の時期配分）"),
    ("specialty/kankandoritsu-juku", "費用は月額と単発で比べる",
     "関関同立塾の費用は、月額と単発で比べる"),
]


def rename_h2(check: bool) -> None:
    for rel, old, new in RENAMES:
        f = PUBLIC / rel / "index.html"
        s = f.read_text(encoding="utf-8")
        if f"<h2>{new}</h2>" in s:
            continue
        needle = f"<h2>{old}</h2>"
        if needle not in s:
            print(f"  ! H2 not found: {rel} / {old}")
            continue
        s = s.replace(needle, f"<h2>{new}</h2>")
        print(f"  H2: {rel} 「{old}」→「{new}」")
        if not check:
            f.write_text(s, encoding="utf-8")


def sync_toc(check: bool) -> None:
    """見出しを変えた H2 の目次ラベルを合わせる（目次ブロック内だけ）。"""
    for rel, old, new in RENAMES:
        f = PUBLIC / rel / "index.html"
        s = f.read_text(encoding="utf-8")
        m = re.search(r'<nav[^>]*class="toc"[^>]*>.*?</nav>', s, re.S)
        if not m:
            continue
        t = m.group(0)
        t2 = t.replace(f">{old}</a>", f">{new}</a>")
        if t2 == t:
            continue
        s = s[:m.start()] + t2 + s[m.end():]
        print(f"  目次: {rel} 「{old}」→「{new}」")
        if not check:
            f.write_text(s, encoding="utf-8")


# --------------------------------------------------------------------------- #
# 5. 節の追加
# --------------------------------------------------------------------------- #
def add_sections(rel: str, secs: list[tuple[str, str, str]],
                 toc: list[tuple[str, str]], check: bool) -> None:
    """secs: (id, 目次ラベル, HTML)。<section id="faq"> の直前に挿す。"""
    f = PUBLIC / rel / "index.html"
    s = f.read_text(encoding="utf-8")
    marker = f"<!-- s63:{rel}:start -->"
    if marker in s:
        print(f"  skip (already): {rel}")
        return
    i = s.find('<section id="faq"')
    assert i > 0, rel
    block = (marker + "".join(h for _sid, _l, h in secs)
             + f"<!-- s63:{rel}:end -->")
    s = s[:i] + block + s[i:]
    for sid, label in toc:
        li = f'<li><a href="#{sid}">{label}</a></li>'
        if f'href="#{sid}"' in s:
            continue
        j = s.find('<li><a href="#faq">')
        if j > 0:
            s = s[:j] + li + s[j:]
    print(f"  節を追加: {rel} （{len(secs)}節）")
    if not check:
        f.write_text(s, encoding="utf-8")


def build_march() -> tuple[list, list]:
    s1 = sec(
        "erabikata", "MARCH塾の選び方｜比較する5つの基準",
        "塾は費用より先に、毎週だれが答案を見るかと、やめる条件の2点で絞ると失敗が減ります。",
        no_rank("MARCH")
        + bench_table("MARCH", [
            "代表の黒田が全回を担当し、答案の添削も同じ担当が返します。",
            "1回90分。相談は通話なしのテキストでも受け付けます。",
            "入塾金はなく、費用は月額（税込・月4セット）のみ。市販教材は実費です。",
            "振替・解約・休会の条件は、契約前に個別に共有します。",
            "他塾・学校と併用したまま、単発添削1答案3,000円から試せます。",
        ])
        + '<p>「おすすめ」を探すときは、合格者数や講師の人数より、この5つのうち'
          '1つ目と4つ目を先に見てください。毎週だれが答案を見るかが決まらない塾は、'
          '回数や月額を比べても判断がぶれます。解約の条件が読めない塾は、'
          '合わないと分かったときに動けません。</p>'
          '<p>GMARCH（学習院大学を含む6校）で探す場合も、見る基準は同じ5つです。'
          '学習院大学は学部ごとの個別日程が中心なので、'
          '<a href="/specialty/gakushuin/">学習院大学の専門対策</a>で方式を確認してから、'
          '同じ表に当てはめてください。</p>')
    s2 = sec(
        "univ-juku", "明治・青学・立教・中央・法政の塾を、大学別に選ぶ",
        "5大学は同じMARCHでも方式が違うため、塾に頼む範囲は大学ごとに決め直してください。",
        '<p>MARCHは5大学をまとめて対策する印象がありますが、塾に頼む範囲は大学ごとに変わります。'
        '同じ「MARCH対策」をうたっていても、学部別入試と共通テスト利用の併願まで'
        '同じ精度で扱えるかは別です。下表は、各大学で塾を選ぶときに先に見る点です。</p>'
        + univ_juku_table("MARCH5大学で、塾を選ぶときに先に見る点", [
            ("meiji-juku", "明治大学",
             "学部別入試と全学部統一で科目・配点が違う。志望学部の方式を1つに確定できるか。",
             "/specialty/meiji/"),
            ("aoyama-juku", "青山学院大学",
             "個別学部日程と共通テスト利用の併願。方式の数が多いぶん、計画の管理が必要になる。",
             "/specialty/aoyama-gakuin/"),
            ("rikkyo-juku", "立教大学",
             "一般入試に複数の方式がある。方式ごとの科目を表にして比べられるか。",
             "/specialty/rikkyo/"),
            ("chuo-juku", "中央大学",
             "学部別の一般入試と共通テスト併用。併用方式の配点まで見られるか。",
             "/specialty/chuo/"),
            ("hosei-juku", "法政大学",
             "学部別の一般入試と共通テスト利用。試験日が重ならない併願を組めるか。",
             "/specialty/hosei/"),
        ])
        + '<p>面談では、志望学部の方式を1つに固定し、そこから併願へ広げる順で確認してください。'
        '5大学すべてを同じ熱量で扱う塾より、志望学部の方式を確定させてくれる塾のほうが、'
        '結果として併願の設計も速くなります。方式・科目・配点は募集要項が正本です。</p>')
    s3 = sec(
        "juku-nashi", "MARCH・GMARCHを塾なしで進める場合",
        "MARCHは併願の数が多く、塾なしで進めるなら日程と総点の管理から先に決めてください。",
        '<p>MARCHを塾なしで進める場合、足りなくなるのは知識より「併願の設計」です。'
        '5大学は試験日が集中し、同じ学部名でも方式が複数あります。'
        'どの日程で何点を取るかを先に決めないと、過去問を解く順番も決まりません。</p>'
        '<ul><li>受ける日程を先に固定する（第一志望の学部から逆算する）</li>'
        '<li>3教科の総点と、英語の配点を1枚にまとめる</li>'
        '<li>過去問は「解く」より「同じ大問で何を落としたか」を記録する</li></ul>'
        '<p>独学のまま判断が止まりやすいのは、答案の直し方と、併願の取り方の2か所です。'
        '塾なしで足りる範囲と、単発の添削で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-4">MARCH・関関同立を塾なしで進める場合</a>'
        'に整理しています。</p>')
    return [("erabikata", "選び方（5つの基準）", s1),
            ("univ-juku", "大学別の塾", s2),
            ("juku-nashi", "塾なしで進める", s3)], \
           [("erabikata", "MARCH塾の選び方（5つの基準）"),
            ("univ-juku", "大学別に塾を選ぶ"),
            ("juku-nashi", "塾なしで進める場合")]


def build_sokei() -> tuple[list, list]:
    s1 = sec(
        "erabikata", "早慶塾の選び方｜比較する5つの基準",
        "早慶の塾は、学部と方式を固定したうえで、毎週だれが答案を見るかで選ぶと外れません。",
        no_rank("早慶")
        + bench_table("早慶", [
            "代表の黒田が、早稲田・慶應の答案を同じ担当で見ます。",
            "1回90分。質問は通話なしのテキストでも受け付けます。",
            "入塾金はなく、月額（税込・月4セット）のみ。市販教材は実費です。",
            "振替・解約・休会の条件は、契約前に個別に共有します。",
            "大手予備校と併用したまま、添削だけを頼む形も選べます。",
        ])
        + '<p>早慶は「大学」ではなく「学部」で試験が別物です。だから塾を比べるときも、'
          '大学名で見るより、志望学部の方式を固定してから5つの基準に当てはめるほうが早く決まります。'
          '合格者数は塾の規模を映す数字で、自分の答案がどう返るかは分かりません。</p>'
          '<p>慶應の小論文、早稲田の一部学部の論述は、書く訓練の量で差がつきます。'
          '添削が月に何通返るかは、費用より先に確認してください。</p>')
    s2 = sec(
        "univ-juku", "早稲田と慶應の塾を、大学別に選ぶ",
        "早稲田と慶應では学部の数も方式も違うため、塾に頼む範囲は大学ごとに分けて決めます。",
        '<p>早稲田と慶應は、同じ「早慶」でも対策の組み立てが違います。'
        '早稲田は学部独自問題の比重が高く、慶應は英語と小論文の組み合わせが中心です。'
        '塾を選ぶときも、2校を1つの計画でまとめるのか、分けて頼むのかを先に決めます。</p>'
        + univ_juku_table("早慶2校で、塾を選ぶときに先に見る点", [
            ("waseda-juku", "早稲田大学",
             "学部独自問題の比重が高い。志望学部の過去問を1年分、早い時期に見られるか。",
             "/specialty/waseda/"),
            ("keio-juku", "慶應義塾大学",
             "英語と小論文の組み合わせが中心。小論文の添削を継続して受けられるか。",
             "/specialty/keio/"),
        ])
        + '<p>学部別の出題傾向は、<a href="/specialty/waseda/">早稲田大学の専門対策</a>と'
        '<a href="/specialty/keio/">慶應義塾大学の専門対策</a>にまとめています。'
        '塾の面談には、志望学部の募集要項と過去問1年分を持って行くと、'
        '頼む範囲の話が具体的になります。</p>')
    s3 = sec(
        "juku-nashi", "早慶を塾なしで進める場合",
        "早慶を塾なしで進めるなら、受ける学部の固定と、答案を見せる相手を先に決めてください。",
        '<p>早慶を塾なしで進める場合、最初に決めるのは教材ではなく「受ける学部と方式」です。'
        '早稲田は学部ごとに問題の性格が変わり、慶應は学部によって英語と小論文の比重が変わります。'
        '方式が決まっていないまま過去問を解くと、演習の量だけが増えます。</p>'
        '<ul><li>志望学部と方式を1つに固定する（第2志望は後から足す）</li>'
        '<li>英語は単語・文法の土台と、学部の形式の演習を分けて数える</li>'
        '<li>小論文・論述は、書いた答案を人に見せて直す回数を先に確保する</li></ul>'
        '<p>独学で足りなくなるのは、答案を見せる相手です。'
        '塾なしで進める前提と、単発の添削で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-4">早慶・MARCHを塾なしで進める場合</a>'
        'に整理しています。</p>')
    return [("erabikata", "選び方（5つの基準）", s1),
            ("univ-juku", "大学別の塾", s2),
            ("juku-nashi", "塾なしで進める", s3)], \
           [("erabikata", "早慶塾の選び方（5つの基準）"),
            ("univ-juku", "大学別に塾を選ぶ"),
            ("juku-nashi", "塾なしで進める場合")]


def build_kyodai() -> tuple[list, list]:
    s1 = sec(
        "erabikata", "京大塾の選び方｜比較する5つの基準",
        "京大塾は、学部の配点と記述答案を同じ担当が見られるかを、5つの基準で確かめます。",
        no_rank("京大")
        + bench_table("京大", [
            "代表の黒田が、京大の記述答案を同じ担当で見ます。",
            "1回90分。添削の指摘は文章で残します。",
            "入塾金はなく、月額（税込・月4セット）のみ。市販教材は実費です。",
            "振替・解約・休会の条件は、契約前に個別に共有します。",
            "予備校・学校と併用したまま、記述の添削だけを頼む形も選べます。",
        ])
        + '<p>京大は前期日程のみで、配点も学部ごとに違います。塾を比べるときは、'
          '「京大対策」という看板より、志望学部の配点を表にできるかを見てください。'
          '配点が分かれば、どの科目に時間を寄せるかが決まり、頼む範囲も1つに絞れます。</p>'
          '<p>記述答案は、模範解答と要素単位で比べられるかが分かれ目です。'
          '「なんとなく書けている」ままでは、同じ失点を繰り返します。</p>')
    s2 = sec(
        "juku-nashi", "京大を塾なしで進める場合",
        "京大を塾なしで進めるなら、学年より先に、記述の土台ができているかを確かめてください。",
        '<p>京大を塾なしで進める場合、始める時期は学年ではなく、記述の土台のでき具合で決まります。'
        '前期日程は記述・論述が中心で、知識があっても答案の形にならなければ点になりません。</p>'
        '<ul><li>志望学部の配点を1枚に写す（前期日程の総点と科目別の配点）</li>'
        '<li>過去問1年分を時間を計って解き、失点を「知識・方針・書き方」に分ける</li>'
        '<li>分けた失点のうち、書き方の失点だけを第三者に見てもらう</li></ul>'
        '<p>独学で残りやすいのが、書き方の失点の判定です。'
        '塾なしで届く範囲と、添削で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-3">東大・京大を塾なしで進める場合</a>'
        'に整理しています。配点と出題傾向は'
        '<a href="/specialty/kyodai/">京都大学の専門対策</a>にまとめています。</p>')
    return [("erabikata", "選び方（5つの基準）", s1),
            ("juku-nashi", "塾なしで進める", s2)], \
           [("erabikata", "京大塾の選び方（5つの基準）"),
            ("juku-nashi", "塾なしで進める場合")]


def build_todai() -> tuple[list, list]:
    s1 = sec(
        "toudai-fee", "東大塾の費用は、月額と添削で分けて見る",
        "東大塾の費用は、月額・添削の回数・入塾金の3つに分けると、比べられる数字になります。",
        '<p>東大対策の塾は、月額だけを見ると判断を誤ります。東大は二次の記述が中心なので、'
        '添削が月に何通含まれるかで、実質の使い方が変わります。'
        '比べるときは、①月額、②月の回数と1回の時間、③添削の回数、④入塾金・教材費、'
        '⑤解約・休会の条件の5点を同じ表に並べてください。</p>'
        + tbl("黒田塾の東大対策で使える費用（税込）",
              ["項目", "金額", "内容"], [26, 20, 54],
              [[td("面談のみ", True), td("24,000円", True),
                td("面談30分×月4回。学習計画・進捗確認・計画の週次更新")],
               [td("授業のみ（週1回）", True), td("30,000円", True),
                td("90分の個別授業×月4回（定期面談なし）")],
               [td("面談＋授業（週1回）", True), td("54,990円", True),
                td("週1回の30分面談＋90分授業。答案添削は月4通まで")],
               [td("面談＋授業（週2回）", True), td("79,990円", True),
                td("週1回の30分面談＋90分授業を週2回。添削は回数無制限")],
               [td("面談＋授業（週3回）", True), td("104,990円", True),
                td("週1回の30分面談＋90分授業を週3回。添削は回数無制限")],
               [td("単発添削", True), td("3,000円", True),
                td("1答案。継続の前に、答案1通だけで試せます")],
               [td("スポット相談", True), td("12,000円", True),
                td("60分。計画の組み直しだけを相談できます")]])
        + '<p>入塾金はありません。市販教材の購入費は実費です。'
        '12か月前払いの年間一括は、10か月分の額で12か月受講できます。'
        '振替・解約・休会の条件は、契約前に個別に共有します。'
        '料金の全体は<a href="/pricing/">料金ページ</a>で確認できます。</p>')
    s2 = sec(
        "toudai-juku-nashi", "東大を塾なしで進める場合",
        "東大を塾なしで進めるなら、答案を見せる相手と、科目配分を決める時期を先に確保します。",
        '<p>東大を塾なしで進める場合、足りなくなるのは知識ではなく「答案の判定」と「科目配分」です。'
        '二次は記述・論述が中心で、自分では書けているつもりの答案が、要素の抜けで点にならない'
        'ことが続きます。独学でも、模試と過去問の答案を第三者に見せる機会は確保してください。</p>'
        '<ul><li>科類を決め、共通テストと二次の配分を1枚にまとめる</li>'
        '<li>過去問は年度ごとに、失点を「知識・方針・書き方・時間」に分けて記録する</li>'
        '<li>答案は月に1回でも、書いた本人以外が見る機会を作る</li></ul>'
        '<p>塾なしで届く範囲と、単発の添削で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-3">東大・京大を塾なしで進める場合</a>'
        'に整理しています。東大の入試方式は'
        '<a href="/specialty/todai-bunkei/">東大文系の専門対策</a>も参照してください。</p>')
    return [("toudai-fee", "費用の内訳", s1),
            ("toudai-juku-nashi", "塾なしで進める", s2)], \
           [("toudai-fee", "東大塾の費用"),
            ("toudai-juku-nashi", "塾なしで進める場合")]


def build_kankandoritsu() -> tuple[list, list]:
    s1 = sec(
        "erabikata", "関関同立塾の選び方｜比較する5つの基準",
        "関関同立の塾は、4大学の配点を並べたうえで、毎週だれが答案を見るかを基準に選びます。",
        no_rank("関関同立")
        + bench_table("関関同立", [
            "代表の黒田が、4大学の答案を同じ担当で見ます。",
            "1回90分。質問は通話なしのテキストでも受け付けます。",
            "入塾金はなく、月額（税込・月4セット）のみ。市販教材は実費です。",
            "振替・解約・休会の条件は、契約前に個別に共有します。",
            "他塾・学校と併用したまま、単発添削1答案3,000円から試せます。",
        ])
        + '<p>関関同立は4大学で総点も英語の配点も違います。塾を比べるときは、'
          '「関関同立対策」という言葉より、4大学の数字を並べた表を持っているかを見てください。'
          '数字が並ぶと、どの科目に時間を寄せるかが決まり、頼む範囲も1つに絞れます。</p>'
          '<p>関西圏の外から受ける場合は、移動時間の代わりに答案を共有する手段が要ります。'
          'オンラインを選ぶなら、答案のやり取りと返却までの日数を先に確認してください。</p>')
    s2 = sec(
        "univ-juku", "関大・関学・同志社・立命館の塾を、大学別に選ぶ",
        "4大学は総点も英語の配点も違うため、塾に頼む範囲は大学ごとに決め直してください。",
        '<p>関関同立は同じ関西の私立でも、3教科の総点と英語の配点が違います。'
        '塾に頼む範囲は、第一志望の大学と方式の数字から決め直してください。'
        '下表は、各大学で塾を選ぶときに先に見る点です。</p>'
        + univ_juku_table("関関同立4大学で、塾を選ぶときに先に見る点", [
            ("doshisha-juku", "同志社大学",
             "文系3教科500点で英語200点。法学部・経済学部は英語80点の基準点がある。",
             "/specialty/doshisha/"),
            ("ritsumeikan-juku", "立命館大学",
             "全学統一320点・学部個別配点370点。IR方式など英語資格の利用がある。",
             "/specialty/ritsumeikan/"),
            ("kwansei-juku", "関西学院大学",
             "全学部550点・学部個別600点。傾斜配点型は英語が200〜300点。",
             "/specialty/kwansei-gakuin/"),
            ("kansai-juku", "関西大学",
             "全学日程1・2で450点。英語は200点と150点で日程が違う。",
             "/specialty/kansai/"),
        ])
        + '<p>数字は2027年度（令和9年度）の各大学の入試要項・入試ガイドで確認できる範囲です。'
        '方式・配点は年度で変わるため、必ず志望大学の募集要項で確かめてください。'
        '4大学の型と配点の整理は'
        '<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>にまとめています。</p>')
    s3 = sec(
        "itsukara", "関関同立塾は、いつから通うか",
        "関関同立の塾は高2の冬から高3の春が目安で、推薦を考えるなら高2の秋に動きます。",
        '<p>関関同立を一般選抜で受ける場合、塾を探し始める目安は高2の冬から高3の春です。'
        '英語と国語の土台を先に固め、9月から志望大学の過去問に入る形が組みやすくなります。'
        '高3の4月からでも、6月までに土台を作れば間に合います。</p>'
        '<p>推薦（公募制推薦・指定校推薦）を考える場合は、時期が早まります。'
        '校内選考の時期と出願条件は学校ごとに違うため、担任に確認したうえで、'
        '高2の秋から評定と書類の準備を始めてください。'
        '推薦の方式は<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>でも整理しています。</p>'
        '<p>高3の秋から始める場合は、新しい教材を増やさず、志望大学の過去問を1年分、'
        '時間を計って解き、失点の種類を分けるところから入ってください。</p>')
    s4 = sec(
        "juku-nashi", "関関同立を塾なしで進める場合",
        "関関同立は試験日が近く、塾なしでは4大学の日程と配点の管理から先に崩れていきます。",
        '<p>関関同立を塾なしで進める場合、足りなくなるのは知識より日程の設計です。'
        '4大学は試験日が近く、同じ大学でも日程によって配点が変わります。'
        'どの日程で何点を取るかを先に決めないと、過去問を解く順番が決まりません。</p>'
        '<ul><li>受ける日程を先に固定する（第一志望の日程から逆算する）</li>'
        '<li>3教科の総点と英語の配点を、大学・日程ごとに1枚へまとめる</li>'
        '<li>過去問は同じ大問で何を落としたかを記録し、次に解く1年分を決める</li></ul>'
        '<p>独学で判断が止まりやすいのは、答案の直し方と、日程の取り方の2か所です。'
        '塾なしで足りる範囲と、単発の添削で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-4">MARCH・関関同立を塾なしで進める場合</a>'
        'に整理しています。</p>')
    return [("erabikata", "選び方（5つの基準）", s1),
            ("itsukara", "いつから通うか", s3),
            ("univ-juku", "大学別の塾", s2),
            ("juku-nashi", "塾なしで進める", s4)], \
           [("erabikata", "関関同立塾の選び方（5つの基準）"),
            ("itsukara", "いつから通うか"),
            ("univ-juku", "大学別に塾を選ぶ"),
            ("juku-nashi", "塾なしで進める場合")]


def build_kyutei() -> tuple[list, list]:
    s1 = sec(
        "univ-juku", "旧帝大7大学の塾を、大学別に選ぶ",
        "旧帝大は7大学で二次試験の性格が違うため、塾に頼む範囲は大学ごとに決め直します。",
        '<p>旧帝大は7大学をまとめて語られますが、二次試験の性格は大学ごとに違います。'
        '同じ「記述対策」でも、必要な練習は変わります。下表は、各大学で塾を選ぶときに'
        '先に見る点です。東大・京大は専用の塾ページがあります。</p>'
        + univ_juku_table("旧帝大7大学で、塾を選ぶときに先に見る点", [
            ("hokudai-juku", "北海道大学",
             "前期・後期の両方がある。学部ごとの配点と、総合入試からの移行を確認できるか。",
             "/specialty/hokudai/"),
            ("tohoku-juku", "東北大学",
             "学部によって二次の科目数が違う。記述の量に合わせた添削ができるか。",
             "/specialty/tohoku-dai/"),
            ("todai-juku-univ", "東京大学",
             "科類ごとの配点と、記述・論述の比重。答案を同じ担当が見続けられるか。",
             "/specialty/todai-bunkei/"),
            ("nagoya-juku", "名古屋大学",
             "学部ごとの配点差が大きい。志望学部の配点を表にできるか。",
             "/specialty/nagoya/"),
            ("osaka-juku", "大阪大学",
             "学部ごとに二次の科目と配点が違う。理科の分担を決められるか。",
             "/specialty/osaka/"),
            ("kyodai-juku-univ", "京都大学",
             "前期日程のみ・記述中心。学部別の配点から逆算できるか。",
             "/specialty/kyodai/"),
            ("kyushu-juku", "九州大学",
             "学部ごとの配点と、後期日程の有無。共通テストとの配分を決められるか。",
             "/specialty/kyushu-dai/"),
        ])
        + '<p>東大・京大は、専用の<a href="/todai-juku/">東大の塾</a>と'
        '<a href="/specialty/kyodai-juku/">京大の塾</a>で、より細かい選び方を整理しています。'
        '大学二次試験レベルの理科（物理・化学・生物・地学）は指導対象外のため、'
        '理系は数学・英語・国語と学習計画の範囲で併用してください。</p>')
    s2 = sec(
        "juku-nashi", "旧帝大を塾なしで進める場合",
        "旧帝大を塾なしで進めるなら、共通テストの配分と二次の記述の判定を先に確保します。",
        '<p>旧帝大を塾なしで進める場合、最初に決めるのは共通テストと二次の配分です。'
        '配分が決まっていないと、12月までの勉強がどちらつかずになります。'
        '次に必要なのが、記述答案を自分以外が見る機会です。</p>'
        '<ul><li>志望大学・学部の配点を1枚に写し、共通テストと二次の比率を出す</li>'
        '<li>足切り（二段階選抜）の有無を、大学の公表資料で確認する</li>'
        '<li>二次の過去問は、解いた後に失点を「知識・方針・書き方」に分ける</li></ul>'
        '<p>塾なしで残りやすいのは、書き方の失点の判定です。'
        '塾なしで届く範囲と、添削で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-3">東大・京大を塾なしで進める場合</a>'
        'に整理しています。足切りの仕組みは'
        '<a href="/specialty/ashikiri/">旧帝大の共通テスト足切り</a>で確認できます。</p>')
    return [("univ-juku", "大学別の塾", s1),
            ("juku-nashi", "塾なしで進める", s2)], \
           [("univ-juku", "7大学の大学別の塾"),
            ("juku-nashi", "塾なしで進める場合")]


def build_igakubu() -> tuple[list, list]:
    s1 = sec(
        "juku-nashi", "医学部を塾なしで進める場合",
        "医学部を塾なしで進めるなら、理科の分担と、面接・小論文の準備時期を先に決めます。",
        '<p>医学部を塾なしで進める場合、いちばん早く限界が来るのは理科の量です。'
        '物理・化学・生物の二次レベルの演習は独学でも進められますが、'
        '英語・数学・小論文・面接まで同じ密度で回すのは現実的ではありません。</p>'
        '<ul><li>理科は自分で進め、英語・数学・小論文を塾に任せる分担を先に決める</li>'
        '<li>面接・小論文は、出願書類を書く前から準備を始める</li>'
        '<li>浪人を前提にしないため、併願の国公立・私立を早めに並べる</li></ul>'
        '<p>黒田塾は大学二次試験レベルの理科（物理・化学・生物・地学）を指導対象外としています。'
        'そのぶん英語・数学・小論文・面接と学習計画を担当します。'
        '塾なしで届く範囲と、分担で補う範囲は'
        '<a href="/daigaku-juken/juku-nashi/#sec-5">医学部を塾なしで進める場合</a>'
        'に整理しています。</p>')
    return [("juku-nashi", "塾なしで進める", s1)], \
           [("juku-nashi", "塾なしで進める場合")]


def build_chihou() -> tuple[list, list]:
    s1 = sec(
        "juku-nashi", "地方国公立を塾なしで進める場合",
        "地方国公立は塾の数が少ないため、塾なしを前提に計画を組み、添削だけを外に出します。",
        '<p>地方国公立を目指す場合、近くに二次の記述まで見られる塾がないことがあります。'
        'その場合は「通う塾を探す」より、独学を前提に計画を組み、答案の添削だけを'
        '外に出す形のほうが組みやすくなります。</p>'
        '<ul><li>地元大学の配点と、共通テストとの比率を先に確認する</li>'
        '<li>二次の記述は、書いた答案を月に数通でも外部に出す</li>'
        '<li>推薦（学校推薦型・総合型）の可能性も、高2のうちに確認する</li></ul>'
        '<p>独学で残りやすいのは、答案の判定と、出願先の取捨です。'
        '塾なしで進める前提の整理は'
        '<a href="/daigaku-juken/juku-nashi/#sec-2">塾なしで足りなくなるもの</a>'
        'に、地元大学の確認手順は'
        '<a href="/chiho-juku/">近くに塾がない方のオンライン塾</a>にまとめています。</p>')
    return [("juku-nashi", "塾なしで進める", s1)], \
           [("juku-nashi", "塾なしで進める場合")]


def build_nitto() -> tuple[list, list]:
    s1 = sec(
        "erabikata", "日東駒専の塾の選び方｜比較する5つの基準",
        "日東駒専の塾は、基礎の取りこぼしを潰せるかどうかを、5つの基準で確かめてください。",
        no_rank("日東駒専")
        + bench_table("日東駒専", [
            "代表の黒田が全回を担当し、答案の添削も同じ担当が返します。",
            "1回90分。相談は通話なしのテキストでも受け付けます。",
            "入塾金はなく、月額（税込・月4セット）のみ。市販教材は実費です。",
            "振替・解約・休会の条件は、契約前に個別に共有します。",
            "学校の課題と併用したまま、苦手1科目だけを頼む形も選べます。",
        ])
        + '<p>日東駒専は、難問を解く量より基礎の取りこぼしを減らすことが点になります。'
          '塾を選ぶときも、難しい教材をどれだけ扱うかより、'
          '基礎のどこで落としているかを特定してくれるかを見てください。</p>'
          '<p>4大学は方式と配点が違うため、志望校の募集要項で科目と配点を確認したうえで、'
          '同じ5つの基準に当てはめます。'
          '<a href="/specialty/march-juku/">MARCH塾</a>を併願に置く場合は、'
          'そちらの併願設計もあわせて確認してください。</p>')
    return [("erabikata", "選び方（5つの基準）", s1)], \
           [("erabikata", "日東駒専の塾の選び方")]


# --------------------------------------------------------------------------- #
# 6. とりあえず塾（/study-guides/juku-toriaezu/）の強化
# --------------------------------------------------------------------------- #
def build_toriaezu(check: bool = False) -> None:
    f = PUBLIC / "study-guides/juku-toriaezu/index.html"
    s = f.read_text(encoding="utf-8")
    if "s63:toriaezu:start" in s:
        print("  skip (already): study-guides/juku-toriaezu")
        return
    s1 = sec(
        "imi-nai", "「とりあえず塾」は、意味がないと言われる理由",
        "とりあえずで入ると、目的が決まらないまま授業だけが増え、復習の時間が足りなくなります。",
        '<p>「とりあえず塾 意味ない」と検索されるのは、入った後に変化を感じられない人が'
        '多いからだと思います。理由は塾そのものより、入る前に決めなかったことにあります。</p>'
        '<ul><li>目的が決まっていないまま、科目数を増やしてしまう</li>'
        '<li>授業を受けることが目的になり、復習とテスト直しの時間が残らない</li>'
        '<li>合わないと分かっても、やめる条件を決めていないので続けてしまう</li></ul>'
        '<p>3つとも、入る前に1つ決めておけば避けられます。'
        '目的・科目・予算のどれか1つを決めるだけで、塾の使い方は変わります。'
        'すでに通っていて「なんとなく」を感じている場合は、'
        '<a href="/nantonaku/">なんとなく塾に通っている方へ</a>で類型から確かめてください。</p>')
    s2 = sec(
        "minaoshi", "とりあえず入った塾を、1か月で見直す",
        "入って1か月で、宿題の量と答案の返り方を見れば、続けるか変えるかを判断できます。",
        '<p>とりあえずで入った場合でも、1か月あれば判断できます。見るのは2つです。'
        '宿題の量が学校の課題と両立しているか、答案や小テストの指摘が文章で返ってくるか。'
        'どちらも合わないまま3か月を過ぎると、変えるための時間のほうが惜しくなります。</p>'
        '<p>入る前に確かめる項目（目的・科目・予算・体験授業で聞くこと）は'
        '<a href="/nantonaku/toriaezu/">入塾前に確かめる5つ</a>にまとめています。'
        '塾を変えるか続けるかの判断は'
        '<a href="/study-guides/juku-yametai-tsutaekata/">塾をやめたいときの伝え方</a>'
        'も参考にしてください。</p>')
    block = ('<!-- s63:toriaezu:start -->' + s1 + s2
             + '<!-- s63:toriaezu:end -->')
    i = s.find('<section id="faq"')
    assert i > 0
    s = s[:i] + block + s[i:]
    for sid, label in [("imi-nai", "意味がないと言われる理由"),
                       ("minaoshi", "1か月での見直し")]:
        if f'href="#{sid}"' not in s:
            j = s.find('<section id="imi-nai">')
            # 目次は「最初に決める3つ」の後に置く
            k = s.find('<li><a href="#sec-2">')
            if k > 0:
                s = s[:k] + f'<li><a href="#{sid}">{label}</a></li>' + s[k:]
    if not check:
        f.write_text(s, encoding="utf-8")
    print("  節を追加: study-guides/juku-toriaezu")


# --------------------------------------------------------------------------- #
# 7. 個別大学ページから主戦場ページへ（アンカーテキストを揃える）
# --------------------------------------------------------------------------- #
ROUTE = [
    ("specialty/march", "/specialty/march-juku/", "MARCH塾",
     "5大学の出題傾向と対策"),
    ("specialty/kyodai", "/specialty/kyodai-juku/", "京大塾",
     "前期日程の配点と記述の対策"),
    ("specialty/kankandoritsu", "/specialty/kankandoritsu-juku/", "関関同立塾",
     "4大学の配点と日程の整理"),
    ("specialty/kyutei", "/specialty/kyutei-juku/", "旧帝大の塾",
     "7大学の二次試験の確認"),
]


def route_block(check: bool) -> None:
    """専門対策ページの冒頭に「塾を探している人」の受け皿を差す。"""
    for rel, href, anchor, own in ROUTE:
        f = PUBLIC / rel / "index.html"
        s = f.read_text(encoding="utf-8")
        marker = f"<!-- s63:route:{rel} -->"
        if marker in s:
            continue
        p = (marker + '<p class="s63-route">塾を探している場合は、'
             f'<a href="{href}">{anchor}</a>に、塾の選び方・費用・いつから通うか・'
             f'塾なしで進める場合をまとめています。このページは{own}です。</p>')
        i = s.find('<div class="seo-cta">')
        if i < 0:
            i = s.find('</main>')
        s = s[:i] + p + s[i:]
        print("  塾への導線:", rel)
        if not check:
            f.write_text(s, encoding="utf-8")


# --------------------------------------------------------------------------- #
# 8. 大学別ページから主戦場ページへ（アンカーテキストを揃える）
# --------------------------------------------------------------------------- #
UNIV_LINKS = [
    ("specialty/meiji", "/specialty/march-juku/#meiji-juku", "明治大学の塾",
     "明治大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/aoyama-gakuin", "/specialty/march-juku/#aoyama-juku", "青山学院大学の塾",
     "青山学院大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/rikkyo", "/specialty/march-juku/#rikkyo-juku", "立教大学の塾",
     "立教大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/chuo", "/specialty/march-juku/#chuo-juku", "中央大学の塾",
     "中央大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/hosei", "/specialty/march-juku/#hosei-juku", "法政大学の塾",
     "法政大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/waseda", "/specialty/sokei-juku/#waseda-juku", "早稲田大学の塾",
     "早稲田大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/keio", "/specialty/sokei-juku/#keio-juku", "慶應義塾大学の塾",
     "慶應義塾大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/doshisha", "/specialty/kankandoritsu-juku/#doshisha-juku", "同志社大学の塾",
     "同志社大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/ritsumeikan", "/specialty/kankandoritsu-juku/#ritsumeikan-juku",
     "立命館大学の塾",
     "立命館大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/kwansei-gakuin", "/specialty/kankandoritsu-juku/#kwansei-juku",
     "関西学院大学の塾",
     "関西学院大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/kansai", "/specialty/kankandoritsu-juku/#kansai-juku", "関西大学の塾",
     "関西大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/hokudai", "/specialty/kyutei-juku/#hokudai-juku", "北海道大学の塾",
     "北海道大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/tohoku-dai", "/specialty/kyutei-juku/#tohoku-juku", "東北大学の塾",
     "東北大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/nagoya", "/specialty/kyutei-juku/#nagoya-juku", "名古屋大学の塾",
     "名古屋大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/osaka", "/specialty/kyutei-juku/#osaka-juku", "大阪大学の塾",
     "大阪大学の塾を選ぶときの5つの比較基準は、"),
    ("specialty/kyushu-dai", "/specialty/kyutei-juku/#kyushu-juku", "九州大学の塾",
     "九州大学の塾を選ぶときの5つの比較基準は、"),
]


def link_back(check: bool) -> None:
    for rel, href, anchor, lead in UNIV_LINKS:
        f = PUBLIC / rel / "index.html"
        if not f.is_file():
            print("  ! missing", rel)
            continue
        s = f.read_text(encoding="utf-8")
        if f'<!-- s63:back:{rel} -->' in s:
            continue
        p = (f'<!-- s63:back:{rel} --><p class="r86-guide-links">'
             f'{lead}<a href="{href}">{anchor}</a>にまとめています。'
             '志望学部の方式を1つに決めてから、同じ表に当てはめてください。</p>')
        i = s.find('<section id="faq"')
        if i < 0:
            i = s.find("</main>")
        s = s[:i] + p + s[i:]
        if not check:
            f.write_text(s, encoding="utf-8")
        print("  大学別の戻りリンク:", rel)


# --------------------------------------------------------------------------- #
# 9. Answer Island の補完（origin 側で新設された H2 に Island がない場合）
# --------------------------------------------------------------------------- #
ISLAND_BACKFILL = {
    "/todai-juku/": {
        "東大受験の塾を探し始めたら、最初に確認すること":
            "東大受験の塾は、記述答案の添削と週の計画を、同じ担当が見られるかを先に確かめます。",
    },
    "/specialty/sokei-juku/": {
        "早慶対策は、MARCHの併願先まで含めて計画する":
            "早慶対策は、MARCHの併願先までの日程と配点を並べ、9月までに共通の土台を固めます。",
    },
    "/specialty/kyodai/": {
        "旧帝大・難関国立は、一般と推薦の対策を並べて比べる":
            "旧帝大・難関国立は、一般選抜と推薦の両方を並べ、出願時期から逆算して塾の使い方を決めます。",
    },
    "/specialty/kankandoritsu/": {
        "関関同立は、一般対策と推薦対策を大学ごとに分けて確認する":
            "関関同立は、一般選抜と推薦を大学ごとに分け、配点と日程を並べてから塾に頼む範囲を決めます。",
    },
    "/specialty/suisen/": {
        "指定校推薦で塾を使うなら、校内選考の前から準備を始める":
            "指定校推薦は校内選考が先なので、評定と書類の準備は選考の前から始めておいてください。",
        "指定校推薦のデメリットと、辞退が難しい理由":
            "指定校推薦は、辞退が難しく併願ができない点を、出願の前に学校へ確認してください。",
        "指定校推薦の枠の調べ方と、部活・実績の扱い":
            "指定校の枠は、学校が持つ推薦枠の一覧で確認し、部活や実績の扱いは担任に確かめます。",
        "内部推薦・付属校の内部進学で、塾を使う場合の考え方":
            "内部進学は、進学後の授業についていく準備として、英語と数学を先に固めると効きます。",
        "推薦対策の参考書は、書類・小論文・面接の3つに分けて選ぶ":
            "推薦の参考書は、書類・小論文・面接の3つに分け、足りない1つだけを足してください。",
        "公的情報の確認先":
            "出願条件と選考方法の最終確認は募集要項で行い、制度は文部科学省などの公表情報で確かめます。",
    },
    "/specialty/sogogata/": {
        "総合型選抜の塾は、書類と面接の対策が必要になった段階で選ぶ":
            "総合型の塾は、書類と面接の対策が必要になった段階で、必要な範囲だけ頼むのが現実的です。",
        "総合型選抜のプレゼンテーションは、書類の流れを口頭で再現できるように準備する":
            "プレゼンは、書類に書いた学びの流れを、口頭で3分に再現できる状態まで練習します。",
        "総合型選抜のポートフォリオは、活動の記録を学びの変化で並べる":
            "ポートフォリオは、活動の量ではなく、活動を通じて何が変わったのかの順に並べます。",
        "活動報告書は、事実を学びの流れで並べる":
            "活動報告書は、事実を時系列で並べたうえで、そこから学んだことを1行ずつ添えます。",
        "評定が不問・低めでも受けられる総合型選抜の見方":
            "評定が不問の総合型は、書類と面接の比重が高いため、対策の配分を先に確認してください。",
        "公的情報の確認先":
            "制度の確認は文部科学省・大学入試センター・JASSOの公表情報を使い、最終確認は募集要項で行います。",
    },
}


def island_backfill(check: bool) -> None:
    """origin 側で追加された H2 に、40〜60字の Answer Island を補う。"""
    for rel, mapping in ISLAND_BACKFILL.items():
        f = PUBLIC / rel.strip("/") / "index.html"
        if not f.is_file():
            continue
        s = f.read_text(encoding="utf-8")
        changed = 0
        for title, text in mapping.items():
            n = len(text)
            assert 40 <= n <= 60, f"island {n}字 ({title})"
            needle = f"<h2>{title}</h2>"
            if needle not in s:
                continue
            if f'<h2>{title}</h2><p class="s58-island">' in s:
                if f'<h2>{title}</h2><p class="s58-island">{text}</p>' in s:
                    continue
                s = re.sub(
                    r'<h2>' + re.escape(title) + r'</h2><p class="s58-island">.*?</p>',
                    f'<h2>{title}</h2><p class="s58-island">{text}</p>', s, count=1)
            else:
                s = s.replace(needle, needle + f'<p class="s58-island">{text}</p>', 1)
            changed += 1
        if changed:
            print(f"  Islandを補完: {rel} ({changed}件)")
            if not check:
                f.write_text(s, encoding="utf-8")


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    print("== 1. フッター ==")
    fix_footer(args.check)
    print("== 2. 大学群ブロック ==")
    fix_group_block(args.check)
    print("== 3. 残存アンカー ==")
    fix_leftover(args.check)
    print("== 4. title/H1/説明文 ==")
    apply_head(args.check)
    print("== 4b. H2の見出し語 ==")
    rename_h2(args.check)
    sync_toc(args.check)
    print("== 5. 節の追加 ==")
    for rel, builder in [
        ("specialty/march-juku", build_march),
        ("specialty/sokei-juku", build_sokei),
        ("specialty/kyodai-juku", build_kyodai),
        ("todai-juku", build_todai),
        ("specialty/kankandoritsu-juku", build_kankandoritsu),
        ("specialty/kyutei-juku", build_kyutei),
        ("specialty/igakubu-juku", build_igakubu),
        ("specialty/chihou-kokkouritsu-juku", build_chihou),
        ("specialty/nitto-komasen", build_nitto),
    ]:
        secs, toc = builder()
        add_sections(rel, secs, toc, args.check)
    print("== 6. とりあえず塾 ==")
    build_toriaezu(args.check)
    print("== 7. 大学別の戻りリンク ==")
    link_back(args.check)
    print("== 8. 専門対策→塾の導線 ==")
    route_block(args.check)
    print("== 9. Islandの補完 ==")
    island_backfill(args.check)
    print("done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
