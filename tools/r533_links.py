#!/usr/bin/env python3
"""r533: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第12ラウンド（r494・r499・r506・r510・r516・r519・r522・r525・r527・r529・r531の続き）。冪等。
全数再計測（3,003ページ、リンク元ページ数で集計。/book/ 5件など既記録値と一致し整合性を確認）では、
5〜7件帯はすべて過去ラウンドの補完対象か対象外（/404.html 0件、/business/ai-training/ 6件）だった。
そのため最弱の対象可能帯は8件帯となり、その中から過去ラウンド未対象で強い関連ページから
自然に配線できる6件を選定した：
sankosho-route/keio-shogaku-eigo（8→10）、sankosho-route/waseda-seikei-eigo（8→10）、
heigan-senryaku/igakubu（8→10）、heigan-senryaku/sokei-kokuritsu（8→10）、
honban/kinchou（8→10）、eitango（8→10）。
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
KEISHO = ("/daigaku-juken/sankosho-route/keio-shogaku-eigo/", "慶應義塾大学 商学部 英語の参考書ルート", "進め方と到達目標の置き方")
WASEI = ("/daigaku-juken/sankosho-route/waseda-seikei-eigo/", "早稲田大学 政治経済学部 英語の参考書ルート", "進め方と到達目標の置き方")
IGAKU = ("/heigan-senryaku/igakubu/", "医学部の併願戦略", "国公立と私立の組み方")
SOKOKU = ("/heigan-senryaku/sokei-kokuritsu/", "早慶と国公立の併願戦略", "日程と入学手続の確認")
KINCHOU = ("/honban/kinchou/", "受験本番の緊張", "試験前に落ち着く手順")
EITANGO = ("/eitango/", "神単3000", "コアイメージで覚える大学受験英単語")

SECTIONS = [
    ("specialty/keio-eigo/index.html", "r533-keioeigo-keisho",
     sec("r533-keioeigo-keisho", "慶應の英語は、学部に合わせた参考書ルートで進める",
         "慶應の英語対策は、学部ごとに求められる力の置きどころが異なります。商学部を目指す場合は、商学部の出題に合わせた参考書ルートで進め方を決めておくと、学習の順序がぶれにくくなります。",
         *KEISHO, L)),
    ("specialty/keio/index.html", "r533-keio-keisho",
     sec("r533-keio-keisho", "学部が決まったら、科目ごとの参考書ルートも確認を",
         "慶應義塾大学の学部対策を進める際は、学部に合わせた科目別の参考書ルートを確認しておくと、学習計画が立てやすくなります。例として、商学部の英語のルートを整理しました。",
         *KEISHO, L2)),
    ("specialty/waseda/index.html", "r533-waseda-wasei",
     sec("r533-waseda-wasei", "早稲田の政治経済学部は、英語の参考書ルートで進め方を決める",
         "早稲田大学の政治経済学部を目指す場合は、英語の学習をどの参考書でどの順序で進めるかを早めに決めておくことが大切です。学部に合わせたルートを整理しました。",
         *WASEI, L)),
    ("specialty/sokei-eigo/index.html", "r533-sokeieigo-wasei",
     sec("r533-sokeieigo-wasei", "早慶の英語は、志望学部ごとのルートで仕上げる",
         "早慶の英語対策は、志望学部によって進め方の置きどころが変わります。政治経済学部の英語については、学部に合わせた参考書ルートを別にまとめました。",
         *WASEI, L2)),
    ("specialty/igakubu-kokkouritsu/index.html", "r533-igakokko-igaku",
     sec("r533-igakokko-igaku", "国公立医学部を目指すなら、私立との併願の組み方も先に決める",
         "国公立の医学部を第一志望にする場合でも、私立医学部との併願をどう組むかで出願全体の形が変わります。国公立と私立の組み方の考え方を整理しました。",
         *IGAKU, L)),
    ("daigaku-juken/index.html", "r533-daigaku-igaku",
     sec("r533-daigaku-igaku", "医学部志望は、併願の組み方から逆算して計画を立てる",
         "医学部受験は、第一志望だけでなく併願校の組み方まで含めて計画を立てることが大切です。国公立と私立の組み方の考え方をまとめました。",
         *IGAKU, L2)),
    ("specialty/sokei/index.html", "r533-sokei-sokoku",
     sec("r533-sokei-sokoku", "早慶志望でも、国公立との併願の形を確認しておく",
         "早慶を志望する場合でも、国公立大学との併願をどう組むかで、共通テストの使い方や出願の時期の動き方が変わります。日程と入学手続の確認を含めて整理しました。",
         *SOKOKU, L)),
    ("kyotsu/index.html", "r533-kyotsu-sokoku",
     sec("r533-kyotsu-sokoku", "共通テストを使う併願は、早慶と国公立の組み方から決める",
         "共通テストの結果をどう使うかは、併願の組み方で変わります。早慶と国公立を組み合わせる場合の考え方と、日程・入学手続の確認のポイントをまとめました。",
         *SOKOKU, L2)),
    ("honban/tojitsu-nagare/index.html", "r533-tojitsu-kinchou",
     sec("r533-tojitsu-kinchou", "当日の流れとあわせて、緊張への向き合い方も決めておく",
         "本番当日の動きを先に決めておくことに加えて、緊張したときにどう落ち着くかの手順を持っておくと、当日の立て直しがしやすくなります。試験前に落ち着く手順を整理しました。",
         *KINCHOU, L)),
    ("moshi/index.html", "r533-moshi-kinchou",
     sec("r533-moshi-kinchou", "模試で緊張して実力が出ないなら、本番の緊張への手順も用意しておく",
         "模試の活用とあわせて、本番で緊張が高まったときにどう落ち着くかの手順を先に決めておくと、当日の立て直しがしやすくなります。試験前に落ち着く手順をまとめました。",
         *KINCHOU, L2)),
    ("subject/eigo-choubun/index.html", "r533-choubun-eitango",
     sec("r533-choubun-eitango", "長文が読めない原因の多くは、単語の定着にあります",
         "英語の長文でつまずく場合、読み方の前に単語の定着が不足していることが少なくありません。コアイメージで単語を覚える教材の進め方を別にまとめました。",
         *EITANGO, L)),
    ("study-guides/kyotsu-eigo/index.html", "r533-kyotsueigo-eitango",
     sec("r533-kyotsueigo-eitango", "共通テストの英語は、単語の土台づくりと並行して進める",
         "共通テストの英語対策は、演習と並行して単語の土台を固めていくことが土台になります。コアイメージで覚える単語教材の進め方を確認しておきましょう。",
         *EITANGO, L2)),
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
