#!/usr/bin/env python3
"""r605 link wiring. Idempotent."""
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
    "kumamoto-bungaku": ("/specialty/kumamoto-kenritsu-daigaku-bungaku/", "熊本県立大学 文学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "熊本県立大学文学部の傾向と優先科目・学習計画を確認する"),
    "kumamoto-sogokanri": ("/specialty/kumamoto-kenritsu-daigaku-sogokanri/", "熊本県立大学 総合管理学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "熊本県立大学総合管理学部の傾向と優先科目・学習計画を確認する"),
    "setsunan-hougaku": ("/specialty/setsunan-daigaku-hougaku/", "摂南大学 法学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "摂南大学法学部の傾向と優先科目・学習計画を確認する"),
    "takushoku-seikei": ("/specialty/takushoku-daigaku-seikei/", "拓殖大学 政経学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "拓殖大学政経学部の傾向と優先科目・学習計画を確認する"),
    "miyazaki-jinbun": ("/specialty/miyazaki-koritsu-daigaku-jinbun/", "宮崎公立大学 人文学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "宮崎公立大学人文学部の傾向と優先科目・学習計画を確認する"),
    "otemon-shakai": ("/specialty/otemon-gakuin-daigaku-shakai/", "追手門学院大学 社会学部の入試対策｜傾向・過去問・勉強法｜黒田塾", "追手門学院大学社会学部の傾向と優先科目・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "kumamoto-bungaku": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、熊本県立大学文学部の対策も確認しておく", BODY),
        ("specialty/tohoku-gakuin-bungaku/index.html", "文学部の対策とあわせて、熊本県立大学文学部の対策も確認しておく", BODY),
    ],
    "kumamoto-sogokanri": [
        ("specialty/shakai/index.html", "社会の対策とあわせて、熊本県立大学総合管理学部の対策も確認しておく", BODY),
        ("specialty/tohoku-gakuin-keizai/index.html", "経済学部の対策とあわせて、熊本県立大学総合管理学部の対策も確認しておく", BODY),
    ],
    "setsunan-hougaku": [
        ("specialty/asia-daigaku-hogaku/index.html", "法学部の対策とあわせて、摂南大学法学部の対策も確認しておく", BODY),
        ("specialty/tohoku-gakuin-hougaku/index.html", "法学部の対策とあわせて、摂南大学法学部の対策も確認しておく", BODY),
    ],
    "takushoku-seikei": [
        ("specialty/doshisha-keizai/index.html", "経済学部の対策とあわせて、拓殖大学政経学部の対策も確認しておく", BODY),
        ("specialty/nanzan-keizai/index.html", "経済学部の対策とあわせて、拓殖大学政経学部の対策も確認しておく", BODY),
    ],
    "miyazaki-jinbun": [
        ("specialty/hosei-kokusai-bunka/index.html", "国際系学部の対策とあわせて、宮崎公立大学人文学部の対策も確認しておく", BODY),
        ("specialty/asia-daigaku-kokusai-kankei/index.html", "国際関係の対策とあわせて、宮崎公立大学人文学部の対策も確認しておく", BODY),
    ],
    "otemon-shakai": [
        ("specialty/hokkaigakuen-hogaku/index.html", "法学部の対策とあわせて、追手門学院大学社会学部の対策も確認しておく", BODY),
        ("specialty/musashino-daigaku-hogaku/index.html", "法学部の対策とあわせて、追手門学院大学社会学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r605-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
