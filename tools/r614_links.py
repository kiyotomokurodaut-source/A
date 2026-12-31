#!/usr/bin/env python3
"""r614 link wiring. Idempotent."""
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
    "kakomon-hajimekata": ("/chugaku-juken/kakomon-hajimekata/", "中学受験の過去問はいつから？進め方と解き直し法｜黒田塾", "中学受験の過去問を始める時期と進め方・解き直しの進め方を確認する"),
    "kokugo-dokkai-kotsu": ("/chugaku-juken/kokugo-dokkai-kotsu/", "中学受験の国語読解のコツ｜選択肢と記述の基礎｜黒田塾", "中学受験の国語読解で選択肢を絞るコツと記述の基礎を確認する"),
    "sansu-nigate-kokufuku": ("/chugaku-juken/sansu-nigate-kokufuku/", "中学受験の算数が苦手な子の克服法｜優先順位と手順｜黒田塾", "中学受験の算数の苦手を克服する優先順位と手順を確認する"),
    "chukoikkan-daigakujuken-juku": ("/juku/chukoikkan-daigakujuken-juku/", "中高一貫校の大学受験塾｜いつから・どう選ぶ？｜黒田塾", "中高一貫校生が大学受験の塾をいつから・どう選ぶかを確認する"),
    "shin-chu3-koukoujuken-haru": ("/juku/shin-chu3-koukoujuken-haru/", "新中3の高校受験は春から何をする？塾選び基準｜黒田塾", "新中3が高校受験に向けて春から何をするかと塾選びの基準を確認する"),
    "shin-ko3-juku-switch-2027": ("/juku/shin-ko3-juku-switch-2027/", "新高3で塾を変えるべき？春前の見直し3基準｜黒田塾", "新高3で塾を変えるべきかを見直す3つの基準を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "kakomon-hajimekata": [
        ("chugaku-juken/kakomon/index.html", "中学受験の過去問対策とあわせて、過去問の始め方も確認しておく", BODY),
        ("study-guides/kakomon-score-stuck/index.html", "過去問の点数が伸びない対策とあわせて、中学受験の過去問の始め方も確認しておく", BODY),
    ],
    "kokugo-dokkai-kotsu": [
        ("chugaku-juken/kokugo-kanji-goi/index.html", "中学受験の国語の漢字・語彙とあわせて、国語読解のコツも確認しておく", BODY),
        ("chugaku-juken/kokugo-kijutsu/index.html", "中学受験の国語の記述対策とあわせて、国語読解のコツも確認しておく", BODY),
    ],
    "sansu-nigate-kokufuku": [
        ("chugaku-juken/sansu-keisan/index.html", "中学受験の算数の計算対策とあわせて、算数の苦手克服法も確認しておく", BODY),
        ("chugaku-juken/sansu-bunshodai/index.html", "中学受験の算数の文章題対策とあわせて、算数の苦手克服法も確認しておく", BODY),
    ],
    "chukoikkan-daigakujuken-juku": [
        ("juku/juku-hajimete-chugakusei/index.html", "初めての塾選びとあわせて、中高一貫校の大学受験塾の選び方も確認しておく", BODY),
        ("juku/ko1/index.html", "高1の塾選びとあわせて、中高一貫校の大学受験塾の選び方も確認しておく", BODY),
    ],
    "shin-chu3-koukoujuken-haru": [
        ("juku/chu3/index.html", "中3の塾選びとあわせて、新中3の高校受験に向けた春の進め方も確認しておく", BODY),
        ("juku/haru-koshu/index.html", "春期講習の選び方とあわせて、新中3の高校受験に向けた春の進め方も確認しておく", BODY),
    ],
    "shin-ko3-juku-switch-2027": [
        ("juku/ko3/index.html", "高3の塾選びとあわせて、新高3で塾を変えるべきかの見直し基準も確認しておく", BODY),
        ("juku/tenjuku-timing-erabikata/index.html", "転塾のタイミングと選び方とあわせて、新高3で塾を変えるべきかの見直し基準も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r614-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
