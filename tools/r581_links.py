#!/usr/bin/env python3
"""r581: 被リンク2件帯6件（/juku/系3件・/online-juku/系2件・/tools/系1件）への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。"""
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
TARGETS = {
    "nashi": ("/juku/juku-nashi-vs-online-juku/", "塾なし独学の限界とオンライン塾への切り替え基準", "独学で限界を感じるサインと、オンライン塾へ切り替える判断基準を確認する"),
    "toiawase": ("/juku/juku-toiawase-kowai/", "塾への問い合わせが怖い人へ｜LINEで安心して聞くコツ", "電話が苦手でも、LINEで無理なく相談を始める進め方を確認する"),
    "nagara": ("/juku/online-juku-nagara-boushi/", "オンライン塾の「ながら聴き」を防ぐ3つの仕組み", "オンライン授業がサボり・ながら聴きにならないための仕組みを確認する"),
    "saijuken": ("/online-juku/saijuken-shakaijin-plan/", "社会人の大学再受験の勉強法｜仕事と両立する時間術", "働きながら再受験を目指す場合の学習計画と時間の使い方を確認する"),
    "tsushin": ("/online-juku/tsushin-koukou-kokuritsu/", "通信制高校から東大・国公立大学を目指す学習戦略", "通信制高校から国公立大学を目指す場合の学習計画と課題対策を確認する"),
    "planner": ("/tools/kyotsu-jikan-planner/", "共通テスト時間配分プランナー｜科目別の大問目安一覧", "科目ごとの大問別の時間目安を一覧で確認し、本番の配分を決める"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "nashi": [
        ("juku/juku-nashi/index.html", "塾なしで進める場合も、独学の限界とオンライン塾への切り替え基準を知っておく", BODY),
        ("study-guides/kobetsu-vs-shudan/index.html", "個別指導と集団塾の違いとあわせて、塾なし独学からオンライン塾へ切り替える基準も確認しておく", BODY),
    ],
    "toiawase": [
        ("contact/index.html", "問い合わせへの不安が強い方は、LINEで安心して聞くコツもあわせて確認を", BODY),
        ("juku/kanyu-shitsukokunai-juku/index.html", "勧誘が心配な方は、問い合わせが怖い人向けの安心相談術も確認しておく", BODY),
    ],
    "nagara": [
        ("online-juku/jishushitsu-shuchu/index.html", "自習の集中を保つ工夫とあわせて、オンライン塾の「ながら聴き」を防ぐ仕組みも確認しておく", BODY),
        ("online-juku/eizo-jugyo-nobinai/index.html", "映像授業で伸びない原因とあわせて、ながら聴きを防ぐ仕組みも確認しておく", BODY),
    ],
    "saijuken": [
        ("specialty/ronin/index.html", "浪人生活の進め方とあわせて、社会人の再受験の勉強法と時間術も確認しておく", BODY),
        ("online-juku/kamen-ronin/index.html", "仮面浪人の進め方とあわせて、社会人の再受験プランも確認しておく", BODY),
    ],
    "tsushin": [
        ("specialty/futoukou-tsushin/index.html", "不登校・通信制からの受験対策とあわせて、通信制高校から国公立大学を目指す学習戦略も確認しておく", BODY),
        ("online-juku/futoko-tsushin-daigaku/index.html", "不登校・通信制からの大学受験とあわせて、国公立大学を目指す学習計画も確認しておく", BODY),
    ],
    "planner": [
        ("study-guides/kyotsu-test-last-week/index.html", "直前1週間の過ごし方とあわせて、科目別の時間配分プランナーで本番の配分も決めておく", BODY),
        ("kyotsu/suugaku1a-jikan-haibun/index.html", "数学I・Aの時間配分とあわせて、全科目の時間配分プランナーも確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r581-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']
def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip"); return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    for anchor in ANCHORS:
        if s.count(anchor) == 1:
            s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
            p.write_text(s, encoding="utf-8")
            print(f"{rel}: inserted {sec_id}"); return 1
    raise AssertionError(f"{rel}: no unique anchor found counts={[s.count(a) for a in ANCHORS]}")
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
