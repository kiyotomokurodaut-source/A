#!/usr/bin/env python3
"""r583: 被リンク2件帯6件（/koukou-juken/系6件）への文脈リンク補完。冪等。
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
    "aichi": ("/koukou-juken/aichi-marksheet-strategy/", "愛知県公立高校入試のマークシート対策と当日点重視戦略", "マークシート方式の解き方と、当日点を重視する戦略の立て方を確認する"),
    "futoko": ("/koukou-juken/futoko-koukou-juken/", "不登校からの高校受験｜出席日数と通信・定時・公立の選び方", "出席日数の扱いと、通信制・定時制・公立高校の選び方を確認する"),
    "kanagawa": ("/koukou-juken/kanagawa-tokushoku-kensa/", "神奈川県公立高校「特色検査」の対策とS値の考え方", "特色検査の対策の進め方と、S値の考え方を確認する"),
    "saitama": ("/koukou-juken/saitama-gakkou-sentaku/", "埼玉県「学校選択問題」英数の対策と北辰テスト活用法", "学校選択問題の英語・数学の対策と、北辰テストの活用法を確認する"),
    "osaka": ("/koukou-juken/osaka-c-mondai/", "大阪府公立高校入試「C問題」の攻略法｜英数国と英検活用", "C問題の英語・数学・国語の攻略法と、英検の活用の仕方を確認する"),
    "kosen": ("/koukou-juken/kosen-juken-taisaku/", "高専受験（国立工業高等専門学校）の対策と勉強法", "高専受験の出題傾向に合わせた対策と勉強法を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "aichi": [
        ("koukou-juken/moshi-handan-hyouka/index.html", "模試の判定の見方とあわせて、愛知県のマークシート対策も確認しておく", BODY),
        ("koukou-juken/suugaku-eigo-chokuzen/index.html", "数学・英語の直前対策とあわせて、愛知県のマークシート方式への備えも確認しておく", BODY),
    ],
    "futoko": [
        ("specialty/futoukou-tsushin/index.html", "不登校・通信制からの進学を考えるときは、高校受験の段階での選び方も確認しておく", BODY),
        ("koukou-juken/ritou-hekichi-online/index.html", "近くに塾がない地域でのオンライン対策とあわせて、不登校からの高校受験の選び方も確認しておく", BODY),
    ],
    "kanagawa": [
        ("koukou-juken/jiko-sakusei-taisaku/index.html", "独自問題への対策とあわせて、神奈川県の特色検査の対策も確認しておく", BODY),
        ("koukou-juken/saitama-gakkou-sentaku/index.html", "埼玉県の学校選択問題とあわせて、神奈川県の特色検査の対策も確認しておく", BODY),
    ],
    "saitama": [
        ("koukou-juken/kanagawa-tokushoku-kensa/index.html", "神奈川県の特色検査とあわせて、埼玉県の学校選択問題の対策も確認しておく", BODY),
        ("koukou-juken/moshi-handan-hyouka/index.html", "模試の判定の見方とあわせて、埼玉県の学校選択問題と北辰テストの活用も確認しておく", BODY),
    ],
    "osaka": [
        ("koukou-juken/jiko-sakusei-taisaku/index.html", "独自問題への対策とあわせて、大阪府のC問題の攻略法も確認しておく", BODY),
        ("koukou-juken/nankan-shiritsu-koukou/index.html", "難関私立高校の対策とあわせて、大阪府公立のC問題の攻略法も確認しておく", BODY),
    ],
    "kosen": [
        ("koukou-juken/koukou-juken-taiki-chuu/index.html", "中3秋・冬からの逆転合格の進め方とあわせて、高専受験の対策も確認しておく", BODY),
        ("koukou-juken/kouritsu-shiritsu-heigan/index.html", "公立・私立の併願戦略とあわせて、進路の選択肢としての高専受験の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r583-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
