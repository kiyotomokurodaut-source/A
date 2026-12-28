#!/usr/bin/env python3
"""r556: 被リンク最弱ページの文脈リンク補完・第27ラウンド。冪等。
被リンク8件帯から未対象の6件を選定：
kobun、kousotsu-nintei/sugaku、eibun-wayaku、kyotsu-riyou/rikkyo、moshi tojitsu、sugaku-sankosho。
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

KOBUN = ("/kyotsu/kobun/", "共通テスト古文の読み方", "単語・文法と本文の読み進め方")
KOUSOTSU_SU = ("/kousotsu-nintei/sugaku/", "高卒認定の数学", "出題範囲と独学の進め方")
WAYAKU = ("/kijutsu/eibun-wayaku/", "英文和訳の対策", "下線部和訳で訳し分ける進め方")
RIKKYO = ("/kyotsu-riyou/rikkyo/", "立教大学の共通テスト利用入試", "方式の確認と出願判断の進め方")
TOJITSU = ("/moshi-katsuyou/tojitsu/", "模試当日の過ごし方", "当日の時間配分と見直しの進め方")
SANKOSHO = ("/online-juku/sugaku-sankosho/", "オンライン塾での数学参考書の使い方", "参考書の選び方と進め方")

SECTIONS = [
    ("kyotsu-taisaku/kokugo-kobun/index.html",
     sec("r556-kobuntaisaku-kobun", "共通テストの古文対策とあわせて、古文の読み方そのものも押さえておく",
         "古文の対策は、単語・文法の順番だけでなく、本文をどう読み進めるかという読み方の型でも差がつきます。読み方の基本を整理しました。",
         *KOBUN, L)),
    ("specialty/kokugo/index.html",
     sec("r556-kokugo-kobun", "国語の科目対策とあわせて、共通テスト古文の読み方も確認しておく",
         "共通テストの国語では古文の読み方が得点の土台になります。単語・文法を本文の読み進め方にどうつなげるかをまとめました。",
         *KOBUN, L2)),
    ("study-guides/futoko-daigaku-juken/index.html",
     sec("r556-futoko-kousotsu-sugaku", "不登校からの大学受験を考える際に、高卒認定の数学の進め方も知っておく",
         "進路の選択肢として高卒認定を使う場合、数学は出題範囲と独学の進め方を先に知っておくと計画が立てやすくなります。",
         *KOUSOTSU_SU, L)),
    ("specialty/futoukou-tsushin/index.html",
     sec("r556-futoukou-kousotsu-sugaku", "不登校・通信制からの受験の選択肢として、高卒認定の数学も確認しておく",
         "通信制や不登校からの進学では、高卒認定を経由する進め方も選択肢になります。数学の出題範囲と独学の進め方をまとめました。",
         *KOUSOTSU_SU, L2)),
    ("specialty/eigo/index.html",
     sec("r556-eigo-wayaku", "英語の科目対策とあわせて、英文和訳の訳し分け方も型として持っておく",
         "記述式の英語では、下線部をどう訳し分けるかで英文和訳の得点が安定します。訳し分の手順を確認してください。",
         *WAYAKU, L)),
    ("data/gyakubiki-kijutsu-hairitsu/index.html",
     sec("r556-hairitsu-wayaku", "記述の配点の見方とあわせて、英文和訳の対策も確認しておく",
         "記述問題の配点を意識するなら、英文和訳で部分点をどう積むかという進め方もあわせて押さえておくと対策が具体的になります。",
         *WAYAKU, L2)),
    ("specialty/rikkyo/index.html",
     sec("r556-rikkyo-kyotsuriyou", "立教大学の対策とあわせて、共通テスト利用入試の方式も確認しておく",
         "立教大学は共通テスト利用の方式も選択肢になります。出願判断の前に、方式の確認と進め方を整理しました。",
         *RIKKYO, L)),
    ("study-guides/kyotsu-riyo-nyushi/index.html",
     sec("r556-kyotsuriyo-rikkyo", "共通テスト利用入試の全体像とあわせて、立教大学の方式も個別に確認しておく",
         "共通テスト利用は大学ごとに方式が異なります。立教大学の方式の確認と出願判断の進め方を個別にまとめました。",
         *RIKKYO, L2)),
    ("moshi/index.html",
     sec("r556-moshi-tojitsu", "模試の活用法とあわせて、模試当日の過ごし方も型を持っておく",
         "模試は当日の時間配分と見直しの進め方で得られるものが変わります。当日の過ごし方の型をまとめました。",
         *TOJITSU, L)),
    ("study-guides/moshi-kekka-mikata/index.html",
     sec("r556-kekka-tojitsu", "模試の結果の見方とあわせて、次の模試当日の使い方も決めておく",
         "結果の振り返りは、次の模試当日の過ごし方に繋げてこそ活きます。当日の時間配分の型を持っておいてください。",
         *TOJITSU, L2)),
    ("specialty/sugaku/index.html",
     sec("r556-sugaku-sankosho", "数学の科目対策とあわせて、オンラインでの参考書の進め方も決めておく",
         "オンラインで数学を進める場合は、参考書の選び方と進め方の型が学習の軸になります。選び方と進め方を整理しました。",
         *SANKOSHO, L)),
    ("subject/math-1a/index.html",
     sec("r556-math1a-sankosho", "数学I・Aの学習とあわせて、参考書をオンラインで進める形も確認しておく",
         "数学の参考書は、オンライン塾と組み合わせることで進め方を管理しやすくなります。参考書の使い方を確認してください。",
         *SANKOSHO, L2)),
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
