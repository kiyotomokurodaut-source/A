#!/usr/bin/env python3
"""r604 link wiring. Idempotent."""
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
    "hiroshima-shudo-hougaku": ("/specialty/hiroshima-shudo-hougaku/", "広島修道大学 法学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "広島修道大学法学部の傾向と優先科目・学習計画を確認する"),
    "hiroshima-shudo-jinbun": ("/specialty/hiroshima-shudo-jinbun/", "広島修道大学 人文学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "広島修道大学人文学部の傾向と優先科目・学習計画を確認する"),
    "hiroshima-shudo-keizai": ("/specialty/hiroshima-shudo-keizai-kagaku/", "広島修道大学 経済科学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "広島修道大学経済科学部の傾向と優先科目・学習計画を確認する"),
    "matsuyama-hougaku": ("/specialty/matsuyama-hougaku/", "松山大学 法学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "松山大学法学部の傾向と優先科目・学習計画を確認する"),
    "matsuyama-keiei": ("/specialty/matsuyama-keiei/", "松山大学 経営学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "松山大学経営学部の傾向と優先科目・学習計画を確認する"),
    "matsuyama-keizai": ("/specialty/matsuyama-keizai/", "松山大学 経済学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "松山大学経済学部の傾向と優先科目・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "hiroshima-shudo-hougaku": [
        ("specialty/asia-daigaku-hogaku/index.html", "法学部の対策とあわせて、広島修道大学法学部の対策も確認しておく", BODY),
        ("specialty/tohoku-gakuin-hougaku/index.html", "法学部の対策とあわせて、広島修道大学法学部の対策も確認しておく", BODY),
    ],
    "hiroshima-shudo-jinbun": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、広島修道大学人文学部の対策も確認しておく", BODY),
        ("specialty/tohoku-gakuin-bungaku/index.html", "文学部の対策とあわせて、広島修道大学人文学部の対策も確認しておく", BODY),
    ],
    "hiroshima-shudo-keizai": [
        ("specialty/kurume-keizai/index.html", "経済学部の対策とあわせて、広島修道大学経済科学部の対策も確認しておく", BODY),
        ("specialty/setsunan-daigaku-keizai/index.html", "経済学部の対策とあわせて、広島修道大学経済科学部の対策も確認しておく", BODY),
    ],
    "matsuyama-hougaku": [
        ("specialty/hokkaigakuen-hogaku/index.html", "法学部の対策とあわせて、松山大学法学部の対策も確認しておく", BODY),
        ("specialty/musashino-daigaku-hogaku/index.html", "法学部の対策とあわせて、松山大学法学部の対策も確認しておく", BODY),
    ],
    "matsuyama-keiei": [
        ("specialty/shakai/index.html", "社会の対策とあわせて、松山大学経営学部の対策も確認しておく", BODY),
        ("specialty/doshisha-keizai/index.html", "経済学部の対策とあわせて、松山大学経営学部の対策も確認しておく", BODY),
    ],
    "matsuyama-keizai": [
        ("specialty/nanzan-keizai/index.html", "経済学部の対策とあわせて、松山大学経済学部の対策も確認しておく", BODY),
        ("specialty/tohoku-gakuin-keizai/index.html", "経済学部の対策とあわせて、松山大学経済学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r604-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
