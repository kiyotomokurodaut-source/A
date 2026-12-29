#!/usr/bin/env python3
"""r576: 被リンク2件帯6件への文脈リンク補完。冪等。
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
    "doko-ga-ii": ("/juku/doko-ga-ii-mayou/", "塾はどこがいいか迷ったときの選び方（集団・個別・オンライン・映像の比較）", "塾の形態ごとの違いと、自分に合う選び方の確認点を確認する"),
    "dousureba": ("/juku/dousureba-wakaranai/", "塾についてどうすればいいか、何から始めるか迷う人への手順", "塾探しで何から手をつけるか、最初の手順を確認する"),
    "itsukara": ("/juku/itsukara-kayoihajimeru/", "塾はいつから通うべきか（学年・目的別のおすすめ開始時期）", "学年と目的に合わせた塾の開始時期の考え方を確認する"),
    "ikitakunai": ("/juku/juku-ikitakunai-taisho/", "塾に行きたくない中学生・高校生への対処法と選び直し", "塾に行きたくないと感じたときの原因の見方と選び直しの進め方を確認する"),
    "imi-aru": ("/juku/juku-kayu-imi-aru/", "塾に通う意味はあるのか（行くだけで伸びない子と伸びる子の違い）", "塾に通う意味が出る使い方と、出ない使い方の違いを確認する"),
    "nani-suru": ("/juku/juku-nani-suru/", "塾って何をするのか（授業・自習・面談・添削の流れ）", "塾で実際に何をするのか、授業以外の進め方も含めて確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "doko-ga-ii": [
        ("juku/nantonaku-juku-erabikata/index.html", "なんとなくで塾を選ぶ前に、どこがいいか迷ったときの選び方も確認しておく", BODY),
        ("juku/kobetsu-1tai1-vs-1tai2/index.html", "1対1と1対2の比較とあわせて、塾はどこがいいか迷ったときの選び方も確認しておく", BODY),
    ],
    "dousureba": [
        ("juku/benkyou-hou-wakaranai/index.html", "勉強のやり方が分からない悩みとあわせて、塾についてどうすればいいかの手順も確認しておく", BODY),
        ("juku/juken-hajimekata/index.html", "受験勉強の始め方とあわせて、塾についてどうすればいいかの手順も確認しておく", BODY),
    ],
    "itsukara": [
        ("juku/shingakki/index.html", "新学期の準備とあわせて、塾はいつから通うべきかも確認しておく", BODY),
        ("juku/haru-koshu/index.html", "春期講習の使い方とあわせて、塾はいつから通うべきかも確認しておく", BODY),
    ],
    "ikitakunai": [
        ("juku/yametai-juku-norikae/index.html", "塾をやめたいと感じたときの乗り換えとあわせて、行きたくないときの対処法も確認しておく", BODY),
        ("juku/yaruki/index.html", "やる気の悩みとあわせて、塾に行きたくないときの対処法も確認しておく", BODY),
    ],
    "imi-aru": [
        ("juku/hitsuyou-ka-mayou-juku/index.html", "塾が必要か迷う悩みとあわせて、塾に通う意味はあるのかも確認しておく", BODY),
        ("juku/juku-nashi/index.html", "塾なしで進める場合とあわせて、塾に通う意味はあるのかも確認しておく", BODY),
    ],
    "nani-suru": [
        ("juku/juku-hajimete-kokosei/index.html", "初めて塾に通う高校生向けの案内とあわせて、塾って何をするのかも確認しておく", BODY),
        ("juku/juku-hajimete-chugakusei/index.html", "初めて塾に通う中学生向けの案内とあわせて、塾って何をするのかも確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r576-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']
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
