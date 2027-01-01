#!/usr/bin/env python3
"""r607 link wiring. Idempotent."""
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
    "kwansei-seikei": ("/specialty/kwansei-seikei/", "関西学院大学の政治・経済対策｜制度比較・計算問題と時事攻略【2027年度】", "関西学院大学の政治・経済の傾向と優先範囲・学習計画を確認する"),
    "ritsumeikan-kokugo": ("/specialty/ritsumeikan-kokugo/", "立命館大学の国語対策｜現代文2題＋古文・漢文の80分と知識問題攻略｜黒田塾", "立命館大学国語の傾向と優先分野・学習計画を確認する"),
    "tokyo-rika-sugaku": ("/specialty/tokyo-rika-sugaku/", "東京理科大学の数学対策｜数Ⅲ微積・計算スピードと記述・マーク攻略｜黒田塾", "東京理科大学数学の傾向と優先分野・学習計画を確認する"),
    "juku-rank": ("/juku/juku-rank-juni-tsurai/", "塾の順位・成績貼り出しがつらい子の選び方｜黒田塾", "順位の貼り出しが負担になる場合の塾の選び方を確認する"),
    "keiyaku-check": ("/juku/online-juku-keiyaku-check/", "オンライン塾の契約トラブル回避｜総額と解約確認表｜黒田塾", "オンライン塾の契約前に総額と解約条件の確認項目を確認する"),
    "sougougata-erabi": ("/juku/sougougata-senbatsu-juku-erabi/", "総合型選抜の塾選び｜オンライン・料金・確認軸｜黒田塾", "総合型選抜の塾選びの確認軸と料金の見方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "kwansei-seikei": [
        ("specialty/kankandoritsu-seikei/index.html", "関関同立の政治・経済対策とあわせて、関西学院大学の政治・経済対策も確認しておく", BODY),
        ("specialty/kansai-seikei/index.html", "関西大学の政治・経済対策とあわせて、関西学院大学の政治・経済対策も確認しておく", BODY),
    ],
    "ritsumeikan-kokugo": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、立命館大学の国語対策も確認しておく", BODY),
        ("specialty/doshisha-kokugo/index.html", "同志社大学の国語対策とあわせて、立命館大学の国語対策も確認しておく", BODY),
    ],
    "tokyo-rika-sugaku": [
        ("specialty/sugaku/index.html", "数学の対策とあわせて、東京理科大学の数学対策も確認しておく", BODY),
        ("specialty/tokyo-rika-eigo/index.html", "東京理科大学の英語対策とあわせて、東京理科大学の数学対策も確認しておく", BODY),
    ],
    "juku-rank": [
        ("juku/doko-ga-ii-mayou/index.html", "塾選びで迷うときは、順位の貼り出しがつらい場合の選び方も確認しておく", BODY),
        ("juku/gakushu-kanri-juku-hikaku/index.html", "学習管理型塾の比較とあわせて、順位の貼り出しがつらい場合の選び方も確認しておく", BODY),
    ],
    "keiyaku-check": [
        ("online-juku/hikaku/index.html", "オンライン塾の比較とあわせて、契約前の確認項目も確認しておく", BODY),
        ("pricing/index.html", "料金の確認とあわせて、オンライン塾の契約前の確認項目も確認しておく", BODY),
    ],
    "sougougata-erabi": [
        ("specialty/sogogata/index.html", "総合型選抜の対策とあわせて、総合型選抜の塾選びも確認しておく", BODY),
        ("online-juku/erabikata/index.html", "オンライン塾の選び方とあわせて、総合型選抜の塾選びも確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r607-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
