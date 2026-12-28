#!/usr/bin/env python3
"""r571: 被リンク2件帯の地域ページ6件への文脈リンク補完。冪等。
関連の強い近隣エリアページから各+2を配線する。数値・実績の新規主張は入れない。
挿入アンカーは <section id="faq">、Gemini形式「よくある質問」節、wave-f-related 節の3対応。"""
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
    "fukuyama": ("/area/fukuyama/", "福山エリアのオンライン個別指導", "福山から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "ichikawa": ("/area/ichikawa/", "市川エリアのオンライン個別指導", "市川から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "kawagoe": ("/area/kawagoe/", "川越エリアのオンライン個別指導", "川越から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "kurashiki": ("/area/kurashiki/", "倉敷エリアのオンライン個別指導", "倉敷から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "kurume": ("/area/kurume/", "久留米エリアのオンライン個別指導", "久留米から自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "matsudo": ("/area/matsudo/", "松戸エリアのオンライン個別指導", "松戸から自宅で受けられる大学受験の個別指導の進め方を確認する"),
}
BODY = "関連するエリアの対策も、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "fukuyama": [
        ("area/okayama/index.html", "近隣エリアの指導とあわせて、福山エリアの進め方も確認しておく", BODY),
        ("area/ehime/index.html", "中国・四国エリアの指導とあわせて、福山エリアの進め方も確認しておく", BODY),
    ],
    "ichikawa": [
        ("area/funabashi/index.html", "近隣エリアの指導とあわせて、市川エリアの進め方も確認しておく", BODY),
        ("area/kashiwa/index.html", "千葉県内の他エリアとあわせて、市川エリアの進め方も確認しておく", BODY),
    ],
    "kawagoe": [
        ("area/kawaguchi/index.html", "埼玉県内の他エリアとあわせて、川越エリアの進め方も確認しておく", BODY),
        ("area/hachioji/index.html", "通学圏が重なるエリアとあわせて、川越エリアの進め方も確認しておく", BODY),
    ],
    "kurashiki": [
        ("area/hiroshima/index.html", "近隣エリアの指導とあわせて、倉敷エリアの進め方も確認しておく", BODY),
        ("area/fukuyama/index.html", "岡山・広島方面のエリアとあわせて、倉敷エリアの進め方も確認しておく", BODY),
    ],
    "kurume": [
        ("area/saga/index.html", "近隣エリアの指導とあわせて、久留米エリアの進め方も確認しておく", BODY),
        ("area/kitakyushu/index.html", "福岡県内の他エリアとあわせて、久留米エリアの進め方も確認しておく", BODY),
    ],
    "matsudo": [
        ("area/kashiwa/index.html", "近隣エリアの指導とあわせて、松戸エリアの進め方も確認しておく", BODY),
        ("area/funabashi/index.html", "千葉県内の他エリアとあわせて、松戸エリアの進め方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r571-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
    raise AssertionError(f"{rel}: no unique anchor found")
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
