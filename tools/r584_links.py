#!/usr/bin/env python3
"""r584: 被リンク2件帯6件（/koukou-juken/系残り6件）への文脈リンク補完。冪等。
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
    "jiko": ("/koukou-juken/jiko-sakusei-taisaku/", "都立自校作成問題（日比谷・西・国立等）の対策法と勉強手順", "自校作成問題の対策法と、共通問題との差を埋める勉強手順を確認する"),
    "taiki": ("/koukou-juken/koukou-juken-taiki-chuu/", "中3秋・冬からの高校受験逆転合格ロードマップ", "中3の秋・冬から直前3か月で逆転を狙う優先順位の付け方を確認する"),
    "moshi": ("/koukou-juken/moshi-handan-hyouka/", "中学模試（北辰・Vもぎ・フクト等）の判定の見方と復習法", "模試の判定の正しい見方と、結果を伸びにつなげる復習法を確認する"),
    "nankan": ("/koukou-juken/nankan-shiritsu-koukou/", "難関私立高校（早慶附属・開成・灘等）と公立併願の勉強法", "難関私立高校の対策と、公立併願と両立させる勉強法を確認する"),
    "ritou": ("/koukou-juken/ritou-hekichi-online/", "離島・山間部・近くに塾がない地域の高校受験オンライン対策", "近くに塾がない地域で、オンラインで地域差をなくす進め方を確認する"),
    "chokuzen": ("/koukou-juken/suugaku-eigo-chokuzen/", "高校受験の数学・英語の直前対策", "数学・英語の直前対策で、計算・長文で落とさない手順を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "jiko": [
        ("koukou-juken/kanagawa-tokushoku-kensa/index.html", "神奈川県の特色検査とあわせて、都立の自校作成問題の対策も確認しておく", BODY),
        ("koukou-juken/osaka-c-mondai/index.html", "大阪府のC問題とあわせて、都立の自校作成問題の対策も確認しておく", BODY),
    ],
    "taiki": [
        ("koukou-juken/kosen-juken-taisaku/index.html", "高専受験の対策とあわせて、中3秋・冬からの逆転合格の進め方も確認しておく", BODY),
        ("koukou-juken/kouritsu-shiritsu-heigan/index.html", "公立・私立の併願戦略とあわせて、中3秋・冬からの逆転合格の進め方も確認しておく", BODY),
    ],
    "moshi": [
        ("koukou-juken/teiki-test-80ten/index.html", "定期テストの点の取り方とあわせて、模試の判定の見方と復習法も確認しておく", BODY),
        ("koukou-juken/naishin-agekata/index.html", "内申点の上げ方とあわせて、模試の判定の見方と復習法も確認しておく", BODY),
    ],
    "nankan": [
        ("koukou-juken/jiko-sakusei-taisaku/index.html", "都立の自校作成問題とあわせて、難関私立高校の対策と公立併願の進め方も確認しておく", BODY),
        ("koukou-juken/osaka-c-mondai/index.html", "大阪府のC問題とあわせて、難関私立高校の対策と公立併願の進め方も確認しておく", BODY),
    ],
    "ritou": [
        ("koukou-juken/futoko-koukou-juken/index.html", "不登校からの高校受験の選び方とあわせて、近くに塾がない地域のオンライン対策も確認しておく", BODY),
        ("specialty/futoukou-tsushin/index.html", "不登校・通信制からの進学を考えるときは、近くに塾がない地域での高校受験の進め方も確認しておく", BODY),
    ],
    "chokuzen": [
        ("koukou-juken/aichi-marksheet-strategy/index.html", "愛知県のマークシート対策とあわせて、数学・英語の直前対策の手順も確認しておく", BODY),
        ("koukou-juken/moshi-handan-hyouka/index.html", "模試の判定の見方とあわせて、数学・英語の直前対策の手順も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r584-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']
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
