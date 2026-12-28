#!/usr/bin/env python3
"""r574: 被リンク2件帯6件への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
医学部ページでは二次試験の理科は指導対象外の分担前提を維持する。"""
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
    "setagaya": ("/area/setagaya/", "世田谷区から受講できるオンライン個別指導の案内", "世田谷区在住の受験生向けの受講の進め方を確認する"),
    "shibuya": ("/area/shibuya/", "渋谷区から受講できるオンライン個別指導の案内", "渋谷区在住の受験生向けの受講の進め方を確認する"),
    "jiko-saiten": ("/kyotsu/jiko-saiten-miss-boushi/", "共通テストの自己採点ミスを防ぐ確認ガイド", "自己採点のずれを防ぐための確認手順を確認する"),
    "kuhaku": ("/online-juku/kuhaku-kikan-saikai/", "空白期間から学習を再開する進め方", "ブランクがある状態から受験勉強を立て直す進め方を確認する"),
    "keio-igaku-eigo": ("/specialty/keio-igaku-eigo/", "慶應義塾大学医学部の英語対策", "慶應義塾大学医学部の英語の出題傾向と対策を確認する（医学部の二次試験の理科は指導対象外です）"),
    "kwansei-kokugo": ("/specialty/kwansei-gakuin-kokugo/", "関西学院大学の国語対策", "関西学院大学の国語の出題傾向と対策を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "setagaya": [
        ("area/bunkyo/index.html", "文京区の受験生とあわせて、世田谷区からの受講も確認しておく", BODY),
        ("area/nerima/index.html", "練馬区の受験生とあわせて、世田谷区からの受講も確認しておく", BODY),
    ],
    "shibuya": [
        ("area/setagaya/index.html", "世田谷区の受験生とあわせて、隣接する渋谷区からの受講も確認しておく", BODY),
        ("area/yokohama-kawasaki/index.html", "横浜・川崎の受験生とあわせて、渋谷区からの受講も確認しておく", BODY),
    ],
    "jiko-saiten": [
        ("kyotsu/research-kakunin-check/index.html", "リサーチテストの確認とあわせて、自己採点ミスの防ぎ方も確認しておく", BODY),
        ("kyotsu/jiko-saiten-border-mikata/index.html", "自己採点とボーダーの見方とあわせて、採点ミスの防ぎ方も確認しておく", BODY),
    ],
    "kuhaku": [
        ("online-juku/saijuken/index.html", "再受験の進め方とあわせて、空白期間からの再開の進め方も確認しておく", BODY),
        ("online-juku/futoko-tsushin-daigaku/index.html", "通信制高校からの大学受験とあわせて、空白期間からの再開の進め方も確認しておく", BODY),
    ],
    "keio-igaku-eigo": [
        ("specialty/keio-eigo/index.html", "慶應義塾大学の英語対策とあわせて、医学部の英語も確認しておく", BODY),
        ("specialty/igakubu-eigo/index.html", "医学部の英語対策とあわせて、慶應義塾大学医学部の英語も確認しておく", BODY),
    ],
    "kwansei-kokugo": [
        ("specialty/kokugo/index.html", "国語対策の全体像とあわせて、関西学院大学の国語も確認しておく", BODY),
        ("specialty/kankandoritsu-kokugo/index.html", "関関同立の国語対策とあわせて、関西学院大学の国語も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r574-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
