#!/usr/bin/env python3
"""r618 link wiring (MEO /area/ 4-band). Idempotent."""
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
    "kawagoe": ("/area/kawagoe/", "川越のオンライン個別指導・大学受験塾｜黒田塾", "川越市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "kawasaki": ("/area/kawasaki/", "川崎市の個別指導・大学/高校/中学受験塾｜黒田塾", "川崎市周辺で個別指導を検討する際の進め方を確認する"),
    "kurashiki": ("/area/kurashiki/", "倉敷のオンライン個別指導・大学受験塾｜黒田塾", "倉敷市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "kurume": ("/area/kurume/", "久留米のオンライン個別指導・大学受験塾｜黒田塾", "久留米市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "matsudo": ("/area/matsudo/", "松戸のオンライン個別指導・大学受験塾｜黒田塾", "松戸市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "morioka": ("/area/morioka/", "盛岡市の個別指導・大学/高校/中学受験塾｜黒田塾", "盛岡市周辺で個別指導を検討する際の進め方を確認する"),
}
BODY = "近隣エリアの案内も、通塾・オンライン受講の全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "kawagoe": [
        ("area/tokyo-tama/index.html", "多摩地域の方へ。近隣の川越エリアの案内もあわせて確認しておく", BODY),
        ("area/utsunomiya/index.html", "宇都宮市内の方へ。オンライン受講なら川越エリアの案内もあわせて確認しておく", BODY),
    ],
    "kawasaki": [
        ("area/fujisawa/index.html", "藤沢市内の方へ。神奈川県内では川崎エリアの案内もあわせて確認しておく", BODY),
        ("area/hachioji/index.html", "八王子市内の方へ。オンライン受講なら川崎エリアの案内もあわせて確認しておく", BODY),
    ],
    "kurashiki": [
        ("area/himeji/index.html", "姫路市内の方へ。近隣の倉敷エリアの案内もあわせて確認しておく", BODY),
        ("area/kagawa/index.html", "香川県内の方へ。近隣の倉敷エリアの案内もあわせて確認しておく", BODY),
    ],
    "kurume": [
        ("area/kumamoto/index.html", "熊本県内の方へ。九州エリアでは久留米の案内もあわせて確認しておく", BODY),
        ("area/oita/index.html", "大分県内の方へ。九州エリアでは久留米の案内もあわせて確認しておく", BODY),
    ],
    "matsudo": [
        ("area/ichikawa/index.html", "市川市内の方へ。近隣の松戸エリアの案内もあわせて確認しておく", BODY),
        ("area/tokyo-23ku/index.html", "東京23区の方へ。近隣の松戸エリアの案内もあわせて確認しておく", BODY),
    ],
    "morioka": [
        ("area/aomori/index.html", "青森県内の方へ。北日本エリアでは盛岡の案内もあわせて確認しておく", BODY),
        ("area/yamagata/index.html", "山形県内の方へ。北日本エリアでは盛岡の案内もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r618-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
