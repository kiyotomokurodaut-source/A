#!/usr/bin/env python3
"""r613 link wiring. Idempotent."""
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
    "tokushima-bunri-sogoseisaku": ("/specialty/tokushima-bunri-sogoseisaku/", "徳島文理大学 総合政策学部対策｜受験戦略と塾選び｜黒田塾", "徳島文理大学総合政策学部の傾向と優先範囲・学習計画を確認する"),
    "tokyo-denki-miraikagaku": ("/specialty/tokyo-denki-miraikagaku/", "東京電機大学 未来科学部対策｜受験戦略と塾選び｜黒田塾", "東京電機大学未来科学部の傾向と優先範囲・学習計画を確認する"),
    "tokyo-denki-systemdesign": ("/specialty/tokyo-denki-systemdesign/", "東京電機大学 システムデザイン工学部対策｜受験戦略と塾選び｜黒田塾", "東京電機大学システムデザイン工学部の傾向と優先範囲・学習計画を確認する"),
    "tokyo-nogyo-chiikikankyo": ("/specialty/tokyo-nogyo-chiikikankyo/", "東京農業大学 地域環境科学部対策｜受験戦略と塾選び｜黒田塾", "東京農業大学地域環境科学部の傾向と優先範囲・学習計画を確認する"),
    "tokyo-nogyo-kokusaishokuryo": ("/specialty/tokyo-nogyo-kokusaishokuryo/", "東京農業大学 国際食料情報学部対策｜受験戦略と塾選び｜黒田塾", "東京農業大学国際食料情報学部の傾向と優先範囲・学習計画を確認する"),
    "tokyo-toshi-ningenkagaku": ("/specialty/tokyo-toshi-ningenkagaku/", "東京都市大学 人間科学部対策｜受験戦略と塾選び｜黒田塾", "東京都市大学人間科学部の傾向と優先範囲・学習計画を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "tokushima-bunri-sogoseisaku": [
        ("specialty/takasaki-keizai-daigaku-chiiki-seisaku/index.html", "高崎経済大学の地域政策学部対策とあわせて、徳島文理大学の総合政策学部対策も確認しておく", BODY),
        ("specialty/kyoto-furitsu-daigaku-kokyo-seisaku/index.html", "京都府立大学の公共政策学部対策とあわせて、徳島文理大学の総合政策学部対策も確認しておく", BODY),
    ],
    "tokyo-denki-miraikagaku": [
        ("specialty/nagoya-kogyo-ko/index.html", "名古屋工業大学の工学部対策とあわせて、東京電機大学の未来科学部対策も確認しておく", BODY),
        ("specialty/shibaura-kogyo-systemriko/index.html", "芝浦工業大学のシステム理工学部対策とあわせて、東京電機大学の未来科学部対策も確認しておく", BODY),
    ],
    "tokyo-denki-systemdesign": [
        ("specialty/kanagawa-koka-sozoko/index.html", "神奈川工科大学の創造工学部対策とあわせて、東京電機大学のシステムデザイン工学部対策も確認しておく", BODY),
        ("specialty/hosei-design-ko/index.html", "法政大学のデザイン工学部対策とあわせて、東京電機大学のシステムデザイン工学部対策も確認しておく", BODY),
    ],
    "tokyo-nogyo-chiikikankyo": [
        ("specialty/mie-daigaku-seibutsu-shigen/index.html", "三重大学の生物資源学部対策とあわせて、東京農業大学の地域環境科学部対策も確認しておく", BODY),
        ("specialty/ishikawa-kenritsu-seibutsu-shigen/index.html", "石川県立大学の生物資源環境学部対策とあわせて、東京農業大学の地域環境科学部対策も確認しておく", BODY),
    ],
    "tokyo-nogyo-kokusaishokuryo": [
        ("specialty/tokyo-gaigo/index.html", "東京外国語大学対策とあわせて、東京農業大学の国際食料情報学部対策も確認しておく", BODY),
        ("specialty/akita-kenritsu-seibutsushigen/index.html", "秋田県立大学の生物資源科学部対策とあわせて、東京農業大学の国際食料情報学部対策も確認しておく", BODY),
    ],
    "tokyo-toshi-ningenkagaku": [
        ("specialty/nagano-daigaku-shakai-fukushi/index.html", "長野大学の社会福祉学部対策とあわせて、東京都市大学の人間科学部対策も確認しておく", BODY),
        ("specialty/nihon-joshi-ningen-shakai/index.html", "日本女子大学の人間社会学部対策とあわせて、東京都市大学の人間科学部対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r613-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
