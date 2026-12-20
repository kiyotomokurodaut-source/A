#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r379 地方国公立 推薦・総合型ページ残り22校。
r377aの作法を再利用。公式要項で確認できた方式の存在のみ書き、
配点・最低点・倍率・偏差値・評定基準の数値は書かない。
出典URLは検索で公式ページを確認できたもののみ付ける。
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r377a_suisen_cluster as base

PUBLIC = base.PUBLIC

def U(slug,name,short,parent,group,fact,src,url=""):
    return (slug,name,short,parent,group,fact,src,url)

UNIS = [
 U("akita","秋田大学","秋田大","akita-daigaku","東北の国公立",
   "秋田大学は総合型選抜Ⅰ・Ⅱと学校推薦型選抜Ⅰ・Ⅱを実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます",
   "秋田大学「入試の要項」（令和9年度）","https://www.akita-u.ac.jp/honbu/exam/ex_kind.html"),
 U("iwate","岩手大学","岩手大","iwate-daigaku","東北の国公立",
   "岩手大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は入学者選抜要項と各学生募集要項で学部ごとに示されます",
   "岩手大学「入学者選抜要項・学生募集要項」"),
 U("hirosaki","弘前大学","弘前大","hirosaki","東北の国公立",
   "弘前大学は総合型選抜と学校推薦型選抜を実施し、地域枠の有無や出願要件・選考方法は学生募集要項で学部ごとに示されます",
   "弘前大学「学生募集要項」"),
 U("yamagata","山形大学","山形大","yamagata-daigaku","東北の国公立",
   "山形大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は入学者選抜要項と各学生募集要項で示されます",
   "山形大学「入学者選抜要項・学生募集要項」"),
 U("fukushima","福島大学","福島大","fukushima-daigaku","東北の国公立",
   "福島大学は総合型選抜と学校推薦型選抜を実施し、学群・学類ごとの出願要件と選考方法は学生募集要項で示されます",
   "福島大学「学生募集要項」"),
 U("mie","三重大学","三重大","mie-daigaku","東海の国公立",
   "三重大学は令和9年度入試から全学部で総合型選抜を実施すると公表しており、学校推薦型選抜とあわせて出願要件・選考方法は学生募集要項で学部ごとに示されます",
   "三重大学「入学者選抜要項・学生募集要項（一般選抜・学校推薦型選抜・総合型選抜）」",
   "https://www.mie-u.ac.jp/exam/faculty/guidelines/"),
 U("toyama","富山大学","富山大","toyama-daigaku","北陸の国公立",
   "富山大学は総合型選抜と学校推薦型選抜を実施し、地域枠の有無や実施学部・出願要件は学生募集要項で学部ごとに示されます",
   "富山大学「入試日程・年間スケジュール」",
   "https://www.u-toyama.ac.jp/admission/undergraduate-exam/schedule/"),
 U("yamanashi","山梨大学","山梨大","yamanashi-daigaku","甲信越の国公立",
   "山梨大学は特別選抜として学校推薦型選抜と総合型選抜の学生募集要項を公表しており、実施学部と出願要件は方式ごとに異なります",
   "山梨大学「特別選抜（学校推薦型選抜・総合型選抜）学生募集要項」"),
 U("gifu","岐阜大学","岐阜大","gifu-daigaku","東海の国公立",
   "岐阜大学は総合型選抜と、共通テストを課す学校推薦型選抜Ⅱなどを実施し、実施学部・出願要件・選考方法は学生募集要項で示されます",
   "岐阜大学「入学者選抜に関する要項・学生募集要項」"),
 U("fukui","福井大学","福井大","fukui-daigaku","北陸の国公立",
   "福井大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は入学者選抜要項と各学生募集要項で示されます",
   "福井大学「入学者選抜要項・学生募集要項」"),
 U("shiga","滋賀大学","滋賀大","shiga-daigaku","近畿の国公立",
   "滋賀大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます",
   "滋賀大学「学生募集要項」"),
 U("wakayama","和歌山大学","和歌山大","wakayama-daigaku","近畿の国公立",
   "和歌山大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は入学者選抜要項と各学生募集要項で示されます",
   "和歌山大学「入学者選抜要項・学生募集要項」"),
 U("tottori","鳥取大学","鳥取大","tottori-daigaku","中国地方の国公立",
   "鳥取大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます",
   "鳥取大学「学生募集要項」"),
 U("shimane","島根大学","島根大","shimane-daigaku","中国地方の国公立",
   "島根大学は総合型選抜と学校推薦型選抜を実施し、女子枠など募集枠の有無や出願要件は学生募集要項で学部ごとに示されます",
   "島根大学「学生募集要項」"),
 U("tokushima","徳島大学","徳島大","tokushima-daigaku","四国の国公立",
   "徳島大学は総合型選抜と学校推薦型選抜を実施し、共通テストを課す学校推薦型選抜Ⅱの有無などは学生募集要項で学部ごとに示されます",
   "徳島大学「入学者選抜要項・学生募集要項」"),
 U("kagawa","香川大学","香川大","kagawa-daigaku","四国の国公立",
   "香川大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は入試概要と学生募集要項で示されます",
   "香川大学「学部入試情報・学生募集要項」"),
 U("kochi","高知大学","高知大","kochi-daigaku","四国の国公立",
   "高知大学は総合型選抜と学校推薦型選抜を実施し、共通テストの要否や実施学部は入学者選抜関係日程の概要と学生募集要項で示されます",
   "高知大学「入学者選抜関係日程の概要・学生募集要項」"),
 U("saga","佐賀大学","佐賀大","saga-daigaku","九州の国公立",
   "佐賀大学は総合型選抜と、共通テストを課す学校推薦型選抜Ⅱなどを実施し、実施学部・出願要件は学生募集要項で示されます",
   "佐賀大学「学生募集要項」"),
 U("oita","大分大学","大分大","oita-daigaku","九州の国公立",
   "大分大学は共通テストを課さない総合型選抜Ⅰと課す総合型選抜Ⅱ、学校推薦型選抜を実施し、実施学部は方式ごとに異なります",
   "大分大学「学生募集要項」"),
 U("miyazaki","宮崎大学","宮崎大","miyazaki-daigaku","九州の国公立",
   "宮崎大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は入学者選抜要項と各学生募集要項で示されます",
   "宮崎大学「入学者選抜要項・学生募集要項」"),
 U("ryukyu","琉球大学","琉球大","ryukyu","九州・沖縄の国公立",
   "琉球大学は共通テストを課さない総合型選抜Ⅰ型と課すⅡ型、学校推薦型選抜を実施し、実施学部は方式ごとに異なります",
   "琉球大学「入学者選抜要項・学生募集要項」"),
 U("nara-joshi","奈良女子大学","奈良女子大","nara-joshi","近畿の国公立",
   "奈良女子大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます",
   "奈良女子大学「学生募集要項」"),
]

