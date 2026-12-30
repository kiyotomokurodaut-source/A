#!/usr/bin/env python3
"""r592 link wiring. Idempotent."""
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
    "sophia-bungaku": ("/specialty/sophia-bungaku/", "上智大学 文学部の入試対策｜英語・国語・小論文の磨き方｜黒田塾", "上智大学文学部の英語・国語・小論文の磨き方を確認する"),
    "sophia-hogaku": ("/specialty/sophia-hogaku/", "上智大学 法学部の入試対策｜英語・国語・社会の学習戦略｜黒田塾", "上智大学法学部の英語・国語・社会の学習戦略を確認する"),
    "sophia-keizai": ("/specialty/sophia-keizai/", "上智大学 経済学部の入試対策｜英語・数学と方式選び｜黒田塾", "上智大学経済学部の英語・数学と方式選びを確認する"),
    "tokyo-rika-keiei": ("/specialty/tokyo-rika-keiei/", "東京理科大学 経営学部の対策｜英語・数学のバランス戦略｜黒田塾", "東京理科大学経営学部の英語・数学のバランス戦略を確認する"),
    "tokyo-rika-kogakubu": ("/specialty/tokyo-rika-kogakubu/", "東京理科大学 工学部の入試対策｜数学と英語の得点設計｜黒田塾", "東京理科大学工学部の数学と英語の得点設計を確認する"),
    "tokyo-rika-rigakubu": ("/specialty/tokyo-rika-rigakubu/", "東京理科大学 理学部第一部の対策｜数学・英語の優先順位｜黒田塾", "東京理科大学理学部第一部の数学・英語の優先順位を確認する"),
}
BODY_SOPHIA = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_RIKA = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお、黒田塾の東京理科大学対策では専門理科は指導対象外で、英語・数学を中心に学校・予備校との分担を前提に担当します。"
SOURCES = {
    "sophia-bungaku": [
        ("specialty/sophia-shoronbun/index.html", "上智の小論文対策とあわせて、上智大学文学部も確認しておく", BODY_SOPHIA),
        ("specialty/kokugo/index.html", "国語の科目対策とあわせて、上智大学文学部も確認しておく", BODY_SOPHIA),
    ],
    "sophia-hogaku": [
        ("specialty/sophia-gaikokugo/index.html", "上智の外国語学部の対策とあわせて、上智大学法学部も確認しておく", BODY_SOPHIA),
        ("specialty/shakai/index.html", "社会の科目対策とあわせて、上智大学法学部も確認しておく", BODY_SOPHIA),
    ],
    "sophia-keizai": [
        ("specialty/sugaku/index.html", "数学の科目対策とあわせて、上智大学経済学部も確認しておく", BODY_SOPHIA),
        ("data/sophia-2027/index.html", "上智大学の入試データとあわせて、上智大学経済学部も確認しておく", BODY_SOPHIA),
    ],
    "tokyo-rika-keiei": [
        ("specialty/tokyo-rika-eigo/index.html", "東京理科大学の英語対策とあわせて、東京理科大学経営学部も確認しておく", BODY_RIKA),
        ("specialty/tokyo-rika-sugaku/index.html", "東京理科大学の数学対策とあわせて、東京理科大学経営学部も確認しておく", BODY_RIKA),
    ],
    "tokyo-rika-kogakubu": [
        ("specialty/sugaku/index.html", "数学の科目対策とあわせて、東京理科大学工学部も確認しておく", BODY_RIKA),
        ("specialty/tokyo-kagaku/index.html", "理工系大学の対策とあわせて、東京理科大学工学部も確認しておく", BODY_RIKA),
    ],
    "tokyo-rika-rigakubu": [
        ("specialty/eigo/index.html", "英語の科目対策とあわせて、東京理科大学理学部第一部も確認しておく", BODY_RIKA),
        ("specialty/tokyo-rika-suisen/index.html", "東京理科大学の推薦入試対策とあわせて、東京理科大学理学部第一部も確認しておく", BODY_RIKA),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r592-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
