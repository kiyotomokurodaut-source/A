#!/usr/bin/env python3
"""r617 link wiring (MEO /area/ 4-band). Idempotent."""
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
    "amagasaki": ("/area/amagasaki/", "尼崎のオンライン個別指導・大学受験塾｜黒田塾", "尼崎市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "asahikawa": ("/area/asahikawa/", "旭川市の個別指導・大学/高校/中学受験塾｜黒田塾", "旭川市周辺で個別指導を検討する際の進め方を確認する"),
    "bunkyo": ("/area/bunkyo/", "文京区の個別指導・大学/高校/中学受験塾｜黒田塾", "文京区周辺で個別指導を検討する際の進め方を確認する"),
    "fujisawa": ("/area/fujisawa/", "藤沢のオンライン個別指導・大学受験塾｜黒田塾", "藤沢市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "fukuyama": ("/area/fukuyama/", "福山のオンライン個別指導・大学受験塾｜黒田塾", "福山市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "ichikawa": ("/area/ichikawa/", "市川のオンライン個別指導・大学受験塾｜黒田塾", "市川市周辺でオンライン個別指導を検討する際の進め方を確認する"),
}
BODY = "近隣エリアの案内も、通塾・オンライン受講の全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "amagasaki": [
        ("area/osaka/index.html", "大阪市内の方へ。近隣の尼崎エリアの案内もあわせて確認しておく", BODY),
        ("area/sakai/index.html", "堺市内の方へ。近隣の尼崎エリアの案内もあわせて確認しておく", BODY),
    ],
    "asahikawa": [
        ("area/sendai/index.html", "仙台市内の方へ。北日本エリアでは旭川の案内もあわせて確認しておく", BODY),
        ("area/morioka/index.html", "盛岡市内の方へ。北日本エリアでは旭川の案内もあわせて確認しておく", BODY),
    ],
    "bunkyo": [
        ("area/shibuya/index.html", "渋谷区内の方へ。都内では文京区エリアの案内もあわせて確認しておく", BODY),
        ("area/tokyo-taimen/index.html", "東京で対面指導を探す方へ。教室のある文京区エリアの案内もあわせて確認しておく", BODY),
    ],
    "fujisawa": [
        ("area/kawasaki/index.html", "川崎市内の方へ。神奈川県内では藤沢エリアの案内もあわせて確認しておく", BODY),
        ("area/hachioji/index.html", "八王子市内の方へ。オンライン受講なら藤沢エリアの案内もあわせて確認しておく", BODY),
    ],
    "fukuyama": [
        ("area/kurashiki/index.html", "倉敷市内の方へ。近隣の福山エリアの案内もあわせて確認しておく", BODY),
        ("area/yamaguchi/index.html", "山口県内の方へ。近隣の福山エリアの案内もあわせて確認しておく", BODY),
    ],
    "ichikawa": [
        ("area/matsudo/index.html", "松戸市内の方へ。近隣の市川エリアの案内もあわせて確認しておく", BODY),
        ("area/tokyo-23ku/index.html", "東京23区の方へ。近隣の市川エリアの案内もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r617-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
