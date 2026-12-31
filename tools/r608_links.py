#!/usr/bin/env python3
"""r608 link wiring. Idempotent."""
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
    "akita-seibutsu": ("/specialty/akita-kenritsu-seibutsushigen/", "秋田県立大学 生物資源科学部対策｜受験戦略と塾選び｜黒田塾", "秋田県立大学生物資源科学部の傾向と優先範囲・学習計画を確認する"),
    "akita-system": ("/specialty/akita-kenritsu-system/", "秋田県立大学 システム科学技術学部対策｜受験戦略と塾選び｜黒田塾", "秋田県立大学システム科学技術学部の傾向と優先範囲・学習計画を確認する"),
    "aomori-shakai": ("/specialty/aomori-daigaku-shakai/", "青森大学 社会学部対策｜受験戦略と塾選び｜黒田塾", "青森大学社会学部の傾向と優先範囲・学習計画を確認する"),
    "aomori-sogokeiei": ("/specialty/aomori-daigaku-sogokeiei/", "青森大学 総合経営学部対策｜受験戦略と塾選び｜黒田塾", "青森大学総合経営学部の傾向と優先範囲・学習計画を確認する"),
    "aomori-koritsu-keiei": ("/specialty/aomori-koritsu-daigaku-keiei-keizai/", "青森公立大学経営経済学部対策｜傾向・過去問・勉強法｜黒田塾", "青森公立大学経営経済学部の傾向と優先範囲・学習計画を確認する"),
    "fukuchiyama-chiiki": ("/specialty/fukuchiyama-koritsu-daigaku-chiiki-keiei/", "福知山公立大学地域経営学部対策｜傾向・過去問・勉強法｜黒田塾", "福知山公立大学地域経営学部の傾向と優先範囲・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "akita-seibutsu": [
        ("specialty/ishikawa-kenritsu-seibutsu-shigen/index.html", "石川県立大学の生物資源環境対策とあわせて、秋田県立大学の生物資源科学対策も確認しておく", BODY),
        ("specialty/mie-daigaku-seibutsu-shigen/index.html", "三重大学の生物資源対策とあわせて、秋田県立大学の生物資源科学対策も確認しておく", BODY),
    ],
    "akita-system": [
        ("specialty/akita-daigaku-riko/index.html", "秋田大学の理工対策とあわせて、秋田県立大学のシステム科学技術対策も確認しておく", BODY),
        ("specialty/hirosaki-daigaku-riko/index.html", "弘前大学の理工対策とあわせて、秋田県立大学のシステム科学技術対策も確認しておく", BODY),
    ],
    "aomori-shakai": [
        ("specialty/hirosaki-daigaku-jinbun-shakai-kagaku/index.html", "弘前大学の人文社会科学対策とあわせて、青森大学の社会学対策も確認しておく", BODY),
        ("specialty/iwate-daigaku-jinbun-shakai-kagaku/index.html", "岩手大学の人文社会科学対策とあわせて、青森大学の社会学対策も確認しておく", BODY),
    ],
    "aomori-sogokeiei": [
        ("specialty/yokohama-kokuritsu-keiei/index.html", "横浜国立大学の経営対策とあわせて、青森大学の総合経営対策も確認しておく", BODY),
        ("specialty/komazawa-keiei/index.html", "駒澤大学の経営対策とあわせて、青森大学の総合経営対策も確認しておく", BODY),
    ],
    "aomori-koritsu-keiei": [
        ("specialty/nagasaki-kenritsu-daigaku-keiei/index.html", "長崎県立大学の経営対策とあわせて、青森公立大学の経営経済対策も確認しておく", BODY),
        ("specialty/shizuoka-kenritsu-daigaku-keiei-joho/index.html", "静岡県立大学の経営情報対策とあわせて、青森公立大学の経営経済対策も確認しておく", BODY),
    ],
    "fukuchiyama-chiiki": [
        ("specialty/kyoto-furitsu-daigaku-kokyo-seisaku/index.html", "京都府立大学の公共政策対策とあわせて、福知山公立大学の地域経営対策も確認しておく", BODY),
        ("specialty/tottori-daigaku-chiiki/index.html", "鳥取大学の地域対策とあわせて、福知山公立大学の地域経営対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r608-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
