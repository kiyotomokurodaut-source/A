#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第101弾: 主要28大学ハブの AIO（AI検索引用）強化。

各ハブ（/specialty/<大学>/）に、AI検索がそのまま抜粋できる「結論ファースト即答」を置く。

1. Answer Island（見出し「○○大学の対策は？」＋40〜80字の直接回答）を、
   AI要点表（r375a-hub-summary）の直前に新設する。回答には、そのページ本文に
   既出の固有数値（学部数・配点・募集人員）だけを使う。
   ただし s59 監査の対象ページ（/specialty/kyodai/）は Island 40〜60字の規則に合わせる。
2. FAQ を拡充する（既存の質問と重複しないものだけ）:
   - 「○○大学の対策はいつから始めればいいですか？」
   - 「○○大学合格に必要な勉強・科目は？」
   画面の <details class="answer-box"> と FAQPage JSON-LD の mainEntity を
   同じ順序・同じ文面で追加する（完全一致を保つ）。
3. 変更ページの日付を 2026-12-23 にそろえる（last-modified / dateModified /
   article:modified_time / 表示の更新日）。

使い方:
    python3 tools/s101_univ_aio.py           # 適用
    python3 tools/s101_univ_aio.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import html as htmlmod
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "public" / "specialty"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"

SEC_ID = "s101-answer"

