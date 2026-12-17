#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d122（2026-12-08）: 「塾 オンライン」「オンライン塾」で受け皿になるページを、学年をまたいで作り直す。

    python3 tools/d122_online_juku.py           # 適用（何度実行しても同じ結果）
    python3 tools/d122_online_juku.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

根拠（2026-12-08 確認）:
- Yahoo!検索（ログアウト）で「塾 オンライン」の1〜2ページ目は、大手塾の公式ページと比較サイトだけ。
  関連語は「中学」「中学受験」「中学生」で、小中学生向けの検索が中心。
- 受け皿の /online-tutoring/ は、題名・説明文・H1が大学受験に寄っていた（定義節は r169 が同日に追加済みなので重ねない）。
- 全ページのフッターから /online-tutoring/ へのリンク文言は「オンライン受講」で、何のページか伝わらなかった。
- 学年別のオンライン案内（中学受験・高校受験・大学受験・補習）や関連ガイドから、全体像へ戻る文脈リンクがなかった。
数値は料金ページ・既存ページにあるものだけを使う。順位の約束はしない。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-08"
D.TODAY_JA = "2026年12月8日"

HUB = "online-tutoring"
# 第80弾（2026-12-17）: 第79弾の勝負ページ組み直しで題名が現行の文面になったため、生成元も揃える。
HUB_TITLE = "オンライン塾の選び方と料金｜東大卒が全回担当・全国対応｜黒田塾"
HUB_DESC = ("オンライン塾の選び方と料金。中学受験から大学受験・補習まで、東大文科二類入学・教育学部卒の塾長が全回担当します。指導実績50人以上、月額24,000円〜（税込）、45分の無料相談はオンラインで。")
HUB_H1 = "東大卒講師のオンライン塾（個別指導・家庭教師）。小中高の授業と自習を一つの計画に。"

TOC_ANCHOR = '<nav aria-label="このページの目次" class="r7-toc">'

BLOCK_A = """<!-- d122:hub --><section id="d122-hub"><h2>小学生から高校生まで｜オンライン塾で受けられる指導を学年・目的別に</h2>
<p>黒田塾のオンライン塾は、大学受験だけでなく、小学生の中学受験、中学生の高校受験、学校の補習にも対応しています。学年と目的ごとに、扱う内容と詳しい案内をまとめました。</p>
<div class="table-wrap"><div class="table-scroll"><table class="guide-table"><thead><tr><th scope="col">学年・目的</th><th scope="col">黒田塾で扱うこと</th><th scope="col">詳しい案内</th></tr></thead><tbody>
<tr><td>小学生（中学受験）</td><td>塾の宿題と復習の優先順位、算数・国語・理科・社会の解き直し</td><td><a href="/chugaku-juken/online/">中学受験のオンライン塾</a></td></tr>
<tr><td>小学生〜高校生（学校の補習）</td><td>学校の授業の復習、定期テストに向けた苦手単元の立て直し</td><td><a href="/hoshu/">補習のオンライン個別指導</a></td></tr>
<tr><td>中学生（高校受験）</td><td>5教科の演習と、内申・当日点を見た週の計画（理科は全範囲）</td><td><a href="/koko-juken/online/">高校受験をオンラインで進める</a></td></tr>
<tr><td>高校生・浪人生（大学受験）</td><td>英語・国語・社会・文系数学・小論文、理科は基礎科目まで</td><td><a href="/daigaku-juken/online/">大学受験のオンライン塾</a></td></tr>
<tr><td>不登校・発達の特性がある子</td><td>通話が難しい時期はテキストだけで進める学習支援</td><td><a href="/futoko/">不登校の子の個別指導</a>・<a href="/hattatsu/">発達障害の学習支援</a></td></tr>
</tbody></table></div></div>
<p>どの学年でも、授業・学習計画・添削は塾長の黒田清友（東京大学教育学部卒）が担当し、別の講師に替わることはありません。</p>
</section><!-- /d122:hub -->
"""


TOC_ITEMS = '<li><a href="#d122-hub">小学生から高校生まで｜学年・目的別の指導</a></li>'

