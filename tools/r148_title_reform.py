#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r148（2026-12-07）: 大学系ハブページの題名を「○○に強い黒田塾」型へ改修し、
汎用クエリ（塾 オンライン／大学受験 塾 オンライン等）の受けページを強化する。

    python3 tools/r148_title_reform.py           # 適用（何度実行しても同じ結果）
    python3 tools/r148_title_reform.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

根拠（本人指示 2026-12-07）:
- 「march 塾」などで上位に出てきたが、検索結果の見出しが記事の見出しのようになっている。
  「MARCHに強い黒田塾｜MARCH合格実績多数」のように、塾名と強みが先に来る見出しにする。
  早慶・東大・京大・地方大も同様に。
- 「塾 オンライン」など、まだ上位に出ない汎用クエリも上位表示されるよう改造する。

実績表記の範囲（捏造禁止ルール）:
- 「合格実績多数」と書くのは本人の確認済み事実の範囲のみ: MARCH・東大・慶應。
- それ以外の大学・大学群は「○○に強い黒田塾｜○○受験の個別指導・対策」型にし、実績は書かない。

汎用クエリの受けページ（query-universe / target-keywords の割当どおり）:
- 主担当は /online-tutoring/（大学受験 塾 オンライン、塾 オンライン 全国、
  オンライン 個別指導塾 おすすめ、大学受験 塾 オンライン おすすめ 等）。
- /juku/ は「大学受験 塾 おすすめ・選び方」担当として差別化し、desc の微調整のみ。
- /daigaku-juken/ は学習設計ハブとして、タイトルにオンラインを含めつつ設計軸で差別化。
- トップと /daigaku-juken/ から /online-tutoring/ への内部リンクを補う。

公開はしない（未公開キュー。本人の指示でチャット側がまとめて公開する）。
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

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-07"
D.TODAY_JA = "2026年12月7日"

# ---------------------------------------------------------------------------
# 作業1: 大学・大学群ハブページの題名
# ---------------------------------------------------------------------------
# 実績可（MARCH・東大・慶應のみ「合格実績多数」）
TITLES_JISSEKI: dict[str, str] = {
    "todai-juku": "東大に強い黒田塾｜東大合格実績多数の個別指導",
    "specialty/march-juku": "MARCHに強い黒田塾｜MARCH合格実績多数の個別指導",
    "specialty/keio": "慶應に強い黒田塾｜慶應合格実績多数の個別指導",
}

