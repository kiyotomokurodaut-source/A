#!/usr/bin/env python3
"""r568: 被リンク4件帯6件（/online-juku/系4件＋二次試験・千葉／神戸）への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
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
    "eizo": ("/online-juku/eizo-jugyo-nobinai/", "映像授業で伸びないときのオンライン塾の使い方", "映像授業で伸びない原因と、個別の管理で立て直す進め方を確認する"),
    "gyakuten": ("/online-juku/gyakuten-goukaku/", "オンライン塾で逆転合格を目指す進め方", "偏差値が届いていない状態から逆転合格を目指す計画の立て方を確認する"),
    "sogogata-shoronbun": ("/online-juku/sogogata-shoronbun/", "総合型選抜の小論文をオンラインで対策する方法", "総合型選抜の小論文対策をオンラインで進める方法を確認する"),
    "takuro-kanri": ("/online-juku/takuro-kanri/", "宅浪の学習管理をオンライン塾に任せる方法", "宅浪で計画と管理を外部に任せて勉強に集中する進め方を確認する"),
    "chiba": ("/nijishiken/chiba/", "千葉大学の二次試験対策", "千葉大学の二次試験の進め方を、大学別対策とあわせて確認する"),
    "kobe": ("/nijishiken/kobe/", "神戸大学の二次試験対策", "神戸大学の二次試験の進め方を、大学別対策とあわせて確認する"),
}
BODY = "関連する対策を、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "eizo": [
        ("online-juku/erabikata/index.html", "オンライン塾の選び方とあわせて、映像授業で伸びない場合の立て直しも確認しておく", BODY),
        ("online-juku/kobetsu/index.html", "オンライン個別指導の特徴とあわせて、映像授業で伸びない場合の対策も確認しておく", BODY),
    ],
    "gyakuten": [
        ("online-juku/ronin/index.html", "浪人生のオンライン対策とあわせて、逆転合格の計画も確認しておく", BODY),
        ("study-guides/gap-year-study-plan/index.html", "浪人の勉強計画とあわせて、オンラインでの逆転合格の進め方も確認しておく", BODY),
    ],
    "sogogata-shoronbun": [
        ("specialty/sogogata/index.html", "総合型選抜の対策全体とあわせて、小論文のオンライン対策も確認しておく", BODY),
        ("online-juku/shoronbun/index.html", "小論文のオンライン対策とあわせて、総合型選抜での使い方も確認しておく", BODY),
    ],
    "takuro-kanri": [
        ("online-juku/sabori-kanri/index.html", "サボりを防ぐ管理の仕組みとあわせて、宅浪の学習管理も確認しておく", BODY),
        ("online-juku/kobetsu/index.html", "オンライン個別指導の特徴とあわせて、宅浪の学習管理の任せ方も確認しておく", BODY),
    ],
    "chiba": [
        ("specialty/chiba/index.html", "千葉大学対策全体とあわせて、二次試験の進め方も確認しておく", BODY),
        ("specialty/kokkouritsu/index.html", "国公立大学対策全体とあわせて、千葉大学の二次試験も確認しておく", BODY),
    ],
    "kobe": [
        ("specialty/kobe/index.html", "神戸大学対策全体とあわせて、二次試験の進め方も確認しておく", BODY),
        ("nijishiken/kyodai/index.html", "京都大学の二次試験とあわせて、神戸大学の二次試験も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r568-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
