#!/usr/bin/env python3
"""r519: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第6ラウンド（r494・r499・r506・r510・r516の続き）。冪等。
対象6件は全数再計測（2,994ページ、リンク元ページ数で集計）で最弱だったページ：
manabinaoshi-bunkei-hajimekata 5件、shakaijin-dokugaku-tsuzukanai 5件（いずれも r518 の新規ページ）、
manabinaoshi-mokuhyo-settei 6件（r518新規）、hosei-t-nittei 7件、nitto-komasen-kobun 7件、sogogata-yametoke 7件。
/404.html・/business/ai-training/・r494・r499・r506・r510・r516補完済み各6件は対象外。
同数7件の suberidome-nankou は次回ラウンド候補として見送り。
強い関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。数値・実績の新規主張は入れない。"""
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
LS = "学び直しの進め方に迷う方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
LS2 = "一人で抱え込まず、まずは状況を聞かせてください。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
BUNKEI = ("/study-guides/manabinaoshi-bunkei-hajimekata/", "文系科目の学び直しの始め方", "英語・国語・歴史の進め方")
DOKU = ("/study-guides/shakaijin-dokugaku-tsuzukanai/", "社会人の独学が続かない理由", "やめ時ではなく直し方で考える")
MOKUHYO = ("/study-guides/manabinaoshi-mokuhyo-settei/", "学び直しの目標設定", "社会人が目的別に決める勉強の進め方")
HOSEIT = ("/specialty/hosei-t-nittei/", "法政大学のT日程", "2科目250点と英語外部試験利用")
NITTOKOBUN = ("/specialty/nitto-komasen-kobun/", "日東駒専で漢文がいらない方式", "4大学の国語の出題範囲")
YAMETOKE = ("/study-guides/sogogata-yametoke/", "総合型選抜をやめとけと言われる理由", "向いている人・向いていない人の見極め")

SECTIONS = [
    ("study-guides/manabinaoshi-kokugo/index.html", "r519-kokugo-bunkei",
     sec("r519-kokugo-bunkei", "国語だけでなく、文系科目全体の始め方も押さえておく",
         "国語の学び直しを始める方の中には、英語や歴史もあわせて学び直したいという方が少なくありません。文系科目全体で見たときの始め方と進め方を整理しました。",
         *BUNKEI, LS)),
    ("online-juku/shakaijin/index.html", "r519-online-bunkei",
     sec("r519-online-bunkei", "社会人の学び直しは、科目ごとの始め方から",
         "社会人の学び直しでは、どの科目から・どの順番で始めるかで続けやすさが変わります。英語・国語・歴史といった文系科目の始め方をまとめました。",
         *BUNKEI, LS2)),
    ("study-guides/dokugaku-genkai/index.html", "r519-genkai-doku",
     sec("r519-genkai-doku", "独学が続かないのは、社会人によくある悩みです",
         "独学の限界を感じる背景には、時間の作り方や進め方の設計の問題が隠れていることがあります。社会人の独学が続かない理由と、直し方の考え方を整理しました。",
         *DOKU, LS)),
    ("study-guides/dokugaku-susumekata/index.html", "r519-susume-doku",
     sec("r519-susume-doku", "独学の進め方を見直す前に、続かない理由を知っておく",
         "独学の進め方そのもの以前に、なぜ続かなくなるのかを知っておくと、計画の立て直しがしやすくなります。社会人の独学が続かない理由と対処の方向をまとめました。",
         *DOKU, LS2)),
    ("study-guides/shakaijin-benkyo-jikan/index.html", "r519-jikan-mokuhyo",
     sec("r519-jikan-mokuhyo", "勉強時間の作り方は、目標設定とセットで考える",
         "社会人の勉強時間は、目標が定まってはじめて配分が決まります。目的別に目標を設定し、進め方を決める考え方を整理しました。",
         *MOKUHYO, LS)),
    ("study-guides/shakaijin-nyushi/index.html", "r519-nyushi-mokuhyo",
     sec("r519-nyushi-mokuhyo", "社会人入試を目指すなら、まず目標設定から",
         "社会人入試に向けた学び直しでは、志望先や目的に合わせた目標設定が起点になります。目的別に目標を決める手順と進め方をまとめました。",
         *MOKUHYO, LS2)),
    ("specialty/anaba-shihyo/index.html", "r519-shihyo-hoseit",
     sec("r519-shihyo-hoseit", "穴場の方式として知られる、法政大学のT日程",
         "少ない科目で受けられる方式は、穴場度の考え方でも重要な論点です。法政大学のT日程について、2科目250点の仕組みと英語外部試験利用を整理しました。",
         *HOSEIT, L)),
    ("specialty/march-eigo/index.html", "r519-marcheigo-hoseit",
     sec("r519-marcheigo-hoseit", "MARCHの英語対策では、法政T日程の外部試験利用も選択肢に",
         "MARCHの英語の得点設計を考えるときは、英語外部試験を利用できる方式もあわせて確認しておくと有利です。法政大学のT日程の仕組みをまとめました。",
         *HOSEIT, L2)),
    ("specialty/nitto-komasen-kokugo/index.html", "r519-nittokokugo-kobun",
     sec("r519-nittokokugo-kobun", "日東駒専の国語は、漢文がいらない方式も確認を",
         "日東駒専の国語対策では、出題範囲の確認が欠かせません。漢文が出題されない方式がある大学について、4大学の国語の範囲を整理しました。",
         *NITTOKOBUN, L)),
    ("specialty/sokei-kobun/index.html", "r519-sokei-nittokobun",
     sec("r519-sokei-nittokobun", "古文・漢文の負担は、志望帯ごとに比べられます",
         "早慶の古文の負担とあわせて、日東駒専で漢文がいらない方式も知っておくと、併願の組み立てがしやすくなります。4大学の国語の出題範囲をまとめました。",
         *NITTOKOBUN, L2)),
    ("study-guides/suisen-itsukara/index.html", "r519-itsukara-yametoke",
     sec("r519-itsukara-yametoke", "推薦の準備を始める前に、総合型の向き不向きも確認を",
         "推薦入試の準備をいつから始めるかを考えるときは、総合型選抜が自分に合っているかの見極めも先に済ませておくと安心です。やめとけと言われる理由と、向いている人の特徴を整理しました。",
         *YAMETOKE, L)),
    ("study-guides/sogogata-shorui-kakikata/index.html", "r519-shorui-yametoke",
     sec("r519-shorui-yametoke", "書類の書き方に入る前に、総合型を選ぶかどうかの判断を",
         "総合型選抜の書類は手間がかかる分、出願を決める前に向き不向きを判断しておくことが大切です。やめとけと言われる理由と、向いている人・向いていない人の見極めをまとめました。",
         *YAMETOKE, L2)),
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
