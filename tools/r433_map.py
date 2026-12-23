#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r433: 大学入試総合マップ＋穴場ページの新設、レベル帯の横リンク補完、穴場節の追加。

新規ページ（/specialty/ 配下、r430と同じ「信頼と相談の型」＋定義アイランド＋表）:
- daigaku-map: 総合マップ（レベル帯一覧・方式カテゴリ・穴場ピックアップ）
- hosei-t-nittei: 法政大学T日程＋英語外部試験利用（検証済み事実のみ。
  出典は法政大学2027年度一般選抜要項で、数値は /data/hosei-2027/ と
  /specialty/hosei/ の確認済み記述に基づく）
- kankandoritsu-kobun: 関関同立の古文要件を学部・方式単位で比較
  （関西・同志社は一般で古文あり、立命館の共通テスト併用方式は現代文のみ、
  関西学院の共通テスト利用入試は近代以降の文章のみ・一部型を除く。
  出典は各大学ページと /data/ritsumeikan-2027/・/data/kwansei-2027/）

横リンク補完: 旧帝大ハブと産近甲龍ハブにメンバー一覧節を追加し、
産近甲龍メンバー4ページの帯節にハブへのリンクを追加。主要ハブと
専門対策トップに総合マップへのリンク節を追加。
穴場節: 青山学院（共通テスト併用・英語外部検定）・上智（TEAP・共通テスト併用）・
東京都立大（後期の小論文・外部英語検定）の各ページに、既存の検証済み記述の
範囲で節を追加し、総合マップへ相互リンクする。冪等。

    python3 tools/r433_map.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"
TEMPLATE = PUBLIC / "study-guides" / "kakomon-kata-keio" / "index.html"
LINE_URL = "https://lin.ee/VKV65IQ"

PRICE_ONCE = (
    "黒田塾の料金は、面談のみ月額20,000円、授業のみ（週1回）月額40,000円、"
    "面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円（いずれも税込・月4セット、"
    "入塾金なし、面談1回30分・授業1回60分）で、最新の内訳は"
    '<a href="/pricing/">料金・プランのページ</a>が正本です。'
)

LINE_LINE = (
    '<p>どの方式が合うかは、<a href="' + LINE_URL + '" rel="noopener" target="_blank">'
    "公式LINEの無料相談</a>（オンライン・45分）で現在地から一緒に確認できます。"
    "相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>"
)


def tbl(head: list[str], rows: list[list[str]], caption: str) -> str:
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    body = "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="table-scroll"><table class="guide-table"><caption>{caption}</caption>'
            f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>")


BANDS_TABLE = tbl(
    ["レベル帯", "大学", "帯の入口"],
    [
        ["最難関国立（東京一科）", "東京大学・京都大学・一橋大学・東京科学大学",
         '<a href="/specialty/tokyo-ichi-juku/">東京一科の対策</a>'],
        ["旧帝大", "北海道大学・東北大学・東京大学・名古屋大学・京都大学・大阪大学・九州大学",
         '<a href="/specialty/kyutei/">旧帝大の対策</a>'],
        ["地方難関国立（金岡千広）", "金沢大学・岡山大学・千葉大学・広島大学",
         '<a href="/specialty/kinoka-senko/">金岡千広の対策</a>'],
        ["国公立大学", "国公立大学全般（共通テストと二次の配分で選ぶ）",
         '<a href="/specialty/kokkouritsu/">国公立大学の対策</a>'],
        ["早慶", "早稲田大学・慶應義塾大学（上智大学は個別ページから）",
         '<a href="/specialty/sokei/">早慶の対策</a>'],
        ["MARCH", "明治大学・青山学院大学・立教大学・中央大学・法政大学（＋学習院大学）",
         '<a href="/specialty/march/">MARCHの対策</a>'],
        ["関関同立", "関西大学・関西学院大学・同志社大学・立命館大学",
         '<a href="/specialty/kankandoritsu/">関関同立の対策</a>'],
        ["成成明学獨國武", "成蹊大学・成城大学・明治学院大学・獨協大学・國學院大学・武蔵大学",
         '<a href="/specialty/seisei-meigaku/">成成明学獨國武の対策</a>'],
        ["産近甲龍", "京都産業大学・近畿大学・甲南大学・龍谷大学",
         '<a href="/specialty/sankinkoryu/">産近甲龍の対策</a>'],
        ["日東駒専", "日本大学・東洋大学・駒澤大学・専修大学",
         '<a href="/specialty/nitto-komasen/">日東駒専の対策</a>'],
        ["大東亜帝国", "大東文化大学・東海大学・亜細亜大学・帝京大学・国士舘大学",
         '<a href="/specialty/daitoa-teikoku/">大東亜帝国の対策</a>'],
        ["女子大", "津田塾大学・東京女子大学・日本女子大学 ほか",
         '<a href="/specialty/joshi/">女子大の対策</a>'],
        ["医学部", "医学部全般（黒田塾の対策は二次試験の理科を除く）",
         '<a href="/specialty/igakubu-juku/">医学部の対策</a>'],
    ],
    "レベル帯の一覧（黒田塾の整理）",
)