def wire():
    items = "".join(f'<li><a href="/specialty/{u[0]}-suisen/">{u[1]}の推薦・総合型対策</a></li>' for u in UNIS)
    block = ('<!-- r379-hub --><section id="r379-suisen-chiho"><h2>大学別 推薦・総合型対策（地方国公立）</h2>'
             '<p>地方国公立大学の推薦・総合型は、地域枠の有無、共通テストの要否、評定などの出願条件が募集単位ごとに異なります。各ページで公式学生募集要項の確認手順、志望理由書・小論文・面接の準備を整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。料金は<a href="/pricing/">料金・プランのページ</a>が正本です。</p>'
             f'<ul>{items}</ul>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>')
    for hub in ["specialty/suisen","specialty/sogogata","specialty/kobo-suisen","specialty"]:
        p = PUBLIC / hub / "index.html"
        if base.insert_before_main_end(p, "r379-suisen-chiho", block):
            print("wired hub", hub)
    for slug,name,short,parent,group,fact,src,url in UNIS:
        p = PUBLIC / "specialty" / parent / "index.html"
        if not p.exists():
            print("missing parent", parent); continue
        b = (f'<!-- r379-parent --><section id="r379-suisen-link"><h2>{name}の推薦・総合型を目指す方へ</h2>'
             f'<p>{fact}。方式の確認手順と書類・小論文・面接の準備は、<a href="/specialty/{slug}-suisen/">{name}の推薦・総合型対策</a>で整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a>｜<a href="/pricing/">料金・プランを見る</a></p></section>')
        if base.insert_before_main_end(p, "r379-suisen-link", b):
            print("wired parent", parent)

def main():
    base.UNIS = UNIS
    template = base.TEMPLATE.read_text(encoding="utf-8")
    for u in UNIS:
        out = PUBLIC/"specialty"/f"{u[0]}-suisen"/"index.html"
        assert not out.exists(), out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(base.build_page(u, template), encoding="utf-8")
        print("created", u[0]+"-suisen")
    wire()

if __name__ == "__main__":
    main()
