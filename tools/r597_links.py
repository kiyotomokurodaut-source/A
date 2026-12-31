#!/usr/bin/env python3
"""r597 link wiring. Idempotent."""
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
    "aichi-shukutoku": ("/specialty/aichi-shukutoku-koryu-bunka/", "愛知淑徳大学 交流文化学部の入試対策｜優先科目と計画｜黒田塾", "愛知淑徳大学交流文化学部の優先科目と学習計画の立て方を確認する"),
    "chiba-kogyo": ("/specialty/chiba-kogyo-kogakubu/", "千葉工業大学 工学部の入試対策｜優先科目と計画｜黒田塾", "千葉工業大学工学部の優先科目と学習計画の立て方を確認する"),
    "fukui-keizai": ("/specialty/fukui-kenritsu-keizai/", "福井県立大学 経済学部の入試対策｜優先科目と計画｜黒田塾", "福井県立大学経済学部の優先科目と学習計画の立て方を確認する"),
    "fukuoka-ningen": ("/specialty/fukuoka-kenritsu-ningen-shakai/", "福岡県立大学 人間社会学部の入試対策｜優先科目と計画｜黒田塾", "福岡県立大学人間社会学部の優先科目と学習計画の立て方を確認する"),
    "hakodate-joho": ("/specialty/hakodate-mirai-system-joho/", "公立はこだて未来大学 システム情報科学部の入試対策｜優先科目と計画｜黒田塾", "公立はこだて未来大学システム情報科学部の優先科目と学習計画の立て方を確認する"),
    "hiroshima-kogyo": ("/specialty/hiroshima-kogyo-kogakubu/", "広島工業大学 工学部の入試対策｜優先科目と計画｜黒田塾", "広島工業大学工学部の優先科目と学習計画の立て方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_RIKO = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお専門理科は指導対象外のため、英語・数学を中心に、学校・予備校と分担する前提で計画します。"
SOURCES = {
    "aichi-shukutoku": [
        ("specialty/eigo/index.html", "英語の対策とあわせて、愛知淑徳大学交流文化学部の対策も確認しておく", BODY),
        ("specialty/bunkyo-daigaku-kokusai/index.html", "国際系学部の対策とあわせて、愛知淑徳大学交流文化学部の対策も確認しておく", BODY),
    ],
    "chiba-kogyo": [
        ("specialty/sugaku/index.html", "数学の対策とあわせて、千葉工業大学工学部の対策も確認しておく", BODY_RIKO),
        ("specialty/tokyo-kagaku/index.html", "理工系大学の対策とあわせて、千葉工業大学工学部の対策も確認しておく", BODY_RIKO),
    ],
    "fukui-keizai": [
        ("specialty/doshisha-keizai/index.html", "経済学部の対策とあわせて、福井県立大学経済学部の対策も確認しておく", BODY),
        ("specialty/shakai/index.html", "社会科の対策とあわせて、福井県立大学経済学部の対策も確認しておく", BODY),
    ],
    "fukuoka-ningen": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、福岡県立大学人間社会学部の対策も確認しておく", BODY),
        ("specialty/fukuoka-daigaku/index.html", "福岡の大学の対策とあわせて、福岡県立大学人間社会学部の対策も確認しておく", BODY),
    ],
    "hakodate-joho": [
        ("specialty/aoyama-gakuin-shakai-joho/index.html", "社会情報系の対策とあわせて、公立はこだて未来大学システム情報科学部の対策も確認しておく", BODY_RIKO),
        ("specialty/hiroshima-daigaku-joho-kagaku/index.html", "情報科学の対策とあわせて、公立はこだて未来大学システム情報科学部の対策も確認しておく", BODY_RIKO),
    ],
    "hiroshima-kogyo": [
        ("specialty/hiroshima/index.html", "広島の大学の対策とあわせて、広島工業大学工学部の対策も確認しておく", BODY_RIKO),
        ("specialty/okayama-rika/index.html", "理科大学の対策とあわせて、広島工業大学工学部の対策も確認しておく", BODY_RIKO),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r597-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