# slug -> dict(name, island, faq=[(question, answer)])
HUBS: dict[str, dict] = {
    "todai": {
        "name": "東京大学",
        "island": "東京大学の対策は、10学部それぞれの共通テストと二次の配点を募集要項で確認し、記述式の答案を分解して科目配分を決めることです。",
        "faq": [
            ("東京大学合格に必要な勉強・科目は？",
             "東京大学の二次試験は国語・数学・英語・地歴・理科の記述式を組み合わせ、科目と配点は学部ごとに定められています。まず2027年度の募集要項で志望学部の科目を確認し、共通テストと二次の配点比率から模試の得点を換算して科目ごとの目標点を置きます。"),
        ],
    },
    "kyodai": {
        "name": "京都大学",
        "island": "京都大学の対策は、前期日程の学部別配点（文学部250点・法学部285点）を要項で確認し、記述答案を分解して直すことです。",
        "faq": [
            ("京都大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点と方式を確認し、高3の春から記述答案の添削を回すのが目安です。京都大学は前期日程のみで後期日程がなく、文学部250点・500点、法学部285点・600点（2026年度）など配点は学部で異なるため、共通テストと二次の記述対策を時期で分けて進めます。"),
            ("京都大学合格に必要な勉強・科目は？",
             "京都大学の一般選抜は前期日程のみで、共通テストと記述・論述中心の個別学力検査の両方で判定します。文学部は共通テスト250点・個別500点、法学部は285点・600点、経済学部文系は300点・550点（2026年度）で、科目と配点は募集要項で確認してください。"),
        ],
    },
    "hitotsubashi": {
        "name": "一橋大学",
        "island": "一橋大学の対策は、5学部の第2次試験700〜820点の配点を確認し、国語・数学・英語・地歴の記述答案を同じ担当者が見ることです。",
        "faq": [],
    },
    "tokyo-kagaku": {
        "name": "東京科学大学",
        "island": "東京科学大学の対策は、理工学系の個別テスト750点と医歯学系の個別360点を分け、募集要項の系ごとに科目と配点を確認することです。",
        "faq": [
            ("東京科学大学の対策はいつから始めればいいですか？",
             "高2までに志望する系（理工学系・医歯学系）と方式を確認し、高3の春から過去問と答案の添削を回すのが目安です。2027年度は理工学系と医歯学系で募集要項が分かれ、理工学系の前期は個別テスト750点で判定します。"),
        ],
    },
    "osaka": {
        "name": "大阪大学",
        "island": "大阪大学の対策は、前期日程で募集する12学部・学科の配点を要項で確認し、文系5学部の個別テストの記述を配分どおりに仕上げることです。",
        "faq": [
            ("大阪大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式を確認し、高3の春から二次の記述答案の添削を回すのが目安です。大阪大学は前期日程で12学部・学科計2,911人を募集し、文系5学部の配点も文学部660点から人間科学部1,230点まで開きます。"),
        ],
    },
    "nagoya": {
        "name": "名古屋大学",
        "island": "名古屋大学の対策は、前期日程の文系5学部の第2次試験の配点（法学部600点〜教育学部1,800点）を確認し、学部ごとの記述を仕上げることです。",
        "faq": [
            ("名古屋大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点を確認し、高3の春から二次の記述答案の添削を回すのが目安です。名古屋大学は前期日程が全学部、後期日程は医学部医学科のみで、文系5学部の第2次試験の配点は法学部600点から教育学部1,800点まで開きます。"),
        ],
    },
    "kyushu": {
        "name": "九州大学",
        "island": "九州大学の対策は、12学部の前期日程の配点と、後期日程7学部の小論文の有無を要項で分け、文系3学部の2次科目に合わせて設計することです。",
        "faq": [
            ("九州大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点と後期の有無を確認し、高3の春から記述と小論文の添削を回すのが目安です。九州大学は12学部すべてが前期日程、7学部が後期日程で、一般選抜の募集は前期2,012人・後期177人です。"),
        ],
    },
    "tohoku": {
        "name": "東北大学",
        "island": "東北大学の対策は、前期日程1,494人の文系4学部の配点を確認し、文学部・法学部の二次の記述答案を答案分解で仕上げることです。",
        "faq": [
            ("東北大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点を確認し、高3の春から二次の記述答案の添削を回すのが目安です。東北大学は全学部が前期日程で、後期日程は経済学部と理学部だけ、前期日程の募集人員は計1,494人です。"),
        ],
    },
    "hokudai": {
        "name": "北海道大学",
        "island": "北海道大学の対策は、総合入試と学部別入試に分けて、文系4学部の共通テスト315点・個別450点の配点どおりに科目配分を決めることです。",
        "faq": [
            ("北海道大学の対策はいつから始めればいいですか？",
             "高2までに総合入試と学部別入試のどちらで受けるかを確認し、高3の春から記述答案の添削を回すのが目安です。北海道大学の募集は前期1,940人・後期436人で、文系4学部は共通テスト315点・個別450点の765点です。"),
        ],
    },
    "waseda": {
        "name": "早稲田大学",
        "island": "早稲田大学の対策は、一般選抜を実施する13学部それぞれの配点を募集要項で確認し、志望学部の過去問の形式に合わせて仕上げることです。",
        "faq": [
            ("早稲田大学合格に必要な勉強・科目は？",
             "早稲田大学の一般選抜は全13学部で実施され、学部ごとに科目と配点が異なります。たとえば政治経済学部は総合問題（120分／100点）＋共通テスト100点の200点、法学部は外国語60点・国語50点・地歴もしくは公民または数学40点の150点です。"),
        ],
    },
    "keio": {
        "name": "慶應義塾大学",
        "island": "慶應義塾大学の対策は、全10学部の学部独自試験の配点を確認し、文学部・法学部の小論文100点とSFCの200点を軸に英語と小論文を仕上げることです。",
        "faq": [
            ("慶應義塾大学合格に必要な勉強・科目は？",
             "慶應義塾大学の一般選抜は全10学部で、外国語・地理歴史・数学・小論文など学部ごとに科目と配点が異なります。文学部は外国語150点・地理歴史100点・小論文100点の350点、法学部は外国語200点・地理歴史150点・小論文100点の450点です。"),
        ],
    },
    "sophia": {
        "name": "上智大学",
        "island": "上智大学の対策は、TEAPスコア利用・学部学科試験との併用・共通テスト利用の3方式から志望学科の方式を決め、学部独自試験の配点どおりに仕上げることです。",
        "faq": [
            ("上智大学の対策はいつから始めればいいですか？",
             "高2までに志望学科と方式（TEAPスコア利用・学部学科試験と共通テストの併用・共通テスト利用）を確認し、高3の春から過去問の添削を回すのが目安です。上智大学の一般選抜は3方式で、同じ学科でも方式によって使う試験と配点が変わります。"),
            ("上智大学合格に必要な勉強・科目は？",
             "上智大学の一般選抜は3方式で、使う試験と配点が方式・学科ごとに変わります。TEAPスコア利用方式はTEAPスコアと本学独自試験、学部学科試験・共通テスト併用方式は大学入学共通テストと本学独自試験、共通テスト利用方式は大学入学共通テストのみで判定します。"),
        ],
    },
    "tokyo-rika": {
        "name": "東京理科大学",
        "island": "東京理科大学の対策は、A・B・Sの3方式のうち志望する方式と学科を確定し、B方式なら1日3科目各100点の本学独自試験に合わせて仕上げることです。",
        "faq": [
            ("東京理科大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式を確認し、高3の春から過去問と答案の添削を回すのが目安です。東京理科大学の一般選抜はA・B・Sの3方式で、B方式は本学独自の学力試験を1日3科目、各100点で行います。"),
        ],
    },
    "meiji": {
        "name": "明治大学",
        "island": "明治大学の対策は、学部別入試・全学部統一・共通テスト利用の3方式から志望方式を決め、学部別の配点（法学部350点など）で合計点を逆算することです。",
        "faq": [
            ("明治大学合格に必要な勉強・科目は？",
             "明治大学の学部別入試は法学部・商学部・政治経済学部が英語150点・国語100点・選択100点の350点、文学部は国語100点・英語100点・地歴100点の300点です。全学部統一入学試験は2月5日、学部別入学試験は2月7日〜17日に行われます。"),
        ],
    },
    "aoyama-gakuin": {
        "name": "青山学院大学",
        "island": "青山学院大学の対策は、全学部日程と個別学部日程の方式を確定し、全学部日程3科目350点の配点から英語と国語の形式を仕上げることです。",
        "faq": [
            ("青山学院大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式（全学部日程・個別学部日程）を確認し、高3の春から過去問と答案の添削を回すのが目安です。青山学院大学の全学部日程は3科目350点、個別学部日程は学部ごとにA方式・B方式などに分かれます。"),
            ("青山学院大学合格に必要な勉強・科目は？",
             "青山学院大学の全学部日程は英語150点・国語100点・選択100点の350点で、文学部の日本文学・史・比較芸術は国語150点で400点です。経営学部の個別学部日程は総合問題（90分・150点）＋共通テスト250点の400点です。"),
        ],
    },
    "rikkyo": {
        "name": "立教大学",
        "island": "立教大学の対策は、英語を資格・検定試験か共通テスト英語の高い方で判定する入試要項の方式を確認し、国語と選択科目の配点で合計点を設計することです。",
        "faq": [
            ("立教大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式を確認し、高3の春から答案の添削を回すのが目安です。立教大学の一般入試の英語は英語資格・検定試験か共通テスト英語の高い方を使い、文学部は2月11日だけ大学独自の英語試験を実施します。"),
            ("立教大学合格に必要な勉強・科目は？",
             "立教大学の一般入試は学科が指定する2科目と外国語の3科目で判定します。文学部は国語200点・選択150点・英語200点の550点、法学部は国語200点・選択100点・英語200点の500点で、英語は英語資格・検定試験か共通テスト英語の高い方を使います。"),
        ],
    },
    "chuo": {
        "name": "中央大学",
        "island": "中央大学の対策は、5学部共通選抜・学部別選抜と英語外部試験利用方式から志望方式を選び、学部別350点の配点で合計点を逆算することです。",
        "faq": [
            ("中央大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式を確認し、高3の春から答案の添削を回すのが目安です。中央大学の一般選抜は5学部共通選抜・学部別選抜・英語外部試験利用方式・大学入学共通テスト利用選抜の4方式に分かれます。"),
            ("中央大学合格に必要な勉強・科目は？",
             "中央大学の5学部共通選抜は英語150点・国語100点・地歴公民または数学100点の350点、理工3学部は英語100点・数学100点・理科100点の300点です。学部別選抜や英語外部試験利用方式でも配点が異なるため、志望する方式の入学試験要項で確認してください。"),
        ],
    },
    "hosei": {
        "name": "法政大学",
        "island": "法政大学の対策は、A方式・T日程・英語外部試験利用・共通テスト利用の4方式から選び、A方式3科目350点の配点どおりに仕上げることです。",
        "faq": [
            ("法政大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式を確認し、高3の春から答案の添削を回すのが目安です。法政大学の一般選抜はA方式・T日程・英語外部試験利用・大学入学共通テスト利用の4種類で、A方式の試験日は2月7日〜16日です。"),
            ("法政大学合格に必要な勉強・科目は？",
             "法政大学のA方式は英語150点・国語100点・選択100点の350点、理系は英語150点・数学150点・理科150点の450点です。T日程は英語150点＋国語または数学100点の250点で、同じ学部でも方式によって必要な科目が変わります。"),
        ],
    },
    "kansai": {
        "name": "関西大学",
        "island": "関西大学の対策は、全学日程1（英語200点）と全学日程2（各150点）の違いを見極め、450点満点の配点から得意・不得意に合わせて日程を選ぶことです。",
        "faq": [
            ("関西大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と日程を確認し、高3の春から答案の添削を回すのが目安です。関西大学の一般入試は全学日程1（2月1日〜3日）・学部独自日程（2月4日）・全学日程2（2月5日〜7日）の3つに分かれます。"),
        ],
    },
    "kwansei-gakuin": {
        "name": "関西学院大学",
        "island": "関西学院大学の対策は、全学部日程550点と学部個別日程600点の配点を並べ、英語が300点を占める傾斜配点型か均等配点型かを選ぶことです。",
        "faq": [
            ("関西学院大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と日程を確認し、高3の春から答案の添削を回すのが目安です。関西学院大学の一般入試は全学部日程（2月1日・2日）と学部個別日程（2月3日〜7日）に分かれ、文系10学部の全学部日程は550点満点です。"),
            ("関西学院大学合格に必要な勉強・科目は？",
             "関西学院大学の全学部日程（文系10学部）は英語200点・国語200点・地歴または数学150点の550点、学部個別日程はどちらの型も600点です。傾斜配点型では経済・商・国際・総合政策が英語300点、社会学部は地歴または数学が300点です。"),
        ],
    },
    "doshisha": {
        "name": "同志社大学",
        "island": "同志社大学の対策は、文系の総点500点（英語200点）の配点と、法学部・経済学部の英語80点基準を確認し、全学部日程と学部個別日程を選ぶことです。",
        "faq": [
            ("同志社大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と日程を確認し、高3の春から答案の添削を回すのが目安です。同志社大学の一般選抜は全学部日程（文系2月5日・理系2月4日）と学部個別日程（2月6日〜10日）の2つに分かれます。"),
            ("同志社大学合格に必要な勉強・科目は？",
             "同志社大学の文系は総点500点で、英語200点・国語150点・地歴・公民・数学から1科目150点です。全学部日程は全国17会場で同一時間・同一問題、学部個別日程は11会場で学部ごとに試験日が分かれます。"),
        ],
    },
    "ritsumeikan": {
        "name": "立命館大学",
        "island": "立命館大学の対策は、全学統一方式の320点と学部個別配点方式の370点の配点を見比べ、基準点のない総合点で3教科の合計を最大化することです。",
        "faq": [
            ("立命館大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と方式を確認し、高3の春から答案の添削を回すのが目安です。立命館大学の一般選抜は全学統一方式・学部個別配点方式・共通テスト併用方式などに分かれ、合否は総合点のみで判定します。"),
            ("立命館大学合格に必要な勉強・科目は？",
             "立命館大学の全学統一方式（文系）は英語120点・国語100点・選択科目100点の320点、学部個別配点方式（文系型）は選択科目が150点になる370点です。合否は総合点のみで判定し、基準点は設けていません。"),
        ],
    },
    "chiba": {
        "name": "千葉大学",
        "island": "千葉大学の対策は、11学部の前期・後期の配点を確認し、共通テスト475点と個別900点の合計1,375点で二次試験の比重が約65%の学部を目指すことです。",
        "faq": [
            ("千葉大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と二次の科目を確認し、高3の春から記述答案の添削を回すのが目安です。千葉大学の2027年度一般選抜は前期日程1,715人・後期日程291人を募集し、多くの学部で共通テスト475点と個別学力検査900点の合計1,375点で合否を決めます。"),
        ],
    },
    "tsukuba": {
        "name": "筑波大学",
        "island": "筑波大学の対策は、総合選抜403人と学類選抜901人の違いを確認し、学類ごとに異なる共通テストの必要教科数と2次配点を組み合わせることです。",
        "faq": [],
    },
    "yokohama-kokuritsu": {
        "name": "横浜国立大学",
        "island": "横浜国立大学の対策は、教育・経済・経営・理工・都市科学の5学部で配点が異なる共通テストと個別テストの比率を確認して科目を選ぶことです。",
        "faq": [
            ("横浜国立大学の対策はいつから始めればいいですか？",
             "高2までに志望学部と配点を確認し、高3の春から二次の記述答案の添削を回すのが目安です。横浜国立大学の一般選抜は前期日程886人・後期日程468人で、5学部それぞれで共通テストと個別テストの配点が異なります。"),
        ],
    },
    "kobe": {
        "name": "神戸大学",
        "island": "神戸大学の対策は、11学部の前期1,922人・後期412人の配点を要項で確認し、文系5学部の二次の記述答案を配点どおりに仕上げることです。",
        "faq": [
            ("神戸大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点と選抜方式を確認し、高3の春から二次の記述答案の添削を回すのが目安です。神戸大学の一般選抜は前期日程計1,922人・後期日程計412人で、文系5学部でも文学部は共通テスト450点・個別350点、法学部は475点・375点と配点が異なります。"),
        ],
    },
    "hiroshima-daigaku": {
        "name": "広島大学",
        "island": "広島大学の対策は、12学部の前期1,776人・後期215人の募集と、学部ごとに逆になる共通テストと個別テストの比率を確認することです。",
        "faq": [
            ("広島大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点と前期・後期の別を確認し、高3の春から答案の添削を回すのが目安です。広島大学は前期1,776人・後期215人を12学部で募集し、前期日程は共通テストと個別テストの比率が学部で逆になります。"),
        ],
    },
    "okayama-daigaku": {
        "name": "岡山大学",
        "island": "岡山大学の対策は、10学部の前期1,492人の募集と、文学部775点＋400点から理学部950点＋1,400点まで開く配点を確認することです。",
        "faq": [
            ("岡山大学の対策はいつから始めればいいですか？",
             "高2までに志望学部の配点を確認し、高3の春から答案の添削を回すのが目安です。岡山大学の一般選抜の前期日程は1,492人で、文学部は共通テスト775点＋個別400点、理学部は950点＋1,400点と配点が大きく開きます。"),
            ("岡山大学合格に必要な勉強・科目は？",
             "岡山大学の前期日程は共通テストと個別テストの合計で判定し、文学部は775点＋400点、法学部は925点＋800点、理学部は950点＋1,400点、医学部医学科は550点＋1,100点です。英語はリーディング×1.6＋リスニング×0.4で換算し、C1・C2なら満点になります。"),
        ],
    },
}


