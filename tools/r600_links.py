#!/usr/bin/env python3
"""r600 link wiring. Idempotent."""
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
    "wakayama-ika": ("/specialty/wakayama-kenritsu-ika-igakubu/", "和歌山県立医科大学 医学部の入試対策｜優先科目と計画｜黒田塾", "和歌山県立医科大学医学部の優先科目と学習計画の立て方を確認する"),
    "toyama-kenritsu-ko": ("/specialty/toyama-kenritsu-kogakubu/", "富山県立大学 工学部の入試対策｜優先科目と計画｜黒田塾", "富山県立大学工学部の優先科目と学習計画の立て方を確認する"),
    "tottori-kankyo-keiei": ("/specialty/tottori-kankyo-keiei/", "鳥取環境大学 経営学部の入試対策｜優先科目と計画｜黒田塾", "鳥取環境大学経営学部の優先科目と学習計画の立て方を確認する"),
    "rissho-hogaku": ("/specialty/rissho-hogaku/", "立正大学 法学部の入試対策｜優先科目と計画｜黒田塾", "立正大学法学部の優先科目と学習計画の立て方を確認する"),
    "osaka-kogyo-ko": ("/specialty/osaka-kogyo-kogakubu/", "大阪工業大学 工学部の入試対策｜優先科目と計画｜黒田塾", "大阪工業大学工学部の優先科目と学習計画の立て方を確認する"),
    "onomichi-keizai-joho": ("/specialty/onomichi-shiritsu-keizai-joho/", "尾道市立大学 経済情報学部の入試対策｜優先科目と計画｜黒田塾", "尾道市立大学経済情報学部の優先科目と学習計画の立て方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_RIKO = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお専門理科は指導対象外のため、英語・数学を中心に、学校・予備校と分担する前提で計画します。"
SOURCES = {
    "wakayama-ika": [
        ("specialty/igakubu-eigo/index.html", "医学部の英語対策とあわせて、和歌山県立医科大学医学部の対策も確認しておく", BODY_RIKO),
        ("specialty/igakubu-sugaku/index.html", "医学部の数学対策とあわせて、和歌山県立医科大学医学部の対策も確認しておく", BODY_RIKO),
    ],
    "toyama-kenritsu-ko": [
        ("specialty/tokyo-kagaku/index.html", "理工系大学の対策とあわせて、富山県立大学工学部の対策も確認しておく", BODY_RIKO),
        ("specialty/sugaku/index.html", "数学の対策とあわせて、富山県立大学工学部の対策も確認しておく", BODY_RIKO),
    ],
    "tottori-kankyo-keiei": [
        ("specialty/senshu-keiei/index.html", "経営学部の対策とあわせて、鳥取環境大学経営学部の対策も確認しておく", BODY),
        ("specialty/shakai/index.html", "社会の対策とあわせて、鳥取環境大学経営学部の対策も確認しておく", BODY),
    ],
    "rissho-hogaku": [
        ("specialty/musashino-daigaku-hogaku/index.html", "法学部の対策とあわせて、立正大学法学部の対策も確認しておく", BODY),
        ("specialty/asia-daigaku-hogaku/index.html", "法学部の対策とあわせて、立正大学法学部の対策も確認しておく", BODY),
    ],
    "osaka-kogyo-ko": [
        ("specialty/chiba-kogyo-kogakubu/index.html", "工学部の対策とあわせて、大阪工業大学工学部の対策も確認しておく", BODY_RIKO),
        ("specialty/tokyo-kagaku/index.html", "理工系大学の対策とあわせて、大阪工業大学工学部の対策も確認しておく", BODY_RIKO),
    ],
    "onomichi-keizai-joho": [
        ("specialty/doshisha-keizai/index.html", "経済学部の対策とあわせて、尾道市立大学経済情報学部の対策も確認しておく", BODY),
        ("specialty/hiroshima/index.html", "広島県の大学対策とあわせて、尾道市立大学経済情報学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r600-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
