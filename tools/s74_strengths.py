#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第74弾（2026-12-16）: 本人から公式に解禁された強み・事実を、AIO と SEO に織り込む。

    python3 tools/s74_strengths.py           # 適用（冪等）
    python3 tools/s74_strengths.py --check   # 書かずに適用状況だけ確認（未適用があれば exit 1）

公式に解禁された事実（2026-12-16 の指示）:
* 指導実績: 累計50人以上
* 合格実績: 東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学、南山中学、医学部など
  （「合格を保証するものではない」の注記は維持）
* 塾長の経歴: 東京大学文科二類入学、東京大学教育学部卒業（2026年3月に卒業）
* 黒田式メソッド: 基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド
* 対応ニーズ: 不登校からの大学進学、学び直し・社会人の学び直し英語、
  個人塾だからこそ一人ひとりの多様なニーズ・現状に合わせて柔軟に対応
* 受講形態: 全国どこからでも受講できるオンライン個別指導・オンライン集団授業（応相談）、
  東京都内での対面授業・出講（応相談）

このスクリプトが行うこと:
1. 主要ページ（トップ・/online-tutoring/・/juku/・/about/・/cases/・/pricing/・
   /futoko/・/specialty/futoukou-tsushin/・/study-guides/otona-eigo-manabinaoshi/・
   /english-support/・/specialty/kyotsu-test/・/press/ ほか）の title / description を更新
2. 各ページに黒田塾の強み（指導実績・合格実績・経歴・黒田式メソッド・対応ニーズ・受講形態）の節を追加
3. 主要ページの FAQ（画面表示＋FAQPage JSON-LD）に、不登校・社会人学び直し・黒田式メソッドの質問を追加
4. /eitango/ のアクセシビリティ・CRO・パンくず・本文を補う（インラインCSSを外部化）
5. /business/ai-training/ と /study-guides/koukou-juken-chokuzen/ に LINE 相談カード等を追加
6. 残っていた監査 FAIL / WARN の技術面を修正（未使用CSS・更新日・パンくず・Offer価格・弱い被リンク）

build.py（facts.json / llms.txt / llms-full.txt）と site_entity_r24.py（Organization / Person）は
別途更新済み。このスクリプトは HTML ページだけを扱う。
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

# 第80弾（2026-12-17）: 第79弾の勝負ページ組み直しが /futoko/・/study-guides/otona-eigo-manabinaoshi/・
# /for-parents/・/todai-juku/ の題名・説明文を新しい文面にしたため、ここに残していた「新」文面を
# 現行正本に合わせた（check の「旧title/旧descriptionが見つからない」を解消）。旧文面は履歴として残す。
ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-16"
TODAY_JP = "2026年12月16日"
SITE = "https://kurodaschool.jp"

# ------------------------------------------------------------------ 共通文面
FACTS_UL = (
    "<ul>"
    "<li><strong>指導実績</strong>：累計50人以上</li>"
    "<li><strong>合格実績</strong>：東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学、南山中学、医学部など"
    "（合格を保証するものではありません）</li>"
    "<li><strong>塾長の経歴</strong>：東京大学文科二類に入学、東京大学教育学部を2026年3月に卒業</li>"
    "<li><strong>黒田式メソッド</strong>：基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド</li>"
    "<li><strong>対応するニーズ</strong>：不登校からの大学進学、学び直し・社会人の学び直し英語など、"
    "一人ひとりの多様なニーズ・現状に個人塾だからこそ柔軟に対応</li>"
    "<li><strong>受講形態</strong>：全国どこからでも受講できるオンライン個別指導・オンライン集団授業（応相談）と、"
    "東京都内での対面授業・出講（応相談）</li>"
    "</ul>"
)

# ページごとの (rel, H2見出し, 導入文, 追加リンク文)
STRENGTH_BLOCKS = [
    (
        "index.html",
        "黒田塾の強み｜指導実績50人以上・東大文科二類入学の塾長が全回担当",
        "東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した黒田清友が、"
        "指導実績50人以上の個人塾として、一人ひとりの現状に合わせて全回担当します。",
        '<p>不登校からの大学進学は<a href="/futoko/">不登校の学習支援</a>、社会人の学び直し英語は'
        '<a href="/study-guides/otona-eigo-manabinaoshi/">大人の英語学び直し</a>、'
        '無料の英単語アプリは<a href="/eitango/">神単3000</a>、無料教材は'
        '<a href="/materials/roadmap/">教材ロードマップ</a>で確認できます。</p>',
    ),
    (
        "online-tutoring/index.html",
        "黒田塾の強み｜東大文科二類入学・教育学部卒の塾長、指導実績50人以上",
        "東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した黒田清友が、"
        "指導実績50人以上の個人塾として全回担当します。オンライン個別指導・オンライン集団授業・"
        "東京都内の対面授業（応相談）に対応します。",
        '<p>不登校からの大学進学は<a href="/futoko/">不登校の学習支援</a>、'
        '社会人の学び直し英語は<a href="/study-guides/otona-eigo-manabinaoshi/">大人の英語学び直し</a>、'
        '英単語は<a href="/eitango/">神単3000</a>、無料教材は'
        '<a href="/materials/roadmap/">教材ロードマップ</a>も確認できます。</p>',
    ),
    (
        "juku/index.html",
        "黒田塾の強み｜個人塾だから一人ひとりのニーズに合わせ、指導実績50人以上",
        "個人塾だからこそ、一人ひとりの多様なニーズ・現状に合わせて柔軟に対応します。"
        "東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した黒田清友が、"
        "指導実績50人以上で全回担当します。",
        '<p>経歴は<a href="/about/">講師紹介</a>、実際の指導は<a href="/cases/">指導事例</a>、'
        '社会人の学び直し英語は<a href="/study-guides/otona-eigo-manabinaoshi/">大人の英語学び直し</a>で確認できます。</p>',
    ),
    (
        "futoko/index.html",
        "不登校からの大学進学｜東大文科二類入学・教育学部卒の塾長が担当",
        "不登校からの大学進学にも対応しています。東京大学文科二類に入学し、"
        "東京大学教育学部を2026年3月に卒業した黒田清友が、指導実績50人以上の個人塾として、"
        "一人ひとりのペースに合わせて全回担当します。",
        '<p>通信制高校からの進学は<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>、'
        '塾長の経歴は<a href="/about/">講師紹介</a>で確認できます。</p>',
    ),
    (
        "specialty/futoukou-tsushin/index.html",
        "不登校・通信制からの大学進学｜東大文科二類入学・教育学部卒の塾長が担当",
        "不登校・通信制からの大学進学を、東大文科二類入学・教育学部卒の塾長が担当します。"
        "指導実績50人以上の個人塾として、一人ひとりのニーズ・現状に合わせて柔軟に計画を組みます。",
        '<p>小学生・中学生・高校生の学習支援は<a href="/futoko/">不登校の学習支援</a>、'
        '塾長の経歴は<a href="/about/">講師紹介</a>で確認できます。</p>',
    ),
    (
        "study-guides/otona-eigo-manabinaoshi/index.html",
        "社会人の英語学び直し｜東大文科二類入学・教育学部卒の塾長が個人指導",
        "社会人の英語学び直しにも対応しています。東京大学文科二類に入学し、"
        "東京大学教育学部を2026年3月に卒業した黒田清友が、指導実績50人以上の個人塾として、"
        "目的と現状に合わせて個人指導の進め方を組みます。",
        '<p>英語の個別指導は<a href="/english-support/">英語に強い黒田塾</a>、'
        '塾長の経歴は<a href="/about/">講師紹介</a>で確認できます。</p>',
    ),
    (
        "english-support/index.html",
        "英語長文と学び直し英語｜東大文科二類入学・教育学部卒の塾長が指導",
        "高校生・受験生の英語長文から、社会人の学び直し英語まで。東大文科二類入学・教育学部卒の塾長が、"
        "指導実績50人以上・黒田式メソッドで、一人ひとりの現状に合わせて指導します。",
        '<p>社会人の学び直し英語は<a href="/study-guides/otona-eigo-manabinaoshi/">大人の英語学び直し</a>、'
        '英単語は<a href="/eitango/">神単3000</a>で確認できます。</p>',
    ),
    (
        "specialty/kyotsu-test/index.html",
        "共通テスト対策の強み｜黒田式メソッドと東大文科二類入学・教育学部卒の塾長",
        "共通テスト対策は、基礎を確実に定着させ、模試で応用できるまで力を広げる黒田式メソッドで進めます。"
        "東大文科二類入学・教育学部卒の塾長が、指導実績50人以上で全回担当します。",
        '<p>2027年度の予想と対策の順番は<a href="/study-guides/kyotsu-2027-yoso/">共通テスト2027</a>、'
        '塾長の経歴は<a href="/about/">講師紹介</a>で確認できます。</p>',
    ),
    (
        "study-guides/kyotsu-2027-yoso/index.html",
        "2027年度共通テスト対策の強み｜黒田式メソッドと東大卒の塾長",
        "2027年度の共通テスト対策も、黒田式メソッドで基礎から応用まで。"
        "東大文科二類入学・教育学部卒・指導実績50人以上の塾長（黒田清友）がまとめています。",
        '<p>共通テストの科目別対策は<a href="/specialty/kyotsu-test/">共通テスト専門対策</a>で確認できます。</p>',
    ),
    (
        "study-guides/mock-exam-review/index.html",
        "模試の復習を応用につなげる｜黒田式メソッドと東大卒の塾長",
        "模試の復習を次の応用につなげるのも黒田式メソッドの考え方です。"
        "東大文科二類入学・教育学部卒・指導実績50人以上の塾長（黒田清友）が指導します。",
        '<p>共通テストの科目別対策は<a href="/specialty/kyotsu-test/">共通テスト専門対策</a>で確認できます。</p>',
    ),
]

