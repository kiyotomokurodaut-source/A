#!/usr/bin/env python3
"""r575: 被リンク2件帯6件への文脈リンク補完。冪等。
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
    "suita": ("/area/suita/", "吹田市から受講できるオンライン個別指導の案内", "吹田市在住の受験生向けの受講の進め方を確認する"),
    "toyohashi": ("/area/toyohashi/", "豊橋市から受講できるオンライン個別指導の案内", "豊橋市在住の受験生向けの受講の進め方を確認する"),
    "yokkaichi": ("/area/yokkaichi/", "四日市市から受講できるオンライン個別指導の案内", "四日市市在住の受験生向けの受講の進め方を確認する"),
    "shukudai-sukunai": ("/juku/shukudai-sukunai-juku/", "宿題が少ない塾の選び方と注意点", "宿題の量で塾を選ぶときの考え方と、少なさだけで選ばないための確認点を確認する"),
    "tsugaku-jikan": ("/juku/tsugaku-jikan-muda-online/", "通学時間がもったいないと感じたときのオンライン塾の使い方", "通学にかかる時間を勉強に回すためのオンライン塾の使い方を確認する"),
    "yametai-norikae": ("/juku/yametai-juku-norikae/", "塾をやめたいと感じたときの乗り換えの進め方", "今の塾をやめて乗り換えるときの判断材料と進め方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "suita": [
        ("area/sakai/index.html", "堺市の受験生とあわせて、吹田市からの受講も確認しておく", BODY),
        ("area/nishinomiya/index.html", "西宮市の受験生とあわせて、吹田市からの受講も確認しておく", BODY),
    ],
    "toyohashi": [
        ("area/okazaki/index.html", "岡崎市の受験生とあわせて、豊橋市からの受講も確認しておく", BODY),
        ("area/toyota/index.html", "豊田市の受験生とあわせて、豊橋市からの受講も確認しておく", BODY),
    ],
    "yokkaichi": [
        ("area/nagoya/index.html", "名古屋市の受験生とあわせて、四日市からの受講も確認しておく", BODY),
        ("area/gifu/index.html", "岐阜の受験生とあわせて、四日市からの受講も確認しておく", BODY),
    ],
    "shukudai-sukunai": [
        ("juku/shukudai-owaranai/index.html", "宿題が終わらない悩みとあわせて、宿題が少ない塾の選び方も確認しておく", BODY),
        ("juku/gakushu-kanri-gata-juku/index.html", "学習管理型の塾とあわせて、宿題が少ない塾の選び方も確認しておく", BODY),
    ],
    "tsugaku-jikan": [
        ("juku/tegaru-juku-online/index.html", "手軽に始められるオンライン塾とあわせて、通学時間をなくす使い方も確認しておく", BODY),
        ("juku/kateikyoshi-vs-online-juku/index.html", "家庭教師とオンライン塾の比較とあわせて、通学時間をなくす使い方も確認しておく", BODY),
    ],
    "yametai-norikae": [
        ("specialty/tenjuku/index.html", "転塾の進め方とあわせて、やめたいと感じたときの乗り換え方も確認しておく", BODY),
        ("juku/tenjuku-timing-erabikata/index.html", "転塾のタイミングと選び方とあわせて、やめたいと感じたときの乗り換え方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r575-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
