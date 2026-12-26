#!/usr/bin/env python3
"""r544: 被リンク最弱ページの文脈リンク補完・第17ラウンド（r540の続き）。冪等。
全数再計測で8件帯（357件）から過去ラウンド未対象の6件を選定：
teiki-test、shutsugan、koko-juken/kobetsu、kyotsu/sekaishi、
nantonaku/yameru-timing、online-juku/hiyou（いずれも8件→10件）。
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

TEIKI = ("/juku/teiki-test/", "定期テスト対策の進め方", "範囲の絞り方と解き直しの計画")
SHUTSU = ("/juku/shutsugan/", "出願直前の確認事項", "出願校と書類の最終確認")
KOBETSU = ("/koko-juken/kobetsu/", "高校受験の個別指導", "向く条件と確認項目")
SEKAI = ("/kyotsu/sekaishi/", "共通テスト世界史の対策", "歴史総合と資料問題の読み方")
YAMERU = ("/nantonaku/yameru-timing/", "塾を辞めるタイミングの考え方", "目的から逆算する判断の進め方")
HIYOU = ("/online-juku/hiyou/", "オンライン塾の費用の見方", "月額と総額で比べる確認点")

SECTIONS = [
    ("specialty/kou1-kou2/index.html", "r544-kou12-teiki",
     sec("r544-kou12-teiki", "高1・高2の定期テストは、範囲を絞って解き直す計画まで決める",
         "高1・高2のうちは、定期テストの範囲を広く眺めるより、提出物と授業で扱った問題に絞って解き直しの回数まで計画に入れる方が、基礎の定着につながります。定期テスト対策の進め方をまとめました。",
         *TEIKI, L)),
    ("study-guides/weekly-study-plan/index.html", "r544-weekly-teiki",
     sec("r544-weekly-teiki", "週間計画には、定期テスト前の解き直しの枠も先に入れておく",
         "1週間の学習計画を立てるときは、定期テストの2週間前から解き直し専用の枠を先に確保しておくと、直前に範囲全体を慌てて見直す事態を避けられます。定期テスト対策の進め方を整理しました。",
         *TEIKI, L2)),
    ("for-parents/index.html", "r544-parents-shutsugan",
     sec("r544-parents-shutsugan", "出願直前は、保護者が書類と日程の最終確認を担うと漏れが減る",
         "出願の直前期は、本人が勉強に集中できるよう、願書の記入漏れや提出期限、受験料の支払い方法といった事務面の確認を保護者が担うと安心です。出願直前の確認事項をまとめました。",
         *SHUTSU, L)),
    ("heigan-senryaku/index.html", "r544-heigan-shutsugan",
     sec("r544-heigan-shutsugan", "併願校が決まったら、出願直前の書類確認までを一続きで進める",
         "併願戦略は校の組み合わせを決めて終わりではなく、各校の出願期間と必要書類、方式ごとの条件を直前に再確認するところまで含めて初めて機能します。出願直前の確認事項を整理しました。",
         *SHUTSU, L2)),
    ("online-juku/index.html", "r544-online-kobetsu",
     sec("r544-online-kobetsu", "高校受験でオンラインの個別指導を選ぶなら、向く条件を先に確認を",
         "高校受験でもオンラインの個別指導は選択肢になりますが、内申対策や定期テストとの両立など、中学生ならではの確認点があります。高校受験の個別指導が向く条件をまとめました。",
         *KOBETSU, L)),
    ("chugaku-juken/index.html", "r544-chugaku-kobetsu",
     sec("r544-chugaku-kobetsu", "中学受験の先にある高校受験でも、個別指導の使い方は早めに知っておく",
         "中学受験をしない場合や、進学後に高校受験へ切り替える場合に備え、高校受験で個別指導が向く条件を知っておくと、学年が上がってからの塾選びで迷いが減ります。高校受験の個別指導の確認項目を整理しました。",
         *KOBETSU, L2)),
    ("specialty/shakai/index.html", "r544-shakai-sekaishi",
     sec("r544-shakai-sekaishi", "社会の科目対策では、共通テスト世界史の資料問題の読み方も押さえる",
         "世界史は用語の暗記だけでなく、歴史総合の範囲と資料問題の読み方が共通テストでは問われます。科目全体の対策とあわせて確認しておくと学習の順番が立てやすくなります。共通テスト世界史の対策をまとめました。",
         *SEKAI, L)),
    ("kyotsu-taisaku/index.html", "r544-taisaku-sekaishi",
     sec("r544-taisaku-sekaishi", "共通テスト対策の全体像に、世界史の資料問題対策も組み込む",
         "共通テスト全体の時間配分や科目配分を考えるときは、世界史の歴史総合と資料問題にどれだけ時間を割くかも先に決めておく必要があります。共通テスト世界史の対策を整理しました。",
         *SEKAI, L2)),
    ("specialty/tenjuku/index.html", "r544-tenjuku-yameru",
     sec("r544-tenjuku-yameru", "転塾を考える前に、今の塾を辞めるタイミング自体も整理しておく",
         "塾を変えるかどうかと並んで、辞める時期をいつにするかで、その後の学習の空白期間や切り替えの負担が変わります。塾を辞めるタイミングの考え方をまとめました。",
         *YAMERU, L)),
    ("study-guides/kobetsu-vs-shudan/index.html", "r544-kobetsu-yameru",
     sec("r544-kobetsu-yameru", "個別と集団で迷う前に、今の塾を続けるか辞めるかの判断軸を持つ",
         "個別指導と集団塾の違いを比べる前に、今の塾で成果が出ない理由が形式の問題なのか、辞めるタイミングの問題なのかを切り分けておくと、選び直しが具体的になります。塾を辞めるタイミングの考え方を整理しました。",
         *YAMERU, L2)),
    ("university-exam/index.html", "r544-univ-hiyou",
     sec("r544-univ-hiyou", "大学受験の塾選びでは、オンライン塾の費用を月額と総額の両方で見る",
         "オンライン塾の費用は月額だけでは比べにくく、入塾金や教材費、講習費まで含めた総額で見ると、塾ごとの違いがはっきりします。オンライン塾の費用の見方をまとめました。",
         *HIYOU, L)),
    ("study-coaching/index.html", "r544-coaching-hiyou",
     sec("r544-coaching-hiyou", "コーチング型を選ぶ場合も、費用の内訳と総額の確認は欠かせない",
         "学習コーチングを含むオンライン塾を検討するときは、面談や計画作成が料金に含まれるかなど、費用の内訳を確認しておくと後からのずれを防げます。オンライン塾の費用の見方を整理しました。",
         *HIYOU, L2)),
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
