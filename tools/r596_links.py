#!/usr/bin/env python3
"""r596 link wiring. Idempotent."""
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
    "tokyo-keizai": ("/specialty/tokyo-keizai-keizai/", "東京経済大学 経済学部の入試対策｜優先科目と計画｜黒田塾", "東京経済大学経済学部の優先科目と学習計画の立て方を確認する"),
    "kyoto-tachibana-eigo": ("/specialty/kyoto-tachibana-kokusai-eigo/", "京都橘大学 国際英語学部の入試対策｜優先科目と計画｜黒田塾", "京都橘大学国際英語学部の優先科目と学習計画の立て方を確認する"),
    "obirin-la": ("/specialty/obirin-liberal-arts/", "桜美林大学 リベラルアーツ学群の入試対策｜優先科目と計画｜黒田塾", "桜美林大学リベラルアーツ学群の優先科目と学習計画の立て方を確認する"),
    "tamagawa-kyoiku": ("/specialty/tamagawa-kyoiku/", "玉川大学 教育学部の入試対策｜優先科目と計画｜黒田塾", "玉川大学教育学部の優先科目と学習計画の立て方を確認する"),
    "shirayuri-bungaku": ("/specialty/shirayuri-bungaku/", "白百合女子大学 文学部の入試対策｜優先科目と計画｜黒田塾", "白百合女子大学文学部の優先科目と学習計画の立て方を確認する"),
    "apu-keiei": ("/specialty/apu-ritsumeikan-kokusai-keiei/", "立命館アジア太平洋大学 国際経営学部の入試対策｜優先科目と計画｜黒田塾", "立命館アジア太平洋大学国際経営学部の優先科目と学習計画の立て方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "tokyo-keizai": [
        ("specialty/doshisha-keizai/index.html", "経済学部の対策とあわせて、東京経済大学経済学部の対策も確認しておく", BODY),
        ("specialty/shakai/index.html", "社会科の対策とあわせて、東京経済大学経済学部の対策も確認しておく", BODY),
    ],
    "kyoto-tachibana-eigo": [
        ("specialty/eigo/index.html", "英語の対策とあわせて、京都橘大学国際英語学部の対策も確認しておく", BODY),
        ("specialty/tokyo-gaigo/index.html", "外国語学部の対策とあわせて、京都橘大学国際英語学部の対策も確認しておく", BODY),
    ],
    "obirin-la": [
        ("specialty/icu-kokusai-kirisutokyo-kyoyo/index.html", "リベラルアーツの学びとあわせて、桜美林大学リベラルアーツ学群の対策も確認しておく", BODY),
        ("specialty/sophia/index.html", "国際教養の対策とあわせて、桜美林大学リベラルアーツ学群の対策も確認しておく", BODY),
    ],
    "tamagawa-kyoiku": [
        ("specialty/bunkyo-daigaku-kyoiku/index.html", "教育学部の対策とあわせて、玉川大学教育学部の対策も確認しておく", BODY),
        ("specialty/waseda-kyoiku/index.html", "教育学部の対策とあわせて、玉川大学教育学部の対策も確認しておく", BODY),
    ],
    "shirayuri-bungaku": [
        ("specialty/joshi/index.html", "女子大学の対策とあわせて、白百合女子大学文学部の対策も確認しておく", BODY),
        ("specialty/kokugo/index.html", "国語の対策とあわせて、白百合女子大学文学部の対策も確認しておく", BODY),
    ],
    "apu-keiei": [
        ("specialty/ritsumeikan/index.html", "立命館大学の対策とあわせて、立命館アジア太平洋大学国際経営学部の対策も確認しておく", BODY),
        ("specialty/bunkyo-daigaku-kokusai/index.html", "国際学部の対策とあわせて、立命館アジア太平洋大学国際経営学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r596-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
