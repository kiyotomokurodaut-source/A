#!/usr/bin/env python3
"""r573: 被リンク2件帯の/juku/系ガイド6件への文脈リンク補完。冪等。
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
    "hitsuyou": ("/juku/hitsuyou-ka-mayou-juku/", "塾は必要か迷ったときの判断ガイド", "通塾すべきか独学で進めるべきか、状況別の判断軸を確認する"),
    "hajime-chu": ("/juku/juku-hajimete-chugakusei/", "初めて塾に通う中学生向けガイド", "中学生が初めて塾を選ぶときの確認点と始め方を確認する"),
    "hajime-ko": ("/juku/juku-hajimete-kokosei/", "初めて塾に通う高校生向けガイド", "高校生が初めて塾を選ぶときの確認点と始め方を確認する"),
    "nashi-todai": ("/juku/juku-nashi-todai-goukaku/", "塾なしで東大合格を目指す考え方", "塾なしで東大を目指す場合に必要な学習管理と限界の見極めを確認する"),
    "katei-souba": ("/juku/online-kateikyoshi-souba/", "オンライン家庭教師の相場ガイド", "オンライン家庭教師の料金相場と個別指導との違いを確認する"),
    "futsu": ("/juku/seiseki-futsu-juku/", "成績が普通の生徒の塾選びガイド", "成績が平均前後の生徒に合う塾の選び方と伸ばし方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "hitsuyou": [
        ("juku/nantonaku-juku-erabikata/index.html", "なんとなくの塾選びとあわせて、塾が必要かどうかの判断も確認しておく", BODY),
        ("juku/toriaezu-juku/index.html", "とりあえず塾を考える前に、塾が必要かどうかの判断も確認しておく", BODY),
    ],
    "hajime-chu": [
        ("juku/chu1/index.html", "中学1年生の学習とあわせて、初めての塾通いの始め方も確認しておく", BODY),
        ("juku/chugakusei-juku-hiyou/index.html", "中学生の塾費用とあわせて、初めての塾通いの始め方も確認しておく", BODY),
    ],
    "hajime-ko": [
        ("juku/ko1/index.html", "高校1年生の学習とあわせて、初めての塾通いの始め方も確認しておく", BODY),
        ("juku/kokosei-juku-hiyou/index.html", "高校生の塾費用とあわせて、初めての塾通いの始め方も確認しておく", BODY),
    ],
    "nashi-todai": [
        ("juku/juku-nashi/index.html", "塾なし学習の進め方とあわせて、東大を目指す場合の考え方も確認しておく", BODY),
        ("specialty/todai/index.html", "東大対策の全体像とあわせて、塾なしで目指す場合の考え方も確認しておく", BODY),
    ],
    "katei-souba": [
        ("juku/kateikyoshi-vs-online-juku/index.html", "家庭教師とオンライン塾の比較とあわせて、料金相場も確認しておく", BODY),
        ("online-juku/kateikyoushi/index.html", "オンライン塾と家庭教師の違いとあわせて、料金相場も確認しておく", BODY),
    ],
    "futsu": [
        ("juku/seiseki-agaranai/index.html", "成績が上がらない原因とあわせて、成績が普通の生徒の塾選びも確認しておく", BODY),
        ("juku/hensachi-50/index.html", "偏差値50前後の対策とあわせて、成績が普通の生徒の塾選びも確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r573-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
