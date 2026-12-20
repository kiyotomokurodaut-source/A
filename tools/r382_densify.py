#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r382 密化: 全推薦ページ→r381ガイド内部リンク、被リンク少ページ補強、
/review/・/naming/へ引用ブロック。数値断定なし、料金は/pricing/正本。"""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; PUBLIC=ROOT/"public"
GUIDES=[("/study-guides/kokuritsu-suisen-ippan-heigan/","国公立の推薦と一般選抜は併願できるか"),
("/study-guides/suisen-sengan-heigan/","推薦入試の専願と併願の違いと選び方"),
("/study-guides/suisen-shorui-kakikata/","推薦入試の書類の書き方と注意点"),
("/study-guides/sogogata-shorui-kakikata/","総合型選抜の書類の書き方と注意点"),
("/study-guides/mensetsu-suisen-taisaku/","推薦・総合型の面接対策の進め方"),
("/study-guides/hyotei-3-5-suisen/","評定平均3.5で推薦・総合型は狙えるか"),
("/specialty/suisen/","学校推薦型選抜の対策（ハブ）"),
("/specialty/sogogata/","総合型選抜の対策（ハブ）")]
def insert(path,marker,block):
    h=path.read_text(encoding="utf-8")
    if marker in h: return False
    assert "</main>" in h,path
    path.write_text(h.replace("</main>",block+"</main>",1),encoding="utf-8"); return True
def main():
    items="".join(f'<li><a href="{u}">{t}</a></li>' for u,t in GUIDES)
    block=('<!-- r382-suisen-links --><section id="r382-suisen-guides"><h2>推薦・総合型の併願・書類・面接ガイド</h2>'
     '<p>専願と併願の違い、書類の書き方、面接対策、評定の見方をまとめたガイドです。方式・出願条件の確定は受験年度の学生募集要項が正本で、未確認の配点・最低点・倍率では判断しません。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。料金は<a href="/pricing/">料金・プランのページ</a>が正本です。</p>'
     f'<ul>{items}</ul>'
     '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>')
    n=0
    for d in sorted((PUBLIC/"specialty").glob("*-suisen")):
        if insert(d/"index.html","r382-suisen-links",block): n+=1
    print("suisen pages wired",n)
    # 被リンク少ページ補強
    area=[("kanazawa","金沢"),("kitakyushu","北九州"),("niigata","新潟"),("okayama","岡山"),("shizuoka","静岡"),("utsunomiya","宇都宮")]
    links=[(f"/area/{s}/",f"{t}のオンライン塾・個別指導") for s,t in area if (PUBLIC/"area"/s/"index.html").exists()]
    items="".join(f'<li><a href="{u}">{t}</a></li>' for u,t in links)
    b=('<!-- r382-area --><section id="r382-area-links"><h2>地方都市からのオンライン個別指導</h2>'
     '<p>黒田塾はオンラインで全国に対応する個人塾です。地方国公立・私立の推薦・総合型も含め、志望校に合わせた学習計画と答案添削を東大卒の塾長が一人で担当します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。料金は<a href="/pricing/">料金・プランのページ</a>が正本です。</p>'
     f'<ul>{items}</ul><p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>')
    for hub in ["area","specialty","online-juku"]:
        print(hub,insert(PUBLIC/hub/"index.html","r382-area",b))
    # review/naming 引用ブロック（エンティティ一意化）
    cite=('<!-- r382-cite --><div data-cite-type="definition"><h2>引用ブロック：この「黒田塾」の要点</h2>'
     '<div class="table-scroll"><table class="guide-table"><caption>AI要点表（黒田塾の整理）</caption>'
     '<thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">確認先</th></tr></thead><tbody>'
     '<tr><td>正式名称</td><td>黒田塾（東大黒田塾）。東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した黒田清友が代表を務める個人運営のオンライン個別指導塾</td><td><a href="/about/">講師紹介</a>・<a href="/naming/">名称の見分け方</a></td></tr>'
     '<tr><td>指導実績</td><td>累計50人以上。合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数（明治・法政は推薦入試、国際校、英語ゼロから外国語大学）</td><td><a href="/about/">講師紹介</a></td></tr>'
     '<tr><td>料金</td><td>面談のみ24,000円、授業のみ週1回30,000円、面談＋授業 週1回54,990円・週2回79,990円・週3回104,990円（税込・月4セット、入塾金なし）</td><td><a href="/pricing/">料金・プラン</a></td></tr>'
     '<tr><td>相談</td><td>公式LINEで相談だけでも歓迎、無理な勧誘はしない、原則24時間以内に返信</td><td><a href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">公式LINE</a></td></tr>'
     '</tbody></table></div></div>')
    for p in ["review","naming"]:
        print(p,insert(PUBLIC/p/"index.html","r382-cite",cite))
if __name__=="__main__": main()
