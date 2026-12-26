#!/usr/bin/env python3
"""r529: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第10ラウンド（r494・r499・r506・r510・r516・r519・r522・r525・r527の続き）。冪等。
全数再計測（3,001ページ、リンク元ページ数で集計）では、5〜7件帯はすべて過去ラウンドの
補完対象か対象外（/404.html・/business/ai-training/）だったため、最弱の対象可能帯は8件帯。
その中から過去ラウンド未対象で、強い関連ページから自然に配線できる6件を選定した：
chuko/kou3-todai、chuko/kou2-sokei、daigaku-juken/soten-gyakusan、eiken-riyou/kansai、
kakomon-taisaku/niji、moshi-katsuyou/kyotsu-moshi（いずれも8件→10件）。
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
K3TODAI = ("/chuko/kou3-todai/", "中高一貫校の高3で東大を受ける", "残り1年の優先順位")
K2SOKEI = ("/chuko/kou2-sokei/", "中高一貫校の高2で早慶対策", "学部別配点と過去問の進め方")
SOTEN = ("/daigaku-juken/soten-gyakusan/", "必要な素点から逆算する科目配分", "配点の読み方と目標の置き方")
EIKANSAI = ("/eiken-riyou/kansai/", "関西大学の英検利用入試", "方式と必要級の確認")
NIJI = ("/kakomon-taisaku/niji/", "二次試験の過去問", "記述答案と時間配分の練習")
KMOSHI = ("/moshi-katsuyou/kyotsu-moshi/", "共通テスト模試の使い方", "得点率と時間配分の決め方")

SECTIONS = [
    ("specialty/todai/index.html", "r529-todai-kou3todai",
     sec("r529-todai-kou3todai", "中高一貫校の高3は、残り1年の優先順位の決め方が大切です",
         "東大を目指す中高一貫校の高3は、学校の進度が速い分、残り1年で何を優先するかの設計が結果を左右します。優先順位の決め方を整理しました。",
         *K3TODAI, L)),
    ("chuko/kou3-march/index.html", "r529-kou3march-kou3todai",
     sec("r529-kou3march-kou3todai", "東大を狙う中高一貫の高3は、優先順位の置き方が変わります",
         "MARCHを視野に入れる進め方と並行して、東大を本命に置く場合は、残り1年の優先順位の決め方が異なります。本命に合わせた設計の考え方を確認しておきましょう。",
         *K3TODAI, L2)),
    ("specialty/sokei/index.html", "r529-sokei-kou2sokei",
     sec("r529-sokei-kou2sokei", "中高一貫校の高2は、学部別の配点を見て早慶対策を始める",
         "早慶を目指す中高一貫校の高2は、進度の早さを生かし、学部別の配点を確認したうえで過去問へ進む順序が大切です。高2からの進め方を整理しました。",
         *K2SOKEI, L)),
    ("chuko/kou2-march/index.html", "r529-kou2march-kou2sokei",
     sec("r529-kou2march-kou2sokei", "早慶を本命に置く中高一貫の高2は、配点の確認が先です",
         "MARCH対策と並行して早慶を本命に考える場合は、学部ごとの配点の違いを早めに押さえ、過去問に入る時期を逆算することが大切です。進め方を確認しておきましょう。",
         *K2SOKEI, L2)),
    ("kyotsu/index.html", "r529-kyotsu-soten",
     sec("r529-kyotsu-soten", "目標点は、必要な素点から逆算して科目ごとに置く",
         "共通テストの目標は、合計点だけでなく、配点を読んで科目ごとに必要な素点を逆算しておくと、日々の学習の優先順位が付けやすくなります。逆算の考え方を整理しました。",
         *SOTEN, L)),
    ("heigan-senryaku/index.html", "r529-heigan-soten",
     sec("r529-heigan-soten", "併願校ごとに、必要な素点からの逆算もしておく",
         "併願戦略を立てる際は、各校の配点をもとに科目ごとの目標を逆算しておくと、第一志望と併願校の学習配分のバランスが取りやすくなります。配分の決め方をまとめました。",
         *SOTEN, L2)),
    ("specialty/kansai/index.html", "r529-kansai-eikansai",
     sec("r529-kansai-eikansai", "関西大学は、英検利用入試の方式も確認を",
         "関西大学を目指す場合は、英語の対策とあわせて、英検を利用できる方式があるかも確認しておくと、出願の選択肢が広がります。方式と必要級の確認方法を整理しました。",
         *EIKANSAI, L)),
    ("school/kansai-eigo/index.html", "r529-kansaieigo-eikansai",
     sec("r529-kansaieigo-eikansai", "関西大学の英語は、英検利用の可否もあわせて確認を",
         "関西大学の英語対策を進める際は、英検の級を利用できる入試方式があるかどうかも、募集要項で早めに確認しておくことが大切です。確認のポイントをまとめました。",
         *EIKANSAI, L2)),
    ("kakomon-db/index.html", "r529-kakomondb-niji",
     sec("r529-kakomondb-niji", "二次試験の過去問は、解いたあとの書き直しまでが練習です",
         "過去問データベースで年度を選んだら、二次試験では記述答案を時間内に書き、添削と書き直しまで行う進め方が力になります。練習の回し方を整理しました。",
         *NIJI, L)),
    ("study-guides/nijishiken-final-stage/index.html", "r529-finalstage-niji",
     sec("r529-finalstage-niji", "仕上げ期こそ、二次試験の過去問の解き直し方を見直す",
         "二次試験の仕上げ期は、新しい問題を増やすよりも、解いた過去問の答案を書き直して完成度を上げる進め方が効きます。記述答案と時間配分の練習方法を確認しておきましょう。",
         *NIJI, L2)),
    ("kyotsu/index.html", "r529-kyotsu-kmoshi",
     sec("r529-kyotsu-kmoshi", "共通テスト模試は、得点率と時間配分を本番仕様で使う",
         "共通テスト対策では、模試を目標得点率と時間配分の確認に使うことで、本番に向けた調整がしやすくなります。模試の使い方を整理しました。",
         *KMOSHI, L)),
    ("moshi/index.html", "r529-moshi-kmoshi",
     sec("r529-moshi-kmoshi", "共通テスト模試は、受け方を本番と同じにしておく",
         "模試の活用法の中でも、共通テスト模試は得点率の目標と時間配分を本番と同じ条件で試すことが大切です。使い方のポイントをまとめました。",
         *KMOSHI, L2)),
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
