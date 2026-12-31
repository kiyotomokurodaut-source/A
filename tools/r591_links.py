#!/usr/bin/env python3
"""r591 link wiring. Idempotent."""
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
    "showa": ("/specialty/showa-igaku-igakubu/", "昭和医科大学 医学部の入試対策｜英語・数学の得点設計｜黒田塾", "昭和医科大学医学部の英語・数学の得点設計を確認する"),
    "tokyo-ika": ("/specialty/tokyo-ika-igakubu/", "東京医科大学 医学部の入試対策｜英語・数学の得点設計｜黒田塾", "東京医科大学医学部の英語・数学の得点設計を確認する"),
    "jikei": ("/specialty/jikei-igaku-igakubu/", "東京慈恵会医科大学 医学部の入試対策｜英語・数学の得点設計｜黒田塾", "東京慈恵会医科大学医学部の英語・数学の得点設計を確認する"),
    "sangyo-ika": ("/specialty/sangyo-ika-igakubu/", "産業医科大学 医学部の入試対策｜英語・数学の得点設計｜黒田塾", "産業医科大学医学部の英語・数学の得点設計を確認する"),
    "jichi-ika": ("/specialty/jichi-ika-igakubu/", "自治医科大学 医学部の入試対策｜英語・数学の得点設計｜黒田塾", "自治医科大学医学部の英語・数学の得点設計を確認する"),
    "boei-ika": ("/specialty/boei-ika-igakubu/", "防衛医科大学 医学部の入試対策｜英語・数学の得点設計｜黒田塾", "防衛医科大学医学部の英語・数学の得点設計を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお、黒田塾の医学部対策では二次試験の理科は対象外で、英語・数学を中心に担当します。"
SOURCES = {
    "showa": [
        ("specialty/igakubu-shiritsu/index.html", "私立医学部の併願判断とあわせて、昭和医科大学医学部も確認しておく", BODY),
        ("specialty/igakubu-eigo/index.html", "医学部英語の仕上げとあわせて、昭和医科大学医学部も確認しておく", BODY),
    ],
    "tokyo-ika": [
        ("specialty/shiritsu-igakubu-matome/index.html", "私立医学部の対策まとめとあわせて、東京医科大学医学部も確認しておく", BODY),
        ("specialty/igakubu-sugaku/index.html", "医学部数学の対策とあわせて、東京医科大学医学部も確認しておく", BODY),
    ],
    "jikei": [
        ("specialty/igakubu-juku/index.html", "医学部受験の個別指導とあわせて、東京慈恵会医科大学医学部も確認しておく", BODY),
        ("study-guides/igakubu-eigo-sugaku-yusen-keikaku/index.html", "医学部の英語・数学優先計画とあわせて、東京慈恵会医科大学医学部も確認しておく", BODY),
    ],
    "sangyo-ika": [
        ("specialty/igakubu-kokkouritsu/index.html", "国公立医学部の配点データとあわせて、産業医科大学医学部も確認しておく", BODY),
        ("online-juku/igakubu/index.html", "医学部のオンライン個別指導とあわせて、産業医科大学医学部も確認しておく", BODY),
    ],
    "jichi-ika": [
        ("specialty/igakubu-kokkouritsu/index.html", "国公立医学部の配点データとあわせて、自治医科大学医学部も確認しておく", BODY),
        ("heigan-senryaku/igakubu/index.html", "医学部の併願戦略とあわせて、自治医科大学医学部も確認しておく", BODY),
    ],
    "boei-ika": [
        ("specialty/igakubu-buntan/index.html", "医学部受験の分担の判断とあわせて、防衛医科大学医学部も確認しておく", BODY),
        ("online-juku/igakubu/index.html", "医学部のオンライン個別指導とあわせて、防衛医科大学医学部も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r591-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
