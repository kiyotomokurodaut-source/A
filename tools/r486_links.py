#!/usr/bin/env python3
"""r486: 被リンク最弱の判断系ガイド6件（併願後悔・志望校やめとけ・滑り止めなし・浪人予備校/宅浪・志望学部変更・総合型やめとけ）の弱リンク補完。冪等。
判断系クエリは2026-12-23持ち込みCTR指針で資源配分対象。数値・実績の新規主張は入れない。"""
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
SECTIONS = [
    ("study-guides/heiganko-kimekata/index.html", "r486-kimekata-koukai",
     sec("r486-kimekata-koukai", "併願校を決めた後に後悔しないために：出願前に型で点検する",
         "併願校の決め方まで進んだら、最後に「後悔しやすい型」に当てはまっていないかを点検しておくと、出願後の迷いを減らせます。",
         "/study-guides/heigan-koukai/", "併願で後悔する3つの型", "出願前に防ぐ確認点と後悔のパターン", L)),
    ("study-guides/heigan-suberidome-suijun/index.html", "r486-suijun-koukai",
     sec("r486-suijun-koukai", "滑り止めの水準を決めた方へ：併願全体の後悔を防ぐ点検",
         "滑り止めの水準だけでなく、併願全体の日程と費用の組み方でも後悔は生まれます。水準を決めた後に全体を点検する進め方も確認してください。",
         "/study-guides/heigan-koukai/", "併願で後悔する3つの型", "出願前に防ぐ確認点と後悔のパターン", L)),
    ("study-guides/shiboukou-sageru/index.html", "r486-sageru-yametoke",
     sec("r486-sageru-yametoke", "志望校を下げるか迷う前に：「やめとけ」と言われた場合の確かめ方",
         "志望校を下げるかどうかは、周囲の言葉だけで決めると後悔が残ります。「やめとけ」と言われたときに数字で確かめる手順もあわせて確認してください。",
         "/study-guides/shiboko-yametoke/", "志望校をやめとけと言われたら", "感覚ではなく数字で確かめる手順", L)),
    ("study-guides/moshi-hantei-agaranai-shiboukou/index.html", "r486-hantei-yametoke",
     sec("r486-hantei-yametoke", "模試の判定が上がらず志望校を諦めそうな方へ：言葉と数字の切り分け",
         "判定が上がらない時期に「やめとけ」と言われると、気持ちが先に折れがちです。判定の数字と周囲の言葉を切り分けて判断する進め方も参考にしてください。",
         "/study-guides/shiboko-yametoke/", "志望校をやめとけと言われたら", "感覚ではなく数字で確かめる手順", L)),
    ("study-guides/suberidome-nankou/index.html", "r486-nankou-nashi",
     sec("r486-nankou-nashi", "難関校の滑り止めを考える方へ：滑り止めなしが成立する条件",
         "滑り止めの置き方を考える中で、「そもそも滑り止めなしでも成立するのか」という判断に迷う場合があります。成立する条件と危ない条件の切り分けも確認してください。",
         "/study-guides/suberidome-nashi/", "滑り止めなしの受験", "成立する条件と危ない条件の切り分け", L)),
    ("study-guides/heiganko-kimekata/index.html", "r486-kimekata-nashi",
     sec("r486-kimekata-nashi", "併願校を決める段階で迷う方へ：滑り止めを置かない選択の条件",
         "併願校の決め方では、滑り止めを何校置くかも論点になります。置かない選択が成立する条件を先に知っておくと、校数の判断がしやすくなります。",
         "/study-guides/suberidome-nashi/", "滑り止めなしの受験", "成立する条件と危ない条件の切り分け", L)),
    ("study-guides/ronin-handan/index.html", "r486-handan-takuro",
     sec("r486-handan-takuro", "浪人すると決めた方へ：予備校か宅浪かの受け皿の判断",
         "浪人するかどうかを判断した後は、予備校に通うか宅浪で進めるかという受け皿の判断が続きます。向く条件と費用の違いも確認してください。",
         "/study-guides/ronin-yobiko-takuro/", "浪人は予備校か宅浪か", "向く条件と費用の違い", L)),
    ("study-guides/parents-ronin-handan/index.html", "r486-parents-takuro",
     sec("r486-parents-takuro", "保護者の方へ：浪人の受け皿（予備校・宅浪）をどう選ぶか",
         "お子さまの浪人を支える保護者にとって、予備校か宅浪かは費用と管理の両面で大きな判断です。本人向けの比較ページもあわせて確認してください。",
         "/study-guides/ronin-yobiko-takuro/", "浪人は予備校か宅浪か", "向く条件と費用の違い", L)),
    ("study-guides/shiboukou-henkou-itsumade/index.html", "r486-henkou-gakubu",
     sec("r486-henkou-gakubu", "志望校の変更時期で迷う方へ：学部を変えるという選択肢",
         "志望校を変えるかどうかの判断では、大学そのものではなく学部を変えるという選択肢もあります。配点と得意科目で判断する進め方も確認してください。",
         "/study-guides/shibou-gakubu-kaeru/", "志望学部を変えるか", "配点と得意科目で判断する進め方", L)),
    ("study-guides/shiboukou-sageru/index.html", "r486-sageru-gakubu",
     sec("r486-sageru-gakubu", "志望校を下げる前に：同じ大学で学部を変える判断",
         "志望校を下げる前に、同じ大学の中で学部を変えれば届く範囲に入る場合があります。大学を変える前に確かめる進め方も参考にしてください。",
         "/study-guides/shibou-gakubu-kaeru/", "志望学部を変えるか", "配点と得意科目で判断する進め方", L)),
    ("specialty/sogogata/index.html", "r486-sogogata-yametoke",
     sec("r486-sogogata-yametoke", "総合型選抜に不安がある方へ：「やめとけ」と言われる理由の切り分け",
         "総合型選抜は「やめとけ」と言われることもありますが、向く人と向かない人の分岐を先に知ることで判断がしやすくなります。理由と分岐を整理したページも確認してください。",
         "/study-guides/sogogata-yametoke/", "総合型選抜はやめとけと言われる理由", "向く人・向かない人の分岐", L)),
    ("study-guides/sogogata-ippan-ryoritsu/index.html", "r486-ryoritsu-yametoke",
     sec("r486-ryoritsu-yametoke", "総合型と一般の両立で迷う方へ：そもそも総合型が向くかの判断",
         "総合型選抜と一般選抜の両立を考える前に、総合型自体が自分に向いているかの判断が土台になります。「やめとけ」と言われる理由と分岐もあわせて確認してください。",
         "/study-guides/sogogata-yametoke/", "総合型選抜はやめとけと言われる理由", "向く人・向かない人の分岐", L)),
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
