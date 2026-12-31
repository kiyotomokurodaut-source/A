#!/usr/bin/env python3
"""r586: 被リンク2件帯6件（/specialty/学部ページ5件＋/koukou-juken/系1件）への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。"""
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
    "teiki-80ten": ("/koukou-juken/teiki-test-80ten/", "中学の定期テストで80点以上を安定させる勉強法｜内申点にも直結", "定期テストで80点以上を安定させる進め方と、内申点へのつなげ方を確認する"),
    "toyo-eiwa-ningen": ("/specialty/toyo-eiwa-jogakuin-daigaku-ningen-kagaku/", "東洋英和女学院大学人間科学部対策｜傾向・過去問・勉強法", "人間科学部の傾向と、過去問を使った勉強法を確認する"),
    "tohoku-fukushi-sogo": ("/specialty/tohoku-fukushi-sogo-fukushi/", "東北福祉大学総合福祉学部対策｜傾向・過去問・勉強法", "総合福祉学部の傾向と、福祉系学部の勉強法を確認する"),
    "seishin-gendai-kyoyo": ("/specialty/seishin-joshi-daigaku-gendai-kyoyo/", "聖心女子大学現代教養学部対策｜傾向・過去問・勉強法", "現代教養学部の傾向と、教養系学部の勉強法を確認する"),
    "reitaku-kokusai": ("/specialty/reitaku-daigaku-kokusai/", "麗澤大学国際学部対策｜傾向・過去問・勉強法", "国際学部の傾向と、英語を軸にした勉強法を確認する"),
    "momoyama-keizai": ("/specialty/momoyama-gakuin-daigaku-keizai/", "桃山学院大学経済学部対策｜傾向・過去問・勉強法", "経済学部の傾向と、数学・社会の勉強法を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "teiki-80ten": [
        ("koukou-juken/naishin-agekata/index.html", "内申点の上げ方とあわせて、定期テストで80点以上を安定させる勉強法も確認しておく", BODY),
        ("koukou-juken/moshi-handan-hyouka/index.html", "模試の判定の見方とあわせて、定期テストで80点以上を安定させる勉強法も確認しておく", BODY),
    ],
    "toyo-eiwa-ningen": [
        ("specialty/joshi/index.html", "女子大学を志望する方は、東洋英和女学院大学人間科学部の対策も確認しておく", BODY),
        ("specialty/aoyama-gakuin-kyoiku-ningen/index.html", "青山学院大学教育人間科学部の対策とあわせて、東洋英和女学院大学人間科学部の対策も確認しておく", BODY),
    ],
    "tohoku-fukushi-sogo": [
        ("specialty/aichi-kenritsu-daigaku-kyoiku-fukushi/index.html", "愛知県立大学教育福祉学部の対策とあわせて、東北福祉大学総合福祉学部の対策も確認しておく", BODY),
        ("specialty/shakai/index.html", "社会科の対策とあわせて、東北福祉大学総合福祉学部の対策も確認しておく", BODY),
    ],
    "seishin-gendai-kyoyo": [
        ("specialty/joshi/index.html", "女子大学を志望する方は、聖心女子大学現代教養学部の対策も確認しておく", BODY),
        ("specialty/sophia/index.html", "上智大学の対策とあわせて、聖心女子大学現代教養学部の対策も確認しておく", BODY),
    ],
    "reitaku-kokusai": [
        ("specialty/reitaku-daigaku-gaikokugo/index.html", "麗澤大学外国語学部の対策とあわせて、麗澤大学国際学部の対策も確認しておく", BODY),
        ("specialty/eigo/index.html", "英語の対策とあわせて、麗澤大学国際学部の対策も確認しておく", BODY),
    ],
    "momoyama-keizai": [
        ("specialty/momoyama-gakuin-daigaku-shakai/index.html", "桃山学院大学社会学部の対策とあわせて、桃山学院大学経済学部の対策も確認しておく", BODY),
        ("specialty/sugaku/index.html", "数学の対策とあわせて、桃山学院大学経済学部の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r586-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
