#!/usr/bin/env python3
"""r593 link wiring. Idempotent."""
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
    "jikoseiten": ("/study-guides/2027-kyotsu-jikoseiten-check-list/", "共通テスト自己採点ミスを防ぐチェックリスト｜2027年入試｜黒田塾", "共通テストの自己採点ミスを防ぐ確認項目を確認する"),
    "kokkouritsu-check": ("/study-guides/2027-kokkouritsu-shigan-shinkoku-check/", "国公立二次出願前の最終確認｜傾斜配点と足切り対策｜黒田塾", "国公立二次出願前の傾斜配点と足切りの確認項目を確認する"),
    "shiritsu-heigan": ("/study-guides/shiritsu-heigan-shibokou-jyunban/", "私立併願校の受験順と疲労管理｜連続受験で失点しない戦略｜黒田塾", "私立併願校の受験順と疲労管理の考え方を確認する"),
    "kwansei-sugaku": ("/specialty/kwansei-sugaku/", "関西学院大学の数学対策｜頻出単元と部分点の積み上げ方【2027年度】", "関西学院大学の数学の頻出単元と部分点の積み上げ方を確認する"),
    "kwansei-nihonshi": ("/specialty/kwansei-nihonshi/", "関西学院大学の日本史対策｜時代別出題傾向と論述・史料対策【2027年度】", "関西学院大学の日本史の時代別傾向と論述・史料対策を確認する"),
    "kwansei-sekaishi": ("/specialty/kwansei-sekaishi/", "関西学院大学の世界史対策｜地域別・タテヨコ整理と論述攻略【2027年度】", "関西学院大学の世界史の地域別・タテヨコ整理と論述対策を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "jikoseiten": [
        ("study-guides/kyotsu-self-scoring/index.html", "共通テストの自己採点とあわせて、自己採点ミスのチェックリストも確認しておく", BODY),
        ("study-guides/kyotsu-test-last-week/index.html", "共通テスト直前1週間の過ごし方とあわせて、自己採点ミスのチェックリストも確認しておく", BODY),
    ],
    "kokkouritsu-check": [
        ("specialty/kokkouritsu/index.html", "国公立大学の対策とあわせて、国公立二次出願前の最終確認も確認しておく", BODY),
        ("juku/kyotsu-after/index.html", "共通テスト後の動き方とあわせて、国公立二次出願前の最終確認も確認しておく", BODY),
    ],
    "shiritsu-heigan": [
        ("study-guides/heiganko-kimekata/index.html", "併願校の決め方とあわせて、私立併願校の受験順と疲労管理も確認しておく", BODY),
        ("heigan-senryaku/index.html", "併願戦略とあわせて、私立併願校の受験順と疲労管理も確認しておく", BODY),
    ],
    "kwansei-sugaku": [
        ("specialty/sugaku/index.html", "数学の科目対策とあわせて、関西学院大学の数学対策も確認しておく", BODY),
        ("specialty/doshisha-sugaku/index.html", "同志社大学の数学対策とあわせて、関西学院大学の数学対策も確認しておく", BODY),
    ],
    "kwansei-nihonshi": [
        ("specialty/shakai/index.html", "社会の科目対策とあわせて、関西学院大学の日本史対策も確認しておく", BODY),
        ("specialty/kankandoritsu-nihonshi/index.html", "関関同立の日本史対策とあわせて、関西学院大学の日本史対策も確認しておく", BODY),
    ],
    "kwansei-sekaishi": [
        ("study-guides/kyotsu-sekaishi/index.html", "共通テスト世界史の対策とあわせて、関西学院大学の世界史対策も確認しておく", BODY),
        ("specialty/kankandoritsu-sekaishi/index.html", "関関同立の世界史対策とあわせて、関西学院大学の世界史対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r593-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']

def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    for anchor in ANCHORS:
        if s.count(anchor) == 1:
            s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
            p.write_text(s, encoding="utf-8")
            print(f"{rel}: inserted {sec_id}")
            return 1
    raise AssertionError(f"{rel}: no unique anchor found")

if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