# 実績なし型（京大・早稲田単独・地方大・各校・大学群）
TITLES: dict[str, str] = {
    "specialty/march": "MARCHに強い黒田塾｜5大学の専門対策と個別指導",
    "specialty/sokei-juku": "早慶に強い黒田塾｜早慶受験の個別指導・対策",
    "specialty/waseda": "早稲田大学に強い黒田塾｜早稲田受験の個別指導",
    "specialty/kyodai-juku": "京大に強い黒田塾｜京都大学受験の個別指導・対策",
    "specialty/kyodai": "京都大学に強い黒田塾｜京大の記述・配点の専門対策",
    "specialty/kyutei-juku": "旧帝大に強い黒田塾｜旧帝大受験の個別指導・対策",
    "specialty/kyutei": "旧帝大対策の塾｜7大学の二次試験・配点の違いと確認手順｜黒田塾",
    "specialty/hokudai": "北大に強い黒田塾｜北海道大学受験の個別指導・対策",
    "specialty/tohoku-dai": "東北大学に強い黒田塾｜東北大受験の個別指導・対策",
    "specialty/nagoya": "名古屋大学に強い黒田塾｜名大受験の個別指導・対策",
    "specialty/osaka": "大阪大学に強い黒田塾｜阪大受験の個別指導・対策",
    "specialty/kyushu-dai": "九州大学に強い黒田塾｜九大受験の個別指導・対策",
    "specialty/hitotsubashi": "一橋大学に強い黒田塾｜一橋受験の個別指導・対策",
    "specialty/tsukuba": "筑波大学に強い黒田塾｜筑波大受験の個別指導・対策",
    "specialty/kobe": "神戸大学に強い黒田塾｜神戸大受験の個別指導・対策",
    "specialty/hiroshima-daigaku": "広島大学に強い黒田塾｜広大受験の個別指導・対策",
    "specialty/okayama-daigaku": "岡山大学に強い黒田塾｜岡大受験の個別指導・対策",
    "specialty/kanazawa-daigaku": "金沢大学に強い黒田塾｜金大受験の個別指導・対策",
    "specialty/chiba": "千葉大学に強い黒田塾｜千葉大受験の個別指導・対策",
    "specialty/yokohama-kokuritsu": "横浜国立大学に強い黒田塾｜横国受験の個別指導",
    "specialty/tokyo-toritsu": "東京都立大学に強い黒田塾｜都立大受験の個別指導",
    "specialty/tokyo-kagaku": "東京科学大学に強い黒田塾｜科学大受験の個別指導",
    "specialty/tokyo-gaigo": "東京外国語大学に強い黒田塾｜外大受験の個別指導",
    "specialty/tokyo-gakugei": "東京学芸大学に強い黒田塾｜学芸大受験の個別指導",
    "specialty/tokyo-rika": "東京理科大学に強い黒田塾｜理科大受験の個別指導",
    "specialty/ochanomizu": "お茶の水女子大学に強い黒田塾｜お茶大の個別指導",
    "specialty/tsuda": "津田塾大学に強い黒田塾｜津田塾受験の個別指導",
    "specialty/tokyo-joshi": "東京女子大学に強い黒田塾｜東女受験の個別指導",
    "specialty/nihon-joshi": "日本女子大学に強い黒田塾｜本女受験の個別指導",
    "specialty/sophia": "上智大学に強い黒田塾｜上智受験の個別指導・対策",
    "specialty/kankandoritsu-juku": "関関同立に強い黒田塾｜関関同立受験の個別指導",
    "specialty/kankandoritsu": "関関同立に強い黒田塾｜4大学の専門対策と個別指導",
    "specialty/doshisha": "同志社大学に強い黒田塾｜同志社受験の個別指導",
    "specialty/ritsumeikan": "立命館大学に強い黒田塾｜立命館受験の個別指導",
    "specialty/kwansei-gakuin": "関西学院大学に強い黒田塾｜関学受験の個別指導",
    "specialty/kansai": "関西大学に強い黒田塾｜関大受験の個別指導・対策",
    "specialty/meiji": "明治大学に強い黒田塾｜明治受験の個別指導・対策",
    "specialty/aoyama-gakuin": "青山学院大学に強い黒田塾｜青学受験の個別指導",
    "specialty/rikkyo": "立教大学に強い黒田塾｜立教受験の個別指導・対策",
    "specialty/chuo": "中央大学に強い黒田塾｜中央受験の個別指導・対策",
    "specialty/hosei": "法政大学に強い黒田塾｜法政受験の個別指導・対策",
    "specialty/seisei-meigaku": "成成明学に強い黒田塾｜成成明学受験の個別指導",
    "specialty/nitto-komasen": "日東駒専の塾｜おすすめの選び方と比較する5つの基準｜黒田塾",
    "specialty/nihon": "日本大学に強い黒田塾｜日大受験の個別指導・対策",
    "specialty/toyo": "東洋大学に強い黒田塾｜東洋受験の個別指導・対策",
    "specialty/komazawa": "駒澤大学に強い黒田塾｜駒澤受験の個別指導・対策",
    "specialty/senshu": "専修大学に強い黒田塾｜専修受験の個別指導・対策",
    "specialty/dokkyo": "獨協大学に強い黒田塾｜獨協受験の個別指導・対策",
    "specialty/gakushuin": "学習院大学に強い黒田塾｜学習院受験の個別指導",
    "specialty/seikei": "成蹊大学に強い黒田塾｜成蹊受験の個別指導・対策",
    "specialty/seijo": "成城大学に強い黒田塾｜成城受験の個別指導・対策",
    "specialty/meiji-gakuin": "明治学院大学に強い黒田塾｜明学受験の個別指導",
    "specialty/icu": "ICU対策の塾｜英語と小論文を軸にした個別指導｜黒田塾",
    "specialty/daitoa-teikoku": "大東亜帝国に強い黒田塾｜大東亜帝国受験の個別指導",
    "specialty/sankinkoryu": "産近甲龍に強い黒田塾｜産近甲龍受験の個別指導",
    "specialty/kokkouritsu": "国公立大学に強い黒田塾｜国公立受験の個別指導",
    "specialty/chihou-kokkouritsu-juku": "地方国公立に強い黒田塾｜地元国公立の個別指導",
    "specialty/igakubu-juku": "医学部に強い黒田塾｜医学部受験の個別指導・対策",
}