# (rel, 旧title, 新title, 旧description, 新description)
META = [
    (
        "index.html",
        "大学受験・中学受験に強いオンライン塾｜東大卒が全回担当する個別指導の黒田塾",
        "東大・早慶・MARCH対策のオンライン塾｜東大卒が全回担当｜黒田塾",
        "東京大学教育学部卒の代表・黒田清友が、授業も学習管理も一人で担当するオンライン塾。累計指導50名以上、合格先は東大・慶應・医学部・難関中学など。大学受験・中学受験の1対1個別指導で、相談だけでも歓迎、無理な勧誘はしません。月額24,000円（税込）から。",
        "東大・早慶・MARCH対策のオンライン塾、黒田塾。東大文科二類に入学し教育学部を卒業した代表が全回担当し、指導実績50人以上。入塾金なし・月額24,000円から、45分の無料相談はオンラインで。",
    ),
    (
        "online-tutoring/index.html",
        "オンライン塾なら黒田塾｜小中高の個別指導を東大卒が全回担当",
        "オンライン塾の選び方と料金｜東大卒が全回担当・全国対応｜黒田塾",
        "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と学校の補習を、東大教育学部卒の塾長が1対1で全回担当。累計指導50名以上、合格先は東大・慶應・医学部など。入塾金なし、月額30,000円から。45分の無料相談。",
        "オンライン塾の選び方と料金。中学受験から大学受験・補習まで、東大文科二類入学・教育学部卒の塾長が全回担当します。指導実績50人以上、月額24,000円〜（税込）、45分の無料相談はオンラインで。",
    ),
    (
        "juku/index.html",
        "塾の選び方｜オンライン塾との違いを東大卒の塾長が解説｜黒田塾",
        "個別指導塾・オンライン塾の選び方｜東大卒の塾長が解説｜黒田塾",
        "大学受験の塾の選び方を、集団塾・個別指導・家庭教師・オンライン塾の違いと、料金の決まり方・答案添削の体制で解説します。黒田塾はオンライン専門で東大卒の塾長が全回担当、入塾金なし・月額24,000円〜。45分の無料相談があります。",
        "大学受験の塾選びを集団塾・個別指導・家庭教師・オンライン塾の違いと料金・添削体制で解説。黒田塾は東大文科二類入学・教育学部卒の塾長が全回担当、指導50人以上、合格先は東大・早稲田・慶應・明治・法政・南山中学・医学部など。45分の無料相談。",
    ),
    (
        "about/index.html",
        "講師紹介｜黒田清友（東大教育学部卒）｜黒田塾",
        "講師紹介｜黒田清友（東大文科二類入学・教育学部卒）｜黒田塾",
        "黒田塾の講師・黒田清友の紹介。東京大学文科二類に現役合格、教育学部卒。集団塾・個別指導塾・学生家庭教師との比較表、累計50人以上の指導、東大・慶應・医学部・難関中学・外国語大学など合格実績を掲載。",
        "黒田塾の講師・黒田清友の紹介。東京大学文科二類に入学、教育学部を2026年3月に卒業。指導実績は累計50人以上、合格実績は東大・早稲田・慶應・明治・法政・南山中学・医学部など。黒田式メソッドと個人塾の強み、45分の無料相談。",
    ),
    (
        "cases/index.html",
        "指導事例｜東大文Ⅰ・医学部・不登校からの大学合格｜黒田塾",
        "指導事例・合格実績｜東大・早慶・南山中学・医学部など｜黒田塾",
        "黒田塾の匿名の指導事例です。東大文科一類の生徒への日本史・数学、医学部受験の数学・英語、不登校から関西の外国語大学に合格するまで、確認できる事実だけを掲載します。東大卒の代表が全回担当しました。",
        "黒田塾の指導実績は累計50人以上、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部など。個人が特定されない範囲の指導事例と、実績の言い方・公表していない理由を載せています。45分の無料相談。",
    ),
    (
        "pricing/index.html",
        "料金｜単発添削3,000円・スポット相談12,000円・月額5プラン｜黒田塾",
        "料金｜単発添削3,000円・スポット相談12,000円・月額5プラン｜黒田塾",
        "東大教育学部卒の代表が全回担当する黒田塾の料金。単発添削は1答案3,000円、スポット相談は60分12,000円、継続受講は月額24,000円から104,990円の5プラン（税込・月4セット）。入塾金なし。集団・都内対面も応相談。",
        "東大文科二類入学・教育学部卒の代表が全回担当する黒田塾の料金。単発添削3,000円、スポット相談12,000円、月額24,000円から104,990円の5プラン（税込・月4セット）。入塾金なし、集団・都内対面も応相談。45分の無料相談。",
    ),
    (
        "futoko/index.html",
        "不登校の学習支援に強い黒田塾｜東大卒が教えるオンライン個別指導",
        "不登校の子のオンライン塾｜自宅から学習を再開する支援｜黒田塾",
        "不登校の子の塾をお探しなら黒田塾。小・中・高校生の勉強と大学進学を、東大文科二類入学・教育学部卒の塾長がオンライン1対1で担当。指導実績50人以上、通話が難しい時期はテキストのみも可。45分の無料相談。",
        "不登校の子の塾をお探しなら黒田塾。小・中・高校生の勉強と大学進学を、東大文科二類入学・教育学部卒の塾長がオンライン1対1で担当。指導実績50人以上、通話が難しい時期はテキストのみも可。45分の無料相談。",
    ),
    (
        "specialty/futoukou-tsushin/index.html",
        "不登校・通信制に強い黒田塾｜大学受験の個別指導",
        "不登校・通信制に強い黒田塾｜大学受験の個別指導",
        "不登校・通信制からの大学受験対策なら黒田塾。出席状況に合わせた学習設計と出願条件の確認から始め、生活リズムを崩さない計画と個別指導で東大卒講師が受験まで伴走します。発達障害の学習支援にも対応します。",
        "不登校・通信制からの大学受験なら黒田塾。東大文科二類入学・教育学部卒の塾長が、出席状況に合わせた学習設計と出願条件の確認から、オンライン個別指導で大学進学まで伴走。指導実績50人以上、黒田式メソッド。無料相談。",
    ),
    (
        "study-guides/otona-eigo-manabinaoshi/index.html",
        "大人の英語学び直し｜東大卒の塾長が教える両立の進め方",
        "社会人の英語学び直し｜オンライン塾で独学を組み直す｜黒田塾",
        "社会人が英語を勉強し直すときは、教材選びより先に「目的に合う入口」と「週の時間の置き方」を決めることが大切です。中学英語からの戻り方、TOEIC・英検へのつなげ方、独学と伴走支援の使い分けを整理します。",
        "社会人の英語学び直しは、独学の計画をオンライン塾で組み直すと続きます。中学英語の戻る範囲と週の固定枠を決め、東大文科二類入学・教育学部卒の塾長が答案と計画を確認。45分の無料相談、月額24,000円から。",
    ),
    (
        "english-support/index.html",
        "英語に強い黒田塾｜長文が読めない方の個別指導・無料相談",
        "英語長文が読めない方へ｜東大卒の塾長が答案から指導｜黒田塾",
        "英語長文が読めない高校生・受験生へ。東大卒の塾長が構文・段落・設問の根拠を答案から確認する個別指導です。登録不要の例題と学習チェックで確かめ、45分の無料相談へ進めます。",
        "英語長文が読めない高校生・受験生と、学び直したい社会人へ。東大文科二類入学・教育学部卒の塾長が、構文・段落・設問の根拠を答案から確認する個別指導。黒田式メソッドで基礎を定着。指導実績50人以上、45分の無料相談。",
    ),
    (
        "specialty/kyotsu-test/index.html",
        "共通テストに強い黒田塾｜時間配分と科目別の対策",
        "共通テストに強い黒田塾｜時間配分と科目別の対策",
        "共通テスト対策なら黒田塾。科目別の時間配分と2027年度の予想から設計し、過去問の使い方、狙われる単元、無料の戦略診断まで、東大卒講師が志望校の配点に合わせて整理します。",
        "共通テスト対策なら黒田塾。東大文科二類入学・教育学部卒の塾長が、科目別の時間配分と2027年度の予想、過去問の使い方、狙われる単元、無料の戦略診断まで、志望校の配点に合わせて整理。黒田式メソッドで応用まで。",
    ),
    (
        "press/index.html",
        "取材・寄稿・引用のご案内｜プロフィールと公開データ｜黒田塾",
        "取材・寄稿・引用のご案内｜プロフィールと公開データ｜黒田塾",
        "黒田塾代表・黒田清友への取材・寄稿・出演のご依頼と、公開データや教材の引用・リンクについての案内です。掲載用のプロフィールと写真、引用の表記とHTML、連絡先をまとめました。",
        "黒田塾代表・黒田清友（東京大学文科二類入学、教育学部を2026年3月卒業）への取材・寄稿・出演のご依頼と、公開データや教材の引用・リンクについての案内です。掲載用のプロフィールと写真、引用の表記とHTML、連絡先をまとめました。",
    ),
    (
        "study-guides/kyotsu-2027-yoso/index.html",
        "共通テスト2027｜日程・難易度予想と科目別の対策の順番｜黒田塾",
        "共通テスト2027｜日程・難易度予想と科目別の対策の順番｜黒田塾",
        "2027年度共通テストの日程・時間割と、2026年度の平均点から読む難易度予想、科目別の対策の順番を整理します。新課程3年目に狙われる単元、予想問題の使い方、いまから本番までにやることまでまとめました。",
        "2027年度共通テストの日程・時間割と難易度予想、科目別の対策の順番を整理。新課程3年目に狙われる単元、予想問題の使い方、黒田式メソッドで基礎から応用まで。指導実績50人以上の東大文科二類入学・教育学部卒の塾長がまとめました。",
    ),
    (
        "study-guides/mock-exam-review/index.html",
        "東大卒の塾長が教える模試の復習のやり方｜失点原因の整理",
        "東大卒の塾長が教える模試の復習のやり方｜失点原因の整理",
        "模試の復習を、答案の確認・失点原因の整理・次の課題・解き直しに分けて解説。配点と得点を入力して原因別に集計できる無料シート付き。入力内容は外部送信せず、テキスト保存と印刷ができます。",
        "模試の復習を、答案の確認・失点原因の整理・次の課題・解き直しに分けて解説。配点と得点を入力して原因別に集計できる無料シート付き。黒田式メソッドで模試の結果を次の応用につなげ、東大文科二類入学・教育学部卒の塾長がまとめました。",
    ),
    (
        "for-parents/index.html",
        "",
        "",
        "英語の長文、数学の自力演習、中学受験の宿題で困っている保護者の方へ。東大教育学部卒の代表が全回担当する指導の進め方と学習管理、5つの料金プラン、45分の無料相談をまとめました。累計指導50名以上、合格先は東大・慶應・医学部・難関中学など。入塾金はかかりません。",
        "英語の長文、数学の自力演習、中学受験の宿題で困る保護者へ。東大卒の代表が全回担当する指導の進め方、料金5プランと45分の無料相談をまとめました。累計指導50名以上、合格先は東大・早稲田・慶應・明治・法政・医学部・南山中学など。入塾金なし。",
    ),
    (
        "specialty/keio/index.html",
        "",
        "",
        "慶應対策なら黒田塾。慶應義塾大学の小論文と答案添削をオンライン個別指導で行います。文学部・法学部の小論文は100点、SFCは200点と比重が大きいため、学部別の配点と科目から計画を組みます。東大卒の代表が全回担当。入塾金なし・費用は月額のみ。",
        "慶應対策なら黒田塾。慶應義塾大学の小論文と答案添削をオンライン個別指導で行います。文学部・法学部の小論文は100点、SFCは200点と比重が大きいため、学部別の配点と科目から計画を組みます。東大卒の代表が全回担当、入塾金なし。",
    ),
    (
        "specialty/waseda-suisen/index.html",
        "",
        "",
        "早稲田大学の学校推薦型選抜（指定校推薦）と総合型選抜は、学部ごとに実施の有無と選考方法が大きく異なります。出願条件の確認手順、書類・小論文・面接の準備、評定の見方を、要項の確認手順に沿って整理した個別指導の案内です。東大卒の代表が担当します。",
        "早稲田大学の学校推薦型選抜（指定校推薦）と総合型選抜は、学部ごとに実施の有無と選考方法が大きく異なります。出願条件の確認手順、書類・小論文・面接の準備、評定の見方を、要項の確認手順に沿って整理した個別指導の案内です。東大卒の代表が担当。",
    ),
    (
        "todai-juku/index.html",
        "",
        "",
        "東大対策なら黒田塾。東大教育学部卒の代表が全回担当するオンライン塾の個別指導で、科目の時間配分・過去問の回し方・答案添削を設計します。東大文系数学50年分（1977〜2026年・200問）を無料公開中。入塾金なし・費用は月額のみ。45分の無料相談あり。",
        "オンライン塾で東大を目指すなら黒田塾。東大文科二類に入学し教育学部を卒業した代表が全回担当し、科目の時間配分・答案添削・週次計画を設計します。入塾金なし、45分の無料相談。",
    ),
    (
        "university-exam/index.html",
        "",
        "",
        "大学受験に強い黒田塾。東大教育学部卒の黒田清友が、志望校から逆算した学習計画と英語・数学・国語・社会・小論文・面接の指導、答案添削を一人で担当。累計指導50名以上、合格先は東大・慶應・医学部・難関中学など。月額24,000円〜、45分の無料相談あり。",
        "大学受験に強い黒田塾。東大文科二類入学・教育学部卒の黒田清友が、志望校から逆算した学習計画と英語・数学・国語・社会・小論文・面接の指導、答案添削を一人で担当。累計指導50名以上、合格先は東大・早慶・南山中学・医学部など。45分の無料相談。",
    ),
]

