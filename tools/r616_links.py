#!/usr/bin/env python3
"""r616 link wiring. Idempotent."""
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
    "tokyo-toshi-toshiseikatsu": ("/specialty/tokyo-toshi-toshiseikatsu/", "東京都市大学 都市生活学部対策｜受験戦略と塾選び｜黒田塾", "東京都市大学都市生活学部の受験戦略と塾選びを確認する"),
    "yamaguchi-kenritsu-fukushi": ("/specialty/yamaguchi-kenritsu-daigaku-fukushi/", "山口県立大学社会福祉学部対策｜傾向・過去問・勉強法｜黒田塾", "山口県立大学社会福祉学部の傾向・過去問・勉強法を確認する"),
    "yamaguchi-kenritsu-kokusai": ("/specialty/yamaguchi-kenritsu-daigaku-kokusai/", "山口県立大学国際文化学部対策｜傾向・過去問・勉強法｜黒田塾", "山口県立大学国際文化学部の傾向・過去問・勉強法を確認する"),
    "yamanashi-kenritsu-fukushi": ("/specialty/yamanashi-kenritsu-daigaku-fukushi/", "山梨県立大学人間福祉学部対策｜傾向・過去問・勉強法｜黒田塾", "山梨県立大学人間福祉学部の傾向・過去問・勉強法を確認する"),
    "yamanashi-kenritsu-kokusai": ("/specialty/yamanashi-kenritsu-daigaku-kokusai/", "山梨県立大学国際政策学部対策｜傾向・過去問・勉強法｜黒田塾", "山梨県立大学国際政策学部の傾向・過去問・勉強法を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "tokyo-toshi-toshiseikatsu": [
        ("specialty/meijo-toshi-joho/index.html", "名城大学の都市情報とあわせて、東京都市大学都市生活学部の対策も確認しておく", BODY),
        ("specialty/kansai-kankyo-toshi-ko/index.html", "関西大学の環境都市工学とあわせて、東京都市大学都市生活学部の対策も確認しておく", BODY),
    ],
    "yamaguchi-kenritsu-fukushi": [
        ("specialty/nagano-daigaku-shakai-fukushi/index.html", "長野大学の社会福祉とあわせて、山口県立大学社会福祉学部の対策も確認しておく", BODY),
        ("specialty/okayama-kenritsu-daigaku-hoken-fukushi/index.html", "岡山県立大学の保健福祉とあわせて、山口県立大学社会福祉学部の対策も確認しておく", BODY),
    ],
    "yamaguchi-kenritsu-kokusai": [
        ("specialty/hiroshima-shiritsu-daigaku-kokusai/index.html", "広島市立大学の国際とあわせて、山口県立大学国際文化学部の対策も確認しておく", BODY),
        ("specialty/shizuoka-kenritsu-daigaku-kokusai-kankei/index.html", "静岡県立大学の国際関係とあわせて、山口県立大学国際文化学部の対策も確認しておく", BODY),
    ],
    "yamanashi-kenritsu-fukushi": [
        ("specialty/hosei-gendai-fukushi/index.html", "法政大学の現代福祉とあわせて、山梨県立大学人間福祉学部の対策も確認しておく", BODY),
        ("specialty/kwansei-gakuin-ningen-fukushi/index.html", "関西学院大学の人間福祉とあわせて、山梨県立大学人間福祉学部の対策も確認しておく", BODY),
    ],
    "yamanashi-kenritsu-kokusai": [
        ("specialty/niigata-kenritsu-daigaku-kokusai-chiiki/index.html", "新潟県立大学の国際地域とあわせて、山梨県立大学国際政策学部の対策も確認しておく", BODY),
        ("specialty/fukui-daigaku-kokusai-chiiki/index.html", "福井大学の国際地域とあわせて、山梨県立大学国際政策学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r616-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
