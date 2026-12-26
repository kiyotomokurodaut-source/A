#!/usr/bin/env python3
"""r537: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第14ラウンド
（r494・r499・r506・r510・r516・r519・r522・r525・r527・r529・r531・r533・r535の続き）。冪等。
全数再計測（3,005ページ、リンク元ページ数で集計。/book/ 5件など既記録値と一致し整合性を確認）では、
5〜7件帯はすべて過去ラウンド（r494〜r535）の補完対象か対象外（/404.html 0件、/business/ai-training/ 6件）
だったため、最弱の対象可能帯は8件帯だった。8件帯から過去ラウンド未対象で強い関連ページから
自然に配線できる6件を選定した：gyakuten-todai、gyakuten-sokei、gyakuten-march、gyakuten-kokkoritsu、
gyakuten-kankandoritsu、kakomon-taisaku/tokorenai（いずれも8件→10件）。
強い関連ページ11件（daigaku-juken は2節）から文脈リンク節を新設し各+2（計12リンク）を配線する。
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
GTODAI = ("/juku/gyakuten-todai/", "E判定から東大に逆転するには", "配点と失点の整理から立て直す進め方")
GSOKEI = ("/juku/gyakuten-sokei/", "E判定から早慶に逆転するには", "学部別の配点で立て直す進め方")
GMARCH = ("/juku/gyakuten-march/", "E判定からMARCHに逆転するには", "科目配分を絞って立て直す進め方")
GKOKU = ("/juku/gyakuten-kokkoritsu/", "E判定から国公立に逆転するには", "共通テストと二次の配分で立て直す進め方")
GKANKAN = ("/juku/gyakuten-kankandoritsu/", "E判定から関関同立に逆転するには", "英語と選択科目で立て直す進め方")
TOKORENAI = ("/kakomon-taisaku/tokorenai/", "過去問で点が取れないときの立て直し", "原因の切り分けと戻る場所の決め方")

SECTIONS = [
    ("specialty/todai/index.html", "r537-todai-gyakuten-todai",
     sec("r537-todai-gyakuten-todai", "東大対策は、判定が悪い時期の立て直し方まで含めて考える",
         "東大を目指す過程では、模試の判定が振るわない時期もあります。その場合は、配点の重い科目と失点の内訳から優先順位を組み直すことが立て直しの出発点になります。E判定からの逆転の進め方を整理しました。",
         *GTODAI, L)),
    ("daigaku-juken/index.html", "r537-daigaku-gyakuten-todai",
     sec("r537-daigaku-gyakuten-todai", "大学受験の立て直しは、志望校の配点から逆算する",
         "大学受験全体の計画を立て直すときは、志望校の配点と現在の失点の内訳を並べて、残り期間で伸ばす科目を決めることが大切です。最難関を目指す場合の逆転の考え方をまとめました。",
         *GTODAI, L2)),
    ("specialty/sokei/index.html", "r537-sokei-gyakuten-sokei",
     sec("r537-sokei-gyakuten-sokei", "早慶対策は、学部ごとの配点に合わせた立て直しが要る",
         "早慶は学部ごとに配点や出題の比重が異なるため、判定が振るわないときほど、志望学部の配点に合わせて学習配分を組み直すことが効きます。E判定からの逆転の進め方を整理しました。",
         *GSOKEI, L)),
    ("specialty/sokei-eigo/index.html", "r537-sokeieigo-gyakuten-sokei",
     sec("r537-sokeieigo-gyakuten-sokei", "英語の比重が大きい早慶は、立て直しの順番が結果を左右する",
         "早慶の英語は配点の比重が大きく、英語の立て直しが全体の判定に直結します。判定が悪い時期に、学部別の配点から何を先に直すかを整理しました。",
         *GSOKEI, L2)),
    ("specialty/march/index.html", "r537-march-gyakuten-march",
     sec("r537-march-gyakuten-march", "MARCH対策は、科目配分を絞ることで立て直しが見える",
         "MARCHを目指す場合、判定が振るわない時期は、広く浅く手をつけるより科目ごとの配分を絞って得点源を作る方が立て直しにつながります。E判定からの逆転の進め方を整理しました。",
         *GMARCH, L)),
    ("heigan-senryaku/index.html", "r537-heigan-gyakuten-march",
     sec("r537-heigan-gyakuten-march", "併願戦略とあわせて、第一志望の立て直しも並行して考える",
         "併願校の組み方を決める際は、安全策だけでなく、第一志望に向けた学習の立て直しも並行して進めることが大切です。MARCHを第一志望にする場合の逆転の考え方をまとめました。",
         *GMARCH, L2)),
    ("kyotsu/index.html", "r537-kyotsu-gyakuten-kokkoritsu",
     sec("r537-kyotsu-gyakuten-kokkoritsu", "国公立志望は、共通テストと二次の配分で立て直しを決める",
         "国公立を目指す場合は、共通テストと二次試験の配分の比率によって、直前期に力を入れるべき科目が変わります。判定が振るわない時期の立て直し方を整理しました。",
         *GKOKU, L)),
    ("daigaku-juken/index.html", "r537-daigaku-gyakuten-kokkoritsu",
     sec("r537-daigaku-gyakuten-kokkoritsu", "国公立の逆転は、配点比率から残り期間の使い方を決める",
         "大学受験の計画を見直すとき、国公立志望では共通テストと二次の配点比率が学習配分の決め手になります。E判定からの逆転の進め方をまとめました。",
         *GKOKU, L2)),
    ("specialty/kansai/index.html", "r537-kansai-gyakuten-kankandoritsu",
     sec("r537-kansai-gyakuten-kankandoritsu", "関西の大学対策は、英語と選択科目の立て直しから始める",
         "関関同立を目指す場合、英語と選択科目の得点が全体を左右しやすく、判定が振るわないときはこの2科目の立て直しが近道になります。E判定からの逆転の進め方を整理しました。",
         *GKANKAN, L)),
    ("specialty/doshisha/index.html", "r537-doshisha-gyakuten-kankandoritsu",
     sec("r537-doshisha-gyakuten-kankandoritsu", "同志社対策とあわせて、関関同立全体の立て直しも確認を",
         "同志社を含む関関同立を目指す過程で判定が振るわないときは、英語と選択科目の失点の内訳から優先順位を決め直すことが大切です。逆転の考え方をまとめました。",
         *GKANKAN, L2)),
    ("kakomon-db/index.html", "r537-kakodb-tokorenai",
     sec("r537-kakodb-tokorenai", "過去問で点が取れないときは、解く量より原因の切り分けが先",
         "過去問データベースで演習を重ねても点が取れないときは、知識不足なのか、時間配分なのか、形式への慣れなのかで、戻るべき場所が変わります。原因の切り分け方を整理しました。",
         *TOKORENAI, L)),
    ("study-guides/akabon-kakomon-tsukaikata/index.html", "r537-akabon-tokorenai",
     sec("r537-akabon-tokorenai", "赤本で点が取れないときは、使い方の前に原因を分ける",
         "赤本や過去問集を使っていて点が伸びない場合は、解く年度を増やす前に、失点の原因を切り分けて戻る場所を決めることが先です。立て直しの進め方をまとめました。",
         *TOKORENAI, L2)),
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
