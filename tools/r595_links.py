#!/usr/bin/env python3
"""r595 link wiring. Idempotent."""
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
    "kirikae": ("/study-guides/yobiko-juku-kirikae-taiming-2027/", "予備校・他塾からオンライン個別へ切り替える判断基準｜黒田塾", "予備校・他塾からオンライン個別へ切り替える判断基準を確認する"),
    "toukou": ("/study-guides/toukou-saikai-benkyo-ritumu-shien/", "不登校・通信制からの学習リズム作り｜無理のない学習支援｜黒田塾", "不登校・通信制から無理なく学習リズムを作る進め方を確認する"),
    "shiganriyusho": ("/study-guides/sogo-gata-shiganriyusho-tensaku-point/", "総合型選抜の志望理由書｜添削で伸びる5つのチェック軸｜黒田塾", "総合型選抜の志望理由書を添削で伸ばすチェック軸を確認する"),
    "kou1-fuyu": ("/study-guides/kou1-fuyu-haru-kiso-katame-2028/", "高1冬〜春の基礎固め｜2028年度入試へ向けた英数優先計画｜黒田塾", "高1の冬から春に向けた英語・数学の基礎固め計画を確認する"),
    "igakubu-plan": ("/study-guides/igakubu-eigo-sugaku-yusen-keikaku/", "医学部志望の英語・数学優先計画｜専門理科対象外の活用法｜黒田塾", "医学部志望の英語・数学の優先計画と、理科は学校・予備校と分担する活用法を確認する"),
    "haruyasumi": ("/study-guides/haruyasumi-juken-start-checklist-2028/", "春休みから2028年度入試へ動く全学年チェックリスト｜黒田塾", "春休みから2028年度入試へ向けた全学年のチェックリストを確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "kirikae": [
        ("specialty/tenjuku/index.html", "転塾の検討とあわせて、予備校・他塾からの切り替え判断も確認しておく", BODY),
        ("juku/toriaezu-juku/index.html", "とりあえず塾を探す段階とあわせて、予備校・他塾からの切り替え判断も確認しておく", BODY),
    ],
    "toukou": [
        ("specialty/futoukou-tsushin/index.html", "不登校・通信制からの受験対策とあわせて、学習リズムの作り方も確認しておく", BODY),
        ("online-juku/futoko/index.html", "不登校向けオンライン塾の案内とあわせて、学習リズムの作り方も確認しておく", BODY),
    ],
    "shiganriyusho": [
        ("specialty/sogogata/index.html", "総合型選抜の対策とあわせて、志望理由書の添削チェック軸も確認しておく", BODY),
        ("study-guides/shibou-riyusho/index.html", "志望理由書の書き方とあわせて、添削で伸びるチェック軸も確認しておく", BODY),
    ],
    "kou1-fuyu": [
        ("specialty/kou1-kou2/index.html", "高1・高2の対策とあわせて、高1冬〜春の基礎固め計画も確認しておく", BODY),
        ("study-guides/winter-break-study-plan/index.html", "冬休みの勉強計画とあわせて、高1冬〜春の基礎固め計画も確認しておく", BODY),
    ],
    "igakubu-plan": [
        ("specialty/igakubu-eigo/index.html", "医学部英語の仕上げとあわせて、医学部志望の英語・数学優先計画も確認しておく", BODY),
        ("specialty/igakubu-sugaku/index.html", "医学部数学の対策とあわせて、医学部志望の英語・数学優先計画も確認しておく", BODY),
    ],
    "haruyasumi": [
        ("study-guides/spring-break-shin-kou3/index.html", "新高3の春休みの勉強法とあわせて、春休みの受験スタートチェックリストも確認しておく", BODY),
        ("juku/shinko2-juku-itsukara/index.html", "新高2の塾の開始時期とあわせて、春休みの受験スタートチェックリストも確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r595-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']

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
