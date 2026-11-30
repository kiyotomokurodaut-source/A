#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第53弾: P5形態比較ピラー `/hikaku/` と C07/C08 の8本、C05/C06 の3本の共通部品。

第52弾の `s52_common`（＝`s51_common`→`s49_common`→`s48_common` の組み立て）を
そのまま使い、このクラスタ固有の「記事一覧（ハブ）」と共通の数値だけを足す。

* `/hikaku/` は個別指導・集団・オンライン・家庭教師の4形態を統括するピラー。
  既存の比較ページ（`kobetsu-vs-shudan`・`online-vs-taimen`・`yobiko-vs-kojinjuku`
  など）は残し、双方向リンクでつなぐ。
* 数値は黒田塾の公開料金（`build.py` の PRICING と同じ5プラン）と、
  文部科学省「令和5年度子供の学習費調査」の学習塾費だけを使う。
  他塾の月謝・時給・合格実績・偏差値、自治体助成金の額や要件は書かない
  （自治体制度は「公式窓口で確かめる手順」だけを扱う）。
* 記事一覧は FAQ の後・まとめの前に置き、本文の内部リンクは8〜14本に保つ。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import s52_common as S52  # noqa: E402
from s52_common import (  # noqa: F401
    checklist, tbl, td,
)

HIKAKU = "/hikaku/"
GUIDES = "/study-guides/"

# C07 形態比較・C08 費用の配下8本
HIKAKU_CHILDREN = [
    ("/hikaku/online-demerit/", "オンライン塾のデメリットと「怖い」の正解"),
    ("/hikaku/kateikyoshi-juku/", "家庭教師と塾の比較"),
    ("/hikaku/online-ryoukin/", "オンライン個別指導の料金と総額の出し方"),
    ("/hikaku/erabikata-chugakusei/", "中学生の塾の選び方"),
    ("/hikaku/taiken-jugyo/", "体験授業で聞くこと・面談の服装"),
    ("/hikaku/kobetsu-getsu-souba/", "個別指導塾の月額相場と月謝の平均"),
    ("/hikaku/yasui-online/", "安いオンライン塾と費用を抑える順番"),
    ("/hikaku/joseikin/", "塾の助成金と兄弟割引の調べ方"),
    # 第56弾で追加（スタディコーチ・塾選などの比較メディアに対抗する比較軸）
    ("/hikaku/coach-vs-kobetsu/", "学習コーチング塾と塾長直接指導の個別塾の選び方"),
]

# すでにある比較・費用のページ（残して、ピラーから文脈リンクでつなぐ）
HIKAKU_EXISTING = [
    ("/study-guides/kobetsu-vs-shudan/", "個別指導と集団塾の違い（向き不向き）"),
    ("/study-guides/online-vs-taimen/", "塾のオンラインと対面の比較（6つの軸）"),
    ("/study-guides/yobiko-vs-kojinjuku/", "大手予備校と個人塾の違い"),
    ("/study-guides/choosing-a-juku/", "塾の選び方（4形態の比較）"),
    ("/study-guides/coaching-vs-private-tutoring/", "コーチングと個別指導の違い"),
    ("/study-guides/online-tutoring-vs-agency/", "オンライン個別指導と派遣会社の違い"),
    ("/study-guides/suisen-juku-hikaku/", "推薦対策で塾を比べる"),
]

# --- 共通の数値（黒田塾の公開料金。build.py の PRICING と同じ） -----------------
PLANS = [
    # (プラン, 月額, 月の回数, 1回あたり, 12か月, 年間一括＝10か月分, 単位)
    ("面談のみ", "24,000円", 4, "6,000円", "288,000円", "240,000円", "面談30分"),
    ("授業のみ（週1回）", "30,000円", 4, "7,500円", "360,000円", "300,000円", "授業90分"),
    ("面談＋授業（週1回）", "54,990円", 4, "13,750円", "659,880円", "549,900円", "授業90分＋面談30分"),
    ("面談＋授業（週2回）", "79,990円", 8, "10,000円", "959,880円", "799,900円", "授業90分＋面談30分"),
    ("面談＋授業（週3回）", "104,990円", 12, "8,750円", "1,259,880円", "1,049,900円", "授業90分＋面談30分"),
]

# --- 文部科学省「令和5年度子供の学習費調査」の学習塾費（年額・1人あたり） ------
MEXT_URL = ("https://www.mext.go.jp/b_menu/toukei/chousa03/gakushuuhi/kekka/"
            "k_detail/mext_00002.html")
MEXT_NOTE = (
    "文部科学省「令和5年度子供の学習費調査」の学習塾費（年額・1人あたり）。"
    "学校外活動費のうち、学習塾・予備校などに支払った授業料や教材費の合計で、"
    "支出しなかった家庭（0円）も平均に含みます。"
)
MEXT_ROWS = [
    ("公立小学校", "75,194円", "第6学年 145,161円", "約193,000円"),
    ("公立中学校", "230,385円", "1年133,647円／2年213,759円／3年341,220円", "約349,000円"),
    ("公立高校（全日制）", "147,140円", "—", "約381,000円"),
]


def mext_table(caption: str = "学習塾費の年額（1人あたり）") -> str:
    return tbl(caption,
               ["学校種", "学習塾費（年額）", "学年別", "支出した家庭の平均"],
               [20, 20, 36, 24],
               [[td(a, True), td(b, True), c, d] for a, b, c, d in MEXT_ROWS])


def plan_table(caption: str = "黒田塾の5プラン（税込・月4セット）の換算") -> str:
    return tbl(caption,
               ["プラン", "月額", "1回あたり", "12か月", "年間一括（10か月分）"],
               [30, 15, 15, 20, 20],
               [[td(a), td(b, True), td(c, True), td(d, True), td(e, True)]
                for a, b, _n, c, d, e, _u in PLANS])


def hikaku_index_block() -> str:
    """比較ピラーの記事一覧。FAQの後・まとめの前に差し込む。"""
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in HIKAKU_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in HIKAKU_EXISTING)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>塾の形態比較・費用の記事一覧</h2>"
        "<p>このページは4形態の全体像です。決めたいことが1つに絞れている場合は、"
        "該当する記事から読んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>あわせて読みたい（既存の比較ページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>個別指導と集団の違い、オンラインと対面の比較、予備校と個人塾の違いは"
        "既存の学習ガイドで詳しく扱っています。このピラーは「4形態をどんな順番で"
        "絞るか」と「費用の作り方」を担当します。</p>"
        "</section>")


def guides_note() -> str:
    return (
        '<!-- s53:guides-note:start -->'
        '<p class="s49-guides-note">塾の形態選びと費用の読み方は'
        '<a href="/hikaku/">塾の形態比較</a>に、'
        "成績が上がらない・伸びないの切り分けは"
        '<a href="/study-guides/chuugakusei-juku-seiseki/">中学生の成績</a>・'
        '<a href="/study-guides/juku-ittemo-nobinai/">塾に行っても上がらない</a>の'
        "2本にまとめています。</p><!-- s53:guides-note:end -->")