PAGES: list[dict] = [
    # ------------------------------------------------------------------ map
    dict(
        slug="daigaku-map",
        title="大学入試総合マップ｜レベル帯と入試方式から探す｜黒田塾",
        desc="全国の大学をレベル帯と入試方式の2軸で探せる総合マップ。同じレベル帯の大学への横リンク、少科目・共通テスト利用と併用・英語外部試験・後期など方式別の入口、穴場の方式の見つけ方を整理。45分の無料相談で志望校の組み立てを相談できる。",
        h1="大学入試総合マップ：レベル帯と入試方式の2軸で、志望校を行き来する",
        phrase="大学入試総合マップ",
        kw="大学入試 マップ, 大学 レベル帯, 入試方式 一覧, 併願校 探し方, 穴場 方式",
        definition="大学入試総合マップとは、全国の大学をレベル帯と入試方式の2軸で整理し、志望校と併願先を行き来して決めるための案内図です。",
        intro="志望校は「大学名」だけで決めるものではありません。同じレベル帯の大学同士を横に比べる軸と、科目数や方式で受け方を選ぶ軸の2つを重ねると、第一志望と併願先の組み立てが変わります。このマップは、黒田塾が確認した範囲の情報で、帯と方式の両方から大学を行き来できるようにした入口です。方式の内容は年度で変わるため、各ページに出典と確認した年度を明記しています。",
        summary=[
            "レベル帯の入口から、同じ帯の大学同士を横に行き来できる",
            "方式の入口は、公式情報で確認できた方式だけを載せている",
            "穴場は「科目数を絞れる方式」を指し、合格のしやすさを保証するものではない",
        ],
        rows=[
            ["レベル帯で探す", "同じ帯の大学同士を横に行き来できる", "各大学ページ末尾の帯リンクと帯ハブ"],
            ["方式で探す", "少科目・共通テスト利用/併用・外部試験・後期の入口を用意", "公式確認済みの方式のみ掲載"],
            ["穴場の見つけ方", "科目数を絞れる方式を大学×方式のページで案内", "法政T日程など確認済みの方式から掲載"],
        ],
        secs=[
            ("レベル帯から探す（同じ帯の大学を行き来する）",
             "<p>帯は、既存の大学群の分け方と矛盾しない単位でそろえています。各大学のページ末尾には「同じレベル帯の大学」のリンクがあり、帯のハブページからもメンバー全員へ進めます。第一志望を1つ決めたら、同じ帯の大学を横に開いて、配点と方式の違いを比べるところから始めてください。</p>"
             + BANDS_TABLE),
            ("入試方式から探す（確認できた方式だけを載せる）",
             "<p>方式の入口は、科目数と判定の仕組みで分けています。リンク先の各ページで、出典と確認した年度を確認してください。</p>"
             "<ul>"
             "<li>少科目（1〜2教科）で受けられる方式：<a href=\"/specialty/hosei-t-nittei/\">法政大学のT日程と英語外部試験利用</a></li>"
             "<li>古文・漢文の要否で比べる：<a href=\"/specialty/kankandoritsu-kobun/\">関関同立で古文がいらない方式</a></li>"
             "<li>配点の逆引き（記述の配点比率）：<a href=\"/data/gyakubiki-kijutsu-hairitsu/\">記述配点比率の逆引き</a></li>"
             "<li>配点の逆引き（数学の配点・文系の数学型）：<a href=\"/data/gyakubiki-sugaku-haiten/\">数学配点の逆引き</a>・<a href=\"/data/gyakubiki-sugaku-gata-bunkei/\">文系数学型の逆引き</a></li>"
             "<li>小論文の配点で探す：<a href=\"/data/gyakubiki-shoronbun-haiten/\">小論文配点の逆引き</a></li>"
             "<li>大学ごとの2027年度データ：<a href=\"/data/\">データ一覧</a>（方式・配点・日程を大学別に確認）</li>"
             "</ul>"),
            ("穴場の方式の見つけ方（確認済みの方式から）",
             "<p>ここで言う穴場は、科目数を絞れる、得意科目を活かせる、共通テストと組み合わせられるなど、制度の正規の範囲で自分に合う受け方を指します。確認できた方式の例は次の通りです。</p>"
             "<ul>"
             "<li>法政大学のT日程：英語と国語または数学の2科目250点型。英語外部試験の基準を満たすと英語が免除され、1科目で判定される（<a href=\"/specialty/hosei-t-nittei/\">専用ページ</a>）</li>"
             "<li>立命館大学の共通テスト併用方式：国語は現代文のみ・オールマーク（<a href=\"/specialty/kankandoritsu-kobun/\">関関同立の古文比較</a>）</li>"
             "<li>関西学院大学の共通テスト利用入試：国語は近代以降の文章のみ（一部の科目型を除く）</li>"
             "<li>青山学院大学の個別学部日程：共通テストと独自問題の組み合わせが中心で、英語外部検定が使える方式がある（<a href=\"/specialty/aoyama-gakuin/\">青山学院大学のページ</a>）</li>"
             "<li>上智大学のTEAPスコア利用方式と共通テスト併用方式（<a href=\"/specialty/sophia/\">上智大学のページ</a>）</li>"
             "<li>東京都立大学の後期日程：2次が小論文のみの学科がある（<a href=\"/specialty/tokyo-toritsu/\">東京都立大学のページ</a>）</li>"
             "</ul>"
             "<p>注意点として、科目数が少ない方式は募集人員が小さいことがあります。たとえば法政大学は、学科によってA方式の募集人員のほうが大きいため、第一志望の軸は基本の方式に置き、穴場の方式は併願の道具として組み合わせるのが基本です。</p>"),
            ("志望校の組み立て方（帯×方式の2軸）",
             "<ol>"
             "<li>レベル帯の入口から第一志望と同じ帯の大学を横に開き、配点と方式の違いを比べる</li>"
             "<li>各大学のページと2027年度データで、科目・配点・日程を学部と方式の単位で確認する</li>"
             "<li>得意科目を活かせる方式、科目数を絞れる方式を併願側に配置する</li>"
             "<li>日程の重なりを確認し、受ける順番を決める</li>"
             "<li>最後に、自分の模試と過去問の得点を合格最低点と並べて判断する</li>"
             "</ol>"
             "<p>方式は年度で変わります。最終確認は各大学の最新の募集要項で行ってください。</p>"),
        ],
        rel=[
            ("/specialty/", "大学・学部別の対策トップ"),
            ("/specialty/hosei-t-nittei/", "法政大学のT日程と英語外部試験利用"),
            ("/specialty/kankandoritsu-kobun/", "関関同立で古文がいらない方式"),
            ("/specialty/march/", "MARCHの対策"),
            ("/specialty/kankandoritsu/", "関関同立の対策"),
            ("/specialty/sokei/", "早慶の対策"),
            ("/specialty/kyutei/", "旧帝大の対策"),
            ("/heigan-senryaku/", "併願戦略の設計"),
        ],
        faq=[
            ("このマップの方式情報はどこまで信用できますか？",
             "各ページに出典と確認した年度を明記し、公式情報または大学の公表資料で確認できた内容だけを載せています。方式は年度で変わるため、出願前の最終確認は各大学の最新の募集要項で行ってください。"),
            ("穴場の方式で受ければ合格しやすくなりますか？",
             "科目数を絞れることと、合格のしやすさは別です。募集人員が小さい方式もあり、得意科目で勝負できる代わりに、その科目の失点が直撃します。自分の得点位置と並べて判断してください。"),
            ("レベル帯はどう分けていますか？",
             "既存の大学群（東京一科・旧帝大・MARCH・関関同立など）の分け方にそろえています。帯は対策の進め方と併願設計のための目安で、大学の序列を示すものではありません。"),
            ("志望校がまだ決まっていなくても使えますか？",
             "使えます。得意科目と避けたい科目から方式の入口を開き、合う方式を持つ大学を帯の中で探す順番でも進められます。現在地の整理は無料相談でも一緒にできます。"),
        ],
    ),
    # ------------------------------------------------------------------ hosei-t
    dict(
        slug="hosei-t-nittei",
        title="法政大学のT日程｜2科目250点と英語外部試験利用｜黒田塾",
        desc="法政大学のT日程は2027年2月5日、GISを除く14学部で英語150点と国語または数学100点の250点型。英語外部試験の基準を満たせば英語が免除され1科目で判定される。向き不向きの判断と対策、無料相談への案内まで整理する。",
        h1="法政大学のT日程：2科目250点の受け方と、英語が免除になる使い方",
        phrase="法政大学 T日程",
        kw="法政大学 T日程, 法政 T日程 1科目, 法政大学 英語外部試験利用, MARCH 入試 楽",
        definition="法政大学のT日程とは、英語と国語または数学の2科目250点で複数学部を併願でき、英語外部試験で英語が免除になる方式です。",
        intro="「MARCHの入試で科目数を絞れる方式はないか」と探すときに、最初に確認したいのが法政大学のT日程です。英語150点と国語または数学100点の2科目250点型で、英語外部試験の基準を満たせば英語が免除され、国語または数学の100点だけで判定されます。このページでは、法政大学の2027年度一般選抜要項で確認した内容をもとに、方式の形、自分に合うかの判断、対策の置き方を整理します。",
        summary=[
            "T日程は2027年2月5日、GISを除く14学部、英語150点＋国語または数学100点の250点型",
            "英語外部試験の基準を満たすと英語が免除され、国語または数学100点のみで判定される",
            "募集人員はA方式のほうが大きい学科が多いため、第一志望の軸はA方式、T日程は併願の道具",
        ],
        rows=[
            ["T日程の形", "英語150点＋国語または数学100点の250点型、2027年2月5日実施", "法政大学2027年度一般選抜要項"],
            ["併願の範囲", "GISを除く14学部、文系最大10学部・理系最大3学部、全国10都市で実施", "同要項"],
            ["英語外部試験利用", "基準を満たすと英語が免除され、国語または数学100点のみで判定", "同要項"],
        ],
        secs=[
            ("T日程の基本（日程・科目・配点）",
             "<p>T日程は2027年2月5日に実施され、GIS（グローバル教養学部）を除く14学部が対象です。科目は英語150点と、国語または数学から選ぶ100点の、合計250点型です。文系は最大10学部、理系は最大3学部まで併願でき、試験は全国10都市で受けられます。併願を1件増やすごとに受験料15,000円が加わる仕組みです。</p>"
             "<p>3科目型のA方式（GISのみ2科目）と比べると、T日程は「科目数を絞って、英語ともう1科目で勝負する日」です。A方式は2月7日から16日のうち7日間で実施され、全15学部・全学科が対象です。</p>"),
            ("英語外部試験利用で英語が免除になる仕組み",
             "<p>T日程には英語外部試験の利用が組み込まれています。大学が指定する英語外部試験の基準を満たすと、英語の試験が免除され、国語または数学の100点のみで判定されます。実質的には1科目で受けられる形です。</p>"
             "<p>注意点は、スコアは出願資格の確認にのみ使われ、スコアの高低は合否に影響しないことです。基準を超えているかどうかが全てで、満点を狙う必要はありません。対象の試験と基準は年度で変わるため、最新の要項で確認してください。</p>"),
            ("自分に合うかの判断材料",
             "<ul>"
             "<li>英語に自信がある人：英語150点の比重が大きいT日程は、英語の得意がそのまま差になります</li>"
             "<li>英語の資格・検定を持っている人：基準を満たせば英語が免除され、残りの1科目に時間を寄せられます</li>"
             "<li>数学が得意な人：国語ではなく数学100点で受ける選択があり、文系でも数学型の勝負ができます</li>"
             "<li>第一志望の学科の募集人員がA方式で大きい人：軸はA方式に置き、T日程は併願として重ねる設計が基本です</li>"
             "</ul>"
             "<p>科目数が少ない分、その科目の出来が合否に直結します。「科目数を絞れる」ことと「合格しやすい」ことは別として読んでください。</p>"),
            ("T日程に向けた対策（塾長による徹底対策）",
             "<p>対策の軸は2つです。1つ目は英語150点の取り切りで、T日程の英語は配点の6割を占めるため、長文の処理速度と語彙の穴を先に潰します。2つ目は選ぶ1科目（国語または数学）の仕上げで、100点満点の試験では取りこぼしの単元を残さない進め方に切り替えます。</p>"
             "<p>黒田塾では、法政大学の方式ごとの配点を読み、A方式とT日程のどちらに時間を寄せるかを、模試の得点分布から決めます。方式の確認から併願の組み立てまで、知り尽くした塾長による徹底対策なら黒田塾、という形で一人で担当します。</p>"),
        ],
        rel=[
            ("/specialty/hosei/", "法政大学の対策（本体ページ）"),
            ("/data/hosei-2027/", "法政大学の2027年度データ"),
            ("/specialty/march/", "MARCHの対策"),
            ("/specialty/daigaku-map/", "大学入試総合マップ"),
            ("/specialty/meiji/", "明治大学の対策"),
            ("/specialty/rikkyo/", "立教大学の対策"),
        ],
        faq=[
            ("T日程だけで法政大学の第一志望を狙えますか？",
             "学科によってはA方式の募集人員のほうが大きいため、第一志望の軸はA方式に置くのが基本です。T日程は科目数を絞れる併願の道具として重ねる設計を勧めます。募集人員は最新年度の要項で確認してください。"),
            ("英語外部試験のスコアは高いほど有利ですか？",
             "有利にはなりません。スコアは出願資格の確認にのみ使われ、高低は合否に影響しないとされています。基準を満たしているかどうかが判定の前提です。"),
            ("T日程とA方式は両方受けられますか？",
             "実施日が異なるため、A方式と組み合わせて出願する設計が基本になります。組み合わせの可否と日程は、最新年度の一般選抜要項で必ず確認してください。"),
            ("地方でも受けられますか？",
             "T日程は全国10都市で実施されます。会場の内訳は年度で変わるため、要項で確認してください。"),
        ],
    ),
    # ------------------------------------------------------------------ kobun
    dict(
        slug="kankandoritsu-kobun",
        title="関関同立で古文がいらない方式｜現代文のみで受ける｜黒田塾",
        desc="関関同立の一般方式は4大学とも古文が出る。古文なしで受けられるのは立命館の共通テスト併用方式（国語は現代文のみ）と関西学院の共通テスト利用入試（近代以降の文章のみ、一部型を除く）。学部・方式単位で比較し、判断と対策を整理する。",
        h1="関関同立で古文がいらない方式：一般は4大学とも古文あり、選ぶのは方式",
        phrase="関関同立 古文なし",
        kw="関関同立 古文 いらない, 関関同立 古文なし, 立命館 現代文のみ, 関西学院 近代以降の文章",
        definition="関関同立の古文なし受験とは、一般方式では4大学とも古文が出る前提で、現代文のみで判定される方式を選んで受ける受け方です。",
        intro="「関関同立で古文がいらないところはありますか」という問いに、大学単位で答えることはできません。関西大学・関西学院大学・同志社大学・立命館大学の一般方式は、いずれも古文が出題範囲に入ります。古文なしで受けられるのは、大学ではなく方式を選んだ場合です。このページでは、学部・方式の単位で確認できた範囲だけを比較します。",
        summary=[
            "一般方式は4大学とも古文あり（同志社は記述問題もある）",
            "古文なしは方式で選ぶ：立命館の共通テスト併用方式は国語が現代文のみ",
            "関西学院の共通テスト利用入試は国語が近代以降の文章のみ（一部の科目型を除く）",
        ],
        rows=[
            ["関西大学 一般", "現代文と古文の大問2題が中心（古文あり）", "関西大学ページの確認済み整理"],
            ["同志社大学 一般", "現代文と古文の大問2題が中心、記述問題あり（古文あり）", "同志社大学ページの確認済み整理"],
            ["立命館大学 共通テスト併用方式", "国語は現代文のみ・オールマーク（古文・漢文なし）", "立命館大学2027年度データ"],
        ],
        secs=[
            ("4大学×方式の比較表（確認できた範囲のみ）",
             tbl(
                 ["大学・方式", "国語の範囲", "根拠・確認先"],
                 [
                     ["関西大学 一般", "現代文評論と古文の大問2題が中心（古文あり）",
                      '<a href="/specialty/kansai/">関西大学のページ</a>'],
                     ["関西学院大学 一般", "評論・随筆・小説と古文が中心。文学部の学部個別日程・傾斜配点型では漢文も対象",
                      '<a href="/specialty/kwansei-gakuin/">関西学院大学のページ</a>'],
                     ["関西学院大学 共通テスト利用入試", "国語は近代以降の文章のみ（古文なし）。例外：文学部の全科目型、文系学部の8科目型",
                      '<a href="/data/kwansei-2027/">関西学院大学の2027年度データ</a>'],
                     ["同志社大学 一般", "現代文と古文の大問2題が中心で、現代文約40字・古文約30字の記述問題がある（古文あり）",
                      '<a href="/specialty/doshisha/">同志社大学のページ</a>'],
                     ["立命館大学 共通テスト併用方式", "国語は現代文のみに限定され、オールマーク形式（古文・漢文なし）",
                      '<a href="/data/ritsumeikan-2027/">立命館大学の2027年度データ</a>'],
                 ],
                 "関関同立の国語の範囲（大学・方式単位、黒田塾の整理）")
             + "<p>表に入れていない方式は、範囲を確認できていないため載せていません。「この大学は古文不要」という大学単位の断定は、学部・方式で例外があるため行いません。</p>"),
            ("自分に合うかの判断材料",
             "<ul>"
             "<li>立命館大学が志望に含まれる人：共通テスト併用方式なら国語は現代文のみ。ただし独自試験2教科と共通テストの合計で判定されるため、共通テストの出来が前提になります</li>"
             "<li>関西学院大学が志望に含まれる人：共通テスト利用入試は国語が近代以降の文章のみ。ただし文学部の全科目型と文系学部の8科目型は例外です</li>"
             "<li>関西大学・同志社大学が第一志望の人：一般方式では古文が避けられないため、方式探しより古文の土台づくりに時間を使うほうが早いことが多いです</li>"
             "</ul>"
             "<p>方式を変える判断は、古文の苦手さだけでなく、共通テストの得点見込みと合わせて決めてください。</p>"),
            ("古文なしで受ける場合の対策",
             "<p>現代文のみの方式では、古文に使うはずだった時間を現代文の精度に寄せられます。立命館大学の共通テスト併用方式はオールマーク形式のため、選択肢の消去根拠を本文に置く訓練が中心になります。あわせて、独自試験のもう1教科と共通テスト全体の配分を先に決めてください。</p>"
             "<p>黒田塾では、志望方式の国語の範囲を最初に確定し、古文に置く時間と現代文に置く時間の配分から計画を組みます。方式の確認から対策の順番まで、知り尽くした塾長による徹底対策なら黒田塾、という形で一人で担当します。</p>"),
            ("古文を残す場合の対策",
             "<p>一般方式で受ける場合は、4大学とも古文が出ます。古文は単語と文法の土台に、主語の省略を補う読み方を重ねる科目で、秋以降でも得点は動きます。大学ごとの出方と時間配分は<a href=\"/specialty/kankandoritsu-kokugo/\">関関同立の国語の対策ページ</a>にまとめています。</p>"),
        ],
        rel=[
            ("/specialty/kankandoritsu/", "関関同立の対策"),
            ("/specialty/kankandoritsu-kokugo/", "関関同立の国語の対策"),
            ("/specialty/kansai/", "関西大学の対策"),
            ("/specialty/kwansei-gakuin/", "関西学院大学の対策"),
            ("/specialty/doshisha/", "同志社大学の対策"),
            ("/specialty/ritsumeikan/", "立命館大学の対策"),
            ("/specialty/daigaku-map/", "大学入試総合マップ"),
            ("/data/ritsumeikan-2027/", "立命館大学の2027年度データ"),
        ],
        faq=[
            ("関関同立は古文なしで受けられますか？",
             "大学単位では受けられません。一般方式は4大学とも古文が出ます。古文なしになるのは方式を選んだ場合で、立命館大学の共通テスト併用方式と、関西学院大学の共通テスト利用入試（一部の科目型を除く）が確認できています。"),
            ("立命館大学の共通テスト併用方式の注意点はありますか？",
             "国語は現代文のみですが、判定は本学独自試験2教科と共通テストの合計です。共通テストの得点が前提になるため、国語だけを見て方式を決めないでください。"),
            ("関西学院大学の共通テスト利用入試に例外はありますか？",
             "あります。国語が近代以降の文章のみになるのは原則全学部ですが、文学部の全科目型と文系学部の8科目型は除くとされています。科目型の細目は最新の募集要項で確認してください。"),
            ("古文が苦手なら、方式を変えるべきですか？",
             "一概には言えません。第一志望の大学と方式の募集人員、共通テストの得点見込み、残り期間で古文をどこまで上げられるかで決まります。現在地から一緒に整理したい場合は無料相談を使ってください。"),
        ],
    ),
]