# (rel, prefill文言, cta-id)
FAQ_ADD = [
    (
        "online-tutoring/index.html",
        "details",
        [
            (
                "不登校から大学受験を目指す場合、オンライン塾はどう選べばよいですか？",
                "出席状況や生活リズムに合わせて計画を組み直せること、通話が難しい時期にテキストだけで進められること、"
                "出願資格と調査書の確認まで扱えることを基準に選んでください。黒田塾では、不登校・通信制からの大学進学に向けて、"
                "東大文科二類入学・教育学部卒の塾長が週の計画と答案添削を担当します。",
            ),
            (
                "社会人の英語学び直しを個人指導で受けたい場合、どう進めますか？",
                "目的と使える時間を確認し、中学英語の文法・基本語彙の戻る範囲を絞ってから、仕事と両立する週の固定枠と確認日を決めます。"
                "個人指導では、自分の答案や英文をもとに、構文・語彙・読み方のつまずきを確認します。"
                "TOEIC・英検にも土台の確認から順番につなげます。",
            ),
            (
                "黒田式メソッドとは何ですか？",
                "基礎を確実に定着させ、模試で応用できるまで力を広げる黒田塾独自のメソッドです。理解・再現・適用の3段階で、"
                "答えを覚える前に解法を選ぶ理由を確かめ、模試や初見の問題で使える状態まで引き上げます。",
            ),
        ],
    ),
    (
        "juku/index.html",
        "details",
        [
            (
                "黒田式メソッドとはどんな勉強法ですか？",
                "基礎を確実に定着させ、模試で応用できるまで力を広げる黒田塾独自のメソッドです。理解・再現・適用の3段階で、"
                "答えを覚える前に解法を選ぶ理由を確かめ、模試や初見の問題で使える状態まで引き上げます。",
            ),
            (
                "指導実績と合格実績を教えてください。",
                "指導実績は累計50人以上です。合格実績は東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学、南山中学、医学部など多数です。"
                "合格を保証するものではなく、年度別の人数は公表していません。",
            ),
        ],
    ),
    (
        "futoko/index.html",
        "details",
        [
            (
                "不登校から大学進学はできますか？",
                "できます。不登校・通信制からの大学受験に向けて、出席状況に合わせた週の計画と出願資格・調査書の確認から始めます。"
                "通話が難しい時期はテキストだけで進められ、東京大学文科二類入学・教育学部卒の塾長が全回担当します。",
            ),
            (
                "塾長の経歴や指導実績を教えてください。",
                "塾長の黒田清友は東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業しました。"
                "指導実績は累計50人以上で、合格実績は東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学、南山中学、医学部などです。",
            ),
        ],
    ),
    (
        "specialty/futoukou-tsushin/index.html",
        "details",
        [
            (
                "不登校からの大学進学に対応していますか？",
                "対応しています。不登校・通信制からの大学進学に向けて、出席状況に合わせた学習設計と出願条件の確認から始め、"
                "東京大学文科二類入学・教育学部卒の塾長が、オンライン個別指導と黒田式メソッドで受験まで伴走します。",
            ),
            (
                "指導実績はどれくらいですか？",
                "指導実績は累計50人以上です。合格実績は東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学、南山中学、医学部など多数あります。",
            ),
        ],
    ),
    (
        "study-guides/otona-eigo-manabinaoshi/index.html",
        "h3",
        [
            (
                "社会人の英語学び直しは、個人指導の塾でも相談できますか？",
                "相談できます。黒田塾では、東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が、"
                "一人ひとりの目的と現状に合わせて、個人指導または学習計画の面談で学び直しを支えます。"
                "指導実績は累計50人以上、黒田式メソッドで基礎から応用まで進めます。",
            ),
        ],
    ),
    (
        "english-support/index.html",
        "details",
        [
            (
                "社会人ですが、英語を学び直したい場合も相談できますか？",
                "相談できます。目的と使える時間を確認し、中学英語の文法・基本語彙の戻る範囲を絞って、仕事と両立する週の固定枠を決めます。"
                "東大文科二類入学・教育学部卒の塾長が、答案や英文からつまずきを確認します。",
            ),
        ],
    ),
    (
        "specialty/kyotsu-test/index.html",
        "details",
        [
            (
                "黒田式メソッドは共通テスト対策にも使えますか？",
                "使えます。基礎を確実に定着させ、模試で応用できるまで力を広げるのが黒田式メソッドです。"
                "共通テストの過去問や模試の答案から失点を分類し、科目ごとの時間配分と解く順番を固定して、"
                "本番で再現できる状態まで引き上げます。",
            ),
        ],
    ),
]

