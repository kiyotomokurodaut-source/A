#!/usr/bin/env python3
"""r539: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第15ラウンド
（r494・r499・r506・r510・r516・r519・r522・r525・r527・r529・r531・r533・r535・r537の続き）。冪等。
全数再計測（3,008ページ、リンク元ページ数で集計。/book/ 5件など既記録値と一致し整合性を確認）では、
最弱は r538 の新規ページ2件（futoko-shogakusei-benkyo・futoko-teijisei-koukou、各4件）で、
次いで同じく r538 新規の tsushinsei-gakkou-erabi（6件）。5〜7件帯の残りはすべて過去ラウンド
（r494〜r537）の補完対象か対象外（/404.html、/business/ai-training/ 6件）だったため、
残り3件は8件帯から過去ラウンド未対象で強い関連ページから自然に配線できるものを選定した：
bukatsu-ryouritsu、e-hantei-kou3-aki、kakomon-taisaku/keikou（いずれも8件→10件）。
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
SHOGAKU = ("/study-guides/futoko-shogakusei-benkyo/", "不登校の小学生の勉強", "遅れの見取り方と中学進学への備え")
TEIJI = ("/study-guides/futoko-teijisei-koukou/", "定時制高校という選択肢", "仕組みと不登校からの高校受験での位置づけ")
TSUSHIN = ("/study-guides/tsushinsei-gakkou-erabi/", "通信制高校の仕組みと選び方", "登校の型・単位制・サポート校との違い")
BUKATSU = ("/juku/bukatsu-ryouritsu/", "部活と受験の両立", "塾の選び方と時間の作り方")
EAKI = ("/juku/e-hantei-kou3-aki/", "高3 秋のE判定から", "残り4か月の使い方")
KEIKOU = ("/kakomon-taisaku/keikou/", "過去問の出題傾向の分析", "分野と形式の見方")

SECTIONS = [
    ("study-guides/futoko-shusseki-atsukai/index.html", "r539-shusseki-shogakusei",
     sec("r539-shusseki-shogakusei", "出席扱いの相談とあわせて、小学生の学びの遅れの見取り方も確認を",
         "出席扱いの手続きを進める際は、家庭での学習の遅れをどう見取るかも並行して整理しておくと、中学進学への備えが立てやすくなります。小学生の時期の見取り方をまとめました。",
         *SHOGAKU, L)),
    ("koko-juken/futoko/index.html", "r539-kokojuken-shogakusei",
     sec("r539-kokojuken-shogakusei", "高校受験の前に、小学生・中学生の時期の土台づくりから考える",
         "不登校のお子さまの進学を考えるときは、高校受験の直前だけでなく、それ以前の学年の学びの積み残しを早めに見取っておくことが大切です。小学生の勉強の見取り方を整理しました。",
         *SHOGAKU, L2)),
    ("specialty/futoukou-tsushin/index.html", "r539-futoukou-teijisei",
     sec("r539-futoukou-teijisei", "通信制とあわせて、定時制高校という選択肢も並べて検討を",
         "不登校からの進学先を考えるときは、通信制高校だけでなく、定時制高校も仕組みの異なる選択肢として並べて検討できます。定時制の仕組みと位置づけをまとめました。",
         *TEIJI, L)),
    ("study-guides/tsushinsei-juku-erabi/index.html", "r539-tsushinjuku-teijisei",
     sec("r539-tsushinjuku-teijisei", "通信制の学び方を考える前に、定時制という進路も確認を",
         "通信制高校での学びを支える塾選びの前に、進路そのものの選択肢として定時制高校の仕組みを知っておくと、比べる軸が増えます。定時制高校の位置づけを整理しました。",
         *TEIJI, L2)),
    ("specialty/tsushin-kou/index.html", "r539-tsushinkou-erabi",
     sec("r539-tsushinkou-erabi", "通信制高校対策は、学校の仕組みと選び方の理解から始まる",
         "通信制高校への進学や転入を考えるときは、登校の型や単位制、サポート校との違いといった仕組みを先に押さえることが、学校選びの失敗を減らします。仕組みと選び方をまとめました。",
         *TSUSHIN, L)),
    ("study-guides/futoko-koukou-chutai/index.html", "r539-chutai-tsushin-erabi",
     sec("r539-chutai-tsushin-erabi", "高校を中退した後の進路として、通信制高校の仕組みを知る",
         "高校中退後の進路を考えるとき、通信制高校への編入は有力な選択肢の一つです。登校の型や単位の仕組みを知っておくと、進路の見通しが立てやすくなります。通信制高校の仕組みと選び方を整理しました。",
         *TSUSHIN, L2)),
    ("online-juku/index.html", "r539-online-bukatsu",
     sec("r539-online-bukatsu", "部活と両立するなら、移動時間のないオンラインの使い方も含めて設計を",
         "部活で帰宅が遅くなる場合は、通塾の移動時間をなくせるオンライン指導が両立の助けになります。部活の日程から逆算して勉強時間を置く、両立の進め方をまとめました。",
         *BUKATSU, L)),
    ("specialty/bukatsu-intai/index.html", "r539-intai-bukatsu",
     sec("r539-intai-bukatsu", "引退の時期が決まったら、両立期の時間の使い方も見直しを",
         "部活の引退時期を見据える際は、引退までの両立期にどう時間を作るかも並行して決めておくと、引退後の切り替えが滑らかになります。部活と受験の両立の進め方を整理しました。",
         *BUKATSU, L2)),
    ("moshi/index.html", "r539-moshi-eaki",
     sec("r539-moshi-eaki", "秋の模試でE判定だったとき、残り期間の使い方を決める",
         "高3の秋の模試で判定が振るわなかった場合は、判定そのものより、配点の高い科目と共通テストの得点をどう積み上げるかで残り期間の使い方が決まります。秋のE判定からの進め方をまとめました。",
         *EAKI, L)),
    ("specialty/march/index.html", "r539-march-eaki",
     sec("r539-march-eaki", "MARCH志望で秋にE判定なら、残り4か月の配分を組み直す",
         "MARCHを目指す高3生が秋の模試でE判定だった場合も、配点と失点の内訳から優先順位を決めれば、残り期間の使い方は設計できます。秋のE判定からの立て直し方を整理しました。",
         *EAKI, L2)),
    ("kakomon-db/index.html", "r539-kakodb-keikou",
     sec("r539-kakodb-keikou", "過去問データベースを使う前に、出題傾向の見方を押さえる",
         "過去問を年度順に解くだけでなく、分野の頻出や設問形式の傾向を表にまとめておくと、解く年度の優先順位が決めやすくなります。出題傾向の分析の進め方をまとめました。",
         *KEIKOU, L)),
    ("study-guides/kakomon-start-timing/index.html", "r539-starttiming-keikou",
     sec("r539-starttiming-keikou", "過去問を始める時期とあわせて、傾向の見方も決めておく",
         "過去問演習を始めるタイミングを決める際は、どの分野が頻出か、設問形式にどんな特徴があるかという傾向の見方も先に押さえると、演習の狙いが定まります。出題傾向の分析方法を整理しました。",
         *KEIKOU, L2)),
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