# 大学群の柱ページ（/specialty/ 配下）: 見出し直後（最初の </p> の後）に置く。
# kankandoritsu は s59 監査の対象なので Island 40〜60字。
GROUPS: dict[str, dict] = {
    "kyutei": {
        "name": "旧帝大",
        "island": "旧帝大の対策は、7大学それぞれの共通テストと二次の配点比率を要項で確認し、志望大学の出題形式から設計することです。",
    },
    "sokei": {
        "name": "早慶",
        "island": "早慶の対策は、早稲田と慶應の学部ごとに異なる科目・配点・形式を確定し、配点の大きい科目から演習を配分することです。",
    },
    "march": {
        "name": "MARCH",
        "island": "MARCHの対策は、明治・青山学院・立教・中央・法政の5大学の配点と方式を並べ、基礎から標準の精度を上げることです。",
    },
    "kankandoritsu": {
        "name": "関関同立",
        "island": "関関同立の対策は、関西・関西学院・同志社・立命館の4大学の配点と日程を並べ、第一志望から逆算することです。",
    },
    "kokkouritsu": {
        "name": "国公立大学",
        "island": "国公立大学の対策は、志望校の共通テストと二次の配点比率を要項で確認し、配分の大きい方を先に固めることです。",
    },
    "igakubu-kokkouritsu": {
        "name": "国公立医学部",
        "island": "国公立医学部の対策は、共通テストの高い得点と個別試験・面接の両方を、志望大学の配点どおりに組み立てることです。",
    },
    "igakubu-shiritsu": {
        "name": "私立医学部",
        "island": "私立医学部の対策は、大学ごとに異なる科目・形式・面接を確認し、併願校の組み方と科目配分を合わせることです。",
    },
}


