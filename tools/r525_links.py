#!/usr/bin/env python3
"""r525: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第8ラウンド（r494・r499・r506・r510・r516・r519・r522の続き）。冪等。
対象6件は全数再計測（3,001ページ、リンク元ページ数で集計）で最弱だったページ：
suberidome-nankou 7件、goukaku-tetsuzuki 配下の happyou・hoketsu・kokuritsu-shiritsu・
nyuugaku-kin・shorui-list 各8件。
/404.html・/business/ai-training/・r494・r499・r506・r510・r516・r519・r522補完済み各6件は対象外。
r522で見送られた suberidome-nankou を今回対象に含む。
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
SUBERIDOME = ("/study-guides/suberidome-nankou/", "滑り止めは何校受けるか", "数と日程と費用で決める目安")
HAPPYOU = ("/goukaku-tetsuzuki/happyou/", "大学の合格発表の見方", "発表日時と確認場所")
HOKETSU = ("/goukaku-tetsuzuki/hoketsu/", "補欠合格とは", "繰り上げとの違いと待ち方")
KOKURITSU = ("/goukaku-tetsuzuki/kokuritsu-shiritsu/", "国公立と私立の入学手続きの違い", "お金と期限の違い")
NYUUGAKUKIN = ("/goukaku-tetsuzuki/nyuugaku-kin/", "入学金の納付期限", "金額と注意点の確認")
SHORUI = ("/goukaku-tetsuzuki/shorui-list/", "入学手続きの提出書類リスト", "調査書と証明書の準備")

SECTIONS = [
    ("study-guides/kokuritsu-suisen-ippan-heigan/index.html", "r525-suisen-suberidome",
     sec("r525-suisen-suberidome", "私立の滑り止めは、何校受けるかも決めておく",
         "国公立の推薦・一般の併願を考えるときは、私立の滑り止めを何校受けるかもあわせて決めておくと、出願の全体像が固まります。校数・日程・費用のバランスで決める目安を整理しました。",
         *SUBERIDOME, L)),
    ("study-guides/suisen-sengan-heigan/index.html", "r525-sengan-suberidome",
     sec("r525-sengan-suberidome", "専願・併願の組み方とあわせて、滑り止めの校数も確認を",
         "推薦の専願・併願を検討する際は、一般選抜で受ける滑り止めの校数も早めに決めておくと、日程と費用の見通しが立ちます。何校受けるかを決める考え方をまとめました。",
         *SUBERIDOME, L2)),
    ("for-parents/index.html", "r525-forparents-happyou",
     sec("r525-forparents-happyou", "合格発表の時期が近づいたら、見方を先に確認を",
         "大学の合格発表は、大学ごとに日時や確認場所が異なります。発表の時期が近づいたら、保護者も見方を先に押さえておくと、当日に慌てずに済みます。",
         *HAPPYOU, L)),
    ("study-guides/kyotsu-seiseki-tsuchi/index.html", "r525-tsuchi-happyou",
     sec("r525-tsuchi-happyou", "成績通知のあとは、合格発表の見方も確認しておく",
         "共通テストの成績通知を確認したら、次に控えるのは各大学の合格発表です。発表日時の確認場所や、当日の動きを整理しました。",
         *HAPPYOU, L2)),
    ("study-guides/parents-kyotsu-ato/index.html", "r525-kyotsuato-hoketsu",
     sec("r525-kyotsuato-hoketsu", "補欠合格の連絡が来たときのために、仕組みを知っておく",
         "共通テストのあとの出願では、補欠合格の連絡が来る場合もあります。繰り上げとの違いや、連絡を待つ間の過ごし方を、保護者向けにも分かるように整理しました。",
         *HOKETSU, L)),
    ("study-guides/parents-fugokaku-taio/index.html", "r525-fugokaku-hoketsu",
     sec("r525-fugokaku-hoketsu", "補欠合格という結果の受け止め方も、知っておくと落ち着けます",
         "思うような結果でなかったときの対応を考える中で、補欠合格の仕組みを知っておくと、追加合格の連絡までの期間を落ち着いて過ごせます。繰り上げとの違いと待ち方をまとめました。",
         *HOKETSU, L2)),
    ("daigaku-juken/index.html", "r525-daigaku-kokuritsu",
     sec("r525-daigaku-kokuritsu", "合格後の手続きは、国公立と私立で流れが違います",
         "大学受験は合格して終わりではなく、入学手続きが待っています。国公立と私立では、お金の納付や期限の組み立てが異なるため、違いを先に押さえておくと安心です。",
         *KOKURITSU, L)),
    ("for-parents/index.html", "r525-forparents-kokuritsu",
     sec("r525-forparents-kokuritsu", "入学手続きのお金と期限は、国公立と私立で違います",
         "合格後の入学手続きは、保護者が関わる場面の多い手続きです。国公立と私立で納付の流れや期限がどう違うかを整理しました。",
         *KOKURITSU, L2)),
    ("goukaku-tetsuzuki/kurilage/index.html", "r525-kurilage-nyuugakukin",
     sec("r525-kurilage-nyuugakukin", "繰り上げ合格に備えるなら、入学金の納付期限も確認を",
         "繰り上げ合格を待つ間は、入学金の納付期限の確認も欠かせません。期限を過ぎると入学の意思がないものと扱われる場合があるため、金額と注意点をまとめました。",
         *NYUUGAKUKIN, L)),
    ("daigaku-juken/index.html", "r525-daigaku-nyuugakukin",
     sec("r525-daigaku-nyuugakukin", "入学金の納付期限は、合格発表とセットで確認を",
         "入学金は納付期限が大学ごとに決まっており、期限を過ぎると手続きが進められなくなります。合格発表を確認するタイミングで、金額と期限もあわせて押さえておきましょう。",
         *NYUUGAKUKIN, L2)),
    ("goukaku-tetsuzuki/kurilage/index.html", "r525-kurilage-shorui",
     sec("r525-kurilage-shorui", "繰り上げ合格の連絡に備えて、提出書類も先にそろえておく",
         "繰り上げ合格の連絡は急に来ることがあります。入学手続きの提出書類を先に確認して準備しておくと、短い期限の中でも落ち着いて対応できます。",
         *SHORUI, L)),
    ("terms/nyuugaku-tetsuzuki/index.html", "r525-terms-shorui",
     sec("r525-terms-shorui", "入学手続きで必要な提出書類は、リストで確認を",
         "入学手続きでは、調査書や各種証明書など、学校に発行を依頼する書類もあります。提出書類のリストと準備の進め方を整理しました。",
         *SHORUI, L2)),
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
