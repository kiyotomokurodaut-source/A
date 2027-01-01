#!/usr/bin/env python3
"""r621 link wiring (/juku/ high-intent 4-band). Idempotent."""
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
    "hitsuyou": ("/juku/hitsuyou-ka-mayou-juku/", "塾が必要か迷うときの判断基準｜家庭学習との切り分け方", "塾が必要かどうかを家庭学習との切り分けから判断する基準を確認する"),
    "itsukara": ("/juku/itsukara-kayoihajimeru/", "塾はいつから通うべき？学年・目的別のおすすめ開始時期", "学年・目的別に塾を始めるおすすめの時期を確認する"),
    "hajimete-chu": ("/juku/juku-hajimete-chugakusei/", "初めての塾で失敗しない中学生の選び方｜いつから・週何回？", "中学生が初めての塾で失敗しない選び方を確認する"),
    "hajimete-ko": ("/juku/juku-hajimete-kokosei/", "高校生が初めて塾に入る前に決めるべき3つのこと｜失敗回避", "高校生が初めて塾に入る前に決めるべきことを確認する"),
    "ikitakunai": ("/juku/juku-ikitakunai-taisho/", "塾に行きたくない中学生・高校生への対処法と選び直し", "塾に行きたくないときの対処法と選び直しを確認する"),
    "imi": ("/juku/juku-kayu-imi-aru/", "塾に通う意味ある？行くだけで伸びない子と伸びる子の違い", "塾に通う意味と、伸びる子・伸びない子の違いを確認する"),
}
BODY = "関連する案内も、塾選びの全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "hitsuyou": [
        ("juku/juku-nashi/index.html", "塾なしで進める方へ。塾が必要か迷うときの判断基準もあわせて確認しておく", BODY),
        ("juku/dousureba-wakaranai/index.html", "塾について何から始めるか迷う方へ。塾が必要かどうかの判断もあわせて確認しておく", BODY),
    ],
    "itsukara": [
        ("juku/chu1/index.html", "中1の学習を考える方へ。塾をいつから始めるかもあわせて確認しておく", BODY),
        ("juku/ko1/index.html", "高1の学習を考える方へ。塾をいつから始めるかもあわせて確認しておく", BODY),
    ],
    "hajimete-chu": [
        ("juku/chu2/index.html", "中2の学習を考える方へ。初めての塾の選び方もあわせて確認しておく", BODY),
        ("juku/shin-chu1-juku-itsukara-2027/index.html", "新中1の塾を考える方へ。初めての塾で失敗しない選び方もあわせて確認しておく", BODY),
    ],
    "hajimete-ko": [
        ("juku/ko2/index.html", "高2の学習を考える方へ。初めて塾に入る前に決めることもあわせて確認しておく", BODY),
        ("juku/shinko2-juku-itsukara/index.html", "新高2の塾を考える方へ。初めて塾に入る前に決めることもあわせて確認しておく", BODY),
    ],
    "ikitakunai": [
        ("juku/benkyo-shukan-tsukuranai-taiou/index.html", "勉強習慣が作れない方へ。塾に行きたくないときの対処もあわせて確認しておく", BODY),
        ("juku/shudan-tsuiteikenai/index.html", "集団授業についていけない方へ。塾に行きたくないときの対処もあわせて確認しておく", BODY),
    ],
    "imi": [
        ("juku/seiseki-agaranai/index.html", "成績が上がらない方へ。塾に通う意味もあわせて確認しておく", BODY),
        ("juku/juku-nani-suru/index.html", "塾で何をするか知りたい方へ。塾に通う意味もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r621-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
