#!/usr/bin/env python3
"""r601 link wiring. Idempotent."""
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
    "aichi-bungaku": ("/specialty/aichi-daigaku-bungaku/", "愛知大学 文学部の入試対策｜優先科目と計画｜黒田塾", "愛知大学文学部の優先科目と学習計画の立て方を確認する"),
    "aichi-hogaku": ("/specialty/aichi-daigaku-hougaku/", "愛知大学 法学部の入試対策｜優先科目と計画｜黒田塾", "愛知大学法学部の優先科目と学習計画の立て方を確認する"),
    "aichi-keizai": ("/specialty/aichi-daigaku-keizai/", "愛知大学 経済学部の入試対策｜優先科目と計画｜黒田塾", "愛知大学経済学部の優先科目と学習計画の立て方を確認する"),
    "gakuin-bungaku": ("/specialty/aichi-gakuin-bungaku/", "愛知学院大学 文学部の入試対策｜優先科目と計画｜黒田塾", "愛知学院大学文学部の優先科目と学習計画の立て方を確認する"),
    "gakuin-hogaku": ("/specialty/aichi-gakuin-hougaku/", "愛知学院大学 法学部の入試対策｜優先科目と計画｜黒田塾", "愛知学院大学法学部の優先科目と学習計画の立て方を確認する"),
    "gakuin-shinshin": ("/specialty/aichi-gakuin-shinshin-kagaku/", "愛知学院大学 心身科学部の入試対策｜優先科目と計画｜黒田塾", "愛知学院大学心身科学部の優先科目と学習計画の立て方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "aichi-bungaku": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、愛知大学文学部の対策も確認しておく", BODY),
        ("specialty/nanzan-bungaku/index.html", "文学部の対策とあわせて、愛知大学文学部の対策も確認しておく", BODY),
    ],
    "aichi-hogaku": [
        ("specialty/shakai/index.html", "社会の対策とあわせて、愛知大学法学部の対策も確認しておく", BODY),
        ("specialty/nanzan-hogaku/index.html", "法学部の対策とあわせて、愛知大学法学部の対策も確認しておく", BODY),
    ],
    "aichi-keizai": [
        ("specialty/doshisha-keizai/index.html", "経済学部の対策とあわせて、愛知大学経済学部の対策も確認しておく", BODY),
        ("specialty/nanzan-keizai/index.html", "経済学部の対策とあわせて、愛知大学経済学部の対策も確認しておく", BODY),
    ],
    "gakuin-bungaku": [
        ("specialty/mukogawa-joshi-daigaku-bungaku/index.html", "文学部の対策とあわせて、愛知学院大学文学部の対策も確認しておく", BODY),
        ("specialty/eigo/index.html", "英語の対策とあわせて、愛知学院大学文学部の対策も確認しておく", BODY),
    ],
    "gakuin-hogaku": [
        ("specialty/asia-daigaku-hogaku/index.html", "法学部の対策とあわせて、愛知学院大学法学部の対策も確認しておく", BODY),
        ("specialty/hokkaigakuen-hogaku/index.html", "法学部の対策とあわせて、愛知学院大学法学部の対策も確認しておく", BODY),
    ],
    "gakuin-shinshin": [
        ("specialty/nanzan-shinri/index.html", "心理系学部の対策とあわせて、愛知学院大学心身科学部の対策も確認しておく", BODY),
        ("specialty/otemon-gakuin-daigaku-shinri/index.html", "心理学部の対策とあわせて、愛知学院大学心身科学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r601-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
