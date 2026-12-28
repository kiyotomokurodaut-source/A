#!/usr/bin/env python3
"""r552: 被リンク最弱ページの文脈リンク補完・第23ラウンド（r550の続き）。冪等。
全数再計測で被リンク8件帯から過去ラウンド（第1〜22）未対象の6件を選定：
juku/kisotsu、juku/oya-mensetsu、koko-juken/sugaku-shomei、nantonaku/kaeru、
hikaku/online-kateikyoshi-osusume、juku/sho4。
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

KISOTSU = ("/juku/kisotsu/", "既卒の塾", "学習リズムと出願の整え方")
OYAMEN = ("/juku/oya-mensetsu/", "保護者の塾面談", "塾選びの確認点")
SHOMEI = ("/koko-juken/sugaku-shomei/", "高校受験数学の証明", "書き方と部分点の取り方")
KAERU = ("/nantonaku/kaeru/", "塾を変えるべきタイミング", "辞める前に見る3点")
KATEI = ("/hikaku/online-kateikyoshi-osusume/", "オンライン家庭教師のおすすめの見方", "会社経由と個人契約の比べ方")
SHO4 = ("/juku/sho4/", "小4の塾", "選び方と中学受験の準備")

SECTIONS = [
    ("juku/ronin/index.html",
     sec("r552-ronin-kisotsu", "浪人の進め方とあわせて、既卒の塾で1年をどう整えるかも確認する",
         "浪人生活の組み立てを考える際は、既卒として通う塾で学習リズムと出願準備をどう整えるかも合わせて押さえておくと、1年の見通しが立てやすくなります。",
         *KISOTSU, L)),
    ("study-guides/saijuken-hiyou/index.html",
     sec("r552-hiyou-kisotsu", "再受験の費用を見る前に、既卒の塾で1年の進め方も整理しておく",
         "費用の総額の確認と並行して、既卒の1年をどの学習リズムで回し、出願準備をいつ整えるかの設計も先に決めておくことが大切です。",
         *KISOTSU, L2)),
    ("hikaku/mensetsu-shitsumon/index.html",
     sec("r552-shitsumon-oyamen", "面談の質問例とあわせて、保護者の塾面談で確認すべき全体像も押さえる",
         "質問例を用意する前に、保護者として塾面談の場で何を確認し、何をその場で即決しないかという全体の進め方を整理しておくと、面談後の判断がしやすくなります。",
         *OYAMEN, L)),
    ("tenshu/muryou-soudan/index.html",
     sec("r552-soudan-oyamen", "無料相談の流れが分かったら、保護者の塾面談での確認点も用意しておく",
         "相談の流れに加えて、保護者として面談で確認すべき点を先に整理しておくと、聞き漏らしや後からの迷いが減ります。",
         *OYAMEN, L2)),
    ("study-guides/koukou-juken-sugaku/index.html",
     sec("r552-koukosugaku-shomei", "高校受験の数学は、証明の書き方と部分点の取り方も早めに固めておく",
         "関数や図形の演習と並んで、証明は書き方の型を覚えることで部分点を拾える単元です。結論までの書き方の順序と、部分点の考え方を整理しました。",
         *SHOMEI, L)),
    ("koko-juken/juku-itsukara/index.html",
     sec("r552-itsukara-shomei", "塾の開始時期とあわせて、数学の証明の対策の進め方も見通しておく",
         "証明は型を固めるまでに反復が必要な単元で、対策を始める時期の判断材料になります。書き方と部分点の取り方を先に知っておくと、開始時期の計画が立てやすくなります。",
         *SHOMEI, L2)),
    ("hikaku/juku-awanai/index.html",
     sec("r552-awanai-kaeru", "塾が合わないと感じたら、変えるべきタイミングの見方も確認する",
         "合わない原因を切り分けた次は、変えるとしたらいつ・何を見て判断するかという基準です。辞める前に見る3点を整理しました。",
         *KAERU, L)),
    ("tenshu/tenshu-hikitome/index.html",
     sec("r552-hikitome-kaeru", "引き止めへの備えとして、塾を変える判断の3点も先に整理しておく",
         "変えるかどうかの判断軸を先に整理しておくと、引き止めの場でも判断がぶれにくくなります。辞める前に見る3点をまとめました。",
         *KAERU, L2)),
    ("online-juku/hikaku/index.html",
     sec("r552-hikaku-katei", "オンライン塾の比較と並べて、家庭教師という選択肢の比べ方も知っておく",
         "個別指導の形は塾だけではありません。オンライン家庭教師は、会社経由と個人契約で費用の形や責任の持ち方が変わります。比べ方を整理しました。",
         *KATEI, L)),
    ("online-juku/erabikata/index.html",
     sec("r552-erabikata-katei", "オンライン塾の選び方の確認点に、家庭教師との違いも加えておく",
         "オンラインの個別指導を選ぶ際は、家庭教師型との違い（契約の形態や担当の決まり方）も比較の軸になります。会社経由と個人契約の比べ方をまとめました。",
         *KATEI, L2)),
    ("chugaku-juken/oya-support/index.html",
     sec("r552-oyasupport-sho4", "学年別の親の役割とあわせて、小4の塾の選び方も早めに押さえる",
         "小4は中学受験の準備が本格化する入口の学年です。親の役割を学年別に見る前に、小4の塾の選び方と準備の進め方を押さえておくと、後の学年の見通しが立てやすくなります。",
         *SHO4, L)),
    ("study-guides/chugaku-sho5-maniau/index.html",
     sec("r552-sho5-sho4", "小5からの開始を考える前に、小4の塾選びと準備の置き方も確認する",
         "小5からで間に合うかは、小4の時点で準備をどう置いてきたかで変わります。小4の塾の選び方と準備の進め方を整理しました。",
         *SHO4, L2)),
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
