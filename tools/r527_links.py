#!/usr/bin/env python3
"""r527: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第9ラウンド（r494・r499・r506・r510・r516・r519・r522・r525の続き）。冪等。
全数再計測（2,999ページ、リンク元ページ数で集計）では、5〜7件帯はすべて過去ラウンドの
補完対象（r494〜r522）か対象外（/404.html・/business/ai-training/）だったため、
最弱の対象可能帯は8件帯。その中から過去ラウンド未対象で、強い関連ページから
自然に配線できる6件を選定した：
chugaku-juken/kokugo-kanji-goi、chugaku-juken/tekisei-kensa、daigaku-juken/juku-hiyou、
daigaku-juken/online、heigan-senryaku/sokei-march、english-support（いずれも8件→10件）。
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
KANJI = ("/chugaku-juken/kokugo-kanji-goi/", "中学受験国語の漢字・語彙", "覚え方と回し方")
TEKISEI = ("/chugaku-juken/tekisei-kensa/", "公立中高一貫の適性検査", "資料読解・記述・時間配分")
HIYOU = ("/daigaku-juken/juku-hiyou/", "大学受験の塾費用", "年間総額の計算と月額の目安")
DONLINE = ("/daigaku-juken/online/", "大学受験をオンラインで完結させる週の設計", "映像・個別・自習の組み立て方")
SOKMARCH = ("/heigan-senryaku/sokei-march/", "早慶×MARCHの併願戦略", "滑り止めの設計")
ENGSUP = ("/english-support/", "英語長文が読めない方へ", "答案から読み方を見直す")

SECTIONS = [
    ("study-guides/chugaku-kokugo-dokkai/index.html", "r527-dokkai-kanji",
     sec("r527-dokkai-kanji", "読解の土台になる、漢字・語彙の覚え方も確認を",
         "中学受験の国語の読解でつまずく原因は、文章の読み方だけでなく、漢字や語彙の知識不足にあることも少なくありません。読解の土台になる覚え方と回し方を整理しました。",
         *KANJI, L)),
    ("chugaku-juken/sho5/index.html", "r527-sho5-kanji",
     sec("r527-sho5-kanji", "小5のうちに、国語の漢字・語彙を先に積み上げておく",
         "小5は、国語の漢字・語彙を無理なく積み上げられる時期です。小6で読解や記述に集中するためにも、土台の作り方を早めに押さえておきましょう。",
         *KANJI, L2)),
    ("online-juku/kokkoritsu/index.html", "r527-kokkoritsu-tekisei",
     sec("r527-kokkoritsu-tekisei", "公立中高一貫校を考えるなら、適性検査の特徴も確認を",
         "公立中高一貫校の受検では、教科の知識だけでなく、資料を読み取って考えを書く適性検査が課されます。資料読解・記述・時間配分の特徴を整理しました。",
         *TEKISEI, L)),
    ("study-guides/chugaku-koritsu-ikkan/index.html", "r527-ikkan-tekisei",
     sec("r527-ikkan-tekisei", "適性検査では、どんな力が問われるのか",
         "公立中高一貫校の適性検査は、資料の読み取りや記述の比重が大きい検査です。問われる力と、準備の進め方を確認しておきましょう。",
         *TEKISEI, L2)),
    ("hikaku/nenkan-hiyo/index.html", "r527-nenkan-jukuhiyou",
     sec("r527-nenkan-jukuhiyou", "大学受験の塾費用は、年間総額で計算しておく",
         "年間の費用感をつかんだら、大学受験では月額の目安とあわせて、受験期までの総額をどう見積もるかも確認しておくと、家計の計画が立てやすくなります。",
         *HIYOU, L)),
    ("study-guides/koukou-juku-hiyo/index.html", "r527-koukou-jukuhiyou",
     sec("r527-koukou-jukuhiyou", "大学受験の時期の塾費用は、見積もり方が少し変わります",
         "高校の塾費用の考え方を押さえたら、大学受験では講習費や受験にかかる費用も含めた総額の見積もりが大切になります。計算のしかたを整理しました。",
         *HIYOU, L2)),
    ("online-juku/index.html", "r527-hub-daigakuonline",
     sec("r527-hub-daigakuonline", "大学受験をオンラインで完結させる、週の設計",
         "オンライン塾で大学受験に取り組む場合は、映像授業・個別指導・自習をどう組み合わせて週を回すかが成果を左右します。週の設計の考え方をまとめました。",
         *DONLINE, L)),
    ("online-juku/osusume/index.html", "r527-osusume-daigakuonline",
     sec("r527-osusume-daigakuonline", "選んだあとは、オンラインで完結させる回し方が大切です",
         "オンライン塾を選ぶ際は、授業を受けるだけでなく、週の学習をどう設計して回すかまで考えることが大切です。完結させるための進め方を整理しました。",
         *DONLINE, L2)),
    ("study-guides/heiganko-kimekata/index.html", "r527-kimekata-sokmarch",
     sec("r527-kimekata-sokmarch", "早慶とMARCHを組み合わせる場合は、戦略の型も確認を",
         "併願校の決め方を押さえたら、早慶を第一志望にMARCHを併願する場合に、日程と難易度のバランスを取った組み立て方も参考になります。",
         *SOKMARCH, L)),
    ("specialty/march/index.html", "r527-march-sokmarch",
     sec("r527-march-sokmarch", "MARCHを併願に置くなら、早慶との組み合わせ方も",
         "MARCHを目指す受験生の中には、早慶を第一志望に据えてMARCHを併願に置く組み方を取る人もいます。滑り止めの設計の考え方をまとめました。",
         *SOKMARCH, L2)),
    ("study-guides/eigo-route-juken/index.html", "r527-route-engsup",
     sec("r527-route-engsup", "長文が読めないと感じたら、答案からの見直しも",
         "参考書ルートで長文の学習を進めていても、読めない状態が続く場合は、答案や読み方そのものを見直すことが近道になることがあります。",
         *ENGSUP, L)),
    ("subject/eigo-choubun/index.html", "r527-choubun-engsup",
     sec("r527-choubun-engsup", "精読しても伸びないときは、読み方の癖を見直す",
         "精読から速読への順序で学習を進めても長文が読めない場合は、読み方の癖が原因になっていることがあります。答案から見直す考え方をまとめました。",
         *ENGSUP, L2)),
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