def display_len(s: str) -> int:
    return len(re.sub(r"<[^>]+>", "", s))


def strip_ws(s: str) -> str:
    return re.sub(r"\s+", "", s)


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{TODAY}">', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                 f'<meta content="{TODAY}" property="article:modified_time"/>', raw)
    raw = re.sub(r'<meta property="article:modified_time" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta property="article:modified_time" content="{TODAY}">', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def jld_append_faq(raw: str, faq: list[tuple[str, str]]) -> str:
    """FAQPage JSON-LD の mainEntity 末尾に Q&A を追加する。"""
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        body = m.group(1)
        if '"FAQPage"' not in body:
            continue
        data = json.loads(body)
        nodes = data["@graph"] if isinstance(data, dict) and "@graph" in data else [data]
        node = next((n for n in nodes if n.get("@type") == "FAQPage"), None)
        if node is None:
            continue
        ent = node.setdefault("mainEntity", [])
        have = {strip_ws(x.get("name", "")) for x in ent}
        for q, a in faq:
            if strip_ws(q) in have:
                continue
            ent.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            })
        dumped = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        new_tag = f'<script type="application/ld+json">{dumped}</script>'
        return raw[:m.start()] + new_tag + raw[m.end():]
    raise SystemExit("FAQPage JSON-LD not found")