# ---------------------------------------------------------------------------
# 作業1+2: meta description（冒頭を塾訴求「○○対策なら黒田塾」に寄せる）
# ---------------------------------------------------------------------------
DESCS: dict[str, str] = {
    "todai-juku": "東大対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、科目の時間配分・過去問の回し方・答案添削を一貫して設計します。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/march-juku": "MARCH対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、5大学の形式差と志望学部の配点に合わせて頼む範囲を1つに絞り、計画と答案添削を進めます。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/march": "MARCH対策なら黒田塾。明治・青山学院・立教・中央・法政は大学・学部ごとに出題傾向が異なります。東大卒の代表が全回担当するオンライン個別指導で、併願設計から過去問対策まで専門対策を行います。入塾金なし・費用は月額のみ。",
    "specialty/keio": "慶應対策なら黒田塾。慶應義塾大学の小論文と答案添削をオンライン個別指導で行います。文学部・法学部の小論文は100点、SFCは200点と比重が大きいため、学部別の配点と科目から計画を組みます。入塾金なし・費用は月額のみ。",
    "specialty/sokei-juku": "早慶対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、早稲田・慶應の学部と方式ごとの違いに合わせて計画と答案添削を設計します。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/waseda": "早稲田対策なら黒田塾。学部ごとに入試科目も出題傾向も大きく異なる早稲田大学に合わせ、東大卒講師が全回担当するオンライン個別指導で、過去問の使い方から学習計画まで一貫して設計します。入塾金なし・費用は月額のみ。",
    "specialty/kyodai-juku": "京大対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、前期日程の配点と記述答案の添削を軸に計画を設計します。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/kyodai": "京都大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、学部別の配点と記述答案の直し方、阪大・神戸大・関関同立との併願設計まで専門対策を行います。入塾金なし・費用は月額のみ。",
    "specialty/kyutei-juku": "旧帝大対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、共通テストと二次試験の配分を大学ごとに設計し、記述答案の添削を中心に進めます。地方在住でも同じ条件で受講できます。",
    "specialty/kyutei": "旧帝大対策なら黒田塾。北海道・東北・東京・名古屋・京都・大阪・九州の7大学について、共通テストと二次試験の配分の見方と記述答案の作り方を、東大卒の代表が全回担当するオンライン個別指導で対策します。",
    "specialty/hokudai": "北海道大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、2027年度の総合入試と学部別入試の配点に合わせた計画と記述添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/tohoku-dai": "東北大学対策なら黒田塾。共通テストと個別試験の配分、文系科目の記述答案の添削、併願の組み方までを、東大教育学部卒の代表が一人で担当するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/nagoya": "名古屋大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、2027年度の文系5学部の配点と2次の記述に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/osaka": "大阪大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、2027年度の文系5学部の配点と共通テスト比率に合わせた計画と記述添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/kyushu-dai": "九州大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、共通テストと個別試験の配分から文系科目の記述答案の添削、併願の組み方までを一人で担当します。入塾金なし・費用は月額のみ。",
    "specialty/hitotsubashi": "一橋大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、2027年度の学部別配点表と第2次試験の記述に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/tsukuba": "筑波大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、総合選抜と学類・専門学群選抜の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/kobe": "神戸大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、2027年度の共通テストと2次の配点、経済・経営の選抜方式に合わせた計画と記述添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/hiroshima-daigaku": "広島大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、12学部の前期・後期の配点と共通テストの比率に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/okayama-daigaku": "岡山大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、10学部の前期日程の配点と共通テスト・個別テストの比率に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/kanazawa-daigaku": "金沢大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、4学域20学類ごとに異なる前期日程の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/chiba": "千葉大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、11学部の前期・後期の配点と2次科目に合わせ、答案の見直しと学習計画を設計します。入塾金なし・費用は月額のみ。",
    "specialty/yokohama-kokuritsu": "横浜国立大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、教育・経済・経営・理工・都市科学の配点に合わせた計画と答案添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/tokyo-toritsu": "東京都立大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、7学部17学科の前期・後期の配点と共通テスト・2次の比率に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/tokyo-kagaku": "東京科学大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、理工学系と医歯学系それぞれの配点と日程に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/tokyo-gaigo": "東京外国語大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、前期日程の共通テストと個別テストの配点に合わせ、答案の見直しと計画を設計します。入塾金なし・費用は月額のみ。",
    "specialty/tokyo-gakugei": "東京学芸大学対策なら黒田塾。専攻・方式ごとの募集要項の確認から、文系科目と学習計画、小論文・面接の準備までを、東大卒講師が一人で担当するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/tokyo-rika": "東京理科大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、A方式・B方式・S方式と学科別の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/ochanomizu": "お茶の水女子大学対策なら黒田塾。学部・方式ごとの募集要項の確認から、文系科目と学習計画で合計点を設計する進め方までを、東大卒講師が担当するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/tsuda": "津田塾大学対策なら黒田塾。学科・方式ごとに科目と形式を確認し、英語を深めながら目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/tokyo-joshi": "東京女子大学対策なら黒田塾。専攻・方式ごとに科目と形式を確認し、英語と国語を軸に目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/nihon-joshi": "日本女子大学対策なら黒田塾。学部・方式ごとに科目と形式を確認し、基礎を固めて目標点を科目ごとに配分する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/sophia": "上智大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、TEAPスコア利用・学部学科試験と共通テストの併用など方式と学科別の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/kankandoritsu-juku": "関関同立対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、関大・関学・同志社・立命館の配点と日程に合わせて計画と答案添削を設計します。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/kankandoritsu": "関関同立対策なら黒田塾。同志社・立命館・関西学院・関西大学は、配点も日程も英語の条件も大学ごとに大きく異なります。4大学の配点と日程を並べて第一志望から逆算し、東大卒の代表が個別指導で専門対策を行います。",
    "specialty/doshisha": "同志社大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、全学部日程と学部個別日程の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/ritsumeikan": "立命館大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、全学統一方式と学部個別配点の違いに合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/kwansei-gakuin": "関西学院大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、全学部日程・学部個別日程・英数日程の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/kansai": "関西大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、全学日程と英語外部試験利用方式の違いに合わせた計画と添削を行います。入塾金なし・費用は月額のみ。45分の無料相談あり。",
    "specialty/meiji": "明治大学対策なら黒田塾。学部ごとに異なる出題と配点を確認し、英語を軸に科目ごとの目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/aoyama-gakuin": "青山学院大学対策なら黒田塾。学部と入試方式ごとに異なる科目と形式を確認し、合計点から科目配分を設計する計画を、東大卒講師が答案の確認から個別に指導するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/rikkyo": "立教大学対策なら黒田塾。学部と入試方式ごとに異なる科目と形式を確認し、英語を軸に合計点から科目配分を設計する計画を、東大卒講師が答案の確認から個別に指導するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/chuo": "中央大学対策なら黒田塾。学部ごとに異なる出題と配点を確認し、科目ごとの目標点を合計点から逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/hosei": "法政大学対策なら黒田塾。学部と入試方式ごとに異なる出題と配点を確認し、科目ごとの目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/seisei-meigaku": "成成明学対策なら黒田塾。成蹊大学・成城大学・明治学院大学は標準問題の精度と大学ごとの形式対応が鍵です。MARCHとの併願設計も含め、東大卒講師が全回担当するオンライン個別指導で計画と答案確認を行います。",
    "specialty/nitto-komasen": "日東駒専対策なら黒田塾。日本大学・東洋大学・駒澤大学・専修大学は基礎〜標準問題を落とさない精度が合否を分けます。東大卒講師が全回担当するオンライン個別指導で、知識の穴を潰す計画と演習を設計します。",
    "specialty/nihon": "日本大学対策なら黒田塾。学部ごとに大きく異なる科目と形式を確認し、基礎の穴を埋めながら目標点を科目ごとに配分する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。",
    "specialty/toyo": "東洋大学対策なら黒田塾。複数ある入試方式の中から合う方式を選び、英語を軸に科目ごとの目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。",
    "specialty/komazawa": "駒澤大学対策なら黒田塾。基礎の穴を答案から洗い出し、学部・方式の形式に合わせて演習を積む計画を、東大卒講師が答案の確認から科目配分・併願計画まで個別に設計するオンライン個別指導です。",
    "specialty/senshu": "専修大学対策なら黒田塾。入試方式と科目を確認し、得点源になる科目から先に固めて合計点を積み上げる計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。",
    "specialty/dokkyo": "獨協大学対策なら黒田塾。外国語学部・国際教養学部・経済学部・法学部の形式確認から、英語を軸にした科目配分の設計と答案確認までを、東大卒講師がオンラインで直接担当する個別指導です。",
    "specialty/gakushuin": "学習院大学対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン個別指導で、コア試験・プラス試験・共通テスト利用の3方式と学科別の配点に合わせた計画と添削を行います。入塾金なし・費用は月額のみ。",
    "specialty/seikei": "成蹊大学対策なら黒田塾。学部・方式ごとに異なる科目と形式を確認し、基礎を固めて英語を軸に目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。",
    "specialty/seijo": "成城大学対策なら黒田塾。文芸・経済・法・社会イノベーションの各学部で異なる科目と形式を確認し、国語と英語を軸に目標点を設計する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。",
    "specialty/meiji-gakuin": "明治学院大学対策なら黒田塾。学部・方式ごとに科目と形式を確認し、英語を軸に目標点を逆算する計画を、東大卒講師が答案の確認から併願まで個別に設計するオンライン個別指導です。入塾金なし・費用は月額のみ。",
    "specialty/icu": "ICU対策なら黒田塾。国際基督教大学を目指す受験生向けに、募集要項の確認から英語の運用力と小論文・面接につながる思考の整理、学習計画までを、東大卒講師が一人で担当するオンライン個別指導です。",
    "specialty/daitoa-teikoku": "大東亜帝国対策なら黒田塾。大東文化大学・東海大学・亜細亜大学・帝京大学・国士舘大学は教科書レベルの基礎を確実に得点することが中心です。東大卒講師が全回担当するオンライン個別指導で、答案から穴を特定し計画を設計します。",
    "specialty/sankinkoryu": "産近甲龍対策なら黒田塾。京都産業大学・近畿大学・甲南大学・龍谷大学を目指す受験生向けのオンライン個別指導です。大学ごとの方式選び、標準問題の精度、関関同立との併願設計までを、東大教育学部卒の代表が担当します。",
    "specialty/kokkouritsu": "国公立大学対策なら黒田塾。共通テストの配点と二次試験の記述の比重を大学ごとに読み分け、志望校の配点から逆算した計画と記述添削を、東大卒講師が全回担当するオンライン個別指導で行います。",
    "specialty/chihou-kokkouritsu-juku": "地方国公立対策なら黒田塾。地元の国公立大学を目指す受験生向けに、共通テストと二次試験の配分を大学ごとに設計するオンライン個別指導です。地元に専門塾がなくても、志望大学に合わせた計画と答案添削を受けられます。",
    "specialty/igakubu-juku": "医学部対策なら黒田塾。東大教育学部卒の代表が担当するオンライン個別指導で、指導できる範囲と対象外の範囲、理科の分担、面接・小論文、浪人を前提にした費用と併願設計を整理します。入塾金なし・費用は月額のみ。",
    # 作業2（汎用クエリ）
    "online-tutoring": "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と学校の補習を、東大卒の塾長が1対1で全回担当します。入塾金なし、授業のみ月額30,000円（税込・週1回）から。体験授業は1時間3,000円です。",
    "juku": "大学受験の個別指導塾の選び方を、料金の決まり方・担当講師が途中で変わらないか・学習計画と答案添削の体制で解説します。黒田塾はオンライン専門で全国対応、代表が全回担当し、面談のみ月額24,000円〜。45分の無料相談あり。",
    "daigaku-juken": "大学受験のオンライン塾・黒田塾の学習設計。志望校・入試方式・科目・時間の4層から逆算する順番、学年別カレンダー、塾4形態の使い分けと料金を東大教育学部卒の代表が整理します。入塾金なし、45分の無料相談あり。",
}

