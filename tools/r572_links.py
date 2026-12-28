#!/usr/bin/env python3
"""r572: 被リンク2件帯の地域ページ6件への文脈リンク補完。冪等。
関連の強い近隣エリアページから各+2を配線する。数値・実績の新規主張は入れない。"""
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
    "asahikawa": ("/area/asahikawa/", "旭川エリアのオンライン個別指導", "旭川から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "bunkyo": ("/area/bunkyo/", "文京区エリアのオンライン個別指導", "文京区から受けられる大学受験の個別指導の進め方を確認する"),
    "kawasaki": ("/area/kawasaki/", "川崎エリアのオンライン個別指導", "川崎から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "morioka": ("/area/morioka/", "盛岡エリアのオンライン個別指導", "盛岡から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "nerima": ("/area/nerima/", "練馬区エリアのオンライン個別指導", "練馬区から受けられる大学受験の個別指導の進め方を確認する"),
    "okazaki": ("/area/okazaki/", "岡崎エリアのオンライン個別指導", "岡崎から自宅で受けられる大学受験の個別指導の進め方を確認する"),
}
BODY = "関連するエリアの対策も、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "asahikawa": [
        ("area/aomori/index.html", "北日本エリアの指導とあわせて、旭川エリアの進め方も確認しておく", BODY),
        ("area/akita/index.html", "北海道・東北エリアの指導とあわせて、旭川エリアの進め方も確認しておく", BODY),
    ],
    "bunkyo": [
        ("area/setagaya/index.html", "東京23区の他エリアとあわせて、文京区エリアの進め方も確認しておく", BODY),
        ("area/hachioji/index.html", "東京都内の他エリアとあわせて、文京区エリアの進め方も確認しておく", BODY),
    ],
    "kawasaki": [
        ("area/machida/index.html", "通学圏が重なるエリアとあわせて、川崎エリアの進め方も確認しておく", BODY),
        ("area/sagamihara/index.html", "神奈川県内の他エリアとあわせて、川崎エリアの進め方も確認しておく", BODY),
    ],
    "morioka": [
        ("area/sendai/index.html", "東北エリアの指導とあわせて、盛岡エリアの進め方も確認しておく", BODY),
        ("area/akita/index.html", "東北エリアの指導とあわせて、盛岡エリアの進め方も確認しておく", BODY),
    ],
    "nerima": [
        ("area/setagaya/index.html", "東京23区の他エリアとあわせて、練馬区エリアの進め方も確認しておく", BODY),
        ("area/kawagoe/index.html", "通学圏が重なるエリアとあわせて、練馬区エリアの進め方も確認しておく", BODY),
    ],
    "okazaki": [
        ("area/toyohashi/index.html", "愛知県内の他エリアとあわせて、岡崎エリアの進め方も確認しておく", BODY),
        ("area/hamamatsu/index.html", "近隣エリアの指導とあわせて、岡崎エリアの進め方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r572-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section class="wave-f-related">']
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
