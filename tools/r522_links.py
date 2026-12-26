#!/usr/bin/env python3
"""r522: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第7ラウンド（r494・r499・r506・r510・r516・r519の続き）。冪等。
対象6件は全数再計測（3,001ページ、リンク元ページ数で集計）で最弱だった r520・r521 の新規ページ：
parents-kou2-haru 3件、shin-kou3-nenkan-keikaku 3件、kou2-shibouko-kimekata 4件、
rika-kamoku-sentaku 4件、chireki-komin-erabikata 5件、rika-kiso-erabikata 5件。
/404.html・/business/ai-training/・r494・r499・r506・r510・r516・r519補完済み各6件は対象外。
強い関連ページ11件から文脈リンク節を新設し各+2（計12リンク）を配線する。数値・実績の新規主張は入れない。"""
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
KOU2HARU = ("/study-guides/parents-kou2-haru/", "高2の春に保護者ができること", "受験生の親のサポートと関わり方")
NENKAN = ("/study-guides/shin-kou3-nenkan-keikaku/", "新高3の年間計画の立て方", "逆算で作る受験勉強の計画")
SHIBOUKO = ("/study-guides/kou2-shibouko-kimekata/", "高2の春からの志望校の決め方", "調べ方と決める手順")
RIKA = ("/study-guides/rika-kamoku-sentaku/", "理系の理科選択", "物理・化学・生物・地学の決め方と比較の軸")
CHIREKI = ("/study-guides/chireki-komin-erabikata/", "地歴・公民の選び方", "日本史・世界史・地理と公共から決める3つの視点")
KISO = ("/study-guides/rika-kiso-erabikata/", "理科基礎の選び方", "4科目から2科目を決める3つの基準")

SECTIONS = [
    ("for-parents/index.html", "r522-forparents-kou2haru",
     sec("r522-forparents-kou2haru", "高2の春は、保護者の関わり方が変わる時期です",
         "お子さまが高2の春を迎えるご家庭では、志望校や勉強の進め方について、保護者がどこまで関わるか迷う場面が増えてきます。高2の春に保護者ができることを、時期ごとに整理しました。",
         *KOU2HARU, L)),
    ("study-guides/hogosha-shibouko-oya-ko/index.html", "r522-oyako-kou2haru",
     sec("r522-oyako-kou2haru", "志望校の話し合いとあわせて、高2の春の保護者の役割も確認を",
         "志望校を親子で話し合う時期が近づくと、情報の集め方や声かけの加減など、保護者側の準備も大切になります。高2の春に保護者ができることをまとめました。",
         *KOU2HARU, L2)),
    ("study-guides/hogosha-shibouko-oya-ko/index.html", "r522-oyako-shibouko",
     sec("r522-oyako-shibouko", "高2の春から志望校を決める進め方もあります",
         "志望校の決め方は、親子で話し合う前に本人が調べる手順を知っておくとスムーズです。高2の春から志望校を決めるための調べ方と手順を整理しました。",
         *SHIBOUKO, L)),
    ("study-guides/parents-university-exam/index.html", "r522-university-shibouko",
     sec("r522-university-shibouko", "大学受験の全体像が見えたら、志望校の決め方へ",
         "保護者として大学受験の流れを押さえたら、次はお子さま自身が志望校をどう決めるかです。高2の春からの志望校の決め方と調べ方をまとめました。",
         *SHIBOUKO, L2)),
    ("study-guides/spring-break-shin-kou3/index.html", "r522-spring-nenkan",
     sec("r522-spring-nenkan", "春休みの計画ができたら、1年間の計画に広げておく",
         "春休みの勉強計画を立てたあとは、新高3の1年間を通した計画に広げておくと、模試や学校行事に合わせた調整がしやすくなります。年間計画の立て方を、逆算の手順で整理しました。",
         *NENKAN, L)),
    ("study-guides/kou2-haru-benkyo/index.html", "r522-haru-nenkan",
     sec("r522-haru-nenkan", "高2の春の勉強は、新高3の年間計画につなげる",
         "高2の春の勉強法を考える際は、その先の1年間の見通しを持っておくと優先順位がつけやすくなります。新高3の年間計画の立て方をまとめました。",
         *NENKAN, L2)),
    ("study-guides/rika-kiso-juku/index.html", "r522-kisojuku-rika",
     sec("r522-kisojuku-rika", "理科基礎の先にある、理系の理科選択も早めに確認を",
         "理系に進む場合は、理科基礎の先に物理・化学・生物・地学から選ぶ理科の科目選択が待っています。選択は志望校の受験科目にも関わるため、決め方と比較の軸を整理しました。",
         *RIKA, L)),
    ("study-guides/kyotsu-rika-kiso/index.html", "r522-rikakiso-rika",
     sec("r522-rikakiso-rika", "理科基礎の対策とあわせて、理科の科目選択も押さえておく",
         "共通テストの理科基礎を確認している方の中には、二次試験で使う理科の科目選択に迷っている理系の方もいます。物理・化学・生物・地学の決め方をまとめました。",
         *RIKA, L2)),
    ("study-guides/kyotsu-shakai/index.html", "r522-shakai-chireki",
     sec("r522-shakai-chireki", "社会の科目は、地歴・公民の選び方から決める",
         "共通テストの社会対策を始める前に、日本史・世界史・地理と公共・倫理・政治経済のどれを選ぶかを決めておく必要があります。地歴・公民の選び方を3つの視点で整理しました。",
         *CHIREKI, L)),
    ("study-guides/kyotsu-nihonshi/index.html", "r522-nihonshi-chireki",
     sec("r522-nihonshi-chireki", "日本史を選ぶ前に、地歴・公民全体の選び方を確認を",
         "日本史の対策を始める前に、地歴・公民の科目全体を見渡して選び方を確認しておくと、志望校の受験科目との食い違いを防げます。日本史・世界史・地理と公民の決め方をまとめました。",
         *CHIREKI, L2)),
    ("study-guides/kyotsu-rika/index.html", "r522-rika-kiso",
     sec("r522-rika-kiso", "理科の対策は、理科基礎の選び方から始める",
         "共通テストの理科を確認する際は、文系・理系いずれでも使う理科基礎の科目選びが起点になります。物理基礎・化学基礎・生物基礎・地学基礎から2科目を決める基準を整理しました。",
         *KISO, L)),
    ("study-guides/bunri-sentaku/index.html", "r522-bunri-kiso",
     sec("r522-bunri-kiso", "文理選択の次は、理科基礎の科目選び",
         "文理選択が決まったら、次に決めるのが理科基礎の2科目です。4科目それぞれの特徴と、自分の得意・志望先に合わせた選び方をまとめました。",
         *KISO, L2)),
]

def add_section(rel, sec_id, section, href):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1

if __name__ == "__main__":
    total = 0
    for rel, sec_id, section in SECTIONS:
        href = section.split('<a href="')[1].split('"')[0]
        # href は対象ページのパス（リンクリスト内の最初の a は対象リンクとは限らないため、ul 内のリンクを使う）
        href = section.split("<li><a href=\"")[1].split('"')[0]
        total += add_section(rel, sec_id, section, href)
    print("total changes:", total)
