#!/usr/bin/env python3
"""r598 link wiring. Idempotent."""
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
    "hokkaigakuen-hogaku": ("/specialty/hokkaigakuen-hogaku/", "北海学園大学 法学部の入試対策｜優先科目と計画｜黒田塾", "北海学園大学法学部の優先科目と学習計画の立て方を確認する"),
    "hokusei-bungaku": ("/specialty/hokusei-gakuen-bungaku/", "北星学園大学 文学部の入試対策｜優先科目と計画｜黒田塾", "北星学園大学文学部の優先科目と学習計画の立て方を確認する"),
    "ibaraki-iryo": ("/specialty/ibaraki-iryo-hoken-iryo/", "茨城県立医療大学 保健医療学部の入試対策｜優先科目と計画｜黒田塾", "茨城県立医療大学保健医療学部の優先科目と学習計画の立て方を確認する"),
    "ishikawa-seibutsu": ("/specialty/ishikawa-kenritsu-seibutsu-shigen/", "石川県立大学 生物資源環境学部の入試対策｜優先科目と計画｜黒田塾", "石川県立大学生物資源環境学部の優先科目と学習計画の立て方を確認する"),
    "kyoto-joshi-bungaku": ("/specialty/kyoto-joshi-bungaku/", "京都女子大学 文学部の入試対策｜優先科目と計画｜黒田塾", "京都女子大学文学部の優先科目と学習計画の立て方を確認する"),
    "maebashi-koka": ("/specialty/maebashi-koka-kogakubu/", "前橋工科大学 工学部の入試対策｜優先科目と計画｜黒田塾", "前橋工科大学工学部の優先科目と学習計画の立て方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_RIKO = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお専門理科は指導対象外のため、英語・数学を中心に、学校・予備校と分担する前提で計画します。"
SOURCES = {
    "hokkaigakuen-hogaku": [
        ("specialty/shakai/index.html", "社会科の対策とあわせて、北海学園大学法学部の対策も確認しておく", BODY),
        ("specialty/asia-daigaku-hogaku/index.html", "法学部の対策とあわせて、北海学園大学法学部の対策も確認しておく", BODY),
    ],
    "hokusei-bungaku": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、北星学園大学文学部の対策も確認しておく", BODY),
        ("specialty/eigo/index.html", "英語の対策とあわせて、北星学園大学文学部の対策も確認しておく", BODY),
    ],
    "ibaraki-iryo": [
        ("specialty/chiba-kango/index.html", "看護・医療系の対策とあわせて、茨城県立医療大学保健医療学部の対策も確認しておく", BODY_RIKO),
        ("specialty/igakubu-eigo/index.html", "医療系の英語対策とあわせて、茨城県立医療大学保健医療学部の対策も確認しておく", BODY_RIKO),
    ],
    "ishikawa-seibutsu": [
        ("specialty/akita-kenritsu-seibutsushigen/index.html", "生物資源系の対策とあわせて、石川県立大学生物資源環境学部の対策も確認しておく", BODY_RIKO),
        ("specialty/sugaku/index.html", "数学の対策とあわせて、石川県立大学生物資源環境学部の対策も確認しておく", BODY_RIKO),
    ],
    "kyoto-joshi-bungaku": [
        ("specialty/joshi/index.html", "女子大学の対策とあわせて、京都女子大学文学部の対策も確認しておく", BODY),
        ("specialty/tokyo-joshi/index.html", "女子大学の対策とあわせて、京都女子大学文学部の対策も確認しておく", BODY),
    ],
    "maebashi-koka": [
        ("specialty/tokyo-kagaku/index.html", "理工系大学の対策とあわせて、前橋工科大学工学部の対策も確認しておく", BODY_RIKO),
        ("specialty/chiba-kogyo-kogakubu/index.html", "工学部の対策とあわせて、前橋工科大学工学部の対策も確認しておく", BODY_RIKO),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r598-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
