#!/usr/bin/env python3
"""r610 link wiring. Idempotent."""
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
    "hiroshima-kokusai": ("/specialty/hiroshima-shiritsu-daigaku-kokusai/", "広島市立大学 国際学部対策｜受験戦略と塾選び｜黒田塾", "広島市立大学国際学部の傾向と優先範囲・学習計画を確認する"),
    "kanagawa-hoken": ("/specialty/kanagawa-kenritsu-hoken-fukushi-daigaku-hoken-fukushi/", "神奈川県立保健福祉大学 保健福祉学部対策｜受験戦略と塾選び｜黒田塾", "神奈川県立保健福祉大学保健福祉学部の傾向と優先範囲・学習計画を確認する"),
    "nara-chiiki": ("/specialty/nara-kenritsu-daigaku-chiiki-sozo/", "奈良県立大学 地域創造学部対策｜受験戦略と塾選び｜黒田塾", "奈良県立大学地域創造学部の傾向と優先範囲・学習計画を確認する"),
    "okayama-design": ("/specialty/okayama-kenritsu-daigaku-design/", "岡山県立大学 デザイン学部対策｜受験戦略と塾選び｜黒田塾", "岡山県立大学デザイン学部の傾向と優先範囲・学習計画を確認する"),
    "okayama-hoken": ("/specialty/okayama-kenritsu-daigaku-hoken-fukushi/", "岡山県立大学 保健福祉学部対策｜受験戦略と塾選び｜黒田塾", "岡山県立大学保健福祉学部の傾向と優先範囲・学習計画を確認する"),
    "shiga-kango": ("/specialty/shiga-kenritsu-daigaku-kango/", "滋賀県立大学 人間看護学部対策｜受験戦略と塾選び｜黒田塾", "滋賀県立大学人間看護学部の傾向と優先範囲・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "hiroshima-kokusai": [
        ("specialty/kenritsu-hiroshima-daigaku-chiiki-sosei/index.html", "県立広島大学の地域創生対策とあわせて、広島市立大学の国際対策も確認しておく", BODY),
        ("specialty/shizuoka-kenritsu-daigaku-kokusai-kankei/index.html", "静岡県立大学の国際関係対策とあわせて、広島市立大学の国際対策も確認しておく", BODY),
    ],
    "kanagawa-hoken": [
        ("specialty/aichi-kenritsu-daigaku-kyoiku-fukushi/index.html", "愛知県立大学の教育福祉対策とあわせて、神奈川県立保健福祉大学の保健福祉対策も確認しておく", BODY),
        ("specialty/nagano-daigaku-shakai-fukushi/index.html", "長野大学の社会福祉対策とあわせて、神奈川県立保健福祉大学の保健福祉対策も確認しておく", BODY),
    ],
    "nara-chiiki": [
        ("specialty/kyoto-furitsu-daigaku-kokyo-seisaku/index.html", "京都府立大学の公共政策対策とあわせて、奈良県立大学の地域創造対策も確認しておく", BODY),
        ("specialty/kumamoto-kenritsu-daigaku-sogokanri/index.html", "熊本県立大学の総合管理対策とあわせて、奈良県立大学の地域創造対策も確認しておく", BODY),
    ],
    "okayama-design": [
        ("specialty/shizuoka-bunka-geijutsu-daigaku-design/index.html", "静岡文化芸術大学のデザイン対策とあわせて、岡山県立大学のデザイン対策も確認しておく", BODY),
        ("specialty/tottori-kankyo-keiei/index.html", "鳥取環境大学の経営対策とあわせて、岡山県立大学のデザイン対策も確認しておく", BODY),
    ],
    "okayama-hoken": [
        ("specialty/hyogo-kenritsu-daigaku-kango/index.html", "兵庫県立大学の看護対策とあわせて、岡山県立大学の保健福祉対策も確認しておく", BODY),
        ("specialty/yamaguchi-kenritsu-daigaku-fukushi/index.html", "山口県立大学の社会福祉対策とあわせて、岡山県立大学の保健福祉対策も確認しておく", BODY),
    ],
    "shiga-kango": [
        ("specialty/shizuoka-kenritsu-daigaku-kango/index.html", "静岡県立大学の看護対策とあわせて、滋賀県立大学の人間看護対策も確認しておく", BODY),
        ("specialty/osaka-kouritsu-kango/index.html", "大阪公立大学の看護対策とあわせて、滋賀県立大学の人間看護対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r610-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
