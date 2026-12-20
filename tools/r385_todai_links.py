#!/usr/bin/env python3
"""r385: 東大ピラー型別比較 + r383ガイド14本への文脈内部リンク補強（未公開キュー）"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"

def insert_before_main(path, section, marker):
    p = ROOT / path
    t = p.read_text()
    if marker in t:
        print("skip", path); return
    assert "</main>" in t, path
    p.write_text(t.replace("</main>", section + "</main>", 1))
    print("ok", path)

# 1) 東大ピラー: 検索意図「オンライン塾 東大」の型別比較（一般論のみ、競合実名・未確認数値なし）
todai = """<section id="r385-todai-types"><h2>オンライン塾で東大を目指す3つの型と、黒田塾の位置</h2>
<p class="s58-island">オンライン塾で東大を目指す形は、東大生講師型・学習管理型・東大卒代表の添削型の3つに分けると、任せる範囲の違いが見えます。</p>
<table><thead><tr><th>型</th><th>向いている人</th><th>確認すること</th></tr></thead><tbody>
<tr><td>東大生講師型</td><td>合格した本人の勉強法を近い距離で聞きたい人</td><td>指導経験、担当交代の有無、授業外の添削と計画管理が含まれるか</td></tr>
<tr><td>学習管理型</td><td>毎日の学習量と計画の実行を管理してほしい人</td><td>記述答案そのものを誰が添削するか、科目横断の配分を誰が決めるか</td></tr>
<tr><td>東大卒代表の添削型（黒田塾）</td><td>答案の添削と週次計画を同じ担当者に全回見てほしい人</td><td>大人数の講義と自習室はないこと。講義の網羅性を求める場合は東大専門予備校が合います</td></tr>
</tbody></table>
<p>黒田塾は、東京大学文科二類に現役合格し教育学部を卒業した代表・黒田清友が全回を担当し、英語・数学・国語・社会の週次計画と記述答案の添削をオンラインで返します。合格実績には東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学・難関中学・外国語大学などがあります（明治・法政は推薦入試での合格実績を含みます）。料金は<a href="/pricing/">料金とプラン</a>のとおり月額24,000円からで入塾金はなく、<a href="/shindan/">簡易AI診断</a>で現在地を整理してから相談できます。相談だけでも歓迎で、無理な勧誘はしません。返信は原則24時間以内です。</p>
<p><a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む</a></p></section>"""
insert_before_main("online-juku/todai/index.html", todai, "r385-todai-types")

# 2) r383ガイド14本（被リンク2件）へ、科目ページ・保護者ページ・関連ガイドから文脈リンク
GUIDES = {
 "specialty/eigo/index.html": ("英語のつまずき別ガイド", [
   ("eigo-chobun-yomenai","英語長文が読めない原因と直し方"),
   ("eigo-jiyu-eisakubun","自由英作文の書き方と添削の受け方"),
   ("eigo-listening-taisaku","英語リスニング対策の進め方")]),
 "specialty/sugaku/index.html": ("数学のつまずき別ガイド", [
   ("sugaku-keisan-miss-herasu","数学の計算ミスを減らす方法"),
   ("sugaku-bunya-junban","数学の分野を進める順番")]),
 "specialty/kokugo/index.html": ("国語のつまずき別ガイド", [
   ("kokugo-gendaibun-tensu","現代文の点数が伸びない原因"),
   ("kobun-shugo-hakaku","古文の主語把握の方法"),
   ("kanbun-yomikata-taisaku","漢文の読み方と対策"),
   ("kokugo-jikan-haibun","国語の時間配分の決め方")]),
 "specialty/shakai/index.html": ("社会の選択・論述ガイド", [
   ("nihonshi-sekaishi-erabikata","日本史と世界史の選び方"),
   ("nihonshi-ronjutsu-taisaku","日本史論述の対策"),
   ("sekaishi-ronjutsu-taisaku","世界史論述の対策")]),
 "specialty/shoronbun/index.html": ("小論文の時間配分ガイド", [
   ("shoronbun-jikan-haibun","小論文の時間配分の決め方")]),
 "for-parents/index.html": ("保護者の方へ：塾選びで失敗しないために", [
   ("hogosha-juku-erabi-shippai","保護者の塾選びで起きやすい失敗")]),
}
for path,(title,items) in GUIDES.items():
    lis = "".join(f'<li><a href="/study-guides/{slug}/">{label}</a></li>' for slug,label in items)
    sec = (f'<section id="r385-guide-links"><h2>{title}</h2>'
           f'<p class="s58-island">つまずきの原因別に整理した学習ガイドです。当てはまるものから読んでください。</p>'
           f'<ul>{lis}</ul>'
           f'<p>読んでも自分の場合に当てはまるか迷うときは、<a href="/shindan/">簡易AI診断</a>か無料相談で整理できます。相談だけでも歓迎で、無理な勧誘はしません。返信は原則24時間以内です。</p>'
           f'<p><a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む</a></p></section>')
    insert_before_main(path, sec, "r385-guide-links")
print("done")