# ---------------------------------------------------------------------------
# 作業2: 汎用クエリ受けページの題名（主担当 /online-tutoring/、/daigaku-juken/ は設計軸で差別化）
# ---------------------------------------------------------------------------
TITLES_GENERIC: dict[str, str] = {
    "online-tutoring": "オンライン塾なら黒田塾｜小中高の個別指導を東大卒が全回担当",
    "daigaku-juken": "大学受験のオンライン塾｜志望校から逆算する学習設計｜黒田塾",
}

ALL_TITLES = {**TITLES_JISSEKI, **TITLES, **TITLES_GENERIC}


def replace_desc(raw: str, old: str, new: str) -> str:
    """meta description / og:description / twitter:description / JSON-LD の説明を差し替える。"""
    out = raw
    for q in (old, html.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"description":"{q}"', f'"description":"{new}"')
        out = out.replace(f'"description": "{q}"', f'"description": "{new}"')
    return out


def validate() -> list[str]:
    errs: list[str] = []
    for rel, t in ALL_TITLES.items():
        if not 12 <= len(t) <= 40:
            errs.append(f"title length {len(t)}: {rel} {t}")
    for rel, d in DESCS.items():
        if not 60 <= len(d) <= 130:
            errs.append(f"desc length {len(d)}: {rel} {d}")
    if len(set(ALL_TITLES.values())) != len(ALL_TITLES):
        errs.append("duplicate titles inside r148 tables")
    if len(set(DESCS.values())) != len(DESCS):
        errs.append("duplicate descs inside r148 tables")
    # 既存ページとの重複（題名・説明とも build.py が重複を弾くため事前に確認）
    seen_t: dict[str, str] = {}
    seen_d: dict[str, str] = {}
    for f in sorted(PUBLIC.rglob("index.html")):
        raw = f.read_text(encoding="utf-8")
        rel = str(f.parent.relative_to(PUBLIC))
        t = D.title_of(raw)
        d = D.desc_of(raw)
        if t:
            seen_t.setdefault(t, rel)
        if d:
            seen_d.setdefault(d, rel)
    targets = set(ALL_TITLES) | set(DESCS)
    for rel, t in ALL_TITLES.items():
        if t in seen_t and seen_t[t] != rel:
            errs.append(f"title collides with {seen_t[t]}: {t}")
    for rel, d in DESCS.items():
        if d in seen_d and seen_d[d] != rel:
            errs.append(f"desc collides with {seen_d[d]}: {rel}")
    for rel in targets:
        if not (PUBLIC / rel / "index.html").exists():
            errs.append(f"missing page: {rel}")
    return errs


def fix_titles_descs(w: D.W) -> None:
    for rel, new_t in ALL_TITLES.items():
        f = D.page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            raw = D.replace_title(raw, old, new_t)
            w.put(f, D.bump(raw), "題名")
    for rel, new_d in DESCS.items():
        f = D.page(rel)
        raw = w.read(f)
        old = D.desc_of(raw)
        if old != new_d:
            raw = replace_desc(raw, old, new_d)
            w.put(f, D.bump(raw), "説明文")


TOP_LINK_ANCHOR = '<a class="text-link" href="/specialty/kankandoritsu/">関関同立対策塾 →</a></div>'
TOP_LINK_NEW = (
    '<a class="text-link" href="/specialty/kankandoritsu/">関関同立対策塾 →</a>'
    '<a class="text-link" href="/online-tutoring/">オンライン塾の受講案内 →</a></div>'
)
DJ_NAV_RE = re.compile(r'(<nav aria-label="関連ページ" class="jump-links">)(.*?)(</nav>)', re.S)
DJ_LINK_ANCHOR = '<a href="/university-exam/">大学受験の個別指導（サービス）</a>'
DJ_LINK_NEW = (
    '<a href="/university-exam/">大学受験の個別指導（サービス）</a>'
    '<a href="/online-tutoring/">オンライン個別指導（オンライン塾）</a>'
)


def fix_links(w: D.W) -> None:
    # トップ: 「目的から探す」の大学受験バンドにオンライン塾への導線を足す（従来はフッターのみ）
    f = PUBLIC / "index.html"
    raw = w.read(f)
    if TOP_LINK_ANCHOR in raw:
        w.put(f, D.bump(raw.replace(TOP_LINK_ANCHOR, TOP_LINK_NEW, 1)), "内部リンク（トップ→オンライン塾）")
    # /daigaku-juken/: 関連ページ（jump-links）にオンライン塾を足す
    # （同じアンカーが本文の「あわせて読みたい」にもあるため、nav 範囲内だけを対象にする）
    f = D.page("daigaku-juken")
    raw = w.read(f)
    m = DJ_NAV_RE.search(raw)
    if m and DJ_LINK_ANCHOR in m.group(2) and "/online-tutoring/" not in m.group(2):
        seg = m.group(2).replace(DJ_LINK_ANCHOR, DJ_LINK_NEW, 1)
        new = raw[: m.start(2)] + seg + raw[m.end(2):]
        w.put(f, D.bump(new), "内部リンク（大学受験ハブ→オンライン塾）")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    errs = validate()
    if errs:
        print("r148 validation failed:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 2

    w = D.W(check=args.check)
    for step in (fix_titles_descs, fix_links):
        step(w)
    if args.check:
        if w.changed:
            print(f"r148: {len(w.changed)} file(s) still to change")
            return 1
        print("r148: nothing to do")
        return 0
    for p, new in w.changed.items():
        p.write_text(new, encoding="utf-8")
    print(f"r148: wrote {len(w.changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
