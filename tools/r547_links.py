#!/usr/bin/env python3
"""r547: 被リンク最弱ページの文脈リンク補完・第20ラウンド（r546の続き）。冪等。
全数再計測で被リンク6件の6件を選定：
futoko-shibou-riyusho、futoko-teijisei-koukou、kou2-shibouko-kimekata、
parents-kou2-fuyu、rika-kamoku-sentaku、suisen-chosasho-mirareru（いずれも6件→8件）。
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

RIYUSHO = ("/study-guides/futoko-shibou-riyusho/", "不登校の期間は志望理由書に書くべきか", "書く・書かないの判断と書き方")
TEIJI = ("/study-guides/futoko-teijisei-koukou/", "定時制高校という選択肢", "仕組みと不登校からの高校受験での位置づけ")
KOU2S = ("/study-guides/kou2-shibouko-kimekata/", "高2の春からの志望校の決め方", "調べ方と絞り込みの手順")
PFUYU = ("/study-guides/parents-kou2-fuyu/", "高2の冬に親ができること", "新高3の始動を支える関わり方")
RIKA = ("/study-guides/rika-kamoku-sentaku/", "理系の理科選択の決め方", "物理・化学・生物・地学の比較の軸")
CHOSA = ("/study-guides/suisen-chosasho-mirareru/", "調査書では何が見られるか", "成績・出欠・特別活動の記載と推薦入試への影響")

SECTIONS = [
    ("study-guides/futoko-daigaku-juken/index.html", "r547-daigaku-riyusho",
     sec("r547-daigaku-riyusho", "大学受験の出願では、不登校の期間を志望理由書に書くかの判断も出てくる",
         "不登校から大学受験を目指す場合、総合型選抜や推薦入試の出願では志望理由書に不登校の期間を書くべきか迷うことがあります。書く・書かないの判断の考え方をまとめました。",
         *RIYUSHO, L)),
    ("study-guides/shibou-riyusho-tensaku/index.html", "r547-tensaku-riyusho",
     sec("r547-tensaku-riyusho", "志望理由書の添削では、不登校の期間の書き方も個別に判断する",
         "志望理由書の書き方や添削の進め方は一般論で整理できますが、不登校の期間を書くかどうかは本人の状況によって判断が分かれます。判断と書き方の考え方を整理しました。",
         *RIYUSHO, L2)),
    ("study-guides/futoko-shusseki-atsukai/index.html", "r547-shusseki-teiji",
     sec("r547-shusseki-teiji", "出席の扱いを確認したら、定時制高校という選択肢もあわせて知っておく",
         "不登校の出席や単位の扱いを確認する過程で、進路の選択肢として定時制高校が視野に入ることがあります。仕組みと高校受験での位置づけをまとめました。",
         *TEIJI, L)),
    ("study-guides/futoko-benkyo-saikai/index.html", "r547-saikai-teiji",
     sec("r547-saikai-teiji", "勉強を再開する先の進路として、定時制高校の仕組みも確認しておく",
         "不登校から勉強を再開するときは、現在の学校への復帰だけでなく、定時制高校のような別の進路も選択肢になります。仕組みと位置づけを整理しました。",
         *TEIJI, L2)),
    ("study-guides/kou2-3gakki/index.html", "r547-3gakki-shibouko",
     sec("r547-3gakki-shibouko", "高2の3学期の過ごし方は、春からの志望校の決め方とつなげて考える",
         "高3の0学期と呼ばれる高2の3学期は、春から志望校をどう調べて絞り込むかの準備期間でもあります。調べ方と絞り込みの手順をまとめました。",
         *KOU2S, L)),
    ("study-guides/kou2-natsu-benkyo/index.html", "r547-natsu-shibouko",
     sec("r547-natsu-shibouko", "高2の夏の勉強は、志望校の決め方と合わせて計画するとぶれにくい",
         "夏の勉強計画は、志望校の調べ方と絞り込みの手順が決まっていると優先順位をつけやすくなります。高2の春からの志望校の決め方を整理しました。",
         *KOU2S, L2)),
    ("study-guides/parents-koekake/index.html", "r547-koekake-fuyu",
     sec("r547-koekake-fuyu", "声かけの工夫は、高2の冬の関わり方全体の中で考えると続けやすい",
         "保護者の声かけは単発の工夫だけでなく、高2の冬に新高3の始動をどう支えるかという関わり方全体の中で考えると無理がありません。具体的な関わり方をまとめました。",
         *PFUYU, L)),
    ("study-guides/kou2-teiki-test/index.html", "r547-teiki-fuyu",
     sec("r547-teiki-fuyu", "高2の定期テスト対策とあわせて、冬の保護者の関わり方も確認しておく",
         "定期テストの結果を受けて受験勉強へ切り替える時期には、保護者側の関わり方も高2の冬仕様に更新しておくと家庭が安定します。関わり方を整理しました。",
         *PFUYU, L2)),
    ("study-guides/manabinaoshi-rika-kiso/index.html", "r547-manabi-rika",
     sec("r547-manabi-rika", "理科の学び直しを始める前に、科目選択の軸も確認しておく",
         "理科基礎の学び直しを検討する際は、理系に進む場合の理科選択（物理・化学・生物・地学）の軸も早めに知っておくと学習計画が立てやすくなります。比較の軸をまとめました。",
         *RIKA, L)),
    ("kyotsu/rika/index.html", "r547-kyotsu-rika-sentaku",
     sec("r547-kyotsu-rika-sentaku", "共通テスト理科の対策の前に、理科選択そのものの決め方も押さえる",
         "共通テストの理科対策は、どの科目を選択するかで準備の進め方が変わります。物理・化学・生物・地学の決め方と比較の軸を整理しました。",
         *RIKA, L2)),
    ("study-guides/suisen-itsukara/index.html", "r547-itsukara-chosa",
     sec("r547-itsukara-chosa", "推薦入試の準備を始めるなら、調査書で何が見られるかも早めに知っておく",
         "学校推薦型選抜の準備時期を考えるときは、調査書に成績・出欠・特別活動がどう記載され、推薦入試にどう影響するかもあわせて確認しておくと計画が立てやすくなります。",
         *CHOSA, L)),
    ("study-guides/suisen-shorui-kakikata/index.html", "r547-shorui-chosa",
     sec("r547-shorui-chosa", "推薦の書類を書く前に、調査書側で見られる項目も確認しておく",
         "志望理由書などの出願書類の書き方とあわせて、学校から提出される調査書で何が見られるかを知っておくと、書類全体の整合が取りやすくなります。記載項目と影響をまとめました。",
         *CHOSA, L2)),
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
