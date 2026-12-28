#!/usr/bin/env python3
"""r555: 被リンク最弱ページの文脈リンク補完・第26ラウンド。冪等。
被リンク8件帯から未対象の6件を選定：
eigo-choubun、youyaku、kousotsu-nintei/eigo、kokugo-kobun、moshi 1week、kamen-ronin。
関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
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

CHOUBUN = ("/kyotsu-daimon/eigo-choubun/", "共通テスト英語長文の読み方と順番", "第3〜8問の読み方と時間配分")
YOUYAKU = ("/kijutsu/youyaku/", "要約の対策", "段落の主張を拾い字数にまとめる進め方")
KOUSOTSU_EIGO = ("/kousotsu-nintei/eigo/", "高卒認定の英語", "出題範囲と独学の進め方")
KOBUN = ("/kyotsu-taisaku/kokugo-kobun/", "共通テスト国語の古文対策", "単語と文法の順番")
MOSHI1W = ("/moshi-katsuyou/1week/", "模試前1週間の過ごし方", "範囲と時間配分の確認")
KAMEN = ("/online-juku/kamen-ronin/", "仮面浪人向けオンライン塾", "大学と両立する学習計画")

SECTIONS = [
    ("kyotsu/eigo/index.html",
     sec("r555-eigo-choubun", "共通テスト英語の全体像とあわせて、長文の大問別の読み方も押さえておく",
         "共通テストの英語は長文の配分で差がつきます。大問ごとに読み方と解く順番を型として持っておくと、時間配分が安定します。",
         *CHOUBUN, L)),
    ("specialty/kyotsu-test/index.html",
     sec("r555-kyotsutest-choubun", "共通テスト対策の柱の一つとして、英語長文の大問別の型も確認しておく",
         "共通テスト対策は科目ごとの型の積み重ねです。英語長文は第3〜8問の読み方と順番を先に決めておくと、演習の効果が上がります。",
         *CHOUBUN, L2)),
    ("specialty/kokugo/index.html",
     sec("r555-kokugo-youyaku", "国語の科目対策とあわせて、要約の書き方の型も押さえておく",
         "記述式の国語では、本文の主張を短くまとめる要約の力が土台になります。段落ごとの主張の拾い方と字数へのまとめ方を整理しました。",
         *YOUYAKU, L)),
    ("specialty/march-kokugo/index.html",
     sec("r555-marchkokugo-youyaku", "MARCHの国語対策とあわせて、要約の進め方も型として持っておく",
         "MARCHの国語で記述が絡む学部では、要約の進め方が得点の安定につながります。段落の主張を拾う手順を確認してください。",
         *YOUYAKU, L2)),
    ("study-guides/futoko-daigaku-juken/index.html",
     sec("r555-futoko-kousotsu-eigo", "不登校からの大学受験を考える際に、高卒認定の英語の進め方も知っておく",
         "進路の選択肢として高卒認定を使う場合、英語は出題範囲と独学の進め方を先に知っておくと計画が立てやすくなります。",
         *KOUSOTSU_EIGO, L)),
    ("specialty/futoukou-tsushin/index.html",
     sec("r555-futoukou-kousotsu-eigo", "不登校・通信制からの受験の選択肢として、高卒認定の英語も確認しておく",
         "通信制や不登校からの進学では、高卒認定を経由する進め方も選択肢になります。英語の出題範囲と独学の進め方をまとめました。",
         *KOUSOTSU_EIGO, L2)),
    ("kyotsu/index.html",
     sec("r555-kyotsu-kobun", "共通テスト全体の対策とあわせて、国語の古文の進める順番も決めておく",
         "共通テストの国語は古文の配点も無視できません。単語と文法のどちらから進めるかという順番を先に決めておくと、対策がぶれにくくなります。",
         *KOBUN, L)),
    ("kyotsu/kobun/index.html",
     sec("r555-kobun-kobuntaisaku", "古文の読み方とあわせて、共通テスト向けの単語・文法の順番も確認しておく",
         "古文の対策は、読み方の型と、共通テスト向けに単語・文法を進める順番の両方で決まります。順番の決め方を整理しました。",
         *KOBUN, L2)),
    ("moshi/index.html",
     sec("r555-moshi-1week", "模試の活用法とあわせて、模試前1週間の過ごし方も型を持っておく",
         "模試は受ける前の1週間の使い方で得られるものが変わります。範囲と時間配分の確認の進め方をまとめました。",
         *MOSHI1W, L)),
    ("study-guides/moshi-kekka-mikata/index.html",
     sec("r555-kekka-1week", "模試の結果の見方とあわせて、次の模試前1週間の使い方も決めておく",
         "結果の振り返りは、次の模試までの過ごし方に繋げてこそ活きます。模試前1週間に何を確認するかの型を持っておいてください。",
         *MOSHI1W, L2)),
    ("specialty/ronin/index.html",
     sec("r555-ronin-kamen", "浪人の進め方とあわせて、仮面浪人で大学と両立する形も知っておく",
         "大学に通いながら再受験を目指す仮面浪人は、通常の浪人とは時間の使い方が変わります。両立する学習計画の立て方をまとめました。",
         *KAMEN, L)),
    ("juku/kisotsu/index.html",
     sec("r555-kisotsu-kamen", "既卒の塾選びとあわせて、仮面浪人向けのオンラインの形も確認しておく",
         "既卒の進め方の中でも、大学と両立する仮面浪人はオンラインの形が合う場合があります。学習計画の立て方を確認してください。",
         *KAMEN, L2)),
]

def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1

if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
