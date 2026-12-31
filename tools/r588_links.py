#!/usr/bin/env python3
"""r588: 被リンク2件帯6件（/specialty/学部ページ6件）への文脈リンク補完。冪等。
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
    "mukogawa-keiei": ("/specialty/mukogawa-joshi-daigaku-keiei/", "武庫川女子大学経営学部対策｜傾向・過去問・勉強法", "経営学部の傾向と、過去問を使った勉強法を確認する"),
    "nara-bungaku": ("/specialty/nara-daigaku-bungaku/", "奈良大学文学部対策｜傾向・過去問・勉強法", "文学部の傾向と、国語・英語の勉強法を確認する"),
    "reitaku-gaikokugo": ("/specialty/reitaku-daigaku-gaikokugo/", "麗澤大学外国語学部対策｜傾向・過去問・勉強法", "外国語学部の傾向と、英語を軸にした勉強法を確認する"),
    "sagami-gakugei": ("/specialty/sagami-joshi-daigaku-gakugei/", "相模女子大学学芸学部対策｜傾向・過去問・勉強法", "学芸学部の傾向と、過去問を使った勉強法を確認する"),
    "sagami-ningen": ("/specialty/sagami-joshi-daigaku-ningen-shakai/", "相模女子大学人間社会学部対策｜傾向・過去問・勉強法", "人間社会学部の傾向と、社会科を軸にした勉強法を確認する"),
    "seisen-bungaku": ("/specialty/seisen-joshi-daigaku-bungaku/", "清泉女子大学文学部対策｜傾向・過去問・勉強法", "文学部の傾向と、国語・英語の勉強法を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "mukogawa-keiei": [
        ("specialty/kyushu-sangyo-shogaku/index.html", "九州産業大学商学部の対策とあわせて、武庫川女子大学経営学部の対策も確認しておく", BODY),
        ("specialty/mukogawa-joshi-daigaku-bungaku/index.html", "武庫川女子大学文学部の対策とあわせて、武庫川女子大学経営学部の対策も確認しておく", BODY),
    ],
    "nara-bungaku": [
        ("specialty/nara-joshi-daigaku-bungaku/index.html", "奈良女子大学文学部の対策とあわせて、奈良大学文学部の対策も確認しておく", BODY),
        ("specialty/kokugo/index.html", "国語の対策とあわせて、奈良大学文学部の対策も確認しておく", BODY),
    ],
    "reitaku-gaikokugo": [
        ("specialty/reitaku-daigaku-kokusai/index.html", "麗澤大学国際学部の対策とあわせて、麗澤大学外国語学部の対策も確認しておく", BODY),
        ("specialty/eigo/index.html", "英語の対策とあわせて、麗澤大学外国語学部の対策も確認しておく", BODY),
    ],
    "sagami-gakugei": [
        ("specialty/sagami-joshi-daigaku-ningen-shakai/index.html", "相模女子大学人間社会学部の対策とあわせて、相模女子大学学芸学部の対策も確認しておく", BODY),
        ("specialty/joshi/index.html", "女子大学を志望する方は、相模女子大学学芸学部の対策も確認しておく", BODY),
    ],
    "sagami-ningen": [
        ("specialty/sagami-joshi-daigaku-gakugei/index.html", "相模女子大学学芸学部の対策とあわせて、相模女子大学人間社会学部の対策も確認しておく", BODY),
        ("specialty/shakai/index.html", "社会科の対策とあわせて、相模女子大学人間社会学部の対策も確認しておく", BODY),
    ],
    "seisen-bungaku": [
        ("specialty/nihon-joshi-bungaku/index.html", "日本女子大学文学部の対策とあわせて、清泉女子大学文学部の対策も確認しておく", BODY),
        ("specialty/tsuda/index.html", "津田塾大学の対策とあわせて、清泉女子大学文学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r588-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