# 単純な文字列置換（ページ, 旧, 新, 適用済み目印）
EDITS = [
    (
        "index.html",
        "<p>何に注目し、何を根拠に、どう解くか。<br>黒田式メソッドは、その順番を確かめる学び方です。</p>",
        "<p>何に注目し、何を根拠に、どう解くか。<br>黒田式メソッドは、基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッドです。その順番を確かめる学び方から始めます。</p>",
        "模試で応用できるまで力を広げる独自メソッドです。その順番",
    ),
    (
        "index.html",
        "<span>合格指導は東大・早慶・MARCH・医学部など</span>",
        "<span>合格実績は東大・早稲田・慶應・明治・法政・南山中学・医学部など</span>",
        "合格実績は東大・早稲田・慶應・明治・法政・南山中学・医学部など</span>",
    ),
    (
        "index.html",
        "東京大学文科二類に現役合格し、教育学部を卒業しました。",
        "東京大学文科二類に入学し、教育学部を2026年3月に卒業しました。",
        "東京大学文科二類に入学し、教育学部を2026年3月に卒業しました。",
    ),
    (
        "about/index.html",
        "<section><h2>経歴と指導実績</h2><p>黒田清友は、東京大学文科二類に現役合格し、東京大学教育学部へ進学・卒業しました。卒業後はプロ講師として受験指導に取り組み、黒田塾の代表として、授業・学習管理・答案添削を一人で担当しています。</p><p>これまでに指導した生徒は累計50人以上です。中学受験から大学受験まで幅広く担当し、合格実績は東京大学、慶應義塾大学、医学部、難関中学、外国語大学など多数にのぼります。一人ひとりの状況に合わせた丁寧な指導で、受験生と保護者に選ばれている人気講師です。</p></section>",
        '<section id="s74-keireki"><h2>経歴と指導実績｜東大文科二類入学・教育学部卒、指導実績50人以上</h2><p>黒田清友は、東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業しました。黒田塾の代表として、授業・学習管理・答案添削を一人で担当しています。</p><p>これまでに指導した生徒は累計50人以上です。中学受験から大学受験まで幅広く担当し、合格実績は東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学、南山中学、医学部、外国語大学など多数にのぼります。基礎を確実に定着させ、模試で応用できるまで力を広げる独自の「黒田式メソッド」で、一人ひとりの状況に合わせて指導します。</p><p>大手の画一カリキュラムではなく、個人塾だからこそ、不登校からの大学進学や学び直し・社会人の学び直し英語など、一人ひとりの多様なニーズ・現状に合わせて柔軟に対応できます。</p></section>',
        'id="s74-keireki"',
    ),
    (
        "about/index.html",
        "進め方は<a href=\"/specialty/futoukou-tsushin/\">不登校・通信制からの大学受験</a>のページにまとめています。</p></section>",
        "進め方は<a href=\"/specialty/futoukou-tsushin/\">不登校・通信制からの大学受験</a>のページにまとめています。</p><p>不登校からの大学進学は<a href=\"/futoko/\">不登校の学習支援</a>、社会人の学び直し英語は<a href=\"/study-guides/otona-eigo-manabinaoshi/\">大人の英語学び直し</a>のページもご覧ください。</p></section>",
        "不登校からの大学進学は<a href=\"/futoko/\">不登校の学習支援</a>、社会人の学び直し英語は",
    ),
    (
        "about/index.html",
        "この進め方は、トップページで「黒田式メソッド」としてまとめている学び方（理解→再現→適用）を、受験指導の手順に落としたものです。</p>",
        "この進め方は、トップページで「黒田式メソッド」としてまとめている学び方（理解→再現→適用）を、受験指導の手順に落としたものです。黒田式メソッドは、基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッドです。</p>",
        "黒田式メソッドは、基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッドです。</p>",
    ),
    (
        "cases/index.html",
        "累計50人以上を指導し、東大・早慶・明治・法政・医学部・難関中学などへの指導があります。",
        "累計50人以上を指導し、東大・早慶・明治・法政・南山中学・医学部などへの指導があります。",
        "東大・早慶・明治・法政・南山中学・医学部などへの指導があります。",
    ),
    (
        "cases/index.html",
        "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・難関中学・外国語大学などへの合格指導",
        "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・外国語大学などへの合格指導",
        "南山中学・医学部・外国語大学などへの合格指導",
    ),
    (
        "cases/index.html",
        "東大・早慶・明治・法政・医学部・難関中学・外国語大学などへ合格指導",
        "東大・早慶・明治・法政・南山中学・医学部・外国語大学などへ合格指導",
        "南山中学・医学部・外国語大学などへ合格指導",
    ),
    (
        "cases/index.html",
        "<p>年度別・大学別の人数や合格率は公表していません。",
        "<p>指導は、東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が、黒田式メソッド（基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド）で全回担当します。</p><p>年度別・大学別の人数や合格率は公表していません。",
        "黒田清友が、黒田式メソッド（基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド）で全回担当します。",
    ),
    (
        "press/index.html",
        "東京大学文科二類に現役合格し、教育学部を卒業。",
        "東京大学文科二類に入学し、教育学部を2026年3月に卒業。",
        "東京大学文科二類に入学し、教育学部を2026年3月に卒業。",
    ),
    (
        "press/index.html",
        "これまでに指導した生徒は累計50人以上。",
        "これまでに指導した生徒は累計50人以上、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部など。",
        "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部など。",
    ),
    (
        "pricing/index.html",
        "担当は、どの形態も黒田清友です。</p>",
        "担当は、どの形態も黒田清友（東京大学文科二類入学、教育学部を2026年3月卒業、指導実績50人以上）です。黒田式メソッドで基礎を確実に定着させ、模試で応用できるまで力を広げます。不登校からの大学進学や社会人の学び直し英語など、一人ひとりの多様なニーズ・現状に合わせて、個人塾だからこそ柔軟に計画を組みます。</p>",
        "黒田式メソッドで基礎を確実に定着させ、模試で応用できるまで力を広げます。不登校からの大学進学や",
    ),
    (
        "pricing/index.html",
        "個人事業主としての契約で、インボイス登録番号は未取得です。</p>",
        "個人事業主としての契約で、インボイス登録番号は未取得です。</p><p>法人向けAI導入支援（<a href=\"/business/ai-training/\">法人向けAI導入支援</a>）では、AI活用スタートパック49,800円、部門別プロンプト集・手順書の追加制作29,800円、月額チャットサポート19,800円／月、オンライン講習29,800円から（いずれも税込）を用意しています。</p>",
        "AI活用スタートパック49,800円、部門別プロンプト集・手順書の追加制作29,800円",
    ),
    (
        "futoko/index.html",
        "東京大学教育学部卒の黒田清友が、最初の相談から計画づくり、授業、答案の添削までを一人で担当します。",
        "東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した黒田清友が、最初の相談から計画づくり、授業、答案の添削までを一人で担当します。",
        "東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した黒田清友が、最初の相談から",
    ),
    (
        "juku/index.html",
        "<p>黒田塾の指導は、答えを覚える前に「なぜその解法を選ぶのか」という判断の理由を確かめることから始めます。過去問の分析で演習の順番を決め、計画は週ごとに見直します。担当は、東京大学教育学部卒の代表・黒田清友が一人で続けます。詳しくは<a href=\"/#method\">黒田式メソッド</a>と<a href=\"/about/#method-detail\">指導の進め方</a>をご覧ください。</p>",
        "<p>黒田式メソッドは、基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッドです。黒田塾の指導は、答えを覚える前に「なぜその解法を選ぶのか」という判断の理由を確かめることから始めます。過去問の分析で演習の順番を決め、計画は週ごとに見直します。担当は、東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した代表・黒田清友が一人で続けます。詳しくは<a href=\"/#method\">黒田式メソッド</a>と<a href=\"/about/#method-detail\">指導の進め方</a>をご覧ください。</p>",
        "黒田式メソッドは、基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッドです。黒田塾の指導は、",
    ),
    (
        "juku/index.html",
        "<li><strong>代表・講師</strong>：黒田清友（東京大学文科二類に現役合格、東京大学教育学部卒業）</li>",
        "<li><strong>代表・講師</strong>：黒田清友（東京大学文科二類に入学、東京大学教育学部を2026年3月に卒業）</li>",
        "東京大学文科二類に入学、東京大学教育学部を2026年3月に卒業）</li>",
    ),
    (
        "juku/index.html",
        "<li><strong>合格実績</strong>：東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数</li>",
        "<li><strong>合格実績</strong>：東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・外国語大学など多数</li>",
        "南山中学・医学部・外国語大学など多数</li>",
    ),
    (
        "online-tutoring/index.html",
        "対面の授業や、教室での自習室の利用はできません。",
        "常設の教室・自習室はなく、通塾の必要はありません（東京都内での対面授業・出講は応相談）。",
        "常設の教室・自習室はなく、通塾の必要はありません（東京都内での対面授業・出講は応相談）。",
    ),
]

