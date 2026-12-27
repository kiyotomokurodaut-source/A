#!/usr/bin/env python3
"""r550: 被リンク最弱ページの文脈リンク補完・第22ラウンド（r549の続き）。冪等。
全数再計測で被リンク7件の6件を選定：
chugaku-shingakunen-saisho-1kagetsu、futoko-shusseki-atsukai、koukou-gakuhi-shienkin、
kyotsu-ato-tsuika-shutsugan、parents-kou2-haru、manabinaoshi-bunkei-hajimekata。
関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
数値・実績の新規主張は入れない。制度事項は要項・公式案内確認の留保付き一般論のみ。"""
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

SHIN = ("/study-guides/chugaku-shingakunen-saisho-1kagetsu/", "中学受験の新学年、最初の1か月で確認すること", "進級直後の調整ポイント")
SHUSSEKI = ("/study-guides/futoko-shusseki-atsukai/", "不登校の出席扱い制度", "学校外の学びが在籍校の出席になる仕組みと進め方")
GAKUHI = ("/study-guides/koukou-gakuhi-shienkin/", "私立高校の学費と就学支援金", "負担の見積もりと確認先")
TSUIKA = ("/study-guides/kyotsu-ato-tsuika-shutsugan/", "共通テスト後の追加出願", "まだ間に合う出願の増やし方と判断基準")
KOU2HARU = ("/study-guides/parents-kou2-haru/", "高2の春に保護者ができること", "受験学年の前に整える3つの支援")
MANABI = ("/study-guides/manabinaoshi-bunkei-hajimekata/", "文系科目の学び直しの始め方", "英語・国語・歴史の進め方")

SECTIONS = [
    ("study-guides/chugaku-gakko-erabi/index.html",
     sec("r550-gakkoerabi-shin", "学校選びとあわせて、新学年の最初の1か月の確認事項も押さえておく",
         "中学受験で学校選びを進める際は、進級直後の最初の1か月で何を確認するかも合わせて知っておくと、学年が上がる節目で慌てません。",
         *SHIN, L)),
    ("study-guides/koukou-shin-chu3-haruyasumi/index.html",
     sec("r550-shinchu3-shin", "新学年の立ち上がり方は、中学受験の新学年の確認事項とも通じる",
         "春休みから新学年へ進む流れは、中学受験の新学年で最初の1か月に確認すべきこととも重なります。進級直後の調整ポイントを整理しました。",
         *SHIN, L2)),
    ("study-guides/futoko-juku-erabi/index.html",
     sec("r550-jukuerabi-shusseki", "不登校の塾選びでは、出席扱い制度の仕組みも知っておく",
         "不登校のお子さんの塾選びを考えるときは、学校外の学びが在籍校の出席扱いになる制度の仕組みと進め方も知っておくと、学校との相談が進めやすくなります。扱いは学校ごとに異なるため、在籍校への確認が前提です。",
         *SHUSSEKI, L)),
    ("study-guides/futoko-teijisei-koukou/index.html",
     sec("r550-teiji-shusseki", "定時制高校を調べる前に、出席扱い制度で今の学びを出席につなげる道も確認する",
         "進路の形を調べる際は、出席扱い制度を使って現在の学びを在籍校の出席につなげる進め方も選択肢になります。制度の仕組みと学校への相談の進め方をまとめました。",
         *SHUSSEKI, L2)),
    ("study-guides/koukou-chu3-nenkan-nagare/index.html",
     sec("r550-nenkan-gakuhi", "中3の1年の流れとあわせて、私立高校の学費と就学支援金の確認先も押さえる",
         "中3の年間スケジュールを見通す際は、私立高校の学費の見積もりと就学支援金の確認先も早めに押さえておくと、出願校の判断がしやすくなります。金額や条件は年度と自治体で変わるため、公式案内で確認してください。",
         *GAKUHI, L)),
    ("study-guides/shiritsu-zenjitsu/index.html",
     sec("r550-zenjitsu-gakuhi", "私立高校の全日制を考えるなら、学費と就学支援金の見積もりもセットで確認する",
         "私立高校への進学を検討する際は、学費の負担の見積もりと就学支援金の対象・確認先を合わせて整理しておくことが大切です。",
         *GAKUHI, L2)),
    ("study-guides/kyotsu-riyo-ochita/index.html",
     sec("r550-riyo-tsuika", "共通テスト利用で届かなかった場合は、テスト後の追加出願という選択肢も知っておく",
         "共通テスト利用入試の結果を見てからでも、出願を増やせる追加出願の制度を持つ大学があります。判断基準と確認手順をまとめました。出願期間は大学ごとに異なるため、募集要項で必ず確認してください。",
         *TSUIKA, L)),
    ("study-guides/heigan-koukai/index.html",
     sec("r550-koukai-tsuika", "併願の後悔を減らすために、共通テスト後の追加出願の判断基準も用意しておく",
         "併願校の組み方を振り返る際は、本番後に追加で出願できる制度とその判断基準を知っておくと、選択肢を残しやすくなります。",
         *TSUIKA, L2)),
    ("study-guides/kou2-shibouko-kimekata/index.html",
     sec("r550-shibouko-kou2haru", "高2の志望校の決め方は、春に保護者ができる支援と合わせて考える",
         "高2で志望校を決めていく過程では、保護者が春のうちに整えておける支援も結果に影響します。受験学年前に整える3つの支援を整理しました。",
         *KOU2HARU, L)),
    ("study-guides/oya-juku-erabi/index.html",
     sec("r550-oyajuku-kou2haru", "保護者の塾選びは、高2の春にできる支援の整理から始める",
         "塾選びを保護者が主導する際は、高2の春に家庭で整えておける支援を先に押さえると、塾との役割分担が明確になります。",
         *KOU2HARU, L2)),
    ("study-guides/shakaijin-dokugaku-tsuzukanai/index.html",
     sec("r550-dokugaku-manabi", "社会人の独学が続かないときは、文系科目の学び直しの始め方から組み直す",
         "独学が続かない原因の多くは、始める順序と範囲の決め方にあります。英語・国語・歴史の学び直しの始め方を手順で整理しました。",
         *MANABI, L)),
    ("study-guides/kisotsu-juku/index.html",
     sec("r550-kisotsu-manabi", "既卒・社会人の学び直しでは、文系科目の始め方を先に決めておく",
         "学び直しを塾で進める場合でも、英語・国語・歴史のどこから・どの順で始めるかの設計が土台になります。始め方の考え方をまとめました。",
         *MANABI, L2)),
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
