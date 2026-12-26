#!/usr/bin/env python3
"""r531: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第11ラウンド（r494・r499・r506・r510・r516・r519・r522・r525・r527・r529の続き）。冪等。
全数再計測（3,003ページ、リンク元ページ数で集計）では、5〜7件帯はすべて過去ラウンドの
補完対象か対象外（/404.html・/business/ai-training/）だった。r530の新規ページ3件が
最弱帯（5・5・6件）に含まれていたため優先対象とし、残り3件は8件帯から過去ラウンド
未対象で強い関連ページから自然に配線できるものを選定した：
chugaku-sansu-shingakunen-tenken（5→7）、chugaku-shingakunen-saisho-1kagetsu（5→7）、
chugaku-haru-yasumi（6→8）、eiken-riyou/doshisha（8→10）、
eiken-riyou/kwansei-gakuin（8→10）、sankosho-route/keio-keizai-sugaku（8→10）。
強い関連ページ10件から文脈リンク節を新設し各+2（計12リンク）を配線する。数値・実績の新規主張は入れない。"""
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
TENKEN = ("/study-guides/chugaku-sansu-shingakunen-tenken/", "中学受験の算数、新学年前の総点検", "新小5・新小6の確認単元")
ICHI = ("/study-guides/chugaku-shingakunen-saisho-1kagetsu/", "中学受験の新学年、最初の1か月で確認すること", "早期の調整の進め方")
HARU = ("/study-guides/chugaku-haru-yasumi/", "中学受験の春休みの過ごし方", "新小5・新小6の復習範囲と計画")
EIDOSHI = ("/eiken-riyou/doshisha/", "同志社大学の英検利用入試", "方式と必要級の確認")
EIKWAN = ("/eiken-riyou/kwansei-gakuin/", "関西学院大学の英検利用入試", "方式と必要級の確認")
KEISU = ("/daigaku-juken/sankosho-route/keio-keizai-sugaku/", "慶應義塾大学経済学部の数学の参考書ルート", "進め方と到達目標の置き方")

SECTIONS = [
    ("study-guides/chugaku-shingakunen-junbi/index.html", "r531-junbi-tenken",
     sec("r531-junbi-tenken", "新学年の準備は、算数のつまずきの総点検から始める",
         "新学年の準備を進めるうえで、算数は前の学年の単元の抜けが新しい単元の理解を妨げやすい科目です。新小5・新小6が新学年前に確認しておきたい単元を整理しました。",
         *TENKEN, L)),
    ("chugaku-juken/sho5/index.html", "r531-sho5-tenken",
     sec("r531-sho5-tenken", "小5のうちに、算数の確認単元を総点検しておく",
         "小5で学ぶ割合・速さ・図形などは、小6の学習の土台になります。新学年を迎える前に、つまずきやすい単元を点検する手順をまとめました。",
         *TENKEN, L2)),
    ("chugaku-juken/gakushu-keikaku/index.html", "r531-keikaku-ichi",
     sec("r531-keikaku-ichi", "学習計画は、新学年の最初の1か月の確認から立てる",
         "中学受験の学習計画は、新学年が始まって最初の1か月で宿題の量や理解度を確認し、実態に合わせて調整することが大切です。確認のポイントを整理しました。",
         *ICHI, L)),
    ("study-guides/chugaku-shingakunen-junbi/index.html", "r531-junbi-ichi",
     sec("r531-junbi-ichi", "準備の次は、新学年の最初の1か月の過ごし方を確認する",
         "新学年の準備ができたら、始まってからの最初の1か月で何を確認し、どこで調整するかを押さえておくと、つまずきを早めに立て直せます。進め方をまとめました。",
         *ICHI, L2)),
    ("study-guides/chugaku-juku-itsukara/index.html", "r531-itsukara-haru",
     sec("r531-itsukara-haru", "塾を始める時期とあわせて、春休みの使い方も決めておく",
         "塾を始める時期の判断と並行して、春休みをどう使うかで新学年のスタートが変わります。新小5・新小6の復習範囲と計画の立て方を整理しました。",
         *HARU, L)),
    ("chugaku-juken/sho5/index.html", "r531-sho5-haru",
     sec("r531-sho5-haru", "小5の春休みは、新学年の先取りより復習の範囲決めが先です",
         "小5の春休みは、新しい単元を急ぐより、これまでの復習範囲を決めて計画的に進めることが新学年の土台になります。過ごし方を確認しておきましょう。",
         *HARU, L2)),
    ("specialty/doshisha/index.html", "r531-doshisha-eidoshi",
     sec("r531-doshisha-eidoshi", "同志社大学は、英検利用入試の方式も確認を",
         "同志社大学を目指す場合は、英語の対策とあわせて、英検を利用できる方式があるかも確認しておくと、出願の選択肢が広がります。方式と必要級の確認方法を整理しました。",
         *EIDOSHI, L)),
    ("school/doshisha-eigo/index.html", "r531-doshishaeigo-eidoshi",
     sec("r531-doshishaeigo-eidoshi", "同志社大学の英語は、英検利用の可否もあわせて確認を",
         "同志社大学の英語対策を進める際は、英検の級を利用できる入試方式があるかどうかも、募集要項で早めに確認しておくことが大切です。確認のポイントをまとめました。",
         *EIDOSHI, L2)),
    ("specialty/kwansei-gakuin/index.html", "r531-kwansei-eikwan",
     sec("r531-kwansei-eikwan", "関西学院大学は、英検利用入試の方式も確認を",
         "関西学院大学を目指す場合は、英語の対策とあわせて、英検を利用できる方式があるかも確認しておくと、出願の選択肢が広がります。方式と必要級の確認方法を整理しました。",
         *EIKWAN, L)),
    ("school/kwansei-gakuin-eigo/index.html", "r531-kwanseieigo-eikwan",
     sec("r531-kwanseieigo-eikwan", "関西学院大学の英語は、英検利用の可否もあわせて確認を",
         "関西学院大学の英語対策を進める際は、英検の級を利用できる入試方式があるかどうかも、募集要項で早めに確認しておくことが大切です。確認のポイントをまとめました。",
         *EIKWAN, L2)),
    ("specialty/keio/index.html", "r531-keio-keisu",
     sec("r531-keio-keisu", "慶應の経済学部は、数学の参考書ルートで進め方を決める",
         "慶應義塾大学の経済学部を目指す場合は、数学の学習をどの参考書でどの順序で進めるかを早めに決めておくことが大切です。学部に合わせたルートを整理しました。",
         *KEISU, L)),
    ("daigaku-juken/index.html", "r531-daigaku-keisu",
     sec("r531-daigaku-keisu", "志望校が決まったら、科目ごとの参考書ルートも確認を",
         "大学受験の進め方を決める際は、志望校の学部に合わせた科目別の参考書ルートを確認しておくと、学習計画が立てやすくなります。例として、慶應義塾大学経済学部の数学のルートをまとめました。",
         *KEISU, L2)),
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