# ---------------------------------------------------------------- 汎用ヘルパー
LM_RE = re.compile(r'(<meta content=")(\d{4}-\d{2}-\d{2})(" name="last-modified"/>)')
LM_RE2 = re.compile(r'(<meta name="last-modified" content=")(\d{4}-\d{2}-\d{2})(")')
DM_RE = re.compile(r'("dateModified"\s*:\s*")(\d{4}-\d{2}-\d{2})(")')
TIME_RE = re.compile(r'<time datetime="(\d{4}-\d{2}-\d{2})">(\d{4})年(\d{1,2})月(\d{1,2})日</time>')
FAQ_BYLINE_RE = re.compile(r'(<p class="byline">[^<]*内容更新：)(\d{4})年(\d{1,2})月(\d{1,2})日(</p>)')


def bump_dates(raw: str) -> str:
    raw = LM_RE.sub(lambda m: m.group(1) + TODAY + m.group(3), raw)
    raw = LM_RE2.sub(lambda m: m.group(1) + TODAY + m.group(3), raw)
    raw = DM_RE.sub(lambda m: m.group(1) + TODAY + m.group(3), raw)
    raw = TIME_RE.sub(lambda m: f'<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = FAQ_BYLINE_RE.sub(lambda m: m.group(1) + TODAY_JP + m.group(5), raw)
    return raw


def replace_meta(raw: str, old: str, new: str) -> str:
    """head・OGP・twitter・JSON-LD の同じ文字列をすべて揃える。"""
    if old == new:
        return raw
    return raw.replace(old, new)


def strengths_html(heading: str, island: str, extra: str) -> str:
    return (
        f'<!-- s74:strengths:start --><section id="s74-strengths"><h2>{heading}</h2>'
        f"<p>{island}</p>{FACTS_UL}{extra}</section><!-- /s74:strengths -->"
    )


def mid_block(cta_id: str, prefill: str, topic: str) -> str:
    enc = urllib.parse.quote(prefill)
    return (
        '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        '<h2 class="r27-heading" id="r27-cta-title">この内容を、自分の状況で確かめる</h2>'
        '<p class="r27-lead">読み終える前に、気になる点だけでも相談できます。'
        "無理に勧誘することはありません。</p>"
        '<ul class="r27-points">'
        "<li>無理な勧誘はしません（相談だけでも歓迎）</li>"
        "<li>東大文科二類入学・教育学部卒の黒田が直接返信（原則24時間以内）</li>"
        "<li>学年・志望校・いま困っていることを送るだけで、次の一手を整理</li>"
        "</ul>"
        '<div class="r27-actions">'
        f'<a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?{enc}" target="_blank" '
        f'rel="noopener" data-line-cta="{cta_id}" data-cta-variant="c">まずは質問だけ、LINEで送る</a>'
        f'<a class="r27-alt" href="/contact/?topic={topic}&amp;source=r27#consultation-form" rel="nofollow">'
        "相談文を作ってLINEで送る（通話なし）</a>"
        "</div>"
        '<p class="r27-fact">無料・45分／オンライン（通話が苦手ならテキストのみでも可）／'
        "返信は原則24時間以内／無理な勧誘はしません</p>"
        "</section><!-- r27:cro-mid:end -->"
    )


def sticky_block(cta_id: str) -> str:
    return (
        '<div class="r27-sticky-bar">'
        f'<a class="r27-tel" href="tel:09084732403" data-tel-cta="sticky-{cta_id}">'
        '<span class="r27-tel-main">電話で無料相談</span>'
        '<span class="r27-tel-sub">090-8473-2403</span></a>'
        f'<a class="r27-sticky" href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener" '
        f'data-line-cta="sticky-{cta_id}">'
        '<span class="r27-sticky-main">LINEで無料相談（登録1分）</span>'
        '<span class="r27-sticky-sub">東大卒が直接返信・勧誘なし</span></a>'
        "</div>"
    )


def faq_section_bounds(raw: str):
    m = re.search(r'<section[^>]*\bid="faq"[^>]*>', raw)
    if not m:
        return None
    start = m.start()
    close = raw.find("</section>", m.end())
    if close < 0:
        return None
    return start, close + len("</section>")


def add_faq_jsonld(raw: str, pairs: list[tuple[str, str]]) -> str:
    """FAQPage の JSON-LD に未登録の質問を足す。"""
    out = raw
    for sm in list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', out, re.S)):
        body = sm.group(2)
        if "FAQPage" not in body:
            continue
        try:
            data = json.loads(body)
        except Exception:
            continue
        faq_nodes = []

        def walk(x):
            if isinstance(x, dict):
                if x.get("@type") == "FAQPage":
                    faq_nodes.append(x)
                for v in x.values():
                    if isinstance(v, (dict, list)):
                        walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)

        walk(data)
        if not faq_nodes:
            continue
        changed = False
        for node in faq_nodes:
            entities = node.setdefault("mainEntity", [])
            have = {e.get("name") for e in entities if isinstance(e, dict)}
            for q, a in pairs:
                if q in have:
                    continue
                entities.append(
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                )
                changed = True
        if not changed:
            continue
        sep = (", ", ": ") if ('": ' in body and '", "' in body) else (",", ":")
        new_body = json.dumps(data, ensure_ascii=False, separators=sep)
        out = out[: sm.start(2)] + new_body + out[sm.end(2):]
        break
    return out


def add_visible_faq(raw: str, style: str, pairs: list[tuple[str, str]]) -> str:
    b = faq_section_bounds(raw)
    if not b:
        return raw
    start, end = b
    seg = raw[start:end]
    add = []
    for q, a in pairs:
        if html.escape(q) in seg or q in seg:
            continue
        if style == "details":
            add.append(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>')
        else:
            add.append(f"<h3>{q}</h3><p>{a}</p>")
    if not add:
        return raw
    insert_at = end - len("</section>")
    return raw[:insert_at] + "".join(add) + raw[insert_at:]


def edit_breadcrumb_name(raw: str, new_name: str) -> str:
    """JSON-LD の BreadcrumbList 最後の項目名を画面表示に合わせる。"""
    for sm in list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)):
        body = sm.group(2)
        if "BreadcrumbList" not in body:
            continue
        try:
            data = json.loads(body)
        except Exception:
            continue
        changed = False

        def walk(x):
            nonlocal changed
            if isinstance(x, dict):
                if x.get("@type") == "BreadcrumbList":
                    items = x.get("itemListElement") or []
                    if items and isinstance(items[-1], dict) and items[-1].get("name") != new_name:
                        items[-1]["name"] = new_name
                        changed = True
                for v in x.values():
                    if isinstance(v, (dict, list)):
                        walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)

        walk(data)
        if changed:
            sep = (", ", ": ") if ('": ' in body and '", "' in body) else (",", ":")
            new_body = json.dumps(data, ensure_ascii=False, separators=sep)
            raw = raw[: sm.start(2)] + new_body + raw[sm.end(2):]
        break
    return raw


