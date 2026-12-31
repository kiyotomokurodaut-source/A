#!/usr/bin/env python3
"""r599 link wiring. Idempotent."""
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
    "miyagi-jigyo": ("/specialty/miyagi-daigaku-jigyo-koso/", "宮城大学 事業構想学群の入試対策｜優先科目と計画｜黒田塾", "宮城大学事業構想学群の優先科目と学習計画の立て方を確認する"),
    "musashino-hogaku": ("/specialty/musashino-daigaku-hogaku/", "武蔵野大学 法学部の入試対策｜優先科目と計画｜黒田塾", "武蔵野大学法学部の優先科目と学習計画の立て方を確認する"),
    "nara-ika-igaku": ("/specialty/nara-kenritsu-ika-igakubu/", "奈良県立医科大学 医学部の入試対策｜優先科目と計画｜黒田塾", "奈良県立医科大学医学部の優先科目と学習計画の立て方を確認する"),
    "oita-kango": ("/specialty/oita-kango-kango/", "大分県立看護科学大学 看護学部の入試対策｜優先科目と計画｜黒田塾", "大分県立看護科学大学看護学部の優先科目と学習計画の立て方を確認する"),
    "okayama-rika-rigaku": ("/specialty/okayama-rika-rigakubu/", "岡山理科大学 理学部の入試対策｜優先科目と計画｜黒田塾", "岡山理科大学理学部の優先科目と学習計画の立て方を確認する"),
    "okinawa-kokusai-bunka": ("/specialty/okinawa-kokusai-sogo-bunka/", "沖縄国際大学 総合文化学部の入試対策｜優先科目と計画｜黒田塾", "沖縄国際大学総合文化学部の優先科目と学習計画の立て方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_RIKO = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお専門理科は指導対象外のため、英語・数学を中心に、学校・予備校と分担する前提で計画します。"
SOURCES = {
    "miyagi-jigyo": [
        ("specialty/tottori-kankyo-keiei/index.html", "経営・事業構想系の対策とあわせて、宮城大学事業構想学群の対策も確認しておく", BODY),
        ("specialty/miyagi-kyoiku-kyoiku/index.html", "宮城県の大学対策とあわせて、宮城大学事業構想学群の対策も確認しておく", BODY),
    ],
    "musashino-hogaku": [
        ("specialty/asia-daigaku-hogaku/index.html", "法学部の対策とあわせて、武蔵野大学法学部の対策も確認しておく", BODY),
        ("specialty/hokkaigakuen-hogaku/index.html", "法学部の対策とあわせて、武蔵野大学法学部の対策も確認しておく", BODY),
    ],
    "nara-ika-igaku": [
        ("specialty/igakubu-eigo/index.html", "医学部の英語対策とあわせて、奈良県立医科大学医学部の対策も確認しておく", BODY_RIKO),
        ("specialty/igakubu-sugaku/index.html", "医学部の数学対策とあわせて、奈良県立医科大学医学部の対策も確認しておく", BODY_RIKO),
    ],
    "oita-kango": [
        ("specialty/chiba-kango/index.html", "看護系の対策とあわせて、大分県立看護科学大学看護学部の対策も確認しておく", BODY_RIKO),
        ("specialty/keio-kango/index.html", "看護学部の対策とあわせて、大分県立看護科学大学看護学部の対策も確認しておく", BODY_RIKO),
    ],
    "okayama-rika-rigaku": [
        ("specialty/tokyo-kagaku/index.html", "理工系大学の対策とあわせて、岡山理科大学理学部の対策も確認しておく", BODY_RIKO),
        ("specialty/sugaku/index.html", "数学の対策とあわせて、岡山理科大学理学部の対策も確認しておく", BODY_RIKO),
    ],
    "okinawa-kokusai-bunka": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、沖縄国際大学総合文化学部の対策も確認しておく", BODY),
        ("specialty/ryukyu-daigaku-jinbun-shakai/index.html", "沖縄の大学対策とあわせて、沖縄国際大学総合文化学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r599-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
