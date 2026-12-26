#!/usr/bin/env python3
"""r516: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第5ラウンド（r494・r499・r506・r510の続き）。冪等。
対象6件は全数再計測（2,991ページ、リンク元ページ数で集計）で最弱だった r511・r512 の新規ページ：
chugaku-shingakunen-junbi 4件、koukou-gakuhi-shienkin 4件、koukou-kakomon-tsukaikata 4件、
chugaku-gakko-erabi 5件、chugaku-heigan-kumiawase 5件、koukou-shutsugan-tetsuzuki 5件。
/404.html・/business/ai-training/・r494・r499・r506・r510補完済み各6件は対象外。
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
SHIN = ("/study-guides/chugaku-shingakunen-junbi/", "中学受験の新学年準備", "新小4・新小5・新小6が冬にやること")
GAKKO = ("/study-guides/chugaku-gakko-erabi/", "中学受験の学校選びの進め方", "見学・説明会の使い方と決める順番")
HEIGANMS = ("/study-guides/chugaku-heigan-kumiawase/", "中学受験の併願の組み方", "第一志望を軸にした日程の作り方")
SHUTSU = ("/study-guides/koukou-shutsugan-tetsuzuki/", "高校受験の出願手続きの流れ", "Web出願と調査書の確認")
KAKOHS = ("/study-guides/koukou-kakomon-tsukaikata/", "高校受験の過去問の使い方", "何年分・いつから・解き直し")
GAKUHI = ("/study-guides/koukou-gakuhi-shienkin/", "私立高校の学費と就学支援金", "負担の見積もりと確認先")

SECTIONS = [
    ("chugaku-juken/gakushu-keikaku/index.html", "r516-keikaku-shin",
     sec("r516-keikaku-shin", "学習計画は、新学年に向けた冬の準備とセットで立てる",
         "中学受験の学習計画を立てるうえでは、多くの進学塾が新学年を始める2月に向けた冬の準備もあわせて押さえると、学年ごとの優先順位が見えやすくなります。新小4・新小5・新小6それぞれの冬にやることを整理しました。",
         *SHIN, L)),
    ("chugaku-juken/sho5/index.html", "r516-sho5-shin",
     sec("r516-sho5-shin", "学年が上がる前の冬は、新学年の準備期間です",
         "新小5・新小6へ進む冬は、カリキュラムが本格化する新学年に向けた準備の時期です。学年別に、冬のうちにやっておきたいことをまとめました。",
         *SHIN, L2)),
    ("koko-juken/heigan/index.html", "r516-heigan-gakuhi",
     sec("r516-heigan-gakuhi", "私立の併願を組む前に、学費の負担も見積もっておく",
         "私立高校を併願校に入れる場合は、合格したあとの学費の負担も早めに見積もっておくと安心です。授業料の負担の考え方と、就学支援金などの制度の確認先を整理しました。",
         *GAKUHI, L)),
    ("study-guides/juku-hiyo-souba/index.html", "r516-souba-gakuhi",
     sec("r516-souba-gakuhi", "教育費全体の見積もりには、進学先の学費も含めておく",
         "塾の費用だけでなく、進学先の学費まで含めて教育費を見積もると、家庭の計画が立てやすくなります。私立高校の学費の負担の考え方と、支援制度の確認先をまとめました。",
         *GAKUHI, L2)),
    ("study-guides/kakomon-start-timing/index.html", "r516-start-kakohs",
     sec("r516-start-kakohs", "過去問を始める時期の考え方は、高校受験でも共通します",
         "過去問はいつから・何年分・どう解き直すかという進め方の型は、高校受験でも同じように使えます。高校受験向けに、過去問の使い方を手順で整理しました。",
         *KAKOHS, L)),
    ("study-guides/akabon-kakomon-tsukaikata/index.html", "r516-akabon-kakohs",
     sec("r516-akabon-kakohs", "高校受験の過去問も、解き直しまでが1セットです",
         "過去問は解いて終わりではなく、解き直して弱点を潰すところまでが1セットです。高校受験の過去問について、何年分をいつから解くか、解き直しの手順をまとめました。",
         *KAKOHS, L2)),
    ("study-guides/hogosha-shibouko-oya-ko/index.html", "r516-oya-gakko",
     sec("r516-oya-gakko", "学校選びは、親子で考えをすり合わせることから",
         "保護者と子どもの志望がずれていると感じるときは、学校選びの進め方そのものを整理すると話し合いが進みやすくなります。見学・説明会の使い方と、学校を決める順番をまとめました。",
         *GAKKO, L)),
    ("chugaku-juken/online/index.html", "r516-online-gakko",
     sec("r516-online-gakko", "学校選びでは、通い方も含めて家庭に合う形を考える",
         "学校選びと並行して、通塾やオンラインといった学び方も家庭に合う形を検討しておくと、受験期の負担を抑えやすくなります。学校選びの進め方と決める順番を整理しました。",
         *GAKKO, L2)),
    ("study-guides/heiganko-kimekata/index.html", "r516-kimekata-heiganms",
     sec("r516-kimekata-heiganms", "併願の組み方の考え方は、中学受験の日程作りにも通じます",
         "第一志望を軸に併願を組むという考え方は、中学受験の受験日程を作るときにもそのまま使えます。中学受験向けに、併願の組み方と日程の作り方を整理しました。",
         *HEIGANMS, L)),
    ("chugaku-juken/kakomon/index.html", "r516-kakomon-heiganms",
     sec("r516-kakomon-heiganms", "併願の日程は、過去問演習の配分とあわせて組む",
         "併願校が増えるほど、各校の過去問演習に割ける時間の配分が重要になります。第一志望を軸にした併願の組み方と、受験日程の作り方をまとめました。",
         *HEIGANMS, L2)),
    ("study-guides/koukou-naishin/index.html", "r516-naishin-shutsu",
     sec("r516-naishin-shutsu", "調査書の中身が固まったら、出願手続きの流れも確認を",
         "内申点や調査書の準備と、出願手続きは地続きです。Web出願の流れや願書・調査書・検定料の確認ポイントを、順番に整理しました。",
         *SHUTSU, L)),
    ("koko-juken/chu3-natsu/index.html", "r516-natsu-shutsu",
     sec("r516-natsu-shutsu", "中3の夏のうちに、出願手続きの全体像もつかんでおく",
         "夏のうちに出願手続きの流れと必要な書類を把握しておくと、冬の直前期に慌てずに済みます。Web出願・願書・調査書・検定料の確認の流れをまとめました。",
         *SHUTSU, L2)),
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
