#!/usr/bin/env python3
"""r546: 被リンク最弱ページの文脈リンク補完・第19ラウンド（r545の続き）。冪等。
全数再計測で被リンク5件の6件を選定：
kesseki-tsuishiken、kyotsu-ato-tsuika-shutsugan、nyugaku-jitai、
shiritsu-zenjitsu、shin-kou3-nenkan-keikaku、parents-kou2-haru（いずれも5件→7件）。
強い関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
数値・実績の新規主張は入れない。制度事項は要項確認の留保付き一般論のみ。"""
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

KES = ("/study-guides/kesseki-tsuishiken/", "体調不良で受験できないときの確認手順", "追試験と欠席の扱いの確認順序")
TSUIKA = ("/study-guides/kyotsu-ato-tsuika-shutsugan/", "共通テスト後の追加出願の判断基準", "まだ間に合う出願の増やし方")
JITAI = ("/study-guides/nyugaku-jitai/", "合格後の入学辞退の手続き", "連絡の進め方と入学金の扱い")
ZEN = ("/study-guides/shiritsu-zenjitsu/", "私立大学一般入試の前日の過ごし方", "確認リストと勉強の切り上げ方")
NENKAN = ("/study-guides/shin-kou3-nenkan-keikaku/", "新高3の年間計画の立て方", "本番から逆算して作る手順")
PHARU = ("/study-guides/parents-kou2-haru/", "高2の春に保護者ができること", "受験学年の前に整える支援")

SECTIONS = [
    ("study-guides/kyotsu-tsuishiken/index.html", "r546-tsuishiken-kesseki",
     sec("r546-tsuishiken-kesseki", "追試験の対象にならない入試では、欠席の扱いを大学ごとに確認する",
         "共通テストの追試験には条件と手続きがありますが、私立大学や国公立の個別試験では扱いが大学ごとに異なります。体調不良で受験できない場合の確認順序をまとめました。",
         *KES, L)),
    ("study-guides/taicho-suimin-mental/index.html", "r546-taicho-kesseki",
     sec("r546-taicho-kesseki", "体調管理をしていても、当日に受験できない場合の備えも知っておく",
         "睡眠や体調管理で本番に備える一方で、万一受験できない場合に追試験や欠席がどう扱われるかを知っておくと、当日の判断で慌てずに済みます。確認手順を整理しました。",
         *KES, L2)),
    ("study-guides/parents-kyotsu-ato/index.html", "r546-ato-tsuika",
     sec("r546-ato-tsuika", "自己採点の結果を見て、出願を増やすかどうかも早めに判断する",
         "共通テスト後の保護者の関わりでは、自己採点の受け止め方とあわせて、追加出願で受験機会を増やすかどうかの判断も期限が迫る論点です。判断基準をまとめました。",
         *TSUIKA, L)),
    ("study-guides/kyotsu-seiseki-tsuchi/index.html", "r546-seiseki-tsuika",
     sec("r546-seiseki-tsuika", "成績通知を待たず自己採点で動く理由の一つが、追加出願の期限にある",
         "共通テストの成績通知は出願後になるため、追加出願の判断は自己採点をもとに進めることになります。締切に間に合う形で出願を増やす判断基準を整理しました。",
         *TSUIKA, L2)),
    ("study-guides/heigan-nyugaku-tetsuzuki-kigen/index.html", "r546-kigen-jitai",
     sec("r546-kigen-jitai", "入学手続きをしない場合は、辞退の連絡の進め方もあわせて確認する",
         "併願校の入学手続き期限を確認する際、進学しない大学へは辞退の連絡が必要になる場合があります。連絡の進め方と入学金の扱いの確認方法をまとめました。",
         *JITAI, L)),
    ("goukaku-tetsuzuki/heigan-tetsuzuki/index.html", "r546-heigan-jitai",
     sec("r546-heigan-jitai", "複数合格したときは、手続きする大学と辞退する大学を分けて整理する",
         "複数合格したときの入学手続きでは、手続きを進める大学だけでなく、進学しない大学への辞退連絡も順番に入ってきます。辞退の手続きの進め方を整理しました。",
         *JITAI, L2)),
    ("study-guides/nijishiken-final-stage/index.html", "r546-final-zenjitsu",
     sec("r546-final-zenjitsu", "直前期の過ごし方とあわせて、私立入試の前日の確認リストも押さえる",
         "二次試験の直前期対策を進める受験生でも、私立大学の一般入試が先に来る場合は前日の過ごし方が別に必要です。確認リストと勉強の切り上げ方をまとめました。",
         *ZEN, L)),
    ("study-guides/nijishiken-ensei-junbi/index.html", "r546-ensei-zenjitsu",
     sec("r546-ensei-zenjitsu", "遠征の準備ができたら、前日当日の過ごし方も私立入試向けに確認する",
         "地方から受験に行く準備とあわせて、私立大学一般入試の前日に何を確認し、どこで勉強を切り上げるかも決めておくと当日が落ち着きます。前日の過ごし方を整理しました。",
         *ZEN, L2)),
    ("study-guides/parents-kou2-fuyu/index.html", "r546-fuyu-nenkan",
     sec("r546-fuyu-nenkan", "高2の冬の関わりは、新高3の年間計画づくりにつなげて考える",
         "高2の冬に保護者ができる支援は、春からの年間計画を本人が立てられる状態を作ることです。本番から逆算する年間計画の立て方をまとめました。",
         *NENKAN, L)),
    ("study-guides/weekly-study-plan/index.html", "r546-weekly-nenkan",
     sec("r546-weekly-nenkan", "週単位の計画の前に、新高3は年間計画で全体の順番を決めておく",
         "1週間の勉強計画は、年間の大きな順番が決まっていてこそ機能します。新高3になる前に、本番から逆算した年間計画の作り方を確認しておくと週計画も立てやすくなります。",
         *NENKAN, L2)),
    ("study-guides/kou2-haru-benkyo/index.html", "r546-haru-parents",
     sec("r546-haru-parents", "高2の春の勉強法とあわせて、保護者側の支援も先に整えておく",
         "本人の勉強の始め方だけでなく、費用や生活面など保護者側で整えておく支援を先に確認しておくと、受験学年のスタートが安定します。高2の春に保護者ができることをまとめました。",
         *PHARU, L)),
    ("study-guides/kou2-3gakki/index.html", "r546-3gakki-parents",
     sec("r546-3gakki-parents", "高2の3学期の過ごし方は、春の保護者の支援とセットで考える",
         "高3の0学期と呼ばれる高2の3学期は、春に向けて保護者が整える支援と本人の過ごし方を合わせて考えると無理がありません。高2の春に保護者ができることを整理しました。",
         *PHARU, L2)),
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
