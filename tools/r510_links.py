#!/usr/bin/env python3
"""r510: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第4ラウンド（r494・r499・r506の続き）。冪等。
対象6件は全数再計測（2,985ページ、リンク元ページ数で集計）で最弱だった r508・r509 の新規ページ：
futoko-koukou-chutai 4件、futoko-shibou-riyusho 4件、futoko-shusseki-atsukai 4件、
suisen-chosasho-mirareru 4件、sogogata-tankyu-thema 6件、suisen-kiroku-nokoshikata 6件。
/404.html・/business/ai-training/・r494・r499・r506補完済み各6件は対象外。
強い関連ページ11件から文脈リンク節を新設し各+2（計12リンク）を配線する。数値・実績の新規主張は入れない。"""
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
CHUTAI = ("/study-guides/futoko-koukou-chutai/", "高校を中退したら大学受験はどうなる", "高卒認定・通信制編入・再入学の選択肢")
RIYUSHO = ("/study-guides/futoko-shibou-riyusho/", "不登校の期間は志望理由書に書くべきか", "書く・書かないの判断と書き方")
ATSUKAI = ("/study-guides/futoko-shusseki-atsukai/", "不登校の出席扱い制度", "学校外の学びが在籍校の出席になる仕組みと進め方")
CHOSASHO = ("/study-guides/suisen-chosasho-mirareru/", "調査書では何が見られるか", "成績・出欠・特別活動の記載と推薦入試への影響")
TANKYU = ("/study-guides/sogogata-tankyu-thema/", "探究活動のテーマの決め方", "総合型・推薦で使える探究の積み上げ方")
KIROKU = ("/study-guides/suisen-kiroku-nokoshikata/", "推薦準備の記録の残し方", "高1・高2のうちに残しておく活動・成績・気づきの記録")

SECTIONS = [
    ("study-guides/tsushinsei-daigaku-juken/index.html", "r510-tsushin-chutai",
     sec("r510-tsushin-chutai", "高校を中退した場合の進路も、選択肢は複数あります",
         "通信制への編入を考える背景は人それぞれですが、中退後に大学受験を目指す場合の選択肢は、高卒認定・通信制編入・再入学など複数あります。それぞれの違いと進め方を整理しました。",
         *CHUTAI, L)),
    ("kousotsu-nintei/index.html", "r510-kousotsu-chutai",
     sec("r510-kousotsu-chutai", "中退後の進路として高卒認定を選ぶ場合",
         "高卒認定は、中退後に大学受験の資格を得る代表的な進路の一つです。中退後の選択肢全体の中で高卒認定をどう位置づけるか、通信制編入や再入学との違いとあわせて確認しておきましょう。",
         *CHUTAI, L2)),
    ("study-guides/suisen-shorui-kakikata/index.html", "r510-shorui-riyusho",
     sec("r510-shorui-riyusho", "不登校の期間がある場合の、志望理由書の書き方",
         "推薦書類の中でも志望理由書は、不登校の期間を書くかどうかで迷いやすい書類です。書く・書かないの判断の考え方と、書く場合の書き方をまとめました。",
         *RIYUSHO, L)),
    ("study-guides/sogogata-shorui-kakikata/index.html", "r510-sogoshorui-riyusho",
     sec("r510-sogoshorui-riyusho", "不登校の期間を書類でどう扱うか",
         "総合型選抜の書類では、活動の空白に見える期間の扱いが悩みどころになります。不登校の期間を志望理由書に書くべきかの判断と、書く場合の書き方を整理しました。",
         *RIYUSHO, L)),
    ("study-guides/futoko-benkyo-saikai/index.html", "r510-saikai-atsukai",
     sec("r510-saikai-atsukai", "学校外の学びは、出席扱いになる場合があります",
         "勉強を再開する場として塾やフリースクールなどを選ぶ場合、その学びが在籍校の出席として扱われる制度があります。仕組みと進め方、大学受験への影響をまとめました。",
         *ATSUKAI, L2)),
    ("study-guides/tsushinsei-tanni-hyotei/index.html", "r510-tanni-atsukai",
     sec("r510-tanni-atsukai", "出席の扱いは、在籍校側の制度もあわせて確認を",
         "単位や評定の扱いとあわせて、不登校の期間に学校外で学んだ内容が在籍校の出席として認められる制度も知っておくと、進め方の選択肢が広がります。出席扱いの仕組みと進め方を整理しました。",
         *ATSUKAI, L)),
    ("specialty/suisen/index.html", "r510-suisen-chosasho",
     sec("r510-suisen-chosasho", "推薦入試で見られる調査書の中身",
         "推薦入試では、評定だけでなく調査書全体が出願書類として扱われます。成績・出欠・特別活動など、調査書に何が記載され、どう見られるかを整理しました。",
         *CHOSASHO, L)),
    ("study-guides/hyotei-3-5-suisen/index.html", "r510-hyotei-chosasho",
     sec("r510-hyotei-chosasho", "評定とあわせて、調査書全体の見られ方も確認を",
         "評定平均は、調査書の記載の一部にすぎません。出欠や特別活動など、調査書の他の項目が推薦入試でどう見られるかもあわせて確認しておきましょう。",
         *CHOSASHO, L)),
    ("specialty/sogogata/index.html", "r510-sogogata-tankyu",
     sec("r510-sogogata-tankyu", "総合型選抜の軸になる探究活動のテーマ決め",
         "総合型選抜では、探究活動のテーマ設定と積み上げ方が、書類と面接の土台になります。テーマの決め方と、受験で使える探究への育て方をまとめました。",
         *TANKYU, L)),
    ("study-guides/sogogata-shorui-kakikata/index.html", "r510-sogoshorui-tankyu",
     sec("r510-sogoshorui-tankyu", "探究活動は、テーマの決め方が書類の質を左右します",
         "書類に落とし込む前の段階として、探究テーマ自体の決め方が重要です。テーマ選びの考え方と、無理なく積み上げていく進め方を整理しました。",
         *TANKYU, L)),
    ("study-guides/shibou-riyusho/index.html", "r510-riyusho-kiroku",
     sec("r510-riyusho-kiroku", "志望理由書は、日々の記録が材料になります",
         "志望理由書を書く段階になってから材料を集め直すのは大変です。高1・高2のうちに、活動・成績・気づきの記録を残しておく方法をまとめました。",
         *KIROKU, L2)),
    ("study-guides/mensetsu-suisen-taisaku/index.html", "r510-mensetsu-kiroku",
     sec("r510-mensetsu-kiroku", "面接で語れる材料は、記録から生まれます",
         "面接で活動の内容を具体的に語るには、ふだんの記録が土台になります。推薦準備として残しておきたい記録の種類と、残し方を整理しました。",
         *KIROKU, L)),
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
