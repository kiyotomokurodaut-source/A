#!/usr/bin/env python3
"""r619 link wiring (MEO /area/ 4-band). Idempotent."""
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
    "suita": ("/area/suita/", "吹田のオンライン個別指導・大学受験塾｜黒田塾", "吹田市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "toyohashi": ("/area/toyohashi/", "豊橋のオンライン個別指導・大学受験塾｜黒田塾", "豊橋市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "okazaki": ("/area/okazaki/", "岡崎のオンライン個別指導・大学受験塾｜黒田塾", "岡崎市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "yokkaichi": ("/area/yokkaichi/", "四日市のオンライン個別指導・大学受験塾｜黒田塾", "四日市市周辺でオンライン個別指導を検討する際の進め方を確認する"),
    "setagaya": ("/area/setagaya/", "世田谷区の個別指導・大学/高校/中学受験塾｜黒田塾", "世田谷区周辺で個別指導を検討する際の進め方を確認する"),
    "shibuya": ("/area/shibuya/", "渋谷区の個別指導・大学/高校/中学受験塾｜黒田塾", "渋谷区周辺で個別指導を検討する際の進め方を確認する"),
}
BODY = "近隣エリアの案内も、通塾・オンライン受講の全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "suita": [
        ("area/kobe/index.html", "神戸市内の方へ。近隣の吹田エリアの案内もあわせて確認しておく", BODY),
        ("area/kyoto/index.html", "京都市内の方へ。オンライン受講なら吹田エリアの案内もあわせて確認しておく", BODY),
    ],
    "toyohashi": [
        ("area/hamamatsu/index.html", "浜松市内の方へ。近隣の豊橋エリアの案内もあわせて確認しておく", BODY),
        ("area/shizuoka/index.html", "静岡県内の方へ。オンライン受講なら豊橋エリアの案内もあわせて確認しておく", BODY),
    ],
    "okazaki": [
        ("area/toyota/index.html", "豊田市内の方へ。近隣の岡崎エリアの案内もあわせて確認しておく", BODY),
        ("area/gifu/index.html", "岐阜県内の方へ。オンライン受講なら岡崎エリアの案内もあわせて確認しておく", BODY),
    ],
    "yokkaichi": [
        ("area/shiga/index.html", "滋賀県内の方へ。近隣の四日市エリアの案内もあわせて確認しておく", BODY),
        ("area/nara/index.html", "奈良県内の方へ。オンライン受講なら四日市エリアの案内もあわせて確認しておく", BODY),
    ],
    "setagaya": [
        ("area/hachioji/index.html", "八王子市内の方へ。東京都内では世田谷区の案内もあわせて確認しておく", BODY),
        ("area/machida/index.html", "町田市内の方へ。オンライン受講なら世田谷区の案内もあわせて確認しておく", BODY),
    ],
    "shibuya": [
        ("area/bunkyo/index.html", "文京区内の方へ。東京都内では渋谷区の案内もあわせて確認しておく", BODY),
        ("area/tokyo-tama/index.html", "多摩地域の方へ。オンライン受講なら渋谷区の案内もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r619-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
