#!/usr/bin/env python3
"""r589: 被リンク低帯2件（四国大文学・東北福祉大教育）への文脈リンク補完。冪等。
統合ツリー（publish-queue-20261230）で再計測し、各3件→5件を狙う。数値・実績の新規主張は入れない。"""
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
    "shikoku-bungaku": ("/specialty/shikoku-daigaku-bungaku/", "四国大学文学部対策｜傾向・過去問・勉強法", "文学部の傾向と、国語・英語の勉強法を確認する"),
    "tohoku-kyoiku": ("/specialty/tohoku-fukushi-kyoiku/", "東北福祉大学教育学部対策｜傾向・過去問・勉強法", "教育学部の傾向と、過去問を使った勉強法を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "shikoku-bungaku": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、四国大学文学部の対策も確認しておく", BODY),
        ("specialty/mukogawa-joshi-daigaku-bungaku/index.html", "武庫川女子大学文学部の対策とあわせて、四国大学文学部の対策も確認しておく", BODY),
    ],
    "tohoku-kyoiku": [
        ("specialty/aichi-kenritsu-daigaku-kyoiku-fukushi/index.html", "愛知県立大学教育福祉学部の対策とあわせて、東北福祉大学教育学部の対策も確認しておく", BODY),
        ("specialty/bunkyo-daigaku-kyoiku/index.html", "文教大学教育学部の対策とあわせて、東北福祉大学教育学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r589-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
