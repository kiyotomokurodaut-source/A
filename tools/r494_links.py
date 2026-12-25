#!/usr/bin/env python3
"""r494: 被リンク最弱ページの全数再計測にもとづく弱リンク補完。冪等。
対象6件（/book/ 4件、futoko-moshi-ukekata 7件、group-discussion-taisaku 7件、
kyotsu-dojitsu-taiken 7件、heigan-koukai 8件、shiboko-yametoke 8件。いずれも r489〜r493 の
リンク補完対象とは重ならない）へ、強い関連ページ12件から文脈リンク節を新設し各+2を配線する。
数値・実績の新規主張は入れない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

def sec(sec_id, h2, body, href, label, desc, lead):
    return f"""
<section id="{sec_id}"><h2>{h2}</h2>
<p>{body}</p>
<ul>
<li><a href="{href}">{label}</a>｜{desc}</li>
</ul>
""" + CTA.format(lead=lead) + """
</section>
"""

L = "受験の進め方に迷う方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
L2 = "一人で抱え込まず、まずは状況を聞かせてください。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
BOOK = ("/book/", "著書『ChatGPT・Claudeに思考の主導権を奪われないために』", "AI時代に自分で考える力を育てる方法をまとめた一冊")
MOSHI = ("/study-guides/futoko-moshi-ukekata/", "不登校・通信制の模試の受け方", "会場が難しいときの選択肢と結果の見方")
GD = ("/study-guides/group-discussion-taisaku/", "グループディスカッション対策（総合型選抜）", "進め方と発言の作り方")
DOJITSU = ("/study-guides/kyotsu-dojitsu-taiken/", "共通テスト同日体験受験（高2）", "受け方と結果の活かし方")
KOUKAI = ("/study-guides/heigan-koukai/", "併願で後悔する3つの型", "出願前に防ぐ確認点")
YAMETOKE = ("/study-guides/shiboko-yametoke/", "志望校をやめとけと言われたら", "確かめる数字")

SECTIONS = [
    ("about/index.html", "r494-about-book",
     sec("r494-about-book", "著者が本にまとめたこと：AIに思考を奪われない学び方",
         "代表の黒田清友は、生成AI時代の学び方をテーマにした著書を出版しています。AIの答えを写すだけの勉強から抜け出し、自分で考える力を育てる方法を一冊にまとめました。",
         *BOOK, L)),
    ("hikaku/eizo-ai-vs-1to1/index.html", "r494-eizoai-book",
     sec("r494-eizoai-book", "AI教材との付き合い方を、さらに深く知りたい方へ",
         "AI教材は使い方次第で、考える力を奪う道具にも、伸ばす道具にもなります。その線引きを体系立てて解説したのが、代表の著書です。",
         *BOOK, L)),
    ("futoko/index.html", "r494-futoko-moshi",
     sec("r494-futoko-moshi", "模試はどう受ける？会場受験が難しいときの選択肢",
         "不登校・通信制の方にとって、模試は「大勢の会場で受けるもの」という前提自体が負担になりがちです。受け方には選択肢があり、結果の見方も判定の数字だけに寄せない工夫が要ります。",
         *MOSHI, L2)),
    ("study-guides/futoko-daigaku-juken/index.html", "r494-futoko-juken-moshi",
     sec("r494-futoko-juken-moshi", "大学受験に向けた模試の受け方：不登校・通信制の場合",
         "大学受験を見据えると、模試で現在地を測る場面が出てきます。会場受験が難しい場合の代替手段と、結果を次の一手に変える見方を整理しました。",
         *MOSHI, L2)),
    ("study-guides/mensetsu-suisen-taisaku/index.html", "r494-mensetsu-gd",
     sec("r494-mensetsu-gd", "面接とあわせて課されることが多い：グループディスカッション対策",
         "総合型選抜では、面接とグループディスカッションが組み合わさる大学も少なくありません。面接の準備と並行して、討論形式の進め方と発言の作り方も押さえておきましょう。",
         *GD, L)),
    ("study-guides/sogogata-shorui-kakikata/index.html", "r494-shorui-gd",
     sec("r494-shorui-gd", "書類の先にある選考：グループディスカッションの準備",
         "書類選考を通過した先には、面接やグループディスカッションが待っています。書類に書いた内容を、討論の場で自分の言葉で語れるようにしておくことが大切です。",
         *GD, L)),
    ("study-guides/kou2-fuyuyasumi/index.html", "r494-kou2-dojitsu",
     sec("r494-kou2-dojitsu", "冬休みの仕上げに：共通テスト同日体験受験という選択肢",
         "高2の1月には、本番と同じ問題を当日に解く同日体験受験があります。冬休みに学んだ範囲の手応えを、本番形式で測る機会として活用できます。",
         *DOJITSU, L)),
    ("study-guides/sundai-moshi-review/index.html", "r494-moshi-dojitsu",
     sec("r494-moshi-dojitsu", "模試の活かし方は、同日体験受験でも同じです",
         "模試は受けた後の復習と分析で価値が決まります。高2が受ける共通テスト同日体験受験も同様で、結果を高3の学習計画にどうつなげるかが要点です。",
         *DOJITSU, L)),
    ("study-guides/heiganko-kimekata/index.html", "r494-heiganko-koukai",
     sec("r494-heiganko-koukai", "併願校を決めた後に：後悔しやすい3つの型を先に潰す",
         "併願校の顔ぶれが決まっても、日程の重なりや手続き期限の見落としで後悔するケースがあります。出願前に多い失敗の型を確認しておきましょう。",
         *KOUKAI, L)),
    ("study-guides/heigan-nittei-kasanari/index.html", "r494-nittei-koukai",
     sec("r494-nittei-koukai", "日程の重なりを解消した後に：後悔の型をチェック",
         "試験日程の重なりを避けても、併願でありがちな後悔は他にもあります。出願の最終確認として、よくある3つの型に当てはまっていないか点検してください。",
         *KOUKAI, L)),
    ("study-guides/hogosha-shibouko-oya-ko/index.html", "r494-hogosha-yametoke",
     sec("r494-hogosha-yametoke", "周囲から「やめとけ」と言われたときの確かめ方",
         "学校や周囲から志望校の変更を勧められる場面は、保護者にとっても悩ましいものです。印象や感情ではなく、数字で確かめる手順を整理しました。",
         *YAMETOKE, L2)),
    ("study-guides/shiboukou-sageru/index.html", "r494-sageru-yametoke",
     sec("r494-sageru-yametoke", "下げる判断の前に：「やめとけ」と言われたときの確認事項",
         "志望校を下げるかどうかは、言われた言葉の印象ではなく、合格可能性を数字で確かめてから決めるべきです。判断の前に確認したい数字をまとめました。",
         *YAMETOKE, L)),
]

def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1

if __name__ == "__main__":
    total = 0
    for rel, sec_id, section in SECTIONS:
        total += add_section(rel, sec_id, section)
    print("total changes:", total)