# 学年別のオンライン案内・関連ガイドから、全体像（ハブ）へ戻る文脈リンク
BACK_PAGES = [
    "chugaku-juken/online", "koko-juken/online", "daigaku-juken/online", "hoshu",
    "study-guides/online-juku-demerit", "study-guides/online-tutoring-fees",
    "study-guides/online-vs-taimen", "study-guides/koukou-juken-online-juku",
    "study-guides/juku-ikenai-online", "study-guides/chihou-online-strategy",
    "study-guides/online-tutoring-vs-agency",
]
BACK_MARK = "<!-- d122:back -->"
BACK_BLOCK = (f'{BACK_MARK}<p class="d122-back">小学生から高校生まで、学年をまたいだ'
              '<a href="/online-tutoring/">オンライン塾（黒田塾）の全体像</a>'
              '（対象・料金・選び方）は、ひとつのページにまとめています。</p><!-- /d122:back -->\n')
CRO_ANCHOR = "<!-- r27:cro-mid:start -->"

OLD_FOOT = '<a href="/online-tutoring/">オンライン受講</a>'
NEW_FOOT = '<a href="/online-tutoring/">オンライン塾（個別指導）</a>'
FOOT_GENERATORS = ["generate_region_pages_r24.py", "s48_nantonaku_c.py",
                   "r74_kanazawa_aitraining_r44.py", "s64_pages.py"]


def fix_hub(w: D.W) -> None:
    assert 12 <= len(HUB_TITLE) <= 40, len(HUB_TITLE)
    assert 60 <= len(HUB_DESC) <= 130, len(HUB_DESC)
    f = D.page(HUB)
    raw = w.read(f)
    new = raw
    old_t = D.title_of(new)
    if old_t != HUB_TITLE:
        new = D.replace_title(new, old_t, HUB_TITLE)
    old_d = D.desc_of(new)
    if old_d and old_d != HUB_DESC:
        new = new.replace(old_d, HUB_DESC)
    new = re.sub(r"<h1>[^<]*</h1>", f"<h1>{HUB_H1}</h1>", new, count=1)
    if "<!-- d122:hub -->" in new:
        new = re.sub(r"<!-- d122:hub -->.*?<!-- /d122:hub -->\n", lambda m: BLOCK_A, new, flags=re.S)
    else:
        j = new.find('id="online-juku-toha"')
        if j >= 0:
            i = new.find("</section>", j) + len("</section>")
        elif new.count(TOC_ANCHOR) == 1:
            i = new.find("</nav>", new.find(TOC_ANCHOR)) + len("</nav>")
        else:
            i = -1
        if i > 0:
            new = new[:i] + "\n" + BLOCK_A + new[i:]
    if 'href="#d122-hub"' not in new and new.count(TOC_ANCHOR) == 1:
        toc = new.find(TOC_ANCHOR)
        k = new.find("</li>", new.find('href="#online-juku-toha"', toc)) + len("</li>") \
            if new.find('href="#online-juku-toha"', toc) > 0 else new.find("<ul>", toc) + len("<ul>")
        new = new[:k] + TOC_ITEMS + new[k:]
    if new != raw:
        w.put(f, D.bump(new), "オンライン塾のハブ")


def fix_back(w: D.W) -> None:
    for rel in BACK_PAGES:
        f = D.page(rel)
        if not f.exists():
            print(f"  （ページなし）{rel}")
            continue
        raw = w.read(f)
        if BACK_MARK in raw:
            new = re.sub(r"<!-- d122:back -->.*?<!-- /d122:back -->\n", lambda m: BACK_BLOCK, raw, flags=re.S)
        elif raw.count(CRO_ANCHOR) == 1:
            new = raw.replace(CRO_ANCHOR, BACK_BLOCK + CRO_ANCHOR, 1)
        else:
            print(f"  （差し込み位置なし）{rel}")
            continue
        if new != raw:
            w.put(f, new, "ハブへの文脈リンク")  # 導線だけなので更新日は動かさない


def fix_footer(w: D.W) -> None:
    for f in sorted(PUBLIC.rglob("*.html")):
        raw = w.read(f)
        if OLD_FOOT in raw:
            w.put(f, raw.replace(OLD_FOOT, NEW_FOOT), "フッターの文言")
    for name in FOOT_GENERATORS:
        f = ROOT / "tools" / name
        if f.exists():
            raw = w.read(f)
            if OLD_FOOT in raw:
                w.put(f, raw.replace(OLD_FOOT, NEW_FOOT), "フッターの文言（生成元）")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    w = D.W(a.check)
    for step in (fix_hub, fix_back, fix_footer):
        step(w)
        if not a.check:
            for p, s in w.changed.items():
                p.write_text(s, encoding="utf-8")
            w.changed.clear()
    print(f"d122 online-juku: {'未適用 ' + str(len(w.changed)) + '件' if a.check else '完了'}")
    return 1 if a.check and w.changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
