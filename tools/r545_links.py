#!/usr/bin/env python3
"""r545: 被リンク最弱ページの文脈リンク補完・第18ラウンド（r544の続き）。冪等。
全数再計測で8件帯から過去ラウンド未対象の6件を選定：
oya-soudan、saijuken、koko-juken/eigo-listening、kousotsu-nintei/shutsugan、
eigo-jiyu-eisakubun、kankandoritsu-exam-guide（いずれも8件→10件）。
強い関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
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

OYA = ("/juku/oya-soudan/", "保護者からの相談の進め方", "相談で伝える内容と確認事項")
SAI = ("/juku/saijuken/", "再受験の進め方", "再挑戦の計画と注意点")
LIS = ("/koko-juken/eigo-listening/", "高校受験の英語リスニング対策", "音源の聞き方と配点の見方")
KOU = ("/kousotsu-nintei/shutsugan/", "高卒認定試験の出願手続き", "出願期間と必要書類の確認")
EIS = ("/study-guides/eigo-jiyu-eisakubun/", "英語の自由英作文の書き方", "構成の作り方と添削の受け方")
KAN = ("/study-guides/kankandoritsu-exam-guide/", "関関同立の受験ガイド", "4大学の方式と対策の全体像")

SECTIONS = [
    ("for-parents/index.html", "r545-parents-oya",
     sec("r545-parents-oya", "保護者だけで悩まず、相談で伝える内容を先に整理しておく",
         "子どもの受験について保護者が相談するときは、現在の成績や志望校だけでなく、家庭で見えている学習の様子まで伝えると、対策の優先順位が立てやすくなります。保護者からの相談の進め方をまとめました。",
         *OYA, L)),
    ("study-guides/parents-kou2-haru/index.html", "r545-pkou2-oya",
     sec("r545-pkou2-oya", "高2の春の保護者相談は、志望校を決める前の情報整理から始める",
         "高2の春は、志望校が固まっていない段階でも、科目の得意・不得意と家庭の希望を整理して相談しておくと、高3になってからの計画が立てやすくなります。保護者からの相談の進め方を整理しました。",
         *OYA, L2)),
    ("specialty/ronin/index.html", "r545-ronin-sai",
     sec("r545-ronin-sai", "浪人と並んで、再受験という進み方も早めに全体像を知っておく",
         "一度進学や就職をした後に大学受験へ戻る再受験は、浪人とは手続きも学習環境も異なります。選択肢として検討する場合は、計画の立て方を先に確認しておくと判断がしやすくなります。再受験の進め方をまとめました。",
         *SAI, L)),
    ("takkyo/index.html", "r545-takkyo-sai",
     sec("r545-takkyo-sai", "宅浪の計画を立てる前に、再受験の進め方もあわせて確認を",
         "自宅中心で受験勉強を進める場合でも、再受験では出願資格や手続きの確認が先に必要になることがあります。宅浪の計画とあわせて確認しておくと漏れを防げます。再受験の進め方を整理しました。",
         *SAI, L2)),
    ("study-guides/eigo-listening-taisaku/index.html", "r545-lis-koko",
     sec("r545-lis-koko", "リスニング対策の考え方は、高校受験の英語にもそのまま応用できる",
         "音源を聞く回数やメモの取り方といったリスニング対策の基本は、高校受験の英語でも共通します。配点や出題形式は都道府県で異なるため、一般論として読み方をまとめました。高校受験の英語リスニング対策を整理しました。",
         *LIS, L)),
    ("study-guides/koukou-juken-eigo/index.html", "r545-koukou-lis",
     sec("r545-koukou-lis", "高校受験の英語は、リスニングの配点と聞き方も先に押さえる",
         "高校受験の英語対策では、長文や英作文に目が向きがちですが、リスニングの配点が大きい地域もあります。音源の聞き方と対策の順番を確認しておくと計画が立てやすくなります。高校受験の英語リスニング対策をまとめました。",
         *LIS, L2)),
    ("specialty/futoukou-tsushin/index.html", "r545-futoko-kou",
     sec("r545-futoko-kou", "不登校・通信制からの進路では、高卒認定の出願手続きも選択肢に入る",
         "高校に通いながら、あるいは通わずに高卒認定試験を経て大学受験へ進む進路もあります。その場合は出願期間と必要書類の確認が最初の関門になります。高卒認定試験の出願手続きをまとめました。",
         *KOU, L)),
    ("kousotsu-nintei/futoko-kousotsu/index.html", "r545-futoko2-kou",
     sec("r545-futoko2-kou", "高卒認定を目指すなら、出願の時期と書類を最初に確認しておく",
         "不登校の期間がある場合の高卒認定の活用は、科目免除の有無とあわせて、出願の時期と必要書類を先に確認しておくことで計画が具体化します。高卒認定試験の出願手続きを整理しました。",
         *KOU, L2)),
    ("specialty/waseda-eigo/index.html", "r545-waseda-eisaku",
     sec("r545-waseda-eisaku", "早稲田の英語対策では、自由英作文の構成の作り方も押さえる",
         "自由英作文が出る学部・方式では、語彙力だけでなく意見を組み立てる構成の型が得点を左右します。対策の順番を考える材料としてまとめました。英語の自由英作文の書き方を整理しました。",
         *EIS, L)),
    ("kijutsu/youyaku/index.html", "r545-youyaku-eisaku",
     sec("r545-youyaku-eisaku", "要約の力は、自由英作文で自分の意見を短くまとめる力にもつながる",
         "英文要約で身につく「要点を絞って言い換える」力は、自由英作文で限られた語数の中に意見を収める場面でも役立ちます。あわせて確認しておくと学習のつながりが見えます。英語の自由英作文の書き方をまとめました。",
         *EIS, L2)),
    ("specialty/kankandoritsu/index.html", "r545-kan-guide",
     sec("r545-kan-guide", "関関同立の対策を始める前に、4大学の受験の全体像を先に掴む",
         "関西大学・関西学院大学・同志社大学・立命館大学は、方式も科目も大学ごとに異なります。個別対策に入る前に全体像を掴んでおくと、併願の組み立ても進めやすくなります。関関同立の受験ガイドをまとめました。",
         *KAN, L)),
    ("heigan-senryaku/kankandoritsu-march/index.html", "r545-heigan-guide",
     sec("r545-heigan-guide", "関関同立とMARCHの併願を考えるなら、関関同立側の全体像も確認を",
         "関関同立とMARCHを併願する場合は、関関同立4大学の方式と日程の全体像を先に押さえておくと、出願の重なりや科目の負担を比べやすくなります。関関同立の受験ガイドを整理しました。",
         *KAN, L2)),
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
        href = section.split("<li><a href=\"")[1].split('"')[0]
        total += add_section(rel, sec_id, section, href)
    print("total changes:", total)
