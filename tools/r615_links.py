#!/usr/bin/env python3
"""r615 link wiring. Idempotent."""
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
    "shinko2-juku-itsukara": ("/juku/shinko2-juku-itsukara/", "新高2の塾はいつから？文理選択後の学習管理｜黒田塾", "新高2が塾をいつから始めるかと文理選択後の学習管理を確認する"),
    "shunki-koshu-iranai-hikaku": ("/juku/shunki-koshu-iranai-hikaku/", "春期講習は高い・必要？別建て0円塾との比較｜黒田塾", "春期講習が必要かどうかと別建て費用のない塾との比較を確認する"),
    "kousotsu-nintei-daigaku": ("/online-juku/kousotsu-nintei-daigaku/", "高卒認定試験から大学受験を目指す年間計画と勉強法", "高卒認定試験から大学受験を目指す年間計画と勉強法を確認する"),
    "shin-chu1-junbi": ("/online-juku/shin-chu1-junbi/", "新中1の塾はいつから？入学前の英語・数学先取りと定期テスト準備", "新中1の入学前の英語・数学の先取りと定期テスト準備を確認する"),
    "shin-ko1-shinkaigyo": ("/online-juku/shin-ko1-shinkaigyo/", "新高1の予習・塾はいつから？深海魚にならない英語・数学対策", "新高1の予習と塾の開始時期、英語・数学でつまずかない対策を確認する"),
    "shin-ko2-juken": ("/online-juku/shin-ko2-juken/", "新高2の大学受験勉強はいつから？部活両立で差をつける科目順", "新高2の大学受験勉強の開始時期と部活と両立する科目の優先順を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "shinko2-juku-itsukara": [
        ("juku/ko2/index.html", "高2の塾選びとあわせて、新高2の塾の開始時期も確認しておく", BODY),
        ("juku/itsukara-kayoihajimeru/index.html", "塾にいつから通うべきかとあわせて、新高2の塾の開始時期も確認しておく", BODY),
    ],
    "shunki-koshu-iranai-hikaku": [
        ("juku/haru-koshu/index.html", "春期講習の塾選びとあわせて、春期講習が必要かどうかの比較も確認しておく", BODY),
        ("online-juku/kisetsu-koshu-iranai/index.html", "季節講習なしで伸ばす塾選びとあわせて、春期講習が必要かどうかの比較も確認しておく", BODY),
    ],
    "kousotsu-nintei-daigaku": [
        ("online-juku/futoko-tsushin-daigaku/index.html", "不登校・通信制高校からの大学受験とあわせて、高卒認定から大学受験を目指す計画も確認しておく", BODY),
        ("online-juku/tsushin-koukou-kokuritsu/index.html", "通信制高校から国公立大学を目指す進め方とあわせて、高卒認定から大学受験を目指す計画も確認しておく", BODY),
    ],
    "shin-chu1-junbi": [
        ("juku/shin-chu1-juku-itsukara-2027/index.html", "新中1の塾の開始時期とあわせて、入学前の英語・数学の先取り準備も確認しておく", BODY),
        ("online-juku/teiki-test-chugaku/index.html", "中学生の定期テスト対策とあわせて、新中1の入学前準備も確認しておく", BODY),
    ],
    "shin-ko1-shinkaigyo": [
        ("online-juku/kou1-kara/index.html", "高1からのオンライン塾の使い方とあわせて、新高1の予習と塾の開始時期も確認しておく", BODY),
        ("juku/ko1/index.html", "高1の塾選びとあわせて、新高1でつまずかない英語・数学対策も確認しておく", BODY),
    ],
    "shin-ko2-juken": [
        ("online-juku/kou2-kara/index.html", "高2からのオンライン塾の使い方とあわせて、新高2の受験勉強の開始時期も確認しておく", BODY),
        ("juku/shinko2-bukatsu-benkyo-2027/index.html", "新高2の部活と勉強の両立とあわせて、大学受験勉強の開始時期と科目の優先順も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r615-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