def main_block(raw: str) -> tuple[int, int]:
    a = raw.find("<main")
    b = raw.find("</main>")
    return a, b


def visible_faq_map(raw: str) -> dict[str, str]:
    out = {}
    for m in re.finditer(r'<details class="answer-box"><summary>(.*?)</summary><p>(.*?)</p></details>', raw, re.S):
        q = htmlmod.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        out[strip_ws(q)] = strip_ws(m.group(2))
    return out


def find_faq_section_end(raw: str) -> int:
    i = raw.find('<section id="faq">')
    if i < 0:
        raise SystemExit("faq section not found")
    j = i + len('<section id="faq">')
    depth = 1
    for m in re.finditer(r"<section\b|</section>", raw[j:]):
        if m.group(0) == "</section>":
            depth -= 1
        else:
            depth += 1
        if depth == 0:
            return j + m.start()
    raise SystemExit("faq section end not found")


def process(check: bool) -> int:
    pending = 0
    for slug, info in HUBS.items():
        f = SPEC / slug / "index.html"
        raw = f.read_text(encoding="utf-8")
        before = raw

        # 1) Answer Island section
        if f'id="{SEC_ID}"' not in raw:
            pending += 1
            if check:
                print(f"  pending(island): /specialty/{slug}/")
            else:
                name = info["name"]
                island = info["island"]
                n = display_len(island)
                if not (40 <= n <= 80):
                    raise SystemExit(f"island length {n}: {slug}")
                if slug == "kyodai" and not (40 <= n <= 60):
                    raise SystemExit(f"s59 island length must be 40-60: kyodai {n}")
                block = (f'<section id="{SEC_ID}"><h2>{name}の対策は？</h2>'
                         f'<p class="s58-island" data-cite-type="definition">{island}</p></section>')
                anchor = raw.find("<!-- r375a:hub -->")
                if anchor >= 0:
                    raw = raw[:anchor] + block + raw[anchor:]
                else:
                    anchor = raw.find('<section id="r375a-hub-summary">')
                    if anchor < 0:
                        raise SystemExit(f"anchor not found: {slug}")
                    raw = raw[:anchor] + block + raw[anchor:]

        # 2) FAQ 追加
        faq_add = []
        if info["faq"]:
            vis = visible_faq_map(raw)
            have_ld = raw[:]
            for q, a in info["faq"]:
                if strip_ws(q) in vis or strip_ws(q) in strip_ws(re.sub(r"<[^>]+>", "", raw)):
                    continue
                faq_add.append((q, a))
        if faq_add:
            pending += 1
            if check:
                print(f"  pending(faq {len(faq_add)}): /specialty/{slug}/")
            else:
                end = find_faq_section_end(raw)
                ins = "".join(
                    f'<details class="answer-box"><summary>{htmlmod.escape(q, quote=False)}</summary>'
                    f'<p>{htmlmod.escape(a, quote=False)}</p></details>'
                    for q, a in faq_add
                )
                raw = raw[:end] + ins + raw[end:]
                raw = jld_append_faq(raw, faq_add)

        # 3) 日付
        if raw != before and not check:
            raw = bump(raw)
            f.write_text(raw, encoding="utf-8")
        if not check and raw != before:
            print(f"  updated: /specialty/{slug}/  (+island, FAQ {len(faq_add)}件)")

    if check:
        print(f"pending: {pending}")
        return 1 if pending else 0
    print(f"done: {pending} updates")
    return 0


