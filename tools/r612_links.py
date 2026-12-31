#!/usr/bin/env python3
"""r612 link wiring. Idempotent."""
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
    "shiga-ningen-bunka": ("/specialty/shiga-kenritsu-daigaku-ningen-bunka/", "滋賀県立大学人間文化学部対策｜傾向・過去問・勉強法｜黒田塾", "滋賀県立大学人間文化学部の傾向と優先範囲・学習計画を確認する"),
    "shimane-kango-eiyo": ("/specialty/shimane-kenritsu-daigaku-kango-eiyo/", "島根県立大学看護栄養学部対策｜傾向・過去問・勉強法｜黒田塾", "島根県立大学看護栄養学部の傾向と優先範囲・学習計画を確認する"),
    "shimane-kokusai": ("/specialty/shimane-kenritsu-daigaku-kokusai/", "島根県立大学国際関係学部対策｜傾向・過去問・勉強法｜黒田塾", "島根県立大学国際関係学部の傾向と優先範囲・学習計画を確認する"),
    "shizuoka-bunka-seisaku": ("/specialty/shizuoka-bunka-geijutsu-daigaku-bunka-seisaku/", "静岡文化芸術大学文化政策学部対策｜傾向・過去問・勉強法｜黒田塾", "静岡文化芸術大学文化政策学部の傾向と優先範囲・学習計画を確認する"),
    "shizuoka-design": ("/specialty/shizuoka-bunka-geijutsu-daigaku-design/", "静岡文化芸術大学デザイン学部対策｜傾向・過去問・勉強法｜黒田塾", "静岡文化芸術大学デザイン学部の傾向と優先範囲・学習計画を確認する"),
    "tokushima-bunri-bungaku": ("/specialty/tokushima-bunri-bungaku/", "徳島文理大学 文学部対策｜受験戦略と塾選び｜黒田塾", "徳島文理大学文学部の傾向と優先範囲・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "shiga-ningen-bunka": [
        ("specialty/kyoto-furitsu-daigaku-bungaku/index.html", "京都府立大学の文学部対策とあわせて、滋賀県立大学の人間文化学部対策も確認しておく", BODY),
        ("specialty/nara-kenritsu-daigaku-chiiki-sozo/index.html", "奈良県立大学の地域創造学部対策とあわせて、滋賀県立大学の人間文化学部対策も確認しておく", BODY),
    ],
    "shimane-kango-eiyo": [
        ("specialty/saitama-kenritsu-daigaku-hoken-iryo-fukushi/index.html", "埼玉県立大学の保健医療福祉学部対策とあわせて、島根県立大学の看護栄養学部対策も確認しておく", BODY),
        ("specialty/shizuoka-kenritsu-daigaku-kango/index.html", "静岡県立大学の看護学部対策とあわせて、島根県立大学の看護栄養学部対策も確認しておく", BODY),
    ],
    "shimane-kokusai": [
        ("specialty/yokohama-shiritsu-kokusai-kyoyo/index.html", "横浜市立大学の国際教養学部対策とあわせて、島根県立大学の国際関係学部対策も確認しておく", BODY),
        ("specialty/shizuoka-kenritsu-daigaku-kokusai-kankei/index.html", "静岡県立大学の国際関係学部対策とあわせて、島根県立大学の国際関係学部対策も確認しておく", BODY),
    ],
    "shizuoka-bunka-seisaku": [
        ("specialty/takasaki-keizai-daigaku-chiiki-seisaku/index.html", "高崎経済大学の地域政策学部対策とあわせて、静岡文化芸術大学の文化政策学部対策も確認しておく", BODY),
        ("specialty/kyoto-furitsu-daigaku-kokyo-seisaku/index.html", "京都府立大学の公共政策学部対策とあわせて、静岡文化芸術大学の文化政策学部対策も確認しておく", BODY),
    ],
    "shizuoka-design": [
        ("specialty/okayama-kenritsu-daigaku-design/index.html", "岡山県立大学のデザイン学部対策とあわせて、静岡文化芸術大学のデザイン学部対策も確認しておく", BODY),
        ("specialty/hosei-design-ko/index.html", "法政大学のデザイン工学部対策とあわせて、静岡文化芸術大学のデザイン学部対策も確認しておく", BODY),
    ],
    "tokushima-bunri-bungaku": [
        ("specialty/ehime-daigaku-houbun/index.html", "愛媛大学の法文学部対策とあわせて、徳島文理大学の文学部対策も確認しておく", BODY),
        ("specialty/kitakyushu-shiritsu-daigaku-bungaku/index.html", "北九州市立大学の文学部対策とあわせて、徳島文理大学の文学部対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r612-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
