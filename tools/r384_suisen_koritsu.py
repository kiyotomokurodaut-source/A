#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r384 公立・私立残り 推薦・総合型ページ残り11校。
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
 U("kokugakuin","國學院大學","國學院大","kokugakuin","首都圏の私立","國學院大學は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","國學院大學「学生募集要項」"),
 U("musashi","武蔵大学","武蔵大","musashi","首都圏の私立","武蔵大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","武蔵大学「学生募集要項」"),
 U("aichi-kenritsu","愛知県立大学","愛知県立大","aichi-kenritsu-daigaku","東海の公立","愛知県立大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","愛知県立大学「学生募集要項」"),
 U("hyogo-kenritsu","兵庫県立大学","兵庫県立大","hyogo-kenritsu-daigaku","近畿の公立","兵庫県立大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","兵庫県立大学「学生募集要項」"),
 U("kenritsu-hiroshima","県立広島大学","県立広島大","kenritsu-hiroshima-daigaku","中国地方の公立","県立広島大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","県立広島大学「学生募集要項」"),
 U("nagoya-shiritsu","名古屋市立大学","名古屋市立大","nagoya-shiritsu","東海の公立","名古屋市立大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","名古屋市立大学「学生募集要項」"),
 U("kobe-shi-gaikokugo","神戸市外国語大学","神戸市外大","kobe-shi-gaikokugo-daigaku","近畿の公立","神戸市外国語大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","神戸市外国語大学「学生募集要項」"),
 U("takasaki-keizai","高崎経済大学","高崎経済大","takasaki-keizai-daigaku","関東の公立","高崎経済大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","高崎経済大学「学生募集要項」"),
 U("nagano","長野大学","長野大","nagano-daigaku","甲信越の公立","長野大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","長野大学「学生募集要項」"),
 U("shizuoka-kenritsu","静岡県立大学","静岡県立大","shizuoka-kenritsu","東海の公立","静岡県立大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","静岡県立大学「学生募集要項」"),
 U("yokohama-shiritsu","横浜市立大学","横浜市立大","yokohama-shiritsu","関東の公立","横浜市立大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願要件・選考方法は学生募集要項で学部ごとに示されます","横浜市立大学「学生募集要項」"),
]

def wire():
    items = "".join(f'<li><a href="/specialty/{u[0]}-suisen/">{u[1]}の推薦・総合型対策</a></li>' for u in UNIS)
    block = ('<!-- r384-hub --><section id="r384-suisen-chiho"><h2>大学別 推薦・総合型対策（公立・私立）</h2>'
             '<p>私立大学の推薦・総合型は、公募制推薦か総合型か、専願か併願か、評定などの出願条件が募集単位ごとに異なります。各ページで公式学生募集要項の確認手順、志望理由書・小論文・面接の準備を整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。料金は<a href="/pricing/">料金・プランのページ</a>が正本です。</p>'
             f'<ul>{items}</ul>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>')
    for hub in ["specialty/suisen","specialty/sogogata","specialty/kobo-suisen","specialty"]:
        p = PUBLIC / hub / "index.html"
        if base.insert_before_main_end(p, "r384-suisen-chiho", block):
            print("wired hub", hub)
    for slug,name,short,parent,group,fact,src,url in UNIS:
        p = PUBLIC / "specialty" / parent / "index.html"
        if not p.exists():
            print("missing parent", parent); continue
        b = (f'<!-- r384-parent --><section id="r384-suisen-link"><h2>{name}の推薦・総合型を目指す方へ</h2>'
             f'<p>{fact}。方式の確認手順と書類・小論文・面接の準備は、<a href="/specialty/{slug}-suisen/">{name}の推薦・総合型対策</a>で整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a>｜<a href="/pricing/">料金・プランを見る</a></p></section>')
        if base.insert_before_main_end(p, "r384-suisen-link", b):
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