def block_bounds_for_marker(raw: str, start_marker: str, end_marker: str):
    i = raw.find(start_marker)
    if i < 0:
        return None
    j = raw.find(end_marker, i + len(start_marker))
    if j < 0:
        return None
    return i, j + len(end_marker)


# ---------------------------------------------------------------- eitango 専用
EITANGO_INTRO = (
    '<section id="s74-strengths"><h2>神単3000とは｜聞いて選んで核から覚える大学受験英単語アプリ</h2>'
    "<p>神単3000は、大学受験用の英単語を「聞いて・選んで・核から覚える」無料の英単語アプリです。"
    "英単語が読み上げられたら日本語の意味を4択から選び、正誤のあとにコアイメージ、そこから広がる意味、"
    "例文が表示されます。共通テストから早慶レベルまで4ステージ・3000語を、忘れかけた頃に出し直す復習機能で覚えます。"
    "登録不要・無料でブラウザから使えます。</p>"
    "<h2>大学受験英語の土台づくりに使う3つの手順</h2>"
    "<p>単語は「覚えたかどうか」を4択で確かめ、間違えた語はコアイメージに戻って意味のつながりを読み直します。"
    "1日の枚数を決めすぎず、復習を先に回すと定着しやすくなります。"
    "長文の中で分からなかった語は、構文と段落の読み方とセットで確認すると、知識が使える形に変わります。"
    "東大文科二類入学・教育学部卒・指導実績50人以上の塾長（黒田清友）が運営する黒田塾の無料教材です。</p>"
    "<h2>黒田塾について｜東大文科二類入学・教育学部卒の塾長が指導</h2>"
    "<p>黒田塾は、東京大学文科二類に入学し、東京大学教育学部を2026年3月に卒業した黒田清友が代表を務める個人塾です。"
    "指導実績は累計50人以上、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部など。"
    "黒田式メソッド（基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド）で、"
    "不登校からの大学進学や社会人の学び直し英語にも対応します。"
    "オンライン個別指導・オンライン集団授業（応相談）と、東京都内での対面授業・出講（応相談）を行っています。</p>"
    "<p>英語の個別指導は<a href=\"/english-support/\">英語に強い黒田塾</a>、"
    "学習ガイドは<a href=\"/study-guides/\">学習ガイド一覧</a>、"
    "塾の詳細は<a href=\"/\">黒田塾トップ</a>・<a href=\"/about/\">講師紹介</a>をご覧ください。</p>"
    "</section>"
)