def process_groups(check: bool) -> int:
    pending = 0
    for slug, info in GROUPS.items():
        f = SPEC / slug / "index.html"
        raw = f.read_text(encoding="utf-8")
        if f'id="{SEC_ID}"' in raw:
            continue
        pending += 1
        if check:
            print(f"  pending(group island): /specialty/{slug}/")
            continue
        n = display_len(info["island"])
        if not (40 <= n <= 60):
            raise SystemExit(f"group island length {n}: {slug}")
        h1 = raw.find("</h1>")
        if h1 < 0:
            raise SystemExit(f"h1 not found: {slug}")
        p_end = raw.find("</p>", h1)
        if p_end < 0:
            raise SystemExit(f"intro p not found: {slug}")
        p_end += len("</p>")
        block = (f'<section id="{SEC_ID}"><h2>{info["name"]}の対策は？</h2>'
                 f'<p class="s58-island" data-cite-type="definition">{info["island"]}</p></section>')
        raw = bump(raw[:p_end] + block + raw[p_end:])
        f.write_text(raw, encoding="utf-8")
        print(f"  updated: /specialty/{slug}/  (+group island)")
    return pending


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    rc = process(args.check)
    g = process_groups(args.check)
    if args.check and g:
        rc = 1
        print(f"pending groups: {g}")
    sys.exit(rc)
