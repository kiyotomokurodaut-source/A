#!/usr/bin/env python3
"""r609 link wiring. Idempotent."""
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
    "fukuoka-johoko": ("/specialty/fukuoka-kogyo-johoko/", "福岡工業大学 情報工学部対策｜受験戦略と塾選び｜黒田塾", "福岡工業大学情報工学部の傾向と優先範囲・学習計画を確認する"),
    "fukuoka-shakaikankyo": ("/specialty/fukuoka-kogyo-shakaikankyo/", "福岡工業大学 社会環境学部対策｜受験戦略と塾選び｜黒田塾", "福岡工業大学社会環境学部の傾向と優先範囲・学習計画を確認する"),
    "kanagawa-joho": ("/specialty/kanagawa-koka-joho/", "神奈川工科大学 情報学部対策｜受験戦略と塾選び｜黒田塾", "神奈川工科大学情報学部の傾向と優先範囲・学習計画を確認する"),
    "kanagawa-sozoko": ("/specialty/kanagawa-koka-sozoko/", "神奈川工科大学 創造工学部対策｜受験戦略と塾選び｜黒田塾", "神奈川工科大学創造工学部の傾向と優先範囲・学習計画を確認する"),
    "kanazawa-johofro": ("/specialty/kanazawa-kogyo-johofro/", "金沢工業大学 情報フロンティア学部対策｜受験戦略と塾選び｜黒田塾", "金沢工業大学情報フロンティア学部の傾向と優先範囲・学習計画を確認する"),
    "kanazawa-kogaku": ("/specialty/kanazawa-kogyo-kogaku/", "金沢工業大学 工学部対策｜受験戦略と塾選び｜黒田塾", "金沢工業大学工学部の傾向と優先範囲・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "fukuoka-johoko": [
        ("specialty/kyushu-kogyo-daigaku-joho-ko/index.html", "九州工業大学の情報工対策とあわせて、福岡工業大学の情報工対策も確認しておく", BODY),
        ("specialty/kogakuin-joho/index.html", "工学院大学の情報対策とあわせて、福岡工業大学の情報工対策も確認しておく", BODY),
    ],
    "fukuoka-shakaikankyo": [
        ("specialty/osaka-kogyo-kogakubu/index.html", "大阪工業大学の工学対策とあわせて、福岡工業大学の社会環境対策も確認しておく", BODY),
        ("specialty/hiroshima-kogyo-kogakubu/index.html", "広島工業大学の工学対策とあわせて、福岡工業大学の社会環境対策も確認しておく", BODY),
    ],
    "kanagawa-joho": [
        ("specialty/tokyo-denki-miraikagaku/index.html", "東京電機大学の未来科学対策とあわせて、神奈川工科大学の情報対策も確認しておく", BODY),
        ("specialty/chiba-kogyo-kogakubu/index.html", "千葉工業大学の工学対策とあわせて、神奈川工科大学の情報対策も確認しておく", BODY),
    ],
    "kanagawa-sozoko": [
        ("specialty/shibaura-kogyo-designko/index.html", "芝浦工業大学のデザイン工対策とあわせて、神奈川工科大学の創造工対策も確認しておく", BODY),
        ("specialty/tokyo-denki-systemdesign/index.html", "東京電機大学のシステムデザイン工対策とあわせて、神奈川工科大学の創造工対策も確認しておく", BODY),
    ],
    "kanazawa-johofro": [
        ("specialty/nagoya-kogyo-ko/index.html", "名古屋工業大学の工学対策とあわせて、金沢工業大学の情報フロンティア対策も確認しておく", BODY),
        ("specialty/muroran-kogyo-daigaku-ko/index.html", "室蘭工業大学の工学対策とあわせて、金沢工業大学の情報フロンティア対策も確認しておく", BODY),
    ],
    "kanazawa-kogaku": [
        ("specialty/kitami-kogyo-ko/index.html", "北見工業大学の工学対策とあわせて、金沢工業大学の工学対策も確認しておく", BODY),
        ("specialty/maebashi-koka-kogakubu/index.html", "前橋工科大学の工学対策とあわせて、金沢工業大学の工学対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r609-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">', '<section id="questions">']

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
