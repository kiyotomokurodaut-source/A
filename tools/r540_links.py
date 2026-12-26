#!/usr/bin/env python3
"""r540: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第16ラウンド（最終）
（r494・r499・r506・r510・r516・r519・r522・r525・r527・r529・r531・r533・r535・r537・r539の続き）。冪等。
全数再計測（3,009ページ、リンク元ページ数で集計。/book/ 5件など既記録値と一致し整合性を確認）では、
5〜7件帯はすべて過去ラウンド（r494〜r539）の補完対象か対象外（/404.html、/business/ai-training/ 6件）
だったため、最弱の対象可能帯は8件帯（未対象347件）だった。8件帯から過去ラウンド未対象で
強い関連ページから自然に配線できる6件を選定した：
e-hantei-kou2、hensachi-30、tenseki-online、shoronbun、kousotsu-nintei/daigaku-juken、
kyotsu-daimon/eigo-goi（いずれも8件→10件）。
強い関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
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
EKO2 = ("/juku/e-hantei-kou2/", "高2のE判定から巻き返す", "土台の作り直し方")
HEN30 = ("/juku/hensachi-30/", "偏差値30台からの塾", "基礎の立て直し方")
TENSEKI = ("/hikaku/tenseki-online/", "オンライン塾に乗り換え", "準備と確認点")
SHORON = ("/kijutsu/shoronbun/", "小論文の記述対策", "構成と字数配分の作り方")
KOUNIN = ("/kousotsu-nintei/daigaku-juken/", "高卒認定から大学受験", "共通テストと個別試験の進め方")
EIGOGOI = ("/kyotsu-daimon/eigo-goi/", "共通テスト英語の語彙・文法", "第1〜2問の解き方")

SECTIONS = [
    ("moshi/index.html", "r540-moshi-eko2",
     sec("r540-moshi-eko2", "高2でE判定だった場合は、判定より先に土台の作り直し順を決める",
         "高2の模試でE判定だった場合は、高3になってから慌てるより、今のうちに英語と数学の土台のどこからやり直すかを決めておく方が、残り時間を使い切れます。高2のE判定からの巻き返し方をまとめました。",
         *EKO2, L)),
    ("juku/e-hantei-kou3-aki/index.html", "r540-eko3-eko2",
     sec("r540-eko3-eko2", "高2のうちにE判定に気づけた場合は、秋の高3より立て直す時間がある",
         "高3の秋にE判定だった場合と違い、高2の段階で判定の低さに気づけた場合は、基礎のやり直しに使える時間がまだ残っています。高2のE判定から土台を作り直す進め方を整理しました。",
         *EKO2, L2)),
    ("daigaku-juken/index.html", "r540-daigaku-hen30",
     sec("r540-daigaku-hen30", "偏差値30台からの大学受験は、前学年の基礎に戻る順番づくりから始まる",
         "今の学年の問題が解けない原因が前学年の基礎にある場合は、学年を戻って解ける問題を確実に増やす順番を作ることが先決です。偏差値30台からの立て直し方をまとめました。",
         *HEN30, L)),
    ("specialty/march/index.html", "r540-march-hen30",
     sec("r540-march-hen30", "MARCH志望で偏差値が30台なら、まず基礎の抜けを科目ごとに洗い出す",
         "MARCHを目指す場合でも、偏差値が30台の段階では志望校の過去問より先に、基礎の抜けている単元を科目ごとに洗い出して埋める順番が要ります。基礎の立て直し方を整理しました。",
         *HEN30, L2)),
    ("online-juku/index.html", "r540-online-tenseki",
     sec("r540-online-tenseki", "通塾からオンラインへ乗り換えるなら、移る時期と通信環境を先に確認を",
         "通塾の移動時間や日程が負担になってオンライン塾への乗り換えを考える場合は、通信環境と教材の確認に加え、定期テストの後など移る時期の決め方が大切です。乗り換えの準備と確認点をまとめました。",
         *TENSEKI, L)),
    ("online-juku/osusume/index.html", "r540-osusume-tenseki",
     sec("r540-osusume-tenseki", "オンライン塾を選ぶ前に、今の塾からの乗り換え手順も並べて確認を",
         "オンライン塾の選び方を比べる際は、乗り換えの準備や移る時期といった手順面もあわせて確認しておくと、切り替え後のつまずきを減らせます。オンライン塾への乗り換えの確認点を整理しました。",
         *TENSEKI, L2)),
    ("shoronbun-gakubu/index.html", "r540-gakubu-shoronbun",
     sec("r540-gakubu-shoronbun", "学部別の小論文対策の前に、構成と字数配分の型を固める",
         "学部ごとの出題に取り組む前に、課題文の読み方と序論・本論・結論の構成、字数配分の型を先に固めておくと、どの学部の問題でも書き出しで迷わなくなります。小論文の記述対策の基本をまとめました。",
         *SHORON, L)),
    ("suisen-taisaku/index.html", "r540-suisen-shoronbun",
     sec("r540-suisen-shoronbun", "推薦・総合型の小論文は、構成の型を決めてから志望理由とつなげる",
         "学校推薦型や総合型選抜で小論文が出る場合は、志望理由の内容を考えるのと並行して、構成と字数配分の型を先に決めておくと答案が安定します。小論文の記述対策を整理しました。",
         *SHORON, L2)),
    ("specialty/futoukou-tsushin/index.html", "r540-futoukou-kounin",
     sec("r540-futoukou-kounin", "通信制からの大学受験では、高卒認定の要否も進路に合わせて確認を",
         "不登校や通信制高校からの大学受験を考えるときは、在籍校の卒業見込みとあわせて、高卒認定試験が必要になるケースかどうかも早めに確認しておくと、出願までの順番が立てやすくなります。高卒認定から大学受験への進め方をまとめました。",
         *KOUNIN, L)),
    ("study-guides/futoko-kousotsu-nintei-daigaku/index.html", "r540-kouninguide-kounin",
     sec("r540-kouninguide-kounin", "高卒認定の科目対策とあわせて、その先の大学受験の順番も確認を",
         "高卒認定試験の合格がゴールではなく、その先の共通テストや個別試験へどうつなげるかまで見通しておくと、認定試験の科目選びや受験時期の判断がしやすくなります。高卒認定から大学受験への進め方を整理しました。",
         *KOUNIN, L2)),
    ("kyotsu/index.html", "r540-kyotsu-eigogoi",
     sec("r540-kyotsu-eigogoi", "共通テスト英語は、大問ごとの対策の前に第1〜2問の語彙・文法を固める",
         "共通テストの英語は長文の比重が大きい一方で、冒頭の語彙・文法の問題を短時間で確実に取ることが全体の時間配分を楽にします。第1〜2問の解き方をまとめました。",
         *EIGOGOI, L)),
    ("study-guides/kyotsu-eigo/index.html", "r540-kyotsueigo-eigogoi",
     sec("r540-kyotsueigo-eigogoi", "英語全体の仕上げとあわせて、語彙・文法の大問の取り方も確認を",
         "共通テスト英語の直前期の仕上げでは、通し演習で時間配分を固めると同時に、語彙・文法の大問で落とさない取り方も確認しておくと得点が安定します。第1〜2問の解き方を整理しました。",
         *EIGOGOI, L2)),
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