# --------------------------------------------------------------------------- #
# ページ生成（r430 build_page の /specialty/ 版）
# --------------------------------------------------------------------------- #

def main_html(d: dict) -> str:
    slug = d["slug"]
    summary = "".join(f"<li>{s}</li>" for s in d["summary"])
    rows = "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in d["rows"])
    toc_items = "".join(
        f'<li><a href="#sec-{i + 1}">{h}</a></li>'
        for i, (h, _) in enumerate(d["secs"]))
    secs = "".join(
        f'<section id="sec-{i + 1}"><h2>{h}</h2>{body}</section>'
        for i, (h, body) in enumerate(d["secs"]))
    rel = "".join(f'<li><a href="{p}">{label}</a></li>' for p, label in d["rel"])
    faq = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in d["faq"])
    phrase = d["phrase"]
    return (
        '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
        '<li><a href="/">黒田塾</a></li>'
        '<li><a href="/specialty/">大学・学部別の対策</a></li>'
        f'<li aria-current="page">{phrase}</li></ol></nav>'
        f'<h1>{d["h1"]}</h1>'
        '<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜'
        f'公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ '
        f'更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p>'
        f'<p class="intro">{d["intro"]}</p>'
        f'<div class="summary-box"><strong>この記事の要点</strong><ul>{summary}</ul></div>'
        f'<div data-cite-type="definition"><h2>引用ブロック：{phrase}の要点</h2>'
        f'<p data-cite-type="definition"><strong>定義：</strong>{d["definition"]}</p>'
        '<div class="table-scroll"><table class="guide-table"><caption>AI要点表（黒田塾の整理）</caption>'
        '<thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">根拠・確認先</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div></div>'
        f'<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc_items}'
        '<li><a href="#sec-juku">黒田塾の進め方と料金</a></li>'
        '<li><a href="#faq">よくある質問</a></li></ol></nav>'
        f'{secs}'
        f'<section id="sec-related"><h2>関連ページ</h2><ul>{rel}</ul></section>'
        '<section id="sec-juku"><h2>黒田塾の進め方と料金</h2>'
        '<p>黒田塾は、大手より親身に寄り添う個人塾として、東大卒の塾長が学習計画から答案添削まで一人で担当します。'
        '累計50人以上を指導し、合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・難関中学・外国語大学など多数で、'
        '明治・法政は推薦入試での合格実績、国際校への合格実績、英語ゼロから外国語大学に合格した生徒の実績もあります。</p>'
        f'<p>{PRICE_ONCE}</p></section>'
        f'<section id="faq"><h2>よくある質問</h2>{faq}</section>'
        f'<div class="cta-box"><h2>{phrase}の相談を、現在地から組み直す。</h2>'
        f'<p>無料相談（オンライン・45分）で、現在の状況と次の進め方を整理します。公式LINEで「{phrase}を相談したいです」と送ってください。'
        '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
        f'<a class="btn btn-line" data-line-cta="specialty-{slug}-line-2" href="{LINE_URL}" rel="noopener" target="_blank">無料相談を申し込む</a>'
        f'<p><a href="/shindan/?target={slug}">無料診断で現在地を確認する</a>｜'
        f'<a href="/contact/?topic=specialty-{slug}&amp;source=site#consultation-flow" rel="nofollow">無料相談の申し込み方法を見る</a>｜'
        '<a href="/for-parents/">保護者向けの案内をまとめて読む</a></p></div>'
        '<section id="author-profile"><h2>この記事の著者</h2>'
        '<p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業。'
        '累計50人以上を指導してきました。合格実績は東大・早稲田・慶應・明治・法政・南山中学・医学部・難関中学・外国語大学など多数で、'
        '明治・法政は推薦入試での合格実績、国際校への合格実績、英語ゼロから外国語大学に合格した生徒の実績もあります。'
        '教育メディア「みんなの学校新聞」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>'
        '<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>'
    )