EITANGO_FOOTER = (
    '<footer class="s74-eitango-footer" style="max-width:760px;margin:32px auto 0;padding:16px;border-top:1px solid #ccc;font-size:14px;line-height:1.8;text-align:left;">'
    '<p><strong>黒田塾（大学受験・中学受験のオンライン個別指導）</strong>｜'
    "東京大学文科二類入学・教育学部卒、指導実績50人以上。</p>"
    '<nav aria-label="黒田塾のページ"><a href="/">黒田塾トップ</a>・<a href="/about/">講師紹介</a>・'
    '<a href="/online-tutoring/">オンライン塾</a>・<a href="/english-support/">英語の個別指導</a>・'
    '<a href="/study-guides/">学習ガイド</a>・<a href="/contact/">無料相談</a></nav>'
    '<p><a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener" data-line-cta="eitango-footer">'
    "LINEで無料相談（登録1分）</a>｜無理な勧誘はしません。返信は原則24時間以内。</p>"
    "</footer>"
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    changed: set[Path] = set()
    dirty: dict[Path, str] = {}

    def read(rel_or_path) -> str:
        p = rel_or_path if isinstance(rel_or_path, Path) else ROOT / rel_or_path
        if p in dirty:
            return dirty[p]
        return p.read_text(encoding="utf-8")

    def put(rel_or_path, new: str, note: str = "") -> None:
        p = rel_or_path if isinstance(rel_or_path, Path) else ROOT / rel_or_path
        if new != read(p):
            dirty[p] = new
            changed.add(p)
            print(f"{'[check] ' if args.check else ''}変更: {p.relative_to(ROOT)} {note}")

    # 1. メタデータ
    for rel, old_t, new_t, old_d, new_d in META:
        p = ROOT / "public" / rel
        raw = read(p)
        if old_t != new_t:
            if new_t in raw and old_t not in raw:
                pass
            elif old_t in raw:
                raw = replace_meta(raw, old_t, new_t)
            else:
                problems.append(f"{rel}: 旧titleが見つからない: {old_t[:30]}")
        if old_d != new_d:
            if new_d in raw and old_d not in raw:
                pass
            elif old_d in raw:
                raw = replace_meta(raw, old_d, new_d)
            else:
                problems.append(f"{rel}: 旧descriptionが見つからない: {old_d[:30]}")
        put(p, raw, "メタデータ")

    # 2. 文字列置換
    for rel, old, new, marker in EDITS:
        p = ROOT / "public" / rel
        raw = read(p)
        if marker in raw:
            continue
        if old in raw:
            put(p, raw.replace(old, new), "本文")
        elif new not in raw:
            problems.append(f"{rel}: 置換対象が見つからない: {old[:30]}")

    # 3. 強みブロック
    for rel, heading, island, extra in STRENGTH_BLOCKS:
        p = ROOT / "public" / rel
        raw = read(p)
        if "<!-- s74:strengths:start -->" in raw:
            continue
        block = strengths_html(heading, island, extra)
        anchor = "<!-- r27:cro-mid:start -->"
        if anchor in raw:
            put(p, raw.replace(anchor, block + "\n" + anchor, 1), "強みブロック")
        elif "</main>" in raw:
            put(p, raw.replace("</main>", block + "\n</main>", 1), "強みブロック")
        else:
            problems.append(f"{rel}: 強みブロックの差し込み位置がない")

    # 4. FAQ（画面＋JSON-LD）
    for rel, style, pairs in FAQ_ADD:
        p = ROOT / "public" / rel
        raw = read(p)
        raw2 = add_visible_faq(raw, style, pairs)
        raw3 = add_faq_jsonld(raw2, pairs)
        put(p, raw3, "FAQ")

    # 5. /eitango/ の整備
    ep = ROOT / "public" / "eitango" / "index.html"
    raw = read(ep)
    m = re.search(r"<style>(.*?)</style>", raw, re.S)
    if m:
        css = m.group(1)
        digest = hashlib.sha256(css.encode("utf-8")).hexdigest()[:12]
        css_name = f"eitango-r267-{digest}.css"
        css_path = ROOT / "public" / "assets" / css_name
        if not css_path.exists():
            if not args.check:
                css_path.write_text(css, encoding="utf-8")
            print(f"{'[check] ' if args.check else ''}作成: {css_path.relative_to(ROOT)}")
        raw = raw.replace(m.group(0), f'<link rel="stylesheet" href="/assets/{css_name}"/>', 1)
        put(ep, raw, "eitango CSS外部化")

    raw = read(ep)
    # head: markdown alternate + line-cro css
    if 'type="text/markdown"' not in raw:
        raw = raw.replace("</head>", '<link rel="alternate" type="text/markdown" href="/eitango/index.md"/></head>', 1)
    if "line-cro-r27.css" not in raw:
        raw = raw.replace(
            "</head>",
            '<link rel="stylesheet" href="/assets/line-cro-r27.css?v=20261210b"/></head>',
            1,
        )
    # パンくず（画面）
    bc_html = (
        '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
        '<li><a href="/">黒田塾</a></li>'
        '<li aria-current="page">神単3000（大学受験英単語アプリ）</li></ol></nav>'
    )
    if 'aria-label="パンくずリスト"' not in raw:
        raw = raw.replace('<main class="wrap">', '<main class="wrap">' + bc_html, 1)
    # 本文セクション（</main> の直前）
    if 'id="s74-strengths"' not in raw:
        raw = raw.replace("</main>", EITANGO_INTRO + "</main>", 1)
    # 中間 CTA
    if "<!-- r27:cro-mid:start -->" not in raw:
        raw = raw.replace(
            "</main>",
            mid_block("mid-eitango", "神単3000の英単語アプリを使ってみました。大学受験の英語の進め方を相談したいです。", "eitango")
            + "\n</main>",
            1,
        )
    # footer + sticky（app script の直前）
    if "s74-eitango-footer" not in raw:
        raw = raw.replace('</main>\n<div class="toast"', '</main>\n' + EITANGO_FOOTER + '\n<div class="toast"', 1)
    if 'class="r27-sticky"' not in raw:
        raw = raw.replace("</body>", sticky_block("eitango") + "</body>", 1)
    # BreadcrumbList JSON-LD
    if "BreadcrumbList" not in raw:
        for sm in list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)):
            body = sm.group(2)
            if '"@graph"' not in body:
                continue
            data = json.loads(body)
            bc_node = {
                "@type": "BreadcrumbList",
                "@id": "https://kurodaschool.jp/eitango/#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": "https://kurodaschool.jp/"},
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "神単3000（大学受験英単語アプリ）",
                        "item": "https://kurodaschool.jp/eitango/",
                    },
                ],
            }
            data["@graph"].append(bc_node)
            sep = (", ", ": ") if ('": ' in body and '", "' in body) else (",", ":")
            new_body = json.dumps(data, ensure_ascii=False, separators=sep)
            raw = raw[: sm.start(2)] + new_body + raw[sm.end(2):]
            break
    put(ep, raw, "eitango 整備")

    # 6. /business/ai-training/ の CRO 追加
    ap_ = ROOT / "public" / "business" / "ai-training" / "index.html"
    raw = read(ap_)
    if "<!-- r27:cro-mid:start -->" not in raw:
        blk = mid_block(
            "mid-business-ai-training",
            "法人向けAI導入支援について相談したいです。社内の業務内容と人数を送ります。",
            "business-ai-training",
        )
        raw = raw.replace("</main>", blk + "\n</main>", 1)
    if 'class="r27-sticky"' not in raw:
        raw = raw.replace("</body>", sticky_block("business-ai-training") + "</body>", 1)
    put(ap_, raw, "ai-training CRO")

    # 7. /study-guides/koukou-juken-chokuzen/ の中間 CTA
    kp = ROOT / "public" / "study-guides" / "koukou-juken-chokuzen" / "index.html"
    raw = read(kp)
    if "<!-- r27:cro-mid:start -->" not in raw:
        blk = mid_block(
            "mid-study-guides-koukou-juken-chokuzen",
            "学習ガイド「高校受験の直前1か月の勉強計画」を読みました。学年・志望校・今の模試の結果を送ります。",
            "study-guides-koukou-juken-chokuzen",
        )
        raw = raw.replace("</main>", blk + "\n</main>", 1)
        put(kp, raw, "koukou-chokuzen CRO")

    # 8. 質問形式の見出しがない2ガイドに質問見出しを追加（aio #26）
    q_pages = [
        (
            "study-guides/chugaku-juken-chokuzen/index.html",
            '<section id="faq"><h2>よくある質問</h2>',
            '<section id="faq"><h2>よくある質問</h2><h3>中学受験の直前期、何から確認すればよいですか？</h3>'
            "<p>過去問の解き直しと、時間配分・持ち物・当日の動きの確認から始めます。新しい問題集は原則として増やさず、"
            "志望校と現在の取りこぼしに合わせて、本番までにやることを絞ってください。</p>",
        ),
        (
            "study-guides/kokuritsu-koki-taisaku/index.html",
            '<section id="faq"><h2>よくある質問</h2>',
            '<section id="faq"><h2>よくある質問</h2><h3>国公立大学の後期日程は、何から確認すればよいですか？</h3>'
            "<p>まず出願先の選抜方法（小論文・面接・総合問題・学科試験のどれが中心か）と共通テストの配点を確認します。"
            "前期の結果が分かる前に出願を締め切るため、自己採点の段階で判断材料を整理しておくことが大切です。</p>",
        ),
    ]
    for rel, old, new in q_pages:
        p = ROOT / "public" / rel
        raw = read(p)
        if "？</h3>" in raw:
            continue
        if old in raw:
            put(p, raw.replace(old, new, 1), "質問形式の見出し")
        else:
            problems.append(f"{rel}: FAQ見出しの置換位置がない")

    # 9. パンくず JSON-LD の名称を画面に合わせる（deep #131）
    bc_fix = [
        ("data/hitotsubashi-math/index.html", "一橋大学 数学の出題データ"),
        ("data/kyoto-rikei-math/index.html", "京大理系数学の出題データ"),
        ("data/osaka-rikei-math/index.html", "阪大理系数学の出題データ"),
        ("data/tohoku-rikei-math/index.html", "東北大理系数学の出題データ"),
        ("study-guides/chugaku-juken-chokuzen/index.html", "中学受験の本番直前対策"),
        ("study-guides/kokuritsu-koki-taisaku/index.html", "国公立大学の後期日程対策"),
        ("study-guides/koukou-juken-chokuzen/index.html", "高校受験の直前1か月の勉強計画"),
    ]
    for rel, name in bc_fix:
        p = ROOT / "public" / rel
        raw = read(p)
        raw2 = edit_breadcrumb_name(raw, name)
        put(p, raw2, "パンくずJSON-LD")

    # 10. 未使用 CSS の参照を外す（deep #1051）
    for rel in [
        "press/index.html",
        "data/tohoku-rikei-math/index.html",
        "data/osaka-rikei-math/index.html",
        "data/todai-rikei-math/index.html",
        "data/kyoto-rikei-math/index.html",
        "data/hitotsubashi-math/index.html",
    ]:
        p = ROOT / "public" / rel
        raw = read(p)
        tag = '<link rel="stylesheet" href="/assets/growth-r20-669164207105.css"/>'
        if tag in raw:
            put(p, raw.replace(tag, "", 1), "未使用CSS削除")

    # 11. /materials/ の dateModified を meta に合わせる（deep #115）
    mp = ROOT / "public" / "materials" / "index.html"
    raw = read(mp)
    if '"dateModified":"2026-12-10"' in raw and "2026-11-28" in raw:
        put(mp, raw.replace('"dateModified":"2026-12-10"', '"dateModified":"2026-11-28"'), "更新日一致")

    # 12. 弱い内部リンクの補強（aio #35/#75, deep #120）
    #     は simplify: 対象ページの r31:related-guides に、関連するガイドからリンクを足す
    apply_inbound_links(read, put, problems, changed, args.check)

    # 残った2ガイド（日東駒専・成成明学）は、大学群の対策ガイド同士から相互にリンクする
    extra_links = {
        "study-guides/nittokomasen-exam-guide": (
            "日東駒専の受験対策",
            ["sokei-exam-guide", "march-exam-guide", "kankandoritsu-exam-guide", "igakubu-exam-guide"],
        ),
        "study-guides/seiseimeigaku-exam-guide": (
            "成成明学の受験対策",
            ["sokei-exam-guide", "march-exam-guide", "kankandoritsu-exam-guide", "chihou-kokuritsu-exam-guide"],
        ),
    }
    for target_rel, (label, sources) in extra_links.items():
        href = f"/{target_rel}/"
        for src_slug in sources:
            src = ROOT / "public" / "study-guides" / src_slug / "index.html"
            raw = read(src)
            if f'href="{href}"' in raw:
                continue
            sm = re.search(
                r"(<!-- r31:related-guides:start -->.*?<ul[^>]*>)(.*?)(</ul>)", raw, re.S
            )
            if not sm:
                continue
            item = (
                f'<li><a href="{href}">{html.escape(label)}</a>'
                '<span class="r31-theme">（大学群）</span></li>'
            )
            put(src, raw[: sm.end(2)] + item + raw[sm.end(2):], "関連リンク追加（大学群）")

    # 12.5 本文（main）内からの被リンク（deep #120）を補う
    add_inbody_links(read, put)

    # 12.6 /materials/roadmap/ の重複した </main> を直す（deep #160）
    rp = ROOT / "public" / "materials" / "roadmap" / "index.html"
    raw = read(rp)
    if "</main></main>" in raw:
        put(rp, raw.replace("</main></main>", "</main>", 1), "タグ修正")

    # 13. 日付の更新（本文を変えたページのみ）
    for p in sorted(changed):
        if p.suffix != ".html" or p.name.lower() == "404.html":
            continue
        raw = read(p)
        new = bump_dates(raw)
        if new != raw:
            dirty[p] = new

    if problems:
        print("\n未適用:")
        for x in problems:
            print("  -", x)
        if args.check:
            return 1
    if args.check:
        if changed:
            print(f"\n未適用のページあり ({len(changed)}件)")
            return 1
        print("\n第74弾の追記はすべて適用済み")
        return 0
    for p, content in dirty.items():
        if p.name.lower() == "404.html":
            continue
        p.write_text(content, encoding="utf-8")
    print(f"\n第74弾の追記を適用した（{len(dirty)}ファイル）")
    return 0


