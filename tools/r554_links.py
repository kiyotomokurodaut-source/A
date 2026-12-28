#!/usr/bin/env python3
"""r554: 被リンク最弱ページの文脈リンク補完・第25ラウンド（r553の続き）。冪等。
全数再計測で被リンク7件帯の残り2件と8件帯から未対象の4件を選定：
nyugaku-jitai、shiritsu-zenjitsu、koko-juken/chu1、koko-juken/rika、
koko-juken/shakai、online-juku/chugaku-juken。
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

JITAI = ("/study-guides/nyugaku-jitai/", "合格後の入学辞退の手続き", "連絡の進め方と入学金の扱い")
ZENJITSU = ("/study-guides/shiritsu-zenjitsu/", "私立大学一般入試の前日の過ごし方", "確認リストと勉強の切り上げ方")
CHU1 = ("/koko-juken/chu1/", "中1から塾に通う前に決める3つのこと", "高校受験の3年計画")
RIKA = ("/koko-juken/rika/", "高校受験理科の勉強法", "分野別の優先順と覚え方")
SHAKAI = ("/koko-juken/shakai/", "高校受験社会の勉強法", "地理・歴史・公民の順番")
CHUGAKU = ("/online-juku/chugaku-juken/", "オンライン塾で中学受験", "東大卒塾長が1対1で指導する進め方")

SECTIONS = [
    ("study-guides/gokaku-go-nyugaku-mae/index.html",
     sec("r554-gokago-jitai", "入学前の準備とあわせて、辞退する場合の手続きの進め方も知っておく",
         "合格後の動きは入学する大学への準備だけではありません。辞退する大学への連絡の進め方と入学金の扱いを先に知っておくと、期限に慌てずに対応できます。",
         *JITAI, L)),
    ("study-guides/heigan-koukai/index.html",
     sec("r554-koukai-jitai", "併願の結果整理では、入学辞退の連絡と期限の扱いもセットで確認する",
         "併願校の結果が出そろった後は、進学先の決定とあわせて、辞退する大学への連絡の進め方と入学金の扱いを確認しておく必要があります。手続きの順番を整理しました。",
         *JITAI, L2)),
    ("study-guides/kyotsu-zenjitsu-tojitsu/index.html",
     sec("r554-kyotsuzenjitsu-shiritsu", "共通テスト前日の確認とあわせて、私立一般入試の前日の過ごし方も型を持っておく",
         "前日の過ごし方は試験の種類ごとに確認項目が変わります。私立大学の一般入試に向けた確認リストと、勉強の切り上げ方も型として持っておくと本番期が安定します。",
         *ZENJITSU, L)),
    ("koko-juken/zenjitsu/index.html",
     sec("r554-kokozenjitsu-shiritsu", "高校受験の前日の型とあわせて、大学受験の私立一般入試の前日の確認も見ておく",
         "前日の準備の考え方は受験の段階を問わず通じますが、大学受験の私立一般入試では持ち物や移動の確認項目が変わります。確認リストと切り上げ方をまとめました。",
         *ZENJITSU, L2)),
    ("koko-juken/juku-itsukara/index.html",
     sec("r554-itsukara-chu1", "通い始める時期を決めたら、中1のうちに決める3つのことも揃えておく",
         "塾に通い始める時期の判断とあわせて、中1の段階で何を決めておくかが高校受験の3年計画の土台になります。決めるべき3つのことを整理しました。",
         *CHU1, L)),
    ("koko-juken/moshi/index.html",
     sec("r554-moshi-chu1", "模試の使い方を考える前に、中1からの3年計画の起点を押さえておく",
         "模試は計画の中に位置づけてこそ活きます。中1から塾に通う前に決める3つのことと、高校受験までの3年計画の起点を先に確認してください。",
         *CHU1, L2)),
    ("koko-juken/sugaku-shomei/index.html",
     sec("r554-shomei-rika", "数学の証明の進め方とあわせて、理科の分野別の優先順も決めておく",
         "高校受験の理数科目は、科目ごとに進め方が異なります。理科は分野別の優先順と覚え方を先に決めておくと、演習の配分がぶれにくくなります。",
         *RIKA, L)),
    ("koko-juken/kobetsu/index.html",
     sec("r554-kobetsu-rika", "個別指導の使い方を考える際に、理科の勉強法の型も科目側から押さえておく",
         "指導の形を決めるだけでなく、理科は分野ごとの優先順と覚え方という科目側の型があると、授業と自習の役割分担が決めやすくなります。",
         *RIKA, L2)),
    ("koko-juken/eigo-listening/index.html",
     sec("r554-listening-shakai", "英語の聞き取り対策と並行して、社会の地理・歴史・公民の順番も決めておく",
         "高校受験の科目対策は、科目ごとに進める順番を決めておくことが共通の土台です。社会は地理・歴史・公民の順番の決め方を整理しました。",
         *SHAKAI, L)),
    ("koko-juken/moshi/index.html",
     sec("r554-moshi-shakai", "模試の結果の見方とあわせて、社会の科目内の順番の決め方も持っておく",
         "模試で社会の得点が安定しない場合は、地理・歴史・公民のどこから手をつけるかという順番の問題が隠れていることがあります。順番の決め方をまとめました。",
         *SHAKAI, L2)),
    ("online-juku/erabikata/index.html",
     sec("r554-erabikata-chugaku", "オンライン塾の選び方を確認したら、中学受験での具体的な進め方も見ておく",
         "選び方の基準を持ったうえで、中学受験でオンライン塾をどう使うかという具体像を見ておくと、学年や志望校に合うかの判断がしやすくなります。",
         *CHUGAKU, L)),
    ("chugaku-juken/oya-support/index.html",
     sec("r554-oyasupport-chugaku", "保護者の伴走の形の一つとして、オンライン塾で中学受験に取り組む形も知っておく",
         "中学受験の伴走は通塾だけが形ではありません。東大卒塾長が1対1で指導するオンライン塾という形と、その進め方をまとめました。",
         *CHUGAKU, L2)),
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