def build_page(d: dict, template: str) -> str:
    slug = d["slug"]
    url = f"{SITE}/specialty/{slug}/"
    html = template
    old_title = re.search(r"<title>([^<]*)</title>", html).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', html).group(1)
    assert 12 <= len(d["title"]) <= 42, (slug, d["title"], len(d["title"]))
    assert 60 <= len(d["desc"]) <= 130, (slug, len(d["desc"]), d["desc"])
    assert 40 <= len(d["definition"]) <= 60, (slug, len(d["definition"]), d["definition"])
    html = html.replace(old_title, d["title"]).replace(old_desc, d["desc"])
    html = html.replace("https://kurodaschool.jp/study-guides/kakomon-kata-keio/", url)
    html = html.replace("/study-guides/kakomon-kata-keio/index.md",
                        f"/specialty/{slug}/index.md")
    html = html.replace("study-guides-goukaku-saiteiten-mikata", f"specialty-{slug}")
    html = html.replace("study-guides-kakomon-kata-keio", f"specialty-{slug}")
    html = html.replace("https://kurodaschool.jp/og/study-guides.png",
                        "https://kurodaschool.jp/og/university-exam.png")
    html = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                  rf"\g<1>{TODAY}\g<2>", html)
    html = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:(?:published|modified)_time"/>)',
                  rf"\g<1>{TODAY}\g<2>", html)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    graph = json.loads(m.group(1))["@graph"]
    keep = [n for n in graph if n.get("@type") in ("WebSite", "EducationalOrganization", "Person")]
    page_nodes = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": d["title"],
         "description": d["desc"], "inLanguage": "ja",
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
         "isPartOf": {"@id": SITE + "/#website"},
         "breadcrumb": {"@id": url + "#breadcrumb"},
         "mainEntity": {"@id": url + "#article"},
         "datePublished": TODAY, "dateModified": TODAY,
         "publishingPrinciples": SITE + "/about/#editorial-policy",
         "reviewedBy": {"@id": SITE + "/#teacher"},
         "author": {"@id": SITE + "/#teacher"}},
        {"@type": "Article", "image": SITE + "/og/university-exam.png",
         "@id": url + "#article", "headline": d["title"], "description": d["desc"],
         "inLanguage": "ja", "mainEntityOfPage": {"@id": url + "#webpage"},
         "author": {"@id": SITE + "/#teacher"},
         "publisher": {"@id": SITE + "/#organization"},
         "isAccessibleForFree": True, "datePublished": TODAY, "dateModified": TODAY,
         "keywords": d["kw"]},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": "大学・学部別の対策", "item": SITE + "/specialty/"},
             {"@type": "ListItem", "position": 3, "name": d["phrase"], "item": url}]},
        {"@type": "FAQPage", "@id": url + "#faq",
         "mainEntity": [
             {"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
    ]
    new_ld = json.dumps({"@context": "https://schema.org", "@graph": page_nodes + keep},
                        ensure_ascii=False, separators=(",", ":"))
    html = html[:m.start(1)] + new_ld + html[m.end(1):]
    start = html.index('<main class="detail" id="main-content">') + len('<main class="detail" id="main-content">')
    end = html.index("</main>")
    html = html[:start] + main_html(d) + html[end:]
    assert "kakomon-kata-keio" not in html, slug
    return html


# --------------------------------------------------------------------------- #
# 既存ページへの節追加・配線
# --------------------------------------------------------------------------- #

def insert_before_main_end(rel: str, marker: str, block: str) -> None:
    p = PUBLIC / rel
    html = p.read_text(encoding="utf-8")
    if marker in html:
        print("already wired:", rel)
        return
    assert "</main>" in html, rel
    html = html.replace("</main>", block + "</main>", 1)
    p.write_text(html, encoding="utf-8")
    print("wired:", rel)


def map_link_section(extra: list[tuple[str, str]] | None = None) -> str:
    items = [("/specialty/daigaku-map/", "大学入試総合マップ（レベル帯と入試方式から探す）")]
    if extra:
        items += extra
    lis = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in items)
    return ('<!-- r433-map-link --><section id="r433-map-link">'
            "<h2>大学入試総合マップで、他の帯と方式も見る</h2>"
            f"<ul>{lis}</ul></section>")


def wire_all() -> None:
    # 旧帝大ハブ: メンバー一覧節（本体ページへ）
    insert_before_main_end(
        "specialty/kyutei/index.html", "r433-kyutei-members",
        '<!-- r433-kyutei-members --><section id="r433-kyutei-members">'
        "<h2>旧帝大の大学別ページ（同じレベル帯の大学）</h2><ul>"
        '<li><a href="/specialty/todai/">東京大学</a></li>'
        '<li><a href="/specialty/kyodai/">京都大学</a></li>'
        '<li><a href="/specialty/hokudai/">北海道大学</a></li>'
        '<li><a href="/specialty/tohoku/">東北大学</a></li>'
        '<li><a href="/specialty/nagoya/">名古屋大学</a></li>'
        '<li><a href="/specialty/osaka/">大阪大学</a></li>'
        '<li><a href="/specialty/kyushu/">九州大学</a></li>'
        '<li><a href="/specialty/daigaku-map/">大学入試総合マップ（レベル帯と入試方式から探す）</a></li>'
        "</ul></section>")
    # 産近甲龍ハブ: メンバー一覧節
    insert_before_main_end(
        "specialty/sankinkoryu/index.html", "r433-sankinkoryu-members",
        '<!-- r433-sankinkoryu-members --><section id="r433-sankinkoryu-members">'
        "<h2>産近甲龍の大学別ページ（同じレベル帯の大学）</h2><ul>"
        '<li><a href="/specialty/kyoto-sangyo/">京都産業大学</a></li>'
        '<li><a href="/specialty/kindai/">近畿大学</a></li>'
        '<li><a href="/specialty/konan/">甲南大学</a></li>'
        '<li><a href="/specialty/ryukoku/">龍谷大学</a></li>'
        '<li><a href="/specialty/daigaku-map/">大学入試総合マップ（レベル帯と入試方式から探す）</a></li>'
        "</ul></section>")
    # 産近甲龍メンバー: 帯節にハブへのリンクを追加
    for slug in ["kyoto-sangyo", "kindai", "konan", "ryukoku"]:
        rel = f"specialty/{slug}/index.html"
        p = PUBLIC / rel
        html = p.read_text(encoding="utf-8")
        if "r433-hub-link" in html:
            print("already wired:", rel)
            continue
        i = html.find('same-level-links')
        assert i >= 0, rel
        j = html.index("</ul>", i) + len("</ul>")
        link = ('<!-- r433-hub-link --><p><a href="/specialty/sankinkoryu/">'
                "産近甲龍の対策をまとめて見る</a></p>")
        html = html[:j] + link + html[j:]
        p.write_text(html, encoding="utf-8")
        print("wired:", rel)
    # 主要ハブ → 総合マップ
    for slug in ["march", "sokei", "nitto-komasen", "seisei-meigaku",
                 "tokyo-ichi-juku", "kinoka-senko", "kokkouritsu",
                 "daitoa-teikoku", "joshi", "igakubu-juku"]:
        insert_before_main_end(f"specialty/{slug}/index.html", "r433-map-link",
                               map_link_section())
    # 関関同立ハブ → マップ＋古文比較
    insert_before_main_end(
        "specialty/kankandoritsu/index.html", "r433-map-link",
        map_link_section([("/specialty/kankandoritsu-kobun/",
                           "関関同立で古文がいらない方式（方式単位の比較）")]))
    # 専門対策トップ → マップ＋新規2ページ
    insert_before_main_end(
        "specialty/index.html", "r433-map-link",
        '<!-- r433-map-link --><section id="r433-map-link">'
        "<h2>大学入試総合マップと、方式で探すページ</h2><ul>"
        '<li><a href="/specialty/daigaku-map/">大学入試総合マップ（レベル帯と入試方式から探す）</a></li>'
        '<li><a href="/specialty/hosei-t-nittei/">法政大学のT日程と英語外部試験利用</a></li>'
        '<li><a href="/specialty/kankandoritsu-kobun/">関関同立で古文がいらない方式</a></li>'
        "</ul></section>")
    # 法政ページ → T日程専用ページ
    insert_before_main_end(
        "specialty/hosei/index.html", "r433-hosei-t",
        '<!-- r433-hosei-t --><section id="r433-hosei-t">'
        "<h2>T日程と英語外部試験利用は、専用ページで詳しく</h2>"
        "<p>T日程の配点（英語150点＋国語または数学100点の250点型）と、英語外部試験の基準を満たすと英語が免除される仕組みは、"
        '<a href="/specialty/hosei-t-nittei/">法政大学のT日程の専用ページ</a>にまとめています。'
        '他の大学の方式は<a href="/specialty/daigaku-map/">大学入試総合マップ</a>から探せます。</p>'
        + LINE_LINE + "</section>")
    # 青山学院: 穴場節（共通テスト併用・英語外部検定）
    insert_before_main_end(
        "specialty/aoyama-gakuin/index.html", "r433-anaba",
        '<!-- r433-anaba --><section id="r433-anaba">'
        "<h2>穴場の方式：共通テストとの組み合わせと、英語外部検定</h2>"
        "<p>青山学院大学の個別学部日程は、共通テストと独自問題を組み合わせる形が中心です。たとえば経営学部の2027年度A方式は、共通テストの国語100点・選択科目100点・英語50点に、独自の総合問題150点を重ねた400点型で、共通テストの出来を独自試験の前に活かせる設計です。</p>"
        "<p>英語外部検定は、個別学部日程の一部の方式（文学部D方式、総合文化政策学部A方式など）で出願資格や加点として使えます。ただし全学部日程の英語は独自問題のみで、資格は使えません。使う方式を取り違えないことが、この大学の穴場の使い方の分かれ目です。</p>"
        '<p>他の大学の方式は<a href="/specialty/daigaku-map/">大学入試総合マップ</a>から探せます。</p>'
        + LINE_LINE + "</section>")
    # 上智: 穴場節（TEAP・共通テスト併用）
    insert_before_main_end(
        "specialty/sophia/index.html", "r433-anaba",
        '<!-- r433-anaba --><section id="r433-anaba">'
        "<h2>穴場の方式：TEAPスコア利用と、共通テストとの併用</h2>"
        "<p>上智大学には、TEAPのスコアを使う方式と、学部学科試験と共通テストを組み合わせる併用方式があります。英語の配点は方式によって100点から200点まで変わるため、TEAPのスコアを持っているかどうかで、選ぶ方式と英語に置く時間の配分が変わります。</p>"
        "<p>方式の詳細は<a href=\"/data/sophia-2027/\">上智大学の2027年度データ</a>と最新の募集要項で確認し、他の大学の方式は"
        '<a href="/specialty/daigaku-map/">大学入試総合マップ</a>から探せます。</p>'
        + LINE_LINE + "</section>")
    # 東京都立大: 穴場節（後期の小論文・外部英語検定）
    insert_before_main_end(
        "specialty/tokyo-toritsu/index.html", "r433-anaba",
        '<!-- r433-anaba --><section id="r433-anaba">'
        "<h2>穴場の方式：後期日程は2次が小論文のみの学科がある</h2>"
        "<p>東京都立大学の後期日程は、共通テストの比率が前期より大きく、2次試験は小論文・数学・理科・面接のいずれかです。人文社会学部は共通テスト1,050点＋小論文200点、法学部は525点＋小論文200点、経済経営学部は1,200点＋小論文150点と、2次が小論文のみで完結する学科があります。共通テストで得点を積めている人にとって、2次の負担を絞れる受け方です。</p>"
        "<p>また、都市環境学部の一部学科、システムデザイン学部の一部学科、健康福祉学部の全学科では、外部の英語検定を共通テストの外国語と換算し、高いほうを採用する仕組みがあります（英検は級ではなくCSEスコアで判定）。</p>"
        '<p>他の大学の方式は<a href="/specialty/daigaku-map/">大学入試総合マップ</a>から探せます。</p>'
        + LINE_LINE + "</section>")


def main() -> None:
    template = TEMPLATE.read_text(encoding="utf-8")
    for d in PAGES:
        out = PUBLIC / "specialty" / d["slug"] / "index.html"
        if out.exists():
            print("page exists, skip:", d["slug"])
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(d, template), encoding="utf-8")
        print("page created:", d["slug"])
    wire_all()


if __name__ == "__main__":
    main()