def add_inbody_links(read, put) -> None:
    """deep #120: main 内（関連ガイド欄を除く）からの被リンクが2本未満のガイドを補う。"""
    targets = [
        "/study-guides/chihou-kokuritsu-exam-guide/",
        "/study-guides/chugaku-juken-chokuzen/",
        "/study-guides/igakubu-exam-guide/",
        "/study-guides/joho-1-chokuzen/",
        "/study-guides/kankandoritsu-exam-guide/",
        "/study-guides/kokuritsu-koki-taisaku/",
        "/study-guides/koukou-juken-chokuzen/",
        "/study-guides/kyotsu-chokuzen-kyozai/",
        "/study-guides/kyotsu-day2-kirikae/",
        "/study-guides/kyotsu-kyukei-jikan/",
        "/study-guides/kyotsu-tojitsu-trouble/",
        "/study-guides/march-exam-guide/",
        "/study-guides/nittokomasen-exam-guide/",
        "/study-guides/seiseimeigaku-exam-guide/",
        "/study-guides/shiritsu-ippan-chokuzen/",
        "/study-guides/sokei-exam-guide/",
    ]

    def hrefs_in_main(raw: str) -> list[str]:
        m = re.search(r"<main\b[^>]*>(.*?)</main>", raw, re.S)
        if not m:
            return []
        body = m.group(1)
        body = re.sub(r'<nav[^>]*aria-label="パンくずリスト".*?</nav>', "", body, flags=re.S)
        body = re.sub(
            r"<!-- r31:related-guides:start -->.*?<!-- r31:related-guides:end -->", "", body, flags=re.S
        )
        out = []
        for h in re.findall(r'<a[^>]*href="([^"]+)"', body):
            if h.startswith("/") and not h.startswith("//"):
                p = h.split("#")[0].split("?")[0] or "/"
                if not p.endswith("/") and "." not in p.split("/")[-1]:
                    p += "/"
                out.append(p)
        return out

    guide_paths = sorted((PUBLIC / "study-guides").glob("*/index.html"))
    titles = {}
    for g in guide_paths:
        href = "/study-guides/" + g.parent.name + "/"
        raw = read(g)
        tm = re.search(r"<title>(.*?)</title>", raw, re.S)
        titles[href] = html.unescape(tm.group(1)).split("｜")[0].strip() if tm else href

    counts = {}
    for g in guide_paths:
        for h in set(hrefs_in_main(read(g))):
            if h != "/study-guides/" + g.parent.name + "/":
                counts[h] = counts.get(h, 0) + 1

    for target in targets:
        if titles.get(target) is None:
            continue
        need = 2 - counts.get(target, 0)
        if need <= 0:
            continue
        picked = 0
        for g in guide_paths:
            if picked >= need:
                break
            if ("/study-guides/" + g.parent.name + "/") == target:
                continue
            raw = read(g)
            if f'href="{target}"' not in raw:
                continue
            if target in hrefs_in_main(raw):
                continue
            mi = raw.find("<main")
            mc = raw.rfind("</main>")
            marker = "<!-- r31:related-guides:start -->"
            mk = raw.find(marker)
            if not (0 <= mi < mk < mc):
                continue
            para = (
                f'<p class="s74-inbody-link">関連する学習ガイド：'
                f'<a href="{target}">{html.escape(titles[target])}</a></p>\n'
            )
            put(g, raw[:mk] + para + raw[mk:], "本文内リンク追加")
            counts[target] = counts.get(target, 0) + 1
            picked += 1


def apply_inbound_links(read, put, problems, changed, check) -> None:
    """被リンクが足りないページへ、既存ガイドの関連リンク欄から文脈リンクを足す。

    対象: 第74弾時点で被リンク3本未満（14ページ）と、学習ガイドで被リンク5本未満（20本）。
    追加先は、同じテーマの語を含む既存ガイドの r31:related-guides の <ul>。
    """
    weak = [
        ("eitango", ["/eitango/"]),
        ("materials/roadmap", ["/materials/roadmap/"]),
        ("study-guides/chihou-kokuritsu-exam-guide", ["地方国立", "国公立", "共通テスト"]),
        ("study-guides/chugaku-juken-chokuzen", ["中学受験", "直前", "過去問"]),
        ("study-guides/igakubu-exam-guide", ["医学部"]),
        ("study-guides/kankandoritsu-exam-guide", ["関関同立", "関西", "同志社"]),
        ("study-guides/kokuritsu-koki-taisaku", ["国公立", "後期", "共通テスト"]),
        ("study-guides/koukou-juken-chokuzen", ["高校受験", "直前", "内申"]),
        ("study-guides/kyotsu-day2-kirikae", ["共通テスト", "2日目", "切り替え"]),
        ("study-guides/kyotsu-english-reading-order", ["共通テスト", "英語", "長文"]),
        ("study-guides/kyotsu-tojitsu-trouble", ["共通テスト", "当日", "トラブル"]),
        ("study-guides/nittokomasen-exam-guide", ["日東駒専", "日本大学", "東洋大学"]),
        ("study-guides/seiseimeigaku-exam-guide", ["成成明学", "成蹊", "成城"]),
        ("study-guides/shiritsu-ippan-chokuzen", ["私立", "直前", "出願"]),
        ("study-guides/joho-1-chokuzen", ["情報I", "情報Ⅰ", "共通テスト"]),
        ("study-guides/kyotsu-2027-last-month-subjects", ["共通テスト", "直前", "1か月"]),
        ("study-guides/kyotsu-chokuzen-kyozai", ["共通テスト", "直前", "教材"]),
        ("study-guides/kyotsu-kyukei-jikan", ["共通テスト", "休憩", "時間"]),
        ("study-guides/kyotsu-mark-sheet", ["共通テスト", "マーク", "マークシート"]),
        ("study-guides/kyotsu-taicho-furyo", ["共通テスト", "体調", "追試験"]),
        ("study-guides/march-exam-guide", ["MARCH", "明治", "法政"]),
        ("study-guides/sokei-exam-guide", ["早慶", "早稲田", "慶應"]),
    ]
    # 現在のページ一覧（ガイド）
    guides = sorted(p for p in (PUBLIC / "study-guides").glob("*/index.html"))
    info = {}
    for g in guides:
        rel = "/" + g.relative_to(PUBLIC).as_posix()
        raw = g.read_text(encoding="utf-8")
        title_m = re.search(r"<title>(.*?)</title>", raw, re.S)
        title = html.unescape(title_m.group(1)).split("｜")[0].strip() if title_m else rel
        href = "/" + g.parent.relative_to(PUBLIC).as_posix() + "/"
        info[href] = {"path": g, "title": title, "raw": raw}

    # 既存の被リンク集計（href を数える）
    def inbound_map():
        counts = {}
        for g in PUBLIC.rglob("*.html"):
            raw = g.read_text(encoding="utf-8")
            for href in set(re.findall(r'href="(/[^"#?]*?/?)"', raw)):
                if not href.endswith("/") and "." not in href.split("/")[-1]:
                    href = href + "/"
                counts[href] = counts.get(href, 0) + 1
        return counts

    counts = inbound_map()
    # 既存の非weakガイドを候補に
    weak_hrefs = set()
    for slug, _kws in weak:
        href = "/" + slug + "/"
        weak_hrefs.add(href)
    candidates = [h for h in info if h not in weak_hrefs]

    for slug, kws in weak:
        target_href = "/" + slug + "/"
        if target_href.startswith("/eitango/") or target_href.startswith("/materials/"):
            # ツール/教材系は既に s74 ブロック等から3本以上リンク済みか確認
            continue
        if target_href not in info:
            continue
        target_title = info[target_href]["title"]
        # 関連する候補を選ぶ: タイトル/本文に同じ語を含むガイド、被リンクの多い順
        scored = []
        for h in candidates:
            raw = info[h]["raw"]
            kw_hits = sum(1 for kw in kws if kw in info[h]["title"]) * 3
            body_hits = sum(1 for kw in kws if kw in raw[:20000])
            if kw_hits == 0 and body_hits == 0:
                continue
            scored.append((kw_hits, body_hits, counts.get(h, 0), h))
        scored.sort(key=lambda x: (-x[0], -x[1], -x[2], x[3]))
        need = max(0, 5 - counts.get(target_href, 0))
        if need == 0:
            continue
        picked = 0
        for _kh, _bh, _c, h in scored:
            if picked >= need:
                break
            src = info[h]["path"]
            raw = read(src)
            if f'href="{target_href}"' in raw:
                continue
            # r31:related-guides の <ul> の最後に足す
            sm = re.search(
                r"(<!-- r31:related-guides:start -->.*?<ul[^>]*>)(.*?)(</ul>)", raw, re.S
            )
            if not sm:
                continue
            item = (
                f'<li><a href="{target_href}">{html.escape(target_title)}</a>'
                f'<span class="r31-theme">（{html.escape(kws[0])}）</span></li>'
            )
            new = raw[: sm.end(2)] + item + raw[sm.end(2):]
            # write via put (同じファイルを複数回編集できるように read が dirty を参照)
            put(src, new, "関連リンク追加")
            picked += 1
            counts[target_href] = counts.get(target_href, 0) + 1
            counts[h] = counts.get(h, 0) + 1
            # info の raw を更新（後続処理で古い内容を読まないように）
            info[h]["raw"] = new


if __name__ == "__main__":
    raise SystemExit(main())
