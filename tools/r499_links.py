#!/usr/bin/env python3
"""r499: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第2ラウンド（r494の続き）。冪等。
対象6件（parents-kou2-fuyu 3件、shiritsu-zenjitsu 3件、kou2-3gakki 4件、kyotsu-tokei 5件、
kyotsu-jiko-saiten-yarikata 6件、kyotsu-seiseki-tsuchi 6件。r494補完済み6件・r498新規3件・
/404.html・/business/ai-training/ は対象外）へ、強い関連ページ12件から文脈リンク節を新設し各+2を配線する。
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
PKF = ("/study-guides/parents-kou2-fuyu/", "高2の冬に親ができること", "新高3の始動を支える関わり方")
SZ = ("/study-guides/shiritsu-zenjitsu/", "私立大学一般入試の前日の過ごし方", "確認リストと勉強の切り上げ方")
K3 = ("/study-guides/kou2-3gakki/", "高2の3学期の過ごし方", "高3の0学期にやることと春休みへの引き継ぎ")
TOKEI = ("/study-guides/kyotsu-tokei/", "共通テストの時計ルール", "試験室に時計はない前提の時間管理")
SAITEN = ("/study-guides/kyotsu-jiko-saiten-yarikata/", "共通テスト自己採点のやり方", "解答速報の使い方と採点ミスを防ぐ手順")
TSUCHI = ("/study-guides/kyotsu-seiseki-tsuchi/", "共通テストの点数はいつ分かる？", "成績通知の仕組みと自己採点で出願する理由")

SECTIONS = [
    ("study-guides/kou2-fuyuyasumi/index.html", "r499-kou2fuyu-pkf",
     sec("r499-kou2fuyu-pkf", "保護者の方へ：高2の冬に親ができること",
         "冬休みの学習は本人の計画が軸ですが、生活リズムの整え方や声かけなど、家庭で支えられる部分もあります。新高3の始動を家庭でどう支えるか、保護者向けに整理しました。",
         *PKF, L2)),
    ("study-guides/juken-oya-dekirukoto/index.html", "r499-oya-pkf",
     sec("r499-oya-pkf", "高2の冬から始めるなら：親の関わり方は早めに切り替える",
         "受験生の親ができることは、学年が上がるにつれて変わっていきます。高2の冬は、受験が本格化する前に家庭の関わり方を整えるのに向いた時期です。",
         *PKF, L2)),
    ("honban/mochimono/index.html", "r499-mochimono-sz",
     sec("r499-mochimono-sz", "私立の一般入試を受ける方へ：前日の過ごし方",
         "持ち物の準備は、前日チェックの一部です。私立大学の一般入試に絞って、前日に確認することと、勉強を切り上げる目安をリストにしました。",
         *SZ, L)),
    ("honban/suimin/index.html", "r499-suimin-sz",
     sec("r499-suimin-sz", "私立入試の前夜も、過ごし方全体で整える",
         "睡眠は前日の過ごし方の一部です。私立の一般入試の前日にやることとやめることを、確認リストの形でまとめました。",
         *SZ, L)),
    ("study-guides/kou2-juku/index.html", "r499-kou2juku-k3",
     sec("r499-kou2juku-k3", "塾を使い始めるなら、高2の3学期の過ごし方とセットで",
         "高2の3学期は「高3の0学期」とも呼ばれる、受験勉強の助走期間です。塾の活用と並行して、この時期にやることと春休みへの引き継ぎを整理しました。",
         *K3, L)),
    ("study-guides/kou2-eigo/index.html", "r499-kou2eigo-k3",
     sec("r499-kou2eigo-k3", "英語の進め方は、3学期全体の過ごし方で決まる",
         "高2の3学期に英語をどこまで進めるかは、全体の計画と切り離せません。0学期にやることの全体像を確認しておきましょう。",
         *K3, L)),
    ("study-guides/kyotsu-math-time/index.html", "r499-mathtime-tokei",
     sec("r499-mathtime-tokei", "時間配分の前提：試験室に時計はない",
         "数学の時間配分は、経過時間をどう確認できるかという前提で組み立てる必要があります。共通テストの試験室の時計ルールと、時計がない前提での時間の管理方法を確認しておきましょう。",
         *TOKEI, L)),
    ("study-guides/kyotsu-english-time/index.html", "r499-engtime-tokei",
     sec("r499-engtime-tokei", "英語の時間配分も、時計ルールの確認から",
         "リーディングの時間配分を本番で機能させるには、試験室に時計がない前提を知っておくことが欠かせません。ルールと時間の測り方をまとめました。",
         *TOKEI, L)),
    ("study-guides/shutsugan-tetsuzuki/index.html", "r499-tetsuzuki-saiten",
     sec("r499-tetsuzuki-saiten", "出願の判断材料は、自己採点の精度で決まる",
         "国公立の出願は、自己採点の結果をもとに判断します。解答速報の使い方と採点ミスを防ぐ手順を、出願手続きの流れとあわせて確認してください。",
         *SAITEN, L)),
    ("study-guides/kyotsu-riyo-nyushi/index.html", "r499-riyo-saiten",
     sec("r499-riyo-saiten", "共テ利用の出願判断を分ける、自己採点のやり方",
         "共通テスト利用方式では、自己採点の精度が出願判断の精度に直結します。解答速報の使い方と、採点ミスを防ぐ手順を整理しました。",
         *SAITEN, L)),
    ("study-guides/kyotsu-after-switch/index.html", "r499-switch-tsuchi",
     sec("r499-switch-tsuchi", "切り替えの前に：点数の通知はいつ来るのか",
         "共通テストの正式な成績通知は、出願の判断には間に合いません。自己採点で出願する理由と、成績通知の仕組みを先に押さえておきましょう。",
         *TSUCHI, L)),
    ("study-guides/kyotsu-1month-left/index.html", "r499-1month-tsuchi",
     sec("r499-1month-tsuchi", "本番の先にある手続き：点数はいつ分かる？",
         "直前期の今は勉強が中心ですが、試験後の流れを一度見ておくと、当日の判断がぶれにくくなります。成績通知の仕組みと、自己採点で出願する理由をまとめました。",
         *TSUCHI, L)),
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
