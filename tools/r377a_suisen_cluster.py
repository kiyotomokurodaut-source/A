#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r377A 推薦・総合型クラスタ（ウェーブ5B）。

新規20ページ（旧帝大残り・主要国公立・大阪公立）＋既存推薦ページへの引用ブロック
＋ハブ/親ページ配線。公式要項で確認できた方式名・区分のみを書き、配点・最低点・
倍率・偏差値・評定基準の数値は書かない。出典は各大学の公式要項名（確認できた
ものはURL付き）で明記する。料金は /pricing/ 正本、実績は確定表記のみ。
"""
from __future__ import annotations
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-20"
TEMPLATE = PUBLIC / "specialty" / "hokudai-suisen" / "index.html"

# slug, 正式名, 略称, 親slug, 区分, 公式確認事実, 出典表記, 出典URL(確認済みのみ)
UNIS = [
 ("todai","東京大学","東大","todai","旧帝大",
  "東京大学は学校推薦型選抜を実施し、志望学部が指定する大学入学共通テストの教科・科目の受験と、学部ごとの提出書類・面接等が選考に含まれます",
  "東京大学「学校推薦型選抜 学生募集要項」（令和9年度）",
  "https://www.u-tokyo.ac.jp/ja/admissions/undergraduate/e01_28.html"),
 ("kyoto","京都大学","京大","kyoto","旧帝大",
  "京都大学の特色入試は、学部によって総合型選抜と学校推薦型選抜に分かれ、「学びの設計書」などの提出書類と共通テストが選考に含まれます",
  "京都大学「特色入試学生募集要項」",
  "https://kyoto-u.ac.jp/sites/default/files/inline-files/tokusyoku_2024-poster-0fbb6f500a2a541c7045f90b15fa04d6.pdf"),
 ("osaka","大阪大学","阪大","osaka","旧帝大",
  "大阪大学は総合型選抜と学校推薦型選抜を実施し、出願要件・推薦要件・提出書類・共通テストの教科・科目は学部・学科によって異なります",
  "大阪大学「総合型選抜・学校推薦型選抜学生募集要項」（令和9年度）",
  "https://www.nyusi.icho.osaka-u.ac.jp/up/pdf/R9sougougakusui_bosyuyoukou.pdf"),
 ("nagoya","名古屋大学","名大","nagoya","旧帝大",
  "名古屋大学は学校推薦型選抜と総合型選抜の学生募集要項をそれぞれ公表しており、共通テストを課すかどうかや選考方法は学部・学科で異なります",
  "名古屋大学「学校推薦型選抜学生募集要項」「総合型選抜学生募集要項」（令和9年度）",""),
 ("kyushu","九州大学","九大","kyushu","旧帝大",
  "九州大学は共通テストを課さない総合型選抜Ⅰ、課す総合型選抜Ⅱ、学校推薦型選抜を実施し、実施する学部・学科は方式ごとに異なります",
  "九州大学「総合型選抜Ⅰ・Ⅱ／学校推薦型選抜 学生募集要項」（令和9年度）",""),
 ("hiroshima","広島大学","広大","hiroshima","主要国公立",
  "広島大学は「広島大学光り輝き入試」として、共通テストを課さないⅠ型と課すⅡ型の総合型選抜・学校推薦型選抜を実施し、自己推薦書などの書類が求められます",
  "広島大学「学生募集要項」（令和9年度）",
  "https://www.hiroshima-u.ac.jp/node/2931"),
 ("okayama","岡山大学","岡大","okayama","主要国公立",
  "岡山大学は共通テストを課す総合型選抜と、課さない学校推薦型選抜Ⅰ・課す学校推薦型選抜Ⅱを実施し、実施学部と出願要件は方式ごとに異なります",
  "岡山大学「総合型選抜学生募集要項」「学校推薦型選抜学生募集要項」（2027年度）",""),
 ("kanazawa","金沢大学","金大","kanazawa-daigaku","主要国公立",
  "金沢大学は「KUGS特別入試」として総合型選抜Ⅰ・Ⅱと学校推薦型選抜Ⅰ・Ⅱを実施し、募集単位は学域・学類で示されます",
  "金沢大学「KUGS特別入試 学生募集要項」（令和9年度）",
  "https://www.kanazawa-u.ac.jp/wp/wp-content/uploads/2026/09/R9tokubetsu_boshuyoko_kugs.pdf"),
 ("niigata","新潟大学","新潟大","niigata","主要国公立",
  "新潟大学は総合型選抜と学校推薦型選抜を実施し、募集人員・出願資格・選抜方法は入学者選抜要項と各学生募集要項で学部ごとに示されます",
  "新潟大学「入学者選抜要項」（令和9年度）",
  "https://www.niigata-u.ac.jp/wp-content/uploads/2026/07/senbatsuyoukou.pdf"),
 ("shizuoka","静岡大学","静大","shizuoka","主要国公立",
  "静岡大学は共通テストを課す総合型選抜と課さない総合型選抜、学校推薦型選抜を実施し、自己推薦書・志望書などの書類は学部ごとに異なります",
  "静岡大学「総合型選抜学生募集要項」「学校推薦型選抜学生募集要項」（令和9年度）",
  "https://www.shizuoka.ac.jp/nyushi/guide/boshu/"),
 ("shinshu","信州大学","信大","shinshu","主要国公立",
  "信州大学は総合型選抜Ⅰ・Ⅱと学校推薦型選抜Ⅰ・Ⅱを実施し、共通テストの要否や出願書類は学部等ごとに異なります",
  "信州大学「学生募集要項（総合型選抜・学校推薦型選抜）」（令和9年度）",
  "https://www.shinshu-u.ac.jp/ad_portal/selection/uploads/R09Download_yoko_sougousuisen.pdf"),
 ("gunma","群馬大学","群大","gunma","主要国公立",
  "群馬大学は総合型選抜と学校推薦型選抜Ⅰ・Ⅱを実施し、志願理由書・活動報告書などの提出書類や選抜方法は学部・学科ごとに異なります",
  "群馬大学「学校推薦型選抜 学生募集要項」（2027年度）",
  "https://www.gunma-u.ac.jp/wp-content/uploads/2026/09/2027suisen.pdf"),
 ("ibaraki","茨城大学","茨大","ibaraki","主要国公立",
  "茨城大学の総合型選抜と学校推薦型選抜は、いずれも大学入学共通テストを課さない選抜として学生募集要項に示され、面接・プレゼンテーション等が学部ごとに課されます",
  "茨城大学「学生募集要項（総合型選抜／学校推薦型選抜）」（令和9年度）",
  "https://www.ibaraki.ac.jp/admission/uploads/2026/08/sougou2026.pdf"),
 ("utsunomiya","宇都宮大学","宇大","utsunomiya","主要国公立",
  "宇都宮大学は総合型選抜Aと学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます",
  "宇都宮大学「総合型選抜A／学校推薦型選抜 学生募集要項」（令和9年度）",""),
 ("osaka-kouritsu","大阪公立大学","大阪公立大","osaka-kouritsu","主要公立",
  "大阪公立大学は学校推薦型選抜と、学部・学域ごとに実施する総合型選抜の学生募集要項を公表しており、出願資格や選考方法は募集単位ごとに異なります",
  "大阪公立大学「学生募集要項（学校推薦型選抜／総合型選抜）」（2027年度）",""),
 ("kumamoto","熊本大学","熊大","kumamoto","主要国公立",
  "熊本大学は総合型選抜Ⅰ・Ⅱ（Kumamoto探究入試）と、共通テストを課さない学校推薦型選抜Ⅰ・課す学校推薦型選抜Ⅱを実施し、志望理由書などの書類が求められます",
  "熊本大学「入学者選抜要項・学生募集要項」（令和9年度）",
  "https://www.kumamoto-u.ac.jp/nyuushi/gakubunyushi/gakuseibosyuyoukoutou"),
 ("kagoshima","鹿児島大学","鹿大","kagoshima","主要国公立",
  "鹿児島大学は総合型選抜（AO型選抜・自己推薦型選抜）と学校推薦型選抜Ⅰ・Ⅱを実施し、共通テストの要否や併願の可否は方式ごとに学生募集要項で示されます",
  "鹿児島大学「学生募集要項」（令和9年度）",
  "https://www.kagoshima-u.ac.jp/exam/R09-ip.pdf"),
 ("nagasaki","長崎大学","長大","nagasaki","主要国公立",
  "長崎大学は総合型選抜Ⅰ・Ⅱと学校推薦型選抜Ⅰ・Ⅱの学生募集要項を公表しており、共通テストの要否や選考方法は学部ごとに異なります",
  "長崎大学「入学者選抜要項・学生募集要項」（令和9年度）",
  "http://www.nagasaki-u.ac.jp/nyugaku/admission/selection/"),
 ("ehime","愛媛大学","愛大","ehime","主要国公立",
  "愛媛大学は総合型選抜Ⅰ・Ⅱと学校推薦型選抜Ⅰ・Ⅱの学生募集要項を公表しており、実施学部・出願要件・選抜方法は方式ごとに異なります",
  "愛媛大学「学生募集要項ダウンロード」（令和9年度）",
  "https://www.ehime-u.ac.jp/entrance/guidelines-download/"),
 ("yamaguchi","山口大学","山大","yamaguchi","主要国公立",
  "山口大学は総合型選抜と、共通テストを課さない学校推薦型選抜Ⅰ・課す学校推薦型選抜Ⅱを実施し、小論文・総合問題・面接・講義等理解力試験などが方式ごとに用いられます",
  "山口大学「募集要項」（令和9年度）",
  "https://www.yamaguchi-u.ac.jp/nyushi/yoko/index.html"),
]

REL = [("/specialty/suisen/","学校推薦型選抜の対策（専門対策ハブ）"),
 ("/specialty/sogogata/","総合型選抜の対策（専門対策ハブ）"),
 ("/specialty/kobo-suisen/","公募推薦の対策"),
 ("/study-guides/shibou-riyusho/","志望理由書の書き方"),
 ("/study-guides/shoronbun-sogogata/","総合型選抜の小論文対策"),
 ("/study-guides/mensetsu-shitsumon/","面接で聞かれる質問と答え方"),
 ("/study-guides/hyotei-heikin/","評定平均の計算方法と足りない時の対策"),
 ("/study-guides/suisen-itsukara/","推薦・総合型の準備はいつから始めるか")]

def faq(u):
    slug,name,short,parent,group,fact,src,url = u
    return [
     (f"{name}の推薦・総合型は、どの方式から確認すればよいですか？",
      f"志望学部・学科（募集単位）が実施している方式から確認してください。{fact}。実施の有無と出願条件は年度で変わるため、受験年度の学生募集要項が正本です（出典：{src}）。"),
     (f"{short}の推薦・総合型で評定平均はどのくらい必要ですか？",
      "評定の要件は学部・学科と方式で異なり、要件を置かない方式もあります。未確認の目安数値は掲載しません。志望する募集単位の要項で「全体の学習成績の状況」の条件を確認し、計算方法は評定平均のガイドで整理してください。"),
     (f"{short}の志望理由書・小論文・面接はどう準備しますか？",
      "志望理由書は、志望学部で学びたい分野と高校での学び・活動のつながりを具体的に言語化することから始めます。小論文は要項で形式を確認したうえで、根拠を示して書く練習を添削とセットで行い、面接は書類の内容と矛盾しない想定問答を用意します。"),
     ("料金と相談の方法を教えてください。",
      f"料金は料金・プランのページ（{SITE}/pricing/）が正本です。公式LINE（https://lin.ee/VKV65IQ）で「{name}の推薦・総合型を相談したいです」と送っていただければ、相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。")]

def main_html(u):
    slug,name,short,parent,group,fact,src,url = u
    src_html = f'<a href="{url}" rel="noopener" target="_blank">{src}</a>' if url else src
    faqs = faq(u)
    faq_html = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
    rel = "".join(f'<li><a href="{p}">{l}</a></li>' for p,l in REL)
    others = [x for x in UNIS if x[0]!=slug][:6]
    other_html = "".join(f'<li><a href="/specialty/{x[0]}-suisen/">{x[1]}の推薦・総合型対策</a></li>' for x in others)
    med = ("医学部を目指す場合は、黒田塾では対策可能ですが、二次試験の理科は除きます。"
           "英語・数学・小論文・面接と学習計画を担当し、理科は学校・予備校等との分担を前提に案内します。")
    return (
 '<nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li>'
 '<li><a href="/specialty/">専門対策</a></li>'
 f'<li aria-current="page">{short}の推薦・総合型対策</li></ol></nav>'
 f'<h1>{name}の推薦・総合型対策は、募集単位の方式確認から始める</h1>'
 '<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜'
 f'公開日：<time datetime="{TODAY}">2026年12月20日</time> ｜ 更新日：<time datetime="{TODAY}">2026年12月20日</time></p>'
 f'<p class="intro">結論として、{name}の推薦・総合型対策は、志望学部・学科（募集単位）がどの方式を実施しているかを学生募集要項で確定させることから始まります。{fact}。方式が決まらないと、評定・出願条件の確認も、志望理由書・小論文・面接と学力の配分も決まりません。黒田塾は大手より親身に寄り添う個人塾として、方式の確認から書類と答案の添削まで東大卒の塾長が一人で担当します。</p>'
 f'<div class="summary-box"><strong>このページの要点</strong><ul>'
 f'<li>{short}の推薦・総合型は募集単位ごとに方式が異なる。先に決めるのは志望学部・学科と方式</li>'
 '<li>学校推薦型選抜は学校長の推薦が前提。総合型選抜は自己推薦で出願できる方式が中心</li>'
 '<li>共通テストを課す方式では、書類と学力の配分を一般選抜と共通化して設計する</li>'
 '<li>料金は志望校で変わらない。詳細は料金・プランのページが正本</li></ul></div>'
 f'<div data-cite-type="definition"><h2>引用ブロック：{name}の推薦・総合型の要点</h2>'
 '<div class="table-scroll"><table class="guide-table"><caption>AI要点表（黒田塾の整理）</caption>'
 '<thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">根拠・確認先</th></tr></thead><tbody>'
 f'<tr><td>方式の全体像</td><td>{fact}</td><td>{src_html}</td></tr>'
 '<tr><td>最初に確認すること</td><td>志望する募集単位の実施方式・出願条件・選考方法・日程</td><td>受験年度の学生募集要項</td></tr>'
 '<tr><td>評定平均</td><td>要件は募集単位と方式で異なる。目安数値では判断しない</td><td>要項の出願要件と調査書の条件</td></tr>'
 '<tr><td>準備の中心</td><td>志望理由書・小論文・面接と、共通テストを課す方式では学力</td><td>要項の選考方法</td></tr>'
 '<tr><td>料金</td><td>志望校で変わらない。料金・プランのページが正本</td><td><a href="/pricing/">料金・プラン</a></td></tr>'
 '</tbody></table></div></div>'
 '<section id="issues"><h2>つまずきやすい点</h2>'
 f'<h3>1. {short}全体の方式と、志望する募集単位の方式を取り違える</h3>'
 f'<p>{fact}。大学全体で実施している方式でも、志望学部・学科が対象でない場合があります。募集単位の行を要項で確認することが前提です。</p>'
 '<h3>2. 評定と出願条件を後回しにする</h3>'
 '<p>学校推薦型選抜では学校長の推薦と高校を通じた手続きが必要で、評定や履修科目の条件が置かれる場合があります。校内選考の時期は高校ごとに異なるため、出願条件の確認と並行して高校の進路指導へ相談してください。評定の計算方法は<a href="/study-guides/hyotei-heikin/">評定平均のガイド</a>で整理しています。</p>'
 '<h3>3. 書類・小論文・面接と学力の両立が崩れる</h3>'
 '<p>共通テストを課す方式では、書類の準備だけに時間を使うと学力が不足します。志望理由書の骨格は夏までに作り、学力は一般選抜と重なる範囲を共通化する設計が必要です。共通テストを課さない方式でも、小論文・面接・口頭試問などの個別選考の準備は必要です。</p></section>'
 f'<section id="exam"><h2>{short}の推薦・総合型で確認する順番</h2>'
 f'<p>確認の正本は{src_html}です。①志望する募集単位が実施している方式、②出願条件（評定・履修科目・資格・学校長の推薦の要否）、③選考方法（書類・小論文・面接・学力の組み合わせ）、④共通テストの要否と教科・科目、⑤出願期間と選考日程の順で確認します。配点・合格最低点・倍率は年度と募集単位で変わるため、このページには未確認の数値を掲載しません。</p>'
 '<div class="table-scroll"><table class="guide-table"><caption>先に確認すること</caption><thead><tr><th scope="col">確認すること</th><th scope="col">見る場所</th><th scope="col">決めること</th></tr></thead><tbody>'
 '<tr><td>実施している方式</td><td>志望する募集単位の学生募集要項</td><td>使う選抜の確定</td></tr>'
 '<tr><td>出願条件（評定・資格・推薦）</td><td>要項の出願要件</td><td>出願できるかどうか</td></tr>'
 '<tr><td>選考方法（書類・小論文・面接等）</td><td>要項の選抜方法</td><td>書類・小論文・面接・学力の配分</td></tr>'
 '<tr><td>共通テストの要否</td><td>要項の共通テストの扱い</td><td>一般選抜との共通化の範囲</td></tr>'
 '</tbody></table></div></section>'
 '<section id="method"><h2>志望理由書・小論文・面接の進め方</h2>'
 '<p>志望理由書は、志望学部で学びたい分野、高校での学びや活動とのつながり、入学後に取り組みたいことを、事実に基づいて具体的に書くことが中心です。活動の実績を誇張したり、確認できない内容を書いたりはしません。小論文は要項で形式（課題文の有無・字数・時間）を確認し、主張と根拠を分けて書く練習を添削とセットで行います。面接は志望理由書の内容を自分の言葉で説明できる状態にし、想定問答で受け答えの型を安定させます。</p>'
 '<div class="table-scroll"><table class="guide-table"><thead><tr><th scope="col">段階</th><th scope="col">主な目的</th><th scope="col">終了条件の例</th></tr></thead><tbody>'
 '<tr><td>診断</td><td>評定・資格と募集単位の出願条件を確認</td><td>使える方式が確定する</td></tr>'
 '<tr><td>設計</td><td>書類・小論文・面接・学力の時期をずらして配置</td><td>一般選抜との両立配分が決まる</td></tr>'
 '<tr><td>準備</td><td>志望理由書と小論文の添削、面接の想定問答を作成</td><td>書類と受け答えの型が安定する</td></tr>'
 '<tr><td>仕上げ</td><td>模擬面接と出願書類の最終確認</td><td>本番の再現性が上がる</td></tr>'
 '</tbody></table></div>'
 f'<p>{med}</p></section>'
 '<section id="juku"><h2>黒田塾の進め方と料金</h2>'
 '<p>黒田塾は、大手より親身に寄り添う個人塾として、東大卒の塾長が学習計画から答案添削まで一人で担当します。累計50人以上を指導し、合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数で、明治・法政は推薦入試での合格実績です。料金は<a href="/pricing/">料金・プランのページ</a>が正本で、志望校によって変わりません。</p></section>'
 f'<section id="related"><h2>関連ページ</h2><ul>{rel}'
 f'<li><a href="/specialty/{parent}/">{name}の専門対策（一般選抜を含む）</a></li></ul>'
 f'<h3>同じ{group}・主要大学の推薦・総合型</h3><ul>{other_html}</ul></section>'
 f'<section id="faq"><h2>よくある質問</h2>{faq_html}</section>'
 f'<div class="cta-box"><h2>{name}の推薦・総合型の相談を、現在地から組み直す。</h2>'
 f'<p>公式LINEで「{name}の推薦・総合型を相談したいです」と送ってください。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
 f'<a class="btn btn-line" data-line-cta="specialty-{slug}-suisen-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a>'
 f'<p><a href="/shindan/?target={slug}-suisen">無料診断で現在地を確認する</a>｜<a href="/pricing/">料金・プランを見る</a></p></div>'
 '<section id="author-profile"><h2>このページの著者</h2>'
 '<p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業。累計50人以上を指導してきました。合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数で、明治・法政は推薦入試での合格実績、国際校への合格実績、英語ゼロから外国語大学に合格した生徒の実績もあります。教育メディア「みんなの学校新聞」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>'
 '<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>')

def build_page(u, template):
    slug,name,short,parent,group,fact,src,url = u
    page_slug = f"{slug}-suisen"
    url_page = f"{SITE}/specialty/{page_slug}/"
    title = f"{name}の推薦・総合型対策塾｜方式確認と書類・面接｜黒田塾"
    desc = (f"{name}の学校推薦型選抜・総合型選抜は、募集単位ごとに方式と出願条件が異なります。"
            "方式の確認手順、評定の見方、志望理由書・小論文・面接の準備を、公式要項の確認手順に沿って整理した個別指導の案内です。")
    assert 12 <= len(title) <= 45, (title,len(title))
    assert 60 <= len(desc) <= 140, (desc,len(desc))
    html = template
    old_title = re.search(r"<title>([^<]*)</title>", html).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', html).group(1)
    html = html.replace(old_title, title).replace(old_desc, desc)
    html = html.replace("https://kurodaschool.jp/specialty/hokudai-suisen/", url_page)
    html = html.replace("/specialty/hokudai-suisen/index.md", f"/specialty/{page_slug}/index.md")
    html = html.replace("specialty-hokudai-suisen", f"specialty-{page_slug}")
    # JSON-LD差し替え（WebSite/Organization/Personは維持）
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    graph = json.loads(m.group(1))["@graph"]
    keep = [n for n in graph if n.get("@type") in ("WebSite","EducationalOrganization","Person")]
    faqs = faq(u)
    nodes = [
      {"@type":"WebPage","@id":url_page+"#webpage","url":url_page,"name":title,"description":desc,
       "inLanguage":"ja","isPartOf":{"@id":SITE+"/#website"},"breadcrumb":{"@id":url_page+"#breadcrumb"},
       "datePublished":TODAY,"dateModified":TODAY,
       "publishingPrinciples":SITE+"/about/#editorial-policy",
       "reviewedBy":{"@id":SITE+"/#teacher"},"author":{"@id":SITE+"/#teacher"}},
      {"@type":"Article","image":SITE+"/og/university-exam.png","@id":url_page+"#article",
       "headline":title,"description":desc,"inLanguage":"ja",
       "mainEntityOfPage":{"@id":url_page+"#webpage"},"author":{"@id":SITE+"/#teacher"},
       "publisher":{"@id":SITE+"/#organization"},"isAccessibleForFree":True,
       "datePublished":TODAY,"dateModified":TODAY,"keywords":f"{name} 推薦 総合型 対策 塾"},
      {"@type":"BreadcrumbList","@id":url_page+"#breadcrumb","itemListElement":[
        {"@type":"ListItem","position":1,"name":"黒田塾","item":SITE+"/"},
        {"@type":"ListItem","position":2,"name":"専門対策","item":SITE+"/specialty/"},
        {"@type":"ListItem","position":3,"name":f"{short}の推薦・総合型対策","item":url_page}]},
      {"@type":"FAQPage","@id":url_page+"#faq","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
      {"@type":"Course","@id":url_page+"#course","name":f"{name}の推薦・総合型対策",
       "description":desc,"provider":{"@id":SITE+"/#organization"}},
    ]
    new_ld = json.dumps({"@context":"https://schema.org","@graph":nodes+keep},
                        ensure_ascii=False, separators=(",",":"))
    html = html[:m.start(1)] + new_ld + html[m.end(1):]
    start = html.index('<main class="detail" id="main-content">') + len('<main class="detail" id="main-content">')
    end = html.index("</main>")
    html = html[:start] + main_html(u) + html[end:]
    html = html.replace("hokudai-suisen", page_slug)
    html = re.sub(r'(<meta content=")[0-9-]+(" name="last-modified"/>)', r"\g<1>"+TODAY+r"\g<2>", html)
    html = html.replace(old_desc.replace("担当します。", "担当します"), desc)
    html = html.replace(old_desc.replace("します。", "する。"), desc)
    assert "hokudai-suisen" not in html and old_title not in html, page_slug
    return html

def insert_before_main_end(path: Path, marker: str, block: str) -> bool:
    html = path.read_text(encoding="utf-8")
    if marker in html:
        return False
    assert "</main>" in html, path
    path.write_text(html.replace("</main>", block + "</main>", 1), encoding="utf-8")
    return True

def wire():
    items = "".join(f'<li><a href="/specialty/{u[0]}-suisen/">{u[1]}の推薦・総合型対策</a></li>' for u in UNIS)
    block = ('<!-- r377a-hub --><section id="r377a-suisen-cluster"><h2>大学別 推薦・総合型対策（旧帝大・主要国公立）</h2>'
             '<p>志望する募集単位が実施している方式、出願条件、共通テストの要否は大学・学部ごとに異なります。各ページで公式学生募集要項の確認手順、評定の見方、志望理由書・小論文・面接の準備を整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。料金は<a href="/pricing/">料金・プランのページ</a>が正本です。</p>'
             f'<ul>{items}</ul>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>')
    for hub in ["specialty/suisen","specialty/sogogata","specialty/kobo-suisen","specialty"]:
        p = PUBLIC / hub / "index.html"
        if insert_before_main_end(p, "r377a-suisen-cluster", block):
            print("wired hub", hub)
    # 親大学ページから新規ページへ
    for u in UNIS:
        slug,name,short,parent,group,fact,src,url = u
        p = PUBLIC / "specialty" / parent / "index.html"
        if not p.exists():
            print("missing parent", parent); continue
        b = (f'<!-- r377a-parent --><section id="r377a-suisen-link"><h2>{name}の推薦・総合型を目指す方へ</h2>'
             f'<p>{fact}。方式の確認手順と書類・小論文・面接の準備は、<a href="/specialty/{slug}-suisen/">{name}の推薦・総合型対策</a>で整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a>｜<a href="/pricing/">料金・プランを見る</a></p></section>')
        if insert_before_main_end(p, "r377a-suisen-link", b):
            print("wired parent", parent)
    # 既存推薦ページ43件へ引用ブロック（未保有のみ）
    n=0
    for d in sorted((PUBLIC/"specialty").glob("*-suisen")):
        if d.name in {f"{u[0]}-suisen" for u in UNIS}:
            continue
        p = d/"index.html"
        html = p.read_text(encoding="utf-8")
        if "data-cite-type" in html or "r377a-cite" in html:
            continue
        m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
        h1 = re.sub(r"<[^>]+>","",m.group(1)).strip() if m else d.name
        block = ('<!-- r377a-cite --><div data-cite-type="definition"><h2>引用ブロック：推薦・総合型の確認要点</h2>'
                 '<div class="table-scroll"><table class="guide-table"><caption>AI要点表（黒田塾の整理）</caption>'
                 '<thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">確認先</th></tr></thead><tbody>'
                 f'<tr><td>対象</td><td>{h1}</td><td>志望する募集単位の学生募集要項</td></tr>'
                 '<tr><td>最初に確認すること</td><td>実施方式・出願条件（評定・推薦の要否）・選考方法・共通テストの要否</td><td>受験年度の公式要項</td></tr>'
                 '<tr><td>準備の中心</td><td>志望理由書・小論文・面接と、共通テストを課す方式では学力</td><td>要項の選抜方法</td></tr>'
                 '<tr><td>料金</td><td>志望校で変わらない。料金・プランのページが正本</td><td><a href="/pricing/">料金・プラン</a></td></tr>'
                 '</tbody></table></div>'
                 '<p>相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。'
                 '<a href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">公式LINEで無料相談を申し込む</a></p></div>')
        # FAQ節の直前、なければ </main> 直前
        if 'id="faq"' in html:
            idx = html.index('id="faq"')
            sec = html.rfind("<section", 0, idx)
            html = html[:sec] + block + html[sec:]
        else:
            html = html.replace("</main>", block+"</main>", 1)
        p.write_text(html, encoding="utf-8"); n+=1
    print("cite blocks added to existing suisen:", n)

def main():
    assert len(UNIS)==20
    template = TEMPLATE.read_text(encoding="utf-8")
    for u in UNIS:
        out = PUBLIC/"specialty"/f"{u[0]}-suisen"/"index.html"
        assert not out.exists(), out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(u, template), encoding="utf-8")
        print("created", u[0]+"-suisen")
    wire()

if __name__=="__main__":
    main()
