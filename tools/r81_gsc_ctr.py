#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r81: GSC 28日（〜2026-11-29）で表示が多くCTRが低いページのタイトル・説明文を検索語に合わせて直す。
新しい数値・実績は書かない（本文に既にある内容だけを要約する）。"""
import pathlib, re, sys
PUB = pathlib.Path(__file__).resolve().parents[1] / "public"

T = {  # path: (new_title, new_desc or None)
 "study-guides/todai-english-time-allocation/index.html": (None,
  "東大英語120分の時間配分を、試験開始からの経過時刻つきの配分表で示します。リスニング30分の枠を先に確保し、英作文15分・要約12分・和訳10分・長文18分・見直し5分の例と、自分の演習記録で直す手順まで解説。"),
 "study-guides/todai-listening/index.html": ("東大リスニングは何分から？時間と対策・聞こえない原因4つ｜黒田塾",
  "東大英語のリスニングは約30分。2026年度は大学の通知で14時45分頃〜15時15分頃と案内されています。時間帯の確認、先読みとメモの型、「聞こえない」原因4種類の直し方と復習手順を解説。"),
 "study-guides/kijutsu-kakenai/index.html": ("記述問題のコツ｜書けない原因3つと答案の作り方｜黒田塾",
  "記述問題が書けないのは、根拠の拾い方・構成・表現の3段階のどこかで止まっているからです。設問の言葉から本文に戻る手順、要素を並べてから書く構成、添削と書き直しの進め方を国語・英語・小論文共通で解説。"),
 "study-guides/winter-chugakusei/index.html": ("冬休みの勉強法【中学生】中1・中2・中3の優先順位｜黒田塾",
  "中学生の冬休みは、中1・中2は苦手単元の固め直し、中3は入試形式の演習と解き直しに絞るのが基本です。宿題の進め方、始める時刻を固定するリズムの作り方、保護者と決めることまで学年別に整理します。"),
 "study-guides/sekaishi-yoko/index.html": ("世界史の横のつながりの覚え方｜同時代の比べ方と年表｜黒田塾", None),
 "study-guides/math-vector/index.html": ("ベクトルが苦手・わからない原因と克服法｜図と式の対応｜黒田塾",
  "ベクトルが苦手な原因は、図と式がつながっていないことです。成分表示と図形の対応、内積の意味（なす角・垂直・平行）、位置ベクトルと係数の条件の読み方を、文系数学・共通テスト向けに図と式を行き来する手順で解説。"),
 "study-guides/parents-mock-exam-bad-result/index.html": ("模試の結果が悪いとき親がすべきこと・NGな声かけ｜黒田塾", None),
 "study-guides/kyotsu-english-time/index.html": ("共通テスト英語の時間配分｜80分で時間が足りない原因｜黒田塾", None),
}

def esc(s):  # JSON-LD は生の日本語、HTML属性は & だけ注意
    return s

for rel,(nt,nd) in T.items():
    p = PUB/rel; t = p.read_text(encoding="utf-8")
    ot = re.search(r"<title>([^<]*)</title>", t).group(1)
    od = re.search(r'<meta content="([^"]*)" name="description"', t).group(1)
    n = t
    if nt:
        assert 12 <= len(nt) <= 40, (rel, len(nt))
        n = n.replace(ot, nt)
    if nd:
        assert 60 <= len(nd) <= 130, (rel, len(nd))
        n = n.replace(od, nd)
    if n == t:
        print("skip (already)", rel); continue
    p.write_text(n, encoding="utf-8")
    print("ok", rel, len(nt or ot), len(nd or od))

# 東大リスニング：「何分から何分まで」に冒頭で答える節（出典は時間配分ページと同じ大学通知）
p = PUB/"study-guides/todai-listening/index.html"; t = p.read_text(encoding="utf-8")
if "r81-listening-time" not in t:
    block = ('<section id="r81-listening-time"><h2>東大リスニングは何分から何分まで？</h2>'
     '<p>東大英語（試験時間120分）のリスニングは約30分間で、筆記の途中に放送されます。2026年度は、大学の学内向け通知で英語聞き取り試験の時間帯が14時45分頃〜15時15分頃と案内されています（'
     '<a href="https://www.s.u-tokyo.ac.jp/ja/current/info/10663/" rel="noopener" target="_blank">東京大学理学部の2026年度前期日程試験に関する通知</a>）。受験年度の実施要領や当日の案内が異なる場合はそちらを優先してください。</p>'
     '<p>放送の時間帯は自分で動かせないので、筆記の配分はこの30分を先に引いてから決めます。黒田塾の練習では開始後45〜75分をリスニング枠として置き、その前の5分を先読みの準備に使います。大問ごとの区切りは'
     '<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分【配分表】</a>にまとめています。</p></section>')
    anchor = '</ul></div><section><h2>4つに分類する</h2>'
    assert t.count(anchor) == 1
    t = t.replace(anchor, '</ul></div>' + block + '<section><h2>4つに分類する</h2>', 1)
    p.write_text(t, encoding="utf-8"); print("ok listening section")

# 内部リンク：トップの学習ガイド欄に、表示が多い3ガイドを追加
p = PUB/"index.html"; t = p.read_text(encoding="utf-8")
if "/study-guides/winter-chugakusei/" not in t:
    a = '<a href="/study-guides/parents-university-exam/"><span>保護者</span>家庭で学習を支えるための相談<span aria-hidden="true">↗</span></a></nav>'
    assert t.count(a) == 1
    add = ('<a href="/study-guides/winter-chugakusei/"><span>冬休み</span>中学生の冬休みの勉強法（学年別）<span aria-hidden="true">↗</span></a>'
           '<a href="/study-guides/todai-english-time-allocation/"><span>東大英語</span>120分の時間配分表<span aria-hidden="true">↗</span></a>'
           '<a href="/study-guides/kijutsu-kakenai/"><span>記述</span>記述問題が書けない原因と答案の作り方<span aria-hidden="true">↗</span></a>')
    t = t.replace(a, a[:-len('</nav>')] + add + '</nav>', 1)
    p.write_text(t, encoding="utf-8"); print("ok home links")

# 内部リンク：補習ページから冬休みの学年別ガイドへ
p = PUB/"hoshu/index.html"; t = p.read_text(encoding="utf-8")
if "r81-hoshu-winter" not in t:
    assert t.count("</main>") == 1
    block = ('<section class="section wrap" id="r81-hoshu-winter"><h2>冬休みに、学校の内容の遅れを取り戻すには</h2>'
     '<p>冬休みは、2学期に分からないまま進んだ単元を固め直すのに向いた時期です。学年ごとの優先順位と計画の立て方は、次のガイドにまとめています。</p>'
     '<ul><li><a href="/study-guides/winter-chugakusei/">冬休みの勉強法【中学生】中1・中2・中3の優先順位</a></li>'
     '<li><a href="/study-guides/winter-kou1/">高1の冬休みの勉強法｜基礎固めと習慣づくり</a></li>'
     '<li><a href="/study-guides/winter-break-study-plan/">冬休みの勉強計画の立て方（高2・高3）</a></li></ul></section>')
    t = t.replace("</main>", block + "</main>", 1)
    p.write_text(t, encoding="utf-8"); print("ok hoshu links")
