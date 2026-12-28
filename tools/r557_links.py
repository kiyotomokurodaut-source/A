#!/usr/bin/env python3
"""r557: 被リンク最弱ページの文脈リンク補完・第28ラウンド。冪等。
被リンク8件帯から未対象の6件を選定し、関連ページ12件から各+2を配線する。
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
WABUN = ("/kijutsu/wabun-eiyaku/", "和文英訳の対策", "日本語を英語に訳し分ける進め方")
NANNIDO = ("/kousotsu-nintei/nannido/", "高卒認定の難易度", "科目ごとの難しさの見方と進め方")
NITTO = ("/kyotsu-riyou/nittokomasen/", "日東駒専の共通テスト利用入試", "方式の確認と出願判断の進め方")
MOSHI = ("/moshi-katsuyou/todai-kyodai-moshi/", "東大・京大模試の活用法", "冠模試の結果の読み方と次の一手")
FUKUSHU = ("/sankosho-fukushuu/fukushuu-hou/", "参考書の復習法", "解き直しの間隔と進め方")
BUNGAKU = ("/shoronbun-gakubu/bungaku/", "文学部の小論文対策", "学部に合わせた書き方の進め方")
SECTIONS = [
    ("specialty/eigo/index.html", sec("r557-eigo-wabun", "英語の科目対策とあわせて、和文英訳の訳し分け方も型として持っておく", "記述式の英語では、日本語をどう英語に訳し分けるかで和文英訳の得点が安定します。訳し分けの手順を確認してください。", *WABUN, L)),
    ("study-guides/eitango-teichaku/index.html", sec("r557-tango-wabun", "英単語の定着とあわせて、和文英訳で使える形までつなげておく", "覚えた単語は、和文英訳の中で使えてこそ得点になります。単語の定着を英訳の進め方へつなげる形をまとめました。", *WABUN, L2)),
    ("study-guides/futoko-daigaku-juken/index.html", sec("r557-futoko-nannido", "不登校からの大学受験を考える際に、高卒認定の難易度の見方も知っておく", "高卒認定を使う進め方では、科目ごとの難しさの見方を先に知っておくと計画が立てやすくなります。", *NANNIDO, L)),
    ("specialty/futoukou-tsushin/index.html", sec("r557-futoukou-nannido", "不登校・通信制からの受験の選択肢として、高卒認定の難易度も確認しておく", "通信制や不登校からの進学では、高卒認定を経由する進め方も選択肢になります。難易度の見方と進め方をまとめました。", *NANNIDO, L2)),
    ("specialty/nitto-komasen/index.html", sec("r557-nitto-kyotsuriyou", "日東駒専の対策とあわせて、共通テスト利用入試の方式も確認しておく", "日東駒専は共通テスト利用の方式も選択肢になります。出願判断の前に、方式の確認と進め方を整理しました。", *NITTO, L)),
    ("study-guides/kyotsu-riyo-nyushi/index.html", sec("r557-kyotsuriyo-nitto", "共通テスト利用入試の全体像とあわせて、日東駒専の方式も個別に確認しておく", "共通テスト利用は大学ごとに方式が異なります。日東駒専の方式の確認と出願判断の進め方を個別にまとめました。", *NITTO, L2)),
    ("moshi/index.html", sec("r557-moshi-todaikyodai", "模試の活用法とあわせて、東大・京大模試の使い方も型を持っておく", "東大・京大を志望する場合は、冠模試の結果の読み方と次の一手の決め方で得られるものが変わります。活用の型をまとめました。", *MOSHI, L)),
    ("specialty/todai/index.html", sec("r557-todai-moshi", "東京大学の対策とあわせて、東大・京大模試の活用法も確認しておく", "冠模試は受けた後の振り返りで差がつきます。結果の読み方と次の一手の決め方を確認してください。", *MOSHI, L2)),
    ("study-guides/kakomon-score-stuck/index.html", sec("r557-kakomon-fukushu", "過去問の点が伸びない原因とあわせて、参考書の復習法も見直しておく", "点が伸びない背景には、解き直しの進め方が合っていない場合があります。参考書の復習法を見直す形をまとめました。", *FUKUSHU, L)),
    ("specialty/sugaku/index.html", sec("r557-sugaku-fukushu", "数学の科目対策とあわせて、参考書の復習の進め方も決めておく", "数学は解き直しの間隔と進め方で定着が変わります。参考書の復習法を型として持っておいてください。", *FUKUSHU, L2)),
    ("specialty/shoronbun/index.html", sec("r557-shoronbun-bungaku", "小論文の科目対策とあわせて、文学部向けの書き方も確認しておく", "文学部の小論文は、学部に合わせた書き方の進め方で差がつきます。文学部向けの対策をまとめました。", *BUNGAKU, L)),
    ("specialty/waseda-bungaku/index.html", sec("r557-wasedabungaku-bungaku", "早稲田大学文学部の対策とあわせて、文学部の小論文の進め方も押さえておく", "文学部志望では小論文の書き方も対策の柱になります。学部に合わせた進め方を確認してください。", *BUNGAKU, L2)),
]
def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip"); return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}"); return 1
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
