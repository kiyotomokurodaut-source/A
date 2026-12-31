#!/usr/bin/env python3
"""r611 link wiring. Idempotent."""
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
    "keisen-jinbun": ("/specialty/keisen-jogakuen-jinbun/", "恵泉女学園大学 人文学部対策｜受験戦略と塾選び｜黒田塾", "恵泉女学園大学人文学部の傾向と優先範囲・学習計画を確認する"),
    "keisen-ningen": ("/specialty/keisen-jogakuen-ningen-shakai/", "恵泉女学園大学 人間社会学部対策｜受験戦略と塾選び｜黒田塾", "恵泉女学園大学人間社会学部の傾向と優先範囲・学習計画を確認する"),
    "kogakuin-joho": ("/specialty/kogakuin-joho/", "工学院大学 情報学部対策｜受験戦略と塾選び｜黒田塾", "工学院大学情報学部の傾向と優先範囲・学習計画を確認する"),
    "kogakuin-kenchiku": ("/specialty/kogakuin-kenchiku/", "工学院大学 建築学部対策｜受験戦略と塾選び｜黒田塾", "工学院大学建築学部の傾向と優先範囲・学習計画を確認する"),
    "shibaura-designko": ("/specialty/shibaura-kogyo-designko/", "芝浦工業大学 デザイン工学部対策｜受験戦略と塾選び｜黒田塾", "芝浦工業大学デザイン工学部の傾向と優先範囲・学習計画を確認する"),
    "shibaura-systemriko": ("/specialty/shibaura-kogyo-systemriko/", "芝浦工業大学 システム理工学部対策｜受験戦略と塾選び｜黒田塾", "芝浦工業大学システム理工学部の傾向と優先範囲・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "keisen-jinbun": [
        ("specialty/jissen-joshi-bungaku/index.html", "実践女子大学の文学部対策とあわせて、恵泉女学園大学の人文学部対策も確認しておく", BODY),
        ("specialty/showa-joshi-ningen-bunka/index.html", "昭和女子大学の人間文化学部対策とあわせて、恵泉女学園大学の人文学部対策も確認しておく", BODY),
    ],
    "keisen-ningen": [
        ("specialty/nihon-joshi-ningen-shakai/index.html", "日本女子大学の人間社会学部対策とあわせて、恵泉女学園大学の人間社会学部対策も確認しておく", BODY),
        ("specialty/kyoritsu-joshi-bungei/index.html", "共立女子大学の文芸学部対策とあわせて、恵泉女学園大学の人間社会学部対策も確認しておく", BODY),
    ],
    "kogakuin-joho": [
        ("specialty/kyushu-kogyo-daigaku-joho-ko/index.html", "九州工業大学の情報工学部対策とあわせて、工学院大学の情報学部対策も確認しておく", BODY),
        ("specialty/fukuoka-kogyo-johoko/index.html", "福岡工業大学の情報工学部対策とあわせて、工学院大学の情報学部対策も確認しておく", BODY),
    ],
    "kogakuin-kenchiku": [
        ("specialty/chiba-kogyo-kogakubu/index.html", "千葉工業大学の工学部対策とあわせて、工学院大学の建築学部対策も確認しておく", BODY),
        ("specialty/tokyo-toritsu-system-design/index.html", "東京都立大学のシステムデザイン学部対策とあわせて、工学院大学の建築学部対策も確認しておく", BODY),
    ],
    "shibaura-designko": [
        ("specialty/tokyo-denki-systemdesign/index.html", "東京電機大学のシステムデザイン工学部対策とあわせて、芝浦工業大学のデザイン工学部対策も確認しておく", BODY),
        ("specialty/hosei-design-ko/index.html", "法政大学のデザイン工学部対策とあわせて、芝浦工業大学のデザイン工学部対策も確認しておく", BODY),
    ],
    "shibaura-systemriko": [
        ("specialty/kansai-system-riko/index.html", "関西大学のシステム理工学部対策とあわせて、芝浦工業大学のシステム理工学部対策も確認しておく", BODY),
        ("specialty/wakayama-daigaku-system-ko/index.html", "和歌山大学のシステム工学部対策とあわせて、芝浦工業大学のシステム理工学部対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r611-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">', '<section id="questions">']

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
