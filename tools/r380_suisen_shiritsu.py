#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r380 私立 推薦・総合型ページ残り20校。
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
 U("chukyo","中京大学","中京大","chukyo","東海の私立","中京大学は公募制一般推薦と総合型選抜を実施し、対象学部・出願条件・選考方法は入試要項で学部ごとに示されます","中京大学「入試要項」"),
 U("meijo","名城大学","名城大","meijo","東海の私立","名城大学は専願・併願の区分がある公募制推薦と総合型選抜を実施し、出願基準と選考方法は要項で学部ごとに示されます","名城大学「入学試験要項」"),
 U("nanzan","南山大学","南山大","nanzan","東海の私立","南山大学は長期留学経験者を対象とする学校推薦型選抜などを実施し、学科ごとの追加要件は学生募集要項で示されます","南山大学「学生募集要項」"),
 U("aichi","愛知大学","愛知大","aichi-daigaku","東海の私立","愛知大学は公募制推薦の一般推薦に専願制と併願制を設け、対象学部と出願条件は出願案内・要項で示されます","愛知大学「入学試験要項・出願案内」"),
 U("fukuoka","福岡大学","福岡大","fukuoka-daigaku","九州の私立","福岡大学は合格した場合は必ず入学することを条件とする総合型選抜を実施し、実施学部・選考方法は総合型選抜入学試験要項で示されます","福岡大学「総合型選抜入学試験要項」"),
 U("seinan-gakuin","西南学院大学","西南学院大","seinan-gakuin","九州の私立","西南学院大学は合格した場合は入学することを前提とする専願制の総合型選抜を実施し、区分ごとの出願条件は総合型入学試験要項で示されます","西南学院大学「総合型入学試験要項」"),
 U("asia","亜細亜大学","亜細亜大","asia-daigaku","首都圏の私立","亜細亜大学は学科課題型・自己推薦型などの総合型選抜を実施し、事前課題や面接の有無は入学試験要項で学科ごとに示されます","亜細亜大学「入学試験要項」"),
 U("daito-bunka","大東文化大学","大東文化大","daito-bunka","首都圏の私立","大東文化大学は前期・中期・後期の総合型選抜と基礎学力テスト型などを実施し、専願・併願の扱いは学科ごとに要項で示されます","大東文化大学「入学試験要項」"),
 U("teikyo","帝京大学","帝京大","teikyo","首都圏の私立","帝京大学は総合型選抜Ⅰ期・Ⅱ期・Ⅲ期と学校推薦型選抜を実施し、実施学部と出願条件は入学試験要項で示されます","帝京大学「入学試験要項（総合型選抜・学校推薦型選抜）」"),
 U("kokushikan","国士舘大学","国士舘大","kokushikan","首都圏の私立","国士舘大学は全学部でAO選抜を実施し、期の有無や出願基準は入学者選抜要項で学部ごとに示されます","国士舘大学「入学者選抜要項」"),
 U("tokai","東海大学","東海大","tokai-daigaku","首都圏の私立","東海大学は学科課題型などの総合型選抜と公募制学校推薦型選抜を実施し、方式ごとの出願資格は各入学試験要項で示されます","東海大学「総合型選抜入学試験要項」"),
 U("kanagawa","神奈川大学","神奈川大","kanagawa-daigaku","首都圏の私立","神奈川大学は総合評価型と適性検査型の総合型選抜を実施し、学科ごとの出願条件は入学試験要項で示されます","神奈川大学「入学試験要項」"),
 U("bunkyo-daigaku","文教大学","文教大","bunkyo-daigaku","首都圏の私立","文教大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願条件・選考方法は入学試験要項で示されます","文教大学「入学試験要項」"),
 U("josai","城西大学","城西大","josai-daigaku","首都圏の私立","城西大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願条件・選考方法は入学試験要項で示されます","城西大学「入学試験要項」"),
 U("kanto-gakuin","関東学院大学","関東学院大","kanto-gakuin-daigaku","首都圏の私立","関東学院大学は総合型選抜と学校推薦型選抜を実施し、実施学部・出願条件・選考方法は入学試験要項で示されます","関東学院大学「入学試験要項」"),
 U("showa-joshi","昭和女子大学","昭和女子大","showa-joshi","女子大","昭和女子大学は総合型選抜〈基礎学力テスト型〉と公募制推薦入試を実施し、学科ごとの選考方法は募集要項で示されます","昭和女子大学「募集要項」"),
 U("atomi","跡見学園女子大学","跡見学園女子大","atomi","女子大","跡見学園女子大学は総合型選抜を期ごとに実施し、一般型・英語検定試験利用型などの区分は募集要項で示されます","跡見学園女子大学「募集要項」"),
 U("jissen-joshi","実践女子大学","実践女子大","jissen-joshi","女子大","実践女子大学は総合評価方式・探究学習方式・基礎学力試験方式などの総合型選抜を実施し、専願・併願の区分は募集要項で示されます","実践女子大学「募集要項」"),
 U("kyoritsu-joshi","共立女子大学","共立女子大","kyoritsu-joshi","女子大","共立女子大学は基礎力判定方式などの総合型選抜と公募推薦を実施し、学科ごとの選考方法は募集要項で示されます","共立女子大学「募集要項」"),
 U("otsuma-joshi","大妻女子大学","大妻女子大","otsuma-joshi","女子大","大妻女子大学は自己推薦型と基礎学力型の総合型選抜を実施し、期ごとの専願・併願の扱いは募集要項で示されます","大妻女子大学「募集要項」"),
]

def wire():
    items = "".join(f'<li><a href="/specialty/{u[0]}-suisen/">{u[1]}の推薦・総合型対策</a></li>' for u in UNIS)
    block = ('<!-- r380-hub --><section id="r380-suisen-chiho"><h2>大学別 推薦・総合型対策（私立・女子大）</h2>'
             '<p>私立大学の推薦・総合型は、公募制推薦か総合型か、専願か併願か、評定などの出願条件が募集単位ごとに異なります。各ページで公式学生募集要項の確認手順、志望理由書・小論文・面接の準備を整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。料金は<a href="/pricing/">料金・プランのページ</a>が正本です。</p>'
             f'<ul>{items}</ul>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>')
    for hub in ["specialty/suisen","specialty/sogogata","specialty/kobo-suisen","specialty"]:
        p = PUBLIC / hub / "index.html"
        if base.insert_before_main_end(p, "r380-suisen-chiho", block):
            print("wired hub", hub)
    for slug,name,short,parent,group,fact,src,url in UNIS:
        p = PUBLIC / "specialty" / parent / "index.html"
        if not p.exists():
            print("missing parent", parent); continue
        b = (f'<!-- r380-parent --><section id="r380-suisen-link"><h2>{name}の推薦・総合型を目指す方へ</h2>'
             f'<p>{fact}。方式の確認手順と書類・小論文・面接の準備は、<a href="/specialty/{slug}-suisen/">{name}の推薦・総合型対策</a>で整理しています。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>'
             '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a>｜<a href="/pricing/">料金・プランを見る</a></p></section>')
        if base.insert_before_main_end(p, "r380-suisen-link", b):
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
