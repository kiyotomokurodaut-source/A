#!/usr/bin/env python3
"""r535: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第13ラウンド
（r494・r499・r506・r510・r516・r519・r522・r525・r527・r529・r531・r533の続き）。冪等。
全数再計測（3,006ページ、リンク元ページ数で集計。/book/ 5件など既記録値と一致し整合性を確認）では、
5〜7件帯はすべて過去ラウンドの補完対象か対象外（/404.html 0件、/business/ai-training/ 6件）だった。
そのため、r534の新規ページ3件（最弱帯に含まれるため優先）と、8件帯から過去ラウンド未対象で
強い関連ページから自然に配線できる3件を選定した：
parents-chu3-haru（5→7）、koukou-chu3-nenkan-nagare（6→8）、koukou-shin-chu3-haruyasumi（6→8）、
kakomon-taisaku/fukushuu（8→10）、kakomon-taisaku/itsukara（8→10）、moshi-katsuyou/fukushuu（8→10）。
強い関連ページ11件（kakomon-db は2節）から文脈リンク節を新設し各+2（計12リンク）を配線する。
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
PCHU3 = ("/study-guides/parents-chu3-haru/", "中3の春に保護者が確認すること", "受験までの見通しと費用・役割の整理")
NENKAN = ("/study-guides/koukou-chu3-nenkan-nagare/", "中3の1年の流れ", "高校受験の年間スケジュールと節目")
HARU = ("/study-guides/koukou-shin-chu3-haruyasumi/", "新中3の春休みの過ごし方", "中1・中2の総復習の範囲と計画")
KFUKU = ("/kakomon-taisaku/fukushuu/", "過去問の復習", "解き直しと失点分類の順番")
ITSU = ("/kakomon-taisaku/itsukara/", "過去問はいつから始める", "夏・秋・冬の開始時期の目安")
MFUKU = ("/moshi-katsuyou/fukushuu/", "模試の復習手順", "返却後1週間で回す順番")

SECTIONS = [
    ("for-parents/index.html", "r535-forparents-parents-chu3-haru",
     sec("r535-forparents-parents-chu3-haru", "お子さまが中3になる春は、1年の見通しを先に確認を",
         "高校受験を控えた中3の春は、受験までの1年の流れと、費用や家庭の役割を早めに整理しておくと、その後の判断がぶれにくくなります。保護者が春のうちに確認しておくことをまとめました。",
         *PCHU3, L)),
    ("study-guides/hogosha-shibouko-oya-ko/index.html", "r535-shibouko-parents-chu3-haru",
     sec("r535-shibouko-parents-chu3-haru", "志望校の話し合いとあわせて、中3の1年の見通しも確認を",
         "志望校について親子で意見が分かれるときは、受験までの1年の流れを共有しておくと、話し合いの前提がそろいやすくなります。中3の春に保護者が確認しておくことを整理しました。",
         *PCHU3, L2)),
    ("study-guides/koukou-naishin/index.html", "r535-naishin-nenkan",
     sec("r535-naishin-nenkan", "内申の対策は、中3の1年の流れの中で位置づける",
         "内申点の上げ方は、定期テストや提出物が1年の中でどう並ぶかとあわせて考えると計画が立てやすくなります。中3の1年の流れと節目を先に確認しておきましょう。",
         *NENKAN, L)),
    ("koko-juken/chu3-fuyu/index.html", "r535-chu3fuyu-nenkan",
     sec("r535-chu3fuyu-nenkan", "冬の追い込みの前に、中3の1年の流れを振り返っておく",
         "中3の冬の過ごし方を決める際は、春から入試までの1年の流れの中で今がどの節目に当たるかを確認しておくと、残り期間の使い方が決めやすくなります。",
         *NENKAN, L2)),
    ("study-guides/koukou-teiki-test/index.html", "r535-teiki-haruyasumi",
     sec("r535-teiki-haruyasumi", "定期テスト対策の前に、春休みで中1・中2の土台を点検する",
         "新中3の定期テスト対策は、中1・中2の範囲の定着が土台になります。春休みのうちに総復習の範囲を切っておくと、1学期のスタートがそろえやすくなります。",
         *HARU, L)),
    ("koko-juken/heigan/index.html", "r535-heigan-haruyasumi",
     sec("r535-heigan-haruyasumi", "併願の組み方を考える前に、春休みの総復習で現在地を確かめる",
         "併願校の組み方は、春時点の定着度を確かめてから考えると現実的な配分になります。新中3の春休みに、中1・中2の総復習をどう進めるかを整理しました。",
         *HARU, L2)),
    ("kakomon-db/index.html", "r535-kakodb-fukushuu",
     sec("r535-kakodb-fukushuu", "過去問を解いた後は、復習の順番で定着が変わる",
         "過去問データベースで年度を選んで解いた後は、間違えた問題の分類と解き直しの順番で、その後の伸びが変わります。過去問の復習の進め方をまとめました。",
         *KFUKU, L)),
    ("study-guides/akabon-kakomon-tsukaikata/index.html", "r535-akabon-fukushuu",
     sec("r535-akabon-fukushuu", "赤本を使った演習は、解き直しと失点分類までが1セット",
         "赤本や過去問集で演習する際は、解いて終わりにせず、間違えた問題を分類して解き直すところまでを1セットにすると定着しやすくなります。復習の順番を整理しました。",
         *KFUKU, L2)),
    ("kakomon-db/index.html", "r535-kakodb-itsukara",
     sec("r535-kakodb-itsukara", "過去問に着手する時期は、学年の進行に合わせて決める",
         "過去問データベースを使う前に、いつから着手するかの目安を持っておくと、演習の配分が決めやすくなります。夏・秋・冬の開始時期の目安をまとめました。",
         *ITSU, L)),
    ("study-guides/kakomon-score-stuck/index.html", "r535-score-itsukara",
     sec("r535-score-itsukara", "過去問の点数が伸びないときは、着手時期と進め方も見直す",
         "過去問の点数が伸び悩む場合は、解き方だけでなく、着手した時期や本格化させるタイミングが合っているかも確認の対象になります。開始時期の目安を整理しました。",
         *ITSU, L2)),
    ("moshi/index.html", "r535-moshi-fukushuu",
     sec("r535-moshi-fukushuu", "模試は受けた後の復習までで、次の一手が決まる",
         "模試の活用は、結果の見方だけでなく、返却後にどう復習を回すかで次の一手が変わります。返却後1週間で回す復習の手順をまとめました。",
         *MFUKU, L)),
    ("moshi-katsuyou/kyotsu-moshi/index.html", "r535-kyotsumoshi-fukushuu",
     sec("r535-kyotsumoshi-fukushuu", "共通テスト模試の後は、復習の順番を決めて1週間で回す",
         "共通テスト模試を受けた後は、失点の確認から解き直しまでの順番を決めておくと、復習が後回しになりにくくなります。模試の復習手順を整理しました。",
         *MFUKU, L2)),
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
